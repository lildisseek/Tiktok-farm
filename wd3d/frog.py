"""Kissed Frog as a real 3D collectible: SDF body (re-meshed per pose), separate eyes and lids, wet vinyl-like skin, lipstick kiss."""
import numpy as np, math
from core import *
import sdf
from sdf import ell, sph, cap, chain, rot
from noise3 import fbm, vnoise, smooth as sst

SIT = dict(
    shL=(-.80, -.36, 1.02), elL=(-1.04, -.62, .56), haL=(-.74, -1.04, .15),
    shR=(.80, -.36, 1.02), elR=(1.04, -.62, .56), haR=(.74, -1.04, .15),
    hipL=(-.74, .34, .62), knL=(-1.26, -.22, .74), anL=(-1.16, .30, .20), toL=(-1.34, -.52, .10),
    hipR=(.74, .34, .62), knR=(1.26, -.22, .74), anR=(1.16, .30, .20), toR=(1.34, -.52, .10),
    hdirL=(-.25, -1, -.05), hdirR=(.25, -1, -.05), fdirL=(-.35, -1, -.02), fdirR=(.35, -1, -.02), spread=1.0,
    smile=.35, open=0.0, puff=0.0, chest=0.0, crown=0.0,
)
LEAP = dict(SIT,
    shL=(-.78, -.28, 1.30), elL=(-1.18, -.52, 1.92), haL=(-.98, -.72, 2.72),
    shR=(.78, -.28, 1.30), elR=(1.18, -.52, 1.92), haR=(.98, -.72, 2.72),
    hipL=(-.62, .30, .50), knL=(-1.10, -.02, -.10), anL=(-.86, .42, -.86), toL=(-1.02, .20, -1.42),
    hipR=(.62, .30, .50), knR=(1.10, -.02, -.10), anR=(.86, .42, -.86), toR=(1.02, .20, -1.42),
    hdirL=(-.12, -.25, 1), hdirR=(.12, -.25, 1), fdirL=(-.25, -.45, -1), fdirR=(.25, -.45, -1), spread=1.35,
    smile=.2, open=.9)

def mixpose(a, b, t):
    out = {}
    for k in a:
        if isinstance(a[k], tuple): out[k] = tuple(a[k][i] + (b[k][i] - a[k][i]) * t for i in range(3))
        else: out[k] = a[k] + (b[k] - a[k]) * t
    return out

EYE = dict(L=np.array((-.70, -.30, 2.30)), R=np.array((.70, -.30, 2.30))); EYE_R = .43

def norm(v): v = np.array(v, float); return v / (np.linalg.norm(v) + 1e-9)

def paw(F, wrist, d, side, r=.075, L=.30, n=4, spread=1.0, up=(0, 0, 1), k=.06):
    """splayed toes with round pads"""
    d = norm(d); up = np.array(up, float); s = norm(np.cross(d, up)); w = np.array(wrist, float)
    F.add(ell(w + d * .08, (.17, .17, .10)), k=.10)
    for i in range(n):
        a = math.radians((i - (n - 1) / 2) * 27 * spread); v = norm(d * math.cos(a) + s * math.sin(a))
        ln = L * (1.0 if 0 < i < n - 1 else .86); tip = w + v * (ln + .10)
        F.add(cap(w + v * .05, tip, r * .92, r * .66), k=k); F.add(sph(tip, r * 1.25), k=.035)

def mouth_dirs(smile, n=61, off=0.0, reach=1.0):
    """rays (origin outside, direction inwards) that define the mouth line; traced onto the real surface later"""
    O, D = [], []; c = np.array((0, .05, 0.0))
    for i in range(n):
        u = -1 + 2 * i / (n - 1); th = u * math.radians(80) * reach
        z = 1.585 - .05 * (1 - u * u) + smile * ((.50 + .13 * u) * abs(u) ** 1.7 - .13 * (1 - u * u)) + off
        d = np.array((math.sin(th) * 1.12, -math.cos(th), 0)); O.append(c + d * 1.9 + (0, 0, z)); D.append(-d)
    return np.array(O), np.array(D)

def gape(o, u):
    """height of the mouth opening along the mouth line"""
    return o * .40 * np.clip(1 - (np.asarray(u) / .80) ** 2, 0, 1) ** .70
def smooth_curve(c, it=6):
    c = np.array(c, np.float32)
    for _ in range(it): c[1:-1] = .25 * c[:-2] + .5 * c[1:-1] + .25 * c[2:]
    return c

def build_field(p, h=.03):
    lo, hi = (-1.85, -1.75, -1.75 if p['toL'][2] < -.3 else -.12), (1.85, 1.35, 3.35 if p['haL'][2] > 2 else 2.95)
    F = sdf.Field(lo, hi, h)
    F.add(ell((0, .14, .86), (1.13 + .06 * p['puff'], 1.02, .86)), k=.01)
    F.add(ell((0, -.18, 1.74), (1.24, 1.02, .80)), k=.55)
    F.add(ell((0, -.42, .98), (.86, .72, .70)), k=.35)                      # chest / throat
    for sx in (-1, 1):
        F.add(ell((sx * .70, -.14, 2.24), (.50, .52, .50)), k=.30)         # eye mounds
        F.add(ell((sx * .90, -.60, 1.46), (.34, .34, .28)), k=.30)         # cheeks
    if p.get('crown', 0) > .01: F.add(ell((0, .10, 2.20 + .30 * p['crown']), (.66, .66, .46)), k=.30)        # fuller skull so a cap sits on a head, not on air
    O, D = mouth_dirs(p['smile'], reach=.97); ml = smooth_curve(F.trace(O, D))            # lips follow the real surface
    gp = gape(p['open'], np.linspace(-.97, .97, len(ml))); jaw = np.zeros_like(ml); jaw[:, 2] = gp
    F.add(chain(ml + (0, 0, .085), .070), k=.12); F.add(chain(ml - (0, 0, .085) - jaw, .076), k=.12)
    for s, sg in (('L', -1), ('R', 1)):
        sh, el, ha = p['sh' + s], p['el' + s], p['ha' + s]
        F.add(cap(sh, el, .25, .165), k=.22); F.add(cap(el, ha, .165, .125), k=.10)
        paw(F, ha, p['hdir' + s], sg, r=.075, L=.27, n=4, spread=p['spread'], up=(0, -.55, .8) if p['hdir' + s][2] > .5 else (0, 0, 1))
        hp, kn, an, to = p['hip' + s], p['kn' + s], p['an' + s], p['to' + s]
        F.add(cap(hp, kn, .46, .30), k=.22); F.add(cap(kn, an, .27, .15), k=.14); F.add(cap(an, to, .15, .125), k=.10)
        paw(F, to, p['fdir' + s], sg, r=.082, L=.36, n=4, spread=p['spread'] * 1.05, up=(0, -.8, .5) if p['fdir' + s][2] < -.5 else (0, 0, 1))
    # soft skin relief: real geometry, no shader noise
    mf = chain(ml[::4], .0)[2]
    F.displace(lambda X, Y, Z: (fbm(X + 9, Y + 9, Z + 9, 5.2, 2) - .5) * .032 * sst(.14, .42, mf(X, Y, Z)), band=.12)
    O, D = mouth_dirs(p['smile'], n=81); m = smooth_curve(F.trace(O, D)); F.mouth = m
    rad = [.022 + .030 * (1 - abs(-1 + 2 * i / (len(m) - 1)) ** 4) for i in range(len(m))]
    F.cut(chain(m + np.array(D) * .020, rad), k=.045)
    if p['open'] > .01:
        us = np.linspace(-1, 1, len(m)); rs = np.hypot(m[:, 0], m[:, 1] - .05); o = p['open']
        def slot(X, Y, Z):                                   # one smooth slot between the lips, no scallops
            u = np.degrees(np.arctan2(X, -(Y - .05))) / 80; g = gape(o, u); zm = np.interp(u, us, m[:, 2]) - g * .5; dz = np.abs(Z - zm) - g * .5; dr = np.interp(u, us, rs) - .40 - np.hypot(X, Y - .05); return np.hypot(np.maximum(dz + .05, 0), np.maximum(dr + .05, 0)) + np.minimum(np.maximum(dz + .05, dr + .05), 0) - .05 + .09 * (1 - sst(.0, .06, g)) + (Y > .1) * .5
        F.cut((np.array((-1.25, -1.45, m[:, 2].min() - .5)), np.array((1.25, .1, m[:, 2].max() + .1)), slot), k=.035)
        g0 = float(gape(p['open'], 0)); mc = m[len(m) // 2]; F.tongue = (np.array((0, mc[1] + .36, mc[2] - g0 * .80)), np.array((.27, .30, .085)))
        if g0 > .12: F.add(ell(*F.tongue), k=.02)
    n = F.trace(np.array([(-.15, -2, 1.98), (.15, -2, 1.98)]), np.array([(0, 1, 0), (0, 1, 0)]))
    for q in n: F.cut(ell(q, (.034, .06, .026)), k=.03)
    return F

# ---------- shading: everything is baked into vertex attributes ----------
_sp = np.random.default_rng(21); SPOTS = []
for _ in range(60):
    a, e = _sp.uniform(0, 2 * math.pi), _sp.uniform(-.15, 1.0); d = np.array((math.cos(a) * math.sqrt(max(0, 1 - e * e)), math.sin(a) * math.sqrt(max(0, 1 - e * e)), e))
    SPOTS.append((d, _sp.uniform(.05, .15)))
def lin(h): return np.array(hexlin(h)[:3], np.float32)
def mixc(a, b, t): return a * (1 - t[:, None]) + b * t[:, None]
KISS = [dict(o=(.72, -2.2, 1.93), d=(-.10, 1, -.06), roll=-16, s=.60), dict(o=(-.30, -2.0, 2.62), d=(.02, 1, -.62), roll=13, s=.40)]
def paint(v, F, p):
    x, y, z = v[:, 0], v[:, 1], v[:, 2]
    base, deep, light, lipc, dark = lin('#FF4F68'), lin('#B3163A'), lin('#F9A596'), lin('#CF1E46'), lin('#2A030C')
    n1 = fbm(x + 5, y + 5, z + 5, 1.9, 3); col = np.repeat(base[None], len(v), 0); col = mixc(col, deep, np.clip((n1 - .42) * 1.5, 0, .42))
    # spots on the back, the crown of the head and the outer limbs
    wob = (fbm(x + 3, y + 7, z + 1, 6, 2) - .5) * .09; sp = np.zeros(len(v), np.float32); c0 = np.array((0, .1, 1.25)); q = v - c0; ql = np.linalg.norm(q, axis=1); u = q / ql[:, None]
    for d, r in SPOTS: sp = np.maximum(sp, sst(r + .035, r - .02, np.linalg.norm(u - d, axis=1) + wob))
    up = np.maximum(sst(-.95, -.10, y + .60 * (z - 1.9)), sst(.95, 1.25, np.abs(x)) * .8); col = mixc(col, deep, sp * up * .80)
    belly = np.clip(1.28 - np.sqrt((x / .84) ** 2 + ((y + .98) / .75) ** 2 + ((z - .88) / .72) ** 2), 0, 1) * 1.7; col = mixc(col, light, np.clip(belly, 0, 1) * .92)
    m = F.mouth[::2]; d = np.full(len(v), 9.0, np.float32); near = (z > .9) & (z < 2.5) & (y < .4); vi = v[near]
    A_, B_ = m[:-1], m[1:]; AB = B_ - A_; t_ = np.clip(((vi[:, None, :] - A_[None]) * AB[None]).sum(-1) / ((AB ** 2).sum(-1)[None] + 1e-9), 0, 1)      # distance to the line, not to its points: no beads
    d[near] = np.sqrt(np.min((((vi[:, None, :] - A_[None]) - t_[..., None] * AB[None]) ** 2).sum(-1), axis=1))
    lips = sst(.19, .07, d); col = mixc(col, lipc, lips * .62); p['_dm'] = d
    if p['open'] > .01:
        uu = np.degrees(np.arctan2(x, -(y - .05))) / 80; M_ = F.mouth; zt = np.interp(uu, np.linspace(-1, 1, len(M_)), M_[:, 2]); g = gape(p['open'], uu); ins = sst(1.10, .93, np.abs(z - zt + g * .5) / np.maximum(g * .5 + .006, 1e-3)) * (g > .01) * (y < -.2)
        col = mixc(col, dark * .8, np.clip(ins, 0, 1))
        if hasattr(F, 'tongue'): c_, r_ = F.tongue; e = np.sqrt((((v - c_) / (r_ + .025)) ** 2).sum(1)); col = mixc(col, lin('#E5476A'), sst(1.08, .96, e) * ins)
    # palms / toe pads a little lighter
    rough = .27 + .16 * fbm(x + 1, y + 2, z + 3, 7, 2) - .05 * lips
    # kiss decals: projected UVs (one map per print) + facing mask
    uvs = []
    for K in KISS:
        o = F.trace(np.array([K['o']]), np.array([K['d']]))[0]; dn = norm(K['d']); r = norm(np.cross(dn, (0, 0, 1))); t = np.cross(r, dn); a = math.radians(K['roll']); r, t = r * math.cos(a) + t * math.sin(a), t * math.cos(a) - r * math.sin(a)
        w = v - o; uv = np.stack([(w @ r) / K['s'] + .5, (w @ t) / K['s'] + .5], 1); uv[np.abs(w @ dn) > .45] = -5; uvs.append(uv)
    return col, rough, uvs

def kiss_image(w=512):
    """lipstick print, drawn by code: two lips with streaks and worn edges; RGBA alpha = pigment"""
    y, x = np.mgrid[0:w, 0:w].astype(np.float32); x = (x / w - .5) * 2.3; y = -(y / w - .5) * 2.3
    ax = np.abs(x)
    top_u = .52 * np.clip(1 - (ax / .98) ** 2.1, 0, 1) ** .72 - .16 * np.exp(-(x / .16) ** 2)       # cupid's bow
    low_u = .085 + .05 * np.cos(np.clip(ax * 1.7, 0, np.pi)) - .06 * ax
    up = np.minimum(top_u - y, y - low_u)
    low_t = -.075 - .055 * np.cos(np.clip(ax * 1.8, 0, np.pi)) + .05 * ax
    low_b = -.50 * np.clip(1 - (ax / .86) ** 2.3, 0, 1) ** .62
    dn = np.minimum(low_t - y, y - low_b)
    e = np.maximum(up, dn); a = np.clip(e / .035, 0, 1)
    rng = np.random.default_rng(4); fan = np.zeros_like(x)
    for i in range(46):
        ph, fr, am = rng.uniform(0, 6.28), rng.uniform(9, 46), rng.uniform(.3, 1); fan += am * np.sin((x * (1 + .35 * np.abs(y))) * fr + ph + y * rng.uniform(-2, 2))
    fan = fan / 6.0; streak = np.clip(.80 + .55 * fan, 0, 1)
    n = np.zeros_like(x)
    for s in (6, 13, 27, 60):
        g = rng.random((s + 2, s + 2)).astype(np.float32); gi = np.clip((x / 2.3 + .5) * s, 0, s); gj = np.clip((y / 2.3 + .5) * s, 0, s)
        i0, j0 = gi.astype(int), gj.astype(int); fi, fj = gi - i0, gj - j0; fi = fi * fi * (3 - 2 * fi); fj = fj * fj * (3 - 2 * fj)
        n += (g[j0, i0] * (1 - fi) * (1 - fj) + g[j0, i0 + 1] * fi * (1 - fj) + g[j0 + 1, i0] * (1 - fi) * fj + g[j0 + 1, i0 + 1] * fi * fj) / 4
    a = np.clip(a * streak * np.clip(.35 + 1.5 * n, 0, 1.0), 0, 1)
    im = bpy.data.images.new('kiss', w, w, alpha=True, float_buffer=False); px = np.zeros((w, w, 4), np.float32); px[..., :3] = 1; px[..., 3] = a[::-1]
    px[..., :3] = a[::-1][..., None]; px[..., 3] = 1
    im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(px.ravel()); im.update(); im.pack(); return im

def skin_material():
    m = M('frog_skin'); col = m.attr('col').outputs['Color']; im = kiss_image(); k = None
    for i in range(len(KISS)):
        t = m.node('TexImage'); t.image = im; t.extension = 'CLIP'; m.put(t.inputs[0], m.attr(f'kuv{i}').outputs['Vector']); k = t.outputs[0] if k is None else m.math('MAXIMUM', k, t.outputs[0])
    col = m.mix(k, col, hexlin('#8E0019')); seam = m.node('MapRange'); seam.interpolation_type = 'SMOOTHSTEP'; m.put(seam.inputs[0], m.attr('dm').outputs['Fac']); seam.inputs[1].default_value, seam.inputs[2].default_value, seam.inputs[3].default_value, seam.inputs[4].default_value = .036, .066, .95, 0.0; col = m.mix(seam.outputs[0], col, hexlin('#2A030C'))
    rough = m.math('SUBTRACT', m.attr('rough').outputs['Fac'], m.math('MULTIPLY', k, .06))
    m.bsdf(color=col, rough=rough, sss=.30, sss_r=(1.0, .26, .20), sss_s=.15, coat=.85, coat_rough=.06, ior=1.42, spec=.5)
    return m.m

def eye_material():
    m = M('frog_eye'); co = m.coord('Object')
    nrm = m.node('VectorMath', operation='NORMALIZE'); m.put(nrm.inputs[0], co)
    dot = m.node('VectorMath', operation='DOT_PRODUCT'); m.put(dot.inputs[0], nrm.outputs[0]); dot.inputs[1].default_value = (0, -1, 0)
    ang = m.math('ARCCOSINE', m.math('MINIMUM', dot.outputs['Value'], .99999)); a = m.math('DIVIDE', ang, math.pi)      # 0 front .. 1 back
    fib = m.node('TexNoise'); fib.inputs['Scale'].default_value = 7; fib.inputs['Detail'].default_value = 5
    sep = m.node('SeparateXYZ'); m.put(sep.inputs[0], nrm.outputs[0]); th = m.math('ARCTAN2', sep.outputs[2], sep.outputs[0])
    cmb = m.node('CombineXYZ'); m.put(cmb.inputs[0], m.math('MULTIPLY', m.math('SINE', th), 2.2)); m.put(cmb.inputs[1], m.math('MULTIPLY', m.math('COSINE', th), 2.2)); m.put(cmb.inputs[2], m.math('MULTIPLY', a, 2.0)); m.put(fib.inputs['Vector'], cmb.outputs[0])
    col = m.ramp(a, [(0, (.004, .002, .004, 1)), (.142, (.004, .002, .004, 1)), (.154, hexlin('#7A2A06')), (.20, hexlin('#FFB01E')), (.232, hexlin('#C65A08')), (.250, hexlin('#2A0A08')), (.262, hexlin('#E8D9D2')), (.33, hexlin('#FFF6F0')), (.6, hexlin('#F6D9D2'))])
    iris = m.ramp(a, [(.145, (0, 0, 0, 1)), (.160, (1, 1, 1, 1)), (.236, (1, 1, 1, 1)), (.250, (0, 0, 0, 1))])
    col = m.mix(m.math('MULTIPLY', iris, .55), col, m.ramp(fib.outputs[0], [(.35, hexlin('#5A1A02')), (.62, hexlin('#FFD36A'))]), 'OVERLAY')
    m.bsdf(color=col, rough=.18, sss=.08, sss_r=(1, .4, .3), sss_s=.05, coat=1.0, coat_rough=.015, ior=1.38)
    return m.m

def uv_sphere(name, r, mat, seg=64, ring=40, parent=None, zmin=None):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=ring, radius=r); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    me.materials.append(mat); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), dtype=bool)); o = bpy.data.objects.new(name, me); link(o); o.parent = parent; return o

def lid_mesh(name, r, mat, parent, upper=True, thick=.035):
    """spherical shell (cap of the eyeball); at rest it sits behind the eye, rotating about X brings it over"""
    v, f = [], []; nu, nv = 48, 20; span = math.radians(138 if upper else 80)
    for j in range(nv + 1):
        for i in range(nu + 1):
            a = math.pi * i / nu; b = span * j / nv                           # a: around X axis hinge side to side, b: from the edge backwards
            d = Vector((math.cos(a), -math.sin(a) * math.cos(b), math.sin(a) * math.sin(b)))
            v.append(d * r)
    for j in range(nv):
        for i in range(nu): q = j * (nu + 1) + i; f.append((q, q + 1, q + nu + 2, q + nu + 1))
    o = mesh_obj(name, v, f, [mat], parent=parent); mod(o, 'SOLIDIFY', thickness=thick, offset=1.0); mod(o, 'BEVEL', width=.014, segments=3, limit_method='ANGLE'); o.rotation_mode = 'XYZ'
    if not upper: o.scale = (1, 1, -1)
    return o

class Frog:
    def __init__(self, name='Frog', h=.03):
        self.h = h; self.root = empty(name); self.root.rotation_mode = 'QUATERNION'
        self.skin = skin_material(); self.lidm = simple('frog_lid', '#EE4567', rough=.3, sss=.25, sss_r=(1, .26, .2), sss_s=.12, coat=.85, coat_rough=.06); self.eye_m = eye_material(); self.body = None; self.eyes = {}
        for s in 'LR':
            piv = empty(f'{name}_eye{s}', self.root); piv.location = EYE[s]
            ball = uv_sphere(f'{name}_ball{s}', EYE_R, self.eye_m, parent=piv); ball.rotation_mode = 'XYZ'
            up = lid_mesh(f'{name}_lidU{s}', EYE_R * 1.035, self.lidm, piv, True); lo = lid_mesh(f'{name}_lidD{s}', EYE_R * 1.03, self.lidm, piv, False)
            self.eyes[s] = (piv, ball, up, lo)
        self.tongue = None; self.pose_key = None
    def set_body(self, p):
        F = build_field(p, self.h); v, q = F.mesh(); col, rough, uvs = paint(v, F, p)
        old = self.body
        self.body = mesh_obj('FrogBody', v, q, [self.skin], parent=self.root)
        me = self.body.data; set_attr(me, 'col', np.concatenate([col, np.ones((len(v), 1), np.float32)], 1), 'FLOAT_COLOR'); set_attr(me, 'rough', rough); set_attr(me, 'dm', p.pop('_dm'))
        for i, uv in enumerate(uvs): set_attr(me, f'kuv{i}', np.concatenate([uv, np.zeros((len(v), 1))], 1), 'FLOAT_VECTOR')
        sm = mod(self.body, 'SMOOTH'); sm.factor = .5; sm.iterations = 3
        if old: me = old.data; bpy.data.objects.remove(old, do_unlink=True); bpy.data.meshes.remove(me)
        return self.body
    def set_face(self, look=(0, 0), lid=(.12, .12), low=(.05, .05)):
        """look: yaw/pitch degrees; lid 0 open .. 1 closed"""
        for i, s in enumerate('LR'):
            piv, ball, up, lo = self.eyes[s]
            sg = -1 if s == 'L' else 1
            ball.rotation_euler = (math.radians(-look[1]), 0, math.radians(look[0] - sg * 6))   # nearly parallel gaze
            piv.rotation_mode = 'XYZ'; piv.rotation_euler = (0, 0, math.radians(sg * 10))
            up.rotation_euler = (math.radians(-88 + 133 * lid[i]), 0, 0)
            lo.rotation_euler = (math.radians(58 - 60 * low[i]), 0, 0) if False else (math.radians(62 - 58 * low[i]), 0, 0)
