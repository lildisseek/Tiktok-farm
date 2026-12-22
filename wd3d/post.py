"""Frames -> finished picture. python3 post.py FRAMES_DIR OUT_DIR [first last]
RGBA renders in, two sequences out: alpha_####.png (straight alpha, soft edges) and key_####.png (crisp edges over #00FF00)."""
import sys, os, glob, numpy as np, cv2
from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1)
def ramp(f, a, b): return float(np.clip((f - a) / (b - a), 0, 1))
HITS = ((26, 1.0, 9), (127, .6, 8), (233, .9, 9), (325, 1.0, 10), (350, .6, 8), (370, .6, 8))
def finish(im, f, seed=True):
    """im: uint8 BGRA straight -> float32 colour (0..1, extended past the edges) and alpha"""
    h, w = im.shape[:2]; k = w / 1080; a = im[..., 3].astype(np.float32) / 255; c = im[..., :3].astype(np.float32) / 255; p = c * a[..., None]
    # colour is carried outwards so soft edges never pick up a dark fringe
    s = max(1, round(4 * k)); q = cv2.resize(np.dstack([p, a]), (w // s, h // s), interpolation=cv2.INTER_AREA); acc = q.copy()
    for sg in (1.2, 3, 8): acc += cv2.GaussianBlur(q, (0, 0), sg) * .02
    ext = acc[..., :3] / np.maximum(acc[..., 3:], 1e-5); ext = cv2.resize(ext, (w, h), interpolation=cv2.INTER_LINEAR); near = np.clip(a * 6, 0, 1)[..., None]; c = c * near + ext * (1 - near)
    # bloom: only light sources and hot highlights, only inside the picture
    hit = sum(g * np.exp(-(f - f0) / d) for f0, g, d in HITS if f >= f0); g = np.maximum(q[..., :3] - .74 * q[..., 3:], 0) * 2.2; m = g.max(2, keepdims=True); g = g * np.minimum(1, m * 2)
    g = .50 * cv2.GaussianBlur(g, (0, 0), 1.6) + .34 * cv2.GaussianBlur(g, (0, 0), 5) + .30 * cv2.GaussianBlur(g, (0, 0), 15); g = cv2.resize(g, (w, h), interpolation=cv2.INTER_LINEAR) * (.50 + .55 * hit)
    c = 1 - (1 - np.clip(c, 0, 1)) * (1 - np.clip(g, 0, .85))
    # gentle contrast, a little richer colour
    l = c @ np.array([.114, .587, .299], np.float32); c = l[..., None] + (c - l[..., None]) * 1.06; c = np.clip(c, 0, 1); c = c + .045 * (c - .5) * (1 - (2 * c - 1) ** 2) * 2
    # nothing may lean to the key colour
    lim = np.maximum(c[..., 0], c[..., 2]); c[..., 1] = np.minimum(c[..., 1], lim)
    if seed: n = np.random.default_rng(1000 + f).normal(0, 1, (h // 2, w // 2)).astype(np.float32); n = cv2.resize(n, (w, h), interpolation=cv2.INTER_LINEAR); c = c + (n * .0085 * (1 - .55 * l))[..., None]
    return np.clip(c, 0, 1), a
def crisp(a):
    """same outline, about one pixel of antialiasing: every soft edge becomes keyable"""
    b = cv2.GaussianBlur(a, (0, 0), .9); gx, gy = cv2.Sobel(b, cv2.CV_32F, 1, 0, ksize=3, scale=.125), cv2.Sobel(b, cv2.CV_32F, 0, 1, ksize=3, scale=.125); g = np.sqrt(gx * gx + gy * gy); d = (b - .46) / np.maximum(g, .012); return np.clip(.5 + d / 1.15, 0, 1)
def one(job):
    src, out, f = job; im = cv2.imread(src, cv2.IMREAD_UNCHANGED); c, a = finish(im, f); r = np.random.default_rng(f).uniform(-.5, .5, a.shape).astype(np.float32)[..., None]
    A = np.dstack([np.clip(c * 255 + r + .5, 0, 255).astype(np.uint8), np.clip(a * 255 + .5, 0, 255).astype(np.uint8)]); cv2.imwrite(f'{out}/alpha_{f:04d}.png', A, [cv2.IMWRITE_PNG_COMPRESSION, 1])
    k = crisp(a)[..., None]; g = np.array([0, 1, 0], np.float32); K = c * k + g * (1 - k); cv2.imwrite(f'{out}/key_{f:04d}.png', np.clip(K * 255 + r * (k > 0) + .5, 0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 1]); return f
if __name__ == '__main__':
    d, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True); fs = sorted(glob.glob(d + '/f_????.png')); jobs = [(p, out, int(os.path.basename(p)[2:6])) for p in fs]
    if len(sys.argv) > 4: jobs = [j for j in jobs if int(sys.argv[3]) <= j[2] <= int(sys.argv[4])]
    with ProcessPoolExecutor(2) as ex: n = sum(1 for _ in ex.map(one, jobs, chunksize=4))
    print('frames', n)
