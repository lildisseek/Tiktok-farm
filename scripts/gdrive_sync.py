#!/usr/bin/env python3
"""Автосинхронизация серий с папки Google Диска → распознавание сериала/серии → тема «📝 Описание» в Telegram.

Поддерживает вложенные подпапки (например, «Вася/», «Туман/») и обычные файлы в корне папки.
Для работы на папке Google Диска должен быть включён доступ «Все, у кого есть ссылка» (Читатель).
Уже обработанные файлы запоминаются по их file_id в `gdrive_seen.json` в корне репозитория.
"""
import argparse
from datetime import datetime, timedelta, timezone
import json
import os
import re
import sys
import tempfile

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import describe  # noqa: E402
import gdrive  # noqa: E402
import tg  # noqa: E402
import voice_stage  # noqa: E402

DEFAULT_FOLDER = "https://drive.google.com/drive/folders/1H9-aq0H0gJKuCORK123FWt6PwNR8kIz0"
DEFAULT_FOLDER_ID = "1H9-aq0H0gJKuCORK123FWt6PwNR8kIz0"  # корень, который видит наш Apps Script
SEEN_FILE = os.path.join(describe.ROOT, "gdrive_seen.json")
VIDEO_EXT_RE = re.compile(r"\.(mp4|mov|m4v|webm|mkv)$", re.I)


def log(*a):
    print(*a, flush=True)


class FolderLockedError(RuntimeError):
    pass


def extract_folder_id(folder_ref: str) -> str:
    s = (folder_ref or "").strip()
    m = re.search(r"/folders/([a-zA-Z0-9_-]{15,})", s)
    if m:
        return m.group(1)
    m2 = re.search(r"[?&]id=([a-zA-Z0-9_-]{15,})", s)
    if m2:
        return m2.group(1)
    if re.fullmatch(r"[a-zA-Z0-9_-]{15,}", s):
        return s
    raise RuntimeError(f"Не удалось извлечь ID папки Google Диска из: {s}")


def check_folder_public(folder_id: str):
    url = f"https://drive.google.com/drive/folders/{folder_id}"
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, allow_redirects=False, timeout=25)
    loc = r.headers.get("location") or ""
    if r.status_code in (301, 302, 303, 307, 308) and ("ServiceLogin" in loc or "accounts.google.com" in loc):
        raise FolderLockedError(
            "Папка на Google Диске закрыта («Ограниченный доступ»). "
            "Открой папку на Диске → Поделиться → смени «Ограниченный доступ» на «Все, у кого есть ссылка» (Читатель) → Готово."
        )
    if r.status_code == 404:
        raise RuntimeError("Папка Google Диска не найдена (HTTP 404). Проверь ссылку.")


def _list_via_html(folder_id: str, prefix: str = "", depth: int = 0) -> list[dict]:
    """Запасной обход публичной страницы embeddedfolderview (включая подпапки до глубины 2)."""
    from bs4 import BeautifulSoup

    url = f"https://drive.google.com/embeddedfolderview?id={folder_id}#list"
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    if r.status_code != 200 or "ServiceLogin" in r.text:
        return []
    soup = BeautifulSoup(r.text, "html.parser")
    items: list[dict] = []
    seen_ids: set[str] = set()
    for a in soup.find_all("a", href=True):
        href = a["href"]
        name = (a.get_text() or "").strip()
        if not name:
            continue
        mf = re.search(r"/file/d/([a-zA-Z0-9_-]{15,})", href)
        if mf:
            fid = mf.group(1)
            if fid not in seen_ids and VIDEO_EXT_RE.search(name):
                seen_ids.add(fid)
                items.append({"id": fid, "name": name, "folder": prefix})
            continue
        md = re.search(r"/folders/([a-zA-Z0-9_-]{15,})", href)
        if md and depth < 2:
            sub_id = md.group(1)
            if sub_id != folder_id and sub_id not in seen_ids:
                seen_ids.add(sub_id)
                sub_prefix = f"{prefix}/{name}".strip("/")
                items.extend(_list_via_html(sub_id, sub_prefix, depth + 1))
    return items


def _list_via_webapp() -> list[dict] | None:
    """Список через наш Apps Script (scripts/gdrive_appscript.gs, ?action=list): с размером и датой изменения файла."""
    url = (os.environ.get("GDRIVE_WEBAPP_URL") or "").strip()
    if not url:
        return None
    try:
        r = requests.get(url, params={"action": "list"}, timeout=90)
        j = r.json()
    except Exception as e:  # noqa: BLE001
        log(f"webapp list warning: {e}")
        return None
    if not j.get("ok") or "files" not in j:
        log("webapp list warning: в ответе нет списка файлов (старая версия скрипта?)")
        return None
    return [{"id": f["id"], "name": f["name"], "folder": f.get("folder") or "", "size": f.get("size"),
             "modified": f.get("modified")} for f in j["files"] if VIDEO_EXT_RE.search(f.get("name") or "")]


def list_drive_videos(folder_id: str) -> list[dict]:
    def _nat_key(it: dict):
        key_str = f"{it['folder']}/{it['name']}".lower()
        return [int(p) if p.isdigit() else p for p in re.split(r"(\d+)", key_str)]

    via_app = _list_via_webapp() if folder_id == DEFAULT_FOLDER_ID else None
    if via_app is not None:
        return sorted(via_app, key=_nat_key)
    check_folder_public(folder_id)
    found: dict[str, dict] = {}

    # 1. Основной обход через gdown (умеет рекурсивно читать публичные папки и подпапки без скачивания)
    try:
        import gdown

        url = f"https://drive.google.com/drive/folders/{folder_id}"
        files = gdown.download_folder(url=url, skip_download=True, quiet=True, remaining_ok=True) or []
        for f in files:
            fid = getattr(f, "id", None)
            rel_path = getattr(f, "path", None) or getattr(f, "local_path", None) or ""
            rel_path = str(rel_path).replace("\\", "/").lstrip("/")
            name = os.path.basename(rel_path)
            folder = os.path.dirname(rel_path)
            if fid and name and VIDEO_EXT_RE.search(name):
                found[fid] = {"id": fid, "name": name, "folder": folder}
    except Exception as e:  # noqa: BLE001
        log(f"gdown list warning: {e}")

    # 2. Добираем через embeddedfolderview на случай изменений верстки Google Диска
    try:
        for it in _list_via_html(folder_id):
            found.setdefault(it["id"], it)
    except Exception as e:  # noqa: BLE001
        log(f"html list warning: {e}")

    return sorted(found.values(), key=_nat_key)


def download_drive_video(file_id: str, dest: str) -> str:
    try:
        import gdown

        out = gdown.download(id=file_id, output=dest, quiet=True, fuzzy=True)
        if out and os.path.exists(out) and describe._has_video(out):  # noqa: SLF001
            return out
    except Exception as e:  # noqa: BLE001
        log(f"gdown download warning ({file_id}): {e}")
    return describe.download_url(f"https://drive.google.com/file/d/{file_id}/view", dest)


def load_seen() -> dict:
    if os.path.exists(SEEN_FILE):
        try:
            return json.load(open(SEEN_FILE, encoding="utf-8"))
        except Exception:  # noqa: BLE001
            return {}
    return {}


def save_seen(seen: dict):
    with open(SEEN_FILE, "w", encoding="utf-8") as fh:
        json.dump(seen, fh, ensure_ascii=False, indent=2)


def _ts(s: str) -> datetime:
    return datetime.fromisoformat(str(s).replace("Z", "+00:00"))


def replaced(v: dict, entry: dict) -> bool:
    """Файл с тем же id заменили на Диске (новая версия): дата изменения новее и размер другой.
    Для старых записей без даты — изменён позже, чем был разобран."""
    if not v.get("modified"):
        return False
    mod = _ts(v["modified"])
    if entry.get("modified"):
        if mod <= _ts(entry["modified"]) + timedelta(seconds=5):
            return False
        return entry.get("size") is None or v.get("size") != entry.get("size")
    pa = entry.get("processed_at")
    return bool(pa) and mod > _ts(pa) + timedelta(minutes=2)


def sync_folder(folder_ref: str, max_items: int = 3, payload_json: str = ""):
    p = json.loads(payload_json) if payload_json else {}
    chat = (str(p.get("chat_id") or os.environ.get("TG_CHAT_ID") or "")).strip()
    out_thread = (os.environ.get("TG_TOPIC_DESC") or "").strip() or p.get("thread_id")
    ack = p.get("ack_id")
    manual = bool(p) and not p.get("auto")  # auto — плановая проверка по таймеру воркера, без лишних сообщений

    folder_id = extract_folder_id(folder_ref or os.environ.get("GDRIVE_FOLDER") or DEFAULT_FOLDER)
    try:
        videos = list_drive_videos(folder_id)
    except FolderLockedError as le:
        log(str(le))
        if chat and ack:
            tg.edit_text(chat, ack, f"🔒 {tg.esc(str(le))}")
        elif chat and manual:
            tg.send_text(chat, out_thread, f"🔒 {tg.esc(str(le))}")
        return
    except Exception as e:
        if chat and ack:
            tg.edit_text(chat, ack, f"❌ Ошибка проверки Google Диска: {tg.esc(str(e)[:260])}")
        raise

    seen = load_seen()
    # Наши готовые файлы («ГГГГ-ММ-ДД …», их кладут ферма и озвучка) не разбираем повторно — иначе петля.
    ours = [v for v in videos if gdrive.is_output(v["name"]) or gdrive.is_output_folder(v.get("folder"))]
    videos = [v for v in videos if v not in ours]
    query = str(p.get("recheck") or "").strip().casefold()
    pending, changed_meta = [], False
    for v in videos:
        e = seen.get(v["id"])
        if e is None:
            pending.append(v)
        elif replaced(v, e):
            pending.append({**v, "replaced": True})
        elif query and (query in v["name"].casefold() or query in (v.get("folder") or "").casefold()):
            pending.append({**v, "forced": True})
        elif v.get("modified") and (e.get("modified") != v["modified"] or e.get("size") != v.get("size")):
            e["modified"], e["size"] = v["modified"], v.get("size")  # запоминаем дату/размер без повторной отправки
            changed_meta = True
    if changed_meta:
        save_seen(seen)
    n_new = sum(1 for v in pending if not v.get("replaced") and not v.get("forced"))
    n_rep = sum(1 for v in pending if v.get("replaced"))
    log(f"Google Диск: исходников={len(videos)}, новых={n_new}, заменённых={n_rep}, по запросу={len(pending) - n_new - n_rep}, "
        f"готовых (пропущено)={len(ours)}")

    if not pending:
        if chat and ack:
            extra = f" по запросу «{tg.esc(query)}» ничего не нашёл," if query else ""
            tg.edit_text(
                chat, ack,
                f"📂 На Google Диске нет новых и заменённых серий —{extra} всего видео в папке: {len(videos)}, ранее разобрано: {len(seen)}.",
            )
        return

    batch = pending[: max(1, max_items)]
    if chat and ack:
        tg.edit_text(
            chat, ack,
            f"⏳ На Google Диске: новых <b>{n_new}</b>, заменённых <b>{n_rep}</b>"
            + (f", по запросу <b>{len(pending) - n_new - n_rep}</b>" if query else "")
            + f". Разбираю сейчас: <b>{len(batch)}</b>…",
        )

    done_links: list[str] = []
    for item in batch:
        fid, fname, ffolder = item["id"], item["name"], item["folder"]
        rel_label = f"{ffolder}/{fname}".strip("/")
        file_url = f"https://drive.google.com/file/d/{fid}/view"
        work = tempfile.mkdtemp(prefix="gdrive-")
        try:
            log(f"Скачиваю {rel_label} ({fid})…")
            local_video = download_drive_video(fid, os.path.join(work, "in.mp4"))
            hint = f"Файл с Google Диска: {rel_label}"
            if ffolder:
                hint = f"Папка сериала: {ffolder} | Имя файла: {fname}"
            data, frame = describe.analyze(local_video, hint)
            cover = describe.make_cover(frame, str(data.get("title") or ""), os.path.join(work, "cover.jpg"))

            title_clean = str(data.get("title") or fname).replace("|", " ").strip()
            # Папка 8BitStories (или «8 бит» в имени и рубрике) — аккаунт 8bitanim, остальное — основной
            acc = describe.account_key("", f"{ffolder} {fname} {data.get('series') or ''}")
            if acc != "main":
                data["tiktok_text"] = describe.retag(data["tiktok_text"], acc=acc)
            head = [f"🎬 <b>{tg.esc(title_clean)}</b>"]
            if item.get("replaced"):
                head.insert(0, "🔁 <b>Новая версия</b> — файл заменён на Диске")
            elif item.get("forced"):
                head.insert(0, "🔁 <b>Перепроверено</b> по команде /recheck")
            if data.get("series"):
                head.append(f"📺 <b>Рубрика / Серия:</b> {tg.esc(data['series'])}")
            if acc != "main":
                head.append(f"👤 Аккаунт: {tg.esc(describe.accounts()[acc]['name'])}")
            head.append(f'📁 <b>Google Диск:</b> <a href="{tg.esc(file_url)}">{tg.esc(rel_label)}</a>')
            if data.get("who"):
                head.append(f"👥 {tg.esc(data['who'])}")
            if data.get("about"):
                head.append(f"📖 {tg.esc(data['about'])}")
            head.append(
                "🎙 <b>В TikTok:</b> поставь 👍 — появятся кнопки публикации (если озвучка уже есть), или ответь голосовым для говорящей обложки"
            )

            sent = describe.send_album(chat, out_thread, local_video, cover, head, data["tiktok_text"])
            try:
                voice_stage.save_staged(
                    sent.get("_all_ids") or [sent["message_id"]],
                    f"gd_{fid[:12]}",
                    local_video,
                    cover,
                    data["tiktok_text"],
                    title_clean,
                    caption_msg_id=sent["message_id"],
                    sent_caption=sent.get("_sent_caption") or "",
                    account=acc,
                )
            except Exception as se:  # noqa: BLE001
                log(f"voice_stage warning: {se}")

            seen[fid] = {
                "name": fname,
                "folder": ffolder,
                "series": data.get("series") or "",
                "title": title_clean,
                "tg_msg_id": sent.get("message_id"),
                "processed_at": datetime.now(timezone.utc).isoformat(),
                "modified": item.get("modified"),
                "size": item.get("size"),
                "versions": int((seen.get(fid) or {}).get("versions") or 1) + (1 if fid in seen else 0),
            }
            save_seen(seen)
            done_links.append(f'<a href="{tg.msg_link(chat, out_thread, sent["message_id"])}">{tg.esc(rel_label)}</a>')
        except Exception as e:  # noqa: BLE001
            log(f"Ошибка на файле {rel_label}: {e}")
            if chat:
                tg.send_text(chat, out_thread, f"⚠️ Не удалось разобрать файл с Диска <code>{tg.esc(rel_label)}</code>: {tg.esc(str(e)[:220])}")

    if chat and ack:
        rest = len(pending) - len(batch)
        tail = f"\nОсталось в очереди на Диске: {rest} (отправь /drive ещё раз или дождитесь автопроверки)." if rest > 0 else ""
        tg.edit_text(chat, ack, f"✅ Разобрано с Google Диска ({len(done_links)}): {', '.join(done_links)}{tail}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--folder", default="")
    ap.add_argument("--max", type=int, default=3)
    ap.add_argument("--payload", default="")
    a = ap.parse_args()
    sync_folder(a.folder, a.max, a.payload)


if __name__ == "__main__":
    main()
