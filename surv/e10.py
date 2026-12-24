"""Серия 10 «Дом на Луне»."""
from cave import *
import props

F10 = mk(10, "luna", "Дом на Луне", music=dict(key=2, bpm=72, seed=10, form="ABCA", lead="celesta", arp="vibraphone"), cover=(9, 1.9, ["ДОМ НА ЛУНЕ"], 440, dict(sub=-128, size=128, cam=(0, -120, .95))))
PAL["home"] = dict(COL, coat="#5fa3c4", coat2="#37708f", leg="#44677f", leg2="#2d4759", boot="#f3e2b4", boot2="#c2a266")
REG = {"day": ["#e9e6df", "#b5b1aa", "#6f6c69"], "night": ["#5d6682", "#3a425c", "#20263a"]}
SUNL = Light(((.86, .87, .92), (.46, .47, .55)), sun=(.75, -.6, (1, .97, .90), .42), rim=[(-6, 4, (1, 1, .97), .8, 2)])
DARKL = Light(((.56, .65, .92), (.36, .43, .64)), rim=[(5, 4, (.65, .80, 1), .9, 2)])
PITL = Light(((.78, .77, .84), (.58, .54, .60)), sun=(.1, -1, (1, .95, .86), .18), rim=[(4, 5, (1, .92, .78), .6, 2)])


def space(stars=260, seed=4, band=True):
    """Чёрное небо со звёздами."""
    def ex(c):
        if band:
            c.save()
            c.translate(620, 420)
            c.rotate(-34)
            for i in range(26):
                r = random.Random(i)
                x, y = r.gauss(0, 420), r.gauss(0, 70)
                q = r.uniform(70, 190)
                c.drawOval(skia.Rect.MakeLTRB(x - q, y - q * .45, x + q, y + q * .45), ink(r.choice(["#4a4a86", "#5c4f8a", "#34507e"]), .10, blur=q * .4))
            c.restore()
    s = sky(["#05060f", "#0a0c1c", "#10142a"], [0, .4, 1], extra=ex)
    q = np.random.default_rng(seed)
    P = np.stack([q.uniform(-60, W + 60, stars), q.uniform(-60, H * .8, stars), .9 + 2.5 * q.random(stars) ** 3, q.uniform(.85, 1, stars), q.uniform(.9, 1, stars), np.ones(stars), q.uniform(.35, 1, stars)], 1)
    ph = q.uniform(.3, 1.2, stars), q.uniform(0, 6.3, stars)

    def back(S, t, k=1.):
        S.put(s, .02)
        A = P.copy()
        A[:, 6] *= k * (.72 + .28 * np.sin(t * ph[0] * 2 + ph[1]))
        S.dots(A, add=True, p=.02)
    return back


def earth(c, x, y, r, sh=.35, lights=True):
    """Земля: океан, материки, облака, ночная сторона справа."""
    P = skia.Path()
    P.addCircle(x, y, r)
    c.drawPath(P, ink("#000", shader=lin((x - r, y - r), (x + r, y + r), ["#6fc6f2", "#2f86cc", "#14508e"])))
    c.save()
    c.clipPath(P, skia.ClipOp.kIntersect, True)
    T = lambda u, v: (x + u * r, y - v * r)
    g = lambda Q, col="#6fae5a": c.drawPath(blob([T(*z) for z in Q]), ink("#000", shader=lin(T(-.3, .6), T(.4, -.6), [mul(col, 1.15), col, mul(col, .7)])))
    g([(-.62, .60), (-.36, .80), (.02, .82), (.40, .74), (.66, .56), (.58, .36), (.36, .38), (.26, .22), (.10, .34), (-.10, .30), (-.24, .42), (-.46, .36)], "#7db35c")
    g([(-.30, .24), (-.02, .26), (.20, .14), (.28, -.02), (.16, -.20), (.10, -.48), (-.04, -.58), (-.12, -.36), (-.18, -.10), (-.34, .04)], "#c9a85e")
    g([(-.95, .30), (-.78, .42), (-.70, .14), (-.82, -.12), (-.98, -.2)], "#6fae5a")
    g([(.56, -.24), (.76, -.18), (.84, -.40), (.66, -.52), (.50, -.42)], "#d0a860")
    g([(-.4, -.86), (0, -.80), (.4, -.86), (.3, -1.1), (-.3, -1.1)], "#f2f7fb")
    g([(-.3, .96), (0, .90), (.3, .95), (.2, 1.1), (-.2, 1.1)], "#f2f7fb")
    q = random.Random(4)
    for _ in range(13):                                # облака
        u, v, w = q.uniform(-.8, .7), q.uniform(-.75, .75), q.uniform(.16, .42)
        c.drawPath(poly(cr([T(u - w, v), T(u - w * .3, v + .05), T(u + w * .4, v - .02), T(u + w, v + .06)], 6), False), ink("#ffffff", .62, r * q.uniform(.03, .07), blur=r * .008))
    if sh > 0:                                         # ночь
        c.drawPath(blob([T(1.1 - sh * 1.5, 1.1), T(1.15 - sh * .95, .5), T(1.18 - sh * .75, 0), T(1.15 - sh * .95, -.5), T(1.1 - sh * 1.5, -1.1), T(1.5, -1.2), T(1.5, 1.2)]), ink("#040a1c", .80, blur=r * .075))
        if lights:
            for _ in range(46):
                u, v = q.uniform(.35, .85), q.uniform(-.1, .75)
                if u * u + v * v < .9:
                    c.drawCircle(*T(u, v), r * q.uniform(.006, .014), ink("#ffd98a", .95))
    c.drawCircle(x, y, r, ink("#bfe6ff", .55, r * .05, blur=r * .02))
    c.restore()


def crater(c, x, y, rx, ry, cols, d=1):
    """Кратер: d=1 — солнце справа."""
    o = lambda a, b, dx=0, dy=0: skia.Rect.MakeLTRB(x - rx * a + dx, y - ry * b + dy, x + rx * a + dx, y + ry * b + dy)
    c.drawOval(o(1.10, 1.14, 0, -ry * .02), ink(mul(cols[0], 1.02), .85))
    c.drawOval(o(1., 1.), ink("#000", shader=lin((x - d * rx, y), (x + d * rx, y), [mul(cols[0], .98), mul(cols[1], .92), mul(cols[2], .62)], [0, .45, 1])))
    c.drawOval(o(.62, .58, -d * rx * .10, ry * .12), ink("#000", shader=lin((x - d * rx * .6, y), (x + d * rx * .6, y), [mul(cols[1], 1.05), mul(cols[2], .95)])))


def regolith(c, f, cols, seed=1, y1=None, n=11, foot=None):
    """Лунный грунт: кратеры, камни, крап."""
    r = random.Random(seed)
    X = range(-MX - 40, W + MX + 60, 12)
    y1 = y1 or H + MY
    y0 = min(f(x) for x in X)
    b = poly([(x, f(x)) for x in X] + [(W + MX + 60, y1), (-MX - 40, y1)])
    c.drawPath(b, ink("#000", shader=lin((0, y0), (0, y1), cols)))
    c.save()
    c.clipPath(b, skia.ClipOp.kIntersect, True)
    for i in range(12):
        y = y0 + 20 + i * (y1 - y0) / 12
        c.drawPath(poly(cr([(x, y + 16 * math.sin(x * .006 + i * 1.7)) for x in range(-MX - 60, W + MX + 160, 110)], 5), False), ink(mul(cols[1], .86), .26, r.uniform(14, 34), blur=12))
    for i in range(n):
        u = (i + .5) / n
        s = 24 + 120 * u ** 1.3
        x, y = r.uniform(-80, W + 80), y0 + 34 + (min(y1, H + 60) - y0 - 60) * u ** 1.15
        crater(c, x, y, s * r.uniform(.7, 1.2), s * .30, [mix(q, cols[1], .15 + .3 * u) for q in cols])
    for _ in range(1100):
        x, y = r.uniform(-MX, W + MX), r.uniform(y0, y1)
        c.drawCircle(x, y, r.uniform(.8, 2.8), ink(r.choice([mul(cols[0], 1.08), mul(cols[2], .8)]), r.uniform(.3, .7)))
    for _ in range(26):
        x, y = r.uniform(-MX, W + MX), r.uniform(y0 + 20, min(y1, H + 60))
        s = r.uniform(6, 18)
        c.drawOval(skia.Rect.MakeLTRB(x - s * 2.6, y - s * .1, x + s * .4, y + s * .7), ink("#14151c", .5, blur=2))
        stone_(c, x, y - s * .2, s, r.randrange(99), mul(cols[1], 1.02))
    c.restore()
    c.drawPath(poly([(x, f(x)) for x in X], False), ink(mul(cols[0], 1.08), .95, 5))


def hills(c, YH, cols, seed=2):
    """Дальние пологие горы с резкой тенью."""
    r = random.Random(seed)
    for i, (a, k) in enumerate(((150, .62), (90, .80))):
        f = ground_f(YH - 20 + 34 * i, a * .35, seed + i, 2.2 + i)
        g = lambda x: f(x) - a * .5 * math.exp(-((x - 260 - 520 * i) / 260) ** 2) - a * .4 * math.exp(-((x - 860 + 360 * i) / 200) ** 2)
        X = list(range(-MX - 40, W + MX + 60, 12))
        c.drawPath(poly([(x, g(x)) for x in X] + [(W + MX + 60, YH + 300), (-MX - 40, YH + 300)]), ink("#000", shader=lin((0, YH - a), (0, YH + 90), [mul(cols[0], k), mul(cols[1], k)])))
        for x0 in range(-MX, W + MX, 130):             # тени склонов
            x = x0 + r.uniform(-30, 30)
            q = [(x, g(x)), (x - 60, g(x - 60) + 34), (x - 30, YH + 60), (x + 40, YH + 60)]
            c.drawPath(blob([(float(u), float(v)) for u, v in q]), ink(mul(cols[2], k * .8), .35, blur=8))


def hop(t, x0, x1, t0, t1, n, y, k, h=.55, mood="smile", **kw):
    """Лунная походка: длинные плавные прыжки."""
    u = clamp((t - t0) / (t1 - t0)) * n
    i, v = int(u), u - int(u)
    if u >= n:
        i, v = n - 1, 1.
    g = clamp((v - .14) / .72)
    x = lerp(x0, x1, (i + ss(g)) / n)
    j = h * 4 * g * (1 - g)
    cr_ = pulse(v, 0, .05, .10, .20) + pulse(v, .84, .90, .94, 1.0)
    d = 1 if i % 2 else -1
    fl, fr = (-.10, .0), (.10, .0)
    a = math.sin(math.pi * g)
    p = pose(mood, hip=(0, .61 - .06 * cr_), chest=(.03 + .03 * a, 1.02 - .06 * cr_), head=(.05 + .03 * a, 1.24 - .06 * cr_), hl=(-.22 - .10 * a, .76 + .22 * a), hr=(.26 + .10 * a, .76 + .22 * a), fl=(-.10 - .16 * a * d, .05 * a + .08 * a * (d > 0)), fr=(.10 + .16 * a * d, .05 * a + .08 * a * (d < 0)), tilt=-4 * a, **kw)
    return dict(p, x=x, y=y(x) - j * k)


def dust(S, t, x, y, t0, n=26, seed=1, s=1., col=(.86, .84, .80)):
    """Пыль без воздуха летит дугами и не клубится."""
    v = t - t0
    if 0 < v < 1.9:
        r = random.Random(seed)
        P = []
        for _ in range(n):
            a, q = r.uniform(-2.9, -.25), r.uniform(90, 330) * s
            X, Y = x + math.cos(a) * q * v, y + math.sin(a) * q * v + 190 * v * v
            if Y < y + 6:
                P.append((X, Y, r.uniform(1.8, 5), *col, .9))
        S.dots(P, hard=.7)


# ---------- 1. Две недели ночи ----------
@F10.shot(pre=.5, post=1.3, y=1660, hot=("сто", "двадцать", "семь", "семьдесят", "три", "две", "недели"), grade=dict(vig=.36, sat=1.06, bloom=.5))
def hook(E):
    G, k, X = 1330, 330, 420
    f = lambda x: G + 12 * math.sin(x * .006 + 1)
    sp = space(260, 4)
    gd, gn = [bake(lambda c, q=q: (hills(c, 1130, REG[q]), regolith(c, lambda x: 1170 + 10 * math.sin(x * .008), REG[q], 6)), None) for q in ("day", "night")]
    ea = bake(lambda c: earth(c, 800, 560, 104, .30), None)
    t_p, t_7, t_n, t_m, t_3, t_i, t_d, t_2, t_w = E.w("плюс"), E.w("двадцать"), E.w("ночью"), E.w("минус"), E.w("семьдесят"), E.w("и"), E.w("длится"), E.w("две"), E.w("недели")
    ng = lambda t: seg(t, t_n - .15, t_n + .75, eio)       # тень накрывает справа налево

    def fn(t):
        sh = .007 * math.sin(t * 52)
        a = pose("smile", hr=(.36, 1.20), hl=(-.14, .66), chest=(.01, 1.03), head=(.03, 1.255), tilt=6, lx=.8, ly=.6)
        w = pose("cold", hr=(.22, 1.14 + .01 * math.sin(t * 9)), hl=(-.14, .66), tilt=-2, eye=.6)
        c_ = pose("cold", hip=(sh, .60), chest=(.01 + sh, 1.00), head=(.03 + sh, 1.215), hr=(-.04, .93), hl=(.13, .90), fl=(-.10, 0), fr=(.10, 0))
        p = keys(t, (t_p + .2, a), (t_7 + .3, w), (t_n + .1, w), (t_n + .6, c_), (99, c_))
        return alive(dict(p, x=X, y=f(X) + 6), t, 3)
    E.sfx("amb_room", 0, -20, dur=E.d + 1, fade=(.4, .7))
    E.sfx("shine", t_p, -18)
    E.sfx("whoosh_l", t_n - .1, -10, rate=.6)
    E.sfx("amb_howl", t_n + .3, -20, dur=E.d - t_n + .8, fade=(.8, .7))
    for i in range(14):
        E.sfx("tick", t_d - .1 + i * .085, -17, rate=.9 + .02 * i)
    ttl = title_over("дом на луне", y=290)

    def over(c, t):
        ttl(c, t)

        def mn(c):                                     # четырнадцать ночей
            n = clamp((t - t_d + .1) / 1.2) * 14
            for i in range(14):
                x, y = 62 + (i % 7) * 76, 74 + (i // 7) * 92
                v = clamp(n - i)
                c.drawCircle(x, y, 28, ink("#0a1c38"))
                c.drawCircle(x, y, 28, ink(INK, .5, 3))
                if v > 0:
                    c.drawCircle(x, y, 28 * back(v, 1.6), ink("#f2f0e6"))
                    c.drawCircle(x + 12, y - 7, 24 * v, ink("#123a6e"))
            text(c, "14 дней", 290, 256, font(BB, 54), HOT, seg(t, t_2 - .1, t_2 + .15))
        card(c, 60, 330, 580, 290, t, t_i - .1, 99, mn)
    E.over = over

    def draw_(S, t):
        n = ng(t)
        S.begin(t, cam_move(t, E.d, (-10, -20, 1.0, 0), (10, 30, 1.08, 0), seed=4))
        sp(S, t)
        S.put(ea, .04)
        S.glow(800, 560, 260, "#6fb8ff", .30, 1.8, .04)
        sun_(S, 210, 560, 62, 1 - .999 * n, "#ffffff", "#fff0c0") if n < 1 else None
        S.put(gd, 1)
        if n > 0:                                      # граница тени
            xe = lerp(W + 330, -330, n)
            A = S.D[..., :3].copy()
            S.put(gn, 1)
            x_ = S.pt(xe, 0)[0]
            m = np.clip((np.arange(W, dtype=np.float32) - x_) / 220 + .5, 0, 1)[None, :, None]
            S.D[..., :3] = (A * (1 - m) + S.D[..., :3] * m).astype(np.uint8)
        nh = seg(t, t_n + .15, t_n + .65)
        Lh = Light(tuple(tuple(lerp(a, b, nh) for a, b in zip(p, q)) for p, q in zip(SUNL.amb, DARKL.amb)), SUNL.sun if nh < .5 else None, (), [SUNL.rim[0] if nh < .5 else DARKL.rim[0]])
        sd = 1 - nh
        S.vec(lambda c: c.drawOval(skia.Rect.MakeLTRB(X - 40, f(X) - 12, X + 330, f(X) + 24), ink("#14151c", .62 * sd + .25, blur=5)))
        S.dyn(lambda c: owl(c, X + 215, f(X) + 18, 170, look=(-.5, .3), lid=max(.3, owl_blink(t)), wear=helm_owl, sq=1 + .02 * math.sin(t * 2) - .06 * nh), Lh, (X + 70, f(X) - 250, X + 360, f(X) + 40))
        man(S, t, fn, k, Lh, "moon", sh=0)
        if nh > 0:                                     # иней
            r = random.Random(3)
            S.vec(lambda c: [c.drawLine(x - 7, y, x + 7, y, ink("#dff2ff", .8 * nh, 2)) or c.drawLine(x, y - 7, x, y + 7, ink("#dff2ff", .8 * nh, 2)) for x, y in [(X + r.uniform(-90, 110), f(X) - r.uniform(60, 470)) for _ in range(22)]])

        def th(c):
            a = pulse(t, t_p - .15, t_p + .05, t_i - .2, t_i)
            if a > 0:
                v = 127 * seg(t, t_p - .1, t_7 + .2, eo) if t < t_n + .2 else lerp(127, -173, seg(t, t_n + .2, t_3 + .2, eio))
                x, y = 672, 1040
                cl = pal(["#6fc4ff", "#a9e0ff", "#ffd35e", "#ff7a3a", "#ff4a2a"], (v + 173) / 300)
                thermo(c, x, y, 330, v, -180, 135, col=cl, a=a)
                plate(c, x + 52, y - 150, f"{'+' if v > .5 else '−' if v < -.5 else ''}{abs(v):.0f}°", "", a, cl, 84)
        S.vec(th)
        fl = seg(t, t_7 - .2, t_7 + .3) * (1 - seg(t, t_n, t_n + .3))
        if fl > 0:
            sweat(S.c, t, X + 40, f(X) - 1.30 * k, k * .5) if False else None
    return draw_


# ---------- 2. Яма ----------
@F10.shot(pre=.5, post=1.1, tr=.7, how="dark", y=1690, hot=("ямы", "плюс", "семнадцать", "туда"), grade=dict(vig=.38, sat=1.06, bloom=.55))
def pit(E):
    G, k, DY = 1010, 262, 560
    XA, XB = 640, 1010                                     # края ямы
    sp = space(240, 6)
    f = lambda x: G + 9 * math.sin(x * .008) + 5 * math.sin(x * .021)
    ea = bake(lambda c: earth(c, 250, 380, 86, .30), None)
    hl = bake(lambda c: hills(c, G - 60, REG["day"], 5), None)
    wl = lambda s, y: (XA if s < 0 else XB) + s * (26 * math.sin(y * .008 + s) + 14 * math.sin(y * .021) + 60 * clamp((y - G) / 900))

    def gr(c):
        C_ = REG["day"]
        Y = np.arange(G - 10, 2760, 26)
        for s in (-1, 1):
            E_ = [(wl(s, y), float(y)) for y in Y]
            E_[0] = (E_[0][0], f(E_[0][0]))
            xo = -MX - 40 if s < 0 else W + MX + 40
            X = list(range(-MX - 40, int(E_[0][0]), 14)) if s < 0 else list(range(W + MX + 40, int(E_[0][0]), -14))
            P = [(xo, 2760)] + [(x, f(x)) for x in X] + E_
            b = poly(P)
            c.drawPath(b, ink("#000", shader=lin((0, G), (0, 2500), [C_[0], C_[1], "#7f7a7c", "#5f5760", "#4a4250"], [0, .06, .25, .6, 1])))
            c.save()
            c.clipPath(b, skia.ClipOp.kIntersect, True)
            r = random.Random(6 + s)
            for i in range(17):                        # слои лавы
                y = G + 60 + i * 104
                c.drawPath(poly(cr([(x, y + 10 * math.sin(x * .012 + i)) for x in range(-MX - 60, W + MX + 160, 90)], 5), False), ink(r.choice(["#5f5a60", "#9a948f", "#4a444e"]), .45, r.uniform(8, 26), blur=2))
            for _ in range(60):
                x, y = r.uniform(-MX, W + MX), r.uniform(G + 60, 2600)
                q = r.uniform(24, 90)
                c.drawPath(poly([(x + math.cos(a) * q * r.uniform(.6, 1.2), y + math.sin(a) * q * r.uniform(.3, .7)) for a in sorted(r.uniform(0, 6.28) for _ in range(5))]), ink(r.choice(["#8a8488", "#5a535c"]), .28))
            for _ in range(700):
                c.drawCircle(r.uniform(-MX, W + MX), r.uniform(G, 2700), r.uniform(1, 2.6), ink(r.choice([C_[0], "#3a3440"]), .45))
            c.restore()
            c.drawPath(poly(E_, False), ink("#d8cfc0", .75, 6))
            c.drawPath(poly([(x, f(x)) for x in X] + [E_[0]], False), ink("#ffffff", .9, 6))
        r = random.Random(3)
        for x, s in ((120, 60), (380, 42)):
            crater(c, x, G + 46, s, s * .26, C_)
    g = bake(gr, None, box=(-MX, G - 60, W + MX, H + MY + DY + 40))

    def bk(c):                                         # дальняя стена колодца
        c.drawRect(skia.Rect.MakeLTRB(XA - 200, G - 12, XB + 160, 2760), ink("#000", shader=lin((0, G), (0, 2400), ["#a8a39c", "#5d565c", "#3c3440", "#6a4a3c", "#a06a40"], [0, .18, .45, .78, 1])))
        r = random.Random(9)
        for i in range(26):
            y = G + 24 + i * 66
            c.drawPath(poly(cr([(x, y + 9 * math.sin(x * .02 + i)) for x in range(XA - 200, XB + 220, 60)], 5), False), ink("#2a2430", .28, r.uniform(5, 16)))
    b = bake(bk, None, box=(XA - 220, G - 30, XB + 180, H + MY + DY + 40))
    t_l, t_y, t_g, t_p, t_17, t_t, t_m, t_i = E.w("луне"), E.w("ямы"), E.w("где"), E.w("плюс"), E.w("семнадцать"), E.w("туда"), E.w("мы"), E.w("идем")
    XE = 560
    tj = t_i + .05

    def fn(t):
        if t < t_y + .35:
            p = hop(t, -300, XE, -.7, t_y + .30, 3, f, k, .46)
        else:
            lk = pose("wow", hip=(-.03, .58), chest=(.08, .98), head=(.18, 1.18), hr=(.10, .52), hl=(-.10, .56), tilt=-18, ly=-1, lx=.6)
            st = pose("smile", hr=(.24, .74), hl=(-.14, .66), tilt=2, lx=.6)
            p = dict(keys(t, (t_y + .35, st), (t_y + .7, lk), (t_t - .1, lk), (t_t + .25, st), (tj - .22, st), (tj, pose("focus", hip=(-.02, .50), chest=(.05, .90), head=(.10, 1.10), hr=(-.10, .62), hl=(-.30, .70), tilt=-8)), (tj + .25, pose("grin", hr=(.36, 1.40), hl=(-.34, 1.36), chest=(0, 1.05), head=(0, 1.28), fl=(-.16, .10), fr=(.16, .06), tilt=4, ly=-.6)), (99, pose("grin", hr=(.36, 1.40), hl=(-.34, 1.36), chest=(0, 1.05), head=(0, 1.28), fl=(-.16, .10), fr=(.16, .06), tilt=4, ly=-.6))), x=XE, y=f(XE))
            v = max(0, t - tj)
            if v > 0:
                p["x"] = XE + 236 * min(1, v / 1.0)
                p["y"] = f(XE) - 330 * v + 300 * v * v
        return alive(dict(p), t, 3)
    for i in range(3):
        E.sfx("step_snow", max(0, -.7 + (t_y + 1.0) * (i + 1) / 3 - .1), -14, rate=.6)
    E.sfx("amb_room", 0, -20, dur=E.d + 1, fade=(.4, .7))
    E.sfx("whoosh_l", t_g - .1, -14, rate=.7)
    E.sfx("amb_fire", t_g + .2, -27, dur=2.2, fade=(.6, .8)) if False else None
    E.sfx("shine", t_17, -15)
    E.sfx("whoosh_leaf", tj, -14, rate=.6)

    def draw_(S, t):
        u = pulse(t, t_g - .35, t_g + .55, t_17 + .55, t_t + .25)
        u = ss(u)
        S.begin(t, Cam2(lerp(0, 110, u) + 5 * wob(t, 1, .12) + 60 * seg(t, t_t, E.d), lerp(-40, DY, u) + 90 * seg(t, tj, E.d) + 5 * wob(t, 2, .1), 1.0 + .03 * seg(t, 0, E.d)))
        sp(S, t)
        S.put(ea, .04)
        S.glow(250, 380, 210, "#6fb8ff", .28, 1.8, .04)
        S.put(hl, .30)
        S.put(b, .97)
        S.glow(825, 2300, 760, "#ffb060", .62, 1.7)
        S.glow(825, 1900, 420, "#ff9a4a", .30, 1.8)
        q = {**P0, **fn(t)}

        def falling():
            man(S, t, fn, k, PITL if t > tj + .8 else SUNL, "moon", sh=0)
        ox = lerp(-420, XE - 118, clamp((t + .7) / (t_y + 1.0)))
        oh = abs(math.sin(clamp((t + .7) / (t_y + 1.0)) * math.pi * 4)) * 70
        to = tj + .30
        v = max(0, t - to)
        ox2, oy = ox + 330 * min(1, v / 1.1), f(ox) + 8 - oh - 300 * v + 260 * v * v
        ow = lambda: S.dyn(lambda c: owl(c, ox2, oy, 140, look=(.8, -.6 if t > t_y else .2), lid=max(.3, owl_blink(t)), wear=helm_owl, wing=.8 * seg(t, to, to + .2)), SUNL, (ox2 - 150, oy - 220, ox2 + 150, oy + 30))
        if t > tj + .50:                               # уже ниже края
            falling()
        if t > to + .55:
            ow()
        S.put(g, 1)
        if t <= tj + .50:
            S.vec(lambda c: c.drawOval(skia.Rect.MakeLTRB(q["x"] - 200, f(min(XE, q["x"])) - 9, q["x"] + 30, f(min(XE, q["x"])) + 18), ink("#14151c", .55 * (1 - seg(t, tj, tj + .2)), blur=5)))
            falling()
        if t <= to + .55:
            ow()
        for i in range(3):
            t0 = -.7 + (t_y + 1.0) * (i + 1) / 3 - .05
            dust(S, t, lerp(-300, XE, (i + 1) / 3), f(300) + 4, t0, 22, i)
        dust(S, t, XE, f(XE) + 4, tj, 34, 9, 1.2)

        def an(c):
            a = pulse(t, t_p - .15, t_p + .1, t_t - .1, t_t + .2)
            if a > 0:
                x, y = 760, 1790
                thermo(c, x, y, 230, 17 * seg(t, t_p - .1, t_17 + .3), -20, 40, col="#7fe0a8", a=a)
                plate(c, x + 44, y - 80, "+17°", "всегда", a, "#8ff0b8", 92)
        S.vec(an)
        for i in range(24):                            # пылинки в тёплом свете
            r = random.Random(i)
            S.dots([(r.uniform(XA + 20, XB - 20), G + 200 + (r.uniform(0, 1300) - 16 * t) % 1300, r.uniform(1.6, 3.6), 1, .84, .6, .5)], add=True) if u > .05 else None
    return draw_


# ---------- 3. Сто метров вниз ----------
@F10.shot(pre=.5, post=1.2, tr=.7, how="mix", y=1690, hot=("сто", "шесть", "меньше", "нет", "помогает"), grade=dict(vig=.44, sat=1.06, bloom=.5))
def fall(E):
    k = 330
    TH_ = 1500
    t_g, t_m, t_nb, t_v, t_6, t_mn, t_s, t_k, t_vz, t_n, t_p = E.w("глубина"), E.w("метров"), E.w("не"), E.w("весишь"), E.w("шесть"), E.w("меньше"), E.w("сова"), E.w("крыльями"), E.w("воздуха"), E.w("нет"), E.w("помогает")

    def wall(c, s, seed, x0, cols, amp):
        """Полоса стены колодца, замкнутая по высоте."""
        r = random.Random(seed)
        ph = [r.uniform(0, 6.28) for _ in range(3)]
        g = lambda y: x0 + s * amp * (math.sin(2 * math.pi * y / TH_ + ph[0]) + .5 * math.sin(6 * math.pi * y / TH_ + ph[1]) + .3 * math.sin(14 * math.pi * y / TH_ + ph[2]))
        Y = np.linspace(0, TH_, 90)
        xo = -MX - 40 if s < 0 else W + MX + 40
        b = poly([(xo, 0)] + [(g(y), float(y)) for y in Y] + [(xo, TH_)])
        c.drawPath(b, ink("#000", shader=lin((xo, 0), (x0, 0), [cols[2], cols[1], cols[0]])))
        c.save()
        c.clipPath(b, skia.ClipOp.kIntersect, True)
        for i in range(15):                            # пласты
            y = (i + .5) * TH_ / 15
            c.drawPath(poly(cr([(x, y + 9 * math.sin(x * .02 + i)) for x in np.linspace(min(xo, x0) - 60, max(xo, x0) + 60, 7)], 5), False), ink(r.choice([mul(cols[2], .7), mul(cols[0], 1.05)]), .42, r.uniform(8, 30)))
        for _ in range(24):
            x, y, q = r.uniform(min(xo, x0), max(xo, x0)), r.uniform(80, TH_ - 80), r.uniform(26, 76)
            c.drawPath(poly([(x + math.cos(a) * q * r.uniform(.6, 1.2), y + math.sin(a) * q * r.uniform(.4, .8)) for a in sorted(r.uniform(0, 6.28) for _ in range(5))]), ink(r.choice([cols[0], cols[2]]), .30))
        c.restore()
        c.drawPath(poly([(g(y), float(y)) for y in Y], False), ink(mul(cols[0], 1.25), .8, 6))
    bx = (-MX - 60, 0, W + MX + 60, TH_)
    far = bake(lambda c: (c.drawRect(skia.Rect.MakeLTRB(-MX - 60, 0, W + MX + 60, TH_), ink("#443c48")), wall(c, -1, 31, 330, ("#6b6068", "#584e58", "#463d48"), 40), wall(c, 1, 32, 760, ("#6b6068", "#584e58", "#463d48"), 40)), None, box=bx)
    nr = bake(lambda c: (wall(c, -1, 41, 150, ("#a39a98", "#7d747a", "#544c58"), 34), wall(c, 1, 42, 930, ("#a39a98", "#7d747a", "#544c58"), 34)), Light(((.76, .73, .79), (.76, .73, .79))), box=bx)
    dep = lambda t: 100 * seg(t, .1, E.d - .3, lambda x: x)

    def fn(t):
        w = math.sin(t * 1.5)
        a = pose("scared", hr=(.38, 1.20 + .05 * w), hl=(-.38, 1.14 - .05 * w), chest=(0, 1.02), head=(.02, 1.245), fl=(-.18, .06 + .03 * w), fr=(.16, .12 - .03 * w), tilt=-6, ly=-1)
        b = pose("grin", hr=(.40, 1.02 + .06 * w), hl=(-.40, .98 - .06 * w), chest=(0, 1.03), head=(.02, 1.255), fl=(-.20, .10 + .04 * w), fr=(.18, .02 - .02 * w), tilt=4)
        o = pose("smile", hr=(.30, .84 + .03 * w), hl=(-.34, .90 - .05 * w), chest=(0, 1.03), head=(.02, 1.25), fl=(-.18, .10 + .03 * w), fr=(.16, .03), tilt=-2, lx=1, ly=-.1)
        p = keys(t, (t_nb + .1, a), (t_nb + .6, b), (t_s - .1, b), (t_s + .3, o), (99, o))
        return alive(dict(p, x=390 + 16 * w, y=1120 + 20 * math.sin(t * 1.1), rot=5 * math.sin(t * .9)), t, 4)
    fp = lambda t: pulse(t, t_s - .1, t_s + .1, t_p + .1, t_p + .5)
    E.sfx("amb_room", 0, -18, dur=E.d + 1, fade=(.4, .7))
    E.sfx("pop", t_v - .2, -15)
    E.sfx("shine", t_mn, -18)
    for i in range(18):
        x = t_s + i * .17
        if x < t_p + .1:
            E.sfx("whoosh_leaf", x, -17, rate=1.7, pan=.35)
    E.sfx("owl_hoot", t_p + .5, -11, pan=.35, rate=.85)

    def over(c, t):
        d = dep(t)
        x, y0, y1 = 86, 470, 1190                      # глубиномер
        a = seg(t, .3, .6)
        c.drawLine(x, y0, x, y1, ink("#0b1626", .7 * a, 16))
        c.drawLine(x, y0, x, y1, ink(INK, .95 * a, 6))
        for i in range(11):
            y = lerp(y0, y1, i / 10)
            c.drawLine(x, y, x + (34 if i % 5 == 0 else 18), y, ink(INK, .95 * a, 5))
        y = lerp(y0, y1, d / 100)
        c.drawPath(poly([(x + 14, y), (x + 50, y - 24), (x + 50, y + 24)]), ink(HOT, a))
        plate(c, x + 58, y + 26, f"{d:.0f} м", "", a, HOT, 62)

        def sc(c):                                     # весы: Земля и Луна
            u = seg(t, t_6 - .15, t_mn + .1, eio)
            v = lerp(72, 12, u)
            c.drawCircle(92, 92, 50, ink("#2f86cc" if u < .5 else "#d8d6d0"))
            if u < .5:
                c.drawPath(blob([(62, 84), (84, 58), (116, 66), (108, 92), (88, 108)]), ink("#7db35c"))
            else:
                for q in ((78, 78, 13), (108, 100, 10), (84, 116, 8)):
                    c.drawCircle(*q, ink("#a9a6a0"))
            text(c, "на Земле" if u < .5 else "на Луне", 262, 106, font(BB, 48), INK)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(46, 168, 374, 300), 26, 26), ink("#e9f1f8"))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(74, 188, 346, 280), 14, 14), ink("#1c2f1f"))
            text(c, f"{v:.0f} кг", 210, 258, font(BB, 76), "#9af27a")
        card(c, 600, 330, 420, 330, t, t_v - .3, t_s - .05, sc)
        if t > t_n:
            tag(c, "воздуха нет", 760, 700, t, t_n - .1, size=60, col="#ff9a7a")
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (0, 0, 1.03, 0), (0, 0, 1.03, 0), seed=5))
        y = 300 * t + 200
        for q, v, p in ((far, .55, .5), (nr, 1.0, 1.)):
            o = -((y * v) % TH_)
            for j in range(3):
                S.put(q, 1, dy=o + j * TH_ - MY)
            if q is far:
                S.vec(lambda c: c.drawRect(skia.Rect.MakeLTRB(-MX, -MY, W + MX, H + MY), ink("#000", .55, shader=lin((0, 0), (0, H), ["#141220", "#2a2028", "#7a4a30"], [0, .5, 1]))))
        S.glow(540, 2050, 900, "#ffb060", lerp(.35, .85, dep(t) / 100), 1.7)
        S.glow(540, -120, 640, "#dfe8ff", lerp(.55, .10, dep(t) / 100), 1.7)
        man(S, t, fn, k, PITL, "moon", sh=0)
        q = fp(t)
        x, yo = 760 - 10 * math.sin(t * 1.3), 1040 + 24 * math.sin(t * 1.1 + 1)
        if q > .05:
            S.dyn(lambda c: owl_fly(c, x, yo - 70, 176, t * 4.6 * 1., 4 * math.sin(t * 9), look=(-.2, -.3), wear=helm_owl), PITL, (x - 240, yo - 330, x + 240, yo + 130))
            S.vec(lambda c: [c.drawArc(skia.Rect.MakeLTRB(x + s * 150 - 46, yo - 100 - 46, x + s * 150 + 46, yo - 100 + 46), 20 if s > 0 else 100, 60, False, ink("#ffffff", .55 * q * abs(math.sin(t * 14)), 6)) for s in (-1, 1)])
        else:
            a = seg(t, t_p + .3, t_p + .6) if t > t_s else 0
            S.dyn(lambda c: owl(c, x, yo + 60, 196, look=(-.7, -.2 if a else .2), lid=lerp(max(.3, owl_blink(t)), .75, a), wear=helm_owl, tilt=8 * math.sin(t * .9), wing=.25 * (1 - a), sleep=0), PITL, (x - 170, yo - 230, x + 170, yo + 90))
        r = random.Random(4)
        S.dots([(r.uniform(150, 930), (r.uniform(0, H) - 300 * t * r.uniform(.7, 1.2)) % H, r.uniform(1.6, 3.8), 1, .92, .8, .5) for _ in range(40)], add=True)
    return draw_


# ---------- 4. Чертёж ----------
PL = dict(k=150, ox=540, oy=1240)
RI, RO = 2.15, 3.0


@F10.shot(pre=.75, post=.6, tr=.7, how="paper", y=1538, grade=dict(vig=.5, sat=1.05, bloom=.25, bth=.75), hot=("надувной", "толстый", "панцирь"))
def blueprint(E):
    cam = Cam(0, 0, PL["k"], ox=PL["ox"], oy=PL["oy"])
    k = cam.k
    t_n, t_k, t_t, t_p, t_l, t_py = E.w("надувной"), E.w("купол"), E.w("толстый"), E.w("панцирь"), E.w("лунной"), E.w("пыли")
    arc = lambda R, h, a0=0, a1=math.pi, n=30: [cam(R * math.cos(a), h * R * math.sin(a)) for a in np.linspace(a0, a1, n)]

    def lines(c):
        L_(c, [cam(-3.3, 0), cam(-1.6, .008), cam(1.6, -.008), cam(3.3, 0)], 3.4)
        L_(c, arc(RI, .92), 4)
        L_(c, arc(RI - .10, .92), 2.2, .7)
        L_(c, arc(RO, .90), 4)
        for a in np.linspace(.35, math.pi - .35, 7):
            L_(c, [cam((RI - .10) * math.cos(a), .92 * (RI - .10) * math.sin(a)), cam(RI * math.cos(a), .92 * RI * math.sin(a))], 2)
        q = [cam(1.75, 0), cam(1.75, 1.45), cam(3.12, 1.45), cam(3.12, 0)]     # шлюз
        L_(c, q, 3)
        L_(c, [cam(2.46, 0), cam(2.46, 1.45)], 2, .6)
        L_(c, [cam(-1.7, .42), cam(-.5, .42)], 3)      # кровать
        L_(c, [cam(-1.7, 0), cam(-1.7, .62)], 3)
        L_(c, [cam(-.5, 0), cam(-.5, .42)], 3)
        for r_ in (.34, .27):                          # окно
            L_(c, [cam(-.55 + r_ * math.cos(a), 1.36 + r_ * math.sin(a)) for a in np.linspace(0, 6.283, 22)], 2.6)

    def dims(c, t):
        a = seg(t, t_n - .1, t_k + .15, lambda x: back(x, 1.2))
        if a > 0:                                      # надувается
            P = poly(arc(RI * min(1.06, a), .92))
            c.drawPath(P, ink(HOT, .16 * min(1, a)))
            h = pulse(t, t_n - .1, t_k, t_t - .1, t_t + .4)
            c.drawPath(poly(arc(RI * min(1.06, a), .92), False), ink(HOT, .35 + .65 * h, 8))
        u = seg(t, t_t - .15, t_p + .35)
        if u > 0:                                      # панцирь заполняется снизу
            O_ = arc(RO, .90) + arc(RI, .92)[::-1]
            c.save()
            c.clipPath(poly(O_), skia.ClipOp.kIntersect, True)
            y = lerp(cam(0, 0)[1], cam(0, RO)[1], u)
            c.drawRect(skia.Rect.MakeLTRB(0, y, W, cam(0, 0)[1]), ink(HOT, .30))
            r = random.Random(5)
            for _ in range(520):
                x_, y_ = r.uniform(40, 1040), r.uniform(cam(0, RO)[1], cam(0, 0)[1])
                if y_ > y:
                    c.drawCircle(x_, y_, r.uniform(1.6, 4.4), ink(HOT, .85))
            c.restore()
            c.drawPath(poly(arc(RO, .90), False), ink(HOT, u, 6))
        v = seg(t, t_p - .1, t_p + .4)
        if v > 0:
            a_ = 2.30
            p0, p1 = cam(RI * math.cos(a_), .92 * RI * math.sin(a_)), cam(RO * math.cos(a_), .90 * RO * math.sin(a_))
            m = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
            for q in (p0, p1):
                arrow(c, [m, q], v, 8, "#ffffff")
            tag(c, "2 м", p1[0] - 34, p1[1] - 56, t, t_p, size=56, col=HOT)
        stick(c, *cam(.55, 0), k * 1.02, 1.62, u=seg(t, 2.5, 3.1), arm=[(.11, 1.10), (.22, .80)])
        w = seg(t, 2.8, 3.3)
        if w > 0:
            text(c, "шлюз", *cam(2.44, .60), font(BB, 38), INK, w)
    sf = blueprint_scene(E, lines, dims, "ДОМ НА ЛУНЕ", view="в разрезе", b=2.9)
    E.sfx("airlock", t_n - .1, -15)
    E.sfx("dig", t_p - .1, -14)
    return sf


# ---------- 5. Робот печатает ----------
def moon3():
    M = Maket()
    q = random.Random(4)
    g = M.part("ground")
    CR = [(1.9, -1.5, .34), (-2.0, 1.4, .42), (2.1, 1.3, .26), (-1.9, -1.7, .22)]

    def gz(x, y):
        z = .02 * math.sin(x * 3) * math.cos(y * 2.6) - .22 * (abs(x / 2.75) ** 10 + abs(y / 2.4) ** 10)
        for a, b, r in CR:
            d = math.hypot(x - a, y - b) / r
            z += -.12 * math.exp(-(d * 1.3) ** 4) + .05 * math.exp(-((d - 1.05) / .25) ** 2)
        return z
    g.surf(lambda u, v: (lerp(-2.75, 2.75, u), lerp(-2.4, 2.4, v), gz(lerp(-2.75, 2.75, u), lerp(-2.4, 2.4, v))), 44, 38, "snow", "#c9c5bd")
    d = M.part("dome")
    R = 1.12
    rib = lambda u: 1 + .028 * abs(math.sin(math.pi * u * 14)) ** .6
    d.surf(lambda u, v: (R * rib(u) * math.cos(2 * math.pi * u) * math.cos(v * math.pi / 2 * .985), R * rib(u) * math.sin(2 * math.pi * u) * math.cos(v * math.pi / 2 * .985), 1.02 * R * math.sin(v * math.pi / 2)), 84, 14, None, "#f3f5f7")
    d.surf(lambda u, v: (R * 1.035 * math.cos(2 * math.pi * u) * math.cos(.32 + .14 * v), R * 1.035 * math.sin(2 * math.pi * u) * math.cos(.32 + .14 * v), 1.05 * R * math.sin(.32 + .14 * v)), 60, 2, None, "#f0913a")
    NR, NA = 13, 10
    RO_ = 1.50
    for j in range(NR):
        a = (j + .3) / NR * math.pi / 2 * 1.0
        rr, z = RO_ * math.cos(a), 1.02 * RO_ * math.sin(a)
        m = max(5, int(44 * rr / RO_))
        for s in range(NA):
            p = M.part(f"s{j}_{s}")
            n0, n1 = int(m * s / NA), int(m * (s + 1) / NA)
            for i in range(n0, n1):
                b0, b1 = 2 * math.pi * i / m, 2 * math.pi * (i + 1.06) / m
                p.log((rr * math.cos(b0), rr * math.sin(b0), z), (rr * math.cos(b1), rr * math.sin(b1), z), .108, .108, n=8, t="snow", col=mul("#a39e97", q.uniform(.90, 1.08)), caps=(None, None), wire=False)
    cp = M.part("cap")
    cp.surf(lambda u, v: (.30 * v * math.cos(2 * math.pi * u), .30 * v * math.sin(2 * math.pi * u), 1.02 * RO_ + .06 - .10 * v * v), 20, 4, "snow", "#a39e97")
    b = M.part("robot")
    x = 2.16
    b.box(x - .26, -.20, .14, .52, .40, .20, None, "#f3f5f7")
    b.box(x - .20, -.15, .34, .40, .30, .10, None, "#e98a3a")
    for u in (-.20, .20):
        for v in (-1, 1):
            b.log((x + u, v * .20, .11), (x + u, v * .29, .11), .11, .11, n=14, t=None, col="#3a4249", caps=(None, None))
            m = 14
            c0 = np.array([x + u, v * .291, .11])
            T = [[c0, c0 + [.11 * math.cos(2 * math.pi * i / m), 0, .11 * math.sin(2 * math.pi * i / m)], c0 + [.11 * math.cos(2 * math.pi * (i + 1) / m), 0, .11 * math.sin(2 * math.pi * (i + 1) / m)]] for i in range(m)]
            b.tri(np.array(T), np.tile([0., v, 0], (m, 3, 1)), np.zeros((m, 3, 2)), None, "#8f9aa4", 700)
    b.log((x, 0, .44), (x, 0, 2.02), .045, .040, n=10, t=None, col="#8f9aa4", caps=(None, None))
    b.box(x - .07, -.07, 1.96, .14, .14, .14, None, "#e98a3a")
    return M.seal(), NR, NA, RO_


@F10.shot(pre=1.0, post=1.9, tr=0, how="cut", y=1562, hot=("робот", "радиации", "камней"), grade=dict(vig=.5, sat=1.05, bloom=.4, bth=.72))
def model(E):
    M, NR, NA, RO_ = moon3() if not eng.DRY else (None, 13, 10, 1.5)
    bp = F10.build(3)
    pap, pap0 = paper_bake(5, ("#235a99", "#153f75", "#0b2647")), paper_bake()
    t_p, t_pc, t_r, t_z, t_ra, t_k, t_n = E.w("панцирь"), E.w("печатает"), E.w("робот"), E.w("закроет"), E.w("радиации"), E.w("камней"), E.w("неба")
    ta, tb = t_p - .05, t_ra - .25                         # печать
    prog = lambda t: clamp((t - ta) / (tb - ta))
    E.sfx("whoosh_l", .05, -14)
    E.sfx("airlock", .30, -14)
    E.sfx("servo", ta, -14)
    for i in range(7):
        E.sfx("servo", ta + i * (tb - ta) / 7, -17 - i % 2, rate=.9 + .06 * i, pan=.3 * (-1) ** i)
    E.sfx("shine", tb + .05, -16)
    E.sfx("amb_wind", t_ra - .1, -20, dur=1.0, fade=(.2, .5), rate=1.6)
    tm = t_k + .35
    E.sfx("whoosh_l", tm - .45, -14, rate=1.3)
    E.sfx("stone", tm, -3)
    E.sfx("thump", tm, -8)
    E.sfx("amb_room", 0, -30, dur=E.d + 1, fade=(.3, .5))

    def draw_(S, t):
        v = seg(t, .05, .95, eio)
        w = seg(t, tb, tb + .8, eio)
        yw = lerp(0, 24, v) + 30 * seg(t, .9, E.d, lambda x: x)
        k = lerp(lerp(PL["k"], 172, v), 184, w)
        S.begin(t, Cam2(0, 0, 1))
        S.put(pap0, 1)
        S.put(pap, 1, v)
        M.cam(yw, lerp(0, 24, v), k, 540, lerp(PL["oy"], 945, v), (0, 0, lerp(0, .62, v)))
        M.P["ground"].al = seg(t, .3, .8)
        inf = spring(t - .35, 1.7, .5) if t > .35 else 0
        M.P["dome"].al = seg(t, .25, .4)
        M.P["dome"].sc = max(.02, min(1.08, inf))
        n = prog(t) * NR * NA
        for j in range(NR):
            for s in range(NA):
                i = j * NA + s
                p = M.P[f"s{j}_{s}"]
                p.al = clamp(n - i)
                p.off = np.array([0, 0, .10 * (1 - clamp(n - i))])
        M.P["cap"].al = clamp((prog(t) - .97) * 34)
        th = 360 * (n / NA)                            # робот едет вокруг вместе с соплом
        M.P["robot"].al = seg(t, .55, .85)
        M.P["robot"].rot = np.array([0., 0., th])
        al = 1 - seg(t, 0, .35)
        if al > 0:
            S.vec(lambda c: (c.saveLayerAlpha(None, int(255 * al)), bp.lines(c, 99.), bp.dims(c, 99.), c.restore()))
        M.draw(S, floor=None, amb=((.70, .74, .84), (.36, .37, .44)), sun=(.74, .71, .64))

        def an(c):
            text(c, "МАКЕТ", 90, 232, font(BB, 62), "#ffffff", v, al="l")
            if ta < t < tb + .15:                      # стрела и сопло
                j = min(NR - 1, n / NA)
                a = (j + .3) / NR * math.pi / 2
                R_ = RO_ * math.cos(a)
                b = math.radians(th)
                top = M.pt("ground", (2.16 * math.cos(b), 2.16 * math.sin(b), 2.03))
                noz = M.pt("ground", (R_ * math.cos(b), R_ * math.sin(b), 1.02 * RO_ * math.sin(a) + .14))
                hi = (noz[0], M.pt("ground", (R_ * math.cos(b), R_ * math.sin(b), 2.03))[1])
                for cl, w_ in (("#0b1d36", 17), ("#e98a3a", 11)):
                    c.drawPath(poly([top, hi, noz], False), ink(cl, 1, w_))
                c.drawPath(poly([(noz[0] - 13, noz[1] - 20), (noz[0] + 13, noz[1] - 20), (noz[0] + 5, noz[1] + 4), (noz[0] - 5, noz[1] + 4)]), ink("#3a4249"))
                for i in range(5):
                    u = (t * 5 + i / 5) % 1
                    c.drawCircle(noz[0] + 5 * math.sin(i * 3), noz[1] + 6 + 26 * u, 4.5, ink("#d8d3ca", 1 - u))
            a = seg(t, t_ra - .15, t_ra + .15)
            if a > 0:                                  # радиация отражается
                for i in range(5):
                    b = 2.3 - i * .36
                    h = M.pt("ground", ((RO_ + .12) * math.cos(b) * .9, -.35, (RO_ + .10) * math.sin(b)))
                    d = np.array([math.cos(1.95 - i * .22), -math.sin(1.95 - i * .22)])
                    s = (t * 1.5 + i * .23) % 1
                    P = [(h[0] + d[0] * (330 * (1 - u)) + 13 * math.sin(u * 22 + t * 12) * d[1], h[1] + d[1] * (330 * (1 - u)) - 13 * math.sin(u * 22 + t * 12) * d[0]) for u in np.linspace(clamp(s * 1.3 - .30), clamp(s * 1.3), 16)]
                    c.drawPath(poly(P, False), ink("#b8f06a", .95 * a, 8))
                    g_ = max(0, 1 - abs(s * 1.3 - 1.05) * 7)
                    if g_ > 0:
                        c.drawCircle(h[0], h[1], 30 * g_, ink("#e6ffb0", .8 * g_, 6))
            u = (t - tm + .45) / .45
            h = M.pt("ground", (.62, -.55, RO_ * .92))
            if 0 < u < 1:                              # метеорит
                x, y = lerp(1000, h[0], u), lerp(260, h[1], u)
                c.drawPath(poly([(x - 20, y - 12), (x + 170, y - 176), (x + 18, y + 14)]), ink("#ff9a4a", .8, blur=7))
                stone_(c, x, y, 34, 5, "#8f7a6c")
        S.vec(an)
        q = t - tm
        if 0 < q < 1.1:
            h = M.pt("ground", (.62, -.55, RO_ * .92))
            S.glow(*h, 230, "#ffd9a0", .9 * math.exp(-q * 8), 1.6)
            r = random.Random(3)
            S.dots([(h[0] + math.cos(a) * d_ * q, h[1] + math.sin(a) * d_ * q + 420 * q * q, r.uniform(3, 11), .62, .55, .50, 1 - q / 1.1) for a, d_ in [(r.uniform(-3.0, -.1), r.uniform(120, 620)) for _ in range(34)]], hard=.8)
        S.glow(200, 240, 1500, "#ffdca0", .14, 1.4)
        tick_(S.c, 230, 580, 80, t, tm + .35, w=20)
    return draw_


# ---------- 6. Две двери ----------
def panel(c, x0, y0, x1, y1, col="#e9edf1", r=18):
    R_ = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)
    c.drawRRect(R_, ink("#000", shader=lin((0, y0), (0, y1), [mul(col, 1.03), col, mul(col, .82)])))
    c.drawRRect(R_, ink(mul(col, .62), .9, 4))
    for x, y in ((x0 + 16, y0 + 16), (x1 - 16, y0 + 16), (x0 + 16, y1 - 16), (x1 - 16, y1 - 16)):
        c.drawCircle(x, y, 4.5, ink(mul(col, .55)))


@F10.shot(pre=.5, post=1.3, tr=.7, how="mix", y=1690, hot=("две", "вторую", "первую"), grade=dict(vig=.40, sat=1.08, bloom=.5))
def lock(E):
    k = 360
    G = 1330
    D1, D2 = 300, 800                                      # двери
    TOP = 600
    sp = space(120, 9)
    t_d, t_2, t_v, t_o, t_t, t_z, t_p = E.w("должно"), E.w("две", 1), E.w("вторую"), E.w("открывай"), E.w("только"), E.w("закрыл"), E.w("первую")
    o1 = lambda t: 1 - seg(t, t_z - .30, t_z + .05, ei)     # первая закрывается на «закрыл»
    o2 = lambda t: seg(t, t_p + .45, t_p + .90, eio)
    air = lambda t: seg(t, t_z + .10, t_p + .45, lambda x: x)

    def out(c):                                        # снаружи: дно ямы
        c.drawRect(skia.Rect.MakeLTRB(-MX, -MY, D1, H + MY), ink("#000", shader=lin((0, 0), (0, G), ["#4a4450", "#6b6268", "#8a7f7c"])))
        rock_tex(c, poly([(-MX, -MY), (D1, -MY), (D1, G + 40), (-MX, G + 40)]), -MX, -MY, D1, G, 5, ["#a39a98", "#7d747a", "#544c58", "#38323e"], 40, 9)
        regolith(c, lambda x: G + 6 * math.sin(x * .02), REG["day"], 8, n=6)
    ob = bake(out, PITL.but(rim=[]))

    def hab(c):                                        # панцирь, стены, пол
        c.drawRect(skia.Rect.MakeLTRB(D1 - 34, -MY, W + MX, TOP - 40), ink("#000", shader=lin((0, 0), (0, TOP), ["#8f8a86", "#75706f", "#5d585b"])))
        r = random.Random(5)
        for j in range(11):                            # напечатанные слои панциря
            y = TOP - 58 - j * 62
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(D1 - 34 + 9 * (j % 2), y - 52, W + MX, y + 8), 26, 26), ink("#000", shader=lin((0, y - 52), (0, y + 8), ["#b9b4ad", "#98938d", "#6d6866"])))
        for _ in range(500):
            c.drawCircle(r.uniform(D1 - 20, W + MX), r.uniform(-MY, TOP - 50), r.uniform(1, 3), ink(r.choice(["#dcd7cf", "#4f4a4c"]), .5))
        c.drawRect(skia.Rect.MakeLTRB(D1 - 34, TOP - 44, W + MX, TOP), ink("#f0913a"))
        c.drawRect(skia.Rect.MakeLTRB(D1, TOP, D2, G + 8), ink("#000", shader=lin((D1, 0), (D2, 0), ["#aeb8c2", "#cfd7de", "#a9b4bf"])))
        for i in range(2):
            for j in range(3):
                panel(c, D1 + 60 + i * 200, TOP + 26 + j * 226, D1 + 244 + i * 200, TOP + 232 + j * 226, "#dfe5ea")
        c.drawRect(skia.Rect.MakeLTRB(D2, TOP, W + MX, G + 8), ink("#000", shader=lin((D2, 0), (W, 0), ["#e9d3ae", "#f3dfbd", "#dcc49c"])))
        for j in range(3):
            panel(c, D2 + 60, TOP + 26 + j * 226, W + MX + 40, TOP + 232 + j * 226, "#f3e2c4")
        c.drawRect(skia.Rect.MakeLTRB(D1 - 34, G + 4, W + MX, G + 60), ink("#000", shader=lin((0, G), (0, G + 60), ["#7d8791", "#4a535c"])))
        for i in range(30):
            c.drawLine(D1 - 20 + i * 34, G + 14, D1 - 4 + i * 34, G + 14, ink("#a9b4bf", .8, 5))
        c.drawRect(skia.Rect.MakeLTRB(D1 - 34, G + 60, W + MX, H + MY), ink("#000", shader=lin((0, G + 60), (0, H), ["#6b6667", "#423d44"])))
        for _ in range(420):
            c.drawCircle(r.uniform(D1 - 20, W + MX), r.uniform(G + 70, H + MY), r.uniform(1, 3.4), ink(r.choice(["#a39e99", "#2f2b33"]), .5))
    hb = bake(hab, Light(((.98, .97, .96), (.80, .79, .80))), box=(D1 - 40, -MY, W + MX, H + MY))

    def door(c, x, op, i, col):
        """Подъёмная дверь; op=1 — открыта."""
        y1 = lerp(G + 4, TOP + 64, op)
        c.drawRect(skia.Rect.MakeLTRB(x - 40, TOP - 44, x + 40, TOP + 34), ink("#4a535c"))
        c.drawRect(skia.Rect.MakeLTRB(x - 26, TOP - 20, x + 26, y1), ink("#000", shader=lin((x - 26, 0), (x + 26, 0), [mul(col, 1.15), col, mul(col, .66)])))
        c.drawRect(skia.Rect.MakeLTRB(x - 26, y1 - 20, x + 26, y1), ink("#2a3036"))
        if op < .7:
            for q in range(4):
                y = y1 - 90 - q * 130
                if y > TOP + 60:
                    c.drawRect(skia.Rect.MakeLTRB(x - 26, y, x + 26, y + 22), ink("#ffffff", .35))
        c.drawRect(skia.Rect.MakeLTRB(x - 40, TOP - 44, x + 40, TOP + 34), ink("#59636d"))
        c.drawCircle(x, TOP - 6, 31, ink("#0c2a52"))
        text(c, str(i), x, TOP + 11, font(BB, 48), HOT)

    def fn(t):
        X0, X1 = 90, 560
        te = t_2 + .10
        a = walkto(t, X0 - 260, X1, -.6, te, G + 6, k, sp=.86, mood="smile")
        st = pose("smile", hr=(.22, .72), hl=(-.14, .66), tilt=2, lx=.6)
        no = pose("focus", hr=(.42, 1.06), hl=(-.12, .66), chest=(.03, 1.02), head=(.05, 1.245), tilt=-2, lx=1)
        bk = pose("focus", hr=(.16, .70), hl=(-.40, 1.02), chest=(-.03, 1.02), head=(-.05, 1.245), tilt=2, lx=-1)
        ok = pose("grin", hr=(.24, .74), hl=(-.14, .66), tilt=4, lx=1)
        if t < te:
            return a
        go = seg(t, t_p + .85, E.d + .3, lambda x: x)
        if go > 0:
            return walkto(t, X1, X1 + 260, t_p + .85, E.d + .35, G + 6, k, sp=.86, mood="smile")
        p = keys(t, (te, st), (t_v + .1, st), (t_v + .35, no), (t_t + .1, no), (t_z - .35, bk), (t_z + .2, bk), (t_z + .5, st), (t_p + .5, st), (t_p + .8, ok), (99, ok))
        return alive(dict(p, x=X1, y=G + 6), t, 3)
    E.sfx("amb_room", 0, -20, dur=E.d + 1, fade=(.4, .7))
    steps(E, "step_snow", -170, 560, -.6, t_2 + .10, k, .86, gain=-13)
    for x in (t_2 - .1, t_2 + .12):
        E.sfx("pop", x, -15, rate=1 if x < t_2 else 1.15)
    E.sfx("beep", t_o - .05, -13, rate=.6)
    E.sfx("beep", t_o + .15, -13, rate=.6)
    E.sfx("servo", t_z - .35, -9)
    E.sfx("wood_thud", t_z + .03, -2, rate=.6)
    E.sfx("airlock", t_z + .08, -4)
    E.sfx("beep", t_p + .40, -11, rate=1.3)
    E.sfx("beep", t_p + .52, -11, rate=1.6)
    E.sfx("servo", t_p + .48, -9)

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (-60, -10, 1.0, 0), (60, 20, 1.05, 0), seed=6))
        S.put(ob, 1)
        S.put(hb, 1)
        g = air(t)
        ok = t > t_p + .40
        lc = "#7fe08a" if ok else "#ff5a3a"
        S.dyn(lambda c: door(c, D2, o2(t), 2, "#e2b03a"), Light(((1, 1, 1), (.9, .9, .92))), (D2 - 60, TOP - 60, D2 + 60, G + 20))
        sd = seg(t, t_o - .25, t_o - .05) * (1 - seg(t, t_t + .1, t_t + .4))
        ox = lerp(-160, 694, seg(t, -.4, t_2 + .35, lambda x: x)) + 260 * seg(t, t_p + 1.0, E.d + .3, lambda x: x)
        mv = t < t_2 + .35 or t > t_p + 1.0
        S.dyn(lambda c: owl(c, ox, G + 8 - 20 * abs(math.sin(t * 6)) * mv, 178, look=(1, .3 + .5 * sd) if t < t_t else (-.9, .4), lid=max(.3, owl_blink(t)), wear=helm_owl, wing=(.05, .10 + .75 * sd)), PITL if ox < D1 else Light(((.98, .97, .96), (.78, .78, .82))), (ox - 180, G - 260, ox + 180, G + 30))
        X = fn(t)["x"]
        man(S, t, fn, k, PITL if X < D1 else Light(((.98, .97, .96), (.78, .78, .82)), rim=[(4, 4, (1, .92, .78), .4, 2)]), "moon", sh=.3)
        S.dyn(lambda c: door(c, D1, o1(t), 1, "#d8dee4"), Light(((1, 1, 1), (.9, .9, .92))), (D1 - 60, TOP - 60, D1 + 60, G + 20))
        # лампа и давление
        S.vec(lambda c: (c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(512, TOP + 14, 588, TOP + 48), 14, 14), ink("#2a3036")), c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(520, TOP + 20, 580, TOP + 42), 10, 10), ink(lc))))
        S.glow(550, TOP + 40, 330, lc, .34 + .14 * math.sin(t * 9) * (not ok), 1.7)
        if t > t_z + .05:                              # воздух шипит сверху
            r = random.Random(4)
            P = []
            for i in range(46):
                T = r.uniform(.5, .9)
                v = ((t + r.random() * T) % T) / T
                a = (1 - v) * .5 * seg(t, t_z + .05, t_z + .2) * (1 - seg(t, t_p + .35, t_p + .6))
                x0 = (D1 + 90, D2 - 90)[i % 2]
                P.append((x0 + r.uniform(-1, 1) * (20 + 90 * v), TOP + 30 + 520 * v, 9 + 46 * v, .92, .97, 1, a))
            S.dots(P)

        def an(c):
            a = pulse(t, t_z + .05, t_z + .25, t_p + 1.0, t_p + 1.3)
            if a > 0:
                x0, x1, y = 380, 720, TOP - 150
                R_ = lambda b: skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y, lerp(x0, x1, b), y + 44), 20, 20)
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 - 12, y - 78, x1 + 12, y + 56), 26, 26), ink("#0c2a52", .92 * a))
                text(c, "воздух", (x0 + x1) / 2, y - 22, font(BB, 46), "#ffffff", a)
                c.drawRRect(R_(1), ink("#1d4a80", a))
                c.drawRRect(R_(max(.14, g)), ink(lc if ok else "#8fdcf5", a))
            cross(c, D2, TOP + 330, 70, t, t_o + .0, w=17) if t < t_z - .35 else None
        S.vec(an)
        for i in range(3):
            dust(S, t, 100 + 110 * i, G + 6, .1 + i * .42, 12, i, .7)
    return draw_


# ---------- 7. Сапоги у входа ----------
def moon_boot(c, x, y, s, a=0.):
    c.save()
    c.translate(x, y)
    c.rotate(a)
    c.drawPath(blob([(-.36 * s, -1.0 * s), (.16 * s, -1.0 * s), (.18 * s, -.50 * s), (.58 * s, -.38 * s), (.70 * s, -.12 * s), (.64 * s, 0), (-.42 * s, 0), (-.44 * s, -.4 * s)]), ink("#000", shader=lin((-.3 * s, -s), (.4 * s, 0), ["#f3f5f7", "#cdd5dc", "#8d99a5"])))
    c.drawLine(-.44 * s, -.03 * s, .68 * s, -.03 * s, ink("#3f4a54", 1, .15 * s))
    for i in range(7):
        c.drawLine((-.40 + i * .17) * s, .035 * s, (-.32 + i * .17) * s, .035 * s, ink("#252c33", 1, .06 * s))
    c.drawPath(poly(cr([(-.38 * s, -.86 * s), (-.10 * s, -.90 * s), (.17 * s, -.86 * s)], 5), False), ink("#f0913a", 1, .12 * s))
    for i in range(2):
        c.drawLine(-.40 * s, (-.62 + .2 * i) * s, .16 * s, (-.60 + .2 * i) * s, ink("#8d99a5", .9, .045 * s))
    r = random.Random(5)
    for _ in range(46):                                # пыль на сапоге
        u, v = r.uniform(-.42, .66), -abs(r.gauss(0, .26))
        if v > -.95 and not (u > .2 and v < -.36):
            c.drawCircle(u * s, v * s, r.uniform(.012, .034) * s, ink("#77736f", .75))
    c.restore()


@F10.shot(pre=.5, post=1.3, tr=.7, how="mix", y=1690, hot=("сапоги", "острая", "стекло"), grade=dict(vig=.40, sat=1.08, bloom=.55))
def boots(E):
    G, k = 1330, 372
    t_s, t_o, t_v, t_l, t_p, t_os, t_k, t_st = E.w("сапоги"), E.w("оставь"), E.w("входа"), E.w("лунная"), E.w("пыль"), E.w("острая"), E.w("как"), E.w("стекло")
    Li = Light(((1.0, .95, .88), (.80, .74, .70)), rim=[(-4, 4, (1, .92, .74), .5, 2)])

    def room(c):
        c.drawRect(skia.Rect.MakeLTRB(-MX, -MY, W + MX, G + 10), ink("#000", shader=lin((0, 0), (0, G), ["#dcc49c", "#f0dcb8", "#e3caa0"])))
        for i in range(6):
            for j in range(6):
                panel(c, -150 + i * 236, -120 + j * 244, 66 + i * 236, 104 + j * 244, "#f0dfc0")
        c.drawRect(skia.Rect.MakeLTRB(-MX, 300, 230, G + 10), ink("#cfd7de"))     # дверь шлюза
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-60, 420, 196, G + 40), 40, 40), ink("#e2b03a"))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-60, 420, 196, G + 40), 40, 40), ink("#8a6a1c", 1, 7))
        c.drawCircle(74, 660, 66, ink("#8a6a1c"))
        c.drawCircle(74, 660, 52, ink("#12182a"))
        for i in range(4):
            c.drawPath(poly([(-60 + i * 74, 1190), (-24 + i * 74, 1190), (-54 + i * 74, 1290), (-90 + i * 74, 1290)]), ink("#2a3036", .85))
        c.drawRect(skia.Rect.MakeLTRB(226, 280, 250, G + 10), ink("#7d8791"))
        c.drawRect(skia.Rect.MakeLTRB(-MX, G + 4, W + MX, G + 44), ink("#000", shader=lin((0, G), (0, G + 44), ["#a07a50", "#6b4c30"])))
        c.drawRect(skia.Rect.MakeLTRB(-MX, G + 44, W + MX, H + MY), ink("#000", shader=lin((0, G + 44), (0, H), ["#5d4a44", "#352c34"])))
        for i in range(14):
            c.drawLine(-MX + i * 104, G + 6, -MX + i * 104, G + 42, ink("#4a3420", .7, 4))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(292, G - 12, 640, G + 14), 12, 12), ink("#3f6a78"))     # коврик
        for i in range(24):
            c.drawLine(300 + i * 14, G - 16, 304 + i * 14, G - 4, ink("#5f94a4", 1, 5))
        c.drawRect(skia.Rect.MakeLTRB(700, 560, 1030, 578), ink("#8a5e38"))    # полка
        for i, cl in enumerate(("#5fa3c4", "#e2553a", "#8fae4a")):
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(728 + i * 92, 470, 796 + i * 92, 560), 12, 12), ink(cl))
            c.drawRect(skia.Rect.MakeLTRB(738 + i * 92, 498, 786 + i * 92, 528), ink("#fff3e0"))
    rm = bake(room, Li.but(rim=[]))
    BX = 452
    tb = t_o + .15                                         # поставил
    LX, LY, LR = 548, 580, 258

    def fn(t):
        X = 760
        a = pose("focus", hip=(-.06, .54), chest=(.10, .88), head=(.20, 1.06), hr=(.46, .46), hl=(.40, .42), tilt=-16, ly=-1)
        b = pose("focus", hip=(-.08, .48), chest=(.14, .78), head=(.26, .94), hr=(.56, .22), hl=(.50, .20), tilt=-22, ly=-1)
        s = pose("smile", hr=(.18, .72), hl=(-.14, .66), tilt=-6, ly=-.6, lx=.4)
        w = pose("wow", hr=(.16, 1.06), hl=(-.14, .66), tilt=8, ly=.6, lx=.4)
        p = keys(t, (t_s - .1, a), (tb - .05, b, eio), (tb + .15, b), (tb + .6, s), (t_l, s), (t_l + .4, w), (99, w))
        return alive(dict(p, x=X, y=G + 8, f=-1, pack=False), t, 4)
    E.sfx("amb_room", 0, -20, dur=E.d + 1, fade=(.4, .7))
    E.sfx("wood_thud", tb, -10)
    E.sfx("wood_thud", tb + .14, -12, rate=1.1)
    E.sfx("pop", t_l - .15, -14)
    for i in range(6):
        E.sfx("nail_ping", t_os - .05 + i * .30, -17 - (i % 3), rate=1.5 + .14 * (i % 4), pan=.2)

    def lens(c, t):
        a = seg(t, t_l - .2, t_l + .12, lambda x: back(x, 1.3))
        if a <= .02:
            return
        R_ = LR * a
        x0, y0 = BX + 60, G - 30
        c.drawPath(poly([(x0 - 34, y0), (LX - R_ * .50, LY + R_ * .86), (LX + R_ * .50, LY + R_ * .86), (x0 + 34, y0)]), ink("#ffffff", .22 * a))
        c.drawCircle(x0, y0, 44, ink("#ffffff", a, 7))
        c.drawCircle(LX + 9, LY + 14, R_ + 14, ink("#04101f", .4, blur=18))
        P = skia.Path()
        P.addCircle(LX, LY, R_)
        c.drawPath(P, ink("#000", shader=lin((LX, LY - R_), (LX, LY + R_), ["#1b2440", "#2c3450", "#3a3f58"])))
        c.save()
        c.clipPath(P, skia.ClipOp.kIntersect, True)
        r = random.Random(11)
        for i in range(21):                            # осколки реголита
            x, y = LX + r.uniform(-1, 1) * LR * .92, LY + r.uniform(-1, 1) * LR * .92
            s, an = r.uniform(34, 78), r.uniform(0, 6.28) + .10 * math.sin(t * 1.3 + i)
            m = r.randint(4, 6)
            Q = [(x + math.cos(an + 2 * math.pi * j / m) * s * r.uniform(.45, 1.25), y + math.sin(an + 2 * math.pi * j / m) * s * r.uniform(.45, 1.25)) for j in range(m)]
            cl = r.choice(["#8f98ac", "#a9b4c8", "#6d768c", "#c9b7a0"])
            c.drawPath(poly(Q), ink("#000", shader=lin(Q[0], Q[m // 2], [mul(cl, 1.35), cl, mul(cl, .5)])))
            c.drawPath(poly([Q[0], (x, y), Q[2]], False), ink("#ffffff", .55, 3))
            c.drawPath(poly(Q), ink("#eef4ff", .8, 3))
            g = max(0, math.sin(t * 2.3 + i * 1.7)) ** 18 * seg(t, t_os - .2, t_os)
            if g > .03:                                # блеск острого края
                X, Y = Q[0]
                for d in (0, math.pi / 2):
                    c.drawLine(X - math.cos(d) * 38 * g, Y - math.sin(d) * 38 * g, X + math.cos(d) * 38 * g, Y + math.sin(d) * 38 * g, ink("#ffffff", g, 5))
        c.restore()
        c.drawCircle(LX, LY, R_, ink("#ffffff", 1, 15))
        c.drawLine(LX - R_ * .73, LY + R_ * .73, LX - R_ * 1.12, LY + R_ * 1.12, ink("#ffffff", a, 34))

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (0, -10, 1.0, 0), (-20, 0, 1.06, 0), seed=7))
        S.put(rm, 1)
        S.glow(860, 200, 800, "#fff0cc", .22, 1.7)
        man(S, t, fn, k, Li, "home", sh=.3)
        q = {**P0, **fn(t)}
        h = (hand(q, k) + hand(q, k, "hl")) / 2
        u = seg(t, tb - .05, tb + .05)
        for i in range(2):
            x, y = lerp(float(h[0]) - 6 + 34 * i, BX - 40 + 118 * i, u), lerp(float(h[1]) + 84, G - 10, u)
            S.dyn(lambda c: moon_boot(c, x, y, 112, 0 if u >= 1 else -8), Li, (x - 90, y - 140, x + 110, y + 20))
        for i in range(2):
            dust(S, t, BX + 118 * i, G - 12, tb + .02 + .12 * i, 26, i, .55, (.52, .50, .49))
        # сова тоже сняла сапожки
        S.dyn(lambda c: (owl(c, 930, G + 10, 182, look=(-1, .2 if t < t_l else -.5), lid=max(.3, owl_blink(t)), sq=1 + .02 * math.sin(t * 2), tilt=3 * math.sin(t * 1.2)), moon_boot(c, 336, G - 10, 44), moon_boot(c, 372, G - 10, 44)), Li, (290, G - 230, 1060, G + 30))
        S.vec(lambda c: lens(c, t))
        motes(S, t, 26, 3, (1, .95, .8), a=.35)
    return draw_


# ---------- 8. Вчерашний чай ----------
def mug(c, x, y, s, u=.8, steam=0., t=0., col="#e2553a"):
    c.drawPath(poly(cr([(x + s * .44, y - s * .74), (x + s * .82, y - s * .66), (x + s * .80, y - s * .30), (x + s * .42, y - s * .22)], 7), False), ink(mul(col, .8), 1, s * .14))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - s * .48, y - s, x + s * .48, y), s * .14, s * .14), ink("#000", shader=lin((x - s * .5, 0), (x + s * .5, 0), [mul(col, 1.2), col, mul(col, .66)])))
    c.drawOval(skia.Rect.MakeLTRB(x - s * .48, y - s * 1.10, x + s * .48, y - s * .88), ink(mul(col, .7)))
    if u > 0:
        c.drawOval(skia.Rect.MakeLTRB(x - s * .40, y - s * 1.06, x + s * .40, y - s * .91), ink("#b5682a"))
    if steam > 0:
        for i in range(3):
            v = (t * .6 + i / 3) % 1
            c.drawPath(poly(cr([(x + (i - 1) * s * .22 + 7 * math.sin(v * 7 + q), y - s * 1.15 - s * .8 * v - q * 15) for q in range(4)], 5), False), ink("#ffffff", .7 * steam * math.sin(math.pi * v), s * .07))


@F10.shot(pre=.5, post=1.4, tr=.7, how="mix", y=1690, hot=("кругу", "чай", "завтрашним", "не"), grade=dict(vig=.40, sat=1.08, bloom=.5))
def tea(E):
    G, k = 1330, 372
    Li = Light(((1.0, .95, .88), (.80, .74, .70)), rim=[(-4, 4, (1, .92, .74), .5, 2)])
    t_v, t_k, t_vc, t_ch, t_st, t_z, t_l, t_n, t_d = E.w("воду"), E.w("кругу"), E.w("вчерашний"), E.w("чай"), E.w("станет"), E.w("завтрашним"), E.w("лучше"), E.w("не"), E.w("думать")
    CX, CY, R_ = 540, 560, 236

    def room(c):
        c.drawRect(skia.Rect.MakeLTRB(-MX, -MY, W + MX, G + 10), ink("#e8d2aa"))
        for i in range(6):
            for j in range(6):
                panel(c, -150 + i * 236, -120 + j * 244, 66 + i * 236, 104 + j * 244, "#f0dfc0")
        c.drawRect(skia.Rect.MakeLTRB(-MX, G + 4, W + MX, G + 44), ink("#000", shader=lin((0, G), (0, G + 44), ["#a07a50", "#6b4c30"])))
        c.drawRect(skia.Rect.MakeLTRB(-MX, G + 44, W + MX, H + MY), ink("#000", shader=lin((0, G + 44), (0, H), ["#5d4a44", "#352c34"])))
        c.drawRect(skia.Rect.MakeLTRB(400, 1080, 700, 1104), ink("#000", shader=lin((0, 1080), (0, 1104), ["#c9965c", "#8a5e34"])))     # стол
        for x in (430, 660):
            c.drawRect(skia.Rect.MakeLTRB(x, 1104, x + 18, G + 6), ink("#7d5532"))
        for x0 in (150, 830):                          # пуфы
            c.drawPath(blob([(x0 - 96, G + 6), (x0 - 104, G - 70), (x0 - 60, G - 118), (x0 + 60, G - 118), (x0 + 104, G - 70), (x0 + 96, G + 6)]), ink("#000", shader=lin((x0, G - 118), (x0, G), ["#6fa8b0", "#3f7a84", "#27525a"])))
    rm = bake(room, Li.but(rim=[]))
    ND = [(-math.pi / 2, "чай"), (0, "ты"), (math.pi / 2, "это"), (math.pi, "фильтр")]

    def icon(c, i, x, y, t):
        c.drawCircle(x, y, 74, ink("#0c2a52"))
        c.drawCircle(x, y, 74, ink(HOT, 1, 6))
        if i == 0:
            mug(c, x - 6, y + 36, 62, 1, 1, t)
        elif i == 1:                                   # лицо
            c.drawCircle(x, y + 6, 36, ink("#f6cfa8"))
            c.drawPath(blob([(x - 40, y - 4), (x - 32, y - 42), (x, y - 54), (x + 32, y - 42), (x + 40, y - 4), (x, y - 12)]), ink("#e2553a"))
            for d in (-13, 13):
                c.drawCircle(x + d, y + 8, 4.5, ink("#2a1a14"))
            c.drawPath(poly(cr([(x - 12, y + 22), (x, y + 29), (x + 12, y + 22)], 4), False), ink("#a5532c", 1, 4))
        elif i == 2:                                   # капля с вопросом
            c.drawPath(blob([(x, y - 48), (x + 26, y - 4), (x + 30, y + 18), (x, y + 42), (x - 30, y + 18), (x - 26, y - 4)]), ink("#f0c83a"))
            text(c, "?", x, y + 29, font(BB, 58), "#7a5a12")
        else:                                          # фильтр
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 30, y - 46, x + 30, y + 46), 12, 12), ink("#cfd7de"))
            for j in range(4):
                c.drawLine(x - 21, y - 28 + j * 18, x + 21, y - 28 + j * 18, ink(["#8a6a3a", "#5d7a8a", "#3f8fb8", "#5fc4ee"][j], 1, 9))

    def ring(c, t):
        a = seg(t, t_v - .3, t_v + .1)
        if a <= 0:
            return
        u = seg(t, t_v - .1, t_k + .25, eio)
        rc = skia.Rect.MakeLTRB(CX - R_, CY - R_, CX + R_, CY + R_)
        for w_, cl in ((46, "#0b1d36"), (34, "#a9b8c6"), (20, "#dff2fb")):
            c.drawArc(rc, -90, 360 * u, False, ink(cl, a, w_, cap="b"))
        for i in range(20):                            # вода бежит по трубе
            th = i / 20 + t * .16
            th %= 1
            if th < u:
                an_ = -math.pi / 2 + th * 2 * math.pi
                cl = "#b5682a" if th < .25 else "#f0c83a" if .25 <= th < .72 else "#5fc4ee"
                c.drawCircle(CX + R_ * math.cos(an_), CY + R_ * math.sin(an_), 10, ink(cl, a))
        for i, (an_, s) in enumerate(ND):
            v = spring(t - (t_v - .1 + i * .22), 2.4, .55) if t > t_v - .1 + i * .22 else 0
            if v > 0:
                x, y = CX + R_ * math.cos(an_), CY + R_ * math.sin(an_)
                c.save()
                c.translate(x, y)
                c.scale(v, v)
                icon(c, i, 0, 0, t)
                c.restore()
        p, q = pulse(t, t_vc - .1, t_vc + .1, t_st, t_st + .25), pulse(t, t_z - .1, t_z + .1, t_l, t_l + .25)
        if p > 0 or q > 0:
            b = max(p, q)
            s_ = "вчера" if p > q else "завтра"
            w_ = font(BB, 72).measureText(s_) + 56
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(CX - w_ / 2, CY - 56, CX + w_ / 2, CY + 44), 26, 26), ink("#0c2a52", .94 * b))
            text(c, s_, CX, CY + 18, font(BB, 72), HOT, b)

    def fn(t):
        q = dict(hip=(0, .13), kl=1, kr=1, fl=(.40, -.27), fr=(.46, -.26))
        a = pose("smile", chest=(-.04, .55), head=(-.02, .785), hr=(.32, .50), hl=(.24, .46), tilt=2, ly=.5, lx=.5, **q)
        dk = pose("sleep", chest=(-.05, .55), head=(-.05, .785), hr=(.17, .72), hl=(.13, .68), tilt=14, **q)
        st = pose("wow", chest=(-.03, .55), head=(-.01, .785), hr=(.20, .66), hl=(.15, .62), tilt=2, eye=1.4, op=0, lx=.8, **q)
        lk = pose("scared", chest=(-.05, .55), head=(-.02, .78), hr=(.38, .46), hl=(.28, .42), tilt=-10, ly=-1, lx=.6, eye=1.2, **q)
        p = keys(t, (t_vc + .2, a), (t_vc + .5, dk), (t_z - .1, dk), (t_z + .12, st, eo), (t_l - .1, st), (t_l + .25, lk), (99, lk))
        return alive(dict(p, x=150, y=G - 108, pack=False), t, 4)
    E.sfx("amb_room", 0, -20, dur=E.d + 1, fade=(.4, .7))
    E.sfx("amb_drops", 0, -15, dur=E.d + 1, fade=(.5, .7))
    E.sfx("amb_boil", 0, -20, dur=t_l, fade=(.5, .7))
    for i in range(4):
        E.sfx("pop", t_v - .05 + i * .22, -16, rate=.9 + .1 * i)
    E.sfx("sip", t_vc + .55, -5, pan=-.3)
    E.sfx("sip", t_vc + 1.05, -6, pan=-.3)
    E.sfx("owl_hoot", t_z + .3, -11, pan=.4, rate=1.2)
    tp = t_l + .15
    E.sfx("splash", tp, -12, pan=.4, rate=1.6)

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (0, -10, 1.0, 0), (0, 0, 1.05, 0), seed=8))
        S.put(rm, 1)
        S.glow(540, 200, 900, "#fff0cc", .20, 1.7)
        S.vec(lambda c: ring(c, t))
        man(S, t, lambda z: fn(z), k, Li, "home", sh=0, tools=lambda c, w_, h, a, kk, z: mug(c, h[0] + 12, h[1] + 34 - 10 * pulse(t, t_vc + .4, t_vc + .6, t_z - .1, t_z + .1), 66, 1, 1 - pulse(t, t_vc + .3, t_vc + .5, t_z, t_z + .2), t) if w_ == "r" and z == 0 else None)
        ey = seg(t, t_z + .15, t_z + .35)
        ox, oy = 830, G - 112
        S.dyn(lambda c: (owl(c, ox, oy, 208, look=(-.7, -.5 if ey > .5 else .2), lid=lerp(max(.3, owl_blink(t)), 0, ey), sq=1 + .02 * math.sin(t * 2) - .06 * pulse(t, tp - .1, tp, tp + .2, tp + .5), wing=(.42, .05), tilt=4 * math.sin(t * 1.2) - 8 * pulse(t, tp - .15, tp, tp + .3, tp + .6)), mug(c, ox - 118, oy - 62, 50, 1, 1, t, "#5f94c4")), Li, (ox - 230, oy - 300, ox + 170, oy + 30))
        v = t - tp
        if 0 < v < .8:                                 # сова поперхнулась
            r = random.Random(4)
            S.dots([(ox - 30 - q * v, oy - 140 - p * v + 900 * v * v, r.uniform(3, 8), .76, .46, .20, 1 - v / .8) for q, p in [(r.uniform(120, 560), r.uniform(-40, 300)) for _ in range(44)]], hard=.8)
        motes(S, t, 26, 3, (1, .95, .8), a=.35)
    return draw_


# ---------- 9. Кто-то смотрит на Луну ----------
@F10.shot(pre=.8, post=3.2, tr=1.1, how="mix", y=1690, hot=("земля", "луну", "тебя", "спи"), grade=dict(vig=.46, sat=1.08, bloom=.55, bth=.66))
def sleep(E):
    k = 300
    G = 1330
    cam = Cam(0, 0, k, ox=540, oy=G)
    WX, WY, WR = cam(.42, 1.86)[0], cam(.42, 1.86)[1], 186
    lamps = [(*cam(-1.05, 1.02), 1.8 * k, (1, .70, .40), .58)]
    Li = Light(((.42, .42, .54), (.34, .32, .42)))
    sp = space(300, 14)
    ea = bake(lambda c: earth(c, WX, WY - 4, 132, .34), None, box=(WX - 200, WY - 200, WX + 200, WY + 200))
    RI_ = 1.80

    def ring_(R, h):
        return [tuple(map(float, cam(R * math.cos(a), h * R * math.sin(a)))) for a in np.linspace(0, math.pi, 60)]
    inner = ring_(RI_, 1.40)

    def hab(c):
        c.save()
        w = skia.Path()
        w.addCircle(WX, WY, WR)
        c.clipPath(w, skia.ClipOp.kDifference, True)
        c.drawRect(skia.Rect.MakeLTRB(-MX, -MY, W + MX, H + MY), ink("#000", shader=lin((0, 0), (0, H), ["#2a2733", "#3a3440", "#2f2a35"])))
        rock_tex(c, poly([(-MX, -MY), (W + MX, -MY), (W + MX, H + MY), (-MX, H + MY)]), -MX, -MY, W + MX, H + MY, 15, ["#5a5260", "#433c4a", "#332d3a", "#221e2a"], 70, 14)
        for j in range(9, -1, -1):                     # панцирь слоями
            R = RI_ + .09 + j * .072
            c.drawPath(poly(ring_(R, 1.40 - .02 * j) + [cam(-R, -.1), cam(R, -.1)]), ink("#000", shader=lin((0, cam(0, 2.9)[1]), (0, G), [mul("#aaa49d", 1 - .035 * j), mul("#77726f", 1 - .035 * j)])))
            c.drawPath(poly(ring_(R, 1.40 - .02 * j), False), ink("#4a4549", .55, 4))
        r = random.Random(4)
        for _ in range(900):
            a, R = r.uniform(0, math.pi), r.uniform(RI_ + .05, RI_ + .74)
            c.drawCircle(*cam(R * math.cos(a), 1.40 * R * math.sin(a)), r.uniform(1, 3), ink(r.choice(["#d0cac2", "#4f4a4c"]), .5))
        P = poly(inner + [cam(-RI_, -.02), cam(RI_, -.02)])
        c.drawPath(P, ink("#000", shader=lin(cam(0, 2.5), cam(0, 0), ["#cfd6de", "#e9e4da", "#d8c9b0"])))
        c.save()
        c.clipPath(P, skia.ClipOp.kIntersect, True)
        for i in range(1, 12):                         # рёбра надувной стенки
            a = i * math.pi / 12
            c.drawPath(poly(cr([cam(RI_ * math.cos(a), 1.40 * RI_ * math.sin(a)), cam(.62 * RI_ * math.cos(a), .9 * RI_ * math.sin(a)), cam(.40 * RI_ * math.cos(a), 0)], 7), False), ink("#a99f96", .50, 7))
            c.drawPath(poly(cr([cam(RI_ * math.cos(a) + .02, 1.40 * RI_ * math.sin(a)), cam(.62 * RI_ * math.cos(a) + .02, .9 * RI_ * math.sin(a)), cam(.40 * RI_ * math.cos(a) + .02, 0)], 7), False), ink("#ffffff", .45, 4))
        c.drawRect(skia.Rect.MakeLTRB(*cam(-2, .62), *cam(2, .56)), ink("#f0913a", .9))
        c.restore()
        c.drawPath(poly(inner, False), ink("#f3f5f7", 1, 13))
        c.drawPath(poly(inner, False), ink("#8f98a2", .8, 4))
        c.drawRect(skia.Rect.MakeLTRB(*cam(.98, 1.18), *cam(1.62, 1.145)), ink("#8a5e38"))     # полка с рассадой
        for i in range(4):
            x, y = cam(1.06 + i * .155, 1.18)
            c.drawPath(poly([(x - 16, y - 28), (x + 16, y - 28), (x + 12, y), (x - 12, y)]), ink("#c4622c"))
            for d in (-1, 0, 1):
                c.drawPath(blob([(x, y - 28), (x + d * 15 - 6, y - 52), (x + d * 19, y - 74 - 8 * (i % 2)), (x + d * 15 + 6, y - 50)]), ink(["#5c9a4e", "#7dba5a", "#4a8442"][(i + d) % 3]))
        c.restore()
        for w_, cl in ((34, "#8f98a2"), (22, "#e9edf1"), (6, "#6d7882")):
            c.drawCircle(WX, WY, WR + (0 if w_ > 6 else -13), ink(cl, 1, w_))
        for i in range(10):
            a = i * math.pi / 5
            c.drawCircle(WX + math.cos(a) * WR, WY + math.sin(a) * WR, 6, ink("#59636d"))
        c.drawPath(poly(cr([(WX - WR * .72, WY - WR * .30), (WX - WR * .40, WY - WR * .66), (WX - WR * .05, WY - WR * .78)], 6), False), ink("#ffffff", .30, 13))
        c.drawRect(skia.Rect.MakeLTRB(-MX, G + 2, W + MX, G + 34), ink("#000", shader=lin((0, G), (0, G + 34), ["#a07a50", "#6b4c30"])))
        c.drawRect(skia.Rect.MakeLTRB(-MX, G + 34, W + MX, H + MY), ink("#000", shader=lin((0, G + 34), (0, H), ["#5b565c", "#38323e", "#241f2a"])))
        for _ in range(500):
            c.drawCircle(r.uniform(-MX, W + MX), r.uniform(G + 44, H + MY), r.uniform(1, 3.2), ink(r.choice(["#8f8a8c", "#1f1b25"]), .5))
        # кровать
        c.drawRect(skia.Rect.MakeLTRB(*cam(-1.42, .34), *cam(.62, .22)), ink("#000", shader=lin(cam(0, .34), cam(0, .22), ["#c9965c", "#8a5e34"])))
        for x in (-1.36, .50):
            c.drawRect(skia.Rect.MakeLTRB(*cam(x, .22), *cam(x + .08, 0)), ink("#7d5532"))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(*cam(-1.46, .74), *cam(-1.38, .10)), 8, 8), ink("#a87444"))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(*cam(-1.38, .42), *cam(.60, .32)), 14, 14), ink("#f3e8d2"))
        # тумба
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(*cam(.78, .40), *cam(1.24, 0)), 10, 10), ink("#b9824c"))
        c.drawLine(*cam(.80, .20), *cam(1.22, .20), ink("#7d5532", 1, 5))
    hb = bake(hab, Li, lamps=lamps)
    # Земля: дом на дереве из первой серии
    G2 = 1560
    F_ = props.F
    cm = Cam(0, 0, 156, ox=668, oy=G2)
    w2 = Woods(NIGHT, G2, 20, stars=170)
    lp = [(*cm(.5, F_ + 1.0), 180, (1, .66, .3), .55), (*cm(-.70, F_ + 1.32), 190, (1, .66, .32), .42)]
    L2 = Light(((.26, .38, .54), (.15, .24, .34)), sun=(-.6, -.6, (.55, .75, 1), .36), rim=[(-5, 5, (.62, .86, 1), .8, 1.8)], lamps=lp)
    cb = bake(lambda c: props.crowns(c, cm, which=[z for z in props.CROWN if z[4] < .5], seed=5), L2.mul(.8), lamps=lp)
    ok_ = bake(lambda c: props.oak(c, cm), L2, lamps=lp)
    cf = bake(lambda c: props.crowns(c, cm, which=[z for z in props.CROWN if z[4] >= .5], seed=9), L2, lamps=lp)
    hs = bake(lambda c: (props.base(c, cm), props.walls(c, cm), props.shingles(c, cm)), L2, lamps=lp)
    rl = bake(lambda c: props.railing(c, cm), L2, lamps=lp)
    md = Meadow(G2, "night", L2.but(lamps=()), 3)
    t_ok, t_z, t_t, t_ve, t_i, t_sm, t_l, t_na, t_te, t_s = E.w("окне"), E.w("земля"), E.w("там"), E.w("вечер"), E.w("и"), E.w("смотрит"), E.w("луну"), E.w("на", 1), E.w("тебя"), E.w("спи")
    out = lambda t: seg(t, t_t + .05, t_ve + .25, eio)      # к Земле
    bak = lambda t: seg(t, t_te + .45, t_s + .45, eio)
    dim_ = lambda t: 1 - .50 * seg(t, t_s - .2, t_s + 1.7)
    E.sfx("amb_room", 0, -17, dur=E.d + 1, fade=(.9, 2.2))
    E.sfx("whoosh_l", t_t, -17, rate=.6)
    E.sfx("amb_crickets", t_t + .3, -10, dur=t_te - t_t + .7, fade=(.8, .9))
    E.sfx("owl_hoot", t_sm + .1, -16, pan=.3)
    E.sfx("shine", t_na + .1, -16)
    E.sfx("whoosh_l", t_te + .1, -19, rate=.7)

    def home(S, t):
        """Внутри купола."""
        z = 1 + 2.6 * out(t) * (1 - bak(t)) + .10 * seg(t, t_s, E.d)
        cx = lerp(0, WX - 540, out(t) * (1 - bak(t)))
        cy = lerp(-20, WY - 960 + 40, out(t) * (1 - bak(t))) + 40 * seg(t, t_s - .3, E.d)
        S.begin(t, Cam2(cx + 4 * wob(t, 1, .1), cy + 4 * wob(t, 2, .1), z))
        sp(S, t)
        S.put(ea, .90, dx=12 - 3 * t * .5)
        S.glow(WX, WY, 250, "#6fb8ff", .26, 1.8, .9)
        fl = dim_(t) * (1 + .02 * math.sin(t * 2))
        S.put(hb, 1, lamp=fl)
        Lp = Li.but(lamps=[(*q[:4], q[4] * fl) for q in lamps], rim=[(4, 4, (.65, .85, 1), .45, 2)])
        sl = seg(t, t_s - .5, t_s - .1)

        def ppl(c):
            lying(c, t, k * .98, *cam(-1.10, .42), mood="smile", eye=lerp(.85 * blink(t, 3), 0, sl), smile=.7, hl=(.10, .86), hr=(.12, .90), fit="home", blanket=("#5f8fc4", "#3f6aa0", "#27446e"), stripes="#dfeaf6", br=1 + .5 * sl)
            owl(c, *cam(1.00, .40), .50 * k, look=(-.3, .9), sleep=lerp(.0, 1, seg(t, t_te + .1, t_s)), lid=.45, sq=1 + .02 * math.sin(t * 1.5), tilt=4 * math.sin(t * .7) * sl)
        S.dyn(ppl, Lp, (cam(-1.5, 0)[0], cam(0, 1.1)[1], cam(1.5, 0)[0], cam(0, 0)[1]))
        x, y = cam(-1.05, 1.24)                         # лампа над кроватью
        S.vec(lambda c: (c.drawLine(x, cam(0, 1.72)[1], x, y - 10, ink("#59636d", 1, 5)), c.drawPath(poly([(x - 20, y - 24), (x + 20, y - 24), (x + 46, y + 22), (x - 46, y + 22)]), ink("#e98a3a")), c.drawOval(skia.Rect.MakeLTRB(x - 24, y + 14, x + 24, y + 34), ink("#fff3d0", fl))))
        S.glow(x, y + 60, 1.35 * k, "#ffb060", .20 * fl, 1.9)
        S.vec(lambda c: zzz(c, t, *cam(-1.02, .84), t_s + .4, .8))

    def tree(S, t):
        """А там вечер."""
        u = clamp((t - t_ve) / (t_te + .5 - t_ve))
        S.begin(t, Cam2(4 * wob(t, 3, .1), lerp(120, -20, ss(u)), lerp(1.12, 1.0, ss(u))))
        w2.back(S, t)
        moon(S, 172, 800, 116, .05)
        a = seg(t, t_na - .05, t_na + .25)
        if a > 0:                                      # огонёк на Луне
            b = .5 + .5 * math.sin(t * 7)
            x, y = 194, 838

            def lt(c):
                c.drawCircle(x, y, 34, ink("#5a5468", .55 * a, blur=9))
                c.drawCircle(x, y, 20 + 5 * b, ink("#ff8a1e", .75 * a, blur=6))
                c.drawCircle(x, y, 9, ink("#ff7a12", a))
                c.drawCircle(x, y, 5, ink("#fff3c8", a))
                for q in range(2):                     # круги привлекают взгляд
                    v = clamp((t - t_na - .30 * q) / .9)
                    if 0 < v < 1:
                        c.drawCircle(x, y, 16 + 78 * v, ink("#ff8a1e", (1 - v) * a, 6 * (1 - v) + 1))
            S.vec(lt, .05)
        S.put(cb, 1, sway=(6, .2, G2 - 400, 700))
        S.put(ok_, 1)
        md.back(S, t)
        S.put(hs, 1)
        q = Light(((.30, .42, .58), (.20, .28, .40)), rim=[(5, 5, (.62, .86, 1), .9, 2)], lamps=lp)
        X, Y = cm(-.86, F_)

        def pp(c):
            p = pose("smile", hr=(.24, .72), hl=(-.10, .64), tilt=20, ly=1, lx=.8)
            draw(c, t, lambda z: alive(dict(p, x=X, y=Y, f=-1, pack=False), z, 3), 156, fit="forest", scarf=False)
            owl(c, X - 52, Y - .74 * 156, 74, look=(-.8, 1), lid=.3)
        S.dyn(pp, q, (X - 120, Y - 300, X + 150, Y + 10))
        S.put(rl, 1)
        S.put(cf, 1, sway=(9, .22, G2 - 500, 700))
        md.front(S, t)
        flies(S, t, 9, 12, (60, 1100, 1020, 1640))

    def draw_(S, t):
        a = seg(t, t_ve + .02, t_ve + .42) * (1 - seg(t, t_te + .46, t_te + .86))
        if a < 1:
            home(S, t)
        if a >= 1:
            tree(S, t)
        elif a > 0:
            A = S.D[..., :3].copy()
            tree(S, t)
            S.D[..., :3] = cv2.addWeighted(A, 1 - a, np.ascontiguousarray(S.D[..., :3]), a, 0)
        end_fade(S, E, t)
    return draw_


if __name__ == "__main__":
    main(F10)
