#!/usr/bin/env python3
"""«🩺 Тень и прогноз»: проверка аккаунтов TikTok и их последних видео, таблицей в личку бота.

Берём только открытую страницу ролика (то же видит любой зритель в браузере):
  тень     — поле indexEnabled: если его нет, TikTok не пускает ролик в поиск и рекомендации;
  прогноз  — сколько ролик наберёт за три дня после выхода: по кривой роста наших роликов и по медиане аккаунта (forecast);
  риск     — вероятность тени у следующего поста: считаем переходы «какой был прошлый пост → какой вышел следующий» по журналу.
Журнал stats/shadow.json — только наши аккаунты: чужие проверяем один раз и ничего о них не храним.

Запуски (воркфлоу tg-shadow): кнопка в боте; auto — через час и через четыре после выхода поста, пишет, только если тень есть; daily — раз в сутки молча."""
import argparse
import concurrent.futures as cf
import datetime as dt
import glob
import json
import math
import os
import re
import statistics as st
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tt_format as f  # noqa: E402
from tt_accounts import accounts  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(ROOT, "stats", "shadow.json")
LAST = 8                                           # сколько последних роликов смотреть
# Доля просмотров, набранных к этому часу, от просмотров к 72 часам: по 27 замерам наших роликов за декабрь 2026
CURVE = [(.3, .07), (1, .09), (2.5, .22), (7, .50), (9.3, .70), (13, .78), (24, .81), (32, .84), (48, .90), (54, .94), (72, 1.0), (100, 1.07), (125, 1.12), (150, 1.16), (175, 1.21), (200, 1.26)]
# Проверка прогноза задним числом на тех же роликах, возраст от шести часов, допуск ±30 %
PAST = (25, 26)


# ---------- прогноз ----------
def grown(h: float) -> float:
    if h <= CURVE[0][0]:
        return CURVE[0][1] * max(h, .05) / CURVE[0][0]
    for (a, x), (b, y) in zip(CURVE, CURVE[1:]):
        if h <= b:
            return x + (y - x) * (math.log(h) - math.log(a)) / (math.log(b) - math.log(a))
    return CURVE[-1][1]


def forecast(views: int, age_h: float, usual: float | None) -> int | None:
    """Просмотры к 72 часам. Чем старше ролик, тем больше верим его собственным цифрам, а не медиане аккаунта."""
    now = views / grown(age_h) if views else 0
    if not usual:
        return round(now) if now and age_h >= 6 else None
    w = min(1.0, max(0.0, math.log(max(age_h, .3) / .3) / math.log(24 / .3)))
    return round(math.exp((1 - w) * math.log(usual) + w * math.log(max(now, 1))))


def usual(vids: list, before: float, now: float) -> float | None:
    """Медиана последних восьми роликов, вышедших до before: просмотры, приведённые к 72 часам."""
    q = [v["view_count"] / grown((now - v["create_time"]) / 3600) for v in sorted(vids, key=lambda v: -v["create_time"])
         if v["create_time"] < before and now - v["create_time"] >= 24 * 3600 and v.get("view_count")][:8]
    return st.median(q) if len(q) >= 3 else None


# ---------- страницы ----------
def page(user: str, vid: str) -> dict | None:
    """Данные открытой страницы ролика (itemStruct) или None."""
    for i in range(2):
        with tempfile.TemporaryDirectory() as d:
            try:
                subprocess.run([sys.executable, "-m", "yt_dlp", "--write-pages", "--skip-download", "-J", "--no-warnings", f"https://www.tiktok.com/@{user}/video/{vid}"],
                               cwd=d, capture_output=True, timeout=70)
            except subprocess.TimeoutExpired:
                continue
            for name in sorted(glob.glob(d + "/*.dump")):
                m = re.search(r'id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', open(name, encoding="utf-8", errors="replace").read(), re.S)
                det = (json.loads(m[1]).get("__DEFAULT_SCOPE__", {}).get("webapp.video-detail") or {}) if m else {}
                it = (det.get("itemInfo") or {}).get("itemStruct")
                if it:
                    return it
        time.sleep(3 * (i + 1))
    return None


def title_of(text: str) -> str:
    t = " ".join(w for w in (text or "").strip().split("\n")[0].split() if not w.startswith("#")) or "без названия"
    if len(t) <= 30:
        return t
    cut = t[:29]
    return (cut[: cut.rfind(" ")] if cut.rfind(" ") > 14 else cut).rstrip(" ,.:;—-") + "…"


# ---------- журнал и риск ----------
def load() -> dict:
    log = json.load(open(LOG, encoding="utf-8")) if os.path.exists(LOG) else {"videos": {}}
    log["was"] = json.loads(json.dumps(log["videos"]))
    return log


def save(log: dict, delta: str = ""):
    """Журнал на диск. delta — сюда же отдельно только ролики, которые проверили сейчас: воркфлоу вольёт их в свежий журнал (--merge),
    и две проверки одновременно не затрут друг друга."""
    if delta:
        json.dump({k: v for k, v in log["videos"].items() if v != log.get("was", {}).get(k)}, open(delta, "w", encoding="utf-8"), ensure_ascii=False)
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    rows = sorted(log["videos"].items(), key=lambda kv: kv[1]["t"])
    with open(LOG, "w", encoding="utf-8") as fh:      # по строке на ролик: соседние правки реже сталкиваются
        fh.write('{"videos": {\n' + ",\n".join(f"{json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in rows) + "\n}}\n")


def moves(log: dict) -> dict:
    """Переходы по журналу: прошлый пост аккаунта ok / dark / first → [сколько раз следующий был в тени, сколько всего]."""
    out, last = {"ok": [0, 0], "dark": [0, 0], "first": [0, 0]}, {}
    for v in sorted(log["videos"].values(), key=lambda v: v["t"]):
        if v.get("i") is None:
            continue
        k = {None: "first", 1: "ok", 0: "dark"}[last.get(v["u"])]
        out[k][0] += v["i"] == 0
        out[k][1] += 1
        last[v["u"]] = v["i"]
    return out


def risk(log: dict, last_dark: bool | None) -> tuple[int, str]:
    """Риск тени у следующего поста, %, и на чём он держится. Сглаживаем, чтобы из пяти случаев не выходило ровно 0 или 100."""
    bad, n = moves(log)["first" if last_dark is None else "dark" if last_dark else "ok"]
    was = "первый пост аккаунта" if last_dark is None else "после тени" if last_dark else "после ролика без тени"
    return round((bad + 1) / (n + 2) * 100), f"{was}: {bad} из {n} раз"


# ---------- проверка ----------
def check(user: str, now: float, log: dict, only: str = "", last: int = LAST) -> f.AccountReport:
    from tg_stats import public_videos
    mine = next((a for a in accounts().values() if a["username"].lower() == user.lower()), None)
    vids = [v for v in public_videos(user) if v.get("create_time")]
    vids.sort(key=lambda v: -v["create_time"])
    pick = vids[:last]
    if only and only not in [v["id"] for v in pick]:
        pick = [v for v in vids if v["id"] == only][:1] + pick[: last - 1]
    with cf.ThreadPoolExecutor(4) as ex:
        pages = dict(zip([v["id"] for v in pick], ex.map(lambda v: page(user, v["id"]), pick)))
    rep, total = f.AccountReport(username=user, name=(mine or {}).get("name") or ""), []
    for k, v in enumerate(sorted(pick, key=lambda v: (v["id"] != only, -v["create_time"])), 1):
        it, age = pages[v["id"]], (now - v["create_time"]) / 3600
        s = (it or {}).get("stats") or {}
        views = int(s.get("playCount") or v.get("view_count") or 0)
        p = f.Post(index=k, date=dt.datetime.fromtimestamp(v["create_time"], f.MSK), title=title_of(v.get("video_description")), url=v["share_url"], views=views,
                   likes=int(s.get("diggCount") or v.get("like_count") or 0), comments=int(s.get("commentCount") or v.get("comment_count") or 0),
                   shares=int(s.get("shareCount") or v.get("share_count") or 0), saves=int(s.get("collectCount") or 0),
                   shadow=None if it is None else not it.get("indexEnabled"), pinned=bool((it or {}).get("isPinnedItem")), ai_flag=(it or {}).get("aigcLabelType") not in (None, 0, "", "0"),
                   ad_flag=bool((it or {}).get("isAd") or (it or {}).get("brandOrganicType")), geo=f.Geo(it["locationCreated"]) if it and it.get("locationCreated") else None,
                   age_h=age, mark=v["id"] == only)
        rec = log["videos"].get(v["id"]) if mine else None
        exp = forecast(views, age, usual(vids, v["create_time"], now)) if age < 72 and not p.shadow else None
        if mine and it is not None:
            rec = rec or {"u": user, "t": v["create_time"]}
            rec.update({"i": 0 if p.shadow else 1, "v": views, "h": round(age, 1), "ai": int(p.ai_flag), "ad": int(p.ad_flag)})
            if exp and "f" not in rec and 1 <= age < 48:
                rec["f"] = [exp, round(age, 1)]                        # первый прогноз держим как был: по нему и сверяемся
            if "f" in rec and age >= 72 and "ok" not in rec:
                rec["ok"] = int(1 / 1.3 <= views / grown(age) / rec["f"][0] <= 1.3)
            log["videos"][v["id"]] = rec
        if age < 72 and exp:
            p.forecast = f.Forecast(exp)
        elif rec and "ok" in rec:
            p.forecast = f.Forecast(rec["f"][0], True, bool(rec["ok"]))
        if it and it.get("authorStats"):
            total.append((v["create_time"], it["authorStats"]))
        rep.posts.append(p)
    if total:
        a = max(total, key=lambda x: x[0])[1]
        rep.followers, rep.likes, rep.videos = a.get("followerCount"), a.get("heartCount") or a.get("heart"), a.get("videoCount")
    done = [v["ok"] for v in log["videos"].values() if v["u"] == user and "ok" in v] if mine else []
    rep.forecasts_total, rep.forecasts_hit, rep.forecasts_note = (len(done), sum(done), "") if done else (PAST[1], PAST[0], "на прошлых наших роликах")
    rep.usual = usual(vids, now, now)
    old = [v for v in vids if now - v["create_time"] >= 72 * 3600]
    rep.k1 = (sum((v.get("view_count") or 0) >= 1000 for v in old), len(old)) if old else None
    fresh = max(rep.seen, key=lambda p: p.date, default=None)
    rep.next_post_risk, rep.risk_why = risk(log, fresh.shadow if fresh else None) if rep.seen or not vids else (None, "")
    rep.advice = advice(rep, fresh, now)
    return rep


def advice(rep: f.AccountReport, fresh, now: float) -> str:
    """Только то, что видно по нашим цифрам."""
    if not fresh or not rep.seen:
        return "Страницы роликов не открылись. Проверь ещё раз через пару минут."
    if fresh.shadow:
        ready = fresh.date + dt.timedelta(hours=48)
        left = (ready.timestamp() - now) / 3600
        tail = f"Следующий ролик лучше выложить не раньше {ready.astimezone(f.MSK):%d.%m, %H:%M}." if left > 0 else "Два дня уже прошли, можно пробовать следующий ролик."
        return f"Последний ролик в тени. У 8BitAnim тень ушла после паузы 34 часа, а с паузами до 26 часов оставалась (у нас это 5 случаев). {tail}"
    if rep.dark:
        return "Тень была, но последний ролик вышел без неё. Выкладывай как обычно, по одному в день."
    return "Тени нет, выкладывай как обычно. Время суток, пометка ИИ и «рекламный контент» на тень у нас не влияли."


# ---------- отправка ----------
def after_post(p: dict, now: float, log: dict):
    """Проверка поста через час (n=1) и через четыре (n=2). Пишем, только если тень есть или ушла."""
    import tg
    user, since, n = p["who"], float(p.get("since") or 0), int(p.get("n") or 1)
    was = {k: v.get("i") for k, v in log["videos"].items()}
    rep = check(user, now, log, last=3)
    new = [x for x in rep.posts if x.date.timestamp() >= since]
    if not new:
        print("новый ролик на странице аккаунта пока не виден")
        return
    x = max(new, key=lambda q: q.date)
    vid = x.url.rstrip("/").split("/")[-1]
    name, link = rep.name or "@" + user, f'<a href="{f.esc(x.url)}">{f.esc(x.title)}</a>'
    text = None
    if x.shadow:
        tail = "Через три часа проверю ещё раз." if n == 1 else f.esc(rep.advice)
        text = f"⚠️ <b>{f.esc(name)}: ролик в тени</b>\n📹 {link}\n▶️ {f.num(x.views)} за {x.age_h:.0f} ч. TikTok не пускает его в поиск и рекомендации.\n{tail}"
    elif n == 2 and was.get(vid) == 0 and x.shadow is False:
        text = f"💚 <b>{f.esc(name)}: тень ушла</b>\n📹 {link}\n▶️ {f.num(x.views)}" + (f", 🔮 ~{f.about(x.forecast.expected)} за 3 дня" if x.forecast else "")
    print(name, x.title, "тень" if x.shadow else "без тени", x.views, "→", "пишу" if text else "молчу")
    for chat in [c for c in str(p.get("chats") or "").split(",") if c] if text else []:
        tg.call("sendMessage", chat_id=chat, text=text, parse_mode="HTML", link_preview_options={"is_disabled": True})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--payload", default="")
    ap.add_argument("--who", default="")
    ap.add_argument("--dry", action="store_true", help="показать таблицу текстом, в чат не слать и журнал не менять")
    ap.add_argument("--delta", default="", help="куда записать изменения журнала")
    ap.add_argument("--merge", default="", help="влить изменения в журнал и выйти")
    a = ap.parse_args()
    if a.merge:
        log = load()
        log["videos"].update(json.load(open(a.merge, encoding="utf-8")))
        return save(log)
    p, now, log = json.loads(a.payload) if a.payload else {"who": a.who or "all"}, time.time(), load()
    chat, ack = p.get("chat_id"), p.get("ack_id")
    if p.get("auto"):
        after_post(p, now, log)
        return save(log, a.delta)
    try:
        who = str(p.get("who") or "all").lstrip("@")
        users = [x["username"] for x in accounts().values()] if who == "all" else [who]
        reps, bad = [], []
        for u in users:
            try:
                reps.append(check(u, now, log, str(p.get("video") or "")))
            except Exception as e:  # noqa: BLE001 — один аккаунт не должен ронять остальные
                bad.append(f"@{u}: {str(e)[:160]}")
        if not reps:
            raise RuntimeError("; ".join(bad) + ". Проверь ник: аккаунт должен быть открытым и с роликами")
        body = f.table_report(reps, dt.datetime.fromtimestamp(now, f.MSK)) + "".join(f"<p>⚠️ {f.esc(x)}</p>" for x in bad)
        print("\n\n".join(f.render_account(r) for r in reps))
        if not a.dry and not p.get("daily"):
            import tg
            import tg_post
            tg_post.send_rich(int(chat), None, body)
            if ack:
                tg.call("deleteMessage", chat_id=chat, message_id=int(ack))
        if not a.dry:
            save(log, a.delta)
    except Exception as e:
        if ack:
            import tg
            tg.edit_text(chat, ack, f"❌ Проверить не вышло: {tg.esc(str(e)[:350])}.")
        raise


if __name__ == "__main__":
    main()
