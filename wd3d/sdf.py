"""Small signed-distance modeller: smooth unions of simple solids on a regular grid -> quad mesh (OpenVDB dual contouring)."""
import numpy as np, math
import openvdb as vdb

class Field:
    def __init__(self, lo, hi, h):
        self.lo = np.array(lo, np.float32); self.h = float(h)
        self.n = np.ceil((np.array(hi) - self.lo) / h).astype(int) + 1
        self.d = np.full(self.n, 10.0, np.float32)
        self.ax = [self.lo[i] + np.arange(self.n[i], dtype=np.float32) * h for i in range(3)]
        self.log = []  # (kind, box, fn) kept for weights / colours
    def box(self, lo, hi):
        a = np.floor((np.array(lo) - self.lo) / self.h).astype(int); b = np.ceil((np.array(hi) - self.lo) / self.h).astype(int) + 1
        a = np.clip(a, 0, self.n); b = np.clip(b, 0, self.n)
        return tuple(slice(int(a[i]), int(b[i])) for i in range(3))
    def grid(self, s):
        return np.meshgrid(self.ax[0][s[0]], self.ax[1][s[1]], self.ax[2][s[2]], indexing='ij', sparse=True)
    def add(self, prim, k=.1, tag=None):
        lo, hi, fn = prim; m = k + 3 * self.h
        s = self.box(np.array(lo) - m, np.array(hi) + m)
        if any(x.stop <= x.start for x in s): return self
        X, Y, Z = self.grid(s); b = fn(X, Y, Z).astype(np.float32); a = self.d[s]
        self.d[s] = smin(a, b, k); return self
    def cut(self, prim, k=.05):
        lo, hi, fn = prim; m = k + 3 * self.h
        s = self.box(np.array(lo) - m, np.array(hi) + m)
        if any(x.stop <= x.start for x in s): return self
        X, Y, Z = self.grid(s); b = fn(X, Y, Z).astype(np.float32); a = self.d[s]
        self.d[s] = -smin(-a, b, k); return self
    def displace(self, fn, band=.25):
        s = self.box(self.lo, self.lo + self.n * self.h); X, Y, Z = self.grid(s)
        self.d += np.where(np.abs(self.d) < band, fn(X, Y, Z), 0).astype(np.float32); return self
    def sample(self, P):
        P = np.atleast_2d(np.asarray(P, np.float32)); q = (P - self.lo) / self.h; q = np.clip(q, 0, np.array(self.n) - 1.001); i = q.astype(int); f = q - i; r = 0
        for a in (0, 1):
            for b in (0, 1):
                for c in (0, 1): r = r + self.d[i[:, 0] + a, i[:, 1] + b, i[:, 2] + c] * (f[:, 0] if a else 1 - f[:, 0]) * (f[:, 1] if b else 1 - f[:, 1]) * (f[:, 2] if c else 1 - f[:, 2])
        return r
    def trace(self, O, D, tmax=3.0, step=None):
        """march rays from outside to the surface; O, D arrays (n,3)"""
        O = np.asarray(O, np.float32); D = np.asarray(D, np.float32); D = D / np.linalg.norm(D, axis=1, keepdims=True); t = np.zeros(len(O), np.float32)
        for _ in range(60): t = np.minimum(t + np.clip(self.sample(O + D * t[:, None]), -.05, .15) * .8, tmax)
        return O + D * t[:, None]
    def mesh(self, iso=0.0, adapt=0.0):
        g = vdb.FloatGrid(10.0); w = 4 * self.h
        g.copyFromArray(np.clip(self.d, -w, w)); g.background = w
        p, q = g.convertToQuads(iso)
        return p.astype(np.float32) * self.h + self.lo, q[:, ::-1].astype(np.int32)

def smin(a, b, k):
    if k <= 1e-6: return np.minimum(a, b)
    h = np.clip(k - np.abs(a - b), 0, None) / k
    return np.minimum(a, b) - h * h * h * k * (1 / 6.0)  # cubic smooth-min: C2, no visible crease

def ell(c, r, R=None):
    """ellipsoid (good first-order distance)"""
    c = np.array(c, np.float32); r = np.array(r, np.float32); m = float(r.max())
    def fn(X, Y, Z):
        x, y, z = X - c[0], Y - c[1], Z - c[2]
        if R is not None:
            x, y, z = (R[0][0] * x + R[1][0] * y + R[2][0] * z, R[0][1] * x + R[1][1] * y + R[2][1] * z, R[0][2] * x + R[1][2] * y + R[2][2] * z)
        k0 = np.sqrt((x / r[0]) ** 2 + (y / r[1]) ** 2 + (z / r[2]) ** 2); k1 = np.sqrt((x / r[0] ** 2) ** 2 + (y / r[1] ** 2) ** 2 + (z / r[2] ** 2) ** 2)
        return k0 * (k0 - 1) / np.maximum(k1, 1e-6)
    return c - m, c + m, fn

def sph(c, r): 
    c = np.array(c, np.float32)
    return c - r, c + r, lambda X, Y, Z: np.sqrt((X - c[0]) ** 2 + (Y - c[1]) ** 2 + (Z - c[2]) ** 2) - r

def cap(a, b, ra, rb=None):
    """round cone between a and b"""
    a = np.array(a, np.float32); b = np.array(b, np.float32); rb = ra if rb is None else rb; ab = b - a; L2 = float(ab @ ab) + 1e-9; m = max(ra, rb)
    def fn(X, Y, Z):
        x, y, z = X - a[0], Y - a[1], Z - a[2]
        t = np.clip((x * ab[0] + y * ab[1] + z * ab[2]) / L2, 0, 1)
        return np.sqrt((x - t * ab[0]) ** 2 + (y - t * ab[1]) ** 2 + (z - t * ab[2]) ** 2) - (ra + (rb - ra) * t)
    return np.minimum(a, b) - m, np.maximum(a, b) + m, fn

def chain(pts, rad):
    """tube along a polyline (hard union of round cones, already smooth because the points are dense)"""
    pts = [np.array(p, np.float32) for p in pts]; rad = [rad] * len(pts) if np.isscalar(rad) else rad
    caps = [cap(pts[i], pts[i + 1], rad[i], rad[i + 1]) for i in range(len(pts) - 1)]
    lo = np.min([c[0] for c in caps], axis=0); hi = np.max([c[1] for c in caps], axis=0)
    def fn(X, Y, Z):
        d = None
        for c in caps:
            e = c[2](X, Y, Z); d = e if d is None else np.minimum(d, e)
        return d
    return lo, hi, fn

def rot(ax, ay, az):
    """rotation matrix (columns = local axes) from degrees, XYZ order"""
    a, b, c = map(math.radians, (ax, ay, az)); ca, sa, cb, sb, cc, sc = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(c), math.sin(c)
    X = np.array([[1, 0, 0], [0, ca, -sa], [0, sa, ca]]); Y = np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]]); Z = np.array([[cc, -sc, 0], [sc, cc, 0], [0, 0, 1]])
    return Z @ Y @ X
