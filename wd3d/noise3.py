"""cheap deterministic 3D value noise in numpy (used to bake colour / relief into vertices, so the renderer does no procedural textures)"""
import numpy as np
_rng = np.random.default_rng(12); _T = _rng.random(65536).astype(np.float32)
def _h(i, j, k): return _T[((i * 73856093) ^ (j * 19349663) ^ (k * 83492791)) & 65535]
def vnoise(x, y, z):
    xi, yi, zi = np.floor(x).astype(np.int64), np.floor(y).astype(np.int64), np.floor(z).astype(np.int64); u, v, w = x - xi, y - yi, z - zi
    u, v, w = (t * t * t * (t * (t * 6 - 15) + 10) for t in (u, v, w)); r = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): r = r + _h(xi + a, yi + b, zi + c) * (u if a else 1 - u) * (v if b else 1 - v) * (w if c else 1 - w)
    return r.astype(np.float32)
def fbm(x, y, z, scale=1.0, oct=4, gain=.5):
    s, a, t = 0, 1.0, 0
    for o in range(oct): s = s + a * vnoise(x * scale + 17.1 * o, y * scale - 9.7 * o, z * scale + 3.3 * o); t += a; a *= gain; scale *= 2.03
    return s / t
def smooth(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
