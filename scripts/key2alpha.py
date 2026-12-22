"""Баннер на зелёном фоне (#00FF00) → WebM с прозрачностью для фермы.

    python3 scripts/key2alpha.py баннер_key.mp4 public/brands/windrop-drops/drops_3d.webm

Прозрачность края считается по цвету ближайшей сплошной точки рисунка: P = a·F + (1−a)·зелёный. Поэтому по контуру
не остаётся зелёной каймы, а тёмно-синее и бирюзовое не просвечивает. Зелёного цвета в самом рисунке быть не должно.
"""
import os
import subprocess
import sys

import cv2
import numpy as np


def matte(im, key):
    """im — BGR uint8, key — BGR фона. Возвращает RGBA uint8."""
    p = im.astype(np.float32)
    b, g, r = p[..., 0], p[..., 1], p[..., 2]
    m = np.maximum(r, b)
    ge = g - m                                                  # насколько точка «зелёная»
    full = float(key[1] - max(key[0], key[2]))
    solid = cv2.erode((ge < 10).astype(np.uint8), np.ones((3, 3), np.uint8))
    a = np.where(ge < 10, 1.0, np.clip(1 - ge / (full * .965), 0, 1)).astype(np.float32)
    f = p.copy()
    edge = (ge >= 10) & (ge < full * .965)
    if solid.any() and edge.any():
        dist, lab = cv2.distanceTransformWithLabels(1 - solid, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
        ys, xs = np.nonzero(solid)
        lut = np.zeros((int(lab.max()) + 1, 3), np.float32)
        lut[lab[ys, xs]] = p[ys, xs]
        near = edge & (dist < 14)
        fn = lut[lab[near]]
        d = fn - key
        an = np.clip(((p[near] - key) * d).sum(1) / np.maximum((d * d).sum(1), 1), 0, 1)
        an = np.where(an < .04, 0, an)
        a[near] = an
        q = (p[near] - (1 - an)[:, None] * key) / np.maximum(an, .05)[:, None]
        w = np.clip((an - .15) / .5, 0, 1)[:, None]              # у почти прозрачных точек свой цвет ненадёжен
        f[near] = np.clip(q, 0, 255) * w + fn * (1 - w)
        far = edge & ~near
        q = (p[far] - (1 - a[far])[:, None] * key) / np.maximum(a[far], .05)[:, None]
        f[far] = np.clip(q, 0, 255)
    f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 2)      # остаток зелени
    f[a <= 0] = 0
    return np.dstack([f[..., 2], f[..., 1], f[..., 0], a * 255]).round().clip(0, 255).astype(np.uint8)


def main(src, dst, crf=30):
    pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height,r_frame_rate,color_space",
                         "-of", "default=nw=1", src], check=True, capture_output=True, text=True).stdout
    pr = dict(x.split("=", 1) for x in pr.split())
    w, h, fps = int(pr["width"]), int(pr["height"]), pr["r_frame_rate"]
    mat = "bt709" if pr.get("color_space") == "bt709" else "bt601"          # без метки ffmpeg кодирует по bt601
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf", f"scale=in_color_matrix={mat}:in_range=tv:out_range=pc:flags=accurate_rnd+full_chroma_int,format=bgr24",
                            "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    os.makedirs(os.path.dirname(os.path.abspath(dst)), exist_ok=True)
    tmp = dst + ".part.webm"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{w}x{h}", "-r", fps, "-i", "-", "-i", src,
                            "-map", "0:v", "-map", "1:a", "-vf", "scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuva420p",
                            "-c:v", "libvpx-vp9", "-crf", str(crf), "-b:v", "0", "-auto-alt-ref", "0", "-row-mt", "1", "-deadline", "good", "-cpu-used", "3",
                            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
                            "-c:a", "libopus", "-b:a", "160k", "-shortest", tmp], stdin=subprocess.PIPE)
    n, key = 0, None
    while True:
        raw = dec.stdout.read(w * h * 3)
        if len(raw) < w * h * 3:
            break
        im = np.frombuffer(raw, np.uint8).reshape(h, w, 3)
        if key is None:
            key = np.median(im[:40, :40].reshape(-1, 3), axis=0).astype(np.float32)
        enc.stdin.write(matte(im, key).tobytes())
        n += 1
    enc.stdin.close()
    if enc.wait() or dec.wait():
        raise SystemExit("ffmpeg не справился")
    os.replace(tmp, dst)
    print(f"{dst}: {n} кадров, {os.path.getsize(dst) / 1e6:.1f} МБ, фон {key.tolist()}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 30)
