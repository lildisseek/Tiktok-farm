"""Занос из ленты сайта → готовый пост владельцу в личку. Событие шлёт бот (watchWins в bot/worker.js).

Выигрыш бота (is_bot не False) — только демо-пост: без ника и с пометкой в тексте. Пометку не убирать:
без неё пост выдаёт выигрыш бота за выигрыш живого человека.
"""
import html, io, json, os, sys, tempfile
from pathlib import Path
import requests
from PIL import Image
import channel_card, channel_post

SITE = channel_post.SITE
MIN = 50  # ниже x50 не шлём никогда, даже при ручном запуске (решение пользователя); в боте то же — WIN_MIN
ICON = {"/slot": "🎰", "/jelly": "🍭", "/bark": "🎸", "/portgold": "⚓", "/wheel": "🎡", "/crash": "🚀", "/mines": "💣", "/upgrade": "⬆️",
        "/icefish": "🐟", "/plinko": "🔻", "/flight": "✈️", "/blackjack": "🃏", "/road": "🐸", "/merge": "🧩", "/kirka": "⛏️", "/arena": "⚔️", "/tower": "🗼"}
HEAD = ["{x} В {g}!", "ЗАНОС НА {a}!", "{g} РАЗДАЁТ: {x}!", "{x} И {a} СРАЗУ!"]
NOTE_REAL = ["Поздравляем с таким результатом! :rocket::fire:", "Красавчик, так держать! :crown::fire:", "Вот это занос, поздравляем! :moneybag::rocket:",
             "GG, забираем и радуемся! :gg::fire:", "Залетело как надо, поздравляем! :diamond_star::rocket:"]
NOTE_DEMO = ["Вот так выглядит жирный икс в {g} :rocket::fire:", "{g} умеет и так :diamond_star::fire:", "Такие иксы бывают в {g} :moneybag::rocket:",
             "Заглянуть в {g} можно по кнопке ниже :down::fire:", "Редкий икс, {g} сегодня жжёт :fire::gg:"]
DEMO = "🧪 Это демо-пост: выигрыш бота, а не реального игрока."


def num(v):
    return f"{round(float(v)):,}".replace(",", " ") + " ₽"


def mult(v):
    return f"{float(v):.2f}".rstrip("0").rstrip(".").replace(".", ",")


def make(w):
    """Запись ленты → (post.json, параметры карточки)."""
    real, case = w.get("is_bot") is False, w["kind"] == "case"
    x, a, st, esc = mult(w["multiplier"]), num(w["amount"]), num(w["stake"]), html.escape
    game = f"«{w['game']}»"
    n = sum(map(ord, w["key"])) + int("".join(filter(str.isdigit, w["key"])) or 0)  # текст меняется от поста к посту
    title = HEAD[n % len(HEAD)].format(x="x" + x, a=a, g=esc(game.upper()))
    emo = ":x100:" if float(w["multiplier"]) >= 100 else ":win:"
    prize = f" (<b>{esc(w['title'])}</b>)" if case and w.get("title") else ""
    lead = f"Наш игрок <b>{esc(w['player'])}</b> поймал сочный икс :diamond_star:" if real else DEMO
    quote = f"{emo} <b>x{x}</b> — " + (f"кейс за {st}, выигрыш <b>{a}</b>{prize}" if case else f"ставка {st}, выигрыш <b>{a}</b>")
    icon = "📦" if case else ICON.get(w["link"], "🎮")
    post = {"title": title, "lead": lead, "quote": quote, "game": f"{icon} {w['game']}", "path": w["link"],
            "note": NOTE_REAL[n // 4 % len(NOTE_REAL)] if real else NOTE_DEMO[n // 4 % len(NOTE_DEMO)].format(g=esc(game))}
    name = channel_card.clean(w["player"]) if real else None
    return post, ("ЗАНОС", channel_card.clean(w["game"].upper()), name, "×" + x, ("КЕЙС " if case else "СТАВКА ") + st, ("" if case else "+") + a)


def fetch(url):
    r = requests.get(url if url.startswith("http") else SITE + url, timeout=30, headers={"User-Agent": "windrop-farm"})
    r.raise_for_status()
    return r


def art(w):
    if w["kind"] == "case":
        slug = w["link"].rsplit("/", 1)[-1]
        url = next((c["image_url"] for c in fetch("/api/cases").json() if c["slug"] == slug), None)
    else:
        url = f"/art/comic/st-{w.get('game_key') or w['link'].strip('/')}.webp"
    try:
        return Image.open(io.BytesIO(fetch(url).content))
    except Exception as e:
        print("::warning::нет картинки", url, type(e).__name__)
        return Image.open(io.BytesIO(fetch("/art/comic/st-cases-winter.webp").content))


def main(w):
    if not w or float(w.get("multiplier") or 0) < MIN:
        return print(f"Заносов от x{MIN} нет, ничего не шлю.")
    if channel_post.load(channel_post.ROOT / "channel/state.json", {}).get("on") is not True:
        return print("Пересылка отключена, пропускаю.")
    post, c = make(w)
    with tempfile.TemporaryDirectory() as t:
        d = Path(t)
        (d / "post.json").write_text(json.dumps(post, ensure_ascii=False), "utf-8")
        channel_card.card(art(w), *c, d / "image.png")
        channel_post.send(d, channel_post.owner_id())
    print("отправлен", w["key"], "живой игрок" if w.get("is_bot") is False else "демо", "x" + mult(w["multiplier"]))


if __name__ == "__main__":
    ev = os.environ.get("WIN", "").strip()
    if ev in ("", "null"):  # ручной запуск — проба на самом большом иксе из текущей ленты
        w = max((x for x in fetch("/api/live").json() if x.get("multiplier") and x.get("stake") and x.get("link")), key=lambda x: x["multiplier"], default=None)
    else:
        w = json.loads(ev)
    sys.exit(main(w))
