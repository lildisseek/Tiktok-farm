#!/usr/bin/env python3
"""Диагностика: что TikTok говорит про последние загрузки (status/fetch по publish_id из index.json)."""
import json
import os
import sys

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tg_stats import API, refresh, save_secret  # noqa: E402

rt = os.environ["TT_REFRESH_TOKEN"].strip()
tok = refresh(rt)
if tok.get("refresh_token") and tok["refresh_token"] != rt:
    save_secret("TT_REFRESH_TOKEN", tok["refresh_token"])
at = tok["access_token"]
H = {"Authorization": f"Bearer {at}", "Content-Type": "application/json; charset=UTF-8"}
print("scopes:", tok.get("scope"))

ci = requests.post(f"{API}/post/publish/creator_info/query/", headers=H, json={}, timeout=30).json()
print("creator_info:", json.dumps(ci, ensure_ascii=False)[:600])

recs = [r for r in json.load(open("index.json")) if r.get("publishId")][-8:]
for r in recs:
    j = requests.post(f"{API}/post/publish/status/fetch/", headers=H, json={"publish_id": r["publishId"]}, timeout=30).json()
    print(f"{r['id']:8} {r.get('postedAt', '')[:16]}  ->", json.dumps(j, ensure_ascii=False)[:400])
