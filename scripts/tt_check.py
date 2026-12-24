#!/usr/bin/env python3
"""Диагностика публикации: можно ли сейчас постить и что вышло за последнее время. Только читает, ничего не публикует.
1) TikTok напрямую, своим приложением (аккаунт из TT_REFRESH_TOKEN): creator_info и последние видео;
2) Zernio: creator-info каждого аккаунта и последние посты с причинами отказов;
3) status/fetch по publish_id из index.json (загрузки фермы);
4) открытые страницы всех аккаунтов: просмотры, страна ролика и отметки TikTok."""
import datetime as dt
import glob
import json
import os
import re
import subprocess
import sys
import tempfile

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tt_accounts  # noqa: E402
from tg_stats import API, MSK, public_videos, refresh, save_secret, videos  # noqa: E402

at_msk = lambda t: dt.datetime.fromtimestamp(t, MSK).strftime("%d.%m %H:%M")
clean = lambda d: {k: v for k, v in (d or {}).items() if "avatar" not in k.lower() and "token" not in k.lower() and "email" not in k.lower()}


def direct():
    rt = os.environ["TT_REFRESH_TOKEN"].strip()
    tok = refresh(rt)
    if tok.get("refresh_token") and tok["refresh_token"] != rt:
        save_secret("TT_REFRESH_TOKEN", tok["refresh_token"])
    H = {"Authorization": f"Bearer {tok['access_token']}", "Content-Type": "application/json; charset=UTF-8"}
    print("разрешения:", tok.get("scope"))
    ci = requests.post(f"{API}/post/publish/creator_info/query/", headers=H, json={}, timeout=30).json()
    print("TikTok напрямую, creator_info: код =", (ci.get("error") or {}).get("code"), "|", (ci.get("error") or {}).get("message"), "|", json.dumps(clean(ci.get("data")), ensure_ascii=False))
    for v in (videos(tok["access_token"], 1) or [])[:12]:
        print(f"  видео {at_msk(v['create_time'])}  {v.get('view_count')} просм.  {(v.get('video_description') or v.get('title') or '')[:60]!r}")
    for r in [r for r in json.load(open("index.json")) if r.get("publishId")][-4:]:
        j = requests.post(f"{API}/post/publish/status/fetch/", headers=H, json={"publish_id": r["publishId"]}, timeout=30).json()
        print(f"  ферма {r['id']:8} {r.get('postedAt', '')[:16]}  ->", json.dumps(j, ensure_ascii=False)[:260])


def zernio():
    base = tt_accounts.zernio_base()
    names = {a["id"]: a["username"] for a in tt_accounts.accounts().values() if a.get("id")}
    for var in tt_accounts.ZERNIO_KEYS:
        key = (os.environ.get(var) or "").strip()
        if not key:
            continue
        get = lambda path, **q: requests.get(f"{base}/{path}", params=q, headers={"Authorization": f"Bearer {key}"}, timeout=40)
        for a in tt_accounts.accounts().values():
            if (a.get("key") or "ZERNIO_API_KEY") != var or not a.get("id"):
                continue
            for path in (f"accounts/{a['id']}/tiktok/creator-info", f"accounts/{a['id']}/health"):
                r = get(path)
                try:
                    body = r.json()
                except ValueError:
                    body = {}
                body = {k: clean(v) if isinstance(v, dict) else v for k, v in clean(body).items()}
                print(f"Zernio @{a['username']} {path.rsplit('/', 1)[-1]}: HTTP {r.status_code}", json.dumps(body, ensure_ascii=False)[:900])
        r = get("posts", platform="tiktok", limit=15)
        if not r.ok:
            print(f"Zernio {var} posts: HTTP {r.status_code}")
            continue
        for p in r.json().get("posts") or []:
            for pl in p.get("platforms") or []:
                acc = pl.get("accountId")
                acc = names.get(str(acc.get("_id") if isinstance(acc, dict) else acc), "?")
                e = {k: pl.get(k) for k in ("error", "errorMessage", "errorCategory", "errorSource", "errorCode") if pl.get(k)}
                print(f"  пост {str(pl.get('publishedAt') or p.get('publishedAt') or p.get('scheduledFor') or p.get('createdAt'))[:16]}Z  @{acc}  {pl.get('status')}  {(p.get('content') or '')[:40]!r}  {json.dumps(e, ensure_ascii=False)[:500] if e else ''}")


def public():
    """То, что видит любой зритель: страницу ролика открывает yt-dlp, из неё берём страну (locationCreated) и отметки."""
    for a in tt_accounts.accounts().values():
        user = a["username"]
        try:
            vids = sorted(public_videos(user), key=lambda v: -v["create_time"])
        except Exception as e:  # noqa: BLE001
            print(f"@{user}: список не открылся — {str(e)[:160]}")
            continue
        for v in vids[:7]:
            with tempfile.TemporaryDirectory() as d:
                subprocess.run([sys.executable, "-m", "yt_dlp", "--skip-download", "--write-pages", "--no-warnings", "-q", v["share_url"]], cwd=d, capture_output=True, timeout=90)
                item, det = {}, {}
                for f in glob.glob(d + "/*.dump"):
                    m = re.search(r'id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', open(f, encoding="utf-8", errors="replace").read(), re.S)
                    if m:
                        det = json.loads(m[1]).get("__DEFAULT_SCOPE__", {}).get("webapp.video-detail") or {}
                        item = (det.get("itemInfo") or {}).get("itemStruct") or item
            st = item.get("stats") or {}
            flags = {k: item[k] for k in ("isReviewing", "takeDown", "privateItem", "secret", "warnInfo", "indexEnabled", "isAd", "IsAigc", "aigcLabelType", "isContentClassified") if item.get(k) not in (None, False, "", [], 0)}
            print(f"@{user} {at_msk(v['create_time'])}  {st.get('playCount', v.get('view_count'))} просм.  страна {item.get('locationCreated') or '?'}  язык {item.get('textLanguage') or '?'}"
                  f"  код страницы {det.get('statusCode')}  {json.dumps(flags, ensure_ascii=False)[:220]}  {v['video_description'][:32]!r}")


for step in (direct, zernio, public):
    try:
        step()
    except Exception as e:  # noqa: BLE001
        print(f"{step.__name__}: не вышло — {type(e).__name__}: {str(e)[:200]}")
