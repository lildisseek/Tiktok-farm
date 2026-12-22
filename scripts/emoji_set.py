"""Состав набора эмодзи: id каждого эмодзи и лист-превью. python3 scripts/emoji_set.py WinDrop out/"""
import json, os, subprocess, sys
from pathlib import Path
import requests
from PIL import Image, ImageDraw

T = os.environ["TG_BOT_TOKEN"].strip()


def get(url, **kw):
    try:
        return requests.get(url, timeout=60, **kw)
    except requests.RequestException as e:  # в тексте ошибки адрес с токеном
        sys.exit(f"сеть: {type(e).__name__}")


def main(name, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    r = get(f"https://api.telegram.org/bot{T}/getStickerSet", params={"name": name}).json()
    if not r.get("ok"):
        sys.exit(f"getStickerSet: {r.get('description')}")
    st = r["result"]["stickers"]
    print(r["result"]["title"], r["result"]["sticker_type"], len(st))
    cols, C = 10, 128
    sheet = Image.new("RGB", (cols * C, (len(st) + cols - 1) // cols * C), (40, 40, 48))
    d, items = ImageDraw.Draw(sheet), []
    for i, s in enumerate(st):
        items.append({"n": i, "id": s.get("custom_emoji_id"), "emoji": s.get("emoji")})
        src = s if not (s.get("is_animated") or s.get("is_video")) else (s.get("thumbnail") or s)
        x, y = i % cols * C, i // cols * C
        try:
            path = get(f"https://api.telegram.org/bot{T}/getFile", params={"file_id": src["file_id"]}).json()["result"]["file_path"]
            f = out / f"{i}{Path(path).suffix}"; f.write_bytes(get(f"https://api.telegram.org/file/bot{T}/{path}").content)
            if f.suffix == ".webm":
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-frames:v", "1", str(f.with_suffix(".png"))], check=True); f = f.with_suffix(".png")
            im = Image.open(f).convert("RGBA"); im.thumbnail((100, 100)); sheet.paste(im, (x + 22, y + 14), im)
        except Exception as e:
            print("нет превью", i, type(e).__name__)
        d.text((x + 3, y + 3), str(i), fill="white")
    sheet.save(out / "sheet.jpg", quality=85)
    (out / "set.json").write_text(json.dumps(items, ensure_ascii=False, indent=0), "utf-8")
    print(json.dumps(items, ensure_ascii=False))


main(sys.argv[1], sys.argv[2])
