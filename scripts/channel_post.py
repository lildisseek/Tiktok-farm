"""Готовые посты канала WinDrop → владельцу в личку бота. Очередь: channel/queue/<id>/{post.json, image.png|jpg}.

Пост — Rich Message (Bot API 10.3): картинка, текст и кнопки внутри самого сообщения, как в канале WinDrop Live.
post.json: {"title", "lead" — кто и где поймал, "quote" — строки «x… — со ставки … забрал …» (<b>, <br>), "note" — поздравление,
            "game" — вторая кнопка: игра («🎰 Конвейер») или кейс («📦 Зуб тигра»), не название приза, "path" — раздел сайта: "/slot", "/case/cs-tigertooth"}
"""
import html, json, os, re, shutil, sys, time
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent.parent
BOT = "https://t.me/windrop_game"
SITE = "https://windrop.pro"


def load(path, default):
    return json.loads(path.read_text("utf-8")) if path.exists() else default


def api(method, data, files=None):
    token = os.environ["TG_BOT_TOKEN"].strip()
    j = {}
    for _ in range(3):
        try:
            j = requests.post(f"https://api.telegram.org/bot{token}/{method}", data=data, files=files, timeout=60).json()
        except requests.RequestException as e:  # в тексте ошибки есть адрес с токеном — не печатаем
            raise RuntimeError(f"{method}: {type(e).__name__}") from None
        if j.get("ok"):
            return j["result"]
        wait = (j.get("parameters") or {}).get("retry_after")
        if not wait:
            break
        time.sleep(int(wait) + 1)
    raise RuntimeError(f"{method}: {j.get('description')}")


def emoji(text):
    """:rocket: → фирменный эмодзи из набора t.me/addemoji/WinDrop (имена — config/windrop-emoji.json)."""
    ids = load(ROOT / "config/windrop-emoji.json", {})
    # неизвестное имя — ошибка KeyError: лучше не отправить, чем показать «:имя:» в посте
    return re.sub(r":([a-z][a-z0-9_]*):", lambda m: f'<tg-emoji emoji-id="{ids[m[1]]}">💎</tg-emoji>', text)


def button(text, url, style=None):
    s = f' style="{style}"' if style else ""
    return f'<tg-button type="url" url="{html.escape(url)}"{s}>{html.escape(text)}</tg-button>'


def build(p, clip=False):
    if not re.fullmatch(r"/[a-z0-9-]+(/[a-z0-9-]+)?", p["path"]):
        raise ValueError(f"path: {p['path']}")
    # раздел в мини-приложении: /case/cs-major → go-case__cs-major (так устроены ссылки самого канала)
    app = "go-" + p["path"][1:].replace("/", "__")
    p = {**p, **{k: emoji(p[k]) for k in ("title", "lead", "quote", "note") if p.get(k)}}
    lead = f"<p>{p['lead']}</p>" if p.get("lead") else ""
    note = f"<p>{p['note']}</p>" if p.get("note") else ""
    play = button("🚀 Играть", BOT + "?start=post", "success")
    where = button(p["game"], BOT + "?startapp=" + app, "primary")
    card = '<video src="tg://video?id=card"></video>' if clip else '<img src="tg://photo?id=card"/>'
    return (
        f"{card}"
        f"<p><b>{p['title']}</b></p>{lead}<blockquote>{p['quote']}</blockquote>{note}"
        f"<tg-button-row>{play}{where}</tg-button-row>"
        f"<tg-button-row>{button('🛡 Играть на сайте', SITE + '/?go=' + p['path'])}</tg-button-row>"
    )


def is_clip(card):
    return card[4:8] == b"ftyp"  # mp4 без звука: Телеграм сам крутит его по кругу


def rich(post, clip=False):
    return json.dumps({"html": build(post, clip), "skip_entity_detection": True,
                       "media": [{"id": "card", "media": {"type": "animation" if clip else "photo", "media": "attach://card"}}]}, ensure_ascii=False)


def upload(card):
    return {"card": ("card.mp4" if is_clip(card) else "card.png", card)}


def report(post, m):
    """В журнал: дошли ли картинка, кнопки и фирменные эмодзи. Текст поста не печатаем: журнал публичный."""
    want, got = build(post).count("<tg-emoji"), json.dumps(m).count('"custom_emoji_id"')
    kinds = re.findall(r'"type": "(photo|animation|video|buttons|blockquote)"', json.dumps(m))
    print(f"  пост {m.get('message_id')}: {', '.join(kinds) or list(m)}; фирменные эмодзи {got} из {want}")
    if got < want:
        print("::warning::Телеграм не принял фирменные эмодзи: нужен Premium у владельца бота")


def send_post(post, card, chat):
    """card — картинка или mp4 (байты)."""
    m = api("sendRichMessage", {"chat_id": chat, "rich_message": rich(post, is_clip(card))}, upload(card))
    report(post, m)
    return m.get("message_id")


def edit_post(post, card, chat, mid):
    report(post, api("editMessageText", {"chat_id": chat, "message_id": mid, "rich_message": rich(post, is_clip(card))}, upload(card)))


def mark(post, chat, mid, pid=None, story=False, ctl=None):
    """Строка с кнопками под постом. Отдельным сообщением: кнопки в самом посте ушли бы в канал при пересылке.

    pid — где бот хранит данные поста (без него нет «Другой текст» и «Сторис»); ctl — уже отправленная строка, её правим."""
    def key(act, text):
        return {"text": text, "callback_data": f"p:{act}:{mid}" + (f":{pid}" if pid else "")}
    rows = [[key("ok", "✅ Опубликовал"), key("no", "🗑 Не нужен")]]
    if pid:
        rows.append([key("alt", "🔁 Другой текст")] + ([key("sto", "📱 Сторис")] if story else []))
    title = html.unescape(re.sub(r"<[^>]+>|:[a-z][a-z0-9_]*:", "", post["title"])).strip()
    body = {"chat_id": chat, "text": "☝️ " + title, "reply_markup": json.dumps({"inline_keyboard": rows}, ensure_ascii=False)}
    try:
        m = api("editMessageText", {**body, "message_id": ctl}) if ctl else api("sendMessage", body)
        print("  кнопки", m.get("message_id") if isinstance(m, dict) else ctl, pid or "")
    except RuntimeError as e:  # пост уже ушёл: из-за кнопок не отправляем его повторно
        print("::warning::", e)


def send(folder, chat):
    post = load(folder / "post.json", {})
    if post.get("raw"):  # служебное сообщение владельцу (варианты на выбор): готовый HTML без картинки и кнопок
        api("sendRichMessage", {"chat_id": chat, "rich_message": json.dumps({"html": emoji(post["raw"]), "skip_entity_detection": True}, ensure_ascii=False)})
        return
    if post.get("caption"):  # обычное сообщение без кнопок — реклама для чужого канала, владелец пересылает его админу
        name, method, kind = ("clip.mp4", "sendAnimation", "animation") if (folder / "clip.mp4").exists() else ("image.png", "sendPhoto", "photo")
        m = api(method, {"chat_id": chat, "caption": post["caption"], "parse_mode": "HTML"}, {kind: (name, (folder / name).read_bytes())})
        return print("  сообщение", m.get("message_id"), kind)
    image = next((folder / n for n in ("image.png", "image.jpg") if (folder / n).exists()), None)
    if not image:
        raise RuntimeError("нет image.png или image.jpg")
    mid = send_post(post, image.read_bytes(), chat)
    if mid:
        mark(post, chat, mid)


def owner_id(root=ROOT):
    return re.search(r'^OWNER_ID\s*=\s*"(\d+)"', (root / "bot/wrangler.toml").read_text("utf-8"), re.M)[1]


def run(root=ROOT, owner=None):
    base = root / "channel"
    if load(base / "state.json", {}).get("on") is not True:
        print("Пересылка отключена, посты остаются в очереди.")
        return 0
    owner = owner or owner_id(root)
    sent, bad = load(base / "sent.json", []), 0
    queue = base / "queue"
    for folder in sorted(p for p in queue.iterdir() if p.is_dir()) if queue.exists() else []:
        if folder.name not in sent:
            try:
                send(folder, owner)
            except (RuntimeError, OSError, KeyError, ValueError) as e:
                print(f"::error::{folder.name}: {type(e).__name__} {e}")
                bad += 1
                continue
            sent.append(folder.name)
            (base / "sent.json").write_text(json.dumps(sent, ensure_ascii=False, indent=1) + "\n", "utf-8")
            print("отправлен", folder.name)
        shutil.rmtree(folder)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(run())
