"""blender -b --factory-startup -P render.py -- OUTDIR SCALE SPP FRAMES(a-b[:step] or a,b,c) [lo]"""
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *; import film
a = sys.argv[sys.argv.index('--') + 1:]; out, sc, spp, fr = a[0], float(a[1]), int(a[2]), a[3]; lo = len(a) > 4 and a[4] == 'lo'; os.makedirs(out, exist_ok=True); fs = []
for p in fr.split(','):
    if '-' in p: q, _, st = p.partition(':'); x, y = q.split('-'); fs += list(range(int(x), int(y) + 1, int(st or 1)))
    else: fs.append(int(p))
t0 = time.time(); F = film.Film(hi=not lo); film.setup_render(int(round(1080 * sc / 2) * 2), int(round(1920 * sc / 2) * 2), spp); print('BUILD', round(time.time() - t0, 1), flush=True)
for f in fs:
    t = time.time(); F.set(f); ts = time.time() - t; p = os.path.join(out, f'f_{f:04d}.png'); bpy.context.scene.render.filepath = p + '.part.png'; bpy.ops.render.render(write_still=True); os.replace(p + '.part.png', p); print('FRAME', f, 'set', round(ts, 1), 'total', round(time.time() - t, 1), flush=True)
