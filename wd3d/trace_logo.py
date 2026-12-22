"""Trace the original WinDrop logo PNG into clean outlines (letters, counters, diamond, backing plate) -> logo.json, units: logo width = 6.12"""
import numpy as np, json
from PIL import Image
from skimage import measure
from scipy import ndimage as nd
im = Image.open('/home/claude/post/L_logo.png').convert('RGBA'); K = 6
a = np.array(im.resize((im.width * K, im.height * K), Image.BICUBIC)).astype(float) / 255
R, G, B, A = [a[..., i] for i in range(4)]
yellow = np.clip((np.minimum(R, G) - B) , 0, 1) ; white = np.minimum(np.minimum(R, G), B) * A; cyan = np.clip(np.minimum(G, B) - R, 0, 1)
def loops(field, lev, minlen=60):
    f = nd.gaussian_filter(field, 1.6); out = []
    for c in measure.find_contours(np.pad(f, 2), lev):
        if len(c) < minlen or np.hypot(*(c[0] - c[-1])) > 2: continue
        out.append(c[:-1] - 2)
    return out
def rdp(p, eps):
    if len(p) < 3: return p
    d = p[-1] - p[0]; L = np.hypot(*d); q = p[1:-1] - p[0]
    h = np.abs(d[0] * q[:, 1] - d[1] * q[:, 0]) / L if L > 1e-9 else np.hypot(q[:, 0], q[:, 1])
    i = int(h.argmax()); 
    return np.array([p[0], p[-1]]) if h[i] <= eps else np.vstack([rdp(p[:i + 2], eps)[:-1], rdp(p[i + 1:], eps)])
def close_simplify(c, eps):
    k = int(np.argmax(np.hypot(*(c - c.mean(0)).T))); c = np.roll(c, -k, 0); h = len(c) // 2
    return np.vstack([rdp(c[:h + 1], eps)[:-1], rdp(np.vstack([c[h:], c[:1]]), eps)[:-1]])
def units(c): return [[round((x / K - im.width / 2) / 100, 4), round(-(y / K - im.height / 2) / 100, 4)] for y, x in c]
out = {'win': [], 'drp': [], 'gem': [], 'plate': []}
for key, f, lev in (('win', yellow, .5), ('drp', white, .55), ('gem', cyan, .42)):
    for c in loops(f, lev):
        s = close_simplify(c, 2.2 if key != 'gem' else 3.0); out[key].append(units(s)); print(key, len(c), '->', len(s), 'bbox', np.round(c.min(0) / K, 1), np.round(c.max(0) / K, 1))
for c in loops(A, .6): s = close_simplify(c, 1.6); out['plate'].append(units(s)); print('plate', len(c), len(s))
json.dump(out, open('logo.json', 'w'))
from PIL import ImageDraw
v = Image.new('RGB', (im.width * 3, im.height * 3), (90, 100, 120)); d = ImageDraw.Draw(v)
for k, col in (('plate', (10, 10, 14)), ('win', (255, 220, 0)), ('drp', (255, 255, 255)), ('gem', (0, 220, 255))):
    for l in out[k]:
        P = [((x * 100 + im.width / 2) * 3, (-y * 100 + im.height / 2) * 3) for x, y in l]; d.polygon(P, fill=col if k != 'drp' or True else None, outline=(255, 0, 80))
v.save('/tmp/logo_trace.png')
