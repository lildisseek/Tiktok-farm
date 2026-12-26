#!/usr/bin/env python3
"""Статистика аккаунтов TikTok → тема «Статистика».

Аккаунты = секреты TT_REFRESH_TOKEN (основной, с него постит ферма), TT_REFRESH_TOKEN_2 … _5.
Каждый добавляется через воркфлоу tiktok-auth с номером слота. Нужны разрешения
user.info.basic, user.info.stats, video.list (без них покажет то, что есть, и скажет, чего не хватает).
История для «+N за сутки» хранится в stats/history.json.

--videos (команда /statvideo): сводная таблица по всем каналам и таблица последних видео каждого — просмотры, лайки,
комментарии, репосты, вовлечённость; прирост считается от прошлой такой таблицы (снимок в stats/videos.json).

Аккаунты из config/tiktok-accounts.json, для которых своего токена нет (Mogg City), берутся без него: подписчики и лайки —
из Zernio (секреты ZERNIO_API_KEY, _2, _3), видео — из открытого списка TikTok (yt-dlp), запасной путь — аналитика Zernio.
Аккаунт, который ещё не подключён в Zernio, в таблицу не попадает и появится в ней сам."""
import datetime as dt
import json
import os
import subprocess
import sys

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tg  # noqa: E402
import tt_accounts  # noqa: E402

API = "https://open.tiktokapis.com/v2"
ZERNIO = "https://zernio.com/api/v1"
SLOTS = ["TT_REFRESH_TOKEN"] + [f"TT_REFRESH_TOKEN_{i}" for i in range(2, 6)]
HIST = "stats/history.json"
VSNAP = "stats/videos.json"
VSNAP_DAILY = "stats/videos_daily.json"  # ежедневная таблица в 00:00 сравнивается со вчерашней
LAST_N = 15
MSK = dt.timezone(dt.timedelta(hours=3))


def refresh(rt):
    r = requests.post(f"{API}/oauth/token/", timeout=30, data={
        "client_key": os.environ["TIKTOK_CLIENT_KEY"].strip(),
        "client_secret": os.environ["TIKTOK_CLIENT_SECRET"].strip(),
        "grant_type": "refresh_token", "refresh_token": rt})
    j = r.json()
    if "access_token" not in j:
        raise RuntimeError(f"токен не обновился: {j.get('error')} {j.get('error_description', '')}".strip())
    return j


def save_secret(name, value):
    env = {**os.environ, "GH_TOKEN": (os.environ.get("GH_PAT") or "").strip()}
    r = subprocess.run(["gh", "secret", "set", name, "--repo", os.environ["GITHUB_REPOSITORY"]],
                       input=value, env=env, capture_output=True, text=True)
    print(f"{name}: {'обновлён' if r.returncode == 0 else 'НЕ сохранён: ' + r.stderr.strip()[:150]}")


def user_info(at):
    full = "open_id,display_name,avatar_url,follower_count,following_count,likes_count,video_count"
    for fields in (full, "open_id,display_name,avatar_url"):
        r = requests.get(f"{API}/user/info/", params={"fields": fields}, timeout=30,
                         headers={"Authorization": f"Bearer {at}"})
        j = r.json()
        if (j.get("error") or {}).get("code") in (None, "ok"):
            return j["data"]["user"], fields == full
    raise RuntimeError(f"user/info: {(j.get('error') or {}).get('message')}")


def videos(at, pages=3):
    out, cursor = [], None
    fields = "id,title,video_description,create_time,view_count,like_count,comment_count,share_count,share_url"
    for _ in range(pages):
        body = {"max_count": 20, **({"cursor": cursor} if cursor else {})}
        r = requests.post(f"{API}/video/list/", params={"fields": fields}, json=body, timeout=30,
                          headers={"Authorization": f"Bearer {at}"})
        j = r.json()
        err = (j.get("error") or {}).get("code")
        if err not in (None, "ok"):
            if not out:
                return None  # нет разрешения video.list
            break
        d = j.get("data") or {}
        out += d.get("videos") or []
        if not d.get("has_more"):
            break
        cursor = d.get("cursor")
    return out


def zernio(path, api_key="", **params):
    key = api_key or (os.environ.get("ZERNIO_API_KEY") or "").strip()
    if not key:
        raise RuntimeError("нет секрета ZERNIO_API_KEY")
    r = requests.get(f"{ZERNIO}/{path}", params=params, headers={"Authorization": f"Bearer {key}"}, timeout=40)
    if not r.ok:
        raise RuntimeError(f"Zernio {path}: HTTP {r.status_code}")
    return r.json()


def public_videos(username):
    """Открытый список видео аккаунта: свежие цифры без входа в аккаунт."""
    r = subprocess.run([sys.executable, "-m", "yt_dlp", "--flat-playlist", "-j", "--no-warnings", "--playlist-end", "30",
                        f"https://www.tiktok.com/@{username}"], capture_output=True, text=True, timeout=120)
    out = []
    for line in r.stdout.splitlines():
        d = json.loads(line)
        out.append({"id": str(d["id"]), "video_description": d.get("description") or d.get("title") or "", "create_time": d.get("timestamp") or 0,
                    "view_count": d.get("view_count"), "like_count": d.get("like_count"), "comment_count": d.get("comment_count"),
                    "share_count": d.get("repost_count"), "share_url": f"https://www.tiktok.com/@{username}/video/{d['id']}"})
    if not out:
        raise RuntimeError((r.stderr.strip().splitlines() or ["пустой список"])[-1][:160])
    return out


def zernio_videos(acc):
    out = []
    for q in zernio("analytics", api_key=acc.get("api_key", ""), platform="tiktok", accountId=acc["id"], limit=30).get("posts") or []:
        a = q.get("analytics") or {}
        url = q.get("platformPostUrl") or next((x.get("platformPostUrl") for x in q.get("platforms") or [] if x.get("platformPostUrl")), "") or ""
        vid = url.rstrip("/").split("/")[-1]
        if vid.isdigit():
            when = dt.datetime.fromisoformat(str(q.get("publishedAt")).replace("Z", "+00:00")).timestamp()
            out.append({"id": vid, "video_description": q.get("content") or "", "create_time": int(when), "view_count": a.get("views"),
                        "like_count": a.get("likes"), "comment_count": a.get("comments"), "share_count": a.get("shares"), "share_url": url})
    return out


def account_public(acc, today, problems):
    """Аккаунт без своего токена: счётчики — Zernio, видео — открытый список."""
    names = "follower_count,likes_count,video_count"
    now_ = zernio("analytics/tiktok/account-insights", api_key=acc.get("api_key", ""), accountId=acc["id"], metrics=names).get("metrics") or {}
    total = {k: (now_.get(k) or {}).get("total") for k in names.split(",")}
    before = {}
    try:                            # вчерашние счётчики: пока своей истории нет, прирост считаем от ежедневного снимка Zernio
        ser = zernio("analytics/tiktok/account-insights", api_key=acc.get("api_key", ""), accountId=acc["id"], metrics=names, metricType="time_series").get("metrics") or {}
        for k in names.split(","):
            old = [v for v in (ser.get(k) or {}).get("values") or [] if v["date"] < today]
            if old:
                before[k] = old[-1]["value"]
    except Exception as e:  # noqa: BLE001
        print(f"Zernio, вчерашние счётчики: {e}")
    try:
        vids = public_videos(acc["username"])
    except Exception as e:  # noqa: BLE001
        print(f"открытый список @{acc['username']}: {e}")
        try:
            vids = zernio_videos(acc)
        except Exception as e2:  # noqa: BLE001
            vids = None
            problems.append(f"⚠️ {tg.esc(acc['name'])}: список видео не открылся ({tg.esc(e2)})")
    return {"key": "zernio:" + acc["id"], "name": acc["name"], "url": f"https://www.tiktok.com/@{acc['username']}", "has_stats": total["follower_count"] is not None,
            "followers": total["follower_count"], "likes": total["likes_count"], "videos": total["video_count"], "vids": vids,
            "before": {"followers": before.get("follower_count"), "likes": before.get("likes_count"), "videos": before.get("video_count")} if before else None}


def accounts(today, problems, pages=3):
    """Все каналы: сначала со своим токеном TikTok, потом остальные из config/tiktok-accounts.json."""
    cfg = list(tt_accounts.accounts().values())
    out = []
    for slot in SLOTS:
        rt = (os.environ.get(slot) or "").strip()
        if not rt:
            continue
        try:
            tok = refresh(rt)
            if tok.get("refresh_token") and tok["refresh_token"] != rt:
                save_secret(slot, tok["refresh_token"])
            u, has_stats = user_info(tok["access_token"])
            vids = videos(tok["access_token"], pages=pages)
        except Exception as e:  # noqa: BLE001
            problems.append(f"⚠️ {slot}: {tg.esc(e)}")
            continue
        name = u.get("display_name") or slot
        mine = next((a for a in cfg if a["name"].lower() == name.lower()), None)
        if not has_stats:
            problems.append(f"⚠️ {tg.esc(name)}: нет разрешения user.info.stats — переавторизуй аккаунт")
        if vids is None:
            problems.append(f"⚠️ {tg.esc(name)}: нет разрешения video.list — переавторизуй аккаунт")
        out.append({"key": u["open_id"], "name": name, "url": f"https://www.tiktok.com/@{mine['username']}" if mine else u.get("profile_deep_link"),
                    "has_stats": has_stats, "followers": u.get("follower_count"), "likes": u.get("likes_count"), "videos": u.get("video_count"),
                    "vids": vids, "before": None})
    done = {a["name"].lower() for a in out}
    for k, a in tt_accounts.accounts().items():
        if a["name"].lower() not in done:
            try:                                # у каждого аккаунта свой ключ Zernio; id нового узнаём по нику
                key, zid = tt_accounts.zernio_target(acc=k)
            except Exception as e:  # noqa: BLE001
                if a.get("id"):
                    problems.append(f"⚠️ {tg.esc(a['name'])}: {tg.esc(e)}")
                else:                           # ещё не подключён — появится в таблице сам
                    print(f"{a['name']}: {e}")
                continue
            a = {**a, "id": zid, "api_key": key}
            try:
                out.append(account_public(a, today, problems))
            except Exception as e:  # noqa: BLE001 — второй канал не должен ронять статистику первого
                problems.append(f"⚠️ {tg.esc(a['name'])}: {tg.esc(e)}")
    if not out and not problems:
        problems.append("Нет ни одного аккаунта: добавь через воркфлоу tiktok-auth.")
    return out


def n(x):
    if x is None:
        return "—"
    x = int(x)
    if x >= 1_000_000:
        return f"{x / 1_000_000:.1f}M".replace(".0M", "M")
    if x >= 10_000:
        return f"{x / 1000:.1f}K".replace(".0K", "K")
    return f"{x:,}".replace(",", "\u00a0")      # неразрывный пробел: число не рвётся на две строки


def delta(cur, prev):
    if cur is None or prev is None:
        return ""
    d = int(cur) - int(prev)
    return f" ({'+' if d >= 0 else '−'}{n(abs(d))})" if d else " (=)"


def main():
    chat = (os.environ.get("TG_CHAT_ID") or "").strip()
    thread = (os.environ.get("TG_TOPIC_STATS") or "").strip() or None
    p = json.loads(os.environ.get("PAYLOAD") or "{}") or {}  # по расписанию payload = null
    if p.get("chat_id") and chat and str(p["chat_id"]) != chat:
        print("команда не из нашей группы")
        return
    hist = json.load(open(HIST, encoding="utf-8")) if os.path.exists(HIST) else {}
    now = dt.datetime.now(MSK)
    today = now.strftime("%Y-%m-%d")
    blocks, problems, tot = [], [], {"followers": 0, "likes": 0, "views": 0}
    for a in accounts(today, problems):
        vids = a["vids"]
        views = sum(int(v.get("view_count") or 0) for v in vids) if vids is not None else None
        rec = {"date": today, "followers": a["followers"], "likes": a["likes"], "videos": a["videos"], "views": views}
        prev = remember(hist, a, rec)
        name = tg.esc(a["name"])
        lines = [f"👤 <b><a href=\"{a['url']}\">{name}</a></b>" if a["url"] else f"👤 <b>{name}</b>"]
        if a["has_stats"]:
            lines += [f"Подписчики: <b>{n(rec['followers'])}</b>{delta(rec['followers'], prev.get('followers'))}",
                      f"Лайки: <b>{n(rec['likes'])}</b>{delta(rec['likes'], prev.get('likes'))}",
                      f"Видео: <b>{n(rec['videos'])}</b>{delta(rec['videos'], prev.get('videos'))}"]
            tot["followers"] += int(rec["followers"] or 0)
            tot["likes"] += int(rec["likes"] or 0)
        if vids is not None:
            lines.append(f"Просмотры ({len(vids)} последних видео): <b>{n(views)}</b>{delta(views, prev.get('views'))}")
            tot["views"] += views or 0
            week = int((now - dt.timedelta(days=7)).timestamp())
            fresh = sorted([v for v in vids if int(v.get("create_time") or 0) >= week],
                           key=lambda v: -int(v.get("view_count") or 0))[:3]
            if fresh:
                lines.append("🔥 Топ за 7 дней:")
                for i, v in enumerate(fresh, 1):
                    t = (v.get("title") or v.get("video_description") or "без названия").strip().split("\n")[0][:45]
                    lines.append(f'{i}. <a href="{v.get("share_url")}">{tg.esc(t)}</a> — '
                                 f'{n(v.get("view_count"))} 👁 · {n(v.get("like_count"))} ❤️ · {n(v.get("comment_count"))} 💬')
            elif not vids:
                lines.append("Публичных видео пока нет (черновики не считаются).")
        blocks.append("\n".join(lines))

    head = f"📊 <b>Статистика на {now.strftime('%d.%m, %H:%M')} МСК</b>"
    if len(blocks) > 1:
        head += f"\nВсего: подписчики {n(tot['followers'])} · лайки {n(tot['likes'])} · просмотры {n(tot['views'])}"
    text = "\n\n".join([head, *blocks, *(["\n".join(problems)] if problems else [])])
    os.makedirs("stats", exist_ok=True)
    json.dump(hist, open(HIST, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if chat:
        tg.send_text(chat, thread, text[:4000])
    print(text)


def remember(hist, a, rec) -> dict:
    """Пишет сегодняшние счётчики канала в историю и возвращает прошлые (не сегодняшние)."""
    series = [h for h in hist.get(a["key"], []) if h["date"] != rec["date"]]
    hist[a["key"]] = (series + [rec])[-90:]
    return series[-1] if series else (a.get("before") or {})


def _title(v) -> str:
    t = (v.get("title") or v.get("video_description") or "").strip().split("\n")[0]
    t = " ".join(w for w in t.split() if not w.startswith("#")) or "без названия"
    if len(t) <= 34:
        return t
    cut = t[:33]
    cut = cut[:cut.rfind(" ")] if cut.rfind(" ") > 18 else cut        # не рвём слово
    return cut.rstrip(" ,.:;—-") + "…"


SHOWN = 6        # строк на виду, остальные видео — под «Ещё N видео»


def baseline(snap, daily, today):
    """С чем сравниваем: прошлый снимок; если ежедневную таблицу за сегодня уже присылали — позавчерашний, а не её саму."""
    if daily and snap.get("_day") == today and snap.get("_prev"):
        return snap["_prev"]
    return {k: v for k, v in snap.items() if k != "_prev"}


def channel_block(a, base, new_snap):
    """Таблица последних видео канала. Возвращает (html, просмотры за период)."""
    since, known = base.get("_ts"), bool(base.get("_at"))

    def cell(cur, old):
        d = int(cur or 0) - int(old) if old is not None else 0
        return n(cur) + (f"\u00a0<i>{'+' if d > 0 else '−'}{n(abs(d))}</i>" if d else "")

    vids = sorted(a["vids"], key=lambda v: -int(v.get("create_time") or 0))[:LAST_N]
    head = '<tr><th align="left">Видео</th><th>👁</th><th>❤️</th><th>💬</th><th>🔁</th><th>ER</th></tr>'
    rows, tot, grown, best = [], {"v": 0, "l": 0, "c": 0, "s": 0}, 0, None
    for v in vids:
        vid = str(v.get("id"))
        vw, lk, cm, sh = (int(v.get(k) or 0) for k in ("view_count", "like_count", "comment_count", "share_count"))
        old, born = base.get(vid) or {}, int(v.get("create_time") or 0)
        fresh = known and not old and since and born >= since
        plus = vw - int(old["v"]) if old else vw if fresh else 0
        grown += plus
        link = (v.get("share_url") or "").split("?")[0]  # без utm-меток с ключом приложения
        title = f'<a href="{tg.esc(link)}">{tg.esc(_title(v))}</a>' if link else tg.esc(_title(v))
        if plus > 0 and (best is None or plus > best[0]):
            best = (plus, title)
        er = f"{(lk + cm + sh) / vw * 100:.1f}%" if vw else "—"
        when = dt.datetime.fromtimestamp(born, MSK).strftime("%d.%m")
        rows.append(f'<tr><td align="left">{"🆕 " if fresh else ""}{title} <i>{when}</i></td>'
                    f'<td align="right">{cell(vw, old.get("v"))}</td><td align="right">{cell(lk, old.get("l"))}</td>'
                    f'<td align="right">{n(cm)}</td><td align="right">{n(sh)}</td><td align="right">{er}</td></tr>')
        new_snap[vid] = {"v": vw, "l": lk}
        tot = {"v": tot["v"] + vw, "l": tot["l"] + lk, "c": tot["c"] + cm, "s": tot["s"] + sh}
    er = f"{(tot['l'] + tot['c'] + tot['s']) / tot['v'] * 100:.1f}%" if tot["v"] else "—"
    total = (f'<tr><td align="left"><b>Итого за {len(vids)}</b></td><td align="right"><b>{n(tot["v"])}</b></td>'
             f'<td align="right"><b>{n(tot["l"])}</b></td><td align="right"><b>{n(tot["c"])}</b></td>'
             f'<td align="right"><b>{n(tot["s"])}</b></td><td align="right"><b>{er}</b></td></tr>')
    name = tg.esc(a["name"])
    out = f"<h3>{f'<a href=' + chr(34) + tg.esc(a['url']) + chr(34) + f'>{name}</a>' if a['url'] else name}</h3>"
    if best and len(vids) > 1:
        out += f"<p>🔥 Больше всех прибавило: {best[1]}, <b>+{n(best[0])}</b> 👁</p>"
    rest = rows[SHOWN:]
    if len(rest) < 3:                       # прятать одну-две строки незачем
        rest = []
    out += f"<table bordered striped>{head}{''.join(rows[:len(rows) - len(rest)])}{total}</table>"
    if rest:
        out += f"<details><summary>Ещё {len(rest)} видео</summary><table bordered striped>{head}{''.join(rest)}</table></details>"
    return out, grown


def videos_html(accs, base, hist, today, now, daily, problems):
    """Сообщение целиком: сводка по каналам, потом таблица видео каждого. Возвращает (html, новый снимок)."""
    new_snap = {"_at": now.strftime("%d.%m %H:%M"), "_ts": int(now.timestamp()), "_day": today}
    known, blocks, rows, sums = bool(base.get("_at")), [], [], {"followers": [0, 0], "likes": [0, 0], "videos": [0, 0], "grown": 0}
    for a in accs:
        rec = {"date": today, "followers": a["followers"], "likes": a["likes"], "videos": a["videos"], "views": None}
        old = next((h for h in reversed(hist.get(a["key"], [])) if h["date"] == today), None)
        prev = remember(hist, a, rec)
        rec["views"] = (old or prev).get("views")           # просмотры в истории считает /stats, здесь их не трогаем
        grown = 0
        if a["vids"]:
            html, grown = channel_block(a, base, new_snap)
            blocks.append(html)
        elif a["vids"] is not None:
            problems.append(f"{tg.esc(a['name'])}: публичных видео пока нет")
        name = tg.esc(a["name"])
        cells = []
        for k in ("followers", "likes", "videos"):
            d = int(rec[k] or 0) - int(prev[k]) if rec[k] is not None and prev.get(k) is not None else 0
            sums[k][0] += int(rec[k] or 0)
            sums[k][1] += d
            cells.append((rec[k] if a["has_stats"] else None, d))
        sums["grown"] += grown
        rows.append((f"<b>{name}</b>", cells, grown))
    if len(rows) > 1:
        rows.append(("<b>Всего</b>", [tuple(sums[k]) for k in ("followers", "likes", "videos")], sums["grown"]))

    def cell(v, d):
        return f'<td align="right">{n(v)}' + (f"\u00a0<i>{'+' if d > 0 else '−'}{n(abs(d))}</i>" if d else "") + "</td>"
    table = (f'<table bordered striped><tr><th align="left">Канал</th><th>👥</th><th>❤️</th><th>🎬</th>{"<th>👁 +</th>" if known else ""}</tr>'
             + "".join(f'<tr><td align="left">{nm}</td>{"".join(cell(*c) for c in cs)}'
                       + (f'<td align="right"><b>+{n(max(0, g))}</b></td>' if known else "") + "</tr>" for nm, cs, g in rows) + "</table>") if rows else ""
    when = now.strftime("%d.%m, %H:%M")
    head = f"<h2>📊 Статистика за сутки · {when} МСК</h2>" if daily else f"<h2>🎬 Последние видео на {when} МСК</h2>"
    legend = "👥 подписчики, ❤️ лайки, 🎬 видео, 💬 комментарии, 🔁 репосты, ER — доля зрителей, которые отреагировали."
    if known:
        legend = f"Курсив и «👁 +» — прирост с {base['_at']}, 🆕 — вышло за это время. " + legend
    note = f"<footer>{legend}</footer>" if blocks else ""
    return head + table + "".join(blocks) + "".join(f"<p>{x}</p>" for x in problems) + note, new_snap


def main_videos():
    import tg_post  # noqa: PLC0415

    chat = (os.environ.get("TG_CHAT_ID") or "").strip()
    p = json.loads(os.environ.get("PAYLOAD") or "{}") or {}
    private = bool(p.get("private") and p.get("chat_id"))     # кнопка в личке бота: кому можно, проверил сам бот
    if private:
        chat = str(p["chat_id"])
    elif p.get("chat_id") and chat and str(p["chat_id"]) != chat:
        print("команда не из нашей группы")
        return
    daily = bool(p.get("daily")) or "--daily" in sys.argv
    # Ответ — в ту тему, где написали /statvideo; ежедневная и ручной запуск — в «Статистику».
    stats_topic = (os.environ.get("TG_TOPIC_STATS") or "").strip() or None
    thread = stats_topic if (daily or not p) else p.get("thread_id")
    thread = int(thread) if thread else None
    # В личке прирост считаем от ночной таблицы группы и ничего не сохраняем, чтобы не сбить её
    snap_file = VSNAP_DAILY if daily or private else VSNAP
    snap = json.load(open(snap_file, encoding="utf-8")) if os.path.exists(snap_file) else {}
    hist = json.load(open(HIST, encoding="utf-8")) if os.path.exists(HIST) else {}
    now = dt.datetime.now(MSK)
    today = now.strftime("%Y-%m-%d")
    problems = []
    accs = accounts(today, problems, pages=1)
    base = baseline(snap, daily, today)
    body, new_snap = videos_html(accs, base, hist, today, now, daily, problems)
    print(body)
    if chat:
        tg_post.send_rich(int(chat), thread, body, reply_to=None if daily else p.get("message_id"))
        if p.get("ack_id"):
            try:
                tg.call("deleteMessage", chat_id=chat, message_id=int(p["ack_id"]))
            except Exception:  # noqa: BLE001
                pass
    if any(a["vids"] for a in accs) and not private:
        os.makedirs("stats", exist_ok=True)
        # канал, который сегодня не ответил, не теряет прошлые цифры
        for k, v in (snap if len(accs) < 2 or any(a["vids"] is None for a in accs) else {}).items():
            if not k.startswith("_"):
                new_snap.setdefault(k, v)
        if daily:
            new_snap["_prev"] = base
        json.dump(new_snap, open(snap_file, "w", encoding="utf-8"), ensure_ascii=False)
        json.dump(hist, open(HIST, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main_videos() if "--videos" in sys.argv else main()
