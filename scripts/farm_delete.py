#!/usr/bin/env python3
"""Реакция 👎 на карточку серии в «Описании» → серия убирается из фермы и с Google Диска.

Что делает:
  1. Google Диск — файлы серии уходят в корзину (30 дней их можно вернуть). Готовые файлы узнаём по началу имени
     «ГГГГ-ММ-ДД <id> », исходник, который положили на Диск руками (серии gd_…), — по id файла из gdrive_seen.json.
     Серию, которую положил на Диск кто-то другой (ChatGPT, town_ep…), — по drive_ids из карточки, а если их нет,
     по названию и номеру в имени файла.
  2. Ферма — черновик (видео, обложка, подпись) в релизе voice-staging, вопрос про баннер, если он ещё ждёт ответа,
     статус deleted в index.json и пометка deleted_at в gdrive_seen.json.
  3. Телеграм — карточка серии (видео, обложка, текст) удаляется из чата.
Пост, который уже ушёл в TikTok, не трогает — пишет об этом в отчёте.

Использование:
  python3 farm_delete.py --payload '{"chat_id": …, "message_id": …, "ack_id": …}'
  python3 farm_delete.py --msg 121 --dry      # только показать, что будет удалено
  python3 farm_delete.py --item town_ep02 --title "Слабо повторить — серия 2" [--dry]   # карточки уже нет — только Диск
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gdrive  # noqa: E402
import tg  # noqa: E402
import voice_stage  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX_FILE = os.path.join(ROOT, "index.json")
SEEN_FILE = os.path.join(ROOT, "gdrive_seen.json")


def log(*a):
    print(*a, flush=True)


def source_file_id(item_id: str) -> str:
    """Для серии, взятой с Диска (gd_<начало id файла>), — полный id исходного файла."""
    if not item_id.startswith("gd_") or not os.path.exists(SEEN_FILE):
        return ""
    ids = [k for k in json.load(open(SEEN_FILE, encoding="utf-8")) if k.startswith(item_id[3:])]
    return ids[0] if len(ids) == 1 else ""


def mark_files(item_id: str, file_id: str, now: str):
    """Отметки в index.json и gdrive_seen.json, чтобы ферма не считала серию живой и не разбирала её снова."""
    if os.path.exists(INDEX_FILE):
        rows = json.load(open(INDEX_FILE, encoding="utf-8"))
        hit = [r for r in rows if r.get("id") == item_id]
        for r in hit:
            r["status"], r["deletedAt"] = "deleted", now
        if hit:
            with open(INDEX_FILE, "w", encoding="utf-8") as fh:
                json.dump(rows, fh, ensure_ascii=False, indent=2)
    if file_id:
        seen = json.load(open(SEEN_FILE, encoding="utf-8"))
        seen[file_id]["deleted_at"] = now
        with open(SEEN_FILE, "w", encoding="utf-8") as fh:
            json.dump(seen, fh, ensure_ascii=False, indent=2)


def find_item(msg_id: int, assets: dict) -> dict | None:
    """Серия, к которой относится карточка: все её карточки, файлы черновика и незакрытые вопросы про баннер."""
    first = assets.get(f"msg_{msg_id}.json")
    if not first:
        return None
    meta = voice_stage.read_json(first)
    cards = {n: a for n, a in assets.items() if re.fullmatch(r"msg_\d+\.json", n)}
    asks = {n: a for n, a in assets.items() if re.fullmatch(r"bnq_\d+\.json", n)}
    with ThreadPoolExecutor(8) as ex:
        data = dict(zip([*cards, *asks], ex.map(voice_stage.read_json, [*cards.values(), *asks.values()])))
    same = [n for n in cards if data[n].get("id") == meta["id"]] if meta.get("id") else [f"msg_{msg_id}.json"]
    msg_ids = sorted({int(x) for n in same for x in [n[4:-5], *(data[n].get("msg_ids") or [])]})
    asks = [n for n in asks if int(data[n].get("reply_to_id") or 0) in msg_ids]
    names = {*same, *asks, *(data[n].get(k) for n in same for k in ("video_asset", "cover_asset", "nosub_asset"))}
    posted = next((data[n] for n in same if data[n].get("posted")), None)
    return {
        "id": meta.get("id") or "", "title": meta.get("title") or meta.get("id") or f"сообщение {msg_id}",
        "msg_ids": msg_ids, "caption_ids": sorted({int(data[n].get("caption_msg_id") or 0) for n in same} - {0}),
        "assets": sorted(n for n in names if n in assets), "asks": [int(n[4:-5]) for n in asks],
        "drive_ids": sorted({x for n in same for x in data[n].get("drive_ids") or []}),
        "posted": bool(posted), "post_url": (posted or {}).get("post_url") or "",
    }


def is_video(f: dict) -> bool:
    return str(f.get("name") or "").lower().endswith((".mp4", ".mov", ".m4v", ".webm", ".mkv"))


def drop_unnamed(item: dict, files: list, dry: bool) -> str:
    """Видео, которое лежит на Диске не под нашим именем. Дописывает его в files, возвращает предупреждение или ''."""
    ids = list(item.get("drive_ids") or [])
    if not ids and (re.search(r"_ep\d", item["id"]) or not any(is_video(f) for f in files)):
        ids = [f["id"] for f in gdrive.by_title(item["id"], item["title"], gdrive.list_videos())]
    for fid in ids:
        have = {f.get("id") for f in files}
        if fid not in have:
            files += [f for f in gdrive.trash(item["id"], fid, dry) if f.get("id") not in have]
    return "" if any(is_video(f) for f in files) else "⚠️ Google Диск: видео этой серии на Диске не нашёл"


def drop_drive(item: dict, dry: bool) -> str:
    if not gdrive.enabled():
        return "⚠️ Google Диск не подключён (нет GDRIVE_WEBAPP_URL) — файлы там остались"
    if not item["id"]:
        return "⚠️ Google Диск: у серии нет id — файлы там не искал"
    try:
        files = gdrive.trash(item["id"], source_file_id(item["id"]), dry)
    except gdrive.OldScript:
        return "⚠️ Google Диск: файлы остались — скрипт Диска ещё не обновлён"
    except Exception as e:  # noqa: BLE001 — Диск не должен мешать убрать серию из фермы
        log(f"Диск: {e}")
        return f"⚠️ Google Диск: не удалил ({tg.esc(str(e)[:160])})"
    try:
        warn = drop_unnamed(item, files, dry)
    except Exception as e:  # noqa: BLE001 — то, что уже нашли, всё равно показываем
        log(f"Диск: {e}")
        warn = f"⚠️ Google Диск: видео под другим именем не удалил ({tg.esc(str(e)[:160])})"
    for f in files:
        log("диск:", f.get("folder"), "/", f.get("name"), f.get("trashed"), f.get("error") or "")
    if not files:
        return "• Google Диск: файлов этой серии там нет"
    ok = [f for f in files if dry or f.get("trashed")]
    bad = [f for f in files if f not in ok]
    vids = sum(map(is_video, ok))
    kinds = ", ".join(f"{k}: {n}" for k, n in (("видео", vids), ("обложек", len(ok) - vids)) if n)
    lines = [f"• Google Диск: {'нашёл' if dry else 'в корзину ушло'} — {kinds} (30 дней их можно вернуть)"] if ok else []
    if bad:
        lines.append("⚠️ Google Диск не дал удалить: " + ", ".join(
            f'<a href="{tg.esc(f["url"])}">{tg.esc(f["name"])}</a>' for f in bad))
    return "\n".join(lines + [warn] * bool(warn))


def drop_card(chat, item: dict) -> str:
    """Удаляет сообщения карточки. Если прав нет — хотя бы помечает подпись."""
    left = []
    for mid in item["msg_ids"]:
        try:
            tg.call("deleteMessage", chat_id=chat, message_id=mid)
        except RuntimeError as e:
            if "not found" not in str(e):
                log(f"сообщение {mid}: {e}")
                left.append(mid)
    if not left:
        return "• ферма: карточка и черновик"
    for mid in item["caption_ids"]:
        if mid in left:
            tg.edit_caption(chat, mid, f"🗑 <b>Удалено из фермы</b>\n{tg.esc(item['title'])}")
    return ("• ферма: черновик удалён, а карточку в чате Телеграм удалить не дал — "
            "дай боту право «Удаление сообщений» в админах группы")


def run(chat, msg_id: int, ack=None, dry: bool = False):
    want = (os.environ.get("TG_CHAT_ID") or "").strip()
    if want and str(chat) != want:
        log("сообщение не из нашей группы — пропускаю")
        return
    assets = voice_stage.assets()
    item = find_item(msg_id, assets)
    if not item:
        log(f"msg_{msg_id}.json нет — карточки с таким сообщением нет")
        if ack:
            tg.edit_text(chat, ack, "ℹ️ Эта серия уже удалена из фермы.")
        return
    log(json.dumps(item, ensure_ascii=False))
    drive_line = drop_drive(item, dry)
    if dry:
        me = tg.call("getChatMember", chat_id=chat, user_id=tg.call("getMe")["id"])
        log(f"бот в группе: {me.get('status')}, право удалять сообщения: {bool(me.get('can_delete_messages'))}")
        log("ПРОВЕРКА, ничего не удалено\n" + drive_line)
        return
    for q in item["asks"]:
        tg.edit_text(chat, q, "🗑 Серия удалена — публикация отменена.")
    farm_line = drop_card(chat, item) + (" — публикация отменена" if item["asks"] else "")
    for n in item["assets"]:
        voice_stage.delete_asset(assets[n])
    mark_files(item["id"], source_file_id(item["id"]), datetime.now(timezone.utc).isoformat())
    lines = [f"🗑 <b>Удалено: {tg.esc(item['title'])}</b>", farm_line, drive_line]
    if item["posted"]:
        link = f' (<a href="{tg.esc(item["post_url"])}">открыть</a>)' if item["post_url"] else ""
        lines.append(f"• пост в TikTok остался{link} — убрать его можно только в приложении TikTok")
    text = "\n".join(lines)
    log(text)
    if ack:
        tg.edit_text(chat, ack, text)


def run_item(item_id: str, title: str, dry: bool = False):
    """Карточки уже нет, а файлы на Диске остались: убирает только их."""
    log(("ПРОВЕРКА, ничего не удалено\n" if dry else "") + drop_drive({"id": item_id, "title": title}, dry))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--payload")
    ap.add_argument("--msg", type=int)
    ap.add_argument("--item", help="id серии — убрать только файлы с Диска")
    ap.add_argument("--title", default="")
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    if a.item:
        return run_item(a.item, a.title, a.dry)
    p = json.loads(a.payload) if a.payload else {"chat_id": os.environ.get("TG_CHAT_ID", "").strip(), "message_id": a.msg}
    ack = p.get("ack_id")
    try:
        run(p["chat_id"], int(p["message_id"]), ack, a.dry)
    except Exception as e:
        if ack:
            tg.edit_text(p["chat_id"], ack, f"❌ Не вышло удалить: {tg.esc(str(e)[:300])}")
        raise


if __name__ == "__main__":
    main()
