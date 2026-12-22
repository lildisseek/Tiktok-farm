"""Splash pieces: crown sheet with a thick rim and fingers (SDF primitives), ballistic droplets (one merged mesh), liquid strands."""
from core import *
import sdf
def frame(n):
    n = np.array(n, float); n /= np.linalg.norm(n); u = np.cross(n, (0, 0, 1) if abs(n[2]) < .9 else (0, 1, 0)); u /= np.linalg.norm(u); return n, u, np.cross(n, u)
def crown(c, axis, Rb, Rr, H, thick=.04, rim=.09, nf=16, flen=.6, seed=1, wob=1.0, arc=None):
    """c centre, Rb base radius, Rr rim radius, H rim height; fingers of length flen leave the rim along the sheet. arc=(phi0, halfwidth) keeps only a part of the crown"""
    n, u, v = frame(axis); c = np.array(c, float); rg = np.random.default_rng(seed); ph = np.linspace(-math.pi, math.pi, 361)
    ang = np.array([2 * math.pi * (i + rg.uniform(-.3, .3)) / nf - math.pi for i in range(nf)]); amp = rg.uniform(.35, 1.15, nf); wd = rg.uniform(.07, .13, nf); wv = sum(rg.uniform(.4, 1) * np.sin(k * ph + rg.uniform(0, 6.28)) for k in (2, 3, 5, 7)) / 2.6
    bump = np.zeros_like(ph)
    for a, m, w in zip(ang, amp, wd): q = (ph - a + math.pi) % (2 * math.pi) - math.pi; bump += m * np.exp(-(q / w) ** 2)
    env = np.ones_like(ph)
    if arc: q = np.abs((ph - arc[0] + math.pi) % (2 * math.pi) - math.pi); env = np.clip((arc[1] - q) / (arc[1] * .45), 0, 1) ** .7
    Hp = H * (1 + .16 * wob * wv + .22 * bump) * env; Rp = Rb + (Rr - Rb) * (1 + .10 * wob * wv + .10 * bump) * env; rp = rim * (.75 + .45 * bump + .15 * wv) * (.25 + .75 * env); K = 6; ts = np.linspace(0, 1, K + 1)
    ext = float(Rp.max() + rp.max()) + .1; top = float(Hp.max() + rp.max()) + .1; cor = np.array([c + n * a + (u * math.cos(t) + v * math.sin(t)) * ext for a in (-.15, top) for t in np.linspace(0, 2 * math.pi, 25)]); lo, hi = cor.min(0), cor.max(0)
    def prof(H_, R_, t): return (1 - t) ** 2 * Rb + 2 * (1 - t) * t * (Rb + .18 * (R_ - Rb)) + t * t * R_, -.06 * (1 - t) ** 2 + 2 * (1 - t) * t * .60 * H_ + t * t * H_
    def fn(X, Y, Z):
        x, y, z = X - c[0], Y - c[1], Z - c[2]; a = x * n[0] + y * n[1] + z * n[2]; pu = x * u[0] + y * u[1] + z * u[2]; pv = x * v[0] + y * v[1] + z * v[2]; a, pu, pv = np.broadcast_arrays(a, pu, pv); rho = np.hypot(pu, pv); phi = np.arctan2(pv, pu); d = np.full(rho.shape, 9.0, np.float32)
        I = lambda q: np.interp(phi, ph, q); h_, r_, w_ = I(Hp), I(Rp), I(rp); P = [prof(h_, r_, t) for t in ts]
        for i in range(K):
            (r0, a0), (r1, a1) = P[i], P[i + 1]; er, ea = r1 - r0, a1 - a0; L = er * er + ea * ea + 1e-9; q = np.clip(((rho - r0) * er + (a - a0) * ea) / L, 0, 1); d = np.minimum(d, np.hypot(rho - r0 - q * er, a - a0 - q * ea) - thick * (1.7 - .7 * (i + q) / K))
        return sdf.smin(d, np.hypot(rho - r_, a - h_) - w_, .07).astype(np.float32)
    prims, tips = [(lo, hi, fn)], []
    if flen > .02:
        for i in range(nf):
            j = int(np.argmin(np.abs(ph - ang[i]))); e = env[j]
            if e < .25: continue
            r0, a0 = Rp[j], Hp[j]; r1, a1 = prof(Hp[j], Rp[j], .82); t = np.array((r0 - r1, a0 - a1)); t /= np.linalg.norm(t) + 1e-9; rad = u * math.cos(ang[i]) + v * math.sin(ang[i]); tan = -u * math.sin(ang[i]) + v * math.cos(ang[i]); L = flen * amp[i] * e; p0 = c + rad * r0 + n * a0; d = rad * t[0] + n * t[1] + tan * rg.uniform(-.22, .22); mid = p0 + d * L * .55 + n * .02; tip = p0 + d * L + n * (-.05 * L)
            r = rp[j]; prims += [sdf.cap(p0, mid, r * .85, r * .45), sdf.cap(mid, tip, r * .45, r * .38), sdf.sph(tip, r * rg.uniform(.62, .95))]; tips.append((tip, d))
    return prims, tips
class Burst:
    """ballistic droplets: closed-form position at any age (frames), so every frame is independent"""
    def __init__(s, c, axis, n, seed, speed=(.12, .42), spread=(.15, 1.1), r=(.03, .13), g=(0, 0, -.0035), drag=.045, life=(26, 48), rb=.5, delay=3.0, bias=None):
        rg = np.random.default_rng(seed); N, U, V = frame(axis); s.c = np.array(c, float); a = rg.uniform(0, 2 * math.pi, n); e = rg.uniform(*spread, n); s.rad = U[None] * np.cos(a)[:, None] + V[None] * np.sin(a)[:, None]
        s.dir = N[None] * np.cos(e)[:, None] + s.rad * np.sin(e)[:, None]; s.v = rg.uniform(0, 1, n) ** 1.4 * (speed[1] - speed[0]) + speed[0]; s.r = r[0] + (r[1] - r[0]) * rg.uniform(0, 1, n) ** 2.4; s.g = np.array(g, float); s.k = drag; s.L = rg.uniform(*life, n); s.d = rg.uniform(0, delay, n); s.rb = rb * rg.uniform(.6, 1.0, n); s.ph = rg.uniform(0, 6.28, n)
    def pos(s, age):
        t = np.clip(age - s.d, 0, None); return s.c + s.rad * s.rb[:, None] + s.dir * (s.v * (1 - np.exp(-s.k * t)) / s.k)[:, None] + .5 * s.g[None] * (t ** 2)[:, None]
    def at(s, age, life_age=None):
        """-> positions, velocity per frame, radii"""
        la = age if life_age is None else life_age; t = la - s.d; p = s.pos(age); v = (s.pos(age + .5) - s.pos(age - .5)); grow = np.clip(t / 2.5, 0, 1); die = np.clip((s.L - t) / 12, 0, 1); return p, v, s.r * grow * die ** .6
_ico = None
def ico():
    global _ico
    if _ico is None:
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.0); bm.verts.ensure_lookup_table(); _ico = (np.array([v.co[:] for v in bm.verts], np.float32), np.array([[v.index for v in f.verts] for f in bm.faces], np.int32)); bm.free()
    return _ico
def drops_mesh(name, P, Vel, R, mat, stretch=1.6, wob=None):
    """merged droplets, each stretched along its velocity; 'velocity' attribute gives Cycles real motion blur"""
    k = R > .006; P, Vel, R = P[k], Vel[k], R[k]; iv, fi = ico(); n = len(R)
    if n == 0: return None
    sp = np.linalg.norm(Vel, axis=1); D = np.where(sp[:, None] > 1e-5, Vel / np.maximum(sp, 1e-5)[:, None], (0, 0, 1)); q = np.clip(sp * stretch, 0, .9); al = (iv[None] * D[:, None]).sum(-1, keepdims=True)              # (n, nv, 1)
    off = iv[None] + D[:, None] * al * (q[:, None, None]); off -= (iv[None] - D[:, None] * al) * (q[:, None, None] * .28); V = P[:, None] + off * R[:, None, None]; F = (fi[None] + (np.arange(n) * len(iv))[:, None, None]).reshape(-1, 3)
    o = mesh_obj(name, V.reshape(-1, 3), F, [mat]); set_attr(o.data, 'velocity', np.repeat(Vel * 60, len(iv), 0), 'FLOAT_VECTOR'); return o
def strand(a, b, r0, r1, sag=0.0, neck=.35, beads=0, broken=0.0, seed=0, n=14):
    """liquid ligament between two points; broken 0..1 turns the middle into a row of beads"""
    a, b = np.array(a, float), np.array(b, float); rg = np.random.default_rng(seed); prims = []; side = np.cross(b - a, (0, 1, 0)); side = side / (np.linalg.norm(side) + 1e-9)
    pt = lambda t: a + (b - a) * t + side * sag * math.sin(math.pi * t) * (1 if seed % 2 else -1); rad = lambda t: lerp(r0, r1, t) * (neck + (1 - neck) * abs(2 * t - 1) ** 2.2) * (1 + .25 * math.sin(t * 17 + seed))
    L = 1 - .5 * broken; cut0, cut1 = .5 - .5 * broken * .72, .5 + .5 * broken * .72
    for i in range(n):
        t0, t1 = i / n, (i + 1) / n
        if broken > .02 and t1 > cut0 and t0 < cut1: continue
        prims.append(sdf.cap(pt(t0), pt(t1), rad(t0), rad(t1)))
    if broken > .02:
        for t in np.linspace(cut0 + .04, cut1 - .04, max(1, beads)): prims.append(sdf.sph(pt(t) + rg.normal(0, .02, 3), rad(.5) * rg.uniform(.9, 1.7)))
        prims += [sdf.sph(pt(cut0), rad(cut0) * 1.35), sdf.sph(pt(cut1), rad(cut1) * 1.35)]
    return prims
