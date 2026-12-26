"""Форматтер проверки TikTok-аккаунта. Основа — код владельца (26.12.2026): модели, вердикты, смайлы, блоки ├ └.
Что исправлено против исходного файла:
  • пример падал на строке p4.forecast.expected = 900 (прогноза нет, а его правят) — строка убрана;
  • human(999950) давал «1000 тыс.» — теперь «1 млн»;
  • даты считались в UTC — теперь МСК;
  • убрано то, чего на открытой странице TikTok нет: скачивания и «Галерея / Камера». Совет про галерею был вписан руками и цифрами не подтверждён;
  • «Риск» у уже вышедшего ролика убран: тень видно точно, гадать не о чем. Риск считается только для следующего поста, по нашим данным (tt_shadow.py).
Добавлено: таблицы для Rich Message (table_report)."""
import datetime as dt
import html
from dataclasses import dataclass, field
from typing import Optional

MSK = dt.timezone(dt.timedelta(hours=3))
MONTHS_RU = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь", "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]
GEO_RU = {"RU": "Россия", "CH": "Швейцария", "KZ": "Казахстан", "BY": "Беларусь", "UA": "Украина", "UZ": "Узбекистан", "KG": "Киргизия", "AM": "Армения", "GE": "Грузия", "AZ": "Азербайджан",
          "MD": "Молдова", "US": "США", "DE": "Германия", "FR": "Франция", "GB": "Великобритания", "NL": "Нидерланды", "PL": "Польша", "TR": "Турция", "FI": "Финляндия", "SE": "Швеция",
          "ES": "Испания", "IT": "Италия", "CZ": "Чехия", "AT": "Австрия", "RS": "Сербия", "LV": "Латвия", "LT": "Литва", "EE": "Эстония", "IL": "Израиль", "AE": "ОАЭ", "TH": "Таиланд", "ID": "Индонезия",
          "JP": "Япония", "KR": "Корея", "CA": "Канада", "BR": "Бразилия", "SG": "Сингапур"}


@dataclass
class Geo:
    code: str

    def __str__(self) -> str:
        c = self.code.upper()
        flag = "".join(chr(0x1F1E6 + ord(x) - 65) for x in c) if len(c) == 2 and c.isalpha() else "🏳️"
        return f"{flag} {GEO_RU.get(c, c)}"


@dataclass
class Forecast:
    expected: int                       # сколько наберёт за три дня после выхода
    verified: bool = False              # сверен ли с фактом
    hit: Optional[bool] = None          # сбылся ли (±30 %)

    def __str__(self) -> str:
        if not self.verified:
            return f"наберёт около {human(self.expected)}"
        return f"{'сбылся ✅' if self.hit else 'не сбылся ❌'} (ждали: около {human(self.expected)})"


@dataclass
class Post:
    index: int
    date: dt.datetime
    title: str = ""
    url: str = ""
    views: int = 0
    likes: int = 0
    comments: int = 0
    shares: int = 0
    saves: int = 0
    shadow: Optional[bool] = False      # None — страница не открылась
    pinned: bool = False
    ai_flag: bool = False               # «создано ИИ»
    ad_flag: bool = False               # «рекламный контент»
    geo: Optional[Geo] = None
    forecast: Optional[Forecast] = None
    age_h: float = 0
    mark: bool = False                  # ролик, про который спросили


@dataclass
class AccountReport:
    username: str
    name: str = ""
    posts: list = field(default_factory=list)
    next_post_risk: Optional[int] = None
    risk_why: str = ""
    forecasts_total: int = 0
    forecasts_hit: int = 0
    forecasts_note: str = ""
    usual: Optional[int] = None         # медиана за три дня после выхода
    followers: Optional[int] = None
    likes: Optional[int] = None
    videos: Optional[int] = None
    k1: Optional[tuple] = None          # (сколько роликов набрали 1000+, из скольких)
    advice: str = ""

    @property
    def dark(self) -> list:
        return [p for p in self.posts if p.shadow]

    @property
    def seen(self) -> list:
        return [p for p in self.posts if p.shadow is not None]

    @property
    def status(self) -> tuple:
        if not self.seen:
            return "❔", "не открылся"
        if not self.dark:
            return "💚", "в порядке"
        last = max(self.seen, key=lambda p: p.date)
        return ("❤️‍🩹", "в тени") if last.shadow else ("💛", "тень была, последний ролик уже без неё")


# ---------- утилиты ----------
def human(n: int) -> str:
    """83352 → «83,4 тыс.», 1124632 → «1,1 млн»."""
    if n < 1000:
        return str(n)
    v, unit = (n / 1000, "тыс.") if round(n / 1000, 1) < 1000 else (n / 1_000_000, "млн")
    return f"{v:.1f}".rstrip("0").rstrip(".").replace(".", ",") + f" {unit}"


def num(n) -> str:
    return "—" if n is None else f"{int(n):,}".replace(",", " ")


def about(n: int) -> str:
    """Прогноз без ложной точности: 971 → 970, 1043 → 1 050."""
    step = 10 if n < 1000 else 50 if n < 10_000 else 500 if n < 100_000 else 5000
    return num(round(n / step) * step)


def ru_date(d: dt.datetime) -> str:
    d = d.astimezone(MSK)
    return f"{d.day:02d} {MONTHS_RU[d.month - 1]} {d.year}, {d:%H:%M}"


def risk_emoji(risk: int) -> str:
    return "🟢" if risk < 25 else "🟡" if risk < 50 else "🟠" if risk < 75 else "🔴"


def verdict(views: int) -> tuple:
    """Итог по просмотрам: (смайл, слово, границы). Пороги владельца."""
    for low, e, word, span in ((50_000, "🔥", "хит", "больше 50 тыс."), (20_000, "💪", "сильно", "20–50 тыс."), (5_000, "📈", "хорошо", "5–20 тыс."),
                               (1_000, "👌", "обычно", "1–5 тыс."), (300, "🪫", "слабо", "300–1 тыс.")):
        if views >= low:
            return e, word, span
    return "🧊", "провал", "меньше 300"


# ---------- текстом, блоками ├ └ ----------
def tree(header: str, body: list) -> str:
    return "\n".join([header, *(f"{'└' if i == len(body) - 1 else '├'} {x}" for i, x in enumerate(body))])


def render_post(p: Post) -> str:
    body = [f"Дата: {ru_date(p.date)}", "Тень: " + ("страница не открылась" if p.shadow is None else "ЕСТЬ ⚠️" if p.shadow else "НЕТ ✅")]
    if p.geo:
        body.append(f"ГЕО: {p.geo}")
    if p.ai_flag:
        body.append("🤖 есть метка AI-контента")
    if p.ad_flag:
        body.append("📢 есть метка «рекламный контент»")
    if p.forecast and not p.shadow:
        body.append(f"Прогноз{'' if p.forecast.verified else ':'} {p.forecast}")
    if p.age_h >= 72:
        e, word, span = verdict(p.views)
        body.append(f"Итог: {e} {word} ({span})")
    body.append(f"▶️: {num(p.views)} | ❤️: {num(p.likes)} | 💬: {num(p.comments)} | 🔃: {num(p.shares)} | 💾: {num(p.saves)}")
    return tree(f"📹 Видео {p.index}{' 📌' if p.pinned else ''} {p.title}".rstrip(), body)


def render_account(a: AccountReport) -> str:
    e, word = a.status
    out = [render_post(p) for p in a.posts]
    if a.next_post_risk is not None:
        out.append(tree(f"🏥 Аккаунт: {e} {word}", [f"Риск тени у следующего поста: {risk_emoji(a.next_post_risk)} ~{a.next_post_risk}%"]))
    if a.forecasts_total:
        out.append(f"🔮 Прогнозы: сбылось {a.forecasts_hit} из {a.forecasts_total}")
    return "\n\n".join(out)


# ---------- таблицами (Rich Message) ----------
esc = lambda s: html.escape(str(s if s is not None else ""), quote=False)  # noqa: E731
cell = lambda x, right=True: f'<td align="{"right" if right else "left"}">{x}</td>'  # noqa: E731


def outcome(p: Post) -> str:
    """Прогноз или итог: 🔮 ~970 · 🪫 слабо ✅."""
    if p.shadow:
        return "⚠️ тень"
    if p.age_h < 72:
        return f"🔮 ~{about(p.forecast.expected)}" if p.forecast else "⏳ рано"
    e, word, _ = verdict(p.views)
    return f"{e} {word}" + ((" ✅" if p.forecast.hit else " ❌") if p.forecast and p.forecast.verified else "")


def table_posts(posts: list) -> str:
    rows = []
    for p in posts:
        name = f'<a href="{esc(p.url)}">{esc(p.title)}</a>' if p.url else esc(p.title)
        tags = "".join((" 📌" if p.pinned else "", " 🤖" if p.ai_flag else "", " 📢" if p.ad_flag else ""))
        rows.append("<tr>" + cell(f"{'🎯 ' if p.mark else ''}{name} <i>{p.date.astimezone(MSK):%d.%m}</i>{tags}", False)
                    + f'<td align="center">{"❔" if p.shadow is None else "⚠️" if p.shadow else "✅"}</td>' + cell(f"<b>{num(p.views)}</b>") + cell(outcome(p), False)
                    + cell(num(p.likes)) + cell(num(p.comments)) + cell(num(p.shares)) + cell(num(p.saves)) + "</tr>")
    return ('<table bordered striped><tr><th align="left">📹 Видео</th><th>👻 Тень</th><th>▶️</th><th align="left">🔮 Прогноз / итог</th><th>❤️</th><th>💬</th><th>🔃</th><th>💾</th></tr>'
            + "".join(rows) + "</table>")


def table_account(a: AccountReport) -> str:
    row = lambda k, v: f"<tr>{cell(k, False)}{cell(v, False)}</tr>" if v else ""  # noqa: E731
    geo = sorted({str(p.geo) for p in a.posts if p.geo})
    risk = a.next_post_risk
    return ('<table bordered striped><tr><th align="left">🏥 Аккаунт</th><th align="left">Что вышло</th></tr>'
            + row("👻 Тень", f"{'⚠️ есть' if a.dark else '✅ нет'}: в тени <b>{len(a.dark)} из {len(a.seen)}</b>" if a.seen else "❔ страницы не открылись")
            + row("🛡 Риск у следующего поста", f"{risk_emoji(risk)} <b>~{risk}%</b>{f', {esc(a.risk_why)}' if a.risk_why else ''}" if risk is not None else "")
            + row("📊 Обычно за 3 дня", f"<b>~{about(a.usual)}</b> ▶️ на ролик" if a.usual else "")
            + row("📈 Набрали 1 000+ ▶️", f"{a.k1[0]} из {a.k1[1]}" if a.k1 and a.k1[1] else "")
            + row("🔮 Прогнозы сбылись", f"<b>{a.forecasts_hit} из {a.forecasts_total}</b>{f' {esc(a.forecasts_note)}' if a.forecasts_note else ''}" if a.forecasts_total else "")
            + row("🌍 Откуда постим", ", ".join(geo))
            + row("👥 Подписчики", num(a.followers) if a.followers is not None else "")
            + row("❤️ Лайки", num(a.likes) if a.likes is not None else "")
            + row("🎬 Видео", num(a.videos) if a.videos is not None else "") + "</table>")


LEGEND = ("👻 Тень: ✅ нет, ⚠️ есть, TikTok не пускает ролик в поиск и рекомендации. 🔮 Сколько наберёт за 3 дня после выхода; у старых роликов — итог, ✅ или ❌ рядом — сбылся ли прогноз. "
          "🤖 метка ИИ, 📢 «рекламный контент».")


def table_report(reports: list, when: dt.datetime, legend: bool = True) -> str:
    """Сообщение целиком: по каждому аккаунту — вывод, таблица аккаунта, таблица видео, совет."""
    out = [f"<h2>🩺 Тень и прогноз · {when.astimezone(MSK):%d.%m, %H:%M} МСК</h2>"]
    if len(reports) > 1:
        out.append('<table bordered striped><tr><th align="left">👤 Аккаунт</th><th>👻 Тень</th><th>🛡 Риск</th><th>📊 Обычно</th></tr>' + "".join(
            "<tr>" + cell(f"{a.status[0]} <b>{esc(a.name or a.username)}</b>", False) + f'<td align="center">{"⚠️" if a.dark else "✅" if a.seen else "❔"} {len(a.dark)} из {len(a.seen)}</td>'
            + cell(f"{risk_emoji(a.next_post_risk)} ~{a.next_post_risk}%" if a.next_post_risk is not None else "—") + cell(f"~{about(a.usual)}" if a.usual else "—") + "</tr>" for a in reports) + "</table>")
    for a in reports:
        e, word = a.status
        out.append(f'<h3>{e} <a href="https://www.tiktok.com/@{esc(a.username)}">{esc(a.name or "@" + a.username)}</a>: {word}</h3>')
        out.append(table_account(a))
        if a.posts:
            out.append(table_posts(a.posts))
        if a.advice:
            out.append(f"<p>🛠 <b>Совет:</b> {esc(a.advice)}</p>")
    return "".join(out) + (f"<footer>{LEGEND}</footer>" if legend else "")
