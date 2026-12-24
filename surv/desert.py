"""Пустыня: небо, барханы, марево, полотнища, лагерь с двойной крышей."""
from beast import *
from lib import *

DES = {"day": dict(sky=(["#2f93cf", "#76c4e4", "#d3e6d6", "#f8da9c"], [0, .20, .40, .49]), mesa="#cf9474", dunes=[("#ebc284", "#cb9566"), ("#e6ad68", "#bb774a"), ("#dfa054", "#a76338")], sand=["#edc07a", "#d99b54", "#a66a36"]),
       "dawn": dict(sky=(["#27356b", "#77689f", "#e7988a", "#ffd2a2"], [0, .20, .39, .49]), mesa="#a07a98", dunes=[("#cf9690", "#94698a"), ("#c08078", "#7b557e"), ("#ad7068", "#64486c")], sand=["#c08874", "#8f5e66", "#55394f"]),
       "dusk": dict(sky=(["#2b2a66", "#80508a", "#ee7e5c", "#ffc67a"], [0, .20, .39, .49]), mesa="#a8607c", dunes=[("#dd8e74", "#99597a"), ("#cc7560", "#80476c"), ("#b86450", "#683a5c")], sand=["#cd8260", "#94565a", "#563448"]),
       "night": dict(sky=(["#040a1f", "#0c1c46", "#243c76", "#5168a0"], [0, .20, .40, .49]), mesa="#31457a", dunes=[("#53689c", "#304476"), ("#485c8e", "#273a68"), ("#3f5284", "#20315a")], sand=["#4a5e8c", "#2f416c", "#19264a"])}
DAY_ = Light(((1.0, .97, .92), (.90, .83, .74)), sun=(.65, -.75, (1, .93, .74), .30), rim=[(-5, 5, (1, .95, .78), .5, 2)])
SHADE = Light(((.80, .82, .90), (.64, .60, .64)), rim=[(5, -3, (1, .90, .66), .55, 2)])


def dune(c, x0, xp, x1, yp, yb, lit, sh, seed=1, y1=None):
    """Бархан: пологий склон на свету слева… тень справа за извилистым гребнем (sx=1 — солнце слева)."""
    w, h = x1 - x0, yb - yp
    r = random.Random(seed)
    A = cr([(x0, yb), (lerp(x0, xp, .34), yb - h * .17), (lerp(x0, xp, .72), yb - h * .66), (xp, yp)], 14)
    B = cr([(xp, yp), (lerp(xp, x1, .22), yp + h * .32), (lerp(xp, x1, .58), yp + h * .74), (x1, yb)], 14)
    y1 = y1 or H + MY
    c.drawPath(poly(list(A) + list(B) + [(x1, y1), (x0, y1)]), ink("#000", shader=lin((0, yp), (0, yb + h * .6), [mul(lit, 1.07), lit, mul(lit, .90)])))
    j = r.uniform(.7, 1.3)
    G_ = cr([(xp, yp), (xp + w * .035 * j, yp + h * .20), (xp - w * .045 * j, yp + h * .46), (xp + w * .02 * j, yp + h * .72), (xp - w * .10, yb + h * .06), (xp - w * .22, yb + h * .30)], 14)
    c.drawPath(poly(list(G_) + list(A[::-1][len(A):]) + list(B[::-1])) if False else poly(list(G_) + [(x1, yb + h * .30)] + list(B[::-1])), ink("#000", shader=lin((xp, yp), (lerp(xp, x1, .55), yb + h * .2), [sh, mix(sh, lit, .22), mix(sh, lit, .85)])))
    c.drawPath(poly(G_[:-10], False), ink(mul(lit, 1.20), .9, max(2.5, h * .022)))
    for i in range(5):
        v = .30 + .14 * i
        i0 = int(len(A) * (1 - v))
        p = A[i0]
        q = G_[int(len(G_) * v * .72)]
        c.drawPath(poly(cr([tuple(p), ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + h * .07), tuple(q)], 8), False), ink(mul(lit, .90), .5, max(1.6, h * .013)))


class Desert:
    """Небо, столовые горы, три гряды барханов; YH — горизонт."""

    def __init__(s, kind="day", YH=900, seed=1, stars=0, near=True, sx=-1):
        P = DES[kind]
        s.kind, s.YH, s.P = kind, YH, P
        s.sky = sky(P["sky"][0], [p * YH / 900 for p in P["sky"][1]])
        r = random.Random(seed)
        q = np.random.default_rng(seed)
        s.st = np.stack([q.uniform(-60, W + 60, stars), q.uniform(-60, YH - 40, stars), .9 + 2.4 * q.random(stars) ** 3, q.uniform(.85, 1, stars), q.uniform(.9, 1, stars), np.ones(stars), q.uniform(.35, 1, stars)], 1) if stars else None
        s.sr = q.uniform(.3, 1.4, stars), q.uniform(0, 6.3, stars)

        def flip(fn):
            def g(c):
                c.save()
                if sx < 0:
                    c.translate(W, 0)
                    c.scale(-1, 1)
                fn(c)
                c.restore()
            return g

        def ms(c):
            hz = P["sky"][0][3]
            for x, w, h in ((-40, 190, 120), (250, 120, 78), (690, 260, 150), (985, 130, 96)):
                x += r.uniform(-40, 40)
                col = mix(P["mesa"], hz, .28)
                T = [(x, YH + 60), (x + w * .10, YH - h * .45), (x + w * .16, YH - h * .52), (x + w * .19, YH - h), (x + w * .55, YH - h * 1.05), (x + w * .80, YH - h * .97), (x + w * .84, YH - h * .5), (x + w * .92, YH - h * .42), (x + w, YH + 60)]
                c.drawPath(poly(T), ink("#000", shader=lin((x, 0), (x + w, 0), [mul(col, 1.10), col, mul(col, .84)])))
                for i in range(3):
                    y = YH - h * (.86 - .15 * i)
                    c.drawLine(x + w * .20, y, x + w * .82, y + 3, ink(mul(col, .88), .6, 4))
        s.mesa = bake(flip(ms), None)
        (l0, h0), (l1, h1), (l2, h2) = P["dunes"]

        def far(c):
            for i in range(6):
                x = -260 + i * 260 + r.uniform(-50, 50)
                dune(c, x - 240, x + r.uniform(20, 80), x + 280, YH + 8 - r.uniform(20, 74), YH + 70, l0, h0, seed + i)

        def mid(c):
            for x0, xp, x1, h in ((-420, -20, 420, 120), (620, 1010, 1420, 150), (120, 560, 940, 190)):
                dune(c, x0 + r.uniform(-30, 30), xp + r.uniform(-60, 60), x1, YH + 170 - h, YH + 190, l1, h1, seed + int(x1))

        def nr(c):
            for x0, xp, x1, h in ((420, 940, 1500, 190), (-560, 130, 860, 230)):
                dune(c, x0, xp + r.uniform(-50, 50), x1, YH + 380 - h, YH + 400, l2, h2, seed + int(x0))
        s.d = [bake(flip(far), None), bake(flip(mid), None)] + ([bake(flip(nr), None)] if near else [])

    def back(s, S, t, al=1., tint=(1, 1, 1), par=(.03, .05, .10, .20, .36), dy=0.):
        if al <= 0:
            return
        S.put(s.sky, par[0], al, tint=tint)
        if s.st is not None:
            P = s.st.copy()
            P[:, 6] *= al * (.6 + .4 * np.sin(t * s.sr[0] * 2 + s.sr[1]))
            S.dots(P, add=True, p=par[0])
        S.put(s.mesa, par[1], al, tint=tint)
        for q, p in zip(s.d, par[2:]):
            S.put(q, p, al, tint=tint, dy=dy)


def sun_(S, x, y, r=66, k=1., col="#fff8dc", halo="#ffcf74", p=.05):
    S.glow(x, y, r * 12, halo, .27 * k, 1.9, p)
    S.glow(x, y, r * 4.2, "#ffe9ae", .40 * k, 1.6, p)
    S.vec(lambda c: (c.drawCircle(x, y, r * 1.06, ink("#fff1bd", .8 * min(1, k), blur=r * .10)), c.drawCircle(x, y, r, ink(col, min(1, k)))), p)


def haze(S, t, y0, y1, amp=5., sc=1.):
    """Марево: воздух дрожит у горизонта."""
    a, b = int(max(0, S.pt(0, y0, .2)[1])), int(min(H, S.pt(0, y1, .2)[1]))
    if b - a < 8 or amp <= 0:
        return
    j = np.arange(b - a, dtype=np.float32)
    e = np.sin(np.pi * j / (b - a)) ** .7 * amp
    X = np.arange(W, dtype=np.float32)
    dx = e * (.6 * np.sin(j * .16 / sc - t * 7.0) + np.sin(j * .071 / sc - t * 4.3 + 1))
    wx = .6 + .4 * np.sin(X * .011 + t * 1.3)
    mx = X[None] + dx[:, None] * wx[None]
    my = (a + j)[:, None] + (e * .55 * np.sin(j * .12 / sc - t * 6.1 + 2))[:, None] * wx[None]
    src = np.ascontiguousarray(S.D[..., :3])
    S.D[a:b, :, :3] = cv2.remap(src, np.clip(mx, 0, W - 1).astype(np.float32), np.clip(my, 0, H - 1).astype(np.float32), cv2.INTER_LINEAR)


def tarp(c, a, b, sag, t, ph=0., h=36, col="#ead6a6", col2="#b9703f", amp=6., under=.62, dep=46, fr=True, hot=0., blocks=0):
    """Полотнище сбоку: провисает и ходит на ветру; under — тёмная изнанка."""
    n = 44
    u = np.linspace(0, 1, n)
    x = a[0] + (b[0] - a[0]) * u
    en = np.sin(np.pi * u) ** .6
    y = a[1] + (b[1] - a[1]) * u + sag * 4 * u * (1 - u) + amp * np.sin(u * 9 - t * 3.1 + ph) * en
    hh = h * (1 + .14 * np.sin(u * 27 + ph) + .20 * np.sin(u * 8 - t * 4.2 + ph))
    if under:
        x2 = a[0] + (b[0] - a[0]) * (.035 + .93 * u)
        y2 = y + dep + amp * .5 * np.sin(u * 7 - t * 2.6 + ph)
        c.drawPath(poly(np.concatenate([np.stack([x, y], 1), np.stack([x2, y2], 1)[::-1]])), ink("#000", shader=lin((0, float(y.min())), (0, float(y2.max())), [mul(col, under * .8), mul(col, under)])))
    T, B = np.stack([x, y], 1), np.stack([x, y + hh], 1)
    cc = mix(col, "#ff5a2a", .75 * hot)
    c.drawPath(poly(np.concatenate([T, B[::-1]])), ink("#000", shader=lin((0, float(y.min())), (0, float((y + hh).max())), [mul(cc, 1.14), cc, mul(cc, .80)])))
    if blocks:
        m = blocks * 2 + 1
        c2 = mix(col2, "#ff5a2a", .5 * hot)
        for i in range(1, m, 2):
            z = [int(round(j * (n - 1) / m)) for j in (i, i + 1)]
            j = np.arange(z[0], z[1] + 1)
            c.drawPath(poly(np.concatenate([T[j], B[j][::-1]])), ink("#000", shader=lin((0, float(y.min())), (0, float((y + hh).max())), [mul(c2, 1.14), c2, mul(c2, .80)])))
    else:
        for f_, w in ((.40, .11), (.62, .06)):
            c.drawPath(poly(np.stack([x, y + hh * f_], 1), False), ink(col2, .95, h * w * 1.6))
    if fr:
        for i in range(0, n - 1, 1):
            c.drawLine(float(B[i][0]), float(B[i][1]) - 2, float(B[i][0]) + 2 * math.sin(t * 5 + i), float(B[i][1]) + h * .28, ink(col2 if i % 3 == 0 else mul(cc, .9), .95, h * .075))
    c.drawPath(poly(T, False), ink(mul(cc, 1.25), 1, max(3, h * .13)))
    return y


TR, RF1, RF2, PX = 1.10, .76, 1.22, 1.30                   # полудлина канавы, нижняя и верхняя крыша, колья


class Camp:
    """Укрытие в разрезе: канава, валы, колья; полотнища рисует roofs()."""

    def __init__(s, cam, kind="day", L=DAY_, Li=SHADE, lamps=(), seed=5, y1=None):
        s.cam, s.k, s.L, s.Li = cam, cam.k, L, Li
        k = cam.k
        P = DES[kind]["sand"]
        r = random.Random(seed)
        hump = lambda x: .40 * math.exp(-((x + 1.62) / .25) ** 2) + .012 * math.sin(x * 5)
        y1 = y1 or H + MY

        def bk(c):                                     # задний вал и нутро канавы
            B = [(-1.75, -.05), (-1.62, .20), (-1.2, .37), (-.6, .42), (.1, .40), (.8, .41), (1.25, .30), (1.5, .08), (1.58, -.05)]
            c.drawPath(blob([cam(*z) for z in B]), ink("#000", shader=lin(cam(0, .42), cam(0, 0), [mul(P[0], .92), mul(P[1], .80)])))
            for i in range(8):
                y = .06 + .04 * i
                c.drawPath(poly(cr([cam(x, y + .012 * math.sin(x * 7 + i)) for x in np.linspace(-1.4 + .03 * i, 1.35 - .03 * i, 9)], 4), False), ink(mul(P[1], .70), .35, .012 * k))
            q = rect(cam, -TR - .03, -.56, TR + .03, .03)
            c.drawPath(poly(q), ink("#000", shader=lin(cam(0, .02), cam(0, -.5), [mul(P[1], .90), mul(P[1], .68)])))
            for i in range(5):
                y = -.08 - .09 * i
                c.drawPath(poly(cr([cam(x, y + .018 * math.sin(x * 4 + i * 2)) for x in np.linspace(-TR, TR, 11)], 4), False), ink(mul(P[1], .56), .28, .020 * k, blur=2))
            for _ in range(260):
                c.drawCircle(*cam(r.uniform(-TR, TR), r.uniform(-.5, 0)), r.uniform(1, 3.4), ink(r.choice([mul(P[1], .5), mul(P[0], .95)]), .5))
        s.bk = bake(bk, Li.but(rim=[]), lamps=lamps)

        def fr(c):                                     # грунт в разрезе
            X = [-2.2 + i * .03 for i in range(38)]
            top = [(x, hump(x)) for x in X if x < -TR]
            R_ = [(x, hump(x)) for x in np.arange(TR + .02, 2.4, .04)]
            P_ = [cam(-3.2, 0)] + [cam(*z) for z in top] + [cam(-TR, .02), cam(-TR + .03, -.25), cam(-TR + .02, -.48), cam(-TR + .09, -.505)] + [cam(x, -.505 + .006 * math.sin(x * 9)) for x in np.linspace(-TR + .2, TR - .2, 14)] + [cam(TR - .09, -.505), cam(TR - .02, -.48), cam(TR - .03, -.25), cam(TR, .0)] + [cam(*z) for z in R_] + [cam(3.4, 0), (cam(3.4, 0)[0], y1), (cam(-3.2, 0)[0], y1)]
            b = poly(P_)
            c.drawPath(b, ink("#000", shader=lin(cam(0, .4), (0, y1), [P[0], P[1], P[2], mul(P[2], .72)], [0, .14, .55, 1])))
            c.save()
            c.clipPath(b, skia.ClipOp.kIntersect, True)
            for i in range(9):
                y = -.12 - .16 * i
                c.drawPath(poly(cr([cam(x, y + .035 * math.sin(x * 2.1 + i * 1.9)) for x in np.linspace(-2.6, 2.8, 14)], 6), False), ink(mul(P[2], .74), .30, (.020 + .01 * (i % 3)) * k, blur=2))
            for _ in range(26):
                x, y = r.uniform(-1.9, 1.95), r.uniform(-2.4, -.62)
                stone_(c, *cam(x, y), r.uniform(8, 26), r.randrange(99), mul(P[2], .92))
            for _ in range(500):
                c.drawCircle(*cam(r.uniform(-2.2, 2.2), r.uniform(-2.6, .3)), r.uniform(1, 3), ink(r.choice([mul(P[0], 1.1), mul(P[2], .8)]), .5))
            c.restore()
            for A in ([cam(-3.2, 0)] + [cam(*z) for z in top] + [cam(-TR, .02)], [cam(TR, .0)] + [cam(*z) for z in R_] + [cam(3.4, 0)]):
                c.drawPath(poly(A, False), ink(mul(P[0], 1.14), 1, .022 * k))
        s.fr = bake(fr, L.but(rim=[]), box=(-MX, cam(0, .6)[1], W + MX, y1), lamps=[(*q[:4], q[4] * .5) for q in lamps])

        def pl(c, xs, w, d):
            for x in xs:
                c.drawLine(*cam(x, -.10), *cam(x * d, RF2 + .05), ink("#5a3a22", 1, w * k))
                c.drawLine(*cam(x - .004, -.10), *cam(x * d - .004, RF2 + .05), ink("#a87444", 1, w * .62 * k))
                for y in (RF1, RF2):
                    for j in (-1, 0, 1):
                        X, Y = cam(x * d, y + j * .016)
                        c.drawLine(X - w * .62 * k, Y + 3, X + w * .62 * k, Y - 3, ink("#e9d7a6", 1, .011 * k))
        s.p0 = bake(lambda c: pl(c, (-PX * .93, PX * .93), .030, 1.0), Li, lamps=lamps)
        s.p1 = bake(lambda c: pl(c, (-PX, PX), .040, 1.0), L, lamps=[(*q[:4], q[4] * .6) for q in lamps])

        def rp(c):
            for s_ in (-1, 1):
                a, b_ = cam(s_ * PX, RF2), cam(s_ * 1.86, hump(s_ * 1.86) - .02)
                rope(c, [a, ((a[0] + b_[0]) / 2, (a[1] + b_[1]) / 2 + 8), b_], .015 * k, "#d8c090")
                c.drawLine(b_[0] - s_ * 10, b_[1] - 26, b_[0] + s_ * 6, b_[1] + 22, ink("#7a5230", 1, .026 * k))
        s.rp = bake(rp, L)

    def draw(s, S, t, people=None, Lp=None, tint=(1, 1, 1), lamp=1., u1=1., u2=1., hot=0., wind=1., mid=None, amp=1., alt=None):
        k, cam = s.k, s.cam

        def pt(n, al=1.):
            S.put(getattr(s, n), 1, al, tint=tint, lamp=lamp)
            if alt and alt[1] > 0:                     # ночная версия того же слоя
                S.put(getattr(alt[0], n), 1, al * alt[1], lamp=lamp)
        pt("bk")
        pt("p0")
        if mid:
            mid()
        Lq = Lp or s.Li
        if people:
            S.dyn(people, Lq, (cam(-1.45, 0)[0], cam(0, RF2)[1], cam(1.75, 0)[0], cam(0, -.56)[1]))
        pt("fr")
        pt("rp", u2)
        pt("p1")
        s.roofs(S, t, tint, u1, u2, hot, wind)

    def roofs(s, S, t, tint=(1, 1, 1), u1=1., u2=1., hot=0., wind=1.):
        k, cam = s.k, s.cam
        lt = Light(tuple(tuple(a * b for a, b in zip(q, tint)) for q in s.L.amb), s.L.sun if tint[2] > .9 else None, (), [])
        bx = (cam(-PX - .1, 0)[0], cam(0, RF2 + .15)[1], cam(PX + .1, 0)[0], cam(0, RF1 - .36)[1])

        def d(c):
            if u1 > 0:
                a, b = cam(-PX, RF1), cam(PX, RF1)
                tarp(c, (a[0], a[1] - 300 * (1 - u1)), (b[0], b[1] - 300 * (1 - u1)), .06 * k, t, 1.3, .115 * k, "#3f9a92", "#f3e2b4", 5 * wind, dep=.17 * k)
            if u2 > 0:
                a, b = cam(-PX - .03, RF2), cam(PX + .03, RF2)
                tarp(c, (a[0], a[1] - 300 * (1 - u2)), (b[0], b[1] - 300 * (1 - u2)), .05 * k, t, 0., .14 * k, "#f6e8c6", "#c4562f", 7 * wind, hot=hot, blocks=7, dep=.20 * k)
        S.dyn(d, lt, bx)


def flask(c, x, y, s, a=0., u=None, t=0., col="#7f9160"):
    """Фляга: x, y — середина, s — диаметр; u — уровень воды в разрезе."""
    c.save()
    c.translate(x, y)
    c.rotate(a)
    r = s / 2
    c.drawRect(skia.Rect.MakeLTRB(-.13 * s, -.68 * s, .13 * s, -.40 * s), ink("#8f9aa2"))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-.19 * s, -.80 * s, .19 * s, -.60 * s), .05 * s, .05 * s), ink("#3a4248"))
    c.drawOval(skia.Rect.MakeLTRB(-r, -r, r, r), ink("#000", shader=lin((-r, -r), (r, r), [mul(col, 1.3), col, mul(col, .55)])))
    c.drawPath(poly(cr([(-r * .96, -r * .3), (-r * .2, r * .10), (r * .96, r * .02)], 8), False), ink("#8a5a34", 1, .085 * s))
    if u is not None:
        q = r * .80
        o = skia.Path()
        o.addOval(skia.Rect.MakeLTRB(-q, -q, q, q))
        c.drawPath(o, ink("#e9f3f6"))
        c.save()
        c.clipPath(o, skia.ClipOp.kIntersect, True)
        y0 = q - 2 * q * clamp(u) * .90
        c.drawPath(poly([(X, y0 + .03 * s * math.sin(X * .06 + t * 5)) for X in np.linspace(-q, q, 24)] + [(q, q), (-q, q)]), ink("#000", shader=lin((0, y0), (0, q), ["#8fdcf5", "#3a9ccb"])))
        c.restore()
        c.drawPath(o, ink("#3a4248", 1, .035 * s))
    c.drawPath(poly(cr([(-r * .72, -r * .52), (-r * .45, -r * .78), (-r * .1, -r * .88)], 5), False), ink("#ffffff", .5, .045 * s))
    c.restore()


def clock(c, x, y, r, m, col="#0c2a52"):
    """Часы: m — минуты."""
    c.drawCircle(x, y, r, ink("#f6fafc"))
    c.drawCircle(x, y, r, ink(HOT, 1, r * .10))
    for i in range(12):
        a = i * math.pi / 6
        c.drawLine(x + math.cos(a) * r * .74, y + math.sin(a) * r * .74, x + math.cos(a) * r * .86, y + math.sin(a) * r * .86, ink(col, .9, r * .055))
    for a, l_, w in ((m / 720 * 2 * math.pi, .46, .10), (m / 60 * 2 * math.pi, .70, .065)):
        c.drawLine(x, y, x + math.sin(a) * r * l_, y - math.cos(a) * r * l_, ink(col, 1, r * w))
    c.drawCircle(x, y, r * .08, ink("#d8573a"))


def sweat(c, t, x, y, k, T=.7, n=2):
    """Капли пота со лба."""
    for i in range(n):
        v = ((t + i * T / n) % T) / T
        s = -1 if i % 2 else 1
        X, Y = x + s * k * (.10 + .20 * v), y - k * (.10 * v - .42 * v * v)
        c.drawPath(blob([(X, Y - .045 * k), (X - .017 * k, Y), (X, Y + .02 * k), (X + .017 * k, Y)]), ink("#bfeaff", 1 - v * .7))


def plate(c, x, y, v, lab, a=1., col="#ffffff", size=72):
    """Плашка со значением и подписью."""
    if a <= 0:
        return
    w = max(font(BB, size).measureText(v), font(BB, 38).measureText(lab)) + 48
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x, y - size * .98, x + w, y + (54 if lab else 18)), 24, 24)
    c.drawRRect(r, ink("#04101f", .35 * a, blur=10))
    c.drawRRect(r, ink("#0c2a52", .92 * a))
    text(c, v, x + w / 2, y - size * .16, font(BB, size), col, a)
    if lab:
        text(c, lab, x + w / 2, y + 32, font(BB, 38), "#dfe9f5", a)
