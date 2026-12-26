#!/usr/bin/env python3
"""Уникализация ролика: новые метаданные, субтитры по голосу, очень тихая музыка, залипалка на нижние 35 % кадра.

Из бота (воркфлоу tg-uniq):   uniq.py --payload '<client_payload>'
Проверка на файле, без чата:  uniq.py --video in.mp4 --out out.mp4 [--opts s1m1z1k1] [--words words.json]

opts: s — субтитры 0/1; m — музыка 0 нет, 1 спокойная, 2 напряжённая, 3 весёлая; z — залипалка 0 нет, 1 кольца, 2 дуги, 3 шарики, 4 случайная;
      k — кадр 1 крупно, 0 целиком. Залипалку рисует scripts/strip.c: чужого видео в ней нет, каждый запуск — новый рисунок и цвета.
Берём только то, что владелец сам прислал ссылкой: облако, прямую ссылку на файл, ролик своего аккаунта (config/tiktok-accounts.json).
К сериям фермы и автопубликации отношения не имеет: запускается только из bot/uniq.js."""
import argparse
import glob
import json
import os
import random
import re
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tt_accounts import accounts  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, "assets", "fonts", "Montserrat-ExtraBold.ttf")
W, H, STRIP = 1080, 1920, 672                      # залипалка: 672 / 1920 = 35 % кадра
QUIET = 26                                         # на сколько дБ музыка тише голоса
MAX_SEC = 300
MUSIC = {1: ("спокойная", "calm_*.mp3"), 2: ("напряжённая", "horror_ambient_*.mp3"), 3: ("весёлая", "comedy_sitcom_*.mp3")}
KINDS = {1: "кольца", 2: "дуги", 3: "шарики"}


def log(*a):
    print(*a, flush=True)


def run(*args, **kw):
    r = subprocess.run([str(a) for a in args], capture_output=True, **kw)
    if r.returncode:
        raise RuntimeError(f"{os.path.basename(str(args[0]))}: {r.stderr.decode(errors='replace').strip()[-400:]}")
    return r


def probe(path: str) -> dict:
    j = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path).stdout)
    v = next((s for s in j["streams"] if s["codec_type"] == "video" and not (s.get("disposition") or {}).get("attached_pic")), None)
    if not v:
        raise RuntimeError("в файле нет видео")
    a, b = (int(x) for x in (v.get("avg_frame_rate") or "0/1").split("/"))
    w, h = int(v["width"]), int(v["height"])
    rot = next((abs(int(float(d["rotation"]))) for d in v.get("side_data_list") or [] if "rotation" in d), 0)
    if rot in (90, 270):
        w, h = h, w
    return {"w": w, "h": h, "fps": a / b if b and a else 30.0, "dur": float(j["format"].get("duration") or v.get("duration") or 0),
            "audio": any(s["codec_type"] == "audio" for s in j["streams"])}


def loudness(path: str, ss: float = 0, t: float = 0) -> float | None:
    """Громкость дорожки, LUFS. None — тишина или звука нет."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *(["-ss", str(ss)] if ss else []), *(["-t", str(t)] if t else []), "-i", path, "-vn", "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m and float(m[-1]) > -60 else None


def words(video: str) -> list[tuple[float, float, str]]:
    """Слова речи с временем: [(начало, конец, слово)]. Модель — UNIQ_MODEL (large-v3-turbo)."""
    import numpy as np
    from faster_whisper import WhisperModel
    raw = run("ffmpeg", "-v", "error", "-i", video, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-").stdout
    if not raw:
        return []
    audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
    name = os.environ.get("UNIQ_MODEL") or "large-v3-turbo"
    model = WhisperModel(name, device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)
    segs, info = model.transcribe(audio, language=os.environ.get("UNIQ_LANG") or None, vad_filter=True, word_timestamps=True, beam_size=5, condition_on_previous_text=False)
    out = [(float(w.start), float(w.end), w.word.strip()) for s in segs if s.no_speech_prob < .8 for w in s.words or [] if w.word.strip()]
    log(f"речь: язык {info.language}, слов {len(out)}, модель {name}")
    return out


# ---------- субтитры ----------
def chunks(ws: list, most: int = 3, chars: int = 17) -> list[list]:
    """Слова → титры: до трёх слов, перенос на паузе и в конце фразы. Дефисные хвосты («что-то») whisper отдаёт отдельно — приклеиваем."""
    glued = []
    for a, b, w in ws:
        if glued and w.startswith("-") and len(w) > 1:
            glued[-1] = (glued[-1][0], b, glued[-1][2] + w)
        elif re.search(r"\w", w):
            glued.append((a, b, w))
    out = []
    for w in glued:
        cur = out[-1] if out else None
        full = not cur or len(cur) >= most or len(" ".join(x[2] for x in cur)) + 1 + len(w[2]) > chars or w[0] - cur[-1][1] > .5 or re.search(r"[.!?…]$", cur[-1][2])
        out.append([w]) if full else cur.append(w)
    return out


def ass(ws: list, y: int, hot: str = "00D7FF") -> str:
    """Титры ASS: крупно, белым, с чёрной обводкой; звучащее слово — цветом hot (BGR)."""
    font, size = ImageFont.truetype(FONT, 100), 92

    def ts(t):
        t = max(0, round(t * 100))
        return f"{t // 360000}:{t // 6000 % 60:02d}:{t // 100 % 60:02d}.{t % 100:02d}"
    clean = lambda w: re.sub(r"[^\w\-?!%₽$+№]+", "", w, flags=re.U).strip("-").upper()  # noqa: E731
    head = (f"[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\n"
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
            f"Style: T,Montserrat ExtraBold,{size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,7,3,5,40,40,40,1\n\n"
            "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    rows, cs = [], [[(a, b, clean(w)) for a, b, w in c] for c in chunks(ws)]
    cs = [[x for x in c if x[2]] for c in cs]
    cs = [c for c in cs if c]
    for i, c in enumerate(cs):
        nxt = cs[i + 1][0][0] if i + 1 < len(cs) else 1e9
        end = nxt if nxt - c[-1][1] < .4 else c[-1][1] + .18                  # короткую паузу титр не мигает
        line = " ".join(x[2] for x in c)
        fs = min(size, int(size * 960 / max(1, font.getlength(line) * size / 100)))
        for k, (a, b, _) in enumerate(c):
            t0, t1 = a if k else c[0][0], c[k + 1][0] if k + 1 < len(c) else end
            if t1 - t0 < .02:
                continue
            pop = r"\fscx86\fscy86\t(0,80,\fscx100\fscy100)" if not k else ""
            body = " ".join((rf"{{\c&H{hot}&}}{x[2]}{{\c&HFFFFFF&}}" if j == k else x[2]) for j, x in enumerate(c))
            rows.append(f"Dialogue: 0,{ts(t0)},{ts(t1)},T,,0,0,0,,{{\\pos({W // 2},{y})\\fs{fs}{pop}}}{body}")
    return head + "\n".join(rows) + "\n"


# ---------- залипалка ----------
def strip_bin(work: str) -> tuple[str, str]:
    """Собирает генератор и рисует ему цифры. Возвращает пути к программе и цифрам."""
    exe, dig = os.path.join(work, "strip"), os.path.join(work, "digits.pgm")
    run("gcc", "-O3", "-march=native", "-ffast-math", "-fopenmp", os.path.join(ROOT, "scripts", "strip.c"), "-o", exe, "-lm")
    f = ImageFont.truetype(FONT, 200)
    w, (_, top, _, bot) = int(max(f.getlength(c) for c in "0123456789")) + 4, f.getbbox("0123456789")
    im = Image.new("L", (w * 11, bot - top + 4))
    d = ImageDraw.Draw(im)
    for i, c in enumerate("0123456789×"):
        d.text((w * i + w / 2 - f.getlength(c) / 2, 2 - top), c, font=f, fill=255)
    im.save(dig)
    return exe, dig


# ---------- кадр ----------
def burnt(video: str, ws: list) -> tuple[float, float] | None:
    """Вшитые титры: (верх, низ) полосы в долях высоты или None. Титр меняется ровно в начале слова, остальной кадр об этом не знает:
    ищем узкую полосу строк, где перемен на началах слов намного больше, чем в паузах."""
    if len(ws) < 10:
        return None
    try:
        import numpy as np
        w, h, fps = 136, 240, 15
        raw = run("ffmpeg", "-v", "error", "-i", video, "-t", "90", "-vf", f"fps={fps},scale={w}:{h},format=gray", "-f", "rawvideo", "-").stdout
        fr = np.frombuffer(raw, np.uint8)[: len(raw) // (w * h) * w * h].reshape(-1, h, w)
        mid = fr[:, :, w // 10: -w // 10].astype(np.int16)
        d = np.stack([np.abs(mid[i + 1] - mid[i]).mean(1) for i in range(len(mid) - 1)]).astype(np.float32)      # кадр × строка
        on = np.array([a for a, _, _ in ws if a < len(d) / fps - .3])

        def peak(ts):
            return np.array([d[max(0, int((t - .10) * fps)): int((t + .17) * fps) + 1].max(0) for t in ts])
        rest = [t for t in np.arange(.3, len(d) / fps - .3, .07) if np.abs(on - t).min() > .26]
        if len(on) < 10 or len(rest) < 12:
            return None
        k = (np.median(peak(on), 0) + .8) / (np.median(peak(rest), 0) + .8)
        k = np.convolve(k, np.ones(5) / 5, "same")
        hot = k > max(2.2, 1.7 * float(np.median(k)))
        if not hot.any():
            return None
        y = int(np.where(hot, k, 0).argmax())
        a = b = y
        while a > 0 and k[a - 1] > 1.5 * float(np.median(k)):
            a -= 1
        while b < h - 1 and k[b + 1] > 1.5 * float(np.median(k)):
            b += 1
        return (a / h, (b + 1) / h) if 3 <= b - a + 1 <= h * .22 else None
    except Exception as ex:  # noqa: BLE001 — не разобрали, значит, считаем, что титров нет
        log(f"титры в ролике: {ex}")
        return None


def busy_top(video: str, p: dict, part: float, keep: tuple[float, float] | None = None) -> float:
    """Где резать высокий кадр: доля высоты сверху, с которой окно part захватывает больше всего деталей и движения. Чуть тянет к верху: там лица.
    keep — полоса вшитых титров: она должна поместиться целиком."""
    try:
        import cv2
        import numpy as np
        h = 192
        raw = run("ffmpeg", "-v", "error", "-i", video, "-vf", f"fps={min(4, 60 / max(p['dur'], 1)):.4f},scale=108:{h},format=gray", "-f", "rawvideo", "-").stdout
        fr = np.frombuffer(raw, np.uint8)[: len(raw) // (108 * h) * 108 * h].reshape(-1, h, 108).astype(np.float32)
        if len(fr) < 3:
            return (1 - part) * .4
        det = np.mean([np.abs(cv2.Laplacian(f, cv2.CV_32F)).mean(1) for f in fr], 0)
        mov = np.abs(np.diff(fr, axis=0)).mean((0, 2))
        e = det / (det.sum() + 1e-6) + mov / (mov.sum() + 1e-6)
        n = int(h * part)
        pos = np.arange(h - n + 1)
        s = np.convolve(e, np.ones(n), "valid") * (1 - .25 * np.abs(pos / max(1, h - n) - .35))
        if keep and keep[1] - keep[0] < part - .06:
            lo, hi = (keep[1] + .022) * h - n, (keep[0] - .022) * h
            s = np.where((pos >= min(lo, h - n)) & (pos <= max(hi, 0)), s, 0)
        return float(pos[int(s.argmax())]) / h
    except Exception as ex:  # noqa: BLE001 — не вышло посмотреть, режем по умолчанию
        log(f"кадр: {ex}")
        return (1 - part) * .4


def picture(p: dict, ah: int, big: bool, top: float) -> str:
    """Фильтр: кадр источника → 1080×ah. big — крупно, с обрезкой; иначе целиком на размытом фоне."""
    w, h = p["w"], p["h"]
    cover, fit = max(W / w, ah / h), min(W / w, ah / h)
    s = min(cover, fit * 1.62) if big else fit
    fw, fh = round(w * s / 2) * 2, round(h * s / 2) * 2
    cw, ch = min(W, fw), min(ah, fh)
    cy = int(min(max(top * fh, 0), fh - ch) / 2) * 2
    main = f"scale={fw}:{fh}:flags=lanczos,crop={cw}:{ch}:{(fw - cw) // 2}:{cy},setsar=1"
    if cw == W and ch == ah:
        return f"[0:v]fps={{fps}},{main}[pic]"
    bs = max(W / 4 / w, ah / 4 / h)
    return (f"[0:v]fps={{fps}},split[a][b];[b]scale={int(w * bs / 2) * 2 + 2}:{int(h * bs / 2) * 2 + 2},crop={W // 4}:{ah // 4},gblur=sigma=9,eq=brightness=-.10:saturation=1.1,scale={W}:{ah},setsar=1[bg];"
            f"[a]{main}[fg];[bg][fg]overlay={(W - cw) // 2}:{(ah - ch) // 2}[pic]")


def parse(opts: str) -> dict:
    d = {"s": 1, "m": 1, "z": 1, "k": 1}
    d.update({k: int(v) for k, v in re.findall(r"([smzk])(\d)", opts or "")})
    return d


def build(src: str, out: str, opts: dict, seed: int, work: str, ws: list | None = None) -> dict:
    p, rnd = probe(src), random.Random(seed)
    if not p["dur"]:
        raise RuntimeError("не понял длину ролика")
    if p["dur"] > MAX_SEC + 1:
        raise RuntimeError(f"ролик длиннее {MAX_SEC // 60} минут ({p['dur']:.0f} с): такой не беру")
    dur = p["dur"]
    kind = rnd.choice((1, 2, 3)) if opts["z"] == 4 else opts["z"]
    fps = 60 if p["fps"] > 45 and dur <= 180 or kind and dur <= 45 else 30 if kind else (30 if p["fps"] > 45 else 25 if 24.5 < p["fps"] < 25.5 else 24 if p["fps"] < 24.5 else 30)
    ah = H - STRIP if kind else H
    info = {"dur": dur, "kind": KINDS.get(kind), "words": 0, "music": None, "fps": fps}

    if opts["s"] and p["audio"] and ws is None:
        ws = words(src)
    ws = ws if opts["s"] else []
    band = burnt(src, ws or [])
    if band:                                       # второй ряд титров поверх первого не нужен
        log(f"в ролике уже есть титры: строки {band[0]:.0%}–{band[1]:.0%}")
        info["burnt"], ws = True, []
    info["words"] = len(ws or [])

    ins, chain = ["-i", src], [picture(p, ah, bool(opts["k"]), busy_top(src, p, min(1, ah * p["w"] / (W * p["h"])), band) if opts["k"] else 0).format(fps=fps)]
    n = 1
    feeder = None
    if kind:
        exe, dig = strip_bin(work)
        fifo = os.path.join(work, "strip.raw")
        os.mkfifo(fifo)
        feeder = subprocess.Popen(f'exec "{exe}" {kind - 1} {W} {STRIP} {fps} {dur + .2:.3f} {seed} "{dig}" > "{fifo}"', shell=True, stderr=subprocess.DEVNULL)
        ins += ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{STRIP}", "-r", str(fps), "-thread_queue_size", "64", "-i", fifo]
        chain.append(f"[pic][{n}:v]vstack=inputs=2:shortest=1,drawbox=y={ah - 3}:h=6:w=iw:color=black:t=fill[v0]")
        n += 1
    else:
        chain.append("[pic]null[v0]")
    if ws:
        sub = os.path.join(work, "t.ass")
        with open(sub, "w", encoding="utf-8") as fh:
            fh.write(ass(ws, ah - 128 if kind else 1350))
        chain.append(f"[v0]subtitles={sub}:fontsdir={os.path.dirname(FONT)}[v1]")
    else:
        chain.append("[v0]null[v1]")
    chain.append("[v1]format=yuv420p[v]")

    voice = loudness(src) if p["audio"] else None
    tracks = sorted(glob.glob(os.path.join(ROOT, "public", "music", MUSIC[opts["m"]][1]))) if opts["m"] in MUSIC else []
    if tracks:
        tr = rnd.choice(tracks)
        td = probe_len(tr)
        ss = round(rnd.uniform(0, max(0, td - dur - 1)), 2) if td > dur + 1 else round(rnd.uniform(0, td * .5), 2)
        level = (voice if voice is not None else -12.0) - QUIET
        gain = level - (loudness(tr) or -16.0)
        ins += ["-stream_loop", "-1", "-ss", str(ss), "-i", tr]
        chain.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume={gain:.2f}dB,atrim=0:{dur:.3f},afade=t=in:d=1.2,afade=t=out:st={max(0, dur - 1.8):.2f}:d=1.8[mus]")
        info["music"], info["under"] = MUSIC[opts["m"]][0], QUIET
    if p["audio"]:
        chain.append(f"[0:a:0]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{dur:.3f}[vo]")
    if p["audio"] and tracks:
        chain.append("[vo][mus]amix=inputs=2:duration=first:normalize=0,alimiter=limit=.97:level=0[a]")
    elif p["audio"] or tracks:
        chain.append(f"[{'vo' if p['audio'] else 'mus'}]anull[a]")
    sound = p["audio"] or bool(tracks)

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000000Z")
    cmd = ["ffmpeg", "-hide_banner", "-v", "error", "-y", *ins, "-filter_complex", ";".join(chain), "-map", "[v]", *(["-map", "[a]"] if sound else []),
           "-map_metadata", "-1", "-map_chapters", "-1", "-t", f"{dur:.3f}", "-r", str(fps),
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-maxrate", "11M", "-bufsize", "22M", "-g", str(fps * 2), "-pix_fmt", "yuv420p",
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
           *(["-c:a", "aac", "-b:a", "192k"] if sound else []), "-fflags", "+bitexact", "-flags:v", "+bitexact", "-flags:a", "+bitexact",
           "-metadata", f"creation_time={now}", "-movflags", "+faststart", out]
    t = time.time()
    try:
        run(*cmd)
    finally:
        if feeder:
            feeder.kill()
            feeder.wait()
    log(f"собрал за {time.time() - t:.0f} с: {os.path.getsize(out) / 1e6:.1f} МБ, {info}")
    return info


def probe_len(path: str) -> float:
    return float(run("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path).stdout or 0)


# ---------- откуда берём ----------
def own_tiktok(url: str, dest: str) -> str:
    """Ролик своего аккаунта по ссылке TikTok. Чужой не берём: переделать и выложить чужое — это нарушение прав, а TikTok такое режет."""
    mine = {a["username"].lower() for a in accounts().values()}
    r = subprocess.run([sys.executable, "-m", "yt_dlp", "-J", "--no-warnings", "--no-playlist", url], capture_output=True, text=True, timeout=120)
    try:
        j = json.loads(r.stdout)
    except ValueError:
        raise RuntimeError("TikTok не отдал ролик по этой ссылке. Загрузи его на Google или Яндекс Диск и пришли ту ссылку") from None
    who = str(j.get("uploader") or j.get("channel") or "").lower().lstrip("@")
    if who not in mine:
        raise RuntimeError(f"это ролик @{who or 'не понял чей'}, а по ссылке TikTok беру только ролики своих аккаунтов. Если права на видео есть, загрузи его на Google или Яндекс Диск и пришли ту ссылку")
    run(sys.executable, "-m", "yt_dlp", "-q", "--no-warnings", "-f", "b[format_note!*=watermark]/b", "--merge-output-format", "mp4", "-o", dest, url, timeout=600)
    return dest


def fetch(p: dict, dest: str) -> str:
    import describe
    url = str(p.get("url") or "")
    return own_tiktok(url, dest) if re.search(r"(^|//|\.)tiktok\.com/", url) else describe.download_url(url, dest)


def said(info: dict, opts: dict) -> str:
    return ", ".join(x for x in ("новые метаданные", "субтитры" if info["words"] else "без субтитров" if not opts["s"] else
                                 "титры в ролике уже есть, вторые не ставил" if info.get("burnt") else "речи не услышал, субтитров нет",
                                 f"музыка {info['music']}, на {QUIET} дБ тише голоса" if info["music"] else "без музыки",
                                 f"залипалка «{info['kind']}» на 35 % кадра" if info["kind"] else "без залипалки") if x)


def run_telegram(payload: str):
    import describe
    import gdrive
    import tg
    p = json.loads(payload)
    chat, ack, src_id = p["chat_id"], p.get("ack_id"), p.get("message_id")
    opts = parse(p.get("opts"))
    seed = int(time.time() * 1000) & 0x7FFFFFFF
    with tempfile.TemporaryDirectory() as work:
        try:
            src = fetch(p, os.path.join(work, "in.mp4"))
            out = os.path.join(work, "out.mp4")
            info = build(src, out, opts, seed, work)
            m, s = divmod(int(round(info["dur"])), 60)
            text = f"🪄 <b>Готово, {m}:{s:02d}</b>\n{tg.esc(said(info, opts)[0].upper() + said(info, opts)[1:])}."
            if gdrive.enabled():
                try:
                    name = gdrive.output_name(f"uq_{src_id or seed}", datetime.now(timezone.utc).strftime("%H%M%S"))
                    text += f'\n📁 <a href="{tg.esc(gdrive.upload(out, "Уникализация", name)["url"])}">Google Диск, полный размер</a>'
                except Exception as e:  # noqa: BLE001 — Диск не должен мешать отдать ролик
                    log(f"Google Диск: {e}")
            send = describe.telegram_copy(out) if os.path.getsize(out) > describe.TG_LIMIT else out
            kb = {"inline_keyboard": [[{"text": "🔁 Другой вариант", "callback_data": f"ux:go:{p.get('opts')}"}], [{"text": "➡️ В ферму", "callback_data": "ux:farm:0"}]]}
            with open(send, "rb") as fh:
                tg.call("sendVideo", files={"video": fh}, chat_id=chat, caption=text, parse_mode="HTML", supports_streaming=True, width=W, height=H, duration=int(round(info["dur"])),
                        reply_markup=kb, reply_parameters={"message_id": int(src_id), "allow_sending_without_reply": True} if src_id else None)
            if ack:
                tg.call("deleteMessage", chat_id=chat, message_id=int(ack))
        except Exception as e:
            if ack:
                tg.edit_text(chat, ack, f"❌ Не вышло: {tg.esc(str(e)[:350])}.", {"inline_keyboard": [[{"text": "🔁 Повторить", "callback_data": f"ux:go:{p.get('opts')}"}]]})
            raise


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--payload")
    ap.add_argument("--video")
    ap.add_argument("--out", default="out/uniq.mp4")
    ap.add_argument("--opts", default="s1m1z1k1")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--words", help="готовые слова [[начало, конец, слово], …]: без распознавания")
    a = ap.parse_args()
    if a.payload:
        return run_telegram(a.payload)
    if not a.video:
        ap.error("нужен --payload или --video")
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with tempfile.TemporaryDirectory() as work:
        ws = json.load(open(a.words, encoding="utf-8")) if a.words else None
        info = build(a.video, a.out, parse(a.opts), a.seed or int(time.time() * 1000) & 0x7FFFFFFF, work, ws)
        print("ГОТОВО:", said(info, parse(a.opts)))


if __name__ == "__main__":
    main()
