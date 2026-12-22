"""3D WinDrop logo + @windrop_game. Every letter is its own object (letter solid + its piece of the dark plate)."""
from core import *
import json
from cap3d import poly_solid
D = json.load(open(os.path.join(HERE, 'logo.json')))
def mats():
    g = M('lg_gold'); g.bsdf(color=hexlin('#FFD200'), metal=.40, rough=.20, coat=1.0, coat_rough=.05, emit=hexlin('#FFCB05'), emit_s=.22)
    w = M('lg_white'); w.bsdf(color=hexlin('#F7FAFF'), metal=0, rough=.22, coat=1.0, coat_rough=.05, emit=hexlin('#DCE8FF'), emit_s=.14)
    p = M('lg_plate'); p.bsdf(color=hexlin('#070A14'), metal=.0, rough=.28, coat=1.0, coat_rough=.10)
    c = M('lg_gem'); f = c.attr('fac').outputs['Fac']; col = c.mix(f, hexlin('#0091D8'), hexlin('#5BF0FF')); c.bsdf(color=col, metal=.25, rough=.07, coat=1.0, coat_rough=.02, emit=col, emit_s=.38)
    return dict(win=g.m, drp=w.m, plate=p.m, gem=c.m)
def solid_mesh(name, loops, depth, bevel, mat, seg=4, off=None):
    """bevelled solid as a real mesh; centred in depth, front towards -Y"""
    o = poly_solid(name, loops, depth, bevel, [mat], seg)
    if off is not None: o.data.offset = off
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.transform(Matrix.Rotation(math.pi / 2, 4, 'X')); bpy.data.objects.remove(o, do_unlink=True)
    me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), dtype=bool)); ob = bpy.data.objects.new(name, me); link(ob)
    mod(ob, 'EDGE_SPLIT', split_angle=math.radians(32)); return ob
def gem_mesh(name, mat, inset=.017):
    T, G, C = D['gem']['T'], D['gem']['G'], D['gem']['C']
    h = dict(T0=.06, T1=.11, T2=.06, G0=.03, G1=.20, G2=.20, G3=.03, C=.03); P = {}
    for i, q in enumerate(T): P[f'T{i}'] = Vector((q[0], -h[f'T{i}'], q[1]))
    for i, q in enumerate(G): P[f'G{i}'] = Vector((q[0], -h[f'G{i}'], q[1]))
    P['C'] = Vector((C[0], -h['C'], C[1])); V, F, A = [], [], []
    fac = [('T0', 'G1', 'G0'), ('T0', 'T1', 'G1'), ('T1', 'G2', 'G1'), ('T1', 'T2', 'G2'), ('T2', 'G3', 'G2'), ('G0', 'G1', 'C'), ('G1', 'G2', 'C'), ('G2', 'G3', 'C')]; val = [.62, .95, .40, .80, .30, .18, .70, .02]
    for f, a in zip(fac, val):
        p = [P[k] for k in f]; n = (p[1] - p[0]).cross(p[2] - p[0]).normalized(); n = -n if n.y > 0 else n
        def ins(d):
            out = []
            for i in range(3):
                A0, B0, C0 = p[i], p[(i + 1) % 3], p[(i + 2) % 3]; e1 = (B0 - A0).normalized(); e2 = (C0 - A0).normalized(); s = (1 - e1.dot(e2) ** 2) ** .5; out.append(A0 + (e1 + e2) * (d / s))
            return out
        outer, top, b = ins(inset), ins(inset + .016), len(V)
        V += [q + Vector((0, .10, 0)) for q in outer] + [q - n * .012 for q in outer] + [q + n * .004 for q in top]; A += [a] * 9
        for r in (0, 3):
            for i in range(3): F.append((b + r + i, b + r + (i + 1) % 3, b + r + 3 + (i + 1) % 3, b + r + 3 + i))
        F.append((b + 6, b + 7, b + 8))
    o = mesh_obj(name, V, F, [mat], smooth_=False); set_attr(o.data, 'fac', A); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
class Logo:
    """root at the centre of the logo; letters[i]: empty at the letter's own centre (animate loc/rot/scale), rest = its place in the logo"""
    def __init__(self, name='Logo'):
        self.m = mats(); self.root = empty(name); self.items = []
        for i, l in enumerate(D['letters']):
            pl = np.array(l['plate'][0]); c = (pl.max(0) + pl.min(0)) / 2; e = empty(f'{name}_{i}{l["ch"]}', self.root); rest = Vector((c[0], 0, c[1])); e.location = rest
            sh = lambda loops: [[(x - c[0], y - c[1]) for x, y in r] for r in loops]
            p = solid_mesh(f'{name}_p{i}', sh(l['plate']), .20 + .002 * (i % 3), .045, self.m['plate']); p.parent = e; p.location = (0, .10, 0)
            if l['rings']: t = solid_mesh(f'{name}_l{i}', sh(l['rings']), .17, D['bev'], self.m[l['col']], off=0.0); t.parent = e; t.location = (0, -.075, 0)
            else: t = gem_mesh(f'{name}_gem', self.m['gem']); t.parent = e; t.location = (-c[0], -.005, -c[1]); self.gem = t
            self.items.append((e, rest, l['ch']))
class Handle:
    def __init__(self, lm, name='Handle'):
        self.root = empty(name); self.items = []
        w = M('hd_white'); w.bsdf(color=hexlin('#FFFFFF'), rough=.35, coat=.6, coat_rough=.1, emit=(1, 1, 1, 1), emit_s=.35); self.w = w.m
        for i, l in enumerate(D['handle']):
            pl = np.concatenate([np.array(r) for r in l['plate']]); c = (pl.max(0) + pl.min(0)) / 2; e = empty(f'{name}_{i}', self.root); rest = Vector((c[0], 0, c[1])); e.location = rest; sh = lambda loops: [[(x - c[0], y - c[1]) for x, y in r] for r in loops]
            p = solid_mesh(f'{name}_p{i}', sh(l['plate']), .10 + .0015 * (i % 3), .022, lm['plate'], 3); p.parent = e; p.location = (0, .05, 0)
            t = solid_mesh(f'{name}_l{i}', sh(l['rings']), .06, .010, self.w, 2); t.parent = e; t.location = (0, -.022, 0); self.items.append((e, rest, l['ch']))
