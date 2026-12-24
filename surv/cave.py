"""Горы, гроза, пещера в разрезе, костёр, медведь."""
from desert import *

MNT = {"storm": dict(sky=(["#0c1026", "#20284c", "#414b78", "#727ba4"], [0, .22, .44, .60]), pk=(("#4a5582", "#353e6a"), ("#39426e", "#272f56")), cl=("#626c9a", "#232945")),
       "night": dict(sky=(["#040818", "#0c1736", "#1e315c", "#3c5284"], [0, .22, .44, .60]), pk=(("#34466f", "#25345a"), ("#283860", "#1b2848")), cl=("#5b6b98", "#1c2748"))}
CEIL = [(-.10, -.02), (-.10, .45), (.08, 1.00), (.60, 1.44), (1.30, 1.66), (2.10, 1.76), (2.70, 1.84), (2.95, 2.00)]
CLIFF = [(2.95, 2.00), (3.00, 2.22), (2.72, 2.62), (2.62, 3.00), (2.12, 3.42), (1.95, 3.80), (1.36, 4.22), (1.05, 4.70), (.55, 5.4)]
LEDGE = [(3.10, .00), (3.34, -.10), (3.44, -.42), (3.62, -.62), (3.70, -1.2), (3.98, -1.7), (4.10, -2.6)]
FIREL = (1, .60, .28)


class Peaks:
    """Небо, вершины в снегу, тучи."""

    def __init__(s, kind="storm", YH=1200, seed=2, clouds=7, stars=0, cy=(60, 620), cs=(170, 340), snow="#cfdcf2"):
        P = MNT[kind]
        s.P = P
        s.sky = sky(P["sky"][0], [p * YH / 1050 for p in P["sky"][1]])
        q = np.random.default_rng(seed)
        s.st = np.stack([q.uniform(-60, W + 60, stars), q.uniform(-60, YH - 200, stars), .9 + 2.4 * q.random(stars) ** 3, q.uniform(.85, 1, stars), q.uniform(.9, 1, stars), np.ones(stars), q.uniform(.35, 1, stars)], 1) if stars else None
        s.sr = q.uniform(.3, 1.4, stars), q.uniform(0, 6.3, stars)
        r = random.Random(seed)

        def pk(i):
            def d(c):
                lit, sh = P["pk"][i]
                n = 5 - i
                for j in range(n):
                    x = lerp(-80, W + 80, (j + .5) / n) + r.uniform(-60, 60)
                    h, w = r.uniform(300, 470) * (1 - .22 * i), r.uniform(230, 330)
                    yb = YH + 60 + 90 * i
                    y0 = yb - h
                    A = ragged([(x - w, yb), (x - w * .5, yb - h * .52), (x, y0)], 14, seed + j, 7)
                    B = ragged([(x, y0), (x + w * .42, yb - h * .56), (x + w, yb)], 14, seed + j + 9, 7)
                    c.drawPath(poly(list(A) + list(B)), ink("#000", shader=lin((0, y0), (0, yb), [lit, mix(lit, P["sky"][0][3], .4)])))
                    G_ = ragged([(x, y0), (x + w * .06, yb - h * .66), (x - w * .05, yb - h * .30), (x + w * .10, yb)], 12, seed + j + 3, 6)
                    c.drawPath(poly(list(G_) + list(B[::-1])), ink("#000", shader=lin((0, y0), (0, yb), [sh, mix(sh, P["sky"][0][3], .35)])))
                    m = [(x, y0), (x - w * .20, y0 + h * .22), (x - w * .10, y0 + h * .19), (x - w * .02, y0 + h * .30), (x + w * .06, y0 + h * .20), (x + w * .15, y0 + h * .24)]
                    c.drawPath(poly(m), ink(snow, .55))
            return d
        s.pk = [bake(pk(0), None), bake(pk(1), None)]
        s.cl = [bake(lambda c, i=i, z=z: cloud(c, 540, 400, z, seed + i, *P["cl"], a=.96), None) for i, z in enumerate([r.uniform(*cs) for _ in range(clouds)])]
        s.cp = [(r.uniform(-160, 1240) - 540, r.uniform(*cy) - 400, r.uniform(8, 20)) for _ in range(clouds)]
        s.cp.sort(key=lambda z: z[1])

    def back(s, S, t, fl=0., al=1., tint=(1, 1, 1)):
        S.put(s.sky, .03, al, tint=tint)
        if s.st is not None:
            P = s.st.copy()
            P[:, 6] *= al * (.6 + .4 * np.sin(t * s.sr[0] * 2 + s.sr[1]))
            S.dots(P, add=True, p=.03)
        if fl > 0:
            S.glow(700, 300, 1100, "#aab8ff", .75 * fl, 1.5, .03)
        tn = tuple(a * (1 + 1.1 * fl) for a in tint)
        S.put(s.pk[0], .08, al, tint=tn)
        S.put(s.pk[1], .16, al, tint=tn)

    def clouds(s, S, t, fl=0., p=.10, tint=(1, 1, 1), v=1.):
        tn = tuple(a * (1 + 1.5 * fl) for a in tint)
        for c, (dx, dy, u) in zip(s.cl, s.cp):
            S.put(c, p, dx=(dx + u * v * t + 1000) % 2100 - 1000, dy=dy, tint=tn)


def flash(t, *T):
    """Вспышка молнии: два удара подряд и затухание."""
    o = 0
    for t0 in T:
        u = t - t0
        if 0 <= u < 1.1:
            o = max(o, math.exp(-u * 11), .75 * math.exp(-(u - .13) * 7) if u > .13 else 0)
    return o


def bolt_(c, a, b, seed=1, w=10, al=1., br=3, col="#ffffff", glow="#9fb4ff", amp=.13):
    """Молния от a до b."""
    r = random.Random(seed)

    def line(a, b, w, n, lv):
        a, b = np.array(a, float), np.array(b, float)
        d = b - a
        L = np.linalg.norm(d)
        m = np.array([-d[1], d[0]]) / max(1e-6, L)
        P = [a]
        for i in range(1, n):
            u = i / n
            P.append(a + d * u + m * r.uniform(-1, 1) * L * amp * math.sin(math.pi * u) ** .4)
        P.append(b)
        c.drawPath(poly(P, False), ink(glow, .55 * al, w * 4.2, blur=w * 1.5))
        c.drawPath(poly(P, False), ink(col, al, w))
        if lv:
            for _ in range(br):
                j = r.randrange(1, n - 1)
                an = math.atan2(d[1], d[0]) + r.choice((-1, 1)) * r.uniform(.4, 1.0)
                l_ = L * r.uniform(.14, .32)
                line(P[j], P[j] + np.array([math.cos(an), math.sin(an)]) * l_, w * .5, max(3, n // 3), 0)
    line(a, b, w, 11, 1)


def rock_tex(c, path, x0, y0, x1, y1, seed, cols, n=60, cr_n=14):
    """Каменная фактура внутри контура: пласты, грани, трещины."""
    r = random.Random(seed)
    c.save()
    c.clipPath(path, skia.ClipOp.kIntersect, True)
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        q = r.uniform(60, 190)
        z = [(x + math.cos(a) * q * r.uniform(.6, 1.2), y + math.sin(a) * q * r.uniform(.3, .75)) for a in sorted(r.uniform(0, 6.28) for _ in range(6))]
        c.drawPath(poly(z), ink(r.choice(cols), .26))
        c.drawPath(poly(z[:3], False), ink(cols[0], .30, 3.4))
    for _ in range(cr_n):
        x, y, a = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(.3, 2.8)
        z = [(x, y)]
        for _ in range(5):
            a += r.uniform(-.6, .6)
            z.append((z[-1][0] + math.cos(a) * r.uniform(26, 80), z[-1][1] + math.sin(a) * r.uniform(20, 60)))
        c.drawPath(poly(z, False), ink(mul(cols[-1], .5), .8, r.uniform(3, 6)))
        c.drawPath(poly([(u + 4, v + 3) for u, v in z], False), ink(cols[0], .34, 2.2))
    c.restore()


class Cave:
    """Пещера в разрезе: вход справа, снаружи — небо."""

    def __init__(s, cam, L, Li, lamps=(), seed=5, art=None):
        s.cam, s.k = cam, cam.k
        k = cam.k
        c1 = cr(CEIL, 7)
        C_ = [tuple(map(float, cam(*p))) for p in c1]
        jag = random.Random(seed)
        C_ = [(x + jag.uniform(-4, 4), y + jag.uniform(-5, 5)) for x, y in C_]
        s.C = C_
        fl = [cam(x, .012 * math.sin(x * 7) + .008 * math.sin(x * 19)) for x in np.linspace(-.10, 3.05, 26)]
        s.floor = fl
        LD = [tuple(map(float, z)) for z in ragged([cam(*p) for p in LEDGE], 6, seed, 4)]
        CL = [tuple(map(float, z)) for z in ragged([cam(*p) for p in CLIFF], 9, seed + 1, 5)]

        def bk(c):                                     # задняя стена
            P = poly(C_ + [cam(3.02, 1.5), cam(3.06, 0), cam(-.12, -.03)])
            c.drawPath(P, ink("#000", shader=lin(cam(.2, 1), cam(3.0, .6), ["#a08a80", "#8d7a76", "#5e5a6c"])))
            rock_tex(c, P, cam(-.1, 0)[0], cam(0, 2.0)[1], cam(3.05, 0)[0], cam(0, 0)[1], seed, ["#c2aa9a", "#9c8880", "#7d6d6c", "#5a5058"], 46, 12)
            if art:
                art(c, cam)
        s.bk = bake(bk, Li, lamps=lamps)

        def fr(c):                                     # порода в разрезе
            U = [(-MX - 40, -MY - 40)] + [(CL[-1][0], -MY - 40)] + CL[::-1] + C_[::-1] + fl + LD + [(LD[-1][0], H + MY), (-MX - 40, H + MY)]
            P = poly(U)
            c.drawPath(P, ink("#000", shader=lin((0, 200), (0, H), ["#5d5668", "#4a4456", "#373243", "#262331"], [0, .4, .7, 1])))
            rock_tex(c, P, -MX, -MY, W + MX, H + MY, seed + 2, ["#7d7688", "#5d566a", "#48424f", "#2c2835"], 120, 30)
            c.save()
            c.clipPath(P, skia.ClipOp.kIntersect, True)
            r = random.Random(seed)
            for i in range(9):                          # пласты
                y = -100 + i * 260
                c.drawPath(poly(cr([(x, y + .22 * x + 26 * math.sin(x * .006 + i)) for x in range(-MX - 60, W + MX + 160, 110)], 5), False), ink(r.choice(["#3a3445", "#6b6478"]), .34, r.uniform(8, 22), blur=3))
            c.restore()
            c.drawPath(poly(CL, False), ink("#a9a6c4", .8, 6))
            c.drawPath(poly(C_, False), ink("#8d7f86", .9, 6))
            c.drawPath(poly(fl + LD, False), ink("#b0a2a4", .95, 7))
        s.fr = bake(fr, L, box=(-MX, -MY, W + MX, H + MY), lamps=[(*q[:4], q[4] * .55) for q in lamps])

    def draw(s, S, t, people=None, Lp=None, fl=1., tint=(1, 1, 1), mid=None, tb=None):
        S.put(s.bk, 1, lamp=fl, tint=tb or tint)
        if mid:
            mid()
        if people:
            S.dyn(people, Lp, (s.cam(-.1, 0)[0], s.cam(0, 1.95)[1], s.cam(3.4, 0)[0], s.cam(0, -.05)[1]))
        S.put(s.fr, 1, lamp=fl, tint=tint)


def stones_wall(c, cam, x0=2.62, x1=2.98, h=.62, seed=3, col="#8f8790"):
    """Стенка из камней."""
    k = cam.k
    r = random.Random(seed)
    y = 0.
    j = 0
    while y < h:
        q = .15
        n = 3 if j % 2 == 0 else 2
        for i in range(n):
            x = lerp(x0, x1, (i + .5) / n) + (.0 if j % 2 == 0 else .02) + r.uniform(-.012, .012)
            X, Y = cam(x, y + q * .42)
            stone_(c, X, Y, .098 * k * r.uniform(.9, 1.12), r.randrange(999), mul(col, r.uniform(.86, 1.12)), .80)
        y += q
        j += 1


def fire(S, t, x, y, s, k=1., L=None, seed=0, sparks=True):
    """Костёр: дрова, пламя, свет, искры."""
    S.dyn(lambda c: logs(c, x, y, s * .92, 3 + seed), L or Light(((.95, .70, .56), (.70, .46, .40))), (x - s, y - s * .6, x + s, y + s * .3))
    if k > 0:
        S.vec(lambda c: (flame(c, t, x - s * .20, y - s * .04, s * .80 * k, seed + 1), flame(c, t, x + s * .22, y - s * .04, s * .72 * k, seed + 4), flame(c, t, x, y, s * 1.12 * k, seed + 7)))
        S.dyn(lambda c: limb(c, [(x - .40 * s, y + .07 * s), (x + .44 * s, y + .05 * s)], [s * .09, s * .08], seed=9, crack=1.2, base="#5a3826", lo="#2a170e", hi="#c9743a"), Light(((1.1, .74, .5), (.7, .42, .34))), (x - s, y - s * .2, x + s, y + s * .3))
        fire_glow(S, t, x, y, s * 1.05, k, seed)
        if sparks:
            r = random.Random(seed + 5)
            P = []
            for i in range(16):
                T, ph = r.uniform(1.1, 2.2), r.random()
                u = ((t + ph * T) % T) / T
                P.append((x + r.uniform(-.3, .3) * s + 26 * math.sin(u * 7 + i) * u, y - .3 * s - (1.0 + r.random()) * 1.5 * s * u, r.uniform(1.6, 3.8) * (1 - .5 * u), 1, .72, .30, k * math.sin(math.pi * u)))
            S.dots(P, add=True)


def bear(c, x, y, s, t=0., cap=True, col="#8a5a3a", eye=0.):
    """Медведь спит клубком, головой влево: x — середина, s — длина."""
    b = .010 * math.sin(t * 1.5)
    T = lambda u, v: (x + u * s, y - v * s)
    q = lambda P, n=8: blob([T(*z) for z in P], n)
    hi, lo = mul(col, 1.35), mul(col, .50)
    r = random.Random(4)
    B = [(-.34, .0), (-.36, .20), (-.22, .40 + b), (.02, .50 + 1.5 * b), (.26, .47 + 1.4 * b), (.44, .32 + b), (.50, .12), (.44, .0), (0, -.015)]
    c.drawPath(q(B), ink("#000", shader=lin(T(-.1, .5), T(.1, 0), [hi, col, lo])))
    e = cr([T(*z) for z in B[:-1]], 12)
    for i in range(4, len(e) - 4):                     # мех по краю и по телу
        for _ in range(2):
            p = e[i] + [r.uniform(-4, 4), r.uniform(-3, 5)]
            c.drawLine(float(p[0]), float(p[1]) + 6, float(p[0]) + r.uniform(-8, 8), float(p[1]) - r.uniform(4, 13), ink(r.choice([hi, col]), .9, 5))
    for _ in range(150):
        u, v = r.uniform(-.30, .44), r.uniform(.04, .40)
        X, Y = T(u, v)
        c.drawLine(X, Y, X + .030 * s, Y + .018 * s, ink(r.choice([hi, lo]), .22, 4))
    c.drawPath(q([(.12, .0), (.10, .14), (.24, .22), (.42, .16), (.46, .02), (.30, -.02)]), ink("#000", shader=lin(T(.2, .22), T(.3, 0), [mul(col, 1.15), mul(col, .62)])))
    for d in (.17, .23, .29):
        c.drawLine(*T(d - .06, .008), *T(d - .085, -.012), ink("#2a1a14", 1, .012 * s))
    c.drawPath(q([(-.62, .0), (-.64, .055), (-.44, .095), (-.24, .09), (-.20, .0)]), ink("#000", shader=lin(T(-.4, .1), T(-.4, 0), [mul(col, 1.12), mul(col, .6)])))
    for d in (-.60, -.565, -.53):
        c.drawLine(*T(d, .02), *T(d - .025, .0), ink("#2a1a14", 1, .012 * s))
    # голова на лапах
    hd = [(-.22, .10), (-.20, .27 + b), (-.30, .36 + b), (-.42, .35 + b), (-.50, .27 + b), (-.60, .205 + b), (-.625, .14 + b), (-.58, .095), (-.40, .075)]
    for ex, ey in ((-.255, .355), (-.40, .375)):
        X, Y = T(ex, ey + b)
        c.drawCircle(X, Y, .056 * s, ink(col))
        c.drawCircle(X, Y + .006 * s, .032 * s, ink("#5a3626"))
    c.drawPath(q(hd), ink("#000", shader=lin(T(-.35, .38), T(-.4, .08), [hi, col, mul(col, .66)])))
    c.drawPath(q([(-.47, .235 + b), (-.585, .20 + b), (-.625, .145 + b), (-.585, .10), (-.46, .095), (-.42, .16)]), ink("#c79a6c"))
    c.drawPath(q([(-.635, .185 + b), (-.60, .215 + b), (-.565, .195 + b), (-.59, .16 + b), (-.63, .158 + b)]), ink("#221612"))
    c.drawPath(poly(cr([T(-.60, .125 + b), T(-.54, .115), T(-.48, .13)], 5), False), ink("#5a3626", 1, .010 * s))
    if eye <= 0:
        c.drawPath(poly(cr([T(-.455, .265 + b), T(-.425, .248 + b), T(-.395, .262 + b)], 5), False), ink("#221612", 1, .013 * s))
    else:
        c.drawCircle(*T(-.425, .262 + b), .020 * s, ink("#ffd27a"))
        c.drawCircle(*T(-.430, .262 + b), .010 * s, ink("#1a100c"))
    if cap:
        c.drawPath(q([(-.45, .325 + b), (-.33, .47 + b), (-.18, .50 + b), (-.08, .43 + b), (-.05, .36 + b), (-.16, .40 + b), (-.22, .31 + b), (-.32, .36 + b)]), ink("#000", shader=lin(T(-.3, .5), T(-.2, .3), ["#6fa8d8", "#3f78ae", "#2a5480"])))
        c.drawPath(poly(cr([T(-.46, .325 + b), T(-.34, .375 + b), T(-.215, .315 + b)], 6), False), ink("#f3f7fb", 1, .040 * s))
        c.drawCircle(*T(-.045, .345 + b), .034 * s, ink("#f3f7fb"))


def torch(S, cone, spot, amb=(.13, .15, .24), col=(1.08, .98, .78), soft=26, k=1.):
    """Темнота, в которой светит фонарик: cone — многоугольник, spot=(x, y, rx, ry)."""
    if eng.DRY:
        return
    q = 4
    m = np.zeros((H // q, W // q), np.float32)
    P = np.array([S.pt(*p) for p in cone]) / q
    cv2.fillPoly(m, [np.round(P * 16).astype(np.int32)], .55, cv2.LINE_AA, 4)
    m = cv2.GaussianBlur(m, (0, 0), 9 / q * 2)
    x, y = S.pt(spot[0], spot[1])
    z = S.pt(spot[0] + spot[2], spot[1])[0] - x
    n = np.zeros_like(m)
    cv2.ellipse(n, (int(x / q * 16), int(y / q * 16)), (int(z / q * 16), int(z * spot[3] / spot[2] / q * 16)), 0, 0, 360, 1., -1, cv2.LINE_AA, 4)
    n = cv2.GaussianBlur(n, (0, 0), soft / q)
    m = cv2.resize(np.maximum(m, n) * k, (W, H), interpolation=cv2.INTER_LINEAR)
    A = np.array(amb, np.float32)
    D = S.D[..., :3].astype(np.float32)
    for j in range(3):
        D[..., j] *= A[j] + (col[j] - A[j]) * m
    S.D[..., :3] = np.clip(D, 0, 255).astype(np.uint8)


def tracks(c, x, y, s, n=5, dx=70, f=1):
    """Медвежьи следы цепочкой."""
    for i in range(n):
        X, Y = x + i * dx * f, y + (16 if i % 2 else -6)
        for u, v, rx, ry in ((0, 0, .32, .20), (.30, -.20, .085, .065), (.40, -.08, .085, .065), (.42, .05, .085, .065), (.36, .17, .085, .065)):
            c.drawOval(skia.Rect.MakeLTRB(X + (u * f - rx) * s, Y + (v * .8 - ry) * s, X + (u * f + rx) * s, Y + (v * .8 + ry) * s), ink("#2a2024", .85))


def bone(c, x, y, s, a=0.):
    c.save()
    c.translate(x, y)
    c.rotate(a)
    for w, col in ((.20, "#8f826e"), (.15, "#efe6d2")):
        c.drawLine(-.42 * s, 0, .42 * s, 0, ink(col, 1, w * s))
        for d in (-1, 1):
            for v in (-1, 1):
                c.drawCircle(d * .46 * s, v * .09 * s, (w * .5 + .035) * s, ink(col))
    c.restore()


def art(c, cam):
    """Наскальные рисунки охрой."""
    k = cam.k
    O_, B_ = "#a5431c", "#4a2216"
    r = random.Random(3)

    def L(P, w=.018, col=O_, a=.85):
        c.drawPath(poly(cr([cam(*p) for p in P], 5), False), ink(col, a, w * k))

    def bison(x, y, s, f=1, col=O_):
        q = [(-.50, .30), (-.46, .42), (-.20, .46), (.06, .62), (.26, .56), (.42, .40), (.50, .22), (.42, .16), (.30, .22), (.20, .14), (-.30, .14), (-.46, .18)]
        c.drawPath(blob([cam(x + f * u * s, y + v * s) for u, v in q]), ink(col, .72))
        for u in (-.40, -.28, .10, .22):
            L([(x + f * u * s, y + .16 * s), (x + f * (u + .02) * s, y - .06 * s)], .020, col)
        L([(x + f * .38 * s, y + .46 * s), (x + f * .50 * s, y + .56 * s), (x + f * .46 * s, y + .64 * s)], .012, B_)
        L([(x - f * .50 * s, y + .38 * s), (x - f * .60 * s, y + .20 * s)], .010, col)

    def man_(x, y, s, col=B_):
        c.drawCircle(*cam(x, y + .54 * s), .055 * s * k, ink(col, .85))
        L([(x, y + .48 * s), (x, y + .24 * s)], .016, col)
        L([(x - .10 * s, y), (x, y + .24 * s), (x + .13 * s, y + .02 * s)], .014, col)
        L([(x - .14 * s, y + .30 * s), (x, y + .42 * s), (x + .20 * s, y + .40 * s)], .012, col)
        L([(x + .05 * s, y + .36 * s), (x + .52 * s, y + .48 * s)], .008, col)
    bison(1.02, .92, .52)
    bison(1.72, 1.10, .42, 1, "#8a3516")
    for x in (.46, .62):
        man_(x, .86, .34)
    for x, y, a in ((.36, .52, -10), (2.26, 1.22, 8), (.62, .50, 14)):      # ладони
        X, Y = cam(x, y)
        c.drawCircle(X, Y, .115 * k, ink("#c0602c", .50, blur=.03 * k))
        c.save()
        c.translate(X, Y)
        c.rotate(a)
        q = ink("#cdb8a6", .95)
        c.drawOval(skia.Rect.MakeLTRB(-.036 * k, -.03 * k, .036 * k, .052 * k), q)
        for i, d in enumerate((-.042, -.018, .008, .032)):
            c.drawLine(d * .7 * k, -.02 * k, d * 1.25 * k, -(.078 + .012 * (i in (1, 2))) * k, ink("#cdb8a6", .95, .016 * k))
        c.drawLine(.030 * k, .012 * k, .070 * k, -.018 * k, ink("#cdb8a6", .95, .016 * k))
        c.restore()
    x, y, s = 2.36, .82, .34                              # сова тоже была
    c.drawPath(blob([cam(x + u * s, y + v * s) for u, v in ((-.24, .02), (-.30, .40), (-.24, .74), (-.10, .64), (.10, .64), (.24, .74), (.30, .40), (.24, .02))]), ink(O_, .75))
    for d in (-1, 1):
        c.drawCircle(*cam(x + d * .11 * s, y + .48 * s), .085 * s * k, ink("#d8c2ae", .95))
        c.drawCircle(*cam(x + d * .11 * s, y + .48 * s), .035 * s * k, ink(B_))
