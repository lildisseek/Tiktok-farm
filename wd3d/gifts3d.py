"""Carousel items: real 3D versions of Telegram gifts (plus a karambit for the CS2 side). Each builder returns a root empty; item stands on z = 0, about 1.9 tall."""
from core import *
import json, sdf
from sdf import ell, sph, cap, chain
from cap3d import poly_solid, plane_outline
from logo3d import solid_mesh
from noise3 import fbm, vnoise, smooth as sst
S2 = json.load(open(os.path.join(HERE, 'shapes.json')))
def lathe(name, prof, mat, seg=72, parent=None, smooth_=True):
    V, F = [], []; n = len(prof)
    for r, z in prof:
        for i in range(seg): a = 2 * math.pi * i / seg; V.append((r * math.cos(a), r * math.sin(a), z))
    for j in range(n - 1):
        for i in range(seg): k = (i + 1) % seg; F.append((j * seg + i, j * seg + k, (j + 1) * seg + k, (j + 1) * seg + i))
    return mesh_obj(name, V, F, [mat], smooth_=smooth_, parent=parent)
def torus(name, R, r, mat, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), seg=72, ring=20):
    V, F = [], []
    for i in range(seg):
        a = 2 * math.pi * i / seg
        for j in range(ring): b = 2 * math.pi * j / ring; V.append(((R + r * math.cos(b)) * math.cos(a), (R + r * math.cos(b)) * math.sin(a), r * math.sin(b)))
    for i in range(seg):
        for j in range(ring): i2, j2 = (i + 1) % seg, (j + 1) % ring; F.append((i * ring + j, i2 * ring + j, i2 * ring + j2, i * ring + j2))
    o = mesh_obj(name, V, F, [mat], parent=parent); o.location = loc; o.rotation_mode = 'XYZ'; o.rotation_euler = rot; return o
def rbox(name, size, bev, mat, parent=None, loc=(0, 0, 0), seg=5):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0); [setattr(v, 'co', Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))) for v in bm.verts]
    bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bev, segments=seg, profile=.5, affect='EDGES'); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(mat); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), dtype=bool))
    o = bpy.data.objects.new(name, me); link(o); o.parent = parent; o.location = loc; o.rotation_mode = 'XYZ'; return o
def gem_solid(name, mat, r=.3, h=.28, n=8, parent=None, loc=(0, 0, 0)):
    """brilliant cut: table, crown, girdle, culet"""
    V = [(0, 0, h * .42)]; V += [(r * .56 * math.cos(2 * math.pi * i / n), r * .56 * math.sin(2 * math.pi * i / n), h * .42) for i in range(n)]
    V += [(r * math.cos(2 * math.pi * (i + .5) / n), r * math.sin(2 * math.pi * (i + .5) / n), h * .08) for i in range(n)]; V += [(r * .98 * math.cos(2 * math.pi * i / n), r * .98 * math.sin(2 * math.pi * i / n), h * .04) for i in range(n)]; V.append((0, 0, -h * .75)); c = len(V) - 1; F = []
    for i in range(n):
        j = (i + 1) % n; F += [(0, 1 + i, 1 + j), (1 + i, 1 + n + i, 1 + j), (1 + i, 1 + 2 * n + i, 1 + n + i), (1 + j, 1 + n + i, 1 + 2 * n + j), (1 + n + i, 1 + 2 * n + i, c), (1 + n + i, c, 1 + 2 * n + j)]
    o = mesh_obj(name, V, F, [mat], smooth_=False, parent=parent); o.location = loc; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
_m = {}
def mt(k, fn):
    if k not in _m: _m[k] = fn()
    return _m[k]
def glass(name, col, rough=.02, emit=None, es=0.0, ior=1.45):
    m = M(name); kw = dict(color=hexlin(col), rough=rough, trans=1.0, ior=ior, coat=0.0)
    if emit: kw.update(emit=hexlin(emit), emit_s=es)
    m.bsdf(**kw); return m.m
gold = lambda: mt('gold', lambda: simple('g_gold', '#FFC247', rough=.17, metal=1.0, coat=.4, coat_rough=.04))
steel = lambda: mt('steel', lambda: simple('g_steel', '#D9DEE8', rough=.16, metal=1.0))
def shard():
    e = empty('g_shard'); m = mt('ice', lambda: glass('g_ice', '#CFE4FF', rough=.03, emit='#7FA9FF', es=.16, ior=1.52)); rn = np.random.default_rng(3)
    for (x, y, h, r, tx, ty) in ((0, 0, 1.95, .40, 0, 2), (-.42, -.10, 1.25, .28, -8, -20), (.44, -.05, 1.35, .30, -4, 22), (-.18, -.36, .92, .24, -22, -8), (.26, -.38, .78, .22, -26, 12), (.05, .34, 1.35, .27, 16, 4), (-.62, .12, .80, .20, 4, -38), (.70, .06, .74, .19, 0, 40)):
        n = 6; V = []; a0 = rn.uniform(0, 1)
        for z, k in ((0, .80), (h * .62, 1.0)): V += [(r * k * math.cos(a0 + 2 * math.pi * i / n) * rn.uniform(.9, 1.08), r * k * math.sin(a0 + 2 * math.pi * i / n) * rn.uniform(.9, 1.08), z + (0 if z == 0 else rn.uniform(-.05, .05) * h)) for i in range(n)]
        V.append((r * .12, -r * .1, h)); V.append((0, 0, 0)); F = []
        for i in range(n): j = (i + 1) % n; F += [(i, j, n + j, n + i), (n + i, n + j, 2 * n), (j, i, 2 * n + 1)]
        o = mesh_obj('shard', V, F, [m], smooth_=False, parent=e); o.location = (x, y, 0); o.rotation_mode = 'XYZ'; o.rotation_euler = (math.radians(tx), math.radians(ty), 0); mod(o, 'BEVEL', width=.012, segments=2, limit_method='ANGLE')
    return e
def heart():
    e = empty('g_heart'); red = mt('red', lambda: simple('g_red', '#FF1F4B', rough=.16, metal=.35, coat=1.0, coat_rough=.03))
    k = lambda L: [[(x * .98, y * .98) for x, y in r] for r in L]
    a = solid_mesh('h_frame', k(S2['heart']), .34, .05, gold()); a.parent = e; a.location = (0, 0, 1.0); c = np.array(S2['heart_in'][0]) * .98
    for sg in (-1, 1):                                                       # faceted enamel front and back
        V = [(x, -sg * .22, y) for x, y in c] + [(x * .60, -sg * .40, y * .60 + .03) for x, y in c]; n = len(c); F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n, 2 * n))]
        o = mesh_obj('h_en', V, F, [red], smooth_=False, parent=e); o.location = (0, 0, 1.0); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); mod(o, 'BEVEL', width=.012, segments=2, limit_method='ANGLE')
    for x in (-.42, .42): torus('h_loop', .11, .035, gold(), e, (x, 0, 1.93), (math.pi / 2, 0, 0), 32, 12)
    return e
def potion():
    e = empty('g_potion'); g = mt('pg', lambda: glass('g_glass', '#FFF6E8', rough=.0, ior=1.33)); liq = mt('pl', lambda: simple('g_amber', '#FF9A0A', rough=.08, metal=0, emit=hexlin('#FF7A00'), emit_s=.75, coat=1.0, coat_rough=.02)); cork = mt('ck', lambda: simple('g_cork', '#B9772F', rough=.75))
    P = [(0, .06), (.30, .06), (.34, .02), (.36, .10), (.30, .16), (.62, .42), (.84, .78), (.80, 1.06), (.56, 1.26), (.27, 1.36), (.22, 1.44), (.22, 1.72), (.30, 1.75), (.30, 1.81), (.22, 1.83)]
    from_ = np.array(P); t = np.linspace(0, len(P) - 1, 90); pr_ = [(float(np.interp(q, range(len(P)), from_[:, 0])), float(np.interp(q, range(len(P)), from_[:, 1]))) for q in t]; b = lathe('p_glass', pr_, g, parent=e); mod(b, 'SMOOTH', factor=.5, iterations=6)
    L = [(0, .20), (.28, .20), (.55, .42), (.75, .78), (.735, .98), (0, .98)]; f = np.array(L); t = np.linspace(0, len(L) - 1, 60); pr_ = [(float(np.interp(q, range(len(L)), f[:, 0])), float(np.interp(q, range(len(L)), f[:, 1]))) for q in t]; l = lathe('p_liq', pr_, liq, parent=e); mod(l, 'SMOOTH', factor=.5, iterations=4)
    lathe('p_cork', [(0, 1.60), (.17, 1.60), (.20, 1.95), (.18, 1.98), (0, 1.98)], cork, parent=e); torus('p_ring', .235, .035, gold(), e, (0, 0, 1.46)); torus('p_base', .34, .05, gold(), e, (0, 0, .06)); return e
def peach():
    e = empty('g_peach'); m = M('g_peachm'); m.bsdf(color=m.attr('col').outputs['Color'], metal=1.0, rough=.15, coat=1.0, coat_rough=.03); F = sdf.Field((-1.1, -1.1, -1.05), (1.1, 1.1, 1.1), .035)
    F.add(ell((-.20, 0, 0), (.72, .84, .86)), k=.01); F.add(ell((.26, 0, 0), (.70, .84, .86)), k=.10); v, q = F.mesh(); z = v[:, 2] + .16 * v[:, 0] + .05 * np.sin(v[:, 0] * 3); st = sst(-.15, .15, np.sin(z * 7.2)); a = np.array(hexlin('#FFC23A')[:3]); b = np.array(hexlin('#4A1E0C')[:3])
    o = mesh_obj('peach', v, q, [m.m], parent=e); o.location = (0, 0, .90); set_attr(o.data, 'col', np.concatenate([a * st[:, None] + b * (1 - st[:, None]), np.ones((len(v), 1))], 1), 'FLOAT_COLOR'); mod(o, 'SMOOTH', factor=.5, iterations=6)
    P = [Vector((0, 0, 1.66)), Vector((-.03, 0, 1.80)), Vector((-.10, 0, 1.98))]; F2 = sdf.Field((-.4, -.3, 1.5), (.3, .3, 2.2), .02); F2.add(chain(P, [.06, .05, .065]), k=.01); v, q = F2.mesh(); mesh_obj('stem', v, q, [gold()], parent=e)
    V, Fc = [], []; n = 16
    for i in range(n + 1):
        t = i / n; w = .17 * math.sin(math.pi * t) ** .8
        for j, sg in enumerate((-1, 0, 1)): V.append((.0 + .66 * t, sg * w, 1.86 + .30 * math.sin(t * 2.2) - .05 * (sg == 0)))
    for i in range(n):
        for j in range(2): a_ = i * 3 + j; Fc.append((a_, a_ + 1, a_ + 4, a_ + 3))
    o = mesh_obj('leaf', V, Fc, [gold()], parent=e); mod(o, 'SOLIDIFY', thickness=.03); mod(o, 'SUBSURF', levels=1, render_levels=1); return e
def signet():
    e = empty('g_signet'); blk = mt('blk', lambda: simple('g_black', '#0B0D13', rough=.20, metal=.6, coat=1.0, coat_rough=.05)); n = 96; V, F = [], []; prof = [(0, -1), (.35, -.96), (.62, -.55), (.62, .55), (.35, .96), (0, 1)]
    for i in range(n):
        a = 2 * math.pi * i / n; top = max(0, math.sin(a)) ** 5; w = .30 + .26 * top; th = .17 + .13 * top; Ri = .66
        for (d, s) in ((0, -.9), (.5, -1), (1, -.72), (1, .72), (.5, 1), (0, .9)):
            R = Ri + th * d; x, z = R * math.cos(a), R * math.sin(a)
            if top > .55 and d == 1: z = max(z, .955); 
            V.append((x, s * w, z + .92))
    for i in range(n):
        for j in range(6): i2, j2 = (i + 1) % n, (j + 1) % 6; F.append((i * 6 + j, i * 6 + j2, i2 * 6 + j2, i2 * 6 + j))
    mi = [(1 if j == 5 else 0) for i in range(n) for j in range(6)]; o = mesh_obj('signet', V, F, [blk, gold()], parent=e, mat_idx=mi); mod(o, 'BEVEL', width=.02, segments=3, limit_method='ANGLE', angle_limit=math.radians(35)); mod(o, 'EDGE_SPLIT', split_angle=math.radians(30))
    p = solid_mesh('s_plane', [plane_outline() * .22], .03, .008, gold()); p.parent = e; p.location = (0, 0, 1.885); p.rotation_mode = 'XYZ'; p.rotation_euler = (math.radians(-90), 0, 0); return e
def ringbox():
    e = empty('g_ringbox'); sil = steel(); vel = mt('vel', lambda: simple('g_velvet', '#15121C', rough=.85, sheen=1.0, sheen_rough=.3)); dia = mt('dia', lambda: glass('g_dia', '#E9F6FF', rough=0, emit='#BFE6FF', es=.25, ior=2.2))
    rbox('rb_base', (1.45, 1.10, .62), .13, sil, e, (0, 0, .31)); rbox('rb_in', (1.24, .90, .10), .04, vel, e, (0, 0, .61)); l = rbox('rb_lid', (1.45, .30, 1.05), .12, sil, e, (0, .62, 1.12)); l.rotation_euler = (math.radians(-14), 0, 0); l2 = rbox('rb_lin', (1.20, .06, .82), .03, vel, e, (0, .45, 1.10)); l2.rotation_euler = (math.radians(-14), 0, 0)
    torus('rb_ring', .36, .052, gold(), e, (0, -.02, .98), (math.pi / 2, 0, 0)); gem_solid('rb_gem', dia, .24, .30, 8, e, (0, -.02, 1.48)); [setattr(o, 'location', o.location) for o in ()]
    for a in range(4): t = 2 * math.pi * (a + .5) / 4; c = lathe('claw', [(0, 0), (.022, 0), (.018, .16), (0, .17)], gold(), 10, e); c.location = (.15 * math.cos(t), -.02 + .15 * math.sin(t), 1.36)
    return e
def karambit():
    e = empty('g_knife'); m = M('g_fade'); m.bsdf(color=m.attr('col').outputs['Color'], metal=1.0, rough=.13, coat=.6, coat_rough=.02); blk = simple('g_grip', '#121318', rough=.45); k = 1.02; piv = empty('kn', e); piv.location = (.08, 0, .98); piv.rotation_mode = 'XYZ'; piv.rotation_euler = (0, math.radians(18), 0)
    sc = lambda L: [[(x * k, y * k) for x, y in r] for r in L]
    b = solid_mesh('k_blade', sc(S2['blade']), .035, .05, m.m, 1); b.parent = piv; co = np.empty(len(b.data.vertices) * 3, np.float32); b.data.vertices.foreach_get('co', co); co = co.reshape(-1, 3); a = np.degrees(np.arctan2(co[:, 2], co[:, 0])); t = np.clip((72 - a) / 142, 0, 1)
    stops = [(0, '#FFC21A'), (.28, '#FF6A1A'), (.55, '#F0268E'), (.8, '#8A2BFF'), (1, '#3B4BFF')]; cs = np.array([hexlin(c)[:3] for _, c in stops]); col = np.stack([np.interp(t, [p for p, _ in stops], cs[:, i]) for i in range(3)], 1); set_attr(b.data, 'col', np.concatenate([col, np.ones((len(co), 1))], 1), 'FLOAT_COLOR')
    h = solid_mesh('k_handle', sc(S2['handle']), .10, .03, steel(), 3); h.parent = piv; g = solid_mesh('k_grip', sc(S2['grip']), .17, .03, blk, 3); g.parent = piv; r = solid_mesh('k_ring', sc(S2['fring']), .09, .035, steel(), 3); r.parent = piv
    for x, y in S2['rivets']:
        c = lathe('riv', [(0, .02), (.035, .015), (.04, 0), (.04, -.24), (0, -.24)], gold(), 20, piv); c.rotation_mode = 'XYZ'; c.rotation_euler = (math.pi / 2, 0, 0); c.location = (x * k, -.118, y * k)
    return e
def bear():
    e = empty('g_bear'); m = M('g_plush'); m.bsdf(color=m.attr('col').outputs['Color'], metal=0, rough=.75, sheen=1.0, sheen_rough=.35, sheen_tint=hexlin('#9CC4FF')); F = sdf.Field((-1.05, -.95, -.05), (1.05, .75, 2.05), .028)
    F.add(ell((0, 0, .62), (.58, .50, .60)), k=.01); F.add(ell((0, -.06, 1.42), (.55, .50, .48)), k=.10)
    for s in (-1, 1): F.add(sph((s * .42, .0, 1.80), .20), k=.06); F.add(cap((s * .50, -.08, .92), (s * .78, -.36, .62), .19, .17), k=.08); F.add(cap((s * .38, -.22, .26), (s * .56, -.70, .24), .24, .23), k=.08); F.cut(ell((s * .43, -.21, 1.82), (.10, .08, .10)), k=.05)
    F.add(ell((0, -.50, 1.30), (.22, .16, .16)), k=.06); F.displace(lambda X, Y, Z: (vnoise((X + 5) * 21, (Y + 5) * 21, (Z + 5) * 21) - .5) * .05 + (vnoise((X + 5) * 9, (Y + 5) * 9, (Z + 5) * 9) - .5) * .04, band=.12); v, q = F.mesh()
    blue, wht, pink = (np.array(hexlin(c)[:3]) for c in ('#1557FF', '#F6F2FF', '#FF7FB8')); d = lambda c, r: np.sqrt((((v - np.array(c)) / np.array(r)) ** 2).sum(1)); w = np.maximum(sst(1.05, .9, d((0, -.55, 1.28), (.26, .22, .19))), sst(1.05, .9, d((0, -.42, .60), (.34, .25, .36)))); pk = np.zeros(len(v))
    for s in (-1, 1): pk = np.maximum(pk, sst(1.05, .9, d((s * .60, -.95, .24), (.17, .12, .17)))); pk = np.maximum(pk, sst(1.05, .85, d((s * .43, -.17, 1.82), (.12, .07, .12))))
    col = blue * (1 - w[:, None]) + wht * w[:, None]; col = col * (1 - pk[:, None]) + pink * pk[:, None]; o = mesh_obj('bear', v, q, [m.m], parent=e); set_attr(o.data, 'col', np.concatenate([col, np.ones((len(v), 1))], 1), 'FLOAT_COLOR')
    from frog import uv_sphere
    blk = simple('g_eye', '#050507', rough=.08, coat=1.0); red = simple('g_bow', '#E8122B', rough=.35, sheen=.5)
    for s in (-1, 1): a = uv_sphere('b_eye', .065, blk, 24, 14, e); a.location = (s * .20, -.525, 1.46)
    a = uv_sphere('b_nose', .075, blk, 24, 14, e); a.location = (0, -.66, 1.35); a.scale = (1.25, .8, .85); F3 = sdf.Field((-.55, -.80, .78), (.55, -.30, 1.22), .022); F3.add(sph((0, -.60, 1.0), .085), k=.01)
    for s in (-1, 1): F3.add(ell((s * .24, -.58, 1.02), (.20, .09, .14)), k=.05); F3.add(cap((s * .05, -.60, .96), (s * .17, -.60, .84), .05, .04), k=.03)
    v, q = F3.mesh(); mesh_obj('bow', v, q, [red], parent=e); return e
def ball():
    e = empty('g_ball'); g = mt('cb', lambda: glass('g_cball', '#FFFFFF', rough=0, ior=1.18)); cr = M('g_core'); lw = cr.node('LayerWeight'); lw.inputs[0].default_value = .35; col = cr.ramp(lw.outputs[1], [(0, hexlin('#FFE3F0')), (.35, hexlin('#FF4F8E')), (1, hexlin('#B4003C'))]); em = cr.node('Emission'); cr.put(em.inputs[0], col); em.inputs[1].default_value = 1.15; cr.l.new(em.outputs[0], cr.out.inputs[0])
    from frog import uv_sphere
    a = uv_sphere('cb_glass', .78, g, 64, 40, e); a.location = (0, 0, 1.16); b = uv_sphere('cb_core', .60, cr.m, 48, 30, e); b.location = (0, 0, 1.16)
    P = [(0, 0), (.72, 0), (.74, .06), (.66, .12), (.52, .30), (.55, .40), (.60, .46), (.52, .50), (0, .50)]; lathe('cb_base', P, gold(), parent=e, smooth_=False); return e
ALL = dict(shard=shard, heart=heart, potion=potion, peach=peach, signet=signet, ringbox=ringbox, knife=karambit, bear=bear, ball=ball)
