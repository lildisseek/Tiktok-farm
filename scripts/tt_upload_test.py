#!/usr/bin/env python3
"""Эксперимент: какие загрузки TikTok доводит до черновика. Три тестовых ролика (после проверки удалить из Входящих):
A — 3 МБ одним куском; B — 8 МБ одним куском (chunk_size = размер, как раньше); C — 12 МБ двумя кусками по 5 МБ."""
import json
import os
import subprocess
import sys
import time

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tg_stats import API, refresh, save_secret  # noqa: E402

MB = 1024 * 1024


def make(name, sec, rate):
    out = f"/tmp/{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc2=size=1080x1920:rate=30:duration={sec}",
                    "-f", "lavfi", "-i", f"sine=frequency=440:duration={sec}",
                    "-c:v", "libx264", "-b:v", rate, "-maxrate", rate, "-bufsize", rate, "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-shortest", out], check=True)
    return out


rt = os.environ["TT_REFRESH_TOKEN"].strip()
tok = refresh(rt)
if tok.get("refresh_token") and tok["refresh_token"] != rt:
    save_secret("TT_REFRESH_TOKEN", tok["refresh_token"])
H = {"Authorization": f"Bearer {tok['access_token']}", "Content-Type": "application/json; charset=UTF-8"}

tests = [("A", make("A", 20, "1100k"), "whole"), ("B", make("B", 20, "3200k"), "whole"), ("C", make("C", 30, "3200k"), "5mb")]
pubs = []
for name, f, mode in tests:
    size = os.path.getsize(f)
    if mode == "whole":
        cs, n = size, 1
    else:
        cs, n = 5 * MB, max(1, size // (5 * MB))
    j = requests.post(f"{API}/post/publish/inbox/video/init/", headers=H, timeout=30, json={
        "source_info": {"source": "FILE_UPLOAD", "video_size": size, "chunk_size": cs, "total_chunk_count": n}}).json()
    if "upload_url" not in (j.get("data") or {}):
        print(name, "init FAIL", json.dumps(j)[:300])
        continue
    data = open(f, "rb").read()
    for i in range(n):
        a = i * cs
        b = size - 1 if i == n - 1 else a + cs - 1
        r = requests.put(j["data"]["upload_url"], data=data[a:b + 1], timeout=120, headers={
            "Content-Type": "video/mp4", "Content-Length": str(b - a + 1), "Content-Range": f"bytes {a}-{b}/{size}"})
        print(f"{name}: size={size} chunk {i + 1}/{n} -> HTTP {r.status_code} range={r.headers.get('Content-Range')} {r.text[:120]}")
    pubs.append((name, size, j["data"]["publish_id"]))
    time.sleep(11)

for _ in range(6):
    time.sleep(40)
    for name, size, pid in pubs:
        s = requests.post(f"{API}/post/publish/status/fetch/", headers=H, json={"publish_id": pid}, timeout=30).json()
        print(f"{time.strftime('%H:%M:%S')} {name} size={size} ->", json.dumps(s.get("data"), ensure_ascii=False))
