"""Shared helpers: easing, meshes, materials, studio light. 1 Blender unit = 100 px in the portal plane (y = 0)."""
import bpy, bmesh, math, os, sys
import numpy as np
from mathutils import Vector, Matrix, Quaternion, Euler

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------- easing ----------
def cl(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def pr(f, f0, d): return cl((f - f0) / d) if d else (1.0 if f >= f0 else 0.0)
def lerp(a, b, t): return a + (b - a) * t
def o_cub(t): return 1 - (1 - t) ** 3
def o_quint(t): return 1 - (1 - t) ** 5
def o_expo(t): return 1.0 if t >= 1 else 1 - 2 ** (-10 * t)
def i_cub(t): return t ** 3
def i_quad(t): return t * t
def io_cub(t): return 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2
def io_sine(t): return 0.5 - 0.5 * math.cos(math.pi * t)
def smooth(t): return t * t * (3 - 2 * t)
def o_back(t, s=1.70158): return 1 + (s + 1) * (t - 1) ** 3 + s * (t - 1) ** 2
def spring(t, freq=2.2, damp=6.0):
    """0 -> 1 with a decaying oscillation; t in seconds"""
    return 0.0 if t <= 0 else 1 - math.exp(-damp * t) * (math.cos(2 * math.pi * freq * t) + damp / (2 * math.pi * freq) * math.sin(2 * math.pi * freq * t))
def ring_out(t, freq=3.0, damp=7.0):
    """decaying oscillation starting at 0: sin-like kick"""
    return 0.0 if t <= 0 else math.exp(-damp * t) * math.sin(2 * math.pi * freq * t)
def hexlin(h, a=1.0):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in c) + (a,)

# ---------- scene ----------
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'
    s.render.fps = 60
    return s

def coll(name):
    c = bpy.data.collections.get(name)
    if not c:
        c = bpy.data.collections.new(name); bpy.context.scene.collection.children.link(c)
    return c

def link(ob, c=None):
    (c or bpy.context.scene.collection).objects.link(ob); return ob

def empty(name, parent=None, c=None):
    o = bpy.data.objects.new(name, None); link(o, c); o.parent = parent; o.rotation_mode = 'QUATERNION'; return o

def mesh_obj(name, verts, faces, mats=(), smooth_=True, parent=None, c=None, mat_idx=None):
    me = bpy.data.meshes.new(name)
    verts = np.asarray(verts, dtype=np.float32)
    if isinstance(faces, np.ndarray) and faces.ndim == 2:
        n, k = faces.shape
        me.vertices.add(len(verts)); me.vertices.foreach_set('co', verts.ravel())
        me.loops.add(n * k); me.loops.foreach_set('vertex_index', faces.astype(np.int32).ravel())
        me.polygons.add(n); me.polygons.foreach_set('loop_start', np.arange(0, n * k, k, dtype=np.int32))
        me.update(calc_edges=True); me.validate()
    else:
        me.from_pydata([tuple(v) for v in verts], [], [tuple(f) for f in faces]); me.update()
    for m in mats: me.materials.append(m)
    if smooth_: me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), dtype=bool))
    if mat_idx is not None: me.polygons.foreach_set('material_index', np.asarray(mat_idx, dtype=np.int32))
    ob = bpy.data.objects.new(name, me); link(ob, c); ob.parent = parent
    return ob

def set_attr(me, name, vals, kind='FLOAT'):
    a = me.attributes.get(name) or me.attributes.new(name, kind, 'POINT')
    key = {'FLOAT': 'value', 'FLOAT_VECTOR': 'vector', 'FLOAT_COLOR': 'color'}[kind]
    a.data.foreach_set(key, np.asarray(vals, dtype=np.float32).ravel()); return a

def mod(ob, kind, **kw):
    m = ob.modifiers.new(kind.lower(), kind)
    for k, v in kw.items(): setattr(m, k, v)
    return m

def join(obs, name=None):
    """merge evaluated copies of several objects into one mesh object (keeps materials)"""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    bm = bmesh.new(); mats = []
    for o in obs:
        ev = o.evaluated_get(dg); me = bpy.data.meshes.new_from_object(ev)
        me.transform(o.matrix_world)
        idx = []
        for m in (me.materials or [None]):
            if m not in mats: mats.append(m)
            idx.append(mats.index(m))
        for p in me.polygons: p.material_index = idx[p.material_index] if idx else 0
        bm.from_mesh(me); bpy.data.meshes.remove(me)
    out = bpy.data.meshes.new(name or obs[0].name); bm.to_mesh(out); bm.free()
    for m in mats: out.materials.append(m)
    ob = bpy.data.objects.new(out.name, out); link(ob)
    for o in obs: bpy.data.objects.remove(o, do_unlink=True)
    return ob

# ---------- materials ----------
class M:
    """tiny node-tree builder"""
    def __init__(self, name):
        self.m = bpy.data.materials.new(name); self.m.use_nodes = True
        self.t = self.m.node_tree; self.n = self.t.nodes; self.l = self.t.links
        self.n.clear(); self.out = self.n.new('ShaderNodeOutputMaterial')
    def node(self, kind, **kw):
        n = self.n.new('ShaderNode' + kind if not kind.startswith('ShaderNode') else kind)
        ins = kw.pop('ins', {})
        for k, v in kw.items(): setattr(n, k, v)
        for k, v in ins.items(): self.put(n.inputs[k], v)
        return n
    def put(self, sock, v):
        if hasattr(v, 'is_output') or isinstance(v, bpy.types.NodeSocket): self.l.new(v, sock)
        elif isinstance(v, bpy.types.Node): self.l.new(v.outputs[0], sock)
        else:
            try: sock.default_value = v
            except TypeError: sock.default_value = v[:3] if hasattr(v, '__len__') else v
    def bsdf(self, **kw):
        b = self.node('BsdfPrincipled')
        alias = dict(color='Base Color', metal='Metallic', rough='Roughness', coat='Coat Weight', coat_rough='Coat Roughness', coat_tint='Coat Tint',
                     sss='Subsurface Weight', sss_r='Subsurface Radius', sss_s='Subsurface Scale', trans='Transmission Weight', ior='IOR', alpha='Alpha',
                     emit='Emission Color', emit_s='Emission Strength', normal='Normal', aniso='Anisotropic', aniso_rot='Anisotropic Rotation', tangent='Tangent',
                     sheen='Sheen Weight', sheen_tint='Sheen Tint', sheen_rough='Sheen Roughness', spec='Specular IOR Level', spec_tint='Specular Tint', film='Thin Film Thickness', film_ior='Thin Film IOR')
        for k, v in kw.items(): self.put(b.inputs[alias[k]], v)
        self.l.new(b.outputs[0], self.out.inputs[0]); self.b = b
        return b
    def math(self, op, a, b=None, c=None, clamp=False):
        n = self.node('Math', operation=op, use_clamp=clamp); self.put(n.inputs[0], a)
        if b is not None: self.put(n.inputs[1], b)
        if c is not None: self.put(n.inputs[2], c)
        return n.outputs[0]
    def mix(self, fac, a, b, blend='MIX'):
        n = self.node('Mix', data_type='RGBA', blend_type=blend); self.put(n.inputs[0], fac); self.put(n.inputs[6], a); self.put(n.inputs[7], b); return n.outputs[2]
    def ramp(self, fac, stops, interp='LINEAR'):
        n = self.node('ValToRGB'); self.put(n.inputs[0], fac); r = n.color_ramp; r.interpolation = interp
        while len(r.elements) > 1: r.elements.remove(r.elements[-1])
        r.elements[0].position = stops[0][0]; r.elements[0].color = stops[0][1]
        for p, c in stops[1:]:
            e = r.elements.new(p); e.color = c
        return n.outputs[0]
    def attr(self, name): return self.node('Attribute', attribute_name=name)
    def noise(self, vec=None, scale=5.0, detail=4.0, rough=.5, dist=0.0):
        n = self.node('TexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail; n.inputs['Roughness'].default_value = rough; n.inputs['Distortion'].default_value = dist
        if vec is not None: self.put(n.inputs['Vector'], vec)
        return n
    def bump(self, height, strength=.2, dist=.02, normal=None):
        n = self.node('Bump'); self.put(n.inputs['Height'], height); n.inputs['Strength'].default_value = strength; n.inputs['Distance'].default_value = dist
        if normal is not None: self.put(n.inputs['Normal'], normal)
        return n.outputs[0]
    def coord(self, kind='Object'): return self.node('TexCoord').outputs[kind]

def simple(name, color, rough=.4, metal=0.0, **kw):
    m = M(name); c = hexlin(color) if isinstance(color, str) else color; m.bsdf(color=c, rough=rough, metal=metal, **kw); return m.m

def emission(name, color, strength=1.0):
    m = M(name); e = m.node('Emission'); c = hexlin(color) if isinstance(color, str) else color
    e.inputs[0].default_value = c; e.inputs[1].default_value = strength; m.l.new(e.outputs[0], m.out.inputs[0]); return m.m

def holdout(name='holdout'):
    m = M(name); h = m.node('Holdout'); m.l.new(h.outputs[0], m.out.inputs[0]); return m.m

# ---------- studio light ----------
def studio_image(path, w=1024, base=(.012, .016, .03), boxes=()):
    """equirect studio: soft boxes (azimuth deg: 0 = behind the camera, + = right; elevation, width, height deg, rgb, strength, softness)"""
    h = w // 2
    az = (np.arange(w) + .5) / w * 360 - 180; el = 90 - (np.arange(h) + .5) / h * 180
    A, E = np.meshgrid(az, el)
    img = np.zeros((h, w, 3), np.float32); img[:] = base
    g = np.clip((E + 90) / 180, 0, 1)[..., None]; img += np.array([.010, .016, .035]) * g
    for (a, e, bw, bh, col, st, so) in boxes:
        d = (A - (90 - a) + 180) % 360 - 180
        mx = 1 / (1 + np.exp((np.abs(d) - bw / 2) / so)); my = 1 / (1 + np.exp((np.abs(E - e) - bh / 2) / so))
        img += (mx * my)[..., None] * np.array(col) * st
    im = bpy.data.images.new('studio', w, h, float_buffer=True, alpha=False)
    px = np.ones((h, w, 4), np.float32); px[..., :3] = img[::-1]
    im.pixels.foreach_set(px.ravel()); im.update(); im.pack()
    return im

def world_studio(boxes, strength=1.0, rot=0.0, base=(.012, .016, .03)):
    w = bpy.data.worlds.get('W') or bpy.data.worlds.new('W'); bpy.context.scene.world = w; w.use_nodes = True
    t = w.node_tree; t.nodes.clear()
    out = t.nodes.new('ShaderNodeOutputWorld'); bg = t.nodes.new('ShaderNodeBackground'); env = t.nodes.new('ShaderNodeTexEnvironment')
    mp = t.nodes.new('ShaderNodeMapping'); tc = t.nodes.new('ShaderNodeTexCoord')
    env.image = studio_image(None, boxes=boxes, base=base); mp.name = 'rot'; mp.inputs['Rotation'].default_value[2] = rot
    t.links.new(tc.outputs['Generated'], mp.inputs[0]); t.links.new(mp.outputs[0], env.inputs[0]); t.links.new(env.outputs[0], bg.inputs[0]); t.links.new(bg.outputs[0], out.inputs[0])
    bg.name = 'bg'; bg.inputs[1].default_value = strength
    return w

def area(name, loc, target, size, power, color=(1, 1, 1), size_y=None, parent=None, spread=None):
    l = bpy.data.lights.new(name, 'AREA'); l.energy = power; l.color = color; l.size = size
    if size_y: l.shape = 'RECTANGLE'; l.size_y = size_y
    if spread: l.spread = math.radians(spread)
    o = bpy.data.objects.new(name, l); link(o); o.location = loc; o.parent = parent
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y')
    return o

def camera(loc, target, lens=50, sensor=36, fstop=None, focus=None, roll=0.0):
    c = bpy.data.cameras.new('cam'); o = bpy.data.objects.new('cam', c); link(o); bpy.context.scene.camera = o
    c.sensor_fit = 'VERTICAL'; c.sensor_height = sensor; c.lens = lens; c.clip_end = 500
    o.location = loc; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y') @ Quaternion((0, 0, 1), roll)
    if fstop: c.dof.use_dof = True; c.dof.aperture_fstop = fstop; c.dof.focus_distance = focus or (Vector(target) - Vector(loc)).length
    return o

def render_still(path, w=540, h=540, spp=48, transparent=True, look='AgX - Base Contrast', view='AgX', exposure=0.0, denoise=True):
    s = bpy.context.scene; r = s.render
    r.resolution_x = w; r.resolution_y = h; r.resolution_percentage = 100; r.film_transparent = transparent
    s.cycles.samples = spp; s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .02
    s.cycles.use_denoising = denoise; s.cycles.denoiser = 'OPENIMAGEDENOISE'; s.cycles.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; s.cycles.denoising_prefilter = 'ACCURATE'
    s.cycles.max_bounces = 8; s.cycles.glossy_bounces = 5; s.cycles.transmission_bounces = 8; s.cycles.diffuse_bounces = 3; s.cycles.transparent_max_bounces = 12
    s.cycles.caustics_reflective = False; s.cycles.caustics_refractive = False; s.cycles.blur_glossy = .5; s.cycles.sample_clamp_indirect = 6
    s.view_settings.view_transform = view
    try: s.view_settings.look = look
    except TypeError: pass
    s.view_settings.exposure = exposure
    r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.filepath = path; r.use_persistent_data = True
    bpy.ops.render.render(write_still=True)
