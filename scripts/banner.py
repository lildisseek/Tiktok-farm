"""Рекламный баннер WinDrop в ролике: проверка, есть ли он, и вставка в середину.

    python3 scripts/banner.py check video.mp4                      → есть ли баннер (по совпадению с нашими баннерами)
    python3 scripts/banner.py insert video.mp4 out.mp4 [ключ] [v2|new|old]
                                                                   → кадр замирает и размывается, поверх играет баннер со своим звуком

Три набора (кнопки на панели публикации бота):
    v2   «новый баннер V2» — джингл «Вин-Дроп» в 3D:   public/brands/windrop-drops/drops_3d.webm (вертикаль 1080×1920, 60 к/с)
    new  «новый баннер»    — тот же джингл в 2D:        public/brands/windrop-drops/drops_2d.webm
    old  «старый баннер»   — четыре слогана по очереди: public/brands/windrop/banner_*.webm (994×516)
Все — VP9 с прозрачностью, 6,8 с. Новый ролик на зелёном фоне переводит в такой вид scripts/key2alpha.py.
"""
import glob
import hashlib
import json
import os
import subprocess
import sys

import cv2
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_B = os.path.join(ROOT, "public/brands")
SETS = {"v2": [os.path.join(_B, "windrop-drops/drops_3d.webm")], "new": [os.path.join(_B, "windrop-drops/drops_2d.webm")],
        "old": sorted(glob.glob(os.path.join(_B, "windrop/banner_*.webm")))}
NAMES = {"v2": "новый баннер V2", "new": "новый баннер", "old": "старый баннер"}
W_AN = 540                      # ширина анализа


def _probe(path):
    d = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate",
                                   "-of", "json", path], check=True, capture_output=True, text=True).stdout)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    n, m = v["r_frame_rate"].split("/")
    return {"w": int(v["width"]), "h": int(v["height"]), "fps": float(n) / float(m), "dur": float(d["format"]["duration"]),
            "audio": any(s["codec_type"] == "audio" for s in d["streams"])}


def _frames(path, step, width, alpha=False):
    """Кадры раз в step секунд, шириной width. Для баннера — RGBA (декодер libvpx сохраняет прозрачность)."""
    info = _probe(path)
    h = int(round(info["h"] * width / info["w"] / 2) * 2)
    pix, ch = ("rgba", 4) if alpha else ("gray", 1)
    cmd = ["ffmpeg", "-v", "error"] + (["-c:v", "libvpx-vp9"] if alpha else []) + [
        "-i", path, "-vf", f"fps=1/{step},scale={width}:{h}", "-f", "rawvideo", "-pix_fmt", pix, "-"]
    raw = subprocess.run(cmd, check=True, capture_output=True).stdout
    n = len(raw) // (width * h * ch)
    return np.frombuffer(raw[:n * width * h * ch], np.uint8).reshape(n, h, width, ch) if ch > 1 else \
        np.frombuffer(raw[:n * width * h], np.uint8).reshape(n, h, width)


_orb = cv2.ORB_create(nfeatures=1500)


def _refs():
    out = []
    for b, step, bw in [(b, 0.85, int(W_AN * 0.92)) for b in SETS["old"]] + [(b, 0.4, W_AN) for b in SETS["v2"] + SETS["new"]]:
        # старый баннер в ролике — 92 % ширины кадра, вертикальные — во весь кадр
        for fr in _frames(b, step, bw, alpha=True):
            a = fr[..., 3]
            g = cv2.cvtColor((fr[..., :3].astype(np.float32) * (a[..., None] / 255.0)).astype(np.uint8), cv2.COLOR_RGB2GRAY)
            kp, des = _orb.detectAndCompute(g, (a > 128).astype(np.uint8) * 255)
            if des is not None and len(kp) > 40:
                out.append((np.float32([k.pt for k in kp]), des))
    return out


def _inliers(a, b):
    """Сколько совпадений сходятся в одном сдвиге и масштабе: у похожих узоров (шерсть, пиксели) они разбросаны."""
    m, ok = cv2.estimateAffinePartial2D(a, b, method=cv2.RANSAC, ransacReprojThreshold=5)
    if m is None or not .5 < float(np.hypot(m[0, 0], m[1, 0])) < 2:
        return 0
    return int(ok.sum())


def check(video, step=1.0, need=60, hits=2):
    """Баннер есть, если хотя бы в `hits` кадрах подряд ≥ `need` совпадений с кадром баннера, стоящих на своих местах."""
    refs = _refs()
    bf = cv2.BFMatcher(cv2.NORM_HAMMING)
    scores = []
    for g in _frames(video, step, W_AN):
        kp, des = _orb.detectAndCompute(g, None)
        best = 0
        if des is not None and len(kp) > 10:
            pts = np.float32([k.pt for k in kp])
            for rp, rd in refs:
                good = [p[0] for p in bf.knnMatch(rd, des, k=2) if len(p) == 2 and p[0].distance < 0.72 * p[1].distance]
                if len(good) > max(best, 20):
                    best = max(best, _inliers(rp[[g.queryIdx for g in good]], pts[[g.trainIdx for g in good]]))
        scores.append(best)
    run = longest = 0
    for s in scores:
        run = run + 1 if s >= need else 0
        longest = max(longest, run)
    peak = int(np.argmax(scores)) if scores else 0
    return {"banner": longest >= hits, "max_matches": max(scores or [0]), "at": round(peak * step, 1), "frames": len(scores)}


def quiet_point(video, lo=0.4, hi=0.6):
    """Самое тихое место (пауза между фразами) в середине ролика."""
    info = _probe(video)
    if not info["audio"]:
        return round(info["dur"] / 2, 3)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-ac", "1", "-ar", "8000", "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    x = np.frombuffer(raw, "<f4")
    hop = 400                                                     # 50 мс
    rms = np.sqrt(np.convolve(x[: len(x) // hop * hop].reshape(-1, hop).astype(float).__pow__(2).mean(1), np.ones(4) / 4, "same"))
    a, b = int(len(rms) * lo), int(len(rms) * hi)
    return round((a + int(np.argmin(rms[a:b])) + 0.5) * hop / 8000, 3)


def insert(video, out, at=None, banner=None, key="", width=0.92, blur=24, kind="old"):
    ep = _probe(video)
    if not banner:
        files = SETS[kind]
        banner = files[int(hashlib.md5((key or os.path.basename(video)).encode()).hexdigest(), 16) % len(files)]
    bp = _probe(banner)
    bd = bp["dur"]
    full = bp["h"] > bp["w"]                                      # вертикальный баннер нарисован на весь кадр
    at = quiet_point(video) if at is None else at
    W, H, fps = ep["w"], ep["h"], ep["fps"]
    fr = 1.0 / fps
    fc = [
        f"[0:v]setsar=1,fps={fps},split=3[va][vb][vc]",
        f"[va]trim=end={at},setpts=PTS-STARTPTS[v1]",
        f"[vb]trim=start={at}:duration={fr * 1.5},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={bd + 1},"
        f"trim=duration={bd},boxblur={blur}:2,eq=brightness=-0.06,format=yuv420p[bg]",
        f"[1:v]setpts=PTS-STARTPTS,fps={fps},format=yuva420p,scale=w={W if full else int(W * width)}:h={H if full else int(H * 0.85)}"
        ":force_original_aspect_ratio=decrease[fg]",
        f"[bg][fg]overlay=(W-w)/2:(H-h)/2:eof_action=pass,trim=duration={bd},setsar=1,format=yuv420p[v2]",
        f"[vc]trim=start={at},setpts=PTS-STARTPTS[v3]",
    ]
    af = "aformat=sample_rates=48000:channel_layouts=stereo"
    if ep["audio"]:
        fc += [f"[0:a]{af},asplit=2[aa][ac]", f"[aa]atrim=end={at},asetpts=PTS-STARTPTS[a1]",
               f"[ac]atrim=start={at},asetpts=PTS-STARTPTS[a3]"]
    else:
        fc += [f"anullsrc=r=48000:cl=stereo,atrim=duration={at}[a1]",
               f"anullsrc=r=48000:cl=stereo,atrim=duration={ep['dur'] - at}[a3]"]
    fc += [f"[1:a]{af},atrim=duration={bd},asetpts=PTS-STARTPTS,apad=whole_dur={bd}[a2]",
           "[v1][a1][v2][a2][v3][a3]concat=n=3:v=1:a=1[v][a]"]
    tmp = out + ".part.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video, "-c:v", "libvpx-vp9", "-i", banner,
                    "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "224k", "-aac_pns", "0", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, out)
    return {"at": at, "banner": os.path.basename(banner), "dur": round(ep["dur"] + bd, 2)}


if __name__ == "__main__":
    if sys.argv[1] == "check":
        print(json.dumps(check(sys.argv[2]), ensure_ascii=False))
    else:
        print(json.dumps(insert(sys.argv[2], sys.argv[3], key=sys.argv[4] if len(sys.argv) > 4 else "", kind=sys.argv[5] if len(sys.argv) > 5 else "old"), ensure_ascii=False))
