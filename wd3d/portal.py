"""Liquid portal: a crown splash that opens a hole in the air. Ring + thin lip + fingers as one signed-distance field, re-meshed per frame; droplets are separate solids."""
from core import *
import sdf
from noise3 import fbm, vnoise, smooth as sst
C0 = np.array((-.10, 0.0, .35)); R0 = 3.80            # portal centre / radius (x, y, z)
_r = np.random.default_rng(5)
def _modes(n, kmax, seed):
    r = np.random.default_rng(seed); return [(r.uniform(0, 6.283), int(r.integers(1, kmax + 1)), r.uniform(-1, 1), r.uniform(.5, 1)) for _ in range(n)]
MA, MB, MC = _modes(5, 4, 3), _modes(6, 7, 8), _modes(7, 9, 15)
def wave(phi, t, modes):
    s = 0
    for ph, k, w, a in modes: s = s + a * np.sin(k * phi + ph + w * t * 1.9)
    return s / (len(modes) ** .5 * .75)
def band_state(phi, S):
    """three merged swells (radius offset, tube radius) around the rim, all functions of the angle: reads as a rippling band of liquid"""
    t, ag = S['t'], S['agit']; g = S.get('grow', 1.0)
    R = S['R'] + .055 * ag * wave(phi, t, MA); r1 = S['r'] * (1 + .16 * ag * wave(phi + 1.7, t, MB))
    o2 = .38 * g * (1 + .20 * ag * wave(phi + .6, t * .8, MA)); r2 = .70 * S['r'] * g * (1 + .30 * ag * wave(phi + 2.9, t, MC))
    o3 = o2 + .28 * g * (1 + .24 * ag * wave(phi + 4.0, t * .9, MB)); r3 = .54 * S['r'] * g * (1 + .42 * ag * wave(phi + 5.1, t * 1.1, MC))
    for age, amp, k in S.get('pulses', ()):            # beat ripples running outwards through the band
        if 0 < age < 1.2:
            e = amp * math.exp(-5.0 * age) * math.sin(min(1, age * 14) * math.pi / 2)
            R = R + e * .45 * np.sin(k * phi + 9 * age); r1 = r1 + e * .30 * math.cos(20 * age); r2 = r2 + e * .30 * math.cos(20 * age - 1.6); o3 = o3 + e * .35 * (1 + .6 * np.sin((k + 3) * phi - 7 * age)); r3 = r3 + e * .22
    r1, r2, r3 = np.maximum(r1, .03), np.maximum(r2, .02), np.maximum(r3, .015); o2 = np.minimum(o2, r1 + r2 + .05); o3 = np.minimum(o3, o2 + r2 + r3 + .05)      # the swells always touch: no slits in the band
    return R, [(R * 0, r1), (o2, r2), (o3, r3)]
def ring_field(S, h=.05, blobs=(), crowns=()):
    if S is None:                                       # before the hole exists: only free blobs
        lo = np.min([b[0] for b in blobs], 0) - .35; hi = np.max([b[1] for b in blobs], 0) + .35; F = sdf.Field(lo, hi, h)
        for b in blobs: F.add(b, k=.22)
        F.edge = None; return F
    phi = np.linspace(-math.pi, math.pi, 1441); R, tubes = band_state(phi, S); ext = float(max((R + o + q).max() for o, q in tubes)) + .3; dep = float(max(q.max() for o, q in tubes)) + .25
    lo = np.array((C0[0] - ext, -dep, C0[2] - ext)); hi = np.array((C0[0] + ext, dep, C0[2] + ext))
    for b in blobs: lo = np.minimum(lo, np.array(b[0]) - .3); hi = np.maximum(hi, np.array(b[1]) + .3)
    F = sdf.Field(lo, hi, h); X, Z = np.meshgrid(F.ax[0], F.ax[2], indexing='ij'); ph = np.arctan2(Z - C0[2], X - C0[0]); rho = np.hypot(X - C0[0], Z - C0[2])
    I = lambda q: np.interp(ph, phi, q).astype(np.float32); Rp = I(R); T = [(I(o), I(q)) for o, q in tubes]; keep = (rho > Rp - 1.0) & (rho < Rp + 2.2); K = S.get('k', .30)
    for j, y in enumerate(F.ax[1]):
        if abs(y) > dep + .1: continue
        d = None
        for i, (o, q) in enumerate(T):
            e = np.hypot((rho - Rp - o)[keep], y - (.05 * i)) - q[keep]; d = e if d is None else sdf.smin(d, e, K)
        sl = F.d[:, j, :]; sl[keep] = np.minimum(sl[keep], d.astype(np.float32))
    for b in blobs: F.add(b, k=S.get('kb', .22))
    F.edge = (phi, R); return F
def liquid_material(kind='chrome'):
    m = M('liquid')
    if kind == 'chrome': m.bsdf(color=hexlin('#4F83FF'), metal=1.0, rough=.05, coat=1.0, coat_rough=.02, spec=.8)
    elif kind == 'deep': m.bsdf(color=hexlin('#3A78FF'), metal=1.0, rough=.06, coat=1.0, coat_rough=.01, spec=1.0, emit=hexlin('#0C3BE0'), emit_s=.10)
    elif kind == 'paint': m.bsdf(color=hexlin('#1442F0'), metal=0, rough=.12, sss=.25, sss_r=(.2, .5, 1), sss_s=.35, coat=1.0, coat_rough=.02)
    elif kind == 'mix': m.bsdf(color=hexlin('#1B4BFF'), metal=.62, rough=.09, coat=1.0, coat_rough=.015, spec=.7, emit=hexlin('#0A2BD0'), emit_s=.10)
    return m.m
class Portal:
    def __init__(self, kind='mix'):
        self.mat = liquid_material(kind); self.ring = None; self.hold = None; self.hm = holdout()
    def set(self, S, h=.05, blobs=(), kb=None):
        if S is not None and kb: S = dict(S, kb=kb)
        F = ring_field(S, h, blobs); v, q = F.mesh(); old = [o for o in (self.ring, self.hold) if o]
        self.ring = mesh_obj('ring', v, q, [self.mat]); sm = mod(self.ring, 'SMOOTH'); sm.factor = .5; sm.iterations = 4
        if F.edge is None: inn = np.stack([np.full(3, 200.0)] * 3, 1); f = np.array([[0, 1, 2]]); self.hold = None
        else:
            n = 360; phi = np.linspace(-math.pi, math.pi, n, endpoint=False); R = np.interp(phi, *F.edge)
            inn = np.stack([C0[0] + R * np.cos(phi), np.full(n, .03), C0[2] + R * np.sin(phi)], 1); out = np.stack([C0[0] + 90 * np.cos(phi), np.full(n, .03), C0[2] + 90 * np.sin(phi)], 1)
            i = np.arange(n); f = np.stack([i, (i + 1) % n, (i + 1) % n + n, i + n], 1); self.hold = mesh_obj('hold', np.concatenate([inn, out]), f, [self.hm], smooth_=False)
            for a in ('visible_diffuse', 'visible_glossy', 'visible_transmission', 'visible_volume_scatter', 'visible_shadow'): setattr(self.hold, a, False)
        for o in old: me = o.data; bpy.data.objects.remove(o, do_unlink=True); bpy.data.meshes.remove(me)
        return self.ring
IDLE = dict(R=R0, r=.265, t=0.0, agit=1.0)
