"""Герой, сова, кабан, фонарь, дуб, дом по частям, лес. Размеры в метрах, камера переводит в пиксели."""
from kit import *

F = 2.5                                              # уровень пола
TR = [(0.02, -.2), (0, .5), (-.03, 1.5), (0, 2.6), (.05, 3.8), (.02, 5.0), (0, 6.1), (-.12, 7.4)]
TRR = [.60, .41, .36, .345, .33, .31, .24, .12]
BARK = dict(base="#7a5540", lo="#3f2a20", hi="#b48a63")


def trunk_x(y):
    ys = [p[1] for p in TR]
    return float(np.interp(y, ys, [p[0] for p in TR])), float(np.interp(y, ys, TRR))


def oak(c, cam, seed=7, limbs=True, crack=1.7, moss=.7, top=None):
    k = cam.k
    L = lambda p, r, s, **q: limb(c, [cam(*a) for a in p], [z * k for z in r], seed=s, **{**BARK, "crack": .8, **q})
    if limbs:
        L([(0, 4.7), (-.65, 5.7), (-1.5, 6.5), (-2.3, 7.5)], [.24, .18, .12, .06], seed + 1)
        L([(.02, 4.9), (.6, 6.0), (1.4, 6.9), (2.2, 8.0)], [.25, .17, .11, .05], seed + 2)
        L([(-.1, 4.35), (-.8, 4.75), (-1.55, 5.0), (-2.2, 5.45)], [.15, .10, .065, .03], seed + 3)
    for a in ([(-.18, .42), (-.5, .12), (-.95, -.02), (-1.5, -.12)], [(.2, .40), (.55, .1), (1.0, -.02), (1.55, -.14)], [(-.05, .3), (-.2, .02), (-.42, -.16)], [(.12, .3), (.3, .0), (.5, -.18)]):
        L(a, [.2, .13, .08, .02] if len(a) == 4 else [.18, .12, .04], seed + int(a[0][0] * 50), crack=.5)
    p, r = TR, TRR
    if top:
        p, r = [q for q in TR if q[1] <= top], [z for q, z in zip(TR, TRR) if q[1] <= top]
    return L(p, r, seed, crack=crack, moss=moss, n=34)


def _crown(seed=11):
    r = random.Random(seed)
    o = []
    for j, y in enumerate(np.arange(6.5, 9.9, .62)):                    # задняя масса
        for x in np.arange(-3.9, 4.0, .85):
            o.append((x + r.uniform(-.25, .25) + (.4 if j % 2 else 0), y + .10 * abs(x) * (y < 7) + r.uniform(-.15, .15), r.uniform(.72, .95), r.uniform(.45, .6), r.uniform(.04, .28)))
    low = lambda x: 6.05 + .55 * math.exp(-(x / .9) ** 2) + .10 * max(0, abs(x) - 2)
    for i in range(24):                                                 # передние шапки по нижнему краю
        x = -3.7 + 7.4 * (i + r.uniform(.1, .9)) / 24
        t = r.random()
        o.append((x, low(x) + .1 + 1.3 * t, r.uniform(.5, .78), r.uniform(.3, .44), .98 - .42 * t))
    o += [(-1.85, 5.42, .5, .27, .95), (-2.2, 5.62, .42, .25, .8), (-1.45, 5.24, .3, .18, .9)]
    return o


CROWN = _crown()


def crowns(c, cam, seed=3, size=.135, cols=LEAF, which=None, **k):
    crown(c, [(*cam(x, y), rx * cam.k, ry * cam.k, z) for x, y, rx, ry, z in (which or CROWN)], seed, size * cam.k, cols, **k)


# ---------- дом ----------
WOOD, BEAM, DARKW, ROOF = "#c08d58", "#a87547", "#6e4a2f", ["#7d4632", "#99583b", "#b36a45", "#8a4f3a"]


def rect(cam, x0, y0, x1, y1):
    return [cam(x0, y1), cam(x1, y1), cam(x1, y0), cam(x0, y0)]


def bolt(c, x, y, r):
    c.drawCircle(x + r * .15, y + r * .25, r * 1.15, ink("#120a06", .5, blur=r * .3))
    c.drawCircle(x, y, r, ink("#000", shader=lin((x - r, y - r), (x + r, y + r), ["#e3e7ea", "#8d979e", "#4b545b"])))
    c.drawPath(poly([(x + r * .62 * math.cos(a + .3), y + r * .62 * math.sin(a + .3)) for a in np.arange(6) * math.pi / 3]), ink("#5d676e"))
    c.drawPath(poly([(x + r * .5 * math.cos(a + .3), y + r * .5 * math.sin(a + .3) - r * .06) for a in np.arange(6) * math.pi / 3]), ink("#aeb8be"))


def base(c, cam, beams=1, braces=1, joists=1, deck=1, bolts=1):
    k = cam.k
    yb, yt = F - .36, F - .16
    if joists:
        for i, x in enumerate((-1.2, -.8, -.4, 0, .4, .8, 1.1)):
            plank(c, rect(cam, x, yt, x + .07, F - .04), BEAM, 40 + i, grain=.5, var=.05)
    if braces:
        for i, s in enumerate((-1, 1)):
            if braces == "left" and s > 0:
                continue
            x0, r0 = trunk_x(1.4)
            a, b = np.array([x0 + s * (r0 - .10), 1.36]), np.array([s * 1.03 - .03, yb + .03])
            d = (b - a) / np.linalg.norm(b - a)
            n = np.array([-d[1], d[0]]) * .062
            q = [cam(*(a + n)), cam(*(b + n)), cam(*(b - n)), cam(*(a - n))]
            plank(c, q if s > 0 else q[::-1], BEAM, 60 + i, grain=.9)
    if beams:
        plank(c, rect(cam, -1.25, yb, 1.15, yt), BEAM, 3, grain=1.1, knot=.5)
        for x in (-1.25, 1.15):
            c.drawPath(poly(rect(cam, x - (0 if x < 0 else .05), yb, x + (.05 if x < 0 else 0), yt)), ink("#3a2114", .28))
    if bolts:
        x0 = trunk_x(1.4)[0]
        for x, y, on in ((-.13, yb + .1, beams), (.15, yb + .1, beams), (x0 - .215, 1.44, braces), (x0 + .235, 1.44, braces and braces != "left"), (-.99, yb + .055, braces), (.93, yb + .055, braces and braces != "left")):
            if on:
                bolt(c, *cam(x, y), .038 * k)
    if deck:
        x0, x1 = -1.3, -1.3 + 2.5 * deck
        c.drawPath(poly(rect(cam, x0, F - .075, x1, F - .035)), ink("#1a0d07", .55))
        plank(c, rect(cam, x0, F - .045, x1, F), WOOD, 5, grain=1.2)


def shingles(c, cam, part=1.0, seed=2):
    r = random.Random(seed)
    xl, xr, y0, y1 = -.74, 1.38, F + 1.62, F + 2.62
    E = lambda t, v: cam(xl + (xr - xl) * t + (.10 * v if t < .5 else -.10 * v) * abs(1 - 2 * t), y0 + (y1 - y0) * v - .045 * math.sin(math.pi * t) * (1 - .3 * v))
    c.drawPath(poly([E(t, 0) for t in np.linspace(0, 1, 20)] + [E(t, 1) for t in np.linspace(1, 0, 20)]), ink("#3b2017"))
    rows = 8
    tot = rows * 15
    n = 0
    for j in range(rows):
        v0 = j / rows
        x = -.06 + (.5 if j % 2 else 0) / 15
        while x < 1.0:
            w = r.uniform(.055, .078)
            n += 1
            a, b = max(0, x), min(1, x + w)
            x += w
            if b - a < .012 or (part < 1 and n > part * tot * 1.02):
                continue
            dy = r.uniform(-.012, .012)
            p0, p1, p2, p3 = E(a, v0 + 1.28 / rows), E(b, v0 + 1.28 / rows), E(b, v0 + dy), E(a, v0 + dy)
            h = (p3[1] - p0[1])
            q = skia.Path()
            q.moveTo(*p0)
            q.lineTo(*p1)
            q.lineTo(p2[0], p2[1] - h * .16)
            q.quadTo(p2[0], p2[1], (p2[0] + p3[0]) / 2, p2[1] + h * .03)
            q.quadTo(p3[0], p3[1], p3[0], p3[1] - h * .16)
            q.close()
            col = mul(r.choice(ROOF), r.uniform(.86, 1.14) * (.86 + .22 * v0))
            c.save()
            c.translate(0, h * .07)
            c.drawPath(q, ink("#160806", .5))
            c.restore()
            c.drawPath(q, ink("#000", shader=lin(p0, p3, [mul(col, .62), col, mul(col, 1.16)], [0, .45, 1])))
            for _ in range(3):
                t = r.uniform(.15, .85)
                c.drawLine(p0[0] + (p1[0] - p0[0]) * t, p0[1], p0[0] + (p1[0] - p0[0]) * t + r.uniform(-2, 2), p3[1] - h * .12, ink("#2a120b", .22, 1.2))
            c.drawLine(p0[0], p0[1], p3[0], p3[1] - h * .16, ink("#1a0a06", .5, 1.4))
    if part >= 1:
        plank(c, [E(-.01, 1.05), E(1.01, 1.05), E(1.0, .955), E(0, .955)], "#8a5238", 77, grain=1)
        for i in range(26):                              # мох и опавшие листья
            t, v = r.random(), r.choice([.0, .02, .12, .25, .5, .98]) + r.uniform(0, .05)
            p = E(t, v)
            leaves(c, [(p[0], p[1], .11 * cam.k * r.uniform(.6, 1), r.random() * 6, r.choice(["#d9a13f", "#c9742f", "#7f9a3f", "#93b04a"]), r.randrange(4))])
    return E


def walls(c, cam, part=1.0, win="lit", seed=4):
    x0, x1, y0, y1 = -.5, 1.14, F, F + 1.74
    n = 10
    w = (x1 - x0) / n
    c.save()
    if part >= 1:
        c.drawPath(poly(rect(cam, x0, y0, x1, y1)), ink("#2b170d"))
    for i in range(n):
        if i >= part * n:
            break
        plank(c, rect(cam, x0 + i * w + .004, y0, x0 + (i + 1) * w - .004, y1), mix(WOOD, "#a8683c", .35), 100 + i + seed, along=1, nails=0, var=.13, knot=.35)
        for y in (y0 + .1, y1 - .22):
            for d in (.25, .75):
                p = cam(x0 + (i + d) * w, y)
                c.drawCircle(*p, max(1.4, .009 * cam.k), ink("#2b1a12", .8))
    c.restore()
    if part >= 1:
        plank(c, rect(cam, x0 - .03, y0, x0 + .045, y1), BEAM, 31, along=1)
        plank(c, rect(cam, x1 - .045, y0, x1 + .03, y1), BEAM, 32, along=1)
        plank(c, rect(cam, x0 - .03, y0 - .0, x1 + .03, y0 + .07), BEAM, 33)
        window(c, cam, .5, F + 1.0, .7, .66, win)
        roundwin(c, cam, -.17, F + 1.12, .155, win)


def window(c, cam, x, y, w, h, st="lit", box=True):
    k = cam.k
    g = rect(cam, x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    if st == "lit":
        c.drawPath(poly(g), ink("#000", shader=radg(cam(x - .05, y + .05), w * .75 * k, ["#fff0b8", "#ffcf6e", "#f08c34"], [0, .5, 1])))
    else:
        c.drawPath(poly(g), ink("#000", shader=lin(g[0], g[2], ["#31536a", "#16293a"])))
        c.drawPath(poly([cam(x - w * .4, y - h / 2), cam(x - w * .1, y + h / 2), cam(x + w * .05, y + h / 2), cam(x - w * .25, y - h / 2)]), ink("#cfe7f2", .16))
    b = .04
    for q, al in ((rect(cam, x - .016, y - h / 2, x + .016, y + h / 2), 1), (rect(cam, x - w / 2, y - .016, x + w / 2, y + .016), 0)):
        plank(c, q, BEAM, 8, along=al, grain=.4)
    for i, (q, al) in enumerate(((rect(cam, x - w / 2 - b, y - h / 2, x - w / 2 + .01, y + h / 2), 1), (rect(cam, x + w / 2 - .01, y - h / 2, x + w / 2 + b, y + h / 2), 1),
                                 (rect(cam, x - w / 2 - b * 1.5, y + h / 2 - .01, x + w / 2 + b * 1.5, y + h / 2 + b * 1.4), 0), (rect(cam, x - w / 2 - b * 1.7, y - h / 2 - b * 1.4, x + w / 2 + b * 1.7, y - h / 2 + .01), 0))):
        plank(c, q, "#8f5d38", 80 + i, along=al, grain=.7)
    if not box:
        return
    r = random.Random(6)                                # ящик с зеленью
    plank(c, rect(cam, x - w * .5, y - h / 2 - .2, x + w * .5, y - h / 2 - .07), "#94573a", 88)
    it = []
    for i in range(70):
        px, py = cam(x + r.uniform(-.5, .5) * w, y - h / 2 - .07 + r.uniform(-.04, .12) * r.random() ** .5)
        it.append((px, py, k * r.uniform(.05, .085), r.uniform(-1, 1), pal(["#2f6a37", "#5f9a42", "#a8c95a"], r.random()), r.randrange(4)))
    leaves(c, it)
    for i in range(9):
        px, py = cam(x + r.uniform(-.46, .46) * w, y - h / 2 + r.uniform(-.05, .05))
        c.drawCircle(px, py, .02 * k, ink(r.choice(["#f4e3c1", "#f2a65a", "#e86a4a"])))
        c.drawCircle(px, py, .008 * k, ink("#7a3b1e"))


def roundwin(c, cam, x, y, r, st="lit"):
    p, k = cam(x, y), cam.k
    c.drawCircle(*p, r * k * 1.26, ink("#4a2a18"))
    c.drawCircle(*p, r * k * 1.18, ink("#8f5d38"))
    c.drawCircle(*p, r * k, ink("#000", shader=radg(p, r * k, ["#fff0b8", "#ffc862", "#ee8a32"] if st == "lit" else ["#31536a", "#1d3345", "#16293a"], [0, .55, 1])))
    for a, b in (((x - r, y), (x + r, y)), ((x, y - r), (x, y + r))):
        c.drawLine(*cam(*a), *cam(*b), ink("#6b4226", 1, .026 * k))


def railing(c, cam):
    for i, x in enumerate((-1.25, -.9, -.55)):
        plank(c, rect(cam, x - .03, F, x + .03, F + .98), BEAM, 50 + i, along=1, grain=.7)
    for y, s in ((F + .62, .05), (F + .34, .06)):
        for a, b in ((-1.25, -.9), (-.9, -.55)):
            rope(c, [cam(a, y), cam((a + b) / 2, y - s), cam(b, y)], .026 * cam.k)
    plank(c, rect(cam, -1.33, F + .94, -.49, F + 1.0), WOOD, 55)


def ladder(c, cam, x=-1.0, y1=F + .02, y0=.12, sway=0.0):
    n = int((y1 - y0) / .29)
    f = lambda s, t: cam(x + s * .175 + sway * (1 - t) ** 1.5, y0 + (y1 - y0) * t)
    for s in (-1, 1):
        rope(c, [f(s, t) for t in np.linspace(1, 0, 6)], .028 * cam.k)
    for i in range(n):
        t = (i + .35) / n
        a, b = f(-1.28, t), f(1.28, t)
        h = .02 * cam.k
        plank(c, [(a[0], a[1] - h), (b[0], b[1] - h), (b[0], b[1] + h), (a[0], a[1] + h)], "#b07c4c", 200 + i, grain=.7, var=.12)
        for s in (-1, 1):
            p = f(s, t)
            c.drawCircle(*p, .026 * cam.k, ink("#8a6233"))
            c.drawCircle(p[0] - 1, p[1] - 1, .017 * cam.k, ink("#d0ab6c"))


def lantern(c, x, y, s, on=True):
    """Фонарь «летучая мышь»: x, y — точка подвеса, s — высота."""
    c.drawPath(poly(cr([(x - s * .2, y + s * .42), (x - s * .15, y + s * .08), (x, y), (x + s * .15, y + s * .08), (x + s * .2, y + s * .42)], 8), False), ink("#3a4147", 1, s * .035))
    g = blob([(x - s * .15, y + s * .42), (x - s * .21, y + s * .6), (x - s * .14, y + s * .8), (x + s * .14, y + s * .8), (x + s * .21, y + s * .6), (x + s * .15, y + s * .42)])
    c.drawPath(g, ink("#000", shader=radg((x, y + s * .62), s * .24, ["#fffbe0", "#ffd36b", "#f59a35"] if on else ["#8fa3ad", "#5d727d", "#3f525d"], [0, .5, 1])))
    if on:
        c.drawPath(blob([(x, y + s * .47), (x + s * .055, y + s * .63), (x, y + s * .72), (x - s * .055, y + s * .63)]), ink("#ffffff"))
    for a, b, w in ((.36, .43, .17), (.79, .9, .22)):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - s * w, y + s * a, x + s * w, y + s * b), s * .03, s * .03), ink("#000", shader=lin((x - s * w, 0), (x + s * w, 0), ["#7f8b93", "#c5ced4", "#4a555d"])))
    c.drawPath(poly([(x - s * .1, y + s * .36), (x - s * .06, y + s * .28), (x + s * .06, y + s * .28), (x + s * .1, y + s * .36)]), ink("#59656d"))
    for d in (-1, 1):
        c.drawLine(x + d * s * .19, y + s * .42, x + d * s * .19, y + s * .8, ink("#4a555d", 1, s * .022))


# ---------- герой ----------
COL = dict(hat="#e2553a", hat2="#f07c55", skin="#f4c7a0", skin2="#dd9f78", hair="#5f3822", coat="#eab043", coat2="#c4832a", leg="#3d5069", leg2="#2c3a4e", boot="#6b4029", boot2="#472818", scarf="#3f9a94", scarf2="#2c726f", pack="#7d6a45", pack2="#5b4b30")


def cap(c, a, b, ra, rb, col, col2=None, lit=(-.6, -.8)):
    a, b = np.array(a, float), np.array(b, float)
    d = b - a
    L = max(1e-6, np.linalg.norm(d))
    n = np.array([-d[1], d[0]]) / L
    p = skia.Path()
    p.addPath(poly([a + n * ra, b + n * rb, b - n * rb, a - n * ra]))
    p.addCircle(float(a[0]), float(a[1]), ra)
    p.addCircle(float(b[0]), float(b[1]), rb)
    p.setFillType(skia.PathFillType.kWinding)
    m, w = (a + b) / 2, max(ra, rb)
    if n @ np.array(lit) < 0:
        n = -n
    sh = lin(m + n * w, m - n * w, [mul(col, 1.10), col, col2 or mul(col, .7)], [0, .45, 1])
    for q in (poly([a + n * ra, b + n * rb, b - n * rb, a - n * ra]), None):
        if q is not None:
            c.drawPath(q, ink("#000", shader=sh))
    c.drawCircle(float(a[0]), float(a[1]), ra, ink("#000", shader=sh))
    c.drawCircle(float(b[0]), float(b[1]), rb, ink("#000", shader=sh))
    return p


def tube(c, pts, rad, col, col2, lit=(-.55, -.83), sh=.5):
    """Рука или нога из нескольких звеньев: общий контур, мягкая тень с одной стороны, блик с другой."""
    pts = [np.array(p, float) for p in pts]
    p = skia.Path()
    for i, (a, r) in enumerate(zip(pts, rad)):
        q = skia.Path()
        q.addCircle(float(a[0]), float(a[1]), r)
        p = skia.Op(p, q, skia.PathOp.kUnion_PathOp) if i else q
        if i:
            b, rb = pts[i - 1], rad[i - 1]
            d = a - b
            n = np.array([-d[1], d[0]]) / max(1e-6, np.linalg.norm(d))
            p = skia.Op(p, poly([b + n * rb, a + n * r, a - n * r, b - n * rb]), skia.PathOp.kUnion_PathOp)
    w = max(rad)
    c.drawPath(p, ink(col))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    o = np.array(lit) * w
    line = poly(cr(pts, 8), False)
    c.save()
    c.translate(float(-o[0] * .95), float(-o[1] * .95))
    c.drawPath(line, ink(col2, sh + .35, w * 1.15, blur=w * .34))
    c.restore()
    c.save()
    c.translate(float(o[0] * .62), float(o[1] * .62))
    c.drawPath(line, ink(mul(col, 1.18), .75, w * .5, blur=w * .26))
    c.restore()
    c.restore()
    return p


def ik(a, b, l1, l2, side):
    a, b = np.array(a, float), np.array(b, float)
    d = b - a
    L = np.linalg.norm(d)
    if L > (l1 + l2) * .999:
        b = a + d / L * (l1 + l2) * .999
        L = (l1 + l2) * .999
    L = max(L, abs(l1 - l2) + 1e-3)
    x = (l1 * l1 - l2 * l2 + L * L) / (2 * L)
    h = math.sqrt(max(0, l1 * l1 - x * x))
    u = (b - a) / max(1e-6, np.linalg.norm(b - a))
    return a + u * x + np.array([-u[1], u[0]]) * h * side, b


def head(c, T, k, mood="calm", back=False, look=0.0):
    """Голова в местных координатах: центр (0, 0), лицом вправо, размер ~0,33 м."""
    H_ = COL
    q = lambda pts: blob([T(x, y) for x, y in pts])
    if back:
        for s in (-1, 1):
            c.drawCircle(*T(s * .135, -.055), .03 * k, ink(H_["skin2"]))
        c.drawPath(q([(-.13, .0), (-.115, -.09), (-.05, -.125), (0, -.115), (.05, -.125), (.115, -.09), (.13, .0), (.1, .06), (-.1, .06)]), ink("#000", shader=lin(T(-.1, 0), T(.1, -.1), [mul(H_["hair"], 1.25), H_["hair"]])))
    else:
        c.drawPath(q([(-.13, .02), (-.125, -.08), (-.05, -.155), (.05, -.165), (.125, -.12), (.15, -.03), (.145, .07), (.0, .12), (-.12, .1)]), ink("#000", shader=lin(T(.12, .1), T(-.14, -.14), [mul(H_["skin"], 1.04), H_["skin"], H_["skin2"]], [0, .55, 1])))
        c.drawPath(q([(-.15, .06), (-.155, -.03), (-.12, -.10), (-.075, -.07), (-.085, .0), (-.05, .06), (-.09, .1)]), ink(H_["hair"]))     # волосы на виске
        c.drawPath(q([(-.075, .0), (-.08, -.05), (-.05, -.075), (-.022, -.05), (-.02, .005), (-.05, .018)]), ink("#000", shader=lin(T(-.03, .02), T(-.07, -.07), [mul(H_["skin"], 1.02), H_["skin2"]])))
        c.drawPath(poly(cr([T(-.062, -.005), T(-.04, -.008), T(-.042, -.04), T(-.055, -.048)], 5), False), ink(mul(H_["skin2"], .82), .8, .008 * k))
        c.drawCircle(*T(.015, -.075), .034 * k, ink("#ef7f64", .38, blur=.012 * k))
        c.drawCircle(*T(.128, -.07), .026 * k, ink("#ef7f64", .32, blur=.012 * k))
        ey = -.012
        for x, w in ((.04, 1), (.117, .82)):
            if mood in ("sleep", "smile2"):
                c.drawPath(poly(cr([T(x - .026 * w, ey), T(x, ey - .014), T(x + .026 * w, ey)], 6), False), ink("#3a2218", 1, .011 * k))
            else:
                r = .019 if mood != "wow" else .025
                c.drawOval(skia.Rect.MakeLTRB(T(x, 0)[0] - r * w * k, T(0, ey)[1] - r * 1.5 * k, T(x, 0)[0] + r * w * k, T(0, ey)[1] + r * 1.5 * k), ink("#2b1a14"))
                h = T(x + .005 + look, ey + .012)
                c.drawCircle(*h, .0066 * k, ink("#ffffff"))
        c.drawPath(poly(cr([T(.088, -.03), T(.104, -.052), T(.085, -.058)], 5), False), ink(mul(H_["skin2"], .86), .95, .011 * k))
        m = {"smile": [(.045, -.095), (.075, -.112), (.108, -.098)], "smile2": [(.045, -.092), (.075, -.112), (.108, -.095)], "calm": [(.055, -.1), (.078, -.105), (.1, -.1)],
             "sleep": [(.058, -.1), (.078, -.108), (.097, -.1)], "focus": [(.058, -.106), (.078, -.101), (.1, -.106)], "wow": None}[mood]
        if m:
            c.drawPath(poly(cr([T(*p) for p in m], 6), False), ink("#8a3f2c", 1, .011 * k))
        else:
            c.drawOval(skia.Rect.MakeLTRB(T(.062, 0)[0], T(0, -.088)[1], T(.095, 0)[0], T(0, -.125)[1]), ink("#6b2a20"))
    # шапка
    if back:
        T0 = T
        T = lambda a, b: T0(a, b - .065)
        q = lambda pts: blob([T(x, y) for x, y in pts])
    hat = [(-.165, .055), (-.16, .16), (-.09, .245), (.01, .27), (.105, .235), (.16, .15), (.165, .06), (0, .085)]
    c.drawPath(q(hat), ink("#000", shader=lin(T(.12, .28), T(-.16, .02), [mul(H_["hat"], 1.18), H_["hat"], mul(H_["hat"], .66)], [0, .5, 1])))
    c.save()
    c.clipPath(q(hat), skia.ClipOp.kIntersect, True)
    for x in np.linspace(-.13, .14, 7):
        c.drawPath(poly(cr([T(x * 1.12, .05), T(x * 1.05, .16), T(x * .45, .27)], 6), False), ink(mul(H_["hat"], .6), .5, .008 * k))
    c.restore()
    fold = [(-.172, .035), (-.175, .085), (-.09, .115), (0, .122), (.09, .115), (.172, .088), (.17, .038), (.085, .058), (0, .062), (-.09, .056)]
    c.drawPath(q(fold), ink("#000", shader=lin(T(.1, .13), T(-.1, .02), [mul(H_["hat2"], 1.1), H_["hat2"], mul(H_["hat2"], .72)], [0, .5, 1])))
    for x in np.linspace(-.155, .155, 13):
        y = .078 + .027 * (1 - (x / .165) ** 2)
        c.drawLine(*T(x, y - .034 + .004), *T(x, y + .022), ink(mul(H_["hat"], .72), .7, .009 * k))
    if not back:
        c.drawPath(q([(-.03, .06), (.0, .026), (.03, .058)]), ink(H_["hair"]))
        c.drawPath(q([(.012, .06), (.05, .034), (.07, .058)]), ink(mul(H_["hair"], 1.18)))
        by = .045 + (.018 if mood == "wow" else 0)
        tilt = {"focus": .005, "wow": -.012, "sleep": -.004}.get(mood, -.007)
        for x, s in ((.04, 1), (.117, -1)):
            c.drawPath(poly(cr([T(x - .026, by - tilt * s * -1), T(x, by + .008), T(x + .026, by + tilt * s * -1)], 5), False), ink(mul(H_["hair"], .8), 1, .011 * k))


def man(c, x, y, k, pose, f=1):
    """Герой: x, y — точка опоры в пикселях, k — пикселей в метре, pose — суставы в метрах, f — куда смотрит."""
    P = dict(hip=(0, .61), chest=(.0, 1.03), head=(.02, 1.26), tilt=0, hl=(-.12, .62), hr=(.16, .62), fl=(-.09, 0), fr=(.09, 0), mood="calm", back=False, pack=True, kl=1, kr=1, el=-1, er=-1, look=0, coat=True)
    P.update(pose)
    K = COL
    T = lambda a, b: (x + f * a * k, y - b * k)
    hip, ch = np.array(P["hip"], float), np.array(P["chest"], float)
    ax = (ch - hip) / np.linalg.norm(ch - hip)
    nx = np.array([ax[1], -ax[0]])
    B = lambda a, b: T(*(hip + ax * b + nx * a))          # координаты вдоль туловища

    def leg(foot, off, side, col, col2):
        kn, ft = ik(hip + nx * off, np.array(foot) + np.array([0, .07]), .275, .265, side)
        tube(c, [T(*(hip + nx * off)), T(*kn), T(*ft)], [.096 * k, .078 * k, .064 * k], col, col2)
        d = 1
        b = [(-.075, .115), (-.085, .0), (.0, -.012), (.11 * d, -.012), (.135 * d, .035), (.07 * d, .075), (.055, .125)]
        o = np.array(foot, float)
        if P["back"]:
            b = [(-.07, .13), (-.075, .0), (0, -.012), (.075, .0), (.07, .13)]
        c.drawPath(blob([T(o[0] + a, o[1] + e) for a, e in b]), ink("#000", shader=lin(T(o[0] + .1, o[1] + .12), T(o[0] - .08, o[1]), [mul(K["boot"], 1.15), K["boot"], K["boot2"]])))
        c.drawPath(poly(cr([T(o[0] - .085, o[1] + .004), T(o[0] + .02, o[1] - .008), T(o[0] + (.125 if not P["back"] else .075), o[1] + .008)], 6), False), ink("#2a1710", 1, .018 * k))

    def arm(hand, off, side, far):
        s = hip + ax * .395 + nx * off
        e, h = ik(s, hand, .235, .23, side)
        col, col2 = (mul(K["coat"], .8), mul(K["coat2"], .8)) if far else (K["coat"], K["coat2"])
        if not far:
            c.save()
            c.clipPath(body, skia.ClipOp.kIntersect, True)
            c.drawPath(poly([T(*s), T(*e), T(*h)], False), ink("#4a2608", .34, .17 * k, blur=.03 * k))
            c.restore()
        d = (h - e) / max(1e-6, np.linalg.norm(h - e))
        nn = np.array([-d[1], d[0]])
        sk = K["skin"] if not far else K["skin2"]
        cap(c, T(*(h - d * .02 + nn * .02)), T(*(h + d * .012 + nn * .062)), .02 * k, .017 * k, sk, K["skin2"])
        cap(c, T(*(h - d * .02)), T(*(h + d * .022)), .05 * k, .044 * k, sk, K["skin2"])
        w = e + d * .185
        tube(c, [T(*s), T(*e), T(*w)], [.077 * k, .066 * k, .058 * k], col, col2)
        cf = [T(*(w + nn * .062)), T(*(w + d * .035 + nn * .062)), T(*(w + d * .035 - nn * .062)), T(*(w - nn * .062))]
        c.drawPath(poly(cf), ink("#000", 1, .012 * k, shader=lin(cf[0], cf[3], [col2, mul(col2, .72)])))
        c.drawPath(poly(cf), ink("#000", shader=lin(cf[0], cf[3], [col2, mul(col2, .72)])))

    body = blob([B(-.17, .43), (B(-.185, .3)), B(-.205, .08), B(-.21, -.10), B(0, -.13), B(.21, -.10), B(.205, .08), B(.185, .3), B(.165, .43), B(.07, .49), B(-.07, .49)])
    near = (P["hr"], .05, P["er"]), (P["hl"], -.03, P["el"])
    if P["back"]:
        leg(P["fl"], -.085, -P["kl"] * .2 or .2, K["leg"], K["leg2"])
        leg(P["fr"], .085, P["kr"] * .2 or .2, K["leg"], K["leg2"])
    else:
        leg(P["fl"], -.03, P["kl"], K["leg2"], mul(K["leg2"], .75))
        if P["pack"]:
            c.drawPath(blob([B(-.14, .42), B(-.30, .41), B(-.365, .28), B(-.36, .04), B(-.28, -.03), B(-.14, 0)]), ink("#000", shader=lin(B(-.36, .4), B(-.2, 0), [mul(K["pack"], 1.12), K["pack"], K["pack2"]])))
            c.drawPath(blob([B(-.17, .47), B(-.36, .47), B(-.385, .425), B(-.36, .38), B(-.17, .385)]), ink("#000", shader=lin(B(-.3, .48), B(-.3, .38), ["#c25b45", "#8d3a2b"])))
            c.drawPath(poly([B(-.33, .16), B(-.2, .16)], False), ink(K["pack2"], 1, .016 * k))
            c.drawPath(blob([B(-.345, .19), B(-.22, .19), B(-.22, .06), B(-.335, .05)]), ink(mul(K["pack"], .92)))
        arm(P["hl"], .10, P["el"], True)
        leg(P["fr"], .05, P["kr"], K["leg"], K["leg2"])
    # капюшон и куртка
    c.drawPath(blob([B(-.17, .37), B(-.2, .47), B(-.1, .55), B(.1, .55), B(.17, .46), B(.12, .38)]), ink(K["coat2"]))
    c.drawPath(body, ink("#000", shader=lin(B(.2, .5) if not P["back"] else B(-.2, .5), B(-.2, -.1) if not P["back"] else B(.2, -.1), [mul(K["coat"], 1.10), K["coat"], K["coat2"]], [0, .5, 1])))
    c.save()
    c.clipPath(body, skia.ClipOp.kIntersect, True)
    c.drawPath(poly(cr([B(-.22, -.055), B(0, -.085), B(.22, -.055)], 8), False), ink(K["coat2"], .9, .06 * k, cap="b"))
    if not P["back"]:
        c.drawPath(poly(cr([B(.075, .5), B(.10, .2), B(.085, -.12)], 8), False), ink(mul(K["coat2"], .8), .9, .012 * k))
        c.drawPath(poly(cr([B(-.08, .1), B(-.02, .085), B(.045, .1)], 6), False), ink(mul(K["coat2"], .8), .8, .014 * k))
        c.drawPath(poly(cr([B(.13, .1), B(.17, .088), B(.21, .1)], 6), False), ink(mul(K["coat2"], .8), .8, .014 * k))
    for a, b0, b1 in ((-.13, .02, .13), (-.05, -.02, .06), (.15, .18, .28)):
        c.drawPath(poly(cr([B(a, b0), B(a + .02, (b0 + b1) / 2), B(a + .008, b1)], 5), False), ink(K["coat2"], .55, .012 * k))
    c.restore()
    if P["back"] and P["pack"]:
        c.drawPath(blob([B(-.145, .40), B(-.15, .05), B(-.09, .0), B(.09, .0), B(.15, .05), B(.145, .40), B(0, .43)]), ink("#000", shader=lin(B(-.15, .4), B(.15, 0), [mul(K["pack"], 1.15), K["pack"], K["pack2"]])))
        c.drawPath(blob([B(-.1, .2), B(-.1, .05), B(.1, .05), B(.1, .2)]), ink(mul(K["pack"], .85)))
        c.drawPath(blob([B(-.19, .475), B(-.195, .4), B(0, .385), B(.195, .4), B(.19, .475), B(0, .49)]), ink("#000", shader=lin(B(0, .49), B(0, .38), ["#cc6550", "#8d3a2b"])))
        for a in (-.1, .1):
            c.drawLine(*B(a, .49), *B(a, .33), ink(K["pack2"], 1, .02 * k))
    # шарф
    c.drawPath(blob([B(-.125, .455), B(-.13, .52), B(0, .555), B(.13, .52), B(.135, .455), B(0, .425)]), ink("#000", shader=lin(B(.1, .55), B(-.1, .43), [mul(K["scarf"], 1.15), K["scarf"], K["scarf2"]])))
    if not P["back"]:
        c.drawPath(blob([B(-.09, .46), B(-.02, .455), B(-.035, .29), B(-.105, .30)]), ink("#000", shader=lin(B(-.02, .4), B(-.1, .3), [K["scarf"], K["scarf2"]])))
    hx, hy = P["head"]
    a = math.radians(P["tilt"])
    HT = lambda p, q_: T(hx + p * math.cos(a) - q_ * math.sin(a), hy + p * math.sin(a) + q_ * math.cos(a))
    head(c, HT, k, P["mood"], P["back"], P["look"])
    if P["back"]:
        arm(P["hl"], -.155, -1, False)
        arm(P["hr"], .155, 1, False)
    else:
        arm(P["hr"], -.03, P["er"], False)


# ---------- звери ----------
def owl(c, x, y, s, look=(0, 0), lid=.42, f=1, col=("#8d6a4b", "#5c412c", "#e2cba4"), sleep=False):
    """Сова: x, y — лапы, s — рост."""
    T = lambda a, b: (x + f * a * s, y - b * s)
    q = lambda p: blob([T(*z) for z in p])
    c.drawPath(q([(-.05, .02), (-.16, -.16), (-.06, -.2), (.04, .02)]), ink(col[1]))
    b = q([(-.27, .1), (-.32, .4), (-.29, .72), (-.33, .97), (-.16, .92), (0, .95), (.16, .92), (.33, .97), (.29, .72), (.32, .4), (.27, .1), (0, .0)])
    c.drawPath(b, ink("#000", shader=lin(T(-.3, .9), T(.3, .05), [mul(col[0], 1.2), col[0], col[1]], [0, .45, 1])))
    c.save()
    c.clipPath(b, skia.ClipOp.kIntersect, True)
    c.drawPath(q([(-.19, .02), (-.21, .3), (-.13, .5), (0, .54), (.13, .5), (.21, .3), (.19, .02)]), ink(col[2]))
    for j in range(5):
        for i in range(-3, 4):
            p = T((i + .5 * (j % 2)) * .075, .1 + j * .09)
            c.drawPath(poly(cr([(p[0] - s * .025, p[1] - s * .012), (p[0], p[1] + s * .016), (p[0] + s * .025, p[1] - s * .012)], 4), False), ink(col[0], .85, s * .014))
    c.restore()
    for d in (-1, 1):
        w = [(d * .25, .56), (d * .345, .42), (d * .33, .18), (d * .22, .04), (d * .17, .22), (d * .19, .45)]
        c.drawPath(q(w), ink("#000", shader=lin(T(d * .2, .55), T(d * .3, .05), [col[0], col[1]])))
        for j in range(3):
            c.drawPath(poly(cr([T(d * .2, .34 - j * .09), T(d * .26, .28 - j * .09), T(d * .32, .33 - j * .09)], 4), False), ink(mul(col[1], .7), .7, s * .012))
    for d in (-1, 1):
        e = T(d * .135, .69)
        c.drawCircle(*e, s * .165, ink(mul(col[2], 1.03)))
        for a in np.linspace(0, 6.28, 14):
            c.drawLine(e[0] + math.cos(a) * s * .115, e[1] + math.sin(a) * s * .115, e[0] + math.cos(a) * s * .155, e[1] + math.sin(a) * s * .155, ink(col[0], .5, s * .012))
        if sleep:
            c.drawPath(poly(cr([(e[0] - s * .09, e[1]), (e[0], e[1] + s * .05), (e[0] + s * .09, e[1])], 6), False), ink("#3a2418", 1, s * .026))
            continue
        c.drawCircle(*e, s * .108, ink("#f2a93b"))
        c.drawCircle(e[0] + look[0] * s * .035, e[1] - look[1] * s * .035, s * .07, ink("#1c120d"))
        c.drawCircle(e[0] + look[0] * s * .035 - s * .024, e[1] - look[1] * s * .035 - s * .026, s * .021, ink("#ffffff"))
        if lid:
            c.save()
            z = skia.Path()
            z.addCircle(*e, s * .114)
            c.clipPath(z, skia.ClipOp.kIntersect, True)
            c.save()
            c.translate(*e)
            c.rotate(d * f * 9)
            c.drawRect(skia.Rect.MakeLTRB(-s * .2, -s * .2, s * .2, -s * .114 + s * .228 * lid), ink(mul(col[0], .92)))
            c.drawLine(-s * .2, -s * .114 + s * .228 * lid, s * .2, -s * .114 + s * .228 * lid, ink(col[1], 1, s * .018))
            c.restore()
            c.restore()
    c.drawPath(q([(-.045, .66), (0, .68), (.045, .66), (0, .555)]), ink("#e08a2e"))
    for d in (-.1, .1):
        for t in (-.035, 0, .035):
            c.drawLine(*T(d, .03), *T(d + t, -.035), ink("#d98a35", 1, s * .028))


def boar(c, x, y, s, f=1, up=0.0, col="#5a463c", eye="#ffd27a"):
    """Кабан: x, y — под серединой туловища, s — длина; up — как высоко задрал морду."""
    T = lambda a, b: (x + f * a * s, y - b * s)
    q = lambda p: blob([T(*z) for z in p])
    d2 = mul(col, .55)
    for a, k_ in ((-.27, .8), (.16, .8), (-.33, 1), (.23, 1)):
        cl = d2 if k_ < 1 else mul(col, .78)
        cap(c, T(a, .26), T(a + .01, .05), .055 * s, .032 * s, cl)
        c.drawPath(poly([T(a - .035, .055), T(a + .045, .055), T(a + .055, 0), T(a - .035, 0)]), ink("#241713"))
    c.drawPath(poly(cr([T(-.47, .42), T(-.54, .36), T(-.53, .27)], 6), False), ink(col, 1, .018 * s))
    c.drawPath(q([(-.47, .35), (-.42, .5), (-.22, .57), (.02, .62), (.2, .56), (.3, .4), (.24, .22), (0, .17), (-.3, .18), (-.45, .24)]), ink("#000", shader=lin(T(-.1, .62), T(0, .15), [mul(col, 1.25), col, d2], [0, .4, 1])))
    r = random.Random(3)
    for i in range(46):
        t = i / 45
        p = np.array([-.42 + .66 * t, .47 + .16 * math.sin(math.pi * min(1, t * 1.06)) ** .8])
        c.drawLine(*T(*p), *T(p[0] - .03 - r.uniform(0, .02), p[1] + r.uniform(.03, .062)), ink(mul(col, r.uniform(.5, .9)), 1, .012 * s))
    a = up * .75
    R = lambda u, v: T(.24 + u * math.cos(a) - v * math.sin(a), .40 + u * math.sin(a) + v * math.cos(a))
    h = lambda p: blob([R(*z) for z in p])
    c.drawPath(h([(-.1, .14), (.06, .15), (.19, .06), (.32, .0), (.325, -.075), (.2, -.105), (.05, -.15), (-.1, -.13)]), ink("#000", shader=lin(R(0, .15), R(.05, -.15), [mul(col, 1.2), col, d2], [0, .45, 1])))
    c.drawPath(h([(.295, .02), (.345, .0), (.345, -.075), (.3, -.09), (.285, -.03)]), ink("#b98274"))
    for v in (-.018, -.052):
        c.drawCircle(*R(.33, v), .010 * s, ink("#4a2a24"))
    c.drawPath(h([(.2, -.06), (.235, -.02), (.25, .02), (.225, -.055)]), ink("#f3e8cf"))
    c.drawPath(h([(-.03, .12), (-.055, .235), (.02, .22), (.055, .13)]), ink(mul(col, .7)))
    c.drawPath(h([(-.01, .13), (-.03, .2), (.015, .195), (.035, .135)]), ink("#8d6257"))
    c.drawCircle(*R(.125, .045), .019 * s, ink("#140c09"))
    c.drawCircle(*R(.13, .051), .0075 * s, ink(eye))


# ---------- лес ----------
def forest(seed, n, gy, w=(26, 60), cols=("#0d2430", "#123240"), foliage=None, top=-60, x0=-60, x1=W + 60, twigs=True, avoid=None):
    """Слой дальних стволов."""
    r = random.Random(seed)
    l = Layer()
    c = l.c
    xs = [x0 + (x1 - x0) * (i + r.uniform(.15, .85)) / n for i in range(n)]
    for x in xs:
        if avoid and avoid[0] < x < avoid[1]:
            continue
        ww = r.uniform(*w)
        lean = r.uniform(-.05, .05) * gy
        ax = [(x, gy + 30), (x + lean * .2, gy * .66), (x + lean * .6, gy * .33), (x + lean, top)]
        P = cr(ax, 10)
        t = np.linspace(0, 1, len(P))
        rr = ww * (.62 - .3 * t + .5 * np.exp(-t * 14))
        L_ = np.stack([P[:, 0] - rr, P[:, 1]], 1)
        R_ = np.stack([P[:, 0] + rr, P[:, 1]], 1)
        c.drawPath(poly(np.concatenate([L_, R_[::-1]])), ink("#000", shader=lin((x - ww * .6, 0), (x + ww * .6, 0), [cols[1], cols[0], mul(cols[0], .8)], [0, .45, 1])))
        for _ in range(int(ww / 7)):
            u, s0 = r.uniform(-.7, .7), r.uniform(.05, .8)
            i0 = int(s0 * len(P))
            seg = P[i0:i0 + r.randint(3, 9)] + np.array([u * ww * .5, 0])
            if len(seg) > 2:
                c.drawPath(poly(seg, False), ink(mul(cols[0], .72), .6, ww * .035))
        if twigs:
            for _ in range(r.randint(1, 3)):
                s0 = r.uniform(.45, .85)
                p = P[int(s0 * len(P))]
                d = r.choice([-1, 1])
                q = r.uniform(1.6, 3.4) * ww
                c.drawPath(poly(cr([p, (p[0] + d * q * .5, p[1] - q * .25), (p[0] + d * q, p[1] - q * .75)], 8), False), ink(cols[0], 1, ww * .2))
    if foliage:
        cr_, cy, ry, size, fc = foliage
        crown(c, [(r.uniform(x0, x1), cy + r.uniform(-ry, ry), r.uniform(.12, .24) * W, r.uniform(.05, .1) * W, r.random()) for _ in range(cr_)], seed, size, fc, dens=.8)
    return l


def ground(c, y0, amp, cols, seed=1, h=None, bumps=2.2):
    r = random.Random(seed)
    ph = [r.random() * 6 for _ in range(3)]
    f = lambda x: y0 + amp * (math.sin(x / W * bumps * 3.14 + ph[0]) + .4 * math.sin(x / W * bumps * 8 + ph[1]) + .15 * math.sin(x / W * 40 + ph[2]))
    c.drawPath(poly([(x, f(x)) for x in range(-20, W + 40, 12)] + [(W + 40, H + 40), (-20, H + 40)]), ink("#000", shader=lin((0, y0 - amp), (0, h or H), cols)))
    return f
