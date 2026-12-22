"""The world behind the hole: a light tunnel, the prize carousel, LED track around the rim, pointer."""
from core import *
import portal
from gifts3d import lathe, torus, rbox
C0 = portal.C0
BOX = [(-52, 34, 34, 40, (1, .98, .95), 11, 2.2), (-20, 62, 80, 8, (1, 1, 1), 16, 1.2), (48, 20, 9, 76, (.55, .82, 1), 22, 1.2), (68, 8, 5, 60, (1, 1, 1), 16, 1.0), (0, 8, 120, 60, (.42, .55, 1), .55, 9), (140, 20, 60, 12, (.4, .6, 1), 9, 2), (-128, 5, 14, 80, (1, .72, .30), 14, 1.8), (0, -42, 100, 9, (.30, .50, 1), 6, 2), (0, 82, 160, 9, (1, 1, 1), 7, 3)]
def no_light(m): m.cycles.emission_sampling = 'NONE'; return m
class World:
    def __init__(self):
        self.root = empty('World'); dark = simple('w_dark', '#0B1A46', rough=.34, metal=.35); gold = simple('w_gold', '#FFC247', rough=.2, metal=1.0); self.gold = gold
        # tunnel: ribbed tube, then a long smooth throat to the vanishing point
        V, F = [], []; n = 96; ys = []; y = .35
        while y < 25: ys += [(y, 5.35), (y + 1.55, 5.35), (y + 1.62, 5.10), (y + 1.95, 5.10)]; y += 2.02
        ys += [(26, 5.3), (60, 5.3), (150, 5.3)]
        for yy, r in ys:
            for i in range(n): a = 2 * math.pi * i / n; V.append((C0[0] + r * math.cos(a), yy, C0[2] + r * math.sin(a)))
        for j in range(len(ys) - 1):
            for i in range(n): k = (i + 1) % n; F.append((j * n + i, (j + 1) * n + i, (j + 1) * n + k, j * n + k))
        self.tunnel = mesh_obj('tunnel', V, F, [dark], smooth_=False, parent=self.root)
        self.rings = []
        for i, (yy, c, st, r) in enumerate(((5.0, '#3263EA', 6.0, .055), (9.6, '#45D9FF', 3.6, .045), (14.0, '#4B7BFF', 3.4, .045), (27.0, '#45D9FF', 1.3, .045), (58.0, '#3263EA', 1.3, .10))):
            m = no_light(emission(f'w_ring{i}', c, st)); o = torus(f'w_ring{i}', 5.04, r, m, self.root, (C0[0], yy, C0[2]), (math.pi / 2, 0, 0), 128, 8); self.rings.append((o, m, st))
        # fine mist hanging in the light: tiny bright beads, softened by the lens
        rg = np.random.default_rng(77); self.dust = empty('Dust', self.root); self.dust.rotation_mode = 'QUATERNION'; DV, DF = [], []; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0); bv = [tuple(v.co) for v in bm.verts]; bf = [tuple(v.index for v in q.verts) for q in bm.faces]; bm.free()
        for i in range(96):
            rr, aa, yy = 4.7 * math.sqrt(rg.uniform(.02, 1)), rg.uniform(0, 6.283), rg.uniform(1.5, 19); sz = rg.uniform(.008, .026) * (1 + yy / 14); b0 = len(DV); DV += [(rr * math.cos(aa) + q[0] * sz, yy + q[1] * sz, rr * math.sin(aa) + q[2] * sz) for q in bv]; DF += [tuple(k + b0 for k in q) for q in bf]
        self.dust_o = mesh_obj('dust', DV, DF, [no_light(emission('w_dust', '#A9CCFF', 5.0))], parent=self.dust)
        # glow at the far end
        gm = M('w_end'); tc = gm.coord('Object'); ln = gm.node('VectorMath', operation='LENGTH'); gm.put(ln.inputs[0], tc); col = gm.ramp(gm.math('DIVIDE', ln.outputs['Value'], 5.4), [(0, hexlin('#B9D2FF')), (.07, hexlin('#5C8BFF')), (.20, hexlin('#2348D0')), (.45, hexlin('#0D2178')), (1, hexlin('#040A2A'))]); em = gm.node('Emission'); gm.put(em.inputs[0], col); em.inputs[1].default_value = 1.6; gm.l.new(em.outputs[0], gm.out.inputs[0]); self.endm = no_light(gm.m)
        self.end = mesh_obj('w_end', [(0, 0, 0)] + [(5.4 * math.cos(2 * math.pi * i / 64), 0, 5.4 * math.sin(2 * math.pi * i / 64)) for i in range(64)], [(0, i + 1, (i + 1) % 64 + 1) for i in range(64)], [gm.m], parent=self.root); self.end.location = (C0[0], 148.0, C0[2])
        # carousel
        self.car = empty('Carousel', self.root); self.car.location = (C0[0], 4.0, -2.35); plat = simple('w_plat', '#0A1330', rough=.10, metal=.2, coat=1.0, coat_rough=.02)
        lathe('plat', [(0, 0), (4.48, 0), (4.55, -.03), (4.60, -.09)], plat, 128, self.car); lathe('plat2', [(4.60, -.18), (4.55, -.26), (3.4, -.70), (0, -.70)], plat, 128, self.car); self.edge_m = no_light(emission('w_edge', '#45D9FF', 6.0)); lathe('plat_led', [(4.585, -.09), (4.595, -.18)], self.edge_m, 128, self.car)
        torus('plat_t', 4.44, .026, gold, self.car, (0, 0, .004), seg=128, ring=8)
        self.pads = []
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5; e = empty(f'slot{i}', self.car); e.location = (3.62 * math.cos(a), 3.62 * math.sin(a), 0); e.rotation_quaternion = Quaternion((0, 0, 1), i * math.pi / 5)
            m = no_light(emission(f'pad{i}', '#3263EA', 1.2)); torus(f'pad{i}', .98, .022, m, e, (0, 0, .006), seg=64, ring=8); self.pads.append((e, m))
        # pointer: a solid arrow above the front slot
        pm = simple('w_ptr', '#F9FCFF', rough=.18, coat=1.0, emit=(1, 1, 1, 1), emit_s=.25); from logo3d import solid_mesh
        self.ptr = empty('Pointer', self.root); self.ptr.location = (C0[0], -.75, .82); self.ptr.scale = (1.35,) * 3; t = solid_mesh('ptr', [[(-.34, .22), (.34, .22), (.10, -.26), (0, -.36), (-.10, -.26)]], .12, .035, pm, 4); t.parent = self.ptr; t2 = solid_mesh('ptr_g', [[(-.44, .30), (.44, .30), (.13, -.36), (0, -.50), (-.13, -.36)]], .08, .03, gold, 4); t2.parent = self.ptr; t2.location = (0, .09, 0)
        # LED track just inside the rim: one mesh, colour per diode
        self.nled = 72; V, F = [], []; R = 3.38
        for i in range(self.nled):
            a = 2 * math.pi * i / self.nled; da = .5 * 2 * math.pi / self.nled * .62; b = len(V)
            for y0, r0, r1, s in ((-.02, R - .082, R + .082, 1.0), (-.11, R - .064, R + .064, .84)):
                for q, r in ((-da * s, r0), (da * s, r0), (da * s, r1), (-da * s, r1)): V.append((C0[0] + r * math.cos(a + q), y0, C0[2] + r * math.sin(a + q)))
            F += [(b + 4, b + 5, b + 6, b + 7)] + [(b + k, b + (k + 1) % 4, b + 4 + (k + 1) % 4, b + 4 + k) for k in range(4)]
        lm = M('w_led'); e = lm.node('Emission'); lm.put(e.inputs[0], lm.attr('led').outputs['Color']); e.inputs[1].default_value = 1.0; lm.l.new(e.outputs[0], lm.out.inputs[0]); self.led = mesh_obj('leds', V, F, [no_light(lm.m)], smooth_=False, parent=self.root); self.set_leds(np.tile(np.array([.02, .06, .25]), (self.nled, 1)))
        cm = M('w_cone'); lw = cm.node('LayerWeight'); lw.inputs[0].default_value = .5; tc = cm.node('TexCoord'); sp = cm.node('SeparateXYZ'); cm.put(sp.inputs[0], tc.outputs['Generated']); f_ = cm.math('MULTIPLY', cm.math('POWER', cm.math('SUBTRACT', 1.0, lw.outputs[1]), 2.2), cm.math('POWER', sp.outputs[2], 1.3)); em = cm.node('Emission'); em.inputs[0].default_value = hexlin('#CFE2FF'); self.cone_e = em.inputs[1]; tr = cm.node('BsdfTransparent'); ad = cm.node('AddShader'); mul = cm.math('MULTIPLY', f_, 1.0); self.cone_k = mul.node.inputs[1]; cm.put(em.inputs[1], mul); cm.l.new(em.outputs[0], ad.inputs[0]); cm.l.new(tr.outputs[0], ad.inputs[1]); cm.l.new(ad.outputs[0], cm.out.inputs[0])
        self.cone = lathe('w_cone', [(1.45, 0), (.18, 7.2)], no_light(cm.m), 64, self.root); self.cone.location = (C0[0], .40, -2.32); self.cone.visible_shadow = self.cone.visible_diffuse = self.cone.visible_glossy = False
        trk = simple('w_track', '#0A1230', rough=.3, metal=.6); torus('track', R, .115, trk, self.root, (C0[0], .045, C0[2]), (math.pi / 2, 0, 0), 144, 12)
    def set_leds(self, rgb): set_attr(self.led.data, 'led', np.concatenate([np.repeat(np.asarray(rgb, np.float32), 8, 0), np.ones((self.nled * 8, 1), np.float32)], 1), 'FLOAT_COLOR'); self.led.data.update()
def lights():
    L = {}
    L['key'] = area('key', (-9, -15, 12), (0, 0, 0), 5, 1950, (1, .97, .93)); L['rim'] = area('rim', (8, 6, 8), (0, 0, 0), 4, 1500, (.45, .68, 1)); L['fill'] = area('fill', (8, -18, -3), (0, 0, -1), 8, 420, (.70, .80, 1)); L['top'] = area('top', (C0[0], .6, 4.0), (C0[0], -.6, -2), 1.6, 420, (1, 1, 1), spread=70)
    return L
