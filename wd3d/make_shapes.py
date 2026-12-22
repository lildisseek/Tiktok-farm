"""2D outlines for some of the carousel items -> shapes.json"""
import json, numpy as np
from shapely.geometry import Polygon, LineString, Point
from shapely import affinity
def ring(p): return [[ [round(a, 4), round(b, 4)] for a, b in list(r.coords)[:-1]] for r in [p.exterior] + list(p.interiors)]
o = {}
# heart, faceted like the Telegram "Heart Locket"
H = Polygon([(0, -1.0), (-.78, -.32), (-.98, .20), (-.90, .62), (-.55, .86), (-.18, .80), (0, .58), (.18, .80), (.55, .86), (.90, .62), (.98, .20), (.78, -.32)])
o['heart_in'] = ring(H.buffer(-.09, join_style=2)); o['heart'] = ring(H)
# karambit: blade = area between two arcs, handle = thick arc, finger ring
def arc(cx, cy, r, a0, a1, n=40): return [(cx + r * np.cos(np.radians(a)), cy + r * np.sin(np.radians(a))) for a in np.linspace(a0, a1, n)]
ts = np.linspace(0, 1, 60); angs = np.radians(72 - 142 * ts); rad = .86 - .10 * ts + .02 * np.sin(ts * np.pi); w = .205 * (1 - ts ** 1.9) * (1 - .10 * np.exp(-((ts - .06) / .05) ** 2)) + .001
out_ = [((r + q) * np.cos(a), (r + q) * np.sin(a)) for r, q, a in zip(rad, w * .92, angs)]; inn = [((r - q) * np.cos(a), (r - q) * np.sin(a)) for r, q, a in zip(rad, w * 1.05, angs)]
blade = Polygon(out_ + inn[::-1]).buffer(0)
o['blade'] = ring(blade.buffer(-.012).buffer(.012))
hl = LineString(arc(0, 0, .86, 74, 158, 30)); o['handle'] = ring(hl.buffer(.165, cap_style=1)); 
c = arc(0, 0, .86, 172, 172, 1)[0]; o['fring'] = ring(Point(c).buffer(.235, 24).difference(Point(c).buffer(.140, 24)))
g = LineString(arc(0, 0, .86, 82, 150, 30)); o['grip'] = ring(g.buffer(.105, cap_style=1)); o['rivets'] = [arc(0, 0, .86, a, a, 1)[0] for a in (92, 116, 140)]
json.dump(o, open('shapes.json', 'w')); print({k: len(v[0]) if k != 'rivets' else 3 for k, v in o.items()})
from PIL import Image, ImageDraw
im = Image.new('RGB', (900, 450), 'white'); d = ImageDraw.Draw(im); q = lambda p, ox: (ox + p[0] * 180, 225 - p[1] * 180)
d.polygon([q(p, 225) for p in o['heart'][0]], fill='gold'); d.polygon([q(p, 225) for p in o['heart_in'][0]], fill='crimson')
for k, col in (('blade', 'orchid'), ('handle', 'black'), ('fring', 'gray'), ('grip', 'orange')): d.polygon([q(p, 650) for p in o[k][0]], fill=col)
im.save('/tmp/shapes.png')
