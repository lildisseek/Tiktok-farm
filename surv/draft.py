"""Чертёж и макет: синяя бумага, белые линии, изометрия по деталям."""
from props import *

INK, HOT = "#dcebff", "#ffd36b"


def paper(seed=2, grid=True, cols=("#1c4f8c", "#123a6e", "#0c2a52")):
    f = Frame()
    l = Layer()
    c = l.c
    c.drawRect(skia.Rect.MakeWH(W, H), ink("#000", shader=radg((W * .42, H * .36), 1350, list(cols), [0, .55, 1])))
    if grid:
        for s, a, w in ((40, .07, 1), (200, .15, 1.4)):
            for x in range(20, W, s):
                c.drawLine(x, 0, x, H, ink(INK, a, w))
            for y in range(20, H, s):
                c.drawLine(0, y, W, y, ink(INK, a, w))
    f.put(l)
    n = noise(W, H, 260, seed, 5) - .5
    m = noise(W, H, 9, seed + 1, 2) - .5
    f.o = f.o * (1 + .20 * n + .10 * m)[..., None]
    for x, y, v in ((W / 2, None, .05), (None, H / 3, .05), (None, 2 * H / 3, .05)):    # сгибы листа
        g = np.zeros((H, W), np.float32)
        if x:
            d = np.arange(W) - x
            g += (np.exp(-(d / 9) ** 2) - .8 * np.exp(-((d - 12) / 12) ** 2))[None, :]
        else:
            d = np.arange(H) - y
            g += (np.exp(-(d / 9) ** 2) - .8 * np.exp(-((d - 12) / 12) ** 2))[:, None]
        f.o = np.clip(f.o + g[..., None] * v, 0, 1)
    return f


def L_(c, pts, w=3, a=.95, col=INK, dash=None, wob=1.0, seed=1, close=False):
    """Линия от руки: лёгкая дрожь и двойной проход."""
    if close and len(pts) <= 6:
        P = [np.array(p, float) for p in pts]
        for i in range(len(P)):
            u, v = P[i], P[(i + 1) % len(P)]
            t = (v - u) / max(1e-6, np.linalg.norm(v - u)) * min(5, 1.4 * w)
            L_(c, [u - t, v + t], w, a, col, dash, wob, seed + i)
        return
    p = poly(pts, close)
    if not wob:
        c.drawPath(p, ink(col, a, w, dash=dash))
        return
    c.drawPath(p, ink(col, a, w, wob=(34, wob, seed), dash=dash))
    if not dash:
        c.drawPath(p, ink(col, a * .35, w * .7, wob=(26, wob * 2.1, seed + 9)))


def dim(c, a, b, s, off=0, f=None, col=INK, side=0, size=40, tick=16, ta=None):
    """Размерная линия a→b со стрелками и подписью s."""
    a, b = np.array(a, float), np.array(b, float)
    d = (b - a) / np.linalg.norm(b - a)
    n = np.array([-d[1], d[0]])
    if off:
        for p in (a, b):
            q = p + n * off * 1.12
            c.drawLine(*map(float, p + n * np.sign(off) * 6), *map(float, q), ink(col, .5, 1.6))
        a, b = a + n * off, b + n * off
    c.drawPath(poly([a, b], False), ink(col, .95, 2.6))
    for p, s_ in ((a, 1), (b, -1)):
        c.drawPath(poly([p, p + d * s_ * tick + n * tick * .32, p + d * s_ * tick - n * tick * .32]), ink(col))
    m = (a + b) / 2
    f = f or font("BalsamiqSans-Bold", size)
    w = f.measureText(s)
    if ta is not None:
        text(c, s, m[0] + ta[0], m[1] + ta[1], f, col, al=ta[2] if len(ta) > 2 else "c")
        return
    c.save()
    c.translate(*map(float, m))
    ang = math.degrees(math.atan2(d[1], d[0]))
    if ang > 89:
        ang -= 180
    elif ang < -91:
        ang += 180
    c.rotate(ang)
    text(c, s, 0, -14 if side >= 0 else 14 + size * .72, f, col)
    c.restore()


def pencil(c, x, y, s, a):
    c.save()
    c.translate(x, y)
    c.rotate(a)
    c.drawRect(skia.Rect.MakeLTRB(8, 10, s + 20, 46), ink("#04101f", .45, blur=12))
    for y0, y1, col in ((-17, -6, "#f7c64b"), (-6, 7, "#eda92f"), (7, 17, "#c9821d")):
        c.drawRect(skia.Rect.MakeLTRB(60, y0, s, y1), ink(col))
    c.drawPath(poly([(60, -17), (60, 17), (0, 0)]), ink("#f0cfa0"))
    c.drawPath(poly([(20, -5.7), (20, 5.7), (0, 0)]), ink("#26303a"))
    c.drawRect(skia.Rect.MakeLTRB(s, -17, s + 34, 17), ink("#000", shader=lin((0, -17), (0, 17), ["#e6ebee", "#8a969e"])))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(s + 34, -16, s + 74, 16), 12, 12), ink("#d8685a"))
    c.restore()


def elevation(c, cam, a=1.0, crown_=True, house=True, w=3.2, col=INK, man_=True):
    """Фасад линиями: те же размеры, что у нарисованного дома."""
    k = cam.k
    ys = np.linspace(-.02, 5.4, 60)
    for s in (-1, 1):
        P = [cam(trunk_x(y)[0] + s * trunk_x(y)[1] * (1 + .03 * math.sin(y * 7 + s)), y) for y in ys if not (F - .36 < y < F or (house and F <= y < F + 2.58))]
        seg, last = [], None
        for p in P + [None]:
            if p is None or (last and abs(p[1] - last[1]) > k * .3):
                if len(seg) > 2:
                    L_(c, seg, w, a, col, seed=int(s + 5))
                seg = []
            if p:
                seg.append(p)
                last = p
    for q, sd in (([(-.55, .1), (-1.0, .02), (-1.5, -.02)], 3), ([(.55, .1), (1.0, .02), (1.5, -.02)], 4)):
        L_(c, [cam(*p) for p in cr(q, 6)], w * .8, a, col, seed=sd)
    r = random.Random(5)
    for _ in range(26):                                  # штрихи коры
        y = r.uniform(.2, 5.2)
        if F - .4 < y < F + 2.7:
            continue
        x0, r0 = trunk_x(y)
        u = r.uniform(-.75, .75)
        L_(c, [cam(x0 + u * r0, y), cam(x0 + u * r0 + .01, y + r.uniform(.1, .35))], w * .45, a * .5, col)
    if crown_:
        for pts in ([(-.28, 5.2), (-.9, 5.75), (-1.7, 6.3)], [(.3, 5.3), (.9, 6.0), (1.5, 6.5)], [(-.1, 5.45), (-.55, 6.0), (-1.4, 6.55)], [(.1, 5.45), (.6, 6.2), (1.2, 6.75)]):
            L_(c, [cam(*p) for p in cr(pts, 6)], w * .8, a, col)
        pts = [(-1.75, 5.85), (-2.1, 6.35), (-1.85, 6.95), (-1.25, 7.25), (-.55, 7.5), (.15, 7.45), (.85, 7.5), (1.5, 7.2), (2.0, 6.8), (2.1, 6.3), (1.8, 5.95), (1.2, 6.15), (.6, 5.98), (0, 6.2), (-.6, 5.95), (-1.2, 6.12)]
        M = np.mean(pts, 0)
        o_ = []
        for i in range(len(pts)):                        # облака-фестоны наружу
            u, v = np.array(pts[i]), np.array(pts[(i + 1) % len(pts)])
            nn = np.array([(v - u)[1], -(v - u)[0]])
            nn = nn * (1 if nn @ ((u + v) / 2 - M) > 0 else -1)
            o_ += [cam(*(u + (v - u) * t + nn * .42 * math.sin(math.pi * t) ** .8)) for t in np.linspace(0, .96, 12)]
        L_(c, o_ + o_[:1], w, a, col, wob=0)
        L_(c, [(p[0] + 3, p[1] + 2) for p in o_ + o_[:1]], w * .6, a * .4, col, wob=0)
        for _ in range(34):
            x, y = r.uniform(-1.8, 1.8), r.uniform(6.2, 7.2)
            q = cam(x, y)
            c.drawPath(poly(cr([(q[0] - 14, q[1] + 6), (q[0], q[1] - 8), (q[0] + 14, q[1] + 6)], 5), False), ink(col, a * .45, w * .55))
    B = lambda x0, y0, x1, y1, w_=w: L_(c, rect(cam, x0, y0, x1, y1), w_, a, col, close=True)
    yb, yt = F - .36, F - .16
    B(-1.25, yb, 1.15, yt)
    B(-1.3, F - .045, 1.2, F)
    for x in (-1.2, -.8, -.4, 0, .4, .8, 1.1):
        B(x, yt, x + .07, F - .045, w * .7)
    for s in (-1, 1):
        x0, r0 = trunk_x(1.4)
        p, q = np.array([x0 + s * (r0 - .10), 1.36]), np.array([s * 1.03 - .03, yb + .03])
        d = (q - p) / np.linalg.norm(q - p)
        n = np.array([-d[1], d[0]]) * .062
        L_(c, [cam(*(p + n)), cam(*(q + n)), cam(*(q - n)), cam(*(p - n))], w, a, col, close=True)
    if house:
        B(-.5, F, 1.14, F + 1.68)
        for i in range(1, 10):
            x = -.5 + .164 * i
            L_(c, [cam(x, F + .01), cam(x, F + 1.62)], w * .4, a * .45, col)
        c.drawPath(poly(rect(cam, .15, F + .67, .85, F + 1.33)), ink("#174584"))
        B(.15, F + .67, .85, F + 1.33)
        L_(c, [cam(.5, F + .67), cam(.5, F + 1.33)], w * .8, a, col)
        L_(c, [cam(.15, F + 1), cam(.85, F + 1)], w * .8, a, col)
        q = cam(-.17, F + 1.12)
        c.drawCircle(*q, .17 * k, ink("#174584"))
        c.drawCircle(*q, .17 * k, ink(col, a, w))
        L_(c, [(q[0] - .17 * k, q[1]), (q[0] + .17 * k, q[1])], w * .7, a, col)
        L_(c, [(q[0], q[1] - .17 * k), (q[0], q[1] + .17 * k)], w * .7, a, col)
        E = lambda t, v: cam(-.74 + 2.12 * t + (.10 * v if t < .5 else -.10 * v) * abs(1 - 2 * t), F + 1.62 + v - .045 * math.sin(math.pi * t))
        c.drawPath(poly([E(t, 0) for t in np.linspace(0, 1, 14)] + [E(t, 1) for t in np.linspace(1, 0, 14)]), ink("#164180"))
        for v in (0, 1):
            L_(c, [E(t, v) for t in np.linspace(-.008, 1.008, 16)], w, a, col, wob=0)
        for t in (0, 1):
            L_(c, [E(t, -.01), E(t, 1.01)], w, a, col)
        for j in range(1, 8):
            for i in range(15):
                t0, t1 = (i + (.5 if j % 2 else 0)) / 15, (i + (.5 if j % 2 else 0) + 1) / 15
                if t1 > 1:
                    continue
                u, v = E(t0, j / 8), E(t1, j / 8)
                pa = skia.Path()
                pa.moveTo(*u)
                pa.quadTo((u[0] + v[0]) / 2, u[1] + .055 * k, *v)
                c.drawPath(pa, ink(col, a * .6, w * .5))
        for x in (-1.22, -.88, -.55):
            B(x - .025, F, x + .025, F + .96, w * .8)
        B(-1.33, F + .94, -.5, F + 1.0, w * .8)
        for y in (F + .34, F + .62):
            for u, v in ((-1.22, -.88), (-.88, -.55)):
                L_(c, [cam(*z) for z in cr([(u, y), ((u + v) / 2, y - .06), (v, y)], 6)], w * .7, a, col)
    for s in (-1, 1):
        L_(c, [cam(-1.0 + s * .17, F), cam(-1.0 + s * .17, .05)], w * .8, a, col)
    for i in range(8):
        y = .22 + i * .29
        L_(c, [cam(-1.21, y), cam(-.79, y)], w * 1.0, a, col)
    L_(c, [cam(-2.25, 0), cam(2.25, 0)], w * 1.1, a, col)
    for x in np.arange(-2.2, 2.3, .16):
        L_(c, [cam(x, 0), cam(x - .1, -.1)], w * .5, a * .6, col)


# ---------- макет ----------
class Iso:
    def __init__(s, ox, oy, k):
        s.ox, s.oy, s.k = ox, oy, k

    def __call__(s, x, y, z):
        return s.ox + (x - y) * .866 * s.k, s.oy + (x + y) * .5 * s.k - z * s.k

    def box(s, c, x, y, z, a, b, h, col, seed=0, along="x", grain=.8):
        """Брус: угол (x, y, z), размеры a×b×h. Видны верх, левая (y+) и правая (x+) грани."""
        P = s
        top = [P(x, y, z + h), P(x + a, y, z + h), P(x + a, y + b, z + h), P(x, y + b, z + h)]
        left = [P(x, y + b, z + h), P(x + a, y + b, z + h), P(x + a, y + b, z), P(x, y + b, z)]
        right = [P(x + a, y + b, z + h), P(x + a, y, z + h), P(x + a, y, z), P(x + a, y + b, z)]
        plank(c, left, mul(col, .80), seed, along={"x": 0, "y": 0, "z": 1}[along], grain=grain, var=.04)
        plank(c, right, mul(col, .58), seed + 1, along={"x": 0, "y": 0, "z": 1}[along], grain=grain, var=.04)
        plank(c, top, mul(col, 1.08), seed + 2, along={"x": 0, "y": 1, "z": 0}[along], grain=grain, var=.05)

    def bar(s, c, p, q, w, col, seed=0):
        p, q = np.array(p, float), np.array(q, float)
        d = (q - p) / np.linalg.norm(q - p)
        sd = np.cross(d, [0, 0, 1])
        sd /= np.linalg.norm(sd)
        up = np.cross(sd, d)
        v = lambda o, i, j: s(*(o + sd * i * w + up * j * w))
        F_ = [([v(p, 1, 1), v(q, 1, 1), v(q, 1, -1), v(p, 1, -1)], sd), ([v(p, -1, 1), v(q, -1, 1), v(q, -1, -1), v(p, -1, -1)], -sd), ([v(p, -1, 1), v(q, -1, 1), v(q, 1, 1), v(p, 1, 1)], up), ([v(p, -1, -1), v(q, -1, -1), v(q, 1, -1), v(p, 1, -1)], -up)]
        view = np.array([1, 1, 1]) / 1.732
        for f_, n in sorted(F_, key=lambda z: z[1] @ view):
            if n @ view > 0:
                plank(c, f_, mul(col, .55 + .55 * max(0, n @ np.array([.1, .55, .83]))), seed, grain=.7, var=.04)

    def trunk(s, c, z0, z1, r, seed=1, top=False):
        rx, ry = r * 1.2247 * s.k, r * .7071 * s.k
        if not hasattr(s, "_bark"):
            s._bark = Layer()
            u, v = s(0, 0, -.8), s(0, 0, 7)
            limb(s._bark.c, [(u[0] + 3 * math.sin(i), y) for i, y in enumerate(np.linspace(u[1] + 60, v[1] - 40, 7))], [rx] * 7, seed=5, rough=0, crack=2.6, moss=.25, **BARK)
            s._bark = s._bark.s.makeImageSnapshot()
        a, b = s(0, 0, z0), s(0, 0, z1)
        o = skia.Path()
        o.addOval(skia.Rect.MakeLTRB(a[0] - rx, a[1] - ry, a[0] + rx, a[1] + ry))
        p = skia.Op(poly([(a[0] - rx, a[1]), (b[0] - rx, b[1]), (b[0] + rx, b[1]), (a[0] + rx, a[1])]), o, skia.PathOp.kUnion_PathOp)
        c.save()
        c.clipPath(p, skia.ClipOp.kIntersect, True)
        c.drawImage(s._bark, 0, 0)
        c.restore()
