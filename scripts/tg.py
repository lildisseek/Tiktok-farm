"""Мелкие обёртки над Telegram Bot API. Токен берётся из TG_BOT_TOKEN и никуда не печатается."""
import html
import json
import os
import time
import traceback

import requests

API = "https://api.telegram.org"


def token() -> str:
    t = (os.environ.get("TG_BOT_TOKEN") or "").strip()
    if not t:
        raise SystemExit("Нет секрета TG_BOT_TOKEN")
    return t


def call(method: str, files=None, **params):
    data = {k: (json.dumps(v) if isinstance(v, (dict, list)) else v) for k, v in params.items() if v not in (None, "")}
    for attempt in range(3):
        try:
            r = requests.post(f"{API}/bot{token()}/{method}", data=data, files=files, timeout=(20, 180))
        except requests.exceptions.ConnectionError as e:
            # Соединение не открылось или файл не догрузился до конца — сообщения ещё нет, поэтому повтор не даст дубля.
            tb = traceback.format_exc()
            safe = any(k in tb for k in ("write operation timed out", "do_handshake", "NewConnectionError", "ConnectTimeout"))
            if not safe or attempt == 2:
                raise RuntimeError(f"Telegram {method}: связь оборвалась ({type(e).__name__})") from None
            time.sleep(5 * (attempt + 1))
            for fh in (files or {}).values():
                fh.seek(0)
            continue
        j = r.json() if r.headers.get("content-type", "").startswith("application/json") else {"ok": False, "description": r.text[:200]}
        if j.get("ok"):
            return j["result"]
        retry = (j.get("parameters") or {}).get("retry_after")
        if retry and attempt < 2:
            time.sleep(int(retry) + 1)
            for fh in (files or {}).values():  # файлы уже прочитаны — отмотать к началу перед повтором
                fh.seek(0)
            continue
        raise RuntimeError(f"Telegram {method}: {j.get('description')}")


def esc(s) -> str:
    return html.escape(str(s or ""), quote=False)


def download(file_id: str, dest: str) -> str:
    f = call("getFile", file_id=file_id)
    url = f"{API}/file/bot{token()}/{f['file_path']}"
    with requests.get(url, stream=True, timeout=300) as r:
        r.raise_for_status()
        with open(dest, "wb") as out:
            for chunk in r.iter_content(1 << 20):
                out.write(chunk)
    return dest


def send_text(chat, thread, text, reply_to=None):
    return call(
        "sendMessage", chat_id=chat, message_thread_id=thread, text=text, parse_mode="HTML",
        link_preview_options={"is_disabled": True},
        reply_parameters={"message_id": int(reply_to), "allow_sending_without_reply": True} if reply_to else None,
    )


def send_photo(chat, thread, path, caption):
    with open(path, "rb") as fh:
        return call("sendPhoto", files={"photo": fh}, chat_id=chat, message_thread_id=thread,
                    caption=caption, parse_mode="HTML")


def edit_text(chat, message_id, text, reply_markup=None):
    try:
        call("editMessageText", chat_id=chat, message_id=int(message_id), text=text, parse_mode="HTML",
             link_preview_options={"is_disabled": True}, **({"reply_markup": reply_markup} if reply_markup else {}))
    except Exception as e:  # сообщение могли удалить — не повод валить задачу
        print(f"edit: {e}")


def edit_caption(chat, message_id, caption):
    try:
        call("editMessageCaption", chat_id=chat, message_id=int(message_id), caption=caption, parse_mode="HTML")
    except Exception as e:
        print(f"edit_caption: {e}")


def react(chat, message_id):
    """Ставит реакцию на сообщение (пробует ✅, если Telegram не разрешает боту — ставит 👌)."""
    for emoji in ("✅", "👌", "🔥"):
        try:
            call("setMessageReaction", chat_id=chat, message_id=int(message_id),
                 reaction=[{"type": "emoji", "emoji": emoji}])
            return
        except Exception:  # noqa: BLE001
            continue


def msg_link(chat_id, thread_id, message_id) -> str:
    """Ссылка на сообщение в супергруппе: t.me/c/<id без -100>/<тема>/<сообщение>."""
    cid = str(chat_id)
    cid = cid[4:] if cid.startswith("-100") else cid.lstrip("-")
    return f"https://t.me/c/{cid}/{thread_id}/{message_id}" if thread_id else f"https://t.me/c/{cid}/{message_id}"
