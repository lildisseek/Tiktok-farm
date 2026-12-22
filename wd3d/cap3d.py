"""Durov's Cap: 5-panel cap modelled in code: silver satin front, black side/back panels, curved visor, seams with real stitches, metal plane emblem."""
from core import *
from noise3 import fbm, vnoise
A, Bk, H = 1.0, 1.10, 1.27          # half width, half depth, height
SEAMS = [-47, 47, 108, -108, 180]   # degrees, 0 = front
def superp(th):                     # front panel stands straighter than the back
    f = .5 + .5 * math.cos(th); return 2.05 + .85 * f ** 1.5
def arch(th):                       # the lower edge follows the curved visor
    d = abs((math.degrees(th) + 180) % 360 - 180); return .15 * max(0, math.cos(math.radians(min(d, 70) * 90 / 70))) ** 1.3 if d < 70 else 0.0
def crown_pt(th, s, off=0.0):
    """th: 0 = front (-y), s: 0 lower edge .. 1 top"""
    p = superp(th); a = s * math.pi / 2; r = math.cos(a) ** (2 / p) if s < 1 else 0.0; z = math.sin(a) ** (2 / p) * H
    # panels puff out slightly between the seams
    d = min(abs((math.degrees(th) - q + 180) % 360 - 180) for q in SEAMS); puff = .020 * (1 - math.exp(-(d / 9) ** 2)) * math.sin(math.pi * min(1, s * 1.1)) ** .7
    gro = -.014 * math.exp(-(d * r / 1.1) ** 2) if s < .97 else 0
    k = 1 + puff + gro
    x, y = A * r * math.sin(th) * k, -Bk * r * math.cos(th) * k
    z = z * k + arch(th) * (1 - s) ** 3
    v = Vector((x, y, z))
    if off:
        e = 1e-3; n = (crown_pt(th + e, s) - v).cross(crown_pt(th, min(1, s + e)) - v); v = v + (n.normalized() if n.length else Vector((0, 0, 1))) * off
    return v
PHI = math.radians(66); BL = .80       # visor: half angle of the joint, length
def visor_pt(u, v, side=0):
    """u -1..1 across, v 0..1 outwards"""
    ph = u * PHI; I = Vector((A * math.sin(ph) * 1.0, -Bk * math.cos(ph), arch(ph)))
    au = min(1.0, abs(u)); q = math.sin(au * math.pi / 2) ** .92; xo = math.copysign(q * (A * math.sin(PHI) + .13 * math.sin(math.pi * au ** 1.25)), u)
    yo = -Bk * math.cos(PHI) - (Bk * (1 - math.cos(PHI)) + BL) * math.cos(au * math.pi / 2) ** .66
    x = lerp(I.x, xo, v); y = lerp(I.y, yo, v)
    z = I.z * (1 - v) + (.15 - .50 * abs(x) ** 2.0) * v - .13 * v ** 1.5
    return Vector((x, y, z))
def tube_along(P, N, r=.0060, seg=.046, gap=.017, sides=6):
    """stitches: short rounded capsules along a polyline P with surface normals N; returns verts, faces"""
    P = [Vector(p) for p in P]; L = [0.0]
    for i in range(1, len(P)): L.append(L[-1] + (P[i] - P[i - 1]).length)
    def at(s):
        i = int(np.searchsorted(L, s)); i = min(max(i, 1), len(P) - 1); t = (s - L[i - 1]) / max(1e-6, L[i] - L[i - 1]); return P[i - 1].lerp(P[i], t), N[i - 1].lerp(N[i], t).normalized()
    V, F = [], []; s = gap
    while s + seg < L[-1]:
        ring = []
        for j, (t, rr, up) in enumerate(((0, .25, -.6), (.12, .8, .1), (.35, 1, .55), (.65, 1, .55), (.88, .8, .1), (1, .25, -.6))):
            c, n = at(s + seg * t); d = (at(s + seg)[0] - at(s)[0]).normalized(); b = d.cross(n).normalized(); base = len(V)
            for q in range(sides): a = 2 * math.pi * q / sides; V.append(c + n * (r * up + r * rr * math.sin(a)) + b * (r * rr * math.cos(a) * 1.15))
            ring.append(base)
        for j in range(5):
            for q in range(sides): F.append((ring[j] + q, ring[j] + (q + 1) % sides, ring[j + 1] + (q + 1) % sides, ring[j + 1] + q))
        s += seg + gap
    return V, F
def weave_images(w=256, n=16):
    """twill weave: height -> normal map + cavity (tiles seamlessly)"""
    y, x = np.mgrid[0:w, 0:w] / w * n; ix, iy = np.floor(x).astype(int), np.floor(y).astype(int); fx, fy = x - ix, y - iy
    over = ((ix + iy) % 4) < 2                                                 # 2/2 twill
    warp = np.sqrt(np.clip(1 - ((fx - .5) / .5) ** 2, 0, 1)); weft = np.sqrt(np.clip(1 - ((fy - .5) / .5) ** 2, 0, 1))
    hgt = np.where(over, warp * (.72 + .28 * np.sin(np.pi * fy)), weft * (.60 + .28 * np.sin(np.pi * fx)))
    hgt = hgt + .05 * np.sin(y * 2 * np.pi * 6) * over + .05 * np.sin(x * 2 * np.pi * 6) * ~over
    dx = (np.roll(hgt, -1, 1) - np.roll(hgt, 1, 1)) * 3.2; dy = (np.roll(hgt, -1, 0) - np.roll(hgt, 1, 0)) * 3.2; nn = np.stack([-dx, dy, np.ones_like(dx)], -1); nn /= np.linalg.norm(nn, axis=-1, keepdims=True)
    def im(name, rgb):
        i = bpy.data.images.new(name, w, w, alpha=False); i.colorspace_settings.name = 'Non-Color'; px = np.ones((w, w, 4), np.float32); px[..., :3] = rgb[::-1]; i.pixels.foreach_set(px.ravel()); i.update(); i.pack(); return i
    return im('weave_n', nn * .5 + .5), im('weave_c', np.repeat((.45 + .55 * hgt / hgt.max())[..., None], 3, -1))
WV = []
def fabric(name, color, metal, rough, imgs, scale, nstr=.7, sheen=0.0, coat=0.0, spec=.5, cav=.5):
    m = M(name); wv = m.node('Value'); wv.outputs[0].default_value = 1.0; WV.append(wv.outputs[0])        # weave strength: full in close-ups, melts away when threads get thinner than a pixel
    uv = m.node('UVMap'); uv.uv_map = 'uv'; mp = m.node('Mapping'); m.put(mp.inputs[0], uv.outputs[0]); mp.inputs['Scale'].default_value = (scale, scale, 1)
    tn = m.node('TexImage'); tn.image = imgs[0]; m.put(tn.inputs[0], mp.outputs[0]); tc = m.node('TexImage'); tc.image = imgs[1]; m.put(tc.inputs[0], mp.outputs[0])
    nm = m.node('NormalMap'); nm.uv_map = 'uv'; m.put(nm.inputs['Strength'], m.math('MULTIPLY', wv.outputs[0], nstr)); m.put(nm.inputs['Color'], tn.outputs[0])
    c = hexlin(color); col = m.mix(m.math('MULTIPLY', wv.outputs[0], cav), c, m.mix(1.0, c, tc.outputs[0], 'MULTIPLY'))
    m.bsdf(color=col, metal=metal, rough=m.math('ADD', rough, m.math('MULTIPLY', m.math('SUBTRACT', 1.0, wv.outputs[0]), .15)), normal=nm.outputs[0], sheen=sheen, sheen_rough=.4, coat=coat, coat_rough=.25, spec=spec); return m.m
PLANE_V = [[-38.595, -9.514], [37.773, -40.755], [42.82, -34.89], [24.093, 35.316], [11.738, 37.501], [-10.872, 14.721], [-10.399, 6.289], [18.388, -18.537], [15.689, -21.274], [-19.223, .79], [-29.707, 1.94], [-39.153, -2.576]]
PLANE_I = [[-2.924, .991], [0, 0], [.972, -3.643], [0, 0], [5.187, 5.226], [0, 0], [-2.46, 2.1], [0, 0], [3.579, -2.332], [0, 0], [3.132, 1.527], [0, 0]]
PLANE_O = [[0, 0], [3.179, -1.077], [0, 0], [-1.856, 6.746], [0, 0], [-2.216, -2.233], [0, 0], [2.467, -2.378], [0, 0], [-3.895, 2.327], [0, 0], [-2.738, -1.334]]
def plane_outline(n=6):
    """emblem outline of the original gift (bezier -> polygon), centred, y up, unit half-width"""
    out = []; N = len(PLANE_V); V, I, O = map(np.array, (PLANE_V, PLANE_I, PLANE_O))
    for i in range(N):
        j = (i + 1) % N; a, b, c, d = V[i], V[i] + O[i], V[j] + I[j], V[j]; k = 1 if np.allclose(O[i], 0) and np.allclose(I[j], 0) else n
        for q in range(k): t = q / k; out.append((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d)
    P = np.array(out); P[:, 1] *= -1; P -= (P.max(0) + P.min(0)) / 2; return P / 41.0
def poly_solid(name, outline, depth, bevel, mats, seg=3, res=None):
    """2D outline(s) -> bevelled solid lying in XZ, facing -Y. outline: list of closed loops"""
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = depth / 2; cu.bevel_depth = bevel; cu.bevel_resolution = seg; cu.offset = -bevel
    for lp in outline:
        sp = cu.splines.new('POLY'); sp.points.add(len(lp) - 1); sp.use_cyclic_u = True
        for q, (x, y) in zip(sp.points, lp): q.co = (x, y, 0, 1)
    for m in mats: cu.materials.append(m)
    o = bpy.data.objects.new(name, cu); link(o); o.rotation_mode = 'XYZ'; o.rotation_euler = (math.pi / 2, 0, 0); return o
def build(name='Cap', hi=True):
    imgs = weave_images(); root = empty(name); WV.clear()
    silver = fabric('cap_silver', '#8F97A5', .92, .36, imgs, 1, nstr=.55, cav=.35); black = fabric('cap_black', '#0C0D10', .0, .62, imgs, 1, nstr=.8, sheen=.5, cav=.5)
    under = fabric('cap_under', '#2B2E38', 0, .7, imgs, 1, nstr=.6, sheen=.3); thr_s = simple('thread_s', '#AEB5C0', rough=.45, metal=.45); thr_b = simple('thread_b', '#2A2C33', rough=.5, sheen=.3)
    # crown
    nt, ns = (240, 56) if hi else (96, 24); V, Fc, mi, UV = [], [], [], []
    for j in range(ns + 1):
        s = (j / ns) ** 1.05 * .999
        for i in range(nt): th = 2 * math.pi * i / nt - math.pi; V.append(crown_pt(th, s))
    for j in range(ns):
        for i in range(nt):
            i2 = (i + 1) % nt; Fc.append((j * nt + i, j * nt + i2, (j + 1) * nt + i2, (j + 1) * nt + i)); d = abs(math.degrees(2 * math.pi * (i + .5) / nt - math.pi)); mi.append(0 if d < 47 else 1)
            u0, u1 = i / nt * 34, (i + 1) / nt * 34; v0, v1 = j / ns * 8.6, (j + 1) / ns * 8.6; UV += [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
    cr = mesh_obj(name + '_crown', V, Fc, [silver, black, under], parent=root, mat_idx=mi); uv = cr.data.uv_layers.new(name='uv'); uv.data.foreach_set('uv', np.array(UV, np.float32).ravel())
    sol = mod(cr, 'SOLIDIFY', thickness=.035, offset=-1); sol.material_offset = 2; sol.material_offset_rim = 0
    # visor
    nu, nv = (120, 40) if hi else (48, 16); V, Fv, UV = [], [], []
    for j in range(nv + 1):
        for i in range(nu + 1): V.append(visor_pt(-1 + 2 * i / nu, j / nv))
    for j in range(nv):
        for i in range(nu):
            q = j * (nu + 1) + i; Fv.append((q, q + nu + 1, q + nu + 2, q + 1)); a = [V[k] for k in Fv[-1]]; UV += [(p.x * 5.4, p.y * 5.4) for p in a]
    piv = empty(name + '_visor', root); piv.location = (0, -Bk * .8, .08)
    vi = mesh_obj(name + '_visorm', [v - piv.location for v in V], Fv, [silver, under, simple('cap_piping', '#8A92A0', rough=.40, metal=.80)], parent=piv); uv = vi.data.uv_layers.new(name='uv'); uv.data.foreach_set('uv', np.array(UV, np.float32).ravel())
    sol = mod(vi, 'SOLIDIFY', thickness=.055, offset=-1); sol.material_offset = 1; sol.material_offset_rim = 2; mod(vi, 'BEVEL', width=.020, segments=4, limit_method='ANGLE', angle_limit=math.radians(50))
    # stitches
    SV, SF, SM = [], [], []
    def rows(P, N, mat, **kw):
        v, f = tube_along(P, N, **kw); b = len(SV); SV.extend(v); SF.extend([tuple(i + b for i in q) for q in f]); SM.extend([mat] * len(f))
    def crow(th0, s0, th1, s1, n=60, off=.004):
        P = [crown_pt(lerp(th0, th1, i / n), lerp(s0, s1, i / n), off) for i in range(n + 1)]; Nn = [(crown_pt(lerp(th0, th1, i / n), lerp(s0, s1, i / n), .05) - P[i]).normalized() for i in range(n + 1)]; return P, Nn
    for q in SEAMS:
        for d in (-1, 1):
            P, N = [], []
            for i in range(61):
                s = lerp(.03, .93, i / 60); r = max(.12, math.cos(s * math.pi / 2)); th = math.radians(q + d * 2.1 / r); P.append(crown_pt(th, s, .004)); N.append((crown_pt(th, s, .05) - P[-1]).normalized())
            rows(P, N, 0 if (abs(q) == 47 and d * q < 0) else 1)
    P, N = crow(math.radians(-46), .045, math.radians(46), .045, 90); rows(P, N, 0)
    for s in (.055, .105): P, N = crow(math.radians(48), s, math.radians(312), s, 200); rows(P, N, 1)
    vV, vF, vM = [], [], []
    for dk in (.045, .115, .185, .255, .325, .395, .465, .535, .605):          # rows run parallel to the outer edge and die at the joint
        P, N = [], []
        for i in range(161):
            u = lerp(-.985, .985, i / 160); ln = (visor_pt(u, 1) - visor_pt(u, 0)).length; v = 1 - dk / max(ln, 1e-4)
            if v < .05: 
                if len(P) > 12: break
                P, N = [], []; continue
            p = visor_pt(u, v); n = (visor_pt(u + .004, v) - p).cross(visor_pt(u, v + .01) - p).normalized(); n = -n if n.z < 0 else n; P.append(p + n * .003 - piv.location); N.append(n)
        if len(P) < 12: continue
        a, f = tube_along(P, N); b = len(vV); vV.extend(a); vF.extend([tuple(i + b for i in q) for q in f])
    mesh_obj(name + '_st', SV, SF, [thr_s, thr_b], parent=root, mat_idx=SM); mesh_obj(name + '_stv', vV, vF, [thr_s], parent=piv)
    # eyelets, button, emblem
    for th, s in ((78, .62), (-78, .62), (142, .62), (-142, .62)):
        p = crown_pt(math.radians(th), s, .004); n = (crown_pt(math.radians(th), s, .06) - p).normalized(); bpy.ops.mesh.primitive_torus_add(major_radius=.034, minor_radius=.012, major_segments=24, minor_segments=8)
        t = bpy.context.object; t.data.materials.append(thr_b); t.data.polygons.foreach_set('use_smooth', np.ones(len(t.data.polygons), dtype=bool)); t.parent = root; t.location = p; t.rotation_mode = 'QUATERNION'; t.rotation_quaternion = n.to_track_quat('Z', 'Y')
    bt = bpy.data.objects.new('x', None); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=20, radius=.105); me = bpy.data.meshes.new(name + '_btn'); bm.to_mesh(me); bm.free(); me.materials.append(silver)
    me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), dtype=bool)); uvl = me.uv_layers.new(name='uv'); b = bpy.data.objects.new(name + '_btn', me); link(b); b.parent = root; b.location = (0, 0, H + .004); b.scale = (1, 1, .42)
    chrome = simple('emblem_edge', '#F4F7FB', rough=.12, metal=1.0); ink = simple('emblem_ink', '#07080B', rough=.16, metal=.0, coat=1.0, coat_rough=.04)
    P = plane_outline(); sz = .31; ts = np.linspace(0, .98, 400); pts = [crown_pt(0, q) for q in ts]; arc = np.concatenate([[0], np.cumsum([(pts[i + 1] - pts[i]).length for i in range(399)])])
    mid = .40 * arc[-1]; rad = np.array([math.hypot(q.x, q.y) for q in pts])
    def emblem(nm, sc, dep, bev, mat, lift):
        o = poly_solid(nm, [P * sz * sc], dep, bev, [mat]); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o, do_unlink=True)
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm, faces=bm.faces); 
        for _ in range(2): bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > .05], cuts=1); bmesh.ops.triangulate(bm, faces=bm.faces)
        for v in bm.verts:                                                                 # wrap the flat emblem on the front panel
            x, y, z = v.co; s = float(np.interp(mid + y, arc, ts)); th = x / max(.35, float(np.interp(s, ts, rad)) * .97); q = crown_pt(th, s, .0); n = (crown_pt(th, s, .05) - q).normalized(); v.co = q + n * (lift + z + dep / 2 + bev)
        bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), dtype=bool)); ob = bpy.data.objects.new(nm, me); link(ob); ob.parent = root; mod(ob, 'EDGE_SPLIT', split_angle=math.radians(28)); return ob
    emblem(name + '_emE', 1.10, .010, .008, chrome, .0); emblem(name + '_emI', 1.0, .030, .010, ink, .010)
    return dict(root=root, visor=piv, weave=list(WV))
