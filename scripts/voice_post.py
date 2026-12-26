#!/usr/bin/env python3
"""Принимает ответ (Reply) пользователя в Telegram с голосовым/аудиофайлом озвучки обложки,
вшивает анимированную обложку со звуком в самое начало ролика и публикует его в TikTok через Zernio.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time

from PIL import Image, ImageOps
import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import describe  # noqa: E402
import gdrive  # noqa: E402
import tg  # noqa: E402
import voice_stage  # noqa: E402
import banner  # noqa: E402

FFMPEG = os.environ.get("FFMPEG") or "ffmpeg"
FFPROBE = os.environ.get("FFPROBE") or "ffprobe"


def log(*a):
    print(*a, flush=True)


def _run_ff(args: list[str]):
    cwd = os.path.dirname(FFMPEG) if os.path.isabs(FFMPEG) and os.path.exists(os.path.join(os.path.dirname(FFMPEG), "libavcodec.dylib")) else None
    cmd = [f"./{os.path.basename(args[0])}", *args[1:]] if cwd else args
    return subprocess.run(cmd, cwd=cwd, check=True, capture_output=True, text=True)


def probe_media(path: str) -> dict:
    raw = _run_ff(
        [FFPROBE, "-v", "error", "-show_entries", "stream=codec_type,width,height,r_frame_rate:format=duration",
         "-of", "json", path],
    ).stdout
    info = json.loads(raw or "{}")
    streams = info.get("streams") or []
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), {})
    has_audio = any(s.get("codec_type") == "audio" for s in streams)
    vw = int(v_stream.get("width") or 1080)
    vh = int(v_stream.get("height") or 1920)
    vw = max(2, (vw // 2) * 2)
    vh = max(2, (vh // 2) * 2)

    fps = 30
    rfr = str(v_stream.get("r_frame_rate") or "30/1")
    if "/" in rfr:
        n, d = rfr.split("/", 1)
        if float(d or 1) > 0:
            fps = int(round(float(n) / float(d)))
    else:
        fps = int(round(float(rfr or 30)))
    fps = min(60, max(24, fps))

    dur = float((info.get("format") or {}).get("duration") or 0.0)
    return {"width": vw, "height": vh, "fps": fps, "has_audio": has_audio, "duration": dur}


def ensure_required_tags(caption: str, brand: bool = True, item_id: str = "", acc: str | None = None) -> str:
    """Хештеги своего аккаунта (config/tiktok-accounts.json): SHM_PROJECT — #shm_project, Mogg City — #mogglox, 8bitanim — #8bitanim.
    Общие теги фермы (переменная HASHTAGS) идут только в основной аккаунт. brand=False — без #WinDrop: серия выходит без рекламы."""
    acc = acc or describe.account_key(item_id)
    extra = [] if acc != "main" else [t for t in (os.environ.get("HASHTAGS") or "").split() if t.startswith("#")]
    base = describe.retag(caption, item_id, acc).strip()
    lower = base.lower()
    missing = []
    for t in [*describe.account(item_id, acc)["tags"], *extra]:
        if not brand and "windrop" in t.lower():
            continue
        if t.lower() not in lower and not any(x.lower() == t.lower() for x in missing):
            missing.append(t)
    if not missing:
        return base[:2200]
    tail = base.rsplit("\n", 1)[-1].split()      # подпись уже кончается строкой хештегов — дописываем в неё
    sep = " " if tail and all(t.startswith("#") for t in tail) else "\n\n"
    return f"{base}{sep}{' '.join(missing)}".strip()[:2200]


def prepend_voiced_cover(video_path: str, cover_path: str, audio_path: str, out_path: str) -> float:
    """Создаёт вступление из обложки с лёгким наездом и нормализованной озвучкой, склеивает с видео."""
    meta = probe_media(video_path)
    vw, vh, fps = meta["width"], meta["height"], meta["fps"]

    work = tempfile.mkdtemp(prefix="vcover-")
    fitted_cover = os.path.join(work, "cover_fit.jpg")
    im = Image.open(cover_path).convert("RGB")
    ImageOps.fit(im, (vw, vh), method=Image.Resampling.LANCZOS).save(fitted_cover, "JPEG", quality=95)

    norm_wav = os.path.join(work, "voice.wav")
    _run_ff(
        [
            FFMPEG, "-v", "error", "-y", "-i", audio_path,
            "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,apad=pad_dur=0.20",
            "-ar", "44100", "-ac", "2", norm_wav,
        ],
    )
    voice_dur = probe_media(norm_wav)["duration"]
    intro_dur = max(1.2, min(voice_dur if voice_dur > 0 else 2.0, 25.0))
    frames = max(int(round(intro_dur * fps)), fps)
    exact_dur = frames / float(fps)

    filters_txt = _run_ff([FFMPEG, "-filters"]).stdout
    has_zoom = " zoompan " in filters_txt and " afade " in filters_txt and " pad " in filters_txt

    a1_src = "[2:a]" if meta["has_audio"] else "[3:a]"
    a1 = f"{a1_src}aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo,asetpts=PTS-STARTPTS[a1]"
    part = f"{out_path}.part.mp4"

    if has_zoom:
        v0 = (
            f"[0:v]scale={vw * 2}:{vh * 2},"
            f"zoompan=z='1+0.045*(on/{frames})':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            f"d={frames}:s={vw}x{vh}:fps={fps},setsar=sar=1,format=yuv420p,setpts=PTS-STARTPTS[v0]"
        )
        a0 = (
            f"[1:a]apad,atrim=0:{exact_dur:.3f},"
            f"afade=t=out:st={max(0.0, exact_dur - 0.08):.3f}:d=0.08,"
            f"aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo,asetpts=PTS-STARTPTS[a0]"
        )
        v1 = (
            f"[2:v]scale={vw}:{vh}:force_original_aspect_ratio=decrease,"
            f"pad={vw}:{vh}:(ow-iw)/2:(oh-ih)/2,fps=fps={fps},setsar=sar=1,format=yuv420p,setpts=PTS-STARTPTS[v1]"
        )
        cmd = [FFMPEG, "-v", "error", "-y", "-i", fitted_cover, "-i", norm_wav, "-i", video_path]
    else:
        v0 = f"[0:v]scale={vw}:{vh},format=yuv420p[v0]"
        a0 = f"[1:a]apad,atrim=0:{exact_dur:.3f},aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo,asetpts=PTS-STARTPTS[a0]"
        v1 = f"[2:v]scale={vw}:{vh},format=yuv420p[v1]"
        cmd = [FFMPEG, "-v", "error", "-y", "-loop", "1", "-t", f"{exact_dur:.3f}", "-framerate", str(fps),
               "-i", fitted_cover, "-i", norm_wav, "-i", video_path]

    if not meta["has_audio"]:
        cmd += ["-f", "lavfi", "-t", f"{max(meta['duration'], 1.0):.3f}",
                "-i", "anullsrc=channel_layout=stereo:sample_rate=44100"]
    fc = f"{v0};{a0};{v1};{a1};[v0][a0][v1][a1]concat=n=2:v=1:a=1[vout][aout]"
    cmd += [
        "-filter_complex", fc,
        "-map", "[vout]", "-map", "[aout]", "-r", str(fps),
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
        part,
    ]
    _run_ff(cmd)
    os.replace(part, out_path)
    return round(exact_dur, 2)


def extract_fallback_caption(p: dict) -> str:
    code = (p.get("reply_code") or "").strip()
    if code:
        return code
    raw = (p.get("reply_text") or "").strip()
    marker = "Текст для TikTok"
    if marker in raw:
        tail = raw.split(marker, 1)[1]
        tail = re.sub(r"^[^\n]*\n", "", tail).strip()
        if tail:
            return tail
    return raw or "Досмотри до конца 👇"


def mark_original_uploaded(chat, target_msg_id: int, orig_html: str, title: str, item_id: str, caption: str, post_url: str | None):
    """Ставит зелёную галочку ✅ ЗАГРУЖЕНО В TIKTOK прямо на исходную карточку серии в Telegram."""
    if not target_msg_id:
        return
    link = f' (<a href="{tg.esc(post_url)}">открыть</a>)' if post_url else ""
    done_line = f"✅ <b>ЗАГРУЖЕНО В TIKTOK</b>{link}"
    if orig_html:
        updated = re.sub(r"🎙[^\n]*", done_line, orig_html, count=1)
        if "✅" not in updated:
            updated = f"{done_line}\n{updated}"
        elif updated.startswith("🎬"):
            updated = "✅ " + updated
    else:
        updated = f"{done_line}\n✅ 🎬 <b>{tg.esc(title)}</b>"
        if item_id and item_id != title:
            updated += f"\n🆔 {tg.esc(item_id)}"
        body = f"\n\n<b>Текст для TikTok</b> (нажми — скопируется):\n<code>{tg.esc(caption)}</code>"
        if len(re.sub(r"<[^>]+>", "", updated + body)) <= 1024:
            updated += body
    if len(re.sub(r"<[^>]+>", "", updated)) <= 1024:
        tg.edit_caption(chat, target_msg_id, updated)
    tg.react(chat, target_msg_id)


def ask_banner(chat, thread, reply_to_id: int, ack, title: str, clean: bool = False) -> int:
    """Вопрос «с баннером / без». Всегда новым сообщением: правка старого приходит без уведомления, и вопрос не замечают."""
    kb = {"inline_keyboard": [[{"text": "1 — новый баннер V2", "callback_data": "bn:v2"}],
                              [{"text": "2 — новый баннер", "callback_data": "bn:new"}],
                              [{"text": "3 — старый баннер", "callback_data": "bn:old"}],
                              [{"text": "4 — без баннера, опубликовать", "callback_data": "bn:skip"}]]}
    q_id = tg.call("sendMessage", chat_id=chat, message_thread_id=thread, parse_mode="HTML", reply_markup=kb,
                   text=(f"❗️ Серия <b>{tg.esc(title)}</b> ещё не опубликована: в ней нет баннера WinDrop. Выбери кнопкой:\n"
                         "1–3 — вставить баннер в середину (в паузу между фразами) и опубликовать с пометкой «рекламный контент»\n"
                         + ("4 — опубликовать без баннера, без #WinDrop в подписи и без пометки «рекламный контент»" if clean else
                            "4 — опубликовать как есть")),
                   reply_parameters={"message_id": reply_to_id, "allow_sending_without_reply": True}
                   if reply_to_id else None)["message_id"]
    if ack:
        try:
            tg.call("deleteMessage", chat_id=chat, message_id=int(ack))
        except RuntimeError as e:
            log(f"сообщение «Принял» не удалилось: {e}")
            tg.edit_text(chat, ack, "👇 Серия ещё не опубликована — ответь на вопрос про баннер ниже.")
    return q_id


class Cancelled(Exception):
    """Владелец нажал «Отменить» под «Публикую…», или ту же публикацию уже ведёт другой запуск."""


def gate(chat, ack, act: str, acc: str = "") -> str | None:
    """Разговор с ботом о публикации (bot/worker.js, /gate). act: peek — посмотреть, go — занять сообщение, после этого отменить уже нельзя.
    Вернёт cancel, go, other (место занял другой запуск: GitHub принял задание дважды) или None.
    Если бот не ответил: peek молчит, go — ошибка, потому что вышедший пост назад не вернуть.
    done — ролик вышел в аккаунт acc, бот через час проверит его на тень; fail — не вышел и точно не ушёл: ответ «ЧЧ:ММ», если это автопубликация и бот повторит её сам. Обе молчат при сбое.
    Адрес бота в журнал не пишем: он публичный."""
    err, run = "", (os.environ.get("GITHUB_RUN_ID") or "").strip()
    for i in range(1 if act == "peek" else 3):
        try:
            url = tg.call("getWebhookInfo")["url"].rstrip("/") + "/gate"
            secret = hashlib.sha256((os.environ["TG_BOT_TOKEN"].strip() + ":webhook").encode()).hexdigest()[:48]      # как в deploy-bot.yml
            r = requests.post(url, json={"key": f"{chat}:{ack}", "act": act, **({"run": run} if run and act == "go" else {}), **({"acc": acc} if acc else {})}, headers={"X-Telegram-Bot-Api-Secret-Token": secret}, timeout=15)
            if r.ok:
                j = r.json()
                v = j.get("v")
                return j.get("again") if act == "fail" else "go" if v == f"go:{run}" else "other" if str(v).startswith("go:") else v
            err = f"HTTP {r.status_code}"
        except Exception as e:  # noqa: BLE001
            err = type(e).__name__
        if act != "peek":
            time.sleep(2 * (i + 1))
    if act != "go":
        log(f"бот не ответил на {act} ({err})")
        return None
    raise RuntimeError(f"не смог проверить, не отменил ли ты публикацию ({err}), поэтому ничего не выложил.")


def say_failed(p: dict, title: str, e: Exception, sure: bool, inside: bool):
    """Неудача под «Публикую…». sure — ролик точно не ушёл в TikTok: тогда либо таймер повторит сам, либо под текстом кнопка «Повторить»."""
    chat, ack = p.get("chat_id"), p.get("ack_id")
    text = (f"🎬 {tg.esc(title)}\n" if title else "") + f"❌ Не вышло опубликовать: {tg.esc(str(e)[:300])}"
    if not p.get("panel"):
        return tg.edit_text(chat, ack, text)
    if not sure:
        return tg.edit_text(chat, ack, text + "\n\nРолик мог и выйти: сначала посмотри в TikTok.", retry_button(p, inside))
    again = gate(chat, ack, "fail") if getattr(e, "again", True) else None
    if again:
        return tg.edit_text(chat, ack, text + f"\n\n🔁 Повторю сам в {again}, делать ничего не нужно.")
    tg.edit_text(chat, ack, text, retry_button(p, inside))


def retry_button(p: dict, inside: bool) -> dict:
    """«Повторить» с теми же настройками: состояние панели из bot/worker.js — баннер, субтитры, аккаунт, ИИ, реклама."""
    keys = list(describe.accounts())      # порядок как в PANEL_ACC, проверяет tests/test_banner_question.py
    st = "".join(({"v2": "5", "new": "4", "old": "1"}.get(p.get("banner")) or ("2" if inside else "0"), "0" if p.get("subs") is False else "1",
                  str(keys.index(p["account"]) if p.get("account") in keys else 0), "0" if p.get("ai_label") is False else "1", "0" if p.get("ad_label") is False else "1"))
    return {"inline_keyboard": [[{"text": "🔁 Повторить", "callback_data": f"pn:go:{int(p.get('reply_to_id') or 0)}:{st}"}]]}


def run_telegram_voice(payload_json: str):
    p = json.loads(payload_json)
    asked = bool(p.get("banner_q"))
    if p.get("banner_q"):                       # ответ кнопкой «с баннером / без» — берём исходный запрос
        saved = voice_stage.load_json(f"bnq_{p['banner_q']}.json")
        if not saved:
            raise RuntimeError("не нашёл запрос, к которому относится кнопка баннера")
        p = {**saved, "banner": p.get("banner"), "ack_id": p["banner_q"]}
    chat, src_thread = p.get("chat_id"), p.get("thread_id")
    want_chat = (os.environ.get("TG_CHAT_ID") or "").strip()
    if want_chat and str(chat) != want_chat:
        log("сообщение не из нашей группы — пропускаю")
        return
    out_thread = (os.environ.get("TG_TOPIC_DESC") or "").strip() or src_thread
    ack = p.get("ack_id")
    reply_to_id = int(p.get("reply_to_id") or 0)
    work = tempfile.mkdtemp(prefix="voicepost-")
    can_cancel = bool(ack) and (asked or bool(p.get("panel")))      # под этими сообщениями бот ставит кнопку «Отменить»
    title, inside, sent_off = "", False, False                       # sent_off — ролик уже отдан на публикацию

    try:
        if can_cancel and gate(chat, ack, "peek") in ("cancel", "other"):
            raise Cancelled
        subs = p.get("subs") is not False
        staged = voice_stage.fetch_staged(reply_to_id, work, subs=subs)
        if staged and staged.get("posted"):
            log(f"серия {staged.get('id')} уже опубликована — повторно не отправляю")
            if ack:
                p_url = staged.get("post_url") or ""
                link = f' (<a href="{tg.esc(p_url)}">открыть пост</a>)' if p_url else ""
                tg.edit_text(chat, ack, f"ℹ️ Эта серия уже загружена в TikTok{link}.")
            return
        if staged:
            video = staged["video"]
            cover = staged["cover"]
            base_caption = staged["caption"]
            item_id = staged["id"]
            title = staged["title"] or item_id
            log(f"нашёл черновик в voice-staging: id={item_id}")
        else:
            # Запасной путь для старых сообщений в чате (до запуска voice-staging)
            vid_id = p.get("reply_video_id")
            if not vid_id:
                raise RuntimeError(
                    "Не нашёл видео этой серии. Ответь (Reply) голосовым именно на сообщение с видео в теме «Описание»."
                )
            video = describe.download_video(vid_id, int(p.get("reply_video_size") or 0), os.path.join(work, "orig.mp4"))
            photo_id = p.get("reply_photo_id")
            if photo_id:
                cover = tg.download(photo_id, os.path.join(work, "orig.cover.jpg"))
            else:
                cover = None
            base_caption = extract_fallback_caption(p)
            m_id = re.search(r"🆔\s*([a-zA-Z0-9_-]+)", p.get("reply_text") or "")
            item_id = m_id.group(1) if m_id else f"tg_{reply_to_id}"
            title = item_id
            log(f"взял видео напрямую из Telegram: id={item_id}")

        if not cover or not os.path.exists(cover):
            cover = describe.make_cover(describe.frame_at(video, 1.0), "", os.path.join(work, "fallback.cover.jpg"))

        # Аккаунт: выбранный на панели, записанный в карточке или по id серии
        acc = next((k for k in (p.get("account"), (staged or {}).get("account")) if k in describe.accounts()), None) or describe.account_key(item_id)
        clean = bool(describe.accounts()[acc].get("clean"))        # без баннера — без #WinDrop и пометки «рекламный контент»
        raw_note = (p.get("note") or "").strip()
        custom_note = re.sub(r"^(/post|пост|опубликовать)\b[\s:—-]*", "", raw_note, flags=re.I).strip()
        audio_id = p.get("audio_file_id")
        intro_sec = 0.0
        if audio_id:
            voice_file = tg.download(audio_id, os.path.join(work, "voice_in"))
            final_video = os.path.join(work, f"{item_id or 'final'}.voiced.mp4")
            intro_sec = prepend_voiced_cover(video, cover, voice_file, final_video)
            log(f"вшита озвученная обложка: {intro_sec} с")
        else:
            final_video = video

        # Баннер WinDrop. Выбор уже сделан в панели (или кнопкой под вопросом); если нет — смотрим ролик и спрашиваем.
        choice = p.get("banner")
        inside = bool((staged or {}).get("has_banner"))       # баннер уже вшит в ролик
        if choice is None or (p.get("panel") and (staged or {}).get("has_banner") is None):
            bc = banner.check(final_video)
            inside = bool(bc["banner"])
            log(f"баннер: {bc}")
        if choice is None and not inside:
            q_id = ask_banner(chat, out_thread, reply_to_id, ack, title, clean)
            voice_stage.save_json(f"bnq_{q_id}.json", {k: v for k, v in p.items() if k not in ("banner", "banner_q", "ack_id")})
            return
        kind = "old" if choice == "add" else choice               # add — кнопки, присланные до появления трёх баннеров
        insert = kind in banner.SETS and not inside
        if insert:
            with_b = os.path.join(work, f"{item_id or 'final'}.banner.mp4")
            bi = banner.insert(final_video, with_b, key=item_id or "", kind=kind)
            log(f"баннер вставлен: {bi}")
            final_video = with_b

        # Без баннера серия — не реклама, если так выбрано на панели (кнопка «Рекламный контент»), а без выбора — по аккаунту (clean).
        # С баннером пометка остаётся при любом выборе. Без пометки убираем и #WinDrop из подписи. Текст, который написал сам владелец, не режем.
        no_brand = choice == "skip" and not inside and (clean if p.get("ad_label") is None else p["ad_label"] is False)
        if no_brand and not custom_note:
            base_caption = re.sub(r"[ \t]*#windrop\b", "", base_caption, flags=re.I)
        caption = ensure_required_tags(custom_note if custom_note else base_caption, brand=not no_brand, item_id=item_id or "", acc=acc)
        ad = not no_brand or "windrop" in caption.lower()

        # Кадр на 100 мс у склеенного ролика — это сама обложка (двойная гарантия вместе с cover.jpg)
        # Пометка «создано ИИ» — как выбрано на панели; без панели — по аккаунту (config/tiktok-accounts.json)
        ai = p["ai_label"] is not False if p.get("ai_label") is not None else describe.accounts()[acc].get("ai") is not False

        def last_call():
            nonlocal sent_off
            if gate(chat, ack, "go") in ("cancel", "other"):
                raise Cancelled
            sent_off = True
            tg.edit_text(chat, ack, f"🚀 «{tg.esc(title)}» уходит в TikTok ({describe.accounts()[acc]['name']}), отменить уже нельзя.")
        zr = describe.zernio_publish(final_video, cover, caption, cover_ms=100 if audio_id else 1500, item_id=item_id or "", ad=ad, ai=ai, acc=acc, before_post=last_call if can_cancel else None)
        if can_cancel:
            gate(chat, ack, "done", acc)          # автопубликация запомнит, что серия вышла, даже если отметка в черновиках не сохранится
        link = f' (<a href="{tg.esc(zr["postUrl"])}">открыть пост</a>)' if zr.get("postUrl") else ""
        badge = f"🎙 Озвученная обложка: {intro_sec} с" if audio_id else "📥 Без озвучки обложки"
        how = [x for x in (f"👤 {describe.accounts()[acc]['name']}", f"🟩 {banner.NAMES[kind]} вставлен" if insert else "баннер уже был в ролике" if inside and p.get("panel") else "",
                           "" if subs else "без субтитров", "" if ad else "без #WinDrop и пометки «рекламный контент»",
                           "🤖 с пометкой «создано ИИ»" if ai else "без пометки «создано ИИ»") if x]
        badge = " · ".join([badge, *how])
        head = [
            f"✅ <b>ЗАГРУЖЕНО В TIKTOK</b>{link}",
            f"🎬 <b>{tg.esc(title)}</b>",
            badge,
        ]
        if item_id:
            head.append(f"🆔 {tg.esc(item_id)}")
        same = re.match(r"(town|bit8|surv)_", item_id or "") and subs and not insert and not audio_id      # такой ролик на Диске уже лежит
        if gdrive.enabled() and not same:
            try:
                dname = gdrive.output_name(item_id or "", title, (" (озвучено)" if audio_id else "") + (" с баннером" if insert else "") + ("" if subs else " без субтитров"))
                dres = gdrive.upload(final_video, gdrive.folder_for(dname, item_id or ""), dname, caption)
                head.append(f'📁 <a href="{tg.esc(dres["url"])}">Google Диск</a>')
            except Exception as de:  # noqa: BLE001 — Диск не должен ломать публикацию
                log(f"Google Диск: {de}")

        # Ставим зелёную галочку на исходную карточку серии и реакцию на голосовое пользователя
        orig_msg_id = int((staged or {}).get("caption_msg_id") or reply_to_id or 0)
        orig_cap = (staged or {}).get("sent_caption") or ""
        mark_original_uploaded(chat, orig_msg_id, orig_cap, title, item_id, caption, zr.get("postUrl"))
        if p.get("message_id"):
            tg.react(chat, p["message_id"])
        try:
            voice_stage.mark_staged_posted((staged or {}).get("raw_meta"), zr.get("postUrl"))
        except Exception as mse:  # noqa: BLE001
            log(f"mark_staged_posted: {mse}")

        if audio_id or insert:
            sent = describe.send_album(chat, out_thread, final_video, cover, head, caption)
            if ack:
                tg.edit_text(
                    chat, ack,
                    f'✅ Загружено в TikTok: <a href="{tg.msg_link(chat, out_thread, sent["message_id"])}">склеенное видео в «Описании»</a>{link}',
                )
        else:
            # Видео не менялось (выкладка по реакции 👍 или слову «пост») — не дублируем ролик в чате, галочка уже на карточке
            if ack:
                card_link = f'<a href="{tg.msg_link(chat, out_thread, orig_msg_id)}">{tg.esc(title)}</a>' if orig_msg_id else tg.esc(title)
                tg.edit_text(chat, ack, f"✅ Загружено в TikTok: {card_link}{link}" + (f"\n{', '.join(how)}" if how else ""))

        # Если это серия из index.json фермы — отметим статус posted
        idx_path = os.path.join(describe.ROOT, "index.json")
        if item_id and os.path.exists(idx_path):
            items = json.load(open(idx_path, encoding="utf-8"))
            changed = False
            for row in items:
                if row.get("id") == item_id:
                    row["status"] = "posted"
                    row["postedAt"] = datetime.now(timezone.utc).isoformat()
                    row["publishId"] = zr.get("publishId") or ""
                    row["postStatus"] = "PUBLISHED (voiced cover)" if audio_id else "PUBLISHED"
                    row.pop("error", None)
                    changed = True
            if changed:
                with open(idx_path, "w", encoding="utf-8") as fh:
                    json.dump(items, fh, ensure_ascii=False, indent=2)
    except Cancelled:
        log("отменено кнопкой или публикацию ведёт другой запуск, не публикую")      # «Отменено» в чате уже написал бот
    except Exception as e:
        if ack:
            say_failed(p, title, e, isinstance(e, describe.NotPosted) or not sent_off, inside)
        raise


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--payload")
    ap.add_argument("--not-started", action="store_true", help="запуск упал до публикации: сообщить боту и показать «Повторить»")
    ap.add_argument("--gate-test", action="store_true", help="проверить связь с ботом для кнопки «Отменить»; ничего не публикует и не пишет в чат")
    ap.add_argument("--local-test", help="локальная проверка склейки на видео")
    ap.add_argument("--cover")
    ap.add_argument("--audio")
    ap.add_argument("--out", default="out/test_voiced.mp4")
    a = ap.parse_args()
    if a.gate_test:                                 # сообщения с таким номером в группе нет, запись в хранилище бота сотрётся через 14 дней
        chat, fake = os.environ["TG_CHAT_ID"].strip(), int(time.time())
        got = [gate(chat, fake, "peek"), gate(chat, fake, "go"), gate(chat, fake, "peek")]
        print("бот ответил:", got)
        r = requests.get(tg.call("getWebhookInfo")["url"].rstrip("/") + "/auto-health?cards=205,167,119", timeout=120, headers={
            "X-Telegram-Bot-Api-Secret-Token": hashlib.sha256((os.environ["TG_BOT_TOKEN"].strip() + ":webhook").encode()).hexdigest()[:48]})
        print("связь автопубликации с GitHub:", r.status_code)
        for k, v in (r.json() if r.ok else {"ответ": r.text[:300]}).items():
            for x in v if isinstance(v, list) else str(v).split("\n"):
                print(f"  {k}:", x)
        sys.exit(0 if got == [None, "go", "go"] and r.ok else 1)
    if a.local_test:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        sec = prepend_voiced_cover(a.local_test, a.cover, a.audio, a.out)
        print(f"OK: intro={sec}s -> {a.out} ({os.path.getsize(a.out)} bytes)")
    elif a.payload and a.not_started:
        p = json.loads(a.payload)
        if p.get("ack_id"):
            say_failed(p, "", RuntimeError("GitHub не смог подготовить запуск"), True, False)
    elif a.payload:
        run_telegram_voice(a.payload)
    else:
        ap.error("нужен --payload или --local-test")


if __name__ == "__main__":
    main()
