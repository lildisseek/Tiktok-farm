"""WinDrop logo as clean vector solids, measured from the original PNG (612x115, coordinates below are 3x pixels). -> logo.json
Units: 1 = 100 px of the original logo. Every letter also gets its own piece of the dark backing plate, so letters can fly separately and still lock into the full logo."""
import json, numpy as np
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
def bez(a, b, c, d, n=14): return [tuple((1 - t) ** 3 * np.array(a) + 3 * (1 - t) ** 2 * t * np.array(b) + 3 * (1 - t) * t * t * np.array(c) + t ** 3 * np.array(d)) for t in np.linspace(0, 1, n)]
def rnd(p, r_out=7, r_in=3): return p.buffer(-r_out, 12).buffer(r_out, 12).buffer(r_in, 12).buffer(-r_in, 12)
W = Polygon([(48, 52), (121, 52), (155, 190), (199, 52), (256, 52), (295, 190), (331, 52), (402, 52), (331, 292), (263, 292), (224, 168), (184, 292), (116, 292)])
I = Polygon([(410, 52), (508, 52), (508, 104), (487, 110), (487, 232), (508, 239), (508, 292), (408, 292), (408, 239), (429, 232), (429, 110), (410, 104)])
N = Polygon([(529, 52), (593, 52), (681, 171), (681, 52), (749, 52), (749, 292), (684, 292), (594, 173), (594, 292), (529, 292)])
D = Polygon([(822, 52)] + bez((925, 52), (992, 52), (1037, 100), (1037, 172)) + bez((1037, 172), (1037, 244), (992, 292), (925, 292)) + [(822, 292)], [[(888, 110)] + bez((914, 110), (949, 110), (969, 135), (969, 171)) + bez((969, 171), (969, 208), (949, 233), (914, 233)) + [(888, 233)]])
R = Polygon([(1055, 52)] + bez((1180, 52), (1228, 52), (1256, 84), (1256, 132)) + bez((1256, 132), (1256, 168), (1241, 195), (1215, 209)) + [(1264, 292), (1187, 292), (1147, 219), (1121, 219), (1121, 292), (1055, 292)], [[(1121, 109)] + bez((1158, 109), (1176, 109), (1187, 120), (1187, 136)) + bez((1187, 136), (1187, 153), (1176, 164), (1158, 164)) + [(1121, 164)]])
Pp = Polygon([(1587, 52)] + bez((1706, 52), (1756, 52), (1786, 88), (1786, 137)) + bez((1786, 137), (1786, 186), (1756, 221), (1706, 221)) + [(1653, 221), (1653, 292), (1587, 292)], [[(1653, 110)] + bez((1690, 110), (1709, 110), (1720, 121), (1720, 137)) + bez((1720, 137), (1720, 153), (1709, 164), (1690, 164)) + [(1653, 164)]])
GEM = Polygon([(1333, 47), (1513, 47), (1563, 127), (1424, 292), (1283, 127)])
T = [(1333, 47), (1423, 47), (1513, 47)]; G = [(1283, 127), (1370, 127), (1473, 127), (1563, 127)]; C = (1424, 292)
FAC = [(T[0], G[1], G[0]), (T[0], T[1], G[1]), (T[1], G[2], G[1]), (T[1], T[2], G[2]), (T[2], G[3], G[2]), (G[0], G[1], C), (G[1], G[2], C), (G[2], G[3], C)]
def u(p): return [round((p[0] / 3 - 306) / 100, 4), round((57.5 - p[1] / 3) / 100, 4)]
def rings(p): return [[u(q) for q in list(r.coords)[:-1]] for r in ([p.exterior] + list(p.interiors))]
BEV = .026  # the 3D bevel grows outwards by this much, so the finished solid has the original outline
out = dict(bev=BEV, letters=[], gem=dict(outline=rings(GEM)[0], T=[u(q) for q in T], G=[u(q) for q in G], C=u(C)))
for ch, p in zip('WINDR', (W, I, N, D, R)): out['letters'].append(dict(ch=ch, col='win' if ch in 'WIN' and len(out['letters']) < 3 else 'drp', rings=rings(rnd(p).buffer(-BEV * 300, 6)), plate=rings(Polygon(p.exterior).buffer(40, 16))[:1]))
out['letters'].append(dict(ch='O', col='gem', rings=[], plate=rings(GEM.buffer(38, 16))[:1]))
out['letters'].append(dict(ch='P', col='drp', rings=rings(rnd(Pp).buffer(-BEV * 300, 6)), plate=rings(Polygon(Pp.exterior).buffer(40, 16))[:1]))
# the handle, from the font outlines
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
f = TTFont('fonts/rubik800.ttf'); gs = f.getGlyphSet(); cm = f.getBestCmap(); upm = f['head'].unitsPerEm
def glyph(ch):
    pen = DecomposingRecordingPen(gs); gs[cm[ord(ch)]].draw(pen); loops, cur = [], []
    for op, a in pen.value:
        if op == 'moveTo': cur = [a[0]]
        elif op == 'lineTo': cur.append(a[0])
        elif op == 'qCurveTo':
            pts = [cur[-1]] + list(a); on = pts[0]
            for i in range(1, len(pts) - 1):
                c = pts[i]; e = pts[i + 1] if i == len(pts) - 2 else ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
                cur += [((1 - t) ** 2 * on[0] + 2 * (1 - t) * t * c[0] + t * t * e[0], (1 - t) ** 2 * on[1] + 2 * (1 - t) * t * c[1] + t * t * e[1]) for t in np.linspace(0, 1, 9)[1:]]; on = e
        elif op == 'curveTo': cur += bez(cur[-1], *a, n=10)[1:]
        elif op in ('closePath', 'endPath'): loops.append(cur)
    polys = [Polygon(l) for l in loops if len(l) > 2]; polys = [p.buffer(0) for p in polys]; g = None
    for p in sorted(polys, key=lambda q: -q.area): g = p if g is None else (g.difference(p) if g.contains(p.representative_point()) else g.union(p))
    return g, gs[cm[ord(ch)]].width
x = 0; hs = []
for ch in '@windrop_game':
    g, w = glyph(ch); hs.append((ch, affinity.translate(g, x, 0))); x += w + 6
s = 1 / upm; mid = x / 2; out['handle'] = []
for ch, g in hs:
    g = affinity.scale(affinity.translate(g, -mid, -260), s, s, origin=(0, 0)); pl = g.buffer(.075, 12); gg = [g] if isinstance(g, Polygon) else list(g.geoms); pp = [pl] if isinstance(pl, Polygon) else list(pl.geoms)
    r = lambda P: [[ [round(a, 4), round(b, 4)] for a, b in list(q.coords)[:-1]] for q in [P.exterior] + list(P.interiors)]
    out['handle'].append(dict(ch=ch, rings=sum([r(q) for q in gg], []), plate=sum([r(q)[:1] for q in pp], [])))
out['handle_w'] = x * s
json.dump(out, open('logo.json', 'w')); print('letters', [(l['ch'], len(l['rings'])) for l in out['letters']], 'handle width', round(x * s, 3))
from PIL import Image, ImageDraw
v = Image.new('RGB', (1836, 600), (90, 100, 120)); d = ImageDraw.Draw(v); q = lambda p: ((p[0] * 100 + 306) * 3, (57.5 - p[1] * 100) * 3)
for l in out['letters']: d.polygon([q(p) for p in l['plate'][0]], fill=(8, 9, 14))
for l in out['letters']:
    for i, r in enumerate(l['rings']): d.polygon([q(p) for p in r], fill=((255, 222, 0) if l['col'] == 'win' else (255, 255, 255)) if i == 0 else (8, 9, 14))
for t in FAC: d.polygon(t, fill=(0, 224, 255), outline=(8, 9, 14))
qq = lambda p: (918 + p[0] * 200, 480 - p[1] * 200)
for l in out['handle']:
    for r in l['plate']: d.polygon([qq(p) for p in r], fill=(8, 9, 14))
for l in out['handle']:
    for i, r in enumerate(l['rings']):
        a = sum(r[j][0] * r[(j + 1) % len(r)][1] - r[(j + 1) % len(r)][0] * r[j][1] for j in range(len(r))); d.polygon([qq(p) for p in r], fill=(255, 255, 255) if i == 0 or l['ch'] == 'i' else (8, 9, 14))
v.save('/tmp/logo_vec.png')
