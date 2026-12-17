#!/usr/bin/env python3
"""Статистика аккаунтов TikTok → тема «Статистика».

Аккаунты = секреты TT_REFRESH_TOKEN (основной, с него постит ферма), TT_REFRESH_TOKEN_2 … _5.
Каждый добавляется через воркфлоу tiktok-auth с номером слота. Нужны разрешения
user.info.basic, user.info.stats, video.list (без них покажет то, что есть, и скажет, чего не хватает).
История для «+N за сутки» хранится в stats/history.json."""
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


if __name__ == "__main__":
    main()
