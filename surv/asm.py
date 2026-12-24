"""Сборка серии: части планов + звук + обложка. python3 asm.py e01 [cover]"""
import glob
import math
import os
import importlib
import subprocess
import sys

import cv2
import numpy as np

import eng
import snd
from kit import *
from eng import *

LIM = 47.0                                             # МБ: предел бота 50


def cover(film, out):
    """Обложка: кадр без титров + крупное название."""
    i, t, lines, y = film.cover[:4]
    k = film.cover[4] if len(film.cover) > 4 else {}
    eng.DRY = False
    for q in film.shots:
        q.draw = None
    caps, film.caps = film.caps, []
    film.build(i - 1)
    q = film.shots[i - 1]
    q.over = None
    if k.get("cam"):
        dx, dy, z0 = k["cam"]
        b0 = eng.Stage.begin

        def beg(s, t, cam=None, clear=None):
            b0(s, t, cam, clear)
            s.cam.x += dx
            s.cam.y += dy
            s.cam.z *= z0
        eng.Stage.begin = beg
    im = film.frame(int((q.T + t) * FPS), film.bufs()).copy()
    if k.get("cam"):
        eng.Stage.begin = b0
    film.caps = caps
    if k.get("dy") or k.get("zoom"):
        z_ = k.get("zoom", 1.)
        im = np.ascontiguousarray(cv2.warpAffine(im, np.float32([[z_, 0, W / 2 * (1 - z_) + k.get("dx", 0)], [0, z_, H / 2 * (1 - z_) + k.get("dy", 0)]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT))
    su = skia.Surface(im, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)
    c = su.getCanvas()
    z = k.get("size", 150)
    n = len(lines)
    y0, y1 = y - z, y + (n - 1) * z * .98 + 90
    g = skia.Paint(Shader=lin((0, y0 - 260), (0, y1 + 260), ["#03101c"] * 4, [0, .35, .65, 1], [0, .55, .55, 0]))
    c.drawRect(skia.Rect.MakeLTRB(0, y0 - 260, W, y1 + 260), g)
    for j, s in enumerate(lines):
        f = font("Rubik", z, 900)
        w = f.measureText(s)
        if w > 960:
            f = font("Rubik", z * 960 / w, 900)
        text(c, s, W / 2, y + j * z * .98, f, "#fff3d6" if j != k.get("hot", -1) else "#ffc85a", 1, sh=(0, 9, "#000", .8, 22))
    text(c, "дожить до утра", W / 2, y + (n - 1) * z * .98 + k.get("sub", 88), font("BalsamiqSans-Bold", 62), "#ffc85a", 1, sh=(0, 4, "#000", .85, 12))
    su.flushAndSubmit() if hasattr(su, "flushAndSubmit") else None
    cv2.imwrite(out, im[..., 2::-1], [cv2.IMWRITE_JPEG_QUALITY, 93])
    print(out)


def main():
    n = sys.argv[1][1:]
    m = importlib.import_module("e" + n)
    f = next(v for v in vars(m).values() if type(v).__name__ == "Film")
    o = f"{HERE}/out/SURV-{n}"
    if "cover" in sys.argv:
        f.load()
        return cover(f, o + "-oblozhka.jpg")
    P = sorted(glob.glob(f"{HERE}/out/seg-{n}/*.mp4"))
    have = {p.split("/")[-1][:2] for p in P}
    eng.DRY = True
    wav = o + ".wav"
    snd.mix_film(f, wav)
    need = {f"{i + 1:02d}" for i in range(len(f.shots))}
    if have != need:
        print("нет планов:", sorted(need - have))
        sys.exit(1)
    open(o + ".txt", "w").write("".join(f"file '{p}'\n" for p in P))
    sh = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
    sh("-f", "concat", "-safe", "0", "-i", o + ".txt", "-c", "copy", "-movflags", "+faststart", o + "-v.mp4")
    N = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", o + "-v.mp4"], capture_output=True, text=True).stdout.strip().strip(","))
    want = int(round(f.dur * FPS))
    mb = os.path.getsize(o + "-v.mp4") / 1e6
    print(f"кадров {N} (надо {want}), видео {mb:.1f} МБ")
    assert abs(N - want) <= 1, "кадры не сошлись"
    v = ["-c:v", "copy"]
    if mb > LIM - 2:                                   # подгоняем под предел одним проходом: CRF по размеру
        crf = 17 + 6 * math.log2(mb / (LIM - 4))
        for _ in range(4):
            sh("-i", o + "-v.mp4", "-c:v", "libx264", "-preset", "medium", "-crf", f"{crf:.1f}", "-g", "120", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-an", o + "-w.mp4")
            m2 = os.path.getsize(o + "-w.mp4") / 1e6
            print(f"crf {crf:.1f}: {m2:.1f} МБ", flush=True)
            if m2 < LIM - 1.9:
                break
            crf += 6 * math.log2(m2 / (LIM - 4)) + .3
        os.replace(o + "-w.mp4", o + "-v.mp4")
    sh("-i", o + "-v.mp4", "-i", wav, "-map", "0:v", "-map", "1:a", *v, "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", "-metadata", f"title={f.title}", o + ".mp4")
    os.remove(o + "-v.mp4")
    print(o + ".mp4", round(os.path.getsize(o + ".mp4") / 1e6, 1), "МБ")


if __name__ == "__main__":
    main()
