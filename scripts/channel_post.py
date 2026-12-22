"""Готовые посты канала WinDrop → владельцу в личку бота. Очередь: channel/queue/<id>/{text.txt, image.png|jpg}."""
import json, os, re, shutil, sys, time
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent.parent
CAPTION_MAX, COPY_MAX = 1024, 256  # лимиты Телеграма: подпись к фото и кнопка copy_text


def load(path, default):
    return json.loads(path.read_text("utf-8")) if path.exists() else default


def api(method, data, files=None):
    token = os.environ["TG_BOT_TOKEN"].strip()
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


def send(folder, chat):
    text = (folder / "text.txt").read_text("utf-8").strip()
    image = next((folder / n for n in ("image.png", "image.jpg") if (folder / n).exists()), None)
    if not text or not image:
        raise RuntimeError("нужны text.txt и image.png или image.jpg")
    # длину Телеграм считает в UTF-16
    size = len(text.encode("utf-16-le")) // 2
    extra = {}
    if len(text) <= COPY_MAX and size <= COPY_MAX:
        extra["reply_markup"] = json.dumps({"inline_keyboard": [[{"text": "📋 Скопировать текст", "copy_text": {"text": text}}]]}, ensure_ascii=False)
    long = size > CAPTION_MAX
    with image.open("rb") as f:
        api("sendPhoto", {"chat_id": chat} if long else {"chat_id": chat, "caption": text, **extra}, {"photo": (image.name, f.read())})
    if long:
        api("sendMessage", {"chat_id": chat, "text": text})


def run(root=ROOT, owner=None):
    base = root / "channel"
    if load(base / "state.json", {}).get("on") is not True:
        print("Пересылка отключена, посты остаются в очереди.")
        return 0
    owner = owner or re.search(r'^OWNER_ID\s*=\s*"(\d+)"', (root / "bot/wrangler.toml").read_text("utf-8"), re.M)[1]
    sent, bad = load(base / "sent.json", []), 0
    queue = base / "queue"
    for folder in sorted(p for p in queue.iterdir() if p.is_dir()) if queue.exists() else []:
        if folder.name not in sent:
            try:
                send(folder, owner)
            except (RuntimeError, OSError) as e:
                print(f"::error::{folder.name}: {e}")
                bad += 1
                continue
            sent.append(folder.name)
            (base / "sent.json").write_text(json.dumps(sent, ensure_ascii=False, indent=1) + "\n", "utf-8")
            print("отправлен", folder.name)
        shutil.rmtree(folder)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(run())
