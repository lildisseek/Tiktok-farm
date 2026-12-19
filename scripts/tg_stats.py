#!/usr/bin/env python3
"""Статистика аккаунтов TikTok → тема «Статистика».

Аккаунты = секреты TT_REFRESH_TOKEN (основной, с него постит ферма), TT_REFRESH_TOKEN_2 … _5.
Каждый добавляется через воркфлоу tiktok-auth с номером слота. Нужны разрешения
user.info.basic, user.info.stats, video.list (без них покажет то, что есть, и скажет, чего не хватает).
История для «+N за сутки» хранится в stats/history.json.

--videos (команда /statvideo): таблица по последним видео каждого аккаунта — просмотры, лайки, комментарии,
репосты, вовлечённость; прирост считается от прошлой такой таблицы (снимок в stats/videos.json)."""
import datetime as dt
import json
import os
import subprocess
import sys

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tg  # noqa: E402

API = "https://open.tiktokapis.com/v2"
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


def n(x):
    if x is None:
        return "—"
    x = int(x)
    if x >= 1_000_000:
        return f"{x / 1_000_000:.1f}M".replace(".0M", "M")
    if x >= 10_000:
        return f"{x / 1000:.1f}K".replace(".0K", "K")
    return f"{x:,}".replace(",", " ")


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
    found = 0
    for slot in SLOTS:
        rt = (os.environ.get(slot) or "").strip()
        if not rt:
            continue
        found += 1
        try:
            tok = refresh(rt)
            if tok.get("refresh_token") and tok["refresh_token"] != rt:
                save_secret(slot, tok["refresh_token"])
            at = tok["access_token"]
            u, has_stats = user_info(at)
            vids = videos(at)
        except Exception as e:
            problems.append(f"⚠️ {slot}: {tg.esc(e)}")
            continue
        views = sum(int(v.get("view_count") or 0) for v in vids) if vids is not None else None
        rec = {"date": today, "followers": u.get("follower_count"), "likes": u.get("likes_count"),
               "videos": u.get("video_count"), "views": views}
        series = [h for h in hist.get(u["open_id"], []) if h["date"] != today]
        prev = series[-1] if series else {}
        hist[u["open_id"]] = (series + [rec])[-90:]

        name = tg.esc(u.get("display_name") or slot)
        link = u.get("profile_deep_link")
        shown = f'<a href="{link}">{name}</a>' if link else name
        lines = [f"👤 <b>{shown}</b>"]
        if has_stats:
            lines += [f"Подписчики: <b>{n(rec['followers'])}</b>{delta(rec['followers'], prev.get('followers'))}",
                      f"Лайки: <b>{n(rec['likes'])}</b>{delta(rec['likes'], prev.get('likes'))}",
                      f"Видео: <b>{n(rec['videos'])}</b>{delta(rec['videos'], prev.get('videos'))}"]
            tot["followers"] += int(rec["followers"] or 0)
            tot["likes"] += int(rec["likes"] or 0)
        else:
            problems.append(f"⚠️ {name}: нет разрешения user.info.stats — переавторизуй аккаунт")
        if vids is None:
            problems.append(f"⚠️ {name}: нет разрешения video.list — переавторизуй аккаунт")
        else:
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

    if not found:
        problems.append("Нет ни одного аккаунта: добавь через воркфлоу tiktok-auth.")
    head = f"📊 <b>Статистика на {now.strftime('%d.%m, %H:%M')} МСК</b>"
    if len(blocks) > 1:
        head += f"\nВсего: подписчики {n(tot['followers'])} · лайки {n(tot['likes'])} · просмотры {n(tot['views'])}"
    text = "\n\n".join([head, *blocks, *(["\n".join(problems)] if problems else [])])
    os.makedirs("stats", exist_ok=True)
    json.dump(hist, open(HIST, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if chat:
        tg.send_text(chat, thread, text[:4000])
    print(text)


def _title(v) -> str:
    t = (v.get("title") or v.get("video_description") or "").strip().split("\n")[0]
    t = " ".join(w for w in t.split() if not w.startswith("#")) or "без названия"
    return t if len(t) <= 34 else t[:33].rstrip() + "…"


def main_videos():
    import tg_post  # noqa: PLC0415

    chat = (os.environ.get("TG_CHAT_ID") or "").strip()
    p = json.loads(os.environ.get("PAYLOAD") or "{}") or {}
    if p.get("chat_id") and chat and str(p["chat_id"]) != chat:
        print("команда не из нашей группы")
        return
    daily = bool(p.get("daily")) or "--daily" in sys.argv
    # Ответ — в ту тему, где написали /statvideo; ежедневная и ручной запуск — в «Статистику».
    stats_topic = (os.environ.get("TG_TOPIC_STATS") or "").strip() or None
    thread = stats_topic if (daily or not p) else p.get("thread_id")
    thread = int(thread) if thread else None
    snap_file = VSNAP_DAILY if daily else VSNAP
    snap = json.load(open(snap_file, encoding="utf-8")) if os.path.exists(snap_file) else {}
    hist = json.load(open(HIST, encoding="utf-8")) if os.path.exists(HIST) else {}
    today = dt.datetime.now(MSK).strftime("%Y-%m-%d")
    prev_at = snap.get("_at")
    now = dt.datetime.now(MSK)
    parts, problems, new_snap = [], [], {"_at": now.strftime("%d.%m %H:%M")}

    def cell(cur, old):
        d = "" if old is None or int(cur or 0) == int(old) else f" <i>{'+' if int(cur or 0) > int(old) else '−'}{n(abs(int(cur or 0) - int(old)))}</i>"
        return f"{n(cur)}{d}"

    for slot in SLOTS:
        rt = (os.environ.get(slot) or "").strip()
        if not rt:
            continue
        try:
            tok = refresh(rt)
            if tok.get("refresh_token") and tok["refresh_token"] != rt:
                save_secret(slot, tok["refresh_token"])
            u, has_stats = user_info(tok["access_token"])
            vids = videos(tok["access_token"], pages=1)
        except Exception as e:
            problems.append(f"⚠️ {slot}: {tg.esc(e)}")
            continue
        name = tg.esc(u.get("display_name") or slot)
        if vids is None:
            problems.append(f"⚠️ {name}: нет разрешения video.list — переавторизуй аккаунт")
            continue
        vids = sorted(vids, key=lambda v: -int(v.get("create_time") or 0))[:LAST_N]
        if not vids:
            problems.append(f"{name}: публичных видео пока нет")
            continue
        rows = ['<tr><th>Дата</th><th align="left">Видео</th><th>👁</th><th>❤️</th><th>💬</th><th>🔁</th><th>ER</th></tr>']
        tot = {"v": 0, "l": 0, "c": 0, "s": 0}
        for v in vids:
            vid = str(v.get("id"))
            vw, lk, cm, sh = (int(v.get(k) or 0) for k in ("view_count", "like_count", "comment_count", "share_count"))
            old = snap.get(vid) or {}
            er = f"{(lk + cm + sh) / vw * 100:.1f}%" if vw else "—"
            when = dt.datetime.fromtimestamp(int(v.get("create_time") or 0), MSK).strftime("%d.%m")
            link = (v.get("share_url") or "").split("?")[0]  # без utm-меток с ключом приложения
            title = f'<a href="{tg.esc(link)}">{tg.esc(_title(v))}</a>' if link else tg.esc(_title(v))
            rows.append(f'<tr><td>{when}</td><td align="left">{title}</td>'
                        f'<td align="right">{cell(vw, old.get("v"))}</td><td align="right">{cell(lk, old.get("l"))}</td>'
                        f'<td align="right">{n(cm)}</td><td align="right">{n(sh)}</td><td align="right">{er}</td></tr>')
            new_snap[vid] = {"v": vw, "l": lk}
            tot = {"v": tot["v"] + vw, "l": tot["l"] + lk, "c": tot["c"] + cm, "s": tot["s"] + sh}
        er = f"{(tot['l'] + tot['c'] + tot['s']) / tot['v'] * 100:.1f}%" if tot["v"] else "—"
        rows.append(f'<tr><td></td><td align="left"><b>Итого за {len(vids)}</b></td><td align="right"><b>{n(tot["v"])}</b></td>'
                    f'<td align="right"><b>{n(tot["l"])}</b></td><td align="right"><b>{n(tot["c"])}</b></td>'
                    f'<td align="right"><b>{n(tot["s"])}</b></td><td align="right"><b>{er}</b></td></tr>')
        summary = ""
        if has_stats:
            # сводка по аккаунту с приростом за сутки (та же история, что у /stats)
            series = [h for h in hist.get(u["open_id"], []) if h["date"] != today]
            prev = series[-1] if series else {}
            rec = {"date": today, "followers": u.get("follower_count"), "likes": u.get("likes_count"),
                   "videos": u.get("video_count"), "views": prev.get("views")}
            hist[u["open_id"]] = (series + [rec])[-90:]
            summary = (f"<p>👥 Подписчики: <b>{n(rec['followers'])}</b>{delta(rec['followers'], prev.get('followers'))} · "
                       f"❤️ Лайки: <b>{n(rec['likes'])}</b>{delta(rec['likes'], prev.get('likes'))} · "
                       f"🎬 Видео: <b>{n(rec['videos'])}</b>{delta(rec['videos'], prev.get('videos'))}</p>")
        parts.append(f"<h3>👤 {name}</h3>{summary}<table bordered striped>{''.join(rows)}</table>")

    head = (f"<h2>📊 Статистика за сутки · {now.strftime('%d.%m, %H:%M')} МСК</h2>" if daily
            else f"<h2>🎬 Последние видео на {now.strftime('%d.%m, %H:%M')} МСК</h2>")
    note = (f"<p><i>курсив</i> — прирост с {'вчерашней таблицы' if daily else 'прошлой таблицы'} ({prev_at}). "
            f"ER — (лайки + комменты + репосты) / просмотры.</p>"
            if prev_at else "<p>ER — (лайки + комменты + репосты) / просмотры. Прирост появится со следующей таблицы.</p>")
    body = head + "".join(parts) + (note if parts else "") + "".join(f"<p>{x}</p>" for x in problems)
    print(body)
    if chat:
        tg_post.send_rich(int(chat), thread, body, reply_to=None if daily else p.get("message_id"))
        if p.get("ack_id"):
            try:
                tg.call("deleteMessage", chat_id=chat, message_id=int(p["ack_id"]))
            except Exception:  # noqa: BLE001
                pass
    if parts:
        os.makedirs("stats", exist_ok=True)
        json.dump(new_snap, open(snap_file, "w", encoding="utf-8"), ensure_ascii=False)
        json.dump(hist, open(HIST, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main_videos() if "--videos" in sys.argv else main()
