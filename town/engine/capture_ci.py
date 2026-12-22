"""Съёмка движения на GitHub: CLIPS='[{"id":"b002","url":"https://www.tiktok.com/@…/video/…","t0":0,"t1":11.4,"box":"x0,y0,x1,y1"}]' → out/<id>.npz
Ролик скачивается во временную папку и никуда не сохраняется: наружу уходят только точки скелета."""
import json,os,subprocess,sys
os.makedirs("out",exist_ok=True);bad=[]
for c in json.loads(os.environ["CLIPS"]):
    f="/tmp/"+c["url"].rstrip("/").split("/")[-1]+".mp4"
    for _ in range(3):
        if os.path.exists(f):break
        subprocess.run(["yt-dlp","-q","--no-warnings","-f","bv*[vcodec^=h264]+ba/b[vcodec^=h264]/b","--merge-output-format","mp4","-o",f,c["url"]])
    if not os.path.exists(f):print("не скачал",c["id"]);bad.append(c["id"]);continue
    a=[sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),"pose2d.py"),f,str(c["t0"]),str(c["t1"]),f"out/{c['id']}.npz"]+([c["box"]] if c.get("box") else [])+["--flip"]
    if subprocess.run(a).returncode:bad.append(c["id"])
if bad:print("НЕ ВЫШЛО:",bad);sys.exit(1)
