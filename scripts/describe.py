#!/usr/bin/env python3
"""Видео → описание, хештеги и обложка → топик «Описание» в Телеграме.

Режим 1, видео из Телеграма (воркфлоу tg-describe):
    describe.py --payload '<client_payload из бота>'
  Скачивает видео, берёт 8 кадров (одной картинкой-раскадровкой) и расшифровку речи
  (faster-whisper, локально) и отдаёт нейронке Cloudflare Workers AI (Llama 4 Scout, видит картинки).
  Отдельного ключа нейронки нет: тот же Cloudflare-токен, что ставит бота, бесплатно
  10 000 «нейронов» в день (~60 роликов). Если не вышло — другая модель, потом текст без ИИ.

Режим 2, ролики фермы (шаг в farm.yml):
    describe.py --farm out
  Текст уже известен из сценария, ИИ не вызывается. Обложка = кадр с хуком.

Режим 3, локальный тест без отправки:
    describe.py --video file.mp4 [--note "подсказка"]
"""
import argparse
import base64
import glob
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import time

import requests
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageStat

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gdrive  # noqa: E402
import tg  # noqa: E402
import voice_stage  # noqa: E402
from tt_accounts import account, account_key, accounts, card_line, recard, retag, zernio_base, zernio_target  # noqa: E402,F401

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, "assets", "fonts", "Montserrat.ttf")
CF_URL = "https://api.cloudflare.com/client/v4/accounts/{acc}/ai/v1/chat/completions"
CF_MODELS = ["@cf/meta/llama-4-scout-17b-16e-instruct", "@cf/google/gemma-4-26b-a4b-it",
             "@cf/mistralai/mistral-small-3.1-24b-instruct"]
N_FRAMES = 8
BIT8_HINT = ("Рубрика «8 BIT НАУКА» (аккаунт 8BitAnim): короткие пиксельные ролики, которые объясняют, как что-то устроено (PIXEL LAB). Рубрику не меняй, "
             "в series — «8 BIT НАУКА · <вопрос из ролика>». description начни с самого вопроса или неожиданного факта из ролика, без «узнайте» и «ролик объясняет». "
             "В hashtags — только два слова по теме: #наука и точное (#физика, #химия, #биология, #космос, #технологии). ")
SURV_HINT = ("Рубрика «Дожить до утра»: спокойный мульт на ночь про выживание, постройки и лайфхаки, как устроить ночлег где угодно (герой в красной шапке и сова). "
             "Рубрику не меняй, в series — «Дожить до утра · <о чём серия>». description — одна-две спокойные фразы и вопрос зрителю, без «узнайте», «ролик объясняет» и запугивания. "
             "В hashtags — только два точных слова по теме. ")
HINTS = {"bit8": BIT8_HINT, "surv": SURV_HINT}
W, H = 1080, 1920

SYSTEM = """Ты редактор TikTok-аккаунта SHM_PROJECT с короткими 2D-анимационными роликами.
Тебе дают раскадровку ролика (одна картинка, кадры пронумерованы по порядку, время указано), расшифровку речи и подсказку (например, имя файла и папки с Google Диска).
Твоя задача — САМОМУ определить, к какому сериалу/рубрике относится ролик и какая это серия, по кадрам, речи, титрам и имени файла:
1) «Вася» — сатирический 2D-мультсериал: парень Вася в кепке, бытовуха, стёб, абсурдные ситуации или монстры, над которыми Вася рофлит (в конце часто титр «ВАСЯ. Серия N — Название»). Если узнал Васю — пиши в series «Вася · Серия N» (или название серии, если видно), описание делай живым разговорным с иронией, в hashtags добавляй #вася #2данимация #анимация #мультсериал #юмор #жиза.
2) «Туман» — мистический 2D-сериал про выживание и существ из густого тумана. Если сюжет про туман и тварей в нём — пиши в series «Туман · Серия N» (если номер известен из файла/речи), описание делай напряжённым с интригой, в hashtags добавляй #туман #мистика #анимация #страшилки #хоррор.
3) «Что если…» — хоррор-антология с плашкой «НЕ СМОТРИТЕ НОЧЬЮ» и вопросом «Что если…?». Пиши в series «Что если…», в hashtags #чтоесли #страшилки #мистика #истории #анимация #жуть.
4) «8 BIT НАУКА» — пиксельная графика, как в старых играх: ролик коротко объясняет, как что-то устроено (плашка PIXEL LAB, вопрос сверху). Пиши в series «8 BIT НАУКА · <вопрос>», в hashtags #наука и точную тему (#физика, #химия, #технологии).
5) Если это другой мульт/ролик — определи рубрику или название сам по смыслу кадров, речи и имени файла.

В середине ролика бывает рекламная вставка WinDrop (логотип, баннер, кейсы/скины, зелёный или неоновый фон). Это реклама, а не сюжет: не описывай её и не бери на обложку.
Верни строго JSON без пояснений:
{
 "series": "точная рубрика и номер/название серии (например: Вася · Серия 7 «Домовой» / Туман · Часть 3 / Что если…)",
 "who": "кто в серии: главные персонажи, как они выглядят и кто они. 1 строка",
 "about": "о чём серия и чем кончается. 1–2 предложения, спойлеры можно, это карточка для автора",
 "title": "надпись на обложку: 2–6 слов капсом в две строки через |, вторая строка — удар. Интрига без спойлера концовки, без эмодзи и кавычек. Пример: ЗАШЁЛ НА КУХНЮ|А ТАМ ДОМОВОЙ",
 "description": "текст поста в TikTok: 1–2 коротких живых предложения-крючка без спойлера финала и короткий вопрос зрителю в комменты. Без канцелярщины и ИИ-штампов («захватывающий», «погрузитесь», «невероятный»), без эмодзи в начале",
 "hashtags": ["5–7 точных тематических хештегов под эту рубрику, без #shm_project и #WinDrop"],
 "cover_frame": 0
}
Пиши по-русски. cover_frame — номер самого выразительного кадра (0..7): персонаж крупно, эмоция или кульминация, НЕ рекламный баннер WinDrop и не чёрный экран."""


def log(*a):
    print(*a, flush=True)


def ff(*args, capture=False):
    return subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True,
                          stdout=subprocess.PIPE if capture else None).stdout


def duration(path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         check=True, capture_output=True, text=True).stdout.strip()
    return float(out or 0)


def frame_at(video, sec) -> Image.Image:
    data = ff("-ss", f"{max(sec, 0):.2f}", "-i", video, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-",
              capture=True)
    return Image.open(io.BytesIO(data)).convert("RGB")


def sample_frames(video, dur, words=()):
    times = [quiet_time(round(dur * (i + 0.5) / N_FRAMES, 2), list(words), dur) for i in range(N_FRAMES)]
    return times, [frame_at(video, t) for t in times]


def contact_sheet(frames, times) -> str:
    """Все кадры одной картинкой 4×2 с крупными номерами — так их понимает любая модель со зрением."""
    cols, tw, th = 4, 270, 480
    rows = (len(frames) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), (0, 0, 0))
    d = ImageDraw.Draw(sheet)
    f = font(44)
    for i, (fr, t) in enumerate(zip(frames, times)):
        x, y = (i % cols) * tw, (i // cols) * th
        sheet.paste(fit_cover(fr).resize((tw, th), Image.LANCZOS), (x, y))
        d.rectangle([x, y, x + tw - 1, y + th - 1], outline=(0, 0, 0), width=3)
        d.text((x + 12, y + 8), f"{i} · {t:.0f}с", font=f, fill=(255, 255, 255), stroke_width=5, stroke_fill=(0, 0, 0))
    buf = io.BytesIO()
    sheet.save(buf, "JPEG", quality=82)
    return base64.b64encode(buf.getvalue()).decode()


def transcribe(video):
    """Текст речи и интервалы слов (по ним ищем кадры без вшитых субтитров)."""
    try:
        import numpy as np
        from faster_whisper import WhisperModel
    except Exception as e:
        log(f"whisper недоступен: {e}")
        return "", []
    raw = ff("-i", video, "-ac", "1", "-ar", "16000", "-f", "s16le", "-", capture=True)
    if not raw:
        return "", []
    audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
    model = WhisperModel(os.environ.get("WHISPER_MODEL", "base"), device="cpu", compute_type="int8")
    segs, _ = model.transcribe(audio, language=os.environ.get("WHISPER_LANG", "ru"), vad_filter=True, word_timestamps=True)
    segs = list(segs)
    words = [(w.start, w.end) for sg in segs for w in (sg.words or [])]
    return " ".join(sg.text.strip() for sg in segs).strip(), words


def quiet_time(t, words, dur, reach=1.5):
    """Ближайший к t момент тишины (≥0.25 с между словами): там обычно нет субтитров."""
    if not words:
        return t
    gaps = [(0.0, words[0][0])] + [(a[1], b[0]) for a, b in zip(words, words[1:])] + [(words[-1][1], dur)]
    best = None
    for a, b in gaps:
        if b - a < 0.25:
            continue
        c = min(max(t, a + 0.1), b - 0.1)
        if abs(c - t) <= reach and (best is None or abs(c - t) < abs(best - t)):
            best = c
    return round(float(best), 2) if best is not None else t


def ask_llm(times, frames, transcript, note):
    tok = (os.environ.get("CLOUDFLARE_API_TOKEN") or "").strip()
    acc = (os.environ.get("CLOUDFLARE_ACCOUNT_ID") or "").strip()
    if not tok or not acc:
        return None, "нет CLOUDFLARE_API_TOKEN / CLOUDFLARE_ACCOUNT_ID"
    text = (f"Подсказка от команды: {note}\n" if note else "") + \
        f"Расшифровка речи: {transcript[:2500] or '(речи нет, только музыка/звуки)'}\n" + \
        f"На раскадровке кадры 0–{len(frames) - 1}: " + ", ".join(f"№{i} — {t:.1f} с" for i, t in enumerate(times))
    content = [{"type": "text", "text": text},
               {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{contact_sheet(frames, times)}"}}]
    errors = []
    models = ([os.environ["LLM_MODEL"]] if os.environ.get("LLM_MODEL") else []) + CF_MODELS
    for model in models:
        body = {"model": model, "temperature": 0.8, "max_tokens": 1200,
                "response_format": {"type": "json_object"},
                "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": content}]}
        for _ in range(2):
            try:
                r = requests.post(CF_URL.format(acc=acc), json=body, timeout=150,
                                  headers={"Authorization": f"Bearer {tok}"})
            except requests.RequestException as e:
                errors.append(f"{model}: {e}")
                break
            if r.status_code == 400 and "response_format" in body:
                body.pop("response_format")
                continue
            if r.status_code in (401, 403):
                return None, "токену Cloudflare не хватает права Workers AI (Edit)"
            if r.status_code != 200:
                errors.append(f"{model}: HTTP {r.status_code} {r.text[:200]}")
                break
            try:
                raw = r.json()["choices"][0]["message"]["content"]
                raw = raw if isinstance(raw, str) else json.dumps(raw)
                m = re.search(r"\{.*\}", raw, re.S)
                data = json.loads(m.group(0) if m else raw)
                if not isinstance(data, dict) or not (data.get("description") or data.get("title")):
                    raise ValueError("пустой ответ")
                return data, model
            except Exception as e:
                errors.append(f"{model}: не JSON ({e}); ответ: {r.text[:200]!r}")
                break
    return None, "; ".join(errors)


def sharpness(img: Image.Image) -> float:
    g = img.convert("L").resize((270, 480))
    edges = g.filter(ImageFilter.FIND_EDGES)
    return ImageStat.Stat(edges).mean[0] * (0.3 + min(ImageStat.Stat(g).mean[0], 140) / 140)


def fallback(transcript, note, frames):
    first = re.split(r"(?<=[.!?…])\s+", transcript.strip())[0] if transcript else ""
    # Обрезок фразы на обложке хуже, чем ничего: без ИИ надпись только из подсказки к видео.
    title = note if note and len(note) <= 32 else ""
    best = max(range(1, len(frames)), key=lambda i: sharpness(frames[i])) if len(frames) > 1 else 0
    return {"series": note, "who": "", "about": transcript[:300],
            "title": title, "description": (first or note or "Чем, по-твоему, это кончится?") +
            "\nА ты бы что сделал? Пиши в комментах 👇", "hashtags": [], "cover_frame": best}


def split_tags(g):
    """ИИ иногда отдаёт все хештеги одной строкой: «#8бит #наука #физика» — это три хештега, а «в этом городе» — один."""
    for t in g:
        t = str(t)
        yield from (re.findall(r"#[^\s#,;]+", t) if t.count("#") > 1 else [t])


def norm_tags(*groups, limit=12):
    seen, out = set(), []
    for g in groups:
        for t in split_tags(g):
            t = re.sub(r"[^\w#]", "", str(t).strip().replace(" ", "_"))
            if not t:
                continue
            t = t if t.startswith("#") else "#" + t
            if t.lower() not in seen and len(t) > 1:
                seen.add(t.lower())
                out.append(t)
    return out[:limit]


def font(size):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_axes([900])
    except Exception:
        pass
    return f


def fit_cover(img: Image.Image) -> Image.Image:
    s = max(W / img.width, H / img.height)
    im = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))


def wrap(draw, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        cand = (cur + " " + w).strip()
        if draw.textlength(cand, font=f) <= maxw or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def make_cover(img: Image.Image, title: str, dest: str):
    """Кадр чуть крупнее, низ затемнён, надпись капсом в 1–3 строки: белая + последняя жёлтая.
    Всё внутри зоны 3:4 (y 240–1680) — так обложку режет сетка профиля. Затемнённый низ заодно
    прячет вшитые субтитры ролика."""
    from PIL import ImageEnhance
    im = fit_cover(img)
    # крупнее и выше: середина кадра (где обычно персонаж) уходит в центр зоны 3:4, низ — под надпись
    big = im.resize((int(W * 1.12), int(H * 1.12)), Image.LANCZOS)
    im = Image.new("RGB", (W, H), (0, 0, 0))
    im.paste(big.crop((int(W * 0.06), 160, int(W * 0.06) + W, min(big.height, 160 + H))), (0, 0))
    im = ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.08)).enhance(1.08)
    lines = [l.strip().upper().strip(" .«»\"") for l in re.split(r"\||\n", title or "") if l.strip()]
    if len(lines) == 1 and len(lines[0]) > 14:  # одна длинная строка → две по словам
        w = lines[0].split()
        k = max(1, len(w) // 2)
        lines = [" ".join(w[:k]), " ".join(w[k:])]
    if lines:
        shade = Image.new("L", (W, H), 0)
        sd = ImageDraw.Draw(shade)
        for y in range(H):
            a = 0 if y < 1060 else min(250, int(250 * ((y - 1060) / 170) ** 1.2))
            sd.line([(0, y), (W, y)], fill=a)
        im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, shade)
        d = ImageDraw.Draw(im)
        size = 150
        while size > 60:
            f = font(size)
            if all(d.textlength(l, font=f) <= 980 for l in lines):
                break
            size -= 4
        lh = int(size * 1.06)
        y = 1250 if len(lines) <= 2 else 1190
        for i, line in enumerate(lines):
            last = i == len(lines) - 1 and len(lines) > 1
            d.text((W // 2 + 0, y + 6), line, font=f, fill=(0, 0, 0), anchor="ma")
            d.text((W // 2, y), line, font=f, fill=(255, 213, 74) if last else (255, 255, 255), anchor="ma")
            y += lh
    im.save(dest, "JPEG", quality=92)
    return dest


def post_text(desc: str, tags) -> str:
    return f"{desc.strip()}\n\n{' '.join(tags)}".strip()


def send_result(chat, thread, cover, head_lines, tiktok_text):
    cap = "\n".join(head_lines) + "\n\n<b>Текст для TikTok</b> (нажми — скопируется):\n" + \
        f"<code>{tg.esc(tiktok_text)}</code>"
    if len(re.sub(r"<[^>]+>", "", cap)) <= 1000:
        m = tg.send_photo(chat, thread, cover, cap)
        m["_all_ids"] = [m["message_id"]]
        m["_sent_caption"] = cap
        return m
    short_cap = "\n".join(head_lines)[:1000]
    m = tg.send_photo(chat, thread, cover, short_cap)
    m2 = tg.send_text(chat, thread, f"<b>Текст для TikTok</b> (нажми — скопируется):\n<code>{tg.esc(tiktok_text)}</code>")
    m["_all_ids"] = [m["message_id"], m2["message_id"]]
    m["_sent_caption"] = short_cap
    return m


def analyze(video, note="", acc="main"):
    dur = duration(video)
    transcript, words = transcribe(video)
    times, frames = sample_frames(video, dur, words)
    log(f"видео {dur:.1f} с, кадры на {times}")
    log(f"речь: {transcript[:200]!r}")
    data, model = ask_llm(times, frames, transcript, note)
    if data is None:
        log(f"ИИ не ответил ({model}) — собираю без ИИ")
        err = model
        data, model = fallback(transcript, note, frames), None
        data["llm_error"] = err
    try:
        idx = int(data.get("cover_frame", 0))
    except (TypeError, ValueError):
        idx = 0
    idx = min(max(idx, 0), len(frames) - 1)
    # Кадр с обложки берём в полном размере.
    data["cover_frame"] = idx
    data["cover_sec"] = times[idx]
    a = accounts()[acc]
    if a.get("clean"):                       # Mogg City, 8BitAnim: #WinDrop допишет публикация с баннером; TikTok принимает до 5 хештегов
        tags = norm_tags([t for t in a["tags"] if "windrop" not in t.lower()], a.get("extra") or [], data.get("hashtags") or [], limit=5)
    else:
        tags = norm_tags(a["tags"], (os.environ.get("HASHTAGS") or "").split(), data.get("hashtags") or [])
    data["tiktok_text"] = post_text(str(data.get("description") or ""), tags)
    data["model"] = model
    return data, frames[idx]


BOT_API_LIMIT = 20 * 1024 * 1024


def download_video(file_id: str, size: int, dest: str) -> str:
    """До 20 МБ — обычным Bot API. Больше — через MTProto от имени того же бота (до 2 ГБ):
    нужны TG_API_ID и TG_API_HASH с my.telegram.org."""
    if size and size <= BOT_API_LIMIT:
        try:
            return tg.download(file_id, dest)
        except RuntimeError as e:
            if "too big" not in str(e).lower():
                raise
    api_id = (os.environ.get("TG_API_ID") or "").strip()
    api_hash = (os.environ.get("TG_API_HASH") or "").strip()
    if not api_id or not api_hash:
        raise RuntimeError("видео больше 20 МБ — Телеграм не даёт ботам такие файлы. "
                           "Загрузи его на Яндекс Диск, Google Диск или Dropbox и пришли ссылку")
    import asyncio
    from pyrogram import Client

    async def run():
        app = Client("farm-bot", api_id=int(api_id), api_hash=api_hash, bot_token=tg.token(),
                     in_memory=True, no_updates=True)
        async with app:
            return await app.download_media(file_id, file_name=dest)
    path = asyncio.run(run())
    if not path or not os.path.exists(path):
        raise RuntimeError("не удалось скачать видео через MTProto")
    log(f"скачано через MTProto: {os.path.getsize(path) / 1e6:.1f} МБ")
    return path


MAX_DOWNLOAD = 2000 * 1024 * 1024
UA = {"user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/131 Safari/537.36"}


def _direct_url(url: str) -> str:
    """Публичная ссылка облака → прямая ссылка на файл."""
    from urllib.parse import parse_qs, urlencode, urlparse, urlunparse
    u = urlparse(url)
    host = u.netloc.lower()
    if "yandex." in host or host.endswith("yadi.sk"):
        api = "https://cloud-api.yandex.net/v1/disk/public/resources"
        r = requests.get(api, params={"public_key": url, "limit": 200}, timeout=30)
        if r.status_code != 200:
            raise RuntimeError(f"Яндекс Диск не открыл ссылку ({r.status_code}) — проверь, что доступ открыт всем, у кого есть ссылка")
        meta = r.json()
        if meta.get("type") == "dir":
            vids = [i for i in meta.get("_embedded", {}).get("items", [])
                    if i.get("type") == "file" and (i.get("media_type") == "video" or str(i.get("mime_type", "")).startswith("video/"))]
            if not vids:
                raise RuntimeError("в папке на Яндекс Диске нет видео")
            vids.sort(key=lambda i: i.get("modified", ""), reverse=True)
            log(f"Яндекс Диск: папка, беру {vids[0].get('name')}")
            if vids[0].get("file"):
                return vids[0]["file"]
            r = requests.get(api + "/download", params={"public_key": url, "path": vids[0]["path"]}, timeout=30)
        else:
            r = requests.get(api + "/download", params={"public_key": url}, timeout=30)
        r.raise_for_status()
        return r.json()["href"]
    if "drive.google.com" in host:
        m = re.search(r"/d/([\w-]{10,})", u.path) or re.search(r"(?:^|&)id=([\w-]{10,})", u.query)
        if not m:
            raise RuntimeError("не понял ссылку Google Диска — нужна ссылка на сам файл, не на папку")
        return f"https://drive.usercontent.google.com/download?id={m.group(1)}&export=download&confirm=t"
    if "dropbox" in host:
        q = parse_qs(u.query)
        q.pop("dl", None)
        q["dl"] = ["1"]
        return urlunparse(u._replace(query=urlencode(q, doseq=True)))
    return url


def _has_video(path: str) -> bool:
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_type",
                        "-of", "csv=p=0", path], capture_output=True, text=True)
    return "video" in r.stdout


def download_url(url: str, dest: str) -> str:
    """Видео по ссылке: Яндекс Диск, Google Диск, Dropbox, прямая ссылка; если не вышло — yt-dlp."""
    err = None
    try:
        src = _direct_url(url)
        with requests.get(src, stream=True, timeout=60, headers=UA, allow_redirects=True) as r:
            r.raise_for_status()
            if "text/html" in r.headers.get("content-type", ""):
                raise RuntimeError("по ссылке страница, а не файл")
            got = 0
            with open(dest, "wb") as f:
                for chunk in r.iter_content(1 << 20):
                    got += len(chunk)
                    if got > MAX_DOWNLOAD:
                        raise RuntimeError("файл больше 2 ГБ")
                    f.write(chunk)
        if _has_video(dest):
            log(f"скачано по ссылке: {os.path.getsize(dest) / 1e6:.1f} МБ")
            return dest
        err = "по ссылке не видео"
    except RuntimeError as e:
        if "Яндекс Диск" in str(e) or "Google Диска" in str(e) or "нет видео" in str(e) or "2 ГБ" in str(e):
            raise
        err = str(e)
    except requests.RequestException as e:
        err = str(e)
    log(f"прямое скачивание не вышло ({err}) — пробую yt-dlp")
    import yt_dlp
    tmpl = os.path.join(os.path.dirname(dest), "dl.%(ext)s")
    try:
        with yt_dlp.YoutubeDL({"outtmpl": tmpl, "format": "best[ext=mp4]/best", "quiet": True,
                               "noplaylist": True, "max_filesize": MAX_DOWNLOAD}) as ydl:
            ydl.download([url])
    except Exception as e:  # noqa: BLE001
        raise RuntimeError(f"не смог скачать видео по ссылке — проверь, что доступ открыт по ссылке ({str(e)[:120]})")
    got = [f for f in glob.glob(os.path.join(os.path.dirname(dest), "dl.*")) if _has_video(f)]
    if not got:
        raise RuntimeError("по ссылке не нашлось видео — проверь, что доступ открыт по ссылке")
    log(f"скачано через yt-dlp: {os.path.getsize(got[0]) / 1e6:.1f} МБ")
    return got[0]


class NotPosted(RuntimeError):
    """Публикация не вышла, и ролик точно не ушёл в TikTok. again — сбой разовый, повтор имеет смысл."""

    def __init__(self, text: str, again: bool = False):
        super().__init__(text)
        self.again = again


def _steady(send, tries: int = 3):
    """Запрос с повторами: обрыв связи, 5xx и 429 бывают разовыми. Только для того, что не страшно сделать дважды (сам пост так не шлём)."""
    import time
    for i in range(tries):
        try:
            r = send()
            if getattr(r, "status_code", 200) < 500 and getattr(r, "status_code", 200) != 429 or i == tries - 1:
                return r
        except requests.RequestException:
            if i == tries - 1:
                raise
        time.sleep(3 * (i + 1))


def _refusal(err: str | None, base: str, hdr: dict, acc_id: str, user: str) -> RuntimeError:
    """Отказ TikTok понятными словами. «banned from making posts» бывает разовым: 24.12.2026 пост в @shm_project получил такой ответ,
    а через 20 минут TikTok отвечал, что постить можно. Поэтому сразу переспрашиваем (только чтение, сам бот не повторяет публикацию)."""
    if not re.search(r"banned from (making )?post", err or "", re.I):
        return NotPosted(f"Zernio TikTok FAILED: {err or 'причина не указана'}")
    try:
        r = requests.get(f"{base}/accounts/{acc_id}/tiktok/creator-info", headers=hdr, timeout=30)
        can = (r.json().get("creator") or {}).get("canPostMore") if r.ok else None
    except Exception:  # noqa: BLE001
        can = None
    head = f"TikTok не принял пост и ответил, что @{user} запрещено публиковать."
    if can:
        return NotPosted(f"{head} Я переспросил: теперь отвечает, что можно.", again=True)
    if can is None:
        return NotPosted(f"{head} Перепроверить не вышло. Попробуй ещё раз через полчаса или выложи ролик с телефона.")
    return NotPosted(f"{head} И на повторную проверку тоже. Открой в приложении TikTok «Проверку аккаунта» и уведомления, а через бота попробуй завтра.")


def zernio_publish(video_path: str, cover_path: str, caption: str, cover_ms: int = 1500, item_id: str = "", ad: bool = True, ai: bool = True,
                   acc: str | None = None, before_post=None) -> dict:
    """Публикует видео и обложку в TikTok через бесплатный API Zernio (zernio.com/api/v1).

    ad — пометка TikTok «рекламный контент». Снимать можно, только если рекламы нет ни в видео, ни в подписи:
    хештег с названием бренда TikTok тоже считает рекламой.
    ai — пометка «создано ИИ». TikTok требует её для реалистичных картинок, видео и звука; для рисованных мультиков — по желанию.
    Снять её с уже вышедшего видео нельзя, а TikTok может поставить её и сам.
    before_post — вызывается перед самой отправкой, когда файлы уже загружены: последняя точка, где публикацию можно остановить исключением."""
    import time
    name = item_id or os.path.basename(video_path)
    api_key, acc_id = zernio_target(name, acc)
    base = zernio_base()
    hdr = {"Authorization": f"Bearer {api_key}"}
    caption = retag(caption, name, acc)      # чужой хештег не уйдёт ни с какой дороги
    log(f"Zernio: аккаунт {acc_id} (@{account(name, acc)['username']})")

    def _upload(local_file: str, ctype: str) -> str:
        pr = _steady(lambda: requests.post(f"{base}/media/presign", headers=hdr, timeout=30,
                                           json={"filename": os.path.basename(local_file), "contentType": ctype}))
        if not pr.ok:
            raise RuntimeError(f"Zernio /media/presign: HTTP {pr.status_code} {pr.text[:180]}")
        pj = pr.json()
        up_url = pj.get("uploadUrl") or (pj.get("data") or {}).get("uploadUrl")
        pub_url = pj.get("publicUrl") or (pj.get("data") or {}).get("publicUrl")
        if not up_url or not pub_url:
            raise RuntimeError("Zernio /media/presign не вернул uploadUrl/publicUrl")

        def send():
            with open(local_file, "rb") as fh:
                return requests.put(up_url, data=fh, headers={"Content-Type": ctype}, timeout=300)
        put = _steady(send)
        if not put.ok:
            raise RuntimeError(f"Zernio upload PUT: HTTP {put.status_code} {put.text[:180]}")
        return pub_url

    video_url = _upload(video_path, "video/mp4")
    cover_url = None
    if cover_path and os.path.exists(cover_path):
        try:
            cover_url = _upload(cover_path, "image/jpeg")
        except Exception as e:  # noqa: BLE001
            log(f"Zernio обложка не загрузилась ({e}), пойдёт кадр из видео")

    tt_settings = {
        "privacy_level": (os.environ.get("ZERNIO_PRIVACY") or "PUBLIC_TO_EVERYONE").strip(),
        "allow_comment": True, "allow_duet": True, "allow_stitch": True,
        "video_cover_timestamp_ms": int(cover_ms),
        "video_made_with_ai": bool(ai),
        "commercialContentType": ("none" if not ad else
                                  "brand_content" if os.environ.get("SPONSOR_THIRD_PARTY") == "1" else "brand_organic"),
        "content_preview_confirmed": True, "express_consent_given": True,
    }
    if cover_url:
        tt_settings["video_cover_image_url"] = cover_url

    if before_post:
        before_post()
    cr = requests.post(f"{base}/posts", headers=hdr, timeout=60, json={
        "content": caption[:2200],
        "mediaItems": [{"type": "video", "url": video_url}],
        "platforms": [{"platform": "tiktok", "accountId": acc_id}],
        "tiktokSettings": tt_settings,
        "publishNow": True,
    })
    if not cr.ok:
        text = f"Zernio /posts: HTTP {cr.status_code} {cr.text[:200]}"
        raise NotPosted(text, again=cr.status_code == 429) if cr.status_code < 500 else RuntimeError(text)      # после 5xx пост мог и создаться

    def _inspect(obj: dict) -> tuple[str, str, str | None, str | None]:
        post = obj.get("post") or obj
        pid = str(post.get("_id") or post.get("id") or "")
        pls = post.get("platforms") or []
        pl = next((x for x in pls if str(x.get("platform") or "").lower() == "tiktok"), pls[0] if pls else {})
        st = str(pl.get("status") or post.get("status") or "unknown").lower()
        url = pl.get("platformPostUrl")
        err = (pl.get("error") or {}).get("message") or pl.get("errorMessage")
        return pid, st, url, err

    pid, st, post_url, err = _inspect(cr.json())
    if st == "failed":
        raise _refusal(err, base, hdr, acc_id, account(name, acc)['username'])
    for _ in range(20):
        if st == "published" or not pid:
            break
        time.sleep(6)
        try:
            chk = requests.get(f"{base}/posts/{pid}", headers=hdr, timeout=30)
        except requests.RequestException:      # пост уже создан, обрыв на проверке статуса — не провал публикации
            continue
        if chk.ok:
            pid, st, post_url, err = _inspect(chk.json())
            if st == "failed":
                raise _refusal(err, base, hdr, acc_id, account(name, acc)['username'])
    return {"publishId": pid, "status": st, "postUrl": post_url}


def is_external_source(chat, thread) -> bool:
    """Тема другой группы подключена командой /farmhere (список — bot/sources.json)."""
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bot", "sources.json")
    try:
        lst = json.load(open(path, encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return False
    return any(str(x.get("chat_id")) == str(chat) and (not x.get("forum") or str(x.get("thread_id") or "") == str(thread or ""))
               for x in lst)


def run_telegram(payload_json: str):
    p = json.loads(payload_json)
    chat, src_thread = p.get("chat_id"), p.get("thread_id")
    want_chat = (os.environ.get("TG_CHAT_ID") or "").strip()
    external = bool(want_chat) and str(chat) != want_chat
    if external and not is_external_source(chat, src_thread):
        log("видео не из нашей группы и не из подключённой темы (/farmhere) — пропускаю")
        return
    # Карточка серии всегда в «Описание» группы фермы; из внешней темы туда же + готовый результат в саму тему.
    out_chat = int(want_chat) if external else chat
    out_thread = (os.environ.get("TG_TOPIC_DESC") or "").strip() or (None if external else src_thread)
    ack, ack_chat = p.get("ack_id"), p.get("ack_chat") or chat      # ack_chat — ролик прислали кнопкой «В ферму» из лички (bot/uniq.js)
    raw_note = (p.get("note") or "").strip()
    want_post = bool(re.match(r"^(/post|пост|опубликовать)\b", raw_note, re.I))
    clean_note = re.sub(r"^(/post|пост|опубликовать)\b[\s:—-]*", "", raw_note, flags=re.I).strip()
    work = tempfile.mkdtemp()
    try:
        if p.get("url"):
            video = download_url(p["url"], os.path.join(work, "in.mp4"))
        else:
            video = download_video(p["file_id"], int(p.get("file_size") or 0), os.path.join(work, "in.mp4"))
        # Аккаунт: у темы «Maker.GPT analytics» — 8BitAnim; «8 бит» в имени файла или подписи — тоже он; остальное — основной. Сменить можно на панели
        acc = p.get("account") if p.get("account") in accounts() else account_key("", f"{p.get('file_name') or ''} {raw_note}")
        hint = HINTS.get(acc, "") + clean_note
        data, frame = analyze(video, hint, acc)
        head_acc = f"👤 Аккаунт: {accounts()[acc]['name']}" if acc != "main" else ""
        cover = make_cover(frame, str(data.get("title") or ""), os.path.join(work, "cover.jpg"))
        head = [f"🎬 <b>{tg.esc(str(data.get('title') or '').replace('|', ' '))}</b>"]
        if data.get("series"):
            head.append(f"📺 {tg.esc(data['series'])}")
        if data.get("who"):
            head.append(f"👥 {tg.esc(data['who'])}")
        if data.get("about"):
            head.append(f"📖 {tg.esc(data['about'])}")
        if head_acc:
            head.append(tg.esc(head_acc))
        if external:
            head.append("📥 Прислано из подключённой темы другой группы")
        if p.get("message_id") and ack_chat == chat:
            head.append(f'🎞 <a href="{tg.msg_link(chat, src_thread, p["message_id"])}">исходник</a>'
                        + ("" if data.get("model") else f" · ⚠️ без ИИ: {tg.esc(str(data.get('llm_error'))[:150])}"))
        post_note = ""
        if want_post:
            try:
                zr = zernio_publish(video, cover, data["tiktok_text"], acc=acc)
                link = f' (<a href="{tg.esc(zr["postUrl"])}">открыть пост</a>)' if zr.get("postUrl") else ""
                head.insert(0, f"✅ <b>ЗАГРУЖЕНО В TIKTOK</b>{link}")
                post_note = " и загружено в TikTok"
                if p.get("message_id"):
                    tg.react(chat, p["message_id"])
            except Exception as ze:  # noqa: BLE001
                head.append(f"⚠️ Автопостинг Zernio не прошёл: <code>{tg.esc(str(ze)[:200])}</code>")
        else:
            item_id = (f"{acc}_{'x' if external else 't' if acc == 'surv' else ''}{p.get('message_id') or int(time.time())}" if acc in HINTS else
                       f"tgx_{p.get('message_id')}" if external else f"{'tg' if ack_chat == chat else 'uq'}_{p.get('message_id') or int(time.time())}")
            if accounts()[acc].get("folder") and gdrive.enabled():      # 8-бит истории сразу кладём в свою папку на Диске
                try:
                    dn = gdrive.output_name(item_id, str(data.get("title") or "").replace("|", " "))
                    dr = gdrive.upload(video, accounts()[acc]["folder"], dn, data["tiktok_text"])
                    head.append(f'📁 <a href="{tg.esc(dr["url"])}">Google Диск · {tg.esc(accounts()[acc]["folder"])}</a>')
                except Exception as de:  # noqa: BLE001 — Диск не должен ломать карточку
                    log(f"Google Диск: {de}")
            head.append("🎙 <b>В TikTok:</b> поставь 👍 — появятся кнопки публикации (если озвучка уже есть), или ответь голосовым для говорящей обложки")
        if external:
            # в ферму — с самим видео (в группе фермы его нет), в исходную тему — обложка и текст
            m = send_album(out_chat, out_thread, video, cover, head, data["tiktok_text"])
            ext_head = [h for h in head if not h.startswith(("🎙", "📥", "🎞"))]
            # Из темы, откуда видео идут без вопроса, ответ — одной строкой, без обложки и текста
            ext_m = None if p.get("quiet") else send_result(chat, src_thread, cover, ext_head, data["tiktok_text"])
        else:
            m = send_album(chat, out_thread, video, cover, head, data["tiktok_text"]) if p.get("url") or p.get("album") else send_result(chat, out_thread, cover, head, data["tiktok_text"])
        if not want_post:
            try:
                voice_stage.save_staged(m.get("_all_ids") or [m["message_id"]], item_id, video, cover,
                                        data["tiktok_text"], str(data.get("title") or "").replace("|", " "),
                                        caption_msg_id=m["message_id"], sent_caption=m.get("_sent_caption") or "", account=acc)
            except Exception as se:  # noqa: BLE001
                log(f"voice_stage: {se}")
        if ack and external:
            back = f'<a href="{tg.msg_link(chat, src_thread, ext_m["message_id"])}">текст, хештеги и обложка</a> · ' if ext_m else ""
            tg.edit_text(chat, ack, f'✅ Готово{post_note}: {back}<a href="{tg.msg_link(out_chat, out_thread, m["message_id"])}">карточка в ферме</a>')
        elif ack:
            tg.edit_text(ack_chat, ack, f'✅ Готово{post_note}: <a href="{tg.msg_link(chat, out_thread, m["message_id"])}">описание и обложка</a>')
        log(json.dumps({k: v for k, v in data.items() if k != "tiktok_text"}, ensure_ascii=False))
    except Exception as e:
        if ack:
            tg.edit_text(ack_chat, ack, f"❌ Не вышло: {tg.esc(str(e)[:300])}")
        raise


TG_LIMIT = 49 * 1024 * 1024  # Bot API принимает до 50 МБ


def telegram_copy(video: str) -> str:
    """Копия ролика для чата, которая влезает в лимит бота. Размер кадра и длина не меняются."""
    dur, out = max(1.0, duration(video)), os.path.splitext(video)[0] + ".tg.mp4"
    for mb in (45, 40):
        br = int(mb * 8 * 1024 * 1024 / dur) - 140_000
        ff("-i", video, "-c:v", "libx264", "-preset", "veryfast", "-b:v", str(br), "-maxrate", str(int(br * 1.3)),
           "-bufsize", str(br * 2), "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out)
        log(f"копия для чата: {os.path.getsize(video) / 1e6:.0f} → {os.path.getsize(out) / 1e6:.0f} МБ")
        if os.path.getsize(out) <= TG_LIMIT:
            return out
    return video


def send_album(chat, thread, video, cover, head_lines, tiktok_text):
    """Одно сообщение: альбом из видео и обложки, подпись — заголовок и текст для TikTok (нажми — скопируется)."""
    if os.path.getsize(video) > TG_LIMIT:
        video = telegram_copy(video)  # в чат — лёгкая копия, на публикацию идёт исходник из voice-staging
    size = os.path.getsize(video)
    if size > TG_LIMIT:
        head_lines = head_lines + [f"⚠️ Видео {size / 1e6:.0f} МБ — больше лимита бота 50 МБ, забери его в GitHub → Actions → farm → Artifacts"]
        return send_result(chat, thread, cover, head_lines, tiktok_text)
    body = "\n\n<b>Текст для TikTok</b> (нажми — скопируется):\n" + f"<code>{tg.esc(tiktok_text)}</code>"
    visible = lambda h: len(re.sub(r"<[^>]+>", "", h))  # noqa: E731
    cap = "\n".join(head_lines) + body
    if visible(cap) > 1024:
        cap = head_lines[0] + body
    extra = None
    if visible(cap) > 1024:  # текст не влез в подпись альбома — отдельным сообщением следом
        cap, extra = "\n".join(head_lines)[:1000], body.strip()
    media = [
        {"type": "video", "media": "attach://video", "cover": "attach://vcover", "caption": cap, "parse_mode": "HTML",
         "supports_streaming": True, "width": 1080, "height": 1920, "duration": int(round(duration(video)))},
        {"type": "photo", "media": "attach://cover"},
    ]
    try:
        with open(video, "rb") as fv, open(cover, "rb") as fc, open(cover, "rb") as fvc:
            m = tg.call("sendMediaGroup", files={"video": fv, "cover": fc, "vcover": fvc},
                        chat_id=chat, message_thread_id=thread, media=media)
    except RuntimeError as e:  # если Телеграм не принял обложку превью у видео — без неё
        log(f"альбом с обложкой превью не ушёл ({e}) — шлю без неё")
        media[0].pop("cover", None)
        with open(video, "rb") as fv, open(cover, "rb") as fc:
            m = tg.call("sendMediaGroup", files={"video": fv, "cover": fc},
                        chat_id=chat, message_thread_id=thread, media=media)
    all_ids = [x["message_id"] for x in m] if isinstance(m, list) else ([m["message_id"]] if isinstance(m, dict) and "message_id" in m else [])
    if extra:
        ex_msg = tg.send_text(chat, thread, extra)
        if isinstance(ex_msg, dict) and "message_id" in ex_msg:
            all_ids.append(ex_msg["message_id"])
    first = m[0] if isinstance(m, list) and m else m
    if isinstance(first, dict):
        first["_all_ids"] = all_ids
        first["_sent_caption"] = cap
    return first


def run_farm(outdir: str):
    chat = (os.environ.get("TG_CHAT_ID") or "").strip()
    thread = (os.environ.get("TG_TOPIC_DESC") or "").strip()
    if not chat or not (os.environ.get("TG_BOT_TOKEN") or "").strip():
        log("Телеграм не настроен (нет TG_BOT_TOKEN или TG_CHAT_ID) — пропускаю")
        return
    for meta_path in sorted(glob.glob(os.path.join(outdir, "*.tg.json"))):
        meta = json.load(open(meta_path, encoding="utf-8"))
        video = os.path.join(outdir, f"{meta['id']}.mp4")
        cover = meta.get("cover")
        if not cover or not os.path.exists(cover):
            cover = make_cover(frame_at(video, float(meta.get("coverSec", 1))), "",
                               os.path.join(outdir, f"{meta['id']}.frame-cover.jpg"))
        mode = meta.get("mode")
        post_url = (meta.get("postUrl") or "").strip()
        zernio_msg = "✅ <b>ЗАГРУЖЕНО В TIKTOK</b>" + (f' (<a href="{tg.esc(post_url)}">открыть</a>)' if post_url else "")
        where = {"inbox": "📥 черновик: TikTok → Входящие → Системные уведомления",
                 "telegram": "🎙 В TikTok: поставь 👍 — появятся кнопки публикации (если озвучка уже есть), или ответь голосовым для говорящей обложки",
                 "zernio": zernio_msg}.get(mode, "✅ <b>ЗАГРУЖЕНО В TIKTOK</b>")
        title_prefix = "✅ 🎬" if mode in ("zernio", "direct") else "🎬"
        head = [f"{title_prefix} <b>{tg.esc(meta.get('title') or meta['id'])}</b>", where, f"🆔 {tg.esc(meta['id'])}"]
        if meta.get("drive"):
            head.append(f'📁 <a href="{tg.esc(meta["drive"])}">Google Диск</a>')
        if meta.get("postError"):
            head.append(f"⚠️ Автопостинг не прошёл: <code>{tg.esc(str(meta['postError']))}</code>")
        if os.path.exists(video):
            sent = send_album(chat, thread, video, cover, head, meta["caption"])
            if mode == "telegram":
                try:
                    voice_stage.save_staged(sent.get("_all_ids") or [sent["message_id"]], meta["id"], video, cover,
                                            meta["caption"], meta.get("title") or meta["id"],
                                            caption_msg_id=sent["message_id"], sent_caption=sent.get("_sent_caption") or "")
                except Exception as se:  # noqa: BLE001
                    log(f"voice_stage: {se}")
        else:
            send_result(chat, thread, cover, head, meta["caption"])
        os.remove(meta_path)
        log(f"отправлено в Телеграм: {meta['id']}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--payload")
    ap.add_argument("--farm")
    ap.add_argument("--video")
    ap.add_argument("--note", default="")
    ap.add_argument("--selftest", help="загрузить это видео ботом в тему «Описание» и разобрать его")
    ap.add_argument("--out", default="out/describe")
    a = ap.parse_args()
    if a.selftest:
        chat, thread = os.environ["TG_CHAT_ID"].strip(), (os.environ.get("TG_TOPIC_DESC") or "").strip() or None
        with open(a.selftest, "rb") as fh:
            m = tg.call("sendVideo", files={"video": fh}, chat_id=chat, message_thread_id=thread,
                        caption="🧪 Проверка бота: разбираю это видео")
        run_telegram(json.dumps({"chat_id": int(chat), "thread_id": int(thread) if thread else None,
                                 "message_id": m["message_id"], "file_id": m["video"]["file_id"], "note": a.note}))
    elif a.payload:
        run_telegram(a.payload)
    elif a.farm:
        run_farm(a.farm)
    elif a.video:
        os.makedirs(a.out, exist_ok=True)
        data, frame = analyze(a.video, a.note)
        make_cover(frame, str(data.get("title") or ""), os.path.join(a.out, "cover.jpg"))
        json.dump(data, open(os.path.join(a.out, "result.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(json.dumps(data, ensure_ascii=False, indent=1))
        # Для самопроверки в Actions: результат видно в аннотациях запуска.
        if os.environ.get("GITHUB_ACTIONS"):
            short = json.dumps({k: data.get(k) for k in ("model", "llm_error", "title", "who", "about", "cover_frame", "tiktok_text")}, ensure_ascii=False)
            print(f"::notice title=describe::{short.replace(chr(10), ' ')}")
    else:
        ap.error("нужен --payload, --farm или --video")


if __name__ == "__main__":
    main()
