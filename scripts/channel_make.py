"""Посты и сторис для лички владельца по заданию бота (bot/windrop.js, событие tg_make).

spec["t"]: win — занос из ленты сайта, pay — выплата за TikTok, sum — сводка выплат за неделю, promo — промокод, raf — розыгрыш, new — новинки сайта.
spec["v"] — номер варианта текста (кнопка «🔁 Другой текст»).
Задание читаем из файла события, а не из env, и не печатаем: репозиторий публичный, промокод не должен попасть в журнал.

Выигрыш бота (is_bot не False) — только демо-пост: без ника, со строкой DEMO в тексте и без сторис.
Строку не убирать: без неё пост выдаёт выигрыш бота за выигрыш живого человека.
"""
import html, io, json, os, sys, tempfile, traceback, zlib
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import requests
from PIL import Image
import channel_card, channel_clip, channel_post

SITE = channel_post.SITE
# start= — бот роликов запускается сразу у тех, кто с ним уже общался; новичку Телеграм показывает кнопку «Старт»
CLIPS = '<a href="https://t.me/windrop_clips_bot?start=post">@windrop_clips_bot</a>'
MSK = timezone(timedelta(hours=3))
MONTH = "января февраля марта апреля мая июня июля августа сентября октября ноября декабря".split()
ICON = {"/slot": "🎰", "/jelly": "🍭", "/bark": "🎸", "/portgold": "⚓", "/wheel": "🎡", "/crash": "🚀", "/mines": "💣", "/upgrade": "⬆️",
        "/icefish": "🐟", "/plinko": "🔻", "/flight": "✈️", "/blackjack": "🃏", "/road": "🐸", "/merge": "🧩", "/kirka": "⛏️", "/arena": "⚔️", "/tower": "🗼"}
LIMITS = {"real": 25, "bot": 50}  # запасные пороги; настоящие присылает бот (кнопка «⚙️ Пороги»)
DEMO = "🧪 Это демо-пост: выигрыш бота, а не реального игрока."


def num(v):
    return f"{round(float(v)):,}".replace(",", " ")


def rub(v):
    return num(v) + " ₽"


def mult(v):
    return f"{float(v):.2f}".rstrip("0").rstrip(".").replace(".", ",")


def many(n, one, few, lot):
    n = abs(int(n)) % 100
    return lot if 10 < n < 20 else one if n % 10 == 1 else few if 1 < n % 10 < 5 else lot


def esc(s):
    """Чужой текст в пост. Двоеточие прячем: «:имя:» не должно сработать как фирменный эмодзи."""
    return html.escape(str(s)).replace(":", "&#58;")


def pick(items, n, spec):
    return items[(n + int(spec.get("v") or 0)) % len(items)]


def seed(*a):
    return zlib.crc32("|".join(map(str, a)).encode())


def fetch(url):
    r = requests.get(url if url.startswith("http") else SITE + url, timeout=30, headers={"User-Agent": "windrop-farm"})
    r.raise_for_status()
    return r


def site(path):
    return fetch(path).json()


# ── Занос из ленты
HEAD_REAL = ["А В WinDrop ЗАНОС НА {a}!", "{p} РАЗНОСИТ {g}!", "{x} В {g}!", "{p} ЗАБИРАЕТ {a}!", "СО СТАВКИ {s} — СРАЗУ {a}!", "ЖИРНЫЙ ЗАНОС: {x}!", "{p} ЛОВИТ {x}!"]
HEAD_DEMO = ["{x} В {g}!", "ЗАНОС НА {a}!", "{g} РАЗДАЁТ: {x}!", "{x} И {a} СРАЗУ!", "ЖИРНЫЙ ИКС: {x}!", "ВОТ ТАК БЫВАЕТ: {x}!"]
NOTE_REAL = ["Поздравляем с таким результатом! :rocket::fire:", "Вот это игра, так держать! :crown::fire:", "Вот это занос, поздравляем! :moneybag::rocket:",
             "GG, забираем и радуемся! :gg::fire:", "Залетело как надо, поздравляем! :diamond_star::rocket:"]
NOTE_DEMO = ["Вот так выглядит жирный икс в {g} :rocket::fire:", "{g} умеет и так :diamond_star::fire:", "Такие иксы бывают в {g} :moneybag::rocket:",
             "Заглянуть в {g} можно по кнопке ниже :down::fire:", "Редкий икс, {g} сегодня жжёт :fire::gg:"]


def is_real(w):
    return w.get("is_bot") is False


def passes(w):
    low = {**LIMITS, **(w.get("lim") or {})}["real" if is_real(w) else "bot"]
    return bool(low) and float(w.get("multiplier") or 0) >= low


def win(w):
    real, case = is_real(w), w["kind"] == "case"
    x, a, st, game = mult(w["multiplier"]), rub(w["amount"]), rub(w["stake"]), f"«{w['game']}»"
    n, nick = seed(w["key"]), esc(w["player"])
    title = pick(HEAD_REAL if real else HEAD_DEMO, n, w).format(x="x" + x, a=a, g=esc(game.upper()), p=nick, s=st).replace("СО СТАВКИ", "ИЗ КЕЙСА ЗА" if case else "СО СТАВКИ")
    note = pick(NOTE_REAL if real else NOTE_DEMO, n // 7, w).format(g=esc(game))
    prize = f" (<b>{esc(w['title'])}</b>)" if case and w.get("title") else ""
    if real:
        lead = f"Наш игрок <b>{nick}</b> поймал сочный икс {'в кейсе' if case else 'в игре'} {esc(game)} :diamond_star:"
        fact = f"из кейса за {st} выпал приз на <b>{a}</b>{prize}" if case else f"со ставки {st} вышло <b>{a}</b>"
    else:
        lead = DEMO
        fact = f"кейс за {st}, выигрыш <b>{a}</b>{prize}" if case else f"ставка {st}, выигрыш <b>{a}</b>"
    emo = ":x100:" if float(w["multiplier"]) >= 100 else ":win:"
    if case:
        slug = w["link"].rsplit("/", 1)[-1]
        art = next((c["image_url"] for c in site("/api/cases") if c["slug"] == slug), None)
    else:
        art = f"/art/comic/st-{w.get('game_key') or w['link'].strip('/')}.webp"
    return {"post": {"title": title, "lead": lead, "quote": f"{emo} <b>x{x}</b> — {fact}", "note": note,
                     "game": f"{'📦' if case else ICON.get(w['link'], '🎮')} {w['game']}", "path": w["link"]},
            "card": ("ЗАНОС", w["game"].upper(), w["player"] if real else None, "×" + x, ("КЕЙС " if case else "СТАВКА ") + st, ("" if case else "+") + a),
            "art": art, "story": real}


# ── Выплата за TikTok: ник, сумму и просмотры присылает владелец
def pay(s):
    top = (site("/api/bonuses").get("earn") or {}).get("top_rub")
    rate = f"до {rub(top)} за 1000 просмотров" if top else "за каждый набравший просмотры"
    r, who, n = rub(s["rub"]), esc(s["nick"]), seed(s["nick"], s["rub"], s["views"])
    views = many(s["views"], "просмотр", "просмотра", "просмотров")
    return {"post": {
        "title": pick([f"ВЫПЛАТА ЗА TIKTOK: {r}!", f"{r} ЗА ОДИН РОЛИК!", f"РОЛИК В TIKTOK ПРИНЁС {r}!", f"ПЛАТИМ ЗА ТИКТОКИ: ЕЩЁ {r}!"], n, s),
        "lead": pick([f"Автор <b>{who}</b> снял ролик про WinDrop и получил выплату :moneybag:", f"Ролик от <b>{who}</b> набрал просмотры, деньги уже у автора :moneybag:"], n // 7, s),
        "quote": f":dollar: <b>{num(s['views'])}</b> {views} — <b>{r}</b>",
        "note": pick([f"Снимай ролики про WinDrop, платим {rate}. Заявки: {CLIPS} :rocket:", f"Хочешь так же? Условия на сайте, заявки в {CLIPS} :fire:",
                      f"Следующим может быть твой ролик, платим {rate}. Подать заявку: {CLIPS} :rocket::fire:"], n // 7, s),
        "game": "💸 Заработать", "path": "/earn"},
        "card": ("ВЫПЛАТА", "ЗА TIKTOK", s["nick"], num(s["views"]), views.upper(), "+" + r), "art": "/art/comic/stk-gold.webp", "story": True}


# ── Сводка выплат за неделю: два числа присылает владелец, карточка — анимация из channel_clip
def total(s, today=None):
    week = ((today or datetime.now(MSK).date()) - date(2026, 12, 24)).days // 7  # каждую неделю следующий вариант текста
    top = (site("/api/bonuses").get("earn") or {}).get("top_rub")
    rate = f"платим до {rub(top)} за 1000 просмотров" if top else "платим за просмотры"
    r, views = rub(s["rub"]), many(s["views"], "просмотр", "просмотра", "просмотров")
    return {"post": {
        "title": pick([f"ВЫПЛАТИЛИ {r} ЗА НЕДЕЛЮ!", f"{r} АВТОРАМ ЗА НЕДЕЛЮ!", f"НЕДЕЛЯ В ЦИФРАХ: ВЫПЛАТИЛИ {r}!", f"ЕЩЁ {r} УШЛО АВТОРАМ РОЛИКОВ!"], week, s),
        "lead": pick(["Столько за 7 дней заработали авторы роликов с WinDrop :moneybag:", "Всё это за 7 дней получили те, кто снимает ролики с WinDrop :moneybag:",
                      "Считаем выплаты авторам роликов с WinDrop за последние 7 дней :moneybag:"], week, s),
        "quote": f":dollar: <b>{r}</b> уже на балансах авторов<br>:fire: <b>{num(s['views'])}</b> {views} набрали оплаченные ролики",
        "note": pick([f"Твой ролик может быть следующим: {rate}. Заявки принимает {CLIPS} :rocket::fire:", f"Хочешь так же? Снимай ролик с WinDrop, {rate}. Заявки принимает {CLIPS} :rocket:",
                      f"Условия по кнопке «Заработать», {rate}. Заявки принимает {CLIPS} :fire:"], week, s),
        "game": "💸 Заработать", "path": "/earn"},
        "card": ("ВЫПЛАТИЛИ", "ЗА НЕДЕЛЮ", "авторам роликов", num(s["views"]), views.upper(), r), "art": channel_clip.hero, "story": True, "clip": True}


# ── Промокод: код и условия присылает владелец
def promo(s):
    what, cond, n = s["what"], s.get("cond") or [], seed(s["code"], s["what"])
    big = esc(what.upper())
    return {"post": {
        "title": pick(["ЛОВИ ПРОМОКОД!", f"ПРОМОКОД: {big}!", f"{big} ПО ПРОМОКОДУ!", "НОВЫЙ ПРОМОКОД ДЛЯ СВОИХ!"], n, s),
        "lead": pick(["Вводи код в разделе «Бонусы» и забирай :gift:", "Нажми на код, чтобы скопировать, и введи его в «Бонусах» :gift:"], n // 7, s),
        "quote": f":win: <code>{esc(s['code'])}</code> — <b>{esc(what)}</b>",
        "note": (f"Условия: {esc(', '.join(cond))} :timer:" if cond else pick(["Забирай и заходи играть :rocket::fire:", "Дарим просто так, лови :fire:"], n, s)),
        "game": "🎁 Бонусы", "path": "/bonuses"},
        "card": ("ЛОВИ", "ПРОМОКОД", None, what.upper(), (cond[0] if cond else "в бонусах").upper(), s["code"]), "art": "/art/comic/stk-gift.webp", "story": True}


# ── Розыгрыш сайта: данные берём на момент поста
PERIOD = {"day": "Каждый день", "week": "Каждую неделю"}


def ends(end, now):
    """Время итогов по Москве. Полночь пишем двумя датами: «в 00:00 24 декабря» многие читают как вечер 24-го."""
    end, now = end.astimezone(MSK), now.astimezone(MSK)
    if (end.hour, end.minute) == (0, 0):
        eve = end - timedelta(days=1)
        return "сегодня в полночь" if eve.date() == now.date() else f"в полночь с {eve.day} на {end.day} {MONTH[end.month - 1]}"
    return ("сегодня" if end.date() == now.date() else f"{end.day} {MONTH[end.month - 1]}") + f" в {end:%H:%M}"


def raf(s, now=None):
    now = now or datetime.now(timezone.utc)
    g = next((x for x in site("/api/bonuses")["giveaways"]["items"] if x["period"].strip() == PERIOD[s["per"]]), None)
    if not g or datetime.fromisoformat(g["ends_at"]) <= now:
        return None
    end, item, day = datetime.fromisoformat(g["ends_at"]), g["item"], s["per"] == "day"
    name, val, low, n = esc(item["name"]), rub(item["value"]), rub(g["min_rub"]), seed(g["key"], g["round_id"])
    hours = round((end - now).total_seconds() / 3600)
    left = f"{hours} {many(hours, 'ЧАС', 'ЧАСА', 'ЧАСОВ')}" if hours else "МЕНЬШЕ ЧАСА"
    last = s.get("stage") == "last" and hours <= 6
    one = g.get("winners", 1) == 1
    when, wins = ends(end, now), "победитель один" if one else f"победителей {g['winners']}"
    heads = ([f"{left} ДО ИТОГОВ!", f"РОЗЫГРЫШ: ОСТАЛОСЬ {left}!", f"СКОРО УЗНАЕМ, КТО ЗАБЕРЁТ {esc(item['name'].upper())}!"] if last else
             [f"РАЗЫГРЫВАЕМ {esc(item['name'].upper())} ЗА {val}!", f"РОЗЫГРЫШ {'ДНЯ' if day else 'НЕДЕЛИ'}: ПРИЗ ЗА {val}!", f"КТО ЗАБЕРЁТ {esc(item['name'].upper())}?"])
    clock = end.astimezone(MSK)
    return {"post": {
        "title": pick(heads, n, s),
        "lead": f"{'Дневной' if day else 'Недельный'} розыгрыш на WinDrop, {wins} :gift:",
        "quote": f":gem: <b>{name}</b> ({esc(item['subtitle'])}) — <b>{val}</b>" if item.get("subtitle") else f":gem: <b>{name}</b> — <b>{val}</b>",
        "note": pick([f"Чтобы попасть, нужно одно пополнение от {low}. Участников сейчас: {g['participants']}. Итоги {when} по Москве :timer:",
                      f"Условие одно: пополнение от {low} одним платежом. Итоги {when} по Москве, участников пока {g['participants']} :timer:"], n // 7, s),
        "game": "🎁 Розыгрыши", "path": "/bonuses"},
        "card": (*(("ОСТАЛОСЬ", left) if last else ("РОЗЫГРЫШ", "ДНЯ" if day else "НЕДЕЛИ")), item["name"],
                 "ДО 00:00" if (clock.hour, clock.minute) == (0, 0) else f"ДО {clock:%H:%M}" if clock.date() == now.astimezone(MSK).date() else f"ДО {clock:%d.%m}", "ОТ " + low, val),
        "art": item["image_url"], "story": True}


# ── Новинки сайта
def new(s):
    cases = [c for c in site("/api/cases") if c["slug"] in (s.get("cases") or [])]
    games = []
    for g in s.get("games") or []:
        meta = site(f"/api/seo/meta?path=%2F{g}")
        if meta.get("canonical"):  # у неизвестного раздела сайт отдаёт общий заголовок
            games.append({"key": g, "name": meta["title"].split(" — ")[0], "about": meta.get("description") or ""})
    n = seed(*(s.get("cases") or []), *(s.get("games") or []))
    if len(cases) + len(games) == 0:
        return None
    if len(cases) + len(games) > 1:
        rows = [f"🎮 <b>{esc(g['name'])}</b>" for g in games] + [f"📦 <b>{esc(c['name'])}</b> — {rub(c['price'])}" for c in cases]
        k = len(rows)
        what = many(k, "НОВИНКА", "НОВИНКИ", "НОВИНОК") if games else many(k, "НОВЫЙ КЕЙС", "НОВЫХ КЕЙСА", "НОВЫХ КЕЙСОВ")
        return {"post": {"title": pick([f"{k} {what} НА САЙТЕ!", f"ОБНОВА НА WinDrop: {k} {what}!"], n, s), "lead": "Уже можно открывать :chest:",
                         "quote": "<br>".join(rows[:8]) + (f"<br>и ещё {k - 8}" if k > 8 else ""), "note": "Заходи смотреть первым :rocket::fire:",
                         "game": "📦 Все кейсы" if cases else f"🎮 {games[0]['name']}", "path": "/cases" if cases else f"/{games[0]['key']}"},
                "card": ("НОВИНКИ", "НА САЙТЕ", None, f"ОТ {rub(min(c['price'] for c in cases))}" if cases else "НОВИНКИ", "УЖЕ НА САЙТЕ", f"{k} {what}"),
                "art": cases[0]["image_url"] if cases else f"/art/comic/st-{games[0]['key']}.webp", "story": True}
    if games:
        g = games[0]
        name = esc(f"«{g['name'].upper()}»")
        return {"post": {"title": pick([f"НОВАЯ ИГРА: {name}!", f"НА WinDrop НОВИНКА: {name}!", f"ВСТРЕЧАЙ {name}!"], n, s), "lead": "Уже на сайте и в боте :rocket:",
                         "quote": f":win: {esc(g['about'] or g['name'])}", "note": "Заходи и пробуй одним из первых :fire:",
                         "game": f"{ICON.get('/' + g['key'], '🎮')} {g['name']}", "path": f"/{g['key']}"},
                "card": ("НОВАЯ", "ИГРА", g["name"], "НОВИНКА", "УЖЕ НА САЙТЕ", g["name"].upper()), "art": f"/art/comic/st-{g['key']}.webp", "story": True}
    c = cases[0]
    name, price, top, k = esc(f"«{c['name'].upper()}»"), rub(c["price"]), rub(c["max_value"]), c["items_count"]
    prizes = many(k, "приз", "приза", "призов")
    return {"post": {"title": pick([f"НОВЫЙ КЕЙС: {name}!", f"НА WinDrop НОВИНКА: КЕЙС {name}!", f"ВСТРЕЧАЙ КЕЙС {name}!"], n, s),
                     "lead": f"Открытие {price}, внутри {k} {prizes} :chest:", "quote": f":gem: Самый дорогой приз — <b>{top}</b>",
                     "note": "Весь список призов видно до открытия :down:", "game": f"📦 {c['name']}", "path": f"/case/{c['slug']}"},
            "card": ("НОВЫЙ", "КЕЙС", c["name"], "ДО " + top, f"{k} {prizes}".upper(), "ЗА " + price), "art": c["image_url"], "story": True}


KINDS = {"win": win, "pay": pay, "sum": total, "promo": promo, "raf": raf, "new": new}


def picture(made, draw=channel_card.card):
    url = made["art"]
    try:
        art = url() if callable(url) else Image.open(io.BytesIO(fetch(url).content))
        art.load()
    except Exception as e:
        print("::warning::нет картинки", url, type(e).__name__)
        art = Image.open(io.BytesIO(fetch("/art/comic/st-cases-winter.webp").content))
    l1, l2, name, *rest = made["card"]
    name = channel_card.clean(name) if name else None  # ник из одних эмодзи — карточка без плашки
    with tempfile.TemporaryDirectory() as t:
        draw(art, channel_card.clean(l1), channel_card.clean(l2), name or None, *map(channel_card.clean, rest), Path(t) / "i.png")
        return (Path(t) / "i.png").read_bytes()


def run(job):
    act, spec, pid, chat = job.get("act", "new"), job["spec"], job.get("pid"), channel_post.owner_id()
    if spec["t"] == "win" and act == "new" and not passes(spec):
        return print("Ниже порога, ничего не шлю.")
    made = KINDS[spec["t"]](spec)
    if not made:
        if spec.get("ask"):
            channel_post.api("sendMessage", {"chat_id": chat, "text": "🎁 Сейчас такого розыгрыша на сайте нет."})
        return print("нечего слать:", spec["t"])
    if act == "story":
        if not made["story"]:
            return print("для демо-поста сторис не делаем")
        m = channel_post.api("sendPhoto", {"chat_id": chat, "caption": "📱 Для истории: сохрани картинку и выложи.",
                                           "reply_markup": json.dumps({"inline_keyboard": [[{"text": "🗑 Убрать", "callback_data": "p:del"}]]}, ensure_ascii=False)},
                             {"photo": ("story.png", picture(made, channel_card.story))})
        size = max(((p["width"], p["height"]) for p in m.get("photo") or []), default="")
        return print("сторис:", spec["t"], m.get("message_id"), size)
    post, image = made["post"], channel_clip.clip(made["card"]) if made.get("clip") else picture(made)
    if act == "alt":
        channel_post.edit_post(post, image, chat, job["mid"])
        channel_post.mark(post, chat, job["mid"], pid, made["story"], ctl=job.get("ctl"))
        return print("текст заменён:", spec["t"], "вариант", spec.get("v"))
    mid = channel_post.send_post(post, image, chat)
    if mid:
        channel_post.mark(post, chat, mid, pid, made["story"])
    print("отправлен:", spec["t"], ("живой игрок" if made["story"] else "демо") + " x" + mult(spec["multiplier"]) if spec["t"] == "win" else "")


def main():
    job = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text("utf-8")).get("client_payload") or {}
    if not job.get("spec"):
        return print("Пустое задание.")
    try:
        run(job)
    except Exception as e:
        # для промокода — только тип ошибки: в тексте может оказаться сам код
        print(f"::error::{job['spec'].get('t')}: {type(e).__name__}")
        if job["spec"].get("t") != "promo":
            traceback.print_exc()
        if job["spec"].get("t") in ("pay", "sum", "promo") or job["spec"].get("ask") or job.get("act") != "new":  # владелец ждёт ответа
            channel_post.api("sendMessage", {"chat_id": channel_post.owner_id(), "text": f"❌ Не получилось ({type(e).__name__}). Попробуй ещё раз."})
        return 1


if __name__ == "__main__":
    sys.exit(main())
