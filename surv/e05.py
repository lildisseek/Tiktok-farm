"""Серия 5 «Хижина на острове»."""
from beast import *
from lib import *

F5 = mk(5, "ostrov", "Хижина на острове", music=dict(key=4, bpm=88, seed=5, form="ABCA", lead="marimba", arp="acoustic_guitar_nylon"), cover=(9, 3.6, ["ХИЖИНА", "НА ОСТРОВЕ"], 374, dict(sub=95, size=138, cam=(0, -200, .90))))
BAM = dict(base="#c9a257", lo="#7a5a28", hi="#efd592")
FLH, EAV, RDG = .55, 1.50, 2.62                          # пол, свес, конёк
XP, XF, XR = 1.22, 1.42, 1.66


def bamboo(c, a, b, r, seed=0):
    """Бамбуковая жердь с узлами."""
    a, b = np.array(a, float), np.array(b, float)
    d = (b - a) / max(1e-6, np.linalg.norm(b - a))
    n = np.array([-d[1], d[0]])
    if n[1] > 0:
        n = -n
    q = [a + n * r, b + n * r, b - n * r, a - n * r]
    k = random.Random(seed).uniform(.92, 1.08)
    c.drawPath(poly(q), ink("#000", shader=lin(tuple(map(float, q[0])), tuple(map(float, q[3])), [mul("#efd592", k), mul("#cfa85c", k), mul("#7d5c2a", k)], [0, .45, 1])))
    L = np.linalg.norm(b - a)
    m = max(1, int(L / (r * 13)))
    for i in range(1, m + 1):
        p = a + d * L * (i - .4) / m
        c.drawLine(*map(float, p + n * r * 1.12), *map(float, p - n * r * 1.12), ink("#6b4c20", .95, max(2, r * .30)))
        c.drawLine(*map(float, p + n * r * 1.05 + d * r * .28), *map(float, p - n * r * .6 + d * r * .28), ink("#f7e6b0", .8, max(1.2, r * .16)))


def leaf_hang(c, x, y, w, h, seed=0, dry=.35):
    """Сложенный пальмовый лист: x, y — верх, свисает на h."""
    r = random.Random(seed)
    c0 = [mix("#6fae45", "#cfae58", clamp(dry + r.uniform(-.15, .2))), mix("#4f8f3a", "#b08f40", clamp(dry + r.uniform(-.15, .2)))]
    m = 13
    for i in range(m):
        u = (i + .5) / m * 2 - 1
        x0, x1 = x + u * w * .42, x + u * w * .58 + r.uniform(-2, 2)
        hh = h * (1 - .10 * abs(u)) * r.uniform(.90, 1.03)
        t = w / m * .78
        col = mul(mix(c0[0], c0[1], r.random()), 1.10 - .22 * abs(u))
        c.drawPath(poly([(x0 - t, y), (x0 + t, y), (x1 + t * .7, y + hh * .72), (x1, y + hh), (x1 - t * .7, y + hh * .72)]), ink("#000", shader=lin((0, y), (0, y + hh), [mul(col, .72), col, mul(col, 1.12)])))
        c.drawLine(x0, y, x1, y + hh * .92, ink(mul(col, .66), .55, max(1.2, w * .010)))
    c.drawLine(x, y, x, y + h * .9, ink("#e8dc9a", .8, max(2, w * .022)))


def roof_rows(k, rows=6, ov=1.6):
    """[(ряд, x, y верха, w, h)] — листья крыши снизу вверх, в метрах; крыша — плоскость от свеса к коньку."""
    o = []
    hh = (RDG - EAV) / rows
    for j in range(rows):
        yb = EAV + hh * j - .06                          # низ ряда
        n = 9 if j % 2 == 0 else 10
        sh = .045 * j
        for i in range(n):
            x = lerp(-XR + sh, XR - sh, (i + .5) / n if n == 9 else i / (n - 1) * .985 + .0075)
            o.append((j, x, yb + hh * ov, (2 * (XR - sh)) / 9 * 1.22, hh * ov + .05))
    return o


def coco_helm(u=1.):
    """Каска из скорлупы для совы."""
    def f(c, T, s, z):
        if z != 1:
            return
        o = (1 - u) * 1.2
        q = [T(.36 * math.cos(a), .86 + .30 * math.sin(a) + o) for a in np.linspace(0, math.pi, 16)]
        c.drawPath(poly(q), ink("#000", shader=lin(q[12], q[3], ["#b5824e", "#8a5e38", "#4a2f1a"])))
        c.drawPath(poly([T(-.40, .86 + o), T(.40, .86 + o)], False), ink("#5a3a20", 1, .05 * s))
    return f


class Hut:
    """Хижина спереди: слои для сборки и целиком. cam — метры → px, y=0 — песок под полом."""

    def __init__(s, cam, L, lamps=(), Li=None, roof=True, gut=False, wall=True):
        s.cam, s.k = cam, cam.k
        k = cam.k
        Li = Li or L

        def back(c):
            for x in (-XP, XP):                        # задние столбы
                bamboo(c, cam(x * .90, .02), cam(x * .90, EAV + .5), .040 * k, 3)
            if wall:                                   # плетёная стенка по пояс
                r = random.Random(5)
                for j in range(9):
                    y0 = FLH + .03 + j * .062
                    for i in range(17):
                        x0 = -XP * .9 + i * (XP * 1.8) / 17
                        q = rect(cam, x0, y0, x0 + XP * 1.8 / 17, y0 + .058)
                        col = mul("#c9a45a" if (i + j) % 2 else "#a88240", r.uniform(.9, 1.1))
                        c.drawPath(poly(q), ink("#000", shader=lin(q[0], q[3] if (i + j) % 2 else q[1], [mul(col, 1.12), mul(col, .78)])))
                bamboo(c, cam(-XP * .94, FLH + .60), cam(XP * .94, FLH + .60), .030 * k, 7)
            c.drawPath(poly(rect(cam, -XP, EAV - .10, XP, EAV + .55)), ink("#22160a", .55, blur=.10 * k))
        s.back = bake(back, Li, lamps=lamps)

        def floor(c):
            for i, y in enumerate((FLH - .115,)):
                bamboo(c, cam(-XF - .05, y), cam(XF + .05, y), .050 * k, 11)
            for i in range(29):                        # торцы бамбука пола
                x = -XF + (i + .5) * 2 * XF / 29
                p = cam(x, FLH - .035)
                c.drawCircle(*p, .050 * k, ink("#7d5c2a"))
                c.drawCircle(*p, .043 * k, ink("#efd592"))
                c.drawCircle(*p, .024 * k, ink("#5a3f1c"))
        s.floor = bake(floor, L, lamps=[(*q[:4], q[4] * .6) for q in lamps])

        def posts(c):
            for i, x in enumerate((-XP, XP)):
                bamboo(c, cam(x, -.10), cam(x, EAV + .10), .058 * k, 13 + i)
                for y in (FLH - .10, EAV - .02):
                    for d in (-.03, .0, .03):
                        c.drawLine(*cam(x - .075, y + d - .015), *cam(x + .075, y + d + .015), ink("#e6d2a0", 1, .024 * k))
        s.posts = bake(posts, L, lamps=[(*q[:4], q[4] * .7) for q in lamps])

        def fr(c):
            bamboo(c, cam(-XR + .02, EAV + .02), cam(XR - .02, EAV + .02), .046 * k, 17)
        s.eave = bake(fr, L, lamps=[(*q[:4], q[4] * .7) for q in lamps])

        def rf(c):
            bamboo(c, cam(-XR + .3, RDG + .02), cam(XR - .3, RDG + .02), .045 * k, 19)
            for i, (j, x, y, w, h) in enumerate(roof_rows(k)):
                X, Y = cam(x, y)
                leaf_hang(c, X, Y, w * k, h * k, i * 7 + j, .30 + .1 * (j % 2))
            for i in range(13):                        # конёк
                x = lerp(-XR + .32, XR - .32, i / 12)
                leaf_hang(c, *cam(x, RDG + .09), .34 * k, .30 * k, 400 + i, .5)
            bamboo(c, cam(-XR + .22, RDG + .10), cam(XR - .22, RDG + .10), .030 * k, 21)
        s.roof = bake(rf, L, lamps=[(*q[:4], q[4] * .12) for q in lamps]) if roof else None

        def gt(c):                                     # бамбуковый жёлоб под свесом, уклон вправо
            a, b = cam(-XR - .04, EAV - .10), cam(XR + .30, EAV - .26)
            bamboo(c, a, b, .046 * k, 23)
            c.drawLine(a[0], a[1] - .030 * k, b[0], b[1] - .030 * k, ink("#4a3414", .8, .022 * k))
        s.gut = bake(gt, L, lamps=[(*q[:4], q[4] * .5) for q in lamps]) if gut else None

        def ld(c):
            for x in (-.98, -.66):
                bamboo(c, cam(x - .05, -.03), cam(x, FLH), .024 * k, 25)
            for y in (.14, .33):
                bamboo(c, cam(-1.06, y), cam(-.62, y), .020 * k, 27)
        s.lad = bake(ld, L, lamps=[(*q[:4], q[4] * .5) for q in lamps])

    def draw(s, S, people=None, L=None, fl=1., ladder=True, under=None, pad=1.):
        S.put(s.back, 1, lamp=fl)
        if under:
            under()
        S.put(s.floor, 1, lamp=fl)
        if people:
            S.dyn(people, L, (s.cam(-XR - .2, 0)[0], s.cam(0, RDG)[1], s.cam(XR + .5, 0)[0], s.cam(0, FLH - .12)[1]))
        S.put(s.posts, 1, lamp=fl)
        S.put(s.eave, 1, lamp=fl)
        if ladder:
            S.put(s.lad, 1, lamp=fl)
        if s.gut is not None:
            S.put(s.gut, 1, lamp=fl)
        if s.roof is not None:
            S.put(s.roof, 1, lamp=fl)


LDAY = Light(((1.0, 1.0, .97), (.88, .90, .86)), sun=(-.7, -.7, (1, .95, .8), .26), rim=[(5, 5, (1, .98, .85), .45, 2)])


def palms(L, spec):
    """spec: [(x, y, h, lean, w, крона, seed, орехи)] → [(ствол, крона, x, y)]"""
    o = []
    for x, y, h, lean, w, R_, sd, nt in spec:
        tp = []
        tr_ = bake(lambda c: tp.append(palm_trunk(c, x, y, h, lean, w, sd)), L)
        p = tp[0] if tp else (x + lean * h, y - h)
        o.append((tr_, bake(lambda c: palm_crown(c, p[0], p[1], R_, sd, nuts=nt), L, box=(p[0] - R_ * 1.5, p[1] - R_ * 1.3, p[0] + R_ * 1.5, p[1] + R_ * 1.6)), *p))
    return o


def palm_put(S, t, P, p=1., k=1., tint=(1, 1, 1)):
    for i, (tr_, cw, x, y) in enumerate(P):
        S.put(tr_, p, tint=tint)
        S.put(cw, p, rot=(1.5 * math.sin(t * .9 + i * 2) + .8 * math.sin(t * 1.7 + i)) * k, piv=(x, y), sway=(10 * k, .28, y + 700, 700, i), tint=tint)


# ---------- 1. Проснёшься в море ----------
@F5.shot(pre=.5, post=1.2, y=1600, hot=("остров", "море"), grade=dict(vig=.42, sat=1.12, bloom=.5))
def hook(E):
    YH, YS = 830, 1120
    sea = Sea("sunset", YH, 3, clouds=5)
    sean = Sea("night", YH, 3, clouds=5)
    k = 320
    L = Light(((.96, .82, .84), (.78, .66, .74)), sun=(-.8, -.4, (1, .70, .45), .34), rim=[(-5, 3, (1, .78, .5), .7, 2)])
    f = lambda x: YS + 8 * math.sin(x * .009)
    sd = bake(lambda c: sand(c, f, SEA["sunset"]["sand"], 4), L.but(rim=[]))
    pl = palms(L.mul(.72), [(985, 1290, 620, -.10, 26, 290, 3, 3)])
    t_v, t_o, t_l, t_s, t_p, t_m = E.w("выбросило"), E.w("остров"), E.w("ляжешь"), E.w("спать"), E.w("проснешься"), E.w("море")
    nt = lambda t: seg(t, t_l + .1, t_p - .1)             # стемнело
    td = lambda t: seg(t, t_s + .1, t_p + .25, eio)       # прилив
    X, Y = 430, 1400
    fl = lambda t: seg(t, t_p - .55, t_p + .1)

    def shoreline(t):
        w = 34 * math.sin(t * 1.15 - .6) * (1 - td(t))
        return lerp(1290 + w, 2100, td(t))

    def brd(c):
        plank(c, [(700, 1500), (1010, 1462), (1016, 1500), (706, 1540)], "#a8764c", 5)
        plank(c, [(60, 1600), (300, 1650), (292, 1690), (54, 1640)], "#9a6a42", 7)
    bd = bake(brd, L)

    def pw(c, T, B, p, z):                              # водоросль на шляпе
        if z == 1:
            pass

    def hero(c, t):
        if t < t_l + .05:
            q = dict(hip=(0, .13), fl=(.42, .02), fr=(.46, .03), kl=1, kr=1)
            a = pose("scared", chest=(-.05, .55), head=(-.03, .785), hr=(.12, .16), hl=(-.26, .10), tilt=6, **q)
            b = pose("wow", chest=(.0, .555), head=(.03, .79), hr=(.12, .16), hl=(-.26, .10), tilt=12, lx=1, ly=.4, **q)
            w_ = pose("yawn", chest=(-.03, .56), head=(-.01, .80), hr=(.10, .84), hl=(-.18, .30), tilt=10, **q)
            p = keys(t, (.35, a), (.8, b), (t_o - .1, b), (t_o + .35, w_), (99, w_))
            draw(c, t, lambda u: alive(dict(p, x=X, y=Y, pack=False), u, 3), k, fit="island")
        else:
            u = seg(t, t_l + .05, t_l + .45, ei)
            fy = lerp(0, -26, fl(t)) + 13 * math.sin(t * 2.1) * fl(t)
            dx = 90 * seg(t, t_p - .4, E.d + 1, lambda x: x)
            if u < 1:
                q = dict(pose("sleep", hip=(0, .13), fl=(.42, .02), fr=(.46, .03), kl=1, kr=1, chest=(-.05 - .20 * u, .55 - .18 * u), head=(-.03 - .42 * u, .785 - .30 * u), hr=(.10, .20), hl=(-.30, .10), tilt=6 + 50 * u), x=X, y=Y, pack=False)
                draw(c, t, lambda z: q, k, fit="island")
            else:
                wk = seg(t, t_m - .15, t_m + .05)
                c.save()
                c.translate(dx, fy)
                c.rotate(3.2 * math.sin(t * 1.6) * fl(t), X + 40, Y)
                p = pose("sleep" if wk < .5 else "wow", chest=(0, 1.02), head=(.0, 1.25), hl=(-.16, .62) if fl(t) < .5 else (-.30, .92 + .05 * math.sin(t * 3)), hr=(.12, .72), fl=(-.05, .02), fr=(.05, .02), rot=-90, pack=False)
                if wk > .5:
                    p.update(eye=1.3, op=.7, lx=0, ly=.4)
                draw(c, t, lambda z: dict(p, x=X + .86 * k, y=Y - .10 * k), k, fit="island")
                if fl(t) > .3:                          # чайка-пассажир… сова на животе
                    owl(c, X + .16 * k, Y - .10 * k - .17 * k, .36 * k, look=(-.3, .2), lid=max(.35, owl_blink(t)), wear=None)
                c.restore()
    E.sfx("amb_waves", 0, -5, dur=E.d + 1, fade=(.4, .8))
    E.sfx("amb_gulls", 0, -17, dur=t_l + .5, fade=(.4, 1.0))
    E.sfx("amb_sail", .1, -20, dur=2.2, fade=(.3, .6))
    E.sfx("yawn", t_o + .2, -16)
    E.sfx("whoosh_l", t_s + .3, -19, rate=.7)
    E.sfx("splash", t_p + .05, -11)
    E.sfx("owl_hoot", t_m + .3, -14)
    E.over = title_over("хижина на острове", y=280)

    def draw_(S, t):
        S.begin(t, Cam2(5 * wob(t, 1, .12) + 30 * td(t), lerp(-20, 30, seg(t, 0, E.d)) + 6 * wob(t, 2, .1), lerp(1.0, 1.09, seg(t, t_l, E.d))))
        n = nt(t)
        tn = tuple(lerp(1, v, n) for v in (.30, .42, .74))
        sea.back(S, t)
        if n > 0:
            for q, p in ((sean.sky, .03), (sean.sea, .18)):
                S.put(q, p, n)
            for c_, (dx, dy, v) in zip(sean.cl, sean.cp):
                S.put(c_, .06, n * .8, dx=(dx + v * t + 800) % 1700 - 800, dy=dy)
        S.glow(250, YH - 10, 760, "#ffb060", .55 * (1 - n), 1.7, .1)
        S.glow(250, YH - 14, 110, "#fff0c0", .95 * (1 - n), 1.1, .1)
        if n > 0:
            r = np.random.default_rng(2)
            m = 150
            S.dots(np.stack([r.uniform(-60, W + 60, m), r.uniform(-60, YH - 30, m), .9 + 2.4 * r.random(m) ** 3, np.full(m, .92), np.full(m, .96), np.ones(m), n * (.5 + .5 * np.sin(t * r.uniform(.5, 2, m) + r.uniform(0, 6, m)))], 1), add=True, p=.03)
            moon(S, 800, 260, 58, k=n)
        (sea if n < .5 else sean).waves(S, t, 1140, 9, 1.0, .8 * abs(1 - 2 * n) if n < .5 else .5 * abs(1 - 2 * n))
        S.put(sd, 1, tint=tn)
        ys = shoreline(t)
        # мокрый песок
        S.vec(lambda c: c.drawRect(skia.Rect.MakeLTRB(-60, YS, W + 60, min(H, 1340 + 700 * td(t))), ink("#000", shader=lin((0, YS), (0, 1340 + 700 * td(t)), ["#7a4f4a", "#8a5f55", "#8a5f55"], None, [.40, .32, 0]))))
        S.put(bd, 1, tint=tn, dy=-14 * fl(t) + 9 * math.sin(t * 1.9) * fl(t), dx=60 * seg(t, t_p - .4, E.d + 1))
        palm_put(S, t, pl, tint=tn)
        Lh = Light(tuple(tuple(lerp(a, b, n) for a, b in zip(u, v)) for u, v in zip(L.amb, ((.46, .56, .78), (.32, .40, .58)))), L.sun, (), [(-5, 3, tuple(lerp(a, b, n) for a, b in zip((1, .78, .5), (.6, .8, 1))), .7, 2)])
        cw = "#8fc7c4" if n < .5 else "#2f7a8c"
        cs = mix(seacol("sunset", YS, YH), seacol("night", YS, YH), n)
        cw = mix("#d9a898", "#2a7080", n)
        fo = mix("#ffeede", "#cfe6ff", n)
        if td(t) < .30:
            wash(S, t, YS - 3, ys, cw, fo, .66, 16, cs)
            contact(S, X + 20, Y + 4, 150, .3)
            S.dyn(lambda c: hero(c, t), Lh, (60, 900, 1080, 1560))
        else:
            wash(S, t, YS - 3, ys, cw, fo, .84, 16, cs)
            S.dyn(lambda c: hero(c, t), Lh, (60, 900, 1080, 1560))
            q = fl(t)
            if q > 0:                                  # вода перед пловцом
                def fr_(c):
                    P = [(x, Y - 44 + 9 * math.sin(x * .014 + t * 2.1) + 5 * math.sin(x * .037 - t * 2.9)) for x in range(-60, W + 80, 14)]
                    c.drawPath(poly(P + [(W + 80, H + 100), (-60, H + 100)]), ink("#000", shader=lin((0, Y - 50), (0, Y + 260), ["#3f8fa0", "#1c5a74", "#0f3a54"], None, [.55 * q, .80 * q, .92 * q])))
                    c.drawPath(poly(P, False), ink(fo, .85 * q, 5))
                    rings(c, t, X + 120, Y - 40, t_p + .05, 320, 3)
                S.vec(fr_)
        ripples(S, t, YH + 40, 1100, 24, 3, "#fff0d8", .30, spd=16)
        if td(t) > .4:
            ripples(S, t, 1250, 1840, 30, 5, "#dff2ff", .34 * td(t))
        motes(S, t, 30, 3, (1, .85, .6), a=.4 * (1 - n))
    return draw_


# ---------- 2. Линия прилива ----------
@F5.shot(pre=.5, post=1.0, tr=.7, how="palm", y=1650, hot=("водорослей", "прилив", "выше"), grade=dict(vig=.24, sat=1.12, bloom=.42))
def tide(E):
    YH = 760
    sea = Sea("day", YH, 5, clouds=6)
    k = 275
    ter = [(-300, 1660), (0, 1540), (250, 1420), (430, 1325), (560, 1262), (720, 1196), (900, 1130), (1100, 1080), (1400, 1040)]
    f = lambda x: float(np.interp(x, [p[0] for p in ter], [p[1] for p in ter])) + 3 * math.sin(x * .02)
    L = LDAY

    def gr(c):
        sand(c, f, SEA["day"]["sand"], 5)
        r = random.Random(3)                            # полоса сухих водорослей
        for i in range(90):
            x = r.gauss(500, 40)
            y = f(x) - r.uniform(0, 9)
            P = cr([(x, y), (x + r.uniform(-26, 26), y - r.uniform(4, 22)), (x + r.uniform(-46, 46), y - r.uniform(-2, 14))], 5)
            c.drawPath(poly(P, False), ink(r.choice(["#5a4a24", "#7a6430", "#3f3a1e", "#8a7a3a"]), 1, r.uniform(4, 8)))
    g = bake(gr, L.but(rim=[]))
    pl = palms(L, [(1010, 1100, 560, -.08, 24, 270, 5, 2), (1120, 1090, 700, .06, 26, 300, 8, 3)])
    pb = palms(L.mul(.92), [(880, 1060, 380, -.16, 17, 190, 11, 0)])
    bs = bake(lambda c: [fern(c, x, 1100, s, a, "#6fb83f", "#2f7a34", x) for x, s, a in ((960, 190, -1), (1060, 230, 1), (1000, 150, 1), (1130, 220, -1))], L)
    t_n, t_v, t_d, t_p, t_z, t_vy = E.w("найди"), E.w("водорослей"), E.w("досюда"), E.w("прилив"), E.w("значит"), E.w("выше")
    X1, X2 = 415, 760
    W0 = 1480

    def lev(t):
        """Уровень моря: прилив доходит до полосы и отступает."""
        return W0 + 10 * math.sin(t * 1.2) - (W0 - 1296) * pulse(t, t_d - .25, t_p + .15, t_p + .45, t_z + .7)

    def fn(t):
        a = walkto(t, -240, X1, -.4, t_v + .05, 0, k, mood="calm")
        look = dict(pose("focus", hip=(-.06, .50), chest=(.10, .84), head=(.20, 1.02), hr=(.38, .30), hl=(.10, .56), fl=(-.18, 0), fr=(.14, 0), tilt=-16, ly=-1), x=X1)
        hold = dict(pose("smile", hr=(.34, .98), hl=(-.10, .66), chest=(.02, 1.03), head=(.05, 1.25), tilt=2, lx=.6), x=X1)
        up = walkto(t, X1, X2, t_z - .25, t_vy + .1, 0, k, mood="smile")
        end = dict(pose("grin", hr=(.36, 1.10), hl=(-.12, .66), chest=(.01, 1.03), head=(.04, 1.255), tilt=4), x=X2)
        p = a if t < t_v + .05 else keys(t, (t_v + .05, a), (t_v + .35, look), (t_v + .60, look), (t_d - .05, hold), (t_z - .3, hold), (t_z - .1, up)) if t < t_z - .1 else keys(t, (t_vy + .05, up), (t_vy + .35, end, back), (99, end))
        return alive(dict(p, y=f(p["x"]) + 5, pack=False), t, 4)
    steps(E, "step_sand", -240, X1, -.4, t_v + .05, k, gain=-11)
    steps(E, "step_sand", X1, X2, t_z - .25, t_vy + .1, k, gain=-11)
    E.sfx("amb_waves", 0, -8, dur=E.d + 1, fade=(.5, .7))
    E.sfx("amb_gulls", .2, -16, dur=E.d, fade=(.5, .7))
    E.sfx("leaves_rustle", t_v + .4, -11)
    E.sfx("whoosh_l", t_d - .2, -14, rate=.8)
    E.sfx("wood_thud", t_vy + .2, -9, pan=.3)
    E.sfx("shine", t_vy + .35, -19)

    def over(c, t):
        chip(c, "МЕСТО", t, .15, t_v + .1)
        tag(c, "прилив", 250, 1190, t, t_p - .15, t_vy + .1, size=56, col="#bfe9ff")
    E.over = over

    def weed_hand(c, wh, h, a, kk, z):
        if wh == "r" and z == 0 and t_v + .5 < weed_hand.t < t_z + .3:
            r = random.Random(4)
            for i in range(7):
                P = cr([h, (h[0] + r.uniform(-16, 16), h[1] + 40), (h[0] + r.uniform(-34, 34) + 5 * math.sin(weed_hand.t * 3 + i), h[1] + r.uniform(70, 120))], 5)
                c.drawPath(poly(P, False), ink(r.choice(["#5a4a24", "#7a6430", "#8a7a3a"]), 1, 7))

    def draw_(S, t):
        weed_hand.t = t
        S.begin(t, cam_move(t, E.d, (-50, 30, 1.0, 0), (40, -20, 1.05, 0), seed=5))
        sea.back(S, t)
        S.glow(210, 160, 900, "#fffbe0", .55, 1.8, .05)
        sea.waves(S, t, 1500, 10, 1.0)

        def gu(c):
            for i, (x, y, s, v) in enumerate(((200, 420, 90, 60), (520, 330, 64, 44))):
                gull(c, (x + v * t) % 1300 - 80, y + 18 * math.sin(t + i), s, t * 1.7 + i * .4)
        S.dyn(gu, L, (-120, 220, W + 120, 560), p=.3)
        palm_put(S, t, pb, .9)
        S.put(g, 1)
        palm_put(S, t, pl)
        S.put(bs, 1, sway=(8, .3, 1110, 220))
        # призрак хижины выше линии
        u = seg(t, t_vy - .2, t_vy + .8)
        if u > 0:
            def gh(c):
                cm = Cam(0, 0, 138, ox=890, oy=f(890) - 26)
                a = u
                for P in ([(-1.2, -.3), (-1.2, 1.5)], [(1.2, -.3), (1.2, 1.5)], [(-1.42, .55), (1.42, .55)], [(-1.66, 1.45), (0, 2.62), (1.66, 1.45), (-1.66, 1.45)]):
                    q = [cm(*z) for z in P]
                    L_(c, q, 9, .45 * a, "#0b1d36")
                    L_(c, q, 5, a, "#ffffff", dash=(16, 9))
            S.vec(gh)
        contact(S, fn(t)["x"], f(fn(t)["x"]) + 6, 72, .28)
        man(S, t, fn, k, L, "island", sh=0, tools=weed_hand)
        if t > t_vy + .15:                              # воткнул палку с флажком
            v = back(seg(t, t_vy + .15, t_vy + .32, lambda x: x), 1.6)
            p = {**P0, **fn(t)}
            h = hand(p, k)
            S.dyn(lambda c: (bamboo(c, (h[0], f(h[0]) + 20), (h[0] - 4, h[1] - 90 * v), 8, 3), c.drawPath(poly(cr([(h[0] - 4, h[1] - 90 * v), (h[0] + 60, h[1] - 74 * v + 6 * math.sin(t * 6)), (h[0] - 2, h[1] - 40 * v)], 5)), ink("#e8503a"))), L, (h[0] - 60, h[1] - 180, h[0] + 110, f(h[0]) + 40))
        # вода слева: сечение по склону
        y = lev(t)

        def wt(c):
            xs = next((x for x in range(-300, 900, 3) if f(x) < y), 300)
            P = [(x, y + 7 * math.sin(x * .02 + t * 2.0) * min(1, (xs - x) / 160 + .2)) for x in range(-300, xs + 4, 10)]
            b = poly(P + [(x, f(x) + 2) for x in range(xs, -310, -12)])
            c.drawPath(b, ink("#000", shader=lin((0, y - 10), (0, y + 330), ["#a9f0dc", "#4fc8cc", "#2093b8"], None, [.70, .82, .92])))
            c.drawPath(poly(P, False), ink("#ffffff", .95, 9))
            r = random.Random(5)
            for i in range(26):
                x = xs - r.uniform(0, 1) ** 1.7 * 300
                c.drawCircle(x, y + 6 + 7 * math.sin(x * .02 + t * 2) + r.uniform(-4, 14), r.uniform(4, 12), ink("#ffffff", .7 * r.random(), 3))
        S.vec(wt)
        a = seg(t, t_d + .1, t_p) * (1 - seg(t, t_vy, t_vy + .3))
        if a > 0:
            S.vec(lambda c: c.drawPath(poly([(-60, 1296), (520, 1296)], False), ink("#ffffff", .9 * a, 5, dash=(20, 13))))
        motes(S, t, 30, 3, a=.35)
    return draw_


# ---------- 3. Кокос ----------
@F5.shot(pre=.45, post=1.25, tr=.6, how="mix", y=1650, hot=("пальмой", "молча"), gaps=[(9, .35)], grade=dict(vig=.24, sat=1.12, bloom=.42))
def nut(E):
    YH = 790
    sea = Sea("day", YH, 7, clouds=5)
    G = 1330
    k = 330
    L = LDAY
    f = lambda x: 1120 + 8 * math.sin(x * .01)
    g = bake(lambda c: sand(c, f, SEA["day"]["sand"], 6), L.but(rim=[]))
    pl = palms(L, [(800, G + 34, 900, -.50, 42, 430, 21, 2)])
    top = pl[0][2:] if not eng.DRY else (540, 430)
    shade = bake(lambda c: [c.drawOval(skia.Rect.MakeLTRB(520 + a - 210, G + 26 + b - 50, 520 + a + 210, G + 26 + b + 50), ink("#5f4a30", .30, blur=26)) for a, b in ((0, 0), (170, 20), (-140, 26), (60, 50))])
    t_n, t_p, t_k, t_v, t_pa, t_m = E.w("не"), E.w("пальмой"), E.w("кокос"), E.w("весит"), E.w("падает"), E.w("молча")
    X = 586
    cx = X - 268
    t0, t1 = t_pa + .10, t_m + .30                        # отрыв, удар
    y0, y1 = top[1] + 40, G + 6

    def cn(t):
        if t < t0:
            return y0, 7 * math.sin(t * 2.3) + (5 * math.sin(t * 34) if t > t0 - .4 else 0)
        u = clamp((t - t0) / (t1 - t0))
        return lerp(y0, y1, u * u), 0

    def fn(t):
        q = dict(hip=(0, .13), fl=(.42, .02), fr=(.46, .03), kl=1, kr=1)
        a = pose("smile", chest=(-.12, .53), head=(-.13, .77), hr=(-.06, .86), hl=(-.30, .84), tilt=16, eye=0, **q)
        b = pose("smile", chest=(-.12, .53), head=(-.13, .77), hr=(-.06, .86), hl=(-.30, .84), tilt=12, eye=.8, lx=.6, ly=.6, **q)
        z = pose("scared", chest=(-.16, .56), head=(-.17, .80), hr=(.10, .56), hl=(-.34, .30), tilt=4, eye=1.35, op=.75, lx=1, ly=-.5, **q)
        p = keys(t, (t_k, a), (t_k + .3, b), (t_v + .6, b), (t_v + .9, a), (t1, a), (t1 + .10, z, eo), (99, z))
        j = 34 * pulse(t, t1, t1 + .08, t1 + .1, t1 + .28)
        return alive(dict(p, x=X, y=G + 10 - j, f=-1, pack=False), t, 5)
    E.sfx("amb_waves", 0, -11, dur=E.d + 1, fade=(.5, .7))
    E.sfx("amb_gulls", 0, -19, dur=t_pa - .1, fade=(.5, .5))
    E.sfx("amb_windtrees", 0, -18, dur=t_pa, fade=(.5, .4))
    E.sfx("pop", t_v - .2, -15)
    E.sfx("thump", t1, 1)
    E.sfx("wood_thud", t1, -4, rate=.7)
    E.sfx("owl_hoot", t1 + .55, -13, pan=-.4)

    def over(c, t):
        def sc(c):
            u = seg(t, t_v - .05, t_v + .9, lambda x: back(x, 1.2))
            cx_, cy = 170, 170
            coconut(c, cx_, cy - 36 - 60 * (1 - seg(t, t_v - .2, t_v, ei)), 52)
            c.drawPath(blob([(cx_ - 110, cy + 16), (cx_ + 110, cy + 16), (cx_ + 80, cy + 36), (cx_ - 80, cy + 36)]), ink(INK))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx_ - 100, cy + 40, cx_ + 100, cy + 158), 18, 18), ink("#e9f1f8"))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx_ - 82, cy + 58, cx_ + 82, cy + 138), 10, 10), ink("#1c2f1f"))
            text(c, f"{min(1.5, 1.5 * u):.1f} кг".replace(".", ","), cx_, cy + 116, font(BB, 52), "#9af27a")
        card(c, 650, 640, 340, 350, t, t_v - .3, t_pa + .1, sc)
        cross(c, 560, 830, 60, t, t_p - .1) if t < t_k - .1 else None
        if t1 < t < t1 + .5:                            # удар
            pass
    E.over = over

    def draw_(S, t):
        sh = 16 * math.exp(-max(0, t - t1) * 7) * math.sin(max(0, t - t1) * 44) * (t > t1)
        S.begin(t, cam_move(t, E.d, (10, -60, 1.02, 0), (0, 20, 1.08, 0), seed=6))
        S.cam.y += sh
        sea.back(S, t)
        S.glow(140, 200, 900, "#fffbe0", .5, 1.8, .05)
        sea.waves(S, t, 1160, 9, 1.0)
        S.put(g, 1)
        wash(S, t, 1112, 1172 + 16 * math.sin(t * 1.1), "#8fe6d6", "#ffffff", .62, 12, "#4fc8cc")
        S.put(shade, 1, dx=8 * math.sin(t * .9))
        contact(S, X - 60, G + 14, 170, .32)

        def ow(c):
            hp = 20 * pulse(t, t1 + .02, t1 + .10, t1 + .12, t1 + .32)
            hm = t > t_p + .2                           # каска из скорлупы

            def helm(c, T, s, z):
                if z == 1 and hm:
                    u = back(seg(t, t_p + .2, t_p + .45, lambda x: x), 1.5)
                    q = [T(.36 * math.cos(a), .86 + .30 * math.sin(a) + (1 - u) * 1.2) for a in np.linspace(0, math.pi, 16)]
                    c.drawPath(poly(q), ink("#000", shader=lin(q[12], q[3], ["#b5824e", "#8a5e38", "#4a2f1a"])))
                    c.drawPath(poly([T(-.40, .86 + (1 - u) * 1.2), T(.40, .86 + (1 - u) * 1.2)], False), ink("#5a3a20", 1, .05 * s))
            owl(c, 170, G + 40 - hp, 170, look=(.6, .7 if t < t0 else lerp(.7, -.4, seg(t, t0, t1))), lid=max(.3, owl_blink(t)), wear=helm, turn=.3)
        S.dyn(ow, L, (40, 980, 320, G + 70))
        man(S, t, fn, k, L, "island", sh=0)
        palm_put(S, t, pl, k=1.1)
        cy, a = cn(t)
        if t > t1:                                      # кратер
            def cr_(c):
                u = seg(t, t1, t1 + .06)
                c.drawOval(skia.Rect.MakeLTRB(cx - 84 * u, G + 12, cx + 84 * u, G + 54), ink("#a87f4a", .85, blur=5))
                c.drawOval(skia.Rect.MakeLTRB(cx - 62 * u, G + 18, cx + 62 * u, G + 46), ink("#7a5a34", .8, blur=4))
            S.vec(cr_)
        S.dyn(lambda c: coconut(c, cx + a * .3 - (cx - top[0] - 30) * (1 - seg(t, t0 - .01, t0 + .12)) * 1., cy + (20 if t > t1 else 0), 37), L, (cx - 260, cy - 80, cx + 90, cy + 80))
        if t0 < t < t1:                                 # тишина: штрихи падения
            S.vec(lambda c: [c.drawLine(cx + d, cy - 60, cx + d, cy - 60 - 170 * (t - t0) / (t1 - t0), ink("#ffffff", .7, 5)) for d in (-26, 0, 26)])
        puff(S, t, cx, G + 24, t1, 26, 3, 2.4, (.96, .86, .62), .95)
        motes(S, t, 30, 3, a=.35)
    return draw_


# ---------- 4. Чертёж ----------
PL = dict(k=232, ox=535, oy=1290)


@F5.shot(pre=.75, post=.6, tr=.7, how="paper", y=1538, grade=dict(vig=.5, sat=1.05, bloom=.25, bth=.75), hot=("колено", "крабы"))
def blueprint(E):
    cam = Cam(0, 0, PL["k"], ox=PL["ox"], oy=PL["oy"])
    k = cam.k
    t_p, t_k, t_v, t_ve, t_kr = E.w("пол"), E.w("колено"), E.w("вода"), E.w("ветер"), E.w("крабы")

    def lines(c):
        L_(c, [cam(-2.0, 0), cam(-1.2, .02), cam(.2, -.01), cam(1.2, .02), cam(2.02, 0)], 3.4)
        for x in (-XP, XP):
            L_(c, [cam(x - .055, -.14), cam(x - .055, EAV)], 3)
            L_(c, [cam(x + .055, -.14), cam(x + .055, EAV)], 3)
        L_(c, [cam(-XF, FLH), cam(XF, FLH), cam(XF, FLH - .09), cam(-XF, FLH - .09)], 3.2, close=True)
        for i in range(1, 16):
            x = -XF + i * 2 * XF / 16
            L_(c, [cam(x, FLH), cam(x, FLH - .09)], 1.6, .6)
        L_(c, [cam(-XR, EAV - .04), cam(-.02, RDG), cam(XR, EAV - .04)], 3.8)
        L_(c, [cam(-XR + .16, EAV - .04), cam(-.02, RDG - .16), cam(XR - .16, EAV - .04)], 2.4, .8)
        L_(c, [cam(-XR, EAV - .04), cam(XR, EAV - .04)], 3)
        for s in (-1, 1):
            for i in range(9):
                u = (i + .6) / 9.4
                x, y = s * XR * (1 - u), lerp(EAV - .04, RDG, u)
                L_(c, [cam(x, y), cam(x + s * .06, y - .20)], 1.7, .65)
        for s in (-1, 1):
            L_(c, [cam(s * .86, 0 + .02), cam(s * .74, FLH - .09)], 1.8, .0) if False else None

    def dims(c, t):
        pl = lambda t0: pulse(t, t0, t0 + .2, t0 + .9, t0 + 1.3)
        dim_t(c, cam(-XF, 0), cam(-XF, FLH), "50 см", seg(t, t_p + .2, t_k + .3, lambda x: x), off=-46, col=HOT, size=52, hot=pl(t_k))
        dim_t(c, cam(-XF, 0), cam(XF, 0), "2,8 м", seg(t, 2.6, 3.3, lambda x: x), off=66, size=42, ta=(0, 50))
        stick(c, *cam(1.76, 0), k, 1.62, u=seg(t, t_k - .3, t_k), arm=[(.11, 1.13), (.17, .7)])
        a = seg(t, t_k - .05, t_k + .3) * (1 - seg(t, t_v + .4, t_v + .8))
        if a > 0:
            c.drawPath(poly([cam(-XF, FLH - .02), cam(1.9, FLH - .02)], False), ink(HOT, .9 * a, 3, dash=(14, 9)))
        p = cam(0, RDG - .02)
        v = seg(t, 2.9, 3.4, eo)
        if v > 0:
            q = cam(-XR + .16, EAV - .04)
            c.drawArc(skia.Rect.MakeLTRB(q[0] - 90, q[1] - 90, q[0] + 90, q[1] + 90), -36 * v, 36 * v, False, ink(HOT, 1, 3.4))
            text(c, "45°", q[0] + 108, q[1] - 18, font(BB, 44), HOT, v, al="l")
        # вода, ветер, крабы проходят под полом
        u = seg(t, t_v - .15, t_v + .5)
        if u > 0:
            for j in range(2):
                P = [cam(x, .10 + .10 * j + .030 * math.sin(x * 5 - t * 5 + j)) for x in np.linspace(-1.95, lerp(-1.95, 1.95, u), 40)]
                L_(c, P, 3.4, .95, "#8fd4ff", wob=0)
        u = seg(t, t_ve - .15, t_ve + .45, eo)
        if u > 0:
            for j, y in enumerate((.34, .41)):
                arrow(c, [cam(-1.9, y), cam(-.6, y + .02), cam(.6, y - .02), cam(1.72 - .3 * j, y)], u, 6, "#dcebff")
        if t > t_kr - .25:
            for i in range(3):
                x = -2.1 + (t - t_kr + .25) * 1.15 - i * .62
                if x < 2:
                    c.save()
                    crab(c, *cam(x, .0), .34 * k, 1, t * 1.8 + i * .3, t, up=.35, col="#ff8f6a")
                    c.restore()
    sf = blueprint_scene(E, lines, dims, "ХИЖИНА НА ОСТРОВЕ", b=3.1)
    E.sfx("splash", t_v, -20)
    E.sfx("whoosh_s", t_ve, -14)
    for i in range(4):
        E.sfx("wood_tick", t_kr + i * .16, -15, rate=1.2)
    return sf


# ---------- 5. Макет ----------
def hut_model():
    M = Maket()
    q = random.Random(3)
    g = M.part("sand")
    g.surf(lambda u, v: (lerp(-2.1, 2.1, u), lerp(-1.7, 1.7, v), .05 * math.sin(u * 7) * math.sin(v * 6) - .16 * (abs(2 * u - 1) ** 8 + abs(2 * v - 1) ** 8)), 26, 20, "sand", "#f0d59a")
    p = M.part("posts")
    dp = .95
    for x in (-XP, XP):
        for y in (-dp, dp):
            p.log((x, y, -.15), (x, y, EAV + .06), .055, .052, n=12, col="#d9b468", t="wood")
    f = M.part("frame")
    for z, e in ((FLH - .13, 1.50), (EAV + .10, 1.66)):
        for y in (-dp, dp):
            f.log((-e, y, z), (e, y, z), .045, .045, n=10, col="#cfa85c", t="wood")
    for z in (FLH - .13, EAV + .10):
        for x in (-XP, XP):
            f.log((x, -dp - .1, z + .02), (x, dp + .1, z + .02), .040, .040, n=10, col="#c49a50", t="wood")
    d = M.part("floor")
    n = 26
    for i in range(n):
        x = -XF + (i + .5) * 2 * XF / n
        d.log((x, -dp - .16, FLH - .04), (x, dp + .16, FLH - .04), .052, .052, n=8, col=q.choice(["#e0bd74", "#d4ae62", "#ecd08c"]), t="wood", wire=i % 6 == 0)
    r = M.part("roof")
    ey, ez = 1.16, EAV - .02
    rz = ez + ey
    r.log((-XR, 0, rz + .02), (XR, 0, rz + .02), .042, .042, n=8, col="#cfa85c", t="wood")
    for sy in (-1, 1):
        for x in np.linspace(-XR + .08, XR - .08, 6):
            r.bar((x, sy * ey, ez), (x, 0, rz), .05, col="#c49a50")
        S_ = lambda x, v: np.array([x, sy * ey * (1 - v) * 1.03, ez + (rz - ez) * v + .03])
        for j in range(6):
            v0, v1 = j / 6 - .03, min(1.0, (j + 1.35) / 6)
            m = 15
            for i in range(m):
                xa = -XR - .06 + (2 * XR + .12) * (i + (.5 if j % 2 else 0)) / m
                if xa > XR - .06:
                    continue
                r.obox(S_(xa, v0) + [0, sy * .012 * j * 0, .014 * j * 0 + .02], (.215, 0, 0), S_(xa, v1) - S_(xa, v0), (0, sy * .016, .028), "thatch", q.choice(["#9cc255", "#86b04a", "#b2c65e", "#7aa544"]), 1, wire=False, v=.10)
    for x in (-XR, XR):
        r.E += [((x, -ey, ez), (x, 0, rz)), ((x, 0, rz), (x, ey, ez))]
    r.E += [((-XR, -ey, ez), (XR, -ey, ez)), ((-XR, ey, ez), (XR, ey, ez))]
    s = M.part("steps")
    for x in (-.98, -.62):
        s.log((x, -1.42, -.05), (x, -1.13, FLH - .02), .026, .026, n=8, col="#cfa85c", t="wood")
    for z in (.13, .32):
        s.log((-1.04, -1.42 + (z + .05) * .52, z), (-.56, -1.42 + (z + .05) * .52, z), .022, .022, n=8, col="#cfa85c", t="wood")
    b = M.part("bed")
    b.box(-.95, -.45, FLH + .02, 1.55, .75, .06, "cloth", "#4f9a94")
    b.box(-.93, -.40, FLH + .07, .34, .60, .07, "cloth", "#fff3e0")
    return M.seal()


@F5.shot(pre=1.0, post=1.9, tr=0, how="cut", y=1562, gaps=[(7, .55)], hot=("сорок", "пять", "градусов"), grade=dict(vig=.5, sat=1.05, bloom=.4, bth=.72))
def model(E):
    M = hut_model() if not eng.DRY else None
    bp = F5.build(3)
    J = [E.w("четыре") - .12, E.w("рама") - .12, E.w("пол") - .12, E.w("крыша") - .35]
    t45 = E.w("сорок")
    N = [("posts", "Столбы", "4 шт, вкопать", 1.5), ("frame", "Рама", "держит пол и крышу", 1.6), ("floor", "Пол", "по колено", 1.7, ("bed",)), ("roof", "Крыша", "скат 45°", 1.9, ("steps",))]
    pops = [j - .42 for j in J]

    def tick(S, t, on):
        u = seg(t, t45 - .1, t45 + .5, eo)
        if u > 0:
            def an(c):
                y0 = -1.16
                a, b, p = M.pt("roof", (XR, y0 * 1.02, EAV - .02)), M.pt("roof", (XR, 0, EAV + 1.14)), M.pt("roof", (XR, 0, EAV - .02))
                a, b, p = map(np.array, (a, b, p))
                c.drawPath(poly([tuple(p), tuple(a), tuple(b)], False), ink("#0b1d36", .5 * u, 14))
                c.drawPath(poly([tuple(a + (p - a) * u), tuple(a), tuple(a + (b - a) * u)], False), ink(HOT, u, 7))
                n1, n2 = (p - a) / np.linalg.norm(p - a), (b - a) / np.linalg.norm(b - a)
                P = [tuple(a + (n1 * (1 - v) + n2 * v) / np.linalg.norm(n1 * (1 - v) + n2 * v) * 96) for v in np.linspace(0, 1, 9)]
                c.drawPath(poly(P, False), ink(HOT, u, 6))
                tag(c, "45°", 850, 520, t, t45, size=84, col=HOT)
            S.vec(an)
    return model_scene(E, M, N, bp, PL, pops, J, zx=(1.22, 1.18), k0=136, k1=200, yaw=(32, 8, -112), pit=(22, -8), floor=None, tick=tick, base=("sand",), snd=["wood_thud", "wood_clack", "wood_clack", "leaves_rustle"], y0=1030, y1=1010, gap=104, late=t45 - .35, x0=742, wire=False)


# ---------- 6. Листья внахлёст ----------
@F5.shot(pre=.5, post=1.1, tr=.7, how="zoom", y=1650, hot=("снизу", "внахлест", "щель"), grade=dict(vig=.26, sat=1.12, bloom=.4))
def thatch(E):
    YH = 1000
    sea = Sea("day", YH, 9, clouds=5)
    sst = Sea("storm", YH, 9, clouds=6)
    k = 284
    L = LDAY
    cam = Cam(0, 0, k, ox=424, oy=1500)
    f = lambda x: 1420 + 8 * math.sin(x * .01)
    g = bake(lambda c: sand(c, f, SEA["day"]["sand"], 8), L.but(rim=[]))
    hut = Hut(cam, L, roof=False)
    pl = palms(L.mul(.95), [(1010, 1440, 760, .10, 28, 330, 5, 2)])
    RW = roof_rows(k)
    n = len(RW)
    sp = [bake(lambda c, i=i: leaf_hang(c, 0, 0, RW[0][3] * k, RW[0][4] * k, i * 7, .22 + .12 * (i % 3)), L, box=(-100, -20, 100, 260)) for i in range(9)]

    def raft_(c):                                      # стропила и обрешётка
        bamboo(c, cam(-XR + .3, RDG + .02), cam(XR - .3, RDG + .02), .045 * k, 19)
        for i, x in enumerate(np.linspace(-XR + .12, XR - .12, 7)):
            bamboo(c, cam(x, EAV), cam(x * .86, RDG), .030 * k, i)
        for j in range(1, 6):
            y = lerp(EAV, RDG, j / 6)
            bamboo(c, cam(-XR + .05 + .02 * j, y), cam(XR - .05 - .02 * j, y), .017 * k, 40 + j)
    rfs = bake(raft_, L)
    t_l, t_s, t_vv, t_vn, t_r, t_ch, t_d, t_sh = E.w("листья"), E.w("снизу"), E.w("вверх"), E.w("внахлест"), E.w("рыбью"), E.w("чешую"), E.w("дождь"), E.w("щель")
    a, b = t_l - .05, t_ch + .35
    T_ = [a + (b - a) * ((i + .2) / n) ** .92 for i in range(n)]
    rn = lambda t: seg(t, t_ch + .5, t_d + .1)
    # герой на лестнице справа
    lx = 1.30

    def fn(t):
        i = sum(1 for x in T_ if x < t)
        j = RW[min(n - 1, i)][0] + (i % 10) / 10
        y = lerp(EAV - 1.05, RDG - 1.62, clamp(j / 5.6))
        w = .10 * math.sin(t * 9) * (t < b)
        p = pose("focus", hr=(-.42 - .05 * w, 1.12 + w), hl=(-.34, 1.00 - w), chest=(-.03, 1.02), head=(-.06, 1.24), tilt=2, fr=(.02, .16 + .10 * max(0, math.sin(t * 3))), fl=(-.02, .0), el=1, er=1) if False else pose("focus", hr=(.40, 1.12 + w), hl=(.30, .96 - w), chest=(.04, 1.02), head=(.08, 1.24), tilt=2, fr=(.08, .16), fl=(-.02, .0))
        e = pose("grin", hr=(.30, 1.02), hl=(-.02, .74), chest=(.0, 1.03), head=(.03, 1.255), tilt=10, ly=.8, fr=(.08, .16), fl=(-.02, 0))
        q = keys(t, (b, p), (b + .35, e), (99, e))
        return alive(dict(q, x=cam(XR + .34, 0)[0], y=cam(0, y)[1], f=-1, pack=False), t, 5)
    E.sfx("amb_waves", 0, -13, dur=E.d + 1, fade=(.5, .7))
    for i in range(n):
        if i % 2 == 0:
            E.sfx("leaves_rustle", T_[i] + .06, -15, rate=1.2 + .1 * (i % 4), pan=RW[i][1] / 2.4, dur=.3)
    E.sfx("pop", t_r - .3, -15)
    E.sfx("amb_rain", t_ch + .5, -7, dur=E.d - t_ch + .6, fade=(.5, .7))
    E.sfx("amb_rain_leaves", t_ch + .5, -9, dur=E.d - t_ch + .6, fade=(.5, .7))
    E.sfx("thunder_far", t_d - .1, -13)

    def over(c, t):
        def fsh(c):                                    # рыба с чешуёй
            x, y = 200, 150
            b_ = blob([(x - 128, y), (x - 40, y - 78), (x + 80, y - 62), (x + 150, y), (x + 80, y + 62), (x - 40, y + 74)])
            c.drawPath(blob([(x - 110, y), (x - 176, y - 66), (x - 160, y), (x - 176, y + 66)]), ink("#5fb0c4"))
            c.drawPath(b_, ink("#8fd0dc"))
            c.save()
            c.clipPath(b_, skia.ClipOp.kIntersect, True)
            for i in range(9, -2, -1):
                for j in range(-4, 5):
                    X, Y = x - 120 + i * 24, y + j * 27 + (13 if i % 2 else 0)
                    u = seg(t, t_r - .2 + (9 - i) * .04, t_r + .1 + (9 - i) * .04)
                    if u > 0 and X < x + 84:
                        c.drawCircle(X, Y, 21 * u, ink("#000", shader=lin((X - 20, Y), (X + 20, Y), ["#4f9fb8", "#a9e0e8"])))
                        c.drawCircle(X, Y, 21 * u, ink("#2f6f88", .8, 2.4))
            c.restore()
            c.drawCircle(x + 106, y - 12, 11, ink("#ffffff"))
            c.drawCircle(x + 109, y - 12, 6, ink("#16262e"))
            c.drawPath(poly(cr([(x + 84, y - 46), (x + 72, y), (x + 84, y + 46)], 5), False), ink("#2f6f88", .9, 4))
        card(c, 46, 330, 400, 300, t, t_r - .4, t_d + .3, fsh)
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (0, -10, 1.06, 0), (-8, -70, 1.0, 0), seed=7))
        r = rn(t)
        tn = tuple(lerp(1, v, r) for v in (.74, .80, .88))
        sea.back(S, t)
        if r > 0:
            for q, p in ((sst.sky, .03), (sst.sea, .18)):
                S.put(q, p, r)
            for c_, (dx, dy, v) in zip(sst.cl, sst.cp):
                S.put(c_, .06, r, dx=(dx + v * 2 * t + 800) % 1700 - 800, dy=dy)
        sea.waves(S, t, 1440, 8, 1 + r)
        S.put(g, 1, tint=tn)
        palm_put(S, t, pl, k=1 + 1.6 * r, tint=tn)
        hut.draw(S, ladder=False)
        S.put(rfs, 1, tint=tn)
        for i, (j, x, y, w, h) in enumerate(RW):
            if t > T_[i]:
                u = spring(t - T_[i], 2.6, .62)
                X, Y = cam(x, y)
                S.put(sp[(i * 5 + j) % 9], 1, min(1, (t - T_[i]) / .06), dx=X + 160 * (1 - u), dy=Y - 190 * (1 - u), rot=-34 * (1 - u), piv=(0, 0), sway=(3 + 5 * r, .5, 0, -230, i * .4), tint=tuple(v * (1 - .055 * (5 - j) * .5) for v in tn))
        if t > b:
            u = spring(t - b, 2.4, .6)
            S.dyn(lambda c: bamboo(c, cam(-XR + .22, RDG + .10 + .5 * (1 - u)), cam(XR - .22, RDG + .10 + .5 * (1 - u)), .034 * k, 21), L, (cam(-XR, 0)[0], cam(0, RDG + .9)[1], cam(XR, 0)[0], cam(0, RDG - .1)[1]))

        def lad(c):
            for d in (-.20, .20):
                bamboo(c, cam(XR + .34 + d, -.05), cam(XR + .30 + d * .9, RDG - .10), .022 * k, 9)
            for i in range(9):
                y = .15 + i * .28
                bamboo(c, cam(XR + .12, y), cam(XR + .54, y), .017 * k, i)
        S.dyn(lad, L.mul(lerp(1, .82, r)), (cam(XR, 0)[0], cam(0, RDG)[1], cam(XR + .8, 0)[0], cam(0, -.1)[1]))
        man(S, t, fn, k, L.mul(lerp(1, .84, r)), "island", sh=0)
        if r > 0:
            rain_(S, t, int(320 * r), 3, 1600, (50, 130), (.10, .34), (1.3, 2.8), -.10)

            def dr(c):                                 # капли бегут по листьям вниз и срываются с края
                q = random.Random(5)
                for i in range(34):
                    x, ph, T = q.uniform(-XR + .1, XR - .1), q.random(), q.uniform(1.0, 1.7)
                    v = ((t + ph * T) % T) / T
                    if v < .78:
                        y = lerp(RDG - .1, EAV - .06, (v / .78) ** 1.3)
                        X, Y = cam(x + .012 * math.sin(v * 30), y)
                        c.drawPath(blob([(X, Y - 15), (X - 6, Y), (X, Y + 7), (X + 6, Y)]), ink("#dff6ff", .95 * r))
                    else:
                        w_ = (v - .78) / .22
                        X, Y = cam(x, EAV - .10)
                        c.drawLine(X, Y + 380 * w_ * w_, X, Y + 380 * w_ * w_ + 26, ink("#dff6ff", .9 * r, 4.5))
            S.vec(dr)
        motes(S, t, 24, 3, a=.35 * (1 - r))
    return draw_


# ---------- 7. Вода ----------
@F5.shot(pre=.5, post=1.1, tr=.6, how="mix", y=1650, hot=("скорлупу", "нельзя", "дождь"), grade=dict(vig=.34, sat=1.10, bloom=.42))
def water(E):
    YH = 960
    sea = Sea("storm", YH, 11, clouds=7)
    k = 330
    L = Light(((.84, .90, .96), (.66, .74, .80)), sun=(-.6, -.7, (.9, .97, 1), .16), rim=[(5, 4, (.9, 1, 1), .45, 2)])
    cam = Cam(0, 0, k, ox=250, oy=1440)
    f = lambda x: 1370 + 8 * math.sin(x * .01)
    g = bake(lambda c: sand(c, f, SEA["storm"]["sand"], 9), L.but(rim=[]))
    hut = Hut(cam, L, gut=True)
    pl = palms(L.mul(.9), [(1080, 1390, 700, .06, 26, 320, 5, 2)])
    t_k, t_p, t_s, t_m, t_n, t_d, t_mo = E.w("крыши"), E.w("пусти"), E.w("скорлупу"), E.w("море"), E.w("нельзя"), E.w("дождь"), E.w("можно")
    ex, ey = cam(XR + .28, EAV - .30)                     # конец жёлоба
    sx, sy = ex + 14, 1424
    fill = lambda t: seg(t, t_s - .35, t_d, lambda x: x)
    X = 770

    def fn(t):
        a = pose("smile", hr=(-.22, .84), hl=(-.12, .70), chest=(.0, 1.02), head=(.0, 1.245), tilt=-4, ly=-.6, lx=-.2, f=-1)
        no = pose("cold", hr=(.34, .98), hl=(.10, .66), chest=(-.03, 1.02), head=(-.05, 1.24), tilt=6, lx=.9, f=1, smile=-1, eye=.7)
        cup = pose("smile", hr=(.24, .92), hl=(.20, .88), chest=(.0, 1.03), head=(.02, 1.25), tilt=0, ly=-.4, f=1)
        dk = pose("sleep", hr=(.13, 1.16), hl=(.10, 1.12), chest=(-.03, 1.03), head=(-.03, 1.25), tilt=22, f=1)
        ah = pose("grin", hr=(.24, .90), hl=(.20, .86), chest=(.0, 1.04), head=(.02, 1.26), tilt=4, f=1)
        p = keys(t, (t_m - .25, a), (t_m + .05, no), (t_n + .55, no), (t_d - .1, cup), (t_d + .2, dk), (t_mo + .1, dk), (t_mo + .45, ah), (99, ah))
        return alive(dict(p, x=X, y=1452, pack=False), t, 5)
    E.sfx("amb_rain", 0, -9, dur=E.d + 1, fade=(.5, .7))
    E.sfx("amb_waves", 0, -13, dur=E.d + 1, fade=(.5, .7))
    E.sfx("drops", t_p, -6, dur=E.d - t_p + .5, fade=(.3, .6))
    E.sfx("pop", t_m, -15)
    E.sfx("nail_ping", t_n + .05, -18, rate=.7)
    E.sfx("sip", t_d + .25, -7)
    E.sfx("sip", t_mo + .05, -7, rate=1.1)
    E.sfx("shine", t_mo + .3, -18)

    def over(c, t):
        def g1(c):                                     # морская вода: соль
            glass(c, 150, 236, 130, 170, .85, "#4f9fc8", t=t)
            for i in range(18):
                r = random.Random(i)
                v = (t * .35 + r.random()) % 1
                x, y = 150 + r.uniform(-42, 42), 84 + 140 * v
                c.save()
                c.translate(x, y)
                c.rotate(r.uniform(0, 90))
                c.drawRect(skia.Rect.MakeLTRB(-6, -6, 6, 6), ink("#ffffff", .95))
                c.restore()
            cross(c, 236, 74, 34, t, t_n - .1, w=10)
            text(c, "море", 150, 296, font(BB, 44), INK)

        def g2(c):
            glass(c, 150, 236, 130, 170, .85 * seg(t, t_d - .3, t_d + .3), "#8fe0ff", t=t)
            for i in range(4):
                v = (t * 1.5 + i / 4) % 1
                x = 120 + i * 22
                c.drawPath(blob([(x, 20 + 50 * v), (x - 6, 34 + 50 * v), (x, 42 + 50 * v), (x + 6, 34 + 50 * v)]), ink("#bfeeff", math.sin(math.pi * v)))
            tick_(c, 236, 74, 34, t, t_mo - .1, w=10)
            text(c, "дождь", 150, 296, font(BB, 44), INK)
        card(c, 390, 300, 300, 330, t, t_m - .1, 99, g1)
        card(c, 716, 300, 300, 330, t, t_d - .35, 99, g2)
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (-20, 10, 1.0, 0), (20, 0, 1.06, 0), seed=8))
        sea.back(S, t)
        sea.waves(S, t, 1390, 9, 1.5)
        S.put(g, 1)
        palm_put(S, t, pl, k=2.2)
        rain_(S, t, 200, 1, 1200, (26, 60), (.08, .22), (1, 1.6))
        hut.draw(S, L=L, people=lambda c: owl(c, *cam(.55, FLH), .46 * k, look=(1, .2), lid=max(.3, owl_blink(t)), sq=1 + .02 * math.sin(t * 2), wear=coco_helm()))

        def dr(c):                                     # с листьев в жёлоб
            q = random.Random(5)
            for i in range(22):
                x, ph, T = q.uniform(-1.0, XR - .1), q.random(), q.uniform(.5, .9)
                v = ((t + ph * T) % T) / T
                X_, Y_ = cam(x, EAV - .06)
                yb = cam(0, EAV - .10 - .16 * (x + XR) / (2 * XR + .34))[1]
                c.drawCircle(X_, lerp(Y_, yb, v * v), 4.5, ink("#dff6ff", .95))
            a, b = np.array(cam(-1.2, EAV - .115)), np.array([ex, ey + 6])
            for i in range(16):                        # поток в жёлобе
                v = (t * .9 + i / 16) % 1
                z = a + (b - a) * v
                c.drawOval(skia.Rect.MakeLTRB(float(z[0]) - 15, float(z[1]) - 10, float(z[0]) + 15, float(z[1]) - 2), ink("#bfeeff", .8))
            u = seg(t, t_p - .1, t_p + .35, ei)
            if u > 0:                                  # струйка
                y1 = lerp(ey, sy - 74, u)
                P = [(ex + 3 * math.sin(y * .03 - t * 16), y) for y in np.linspace(ey, y1, 14)]
                c.drawPath(poly(P, False), ink("#5fb8dc", .9, 13))
                c.drawPath(poly(P, False), ink("#dff8ff", .95, 6))
                if u >= 1:
                    for i in range(7):
                        v = (t * 2.6 + i / 7) % 1
                        an = -2.4 + i * .28
                        c.drawCircle(ex + math.cos(an) * 46 * v, sy - 76 + math.sin(an) * 40 * v + 60 * v * v, 4 * (1 - v) + 1, ink("#e8fbff", .9 * (1 - v)))
        have = t < t_d - .35
        contact(S, sx, sy + 4, 80, .35)
        S.dyn(lambda c: shell(c, sx - 8, sy, 78, fill(t), t), L, (sx - 110, sy - 120, sx + 100, sy + 20))
        S.vec(dr)

        def cp(c, wh, h, a, kk, z):
            if wh == "r" and z == 0 and t > t_d - .35:
                pass
        man(S, t, fn, k, L, "island", sh=.3)
        if t > t_d - .30:                              # скорлупа в руках
            p = {**P0, **fn(t)}
            h = (hand(p, k) + hand(p, k, "hl")) / 2
            an = -52 * pulse(t, t_d, t_d + .2, t_mo + .1, t_mo + .4)

            def sh_(c):
                c.save()
                c.translate(float(h[0]) + 16, float(h[1]) + 18)
                c.rotate(an)
                shell(c, 0, 14, 42, .8 * (1 - seg(t, t_d + .2, t_mo + .2)), t)
                c.restore()
            S.dyn(sh_, L, (h[0] - 90, h[1] - 90, h[0] + 110, h[1] + 90))
        rain_(S, t, 260, 3, 1700, (60, 150), (.12, .36), (1.4, 3.0))
    return draw_


# ---------- 8. Крабы ----------
@F5.shot(pre=.6, post=1.3, tr=.9, how="mix", y=1700, hot=("крабы", "ботинок", "спорь"), grade=dict(vig=.46, sat=1.10, bloom=.55))
def crabs(E):
    YH = 900
    sea = Sea("night", YH, 13, stars=170, clouds=4)
    k = 330
    L = Light(((.44, .56, .76), (.30, .38, .54)), sun=(.6, -.7, (.6, .82, 1), .30), rim=[(-4, 5, (.65, .88, 1), .75, 2)])
    cam = Cam(0, 0, k, ox=560, oy=1440)
    Li = Light(((.36, .36, .44), (.36, .34, .40)))
    lamps = [(*cam(-.80, EAV - .30), 1.15 * k, (1, .68, .36), .95)]
    f = lambda x: 1360 + 8 * math.sin(x * .01)
    g = bake(lambda c: sand(c, f, SEA["night"]["sand"], 10), L.but(rim=[]), lamps=[(cam(-.7, 0)[0], 1420, 420, (1, .66, .34), .35)])
    hut = Hut(cam, L, lamps, Li)
    pl = palms(L.mul(.85), [(40, 1390, 760, .04, 28, 330, 5, 2)])
    t_p, t_k, t_z, t_o, t_b, t_n, t_s, t_ni = E.w("придут"), E.w("крабы"), E.w("заберут"), E.w("один"), E.w("ботинок"), E.w("не"), E.w("спорь"), E.w("ними")
    bx, by = cam(.62, 0)[0], 1462                         # ботинки
    v_ = 205.                                            # скорость крабов
    go = t_o + .15

    def boot(c, x, y, s, a=0.):
        c.save()
        c.translate(x, y)
        c.rotate(a)
        c.drawPath(blob([(-.40 * s, -1.0 * s), (.12 * s, -1.0 * s), (.16 * s, -.46 * s), (.62 * s, -.34 * s), (.70 * s, -.06 * s), (.62 * s, 0), (-.42 * s, 0), (-.44 * s, -.4 * s)]), ink("#000", shader=lin((-.3 * s, -s), (.4 * s, 0), ["#9a6440", "#6b4029", "#3f2416"])))
        c.drawLine(-.46 * s, 0, .72 * s, 0, ink("#2a1710", 1, .13 * s))
        c.drawPath(poly(cr([(-.40 * s, -.88 * s), (-.12 * s, -.92 * s), (.13 * s, -.88 * s)], 5), False), ink("#b98258", 1, .12 * s))
        for i in range(3):
            c.drawLine(-.02 * s, (-.70 + .16 * i) * s, .20 * s, (-.66 + .16 * i) * s, ink("#e8d2a0", 1, .05 * s))
        c.restore()

    def fn_peek(c, t):
        """Герой высовывается с пола, тянется за ботинком и передумывает."""
        q = dict(hip=(0, .13), kl=1, kr=1)
        u = seg(t, t_z - .1, t_z + .3)
        rch = pulse(t, t_o + .15, t_b, t_b + .2, t_n + .1)
        a = pose("smile", hip=(-.40, .16), chest=(-.02, .30), head=(.22, .36), hr=(.42 + .10 * rch, .02 - .20 * rch), hl=(.10, .02), fl=(-.86, .06), fr=(-.84, .10), tilt=-14 - 8 * rch, lx=.8, ly=-1, eye=1.1, op=.3 * rch, brow=.6)
        b = pose("cold", hip=(-.40, .16), chest=(-.02, .30), head=(.20, .38), hr=(.36, .04), hl=(.10, .02), fl=(-.86, .06), fr=(-.84, .10), tilt=-8, lx=.9, ly=-.7, eye=.8, smile=-.5)
        s_ = pose("smug", hip=(-.40, .16), chest=(-.02, .30), head=(.18, .40), hr=(.34, .05), hl=(.10, .02), fl=(-.86, .06), fr=(-.84, .10), tilt=2, lx=.4, ly=0)
        p = keys(t, (t_n - .05, a), (t_n + .3, b), (t_s + .3, b), (t_ni + .2, s_), (99, s_))
        draw(c, t, lambda z: alive(dict(p, x=cam(.55 + .06 * rch, 0)[0], y=cam(0, FLH)[1], pack=False), z, 4), k * .92, fit="island", scarf=False)
    E.sfx("amb_waves", 0, -8, dur=E.d + 1, fade=(.6, .8))
    E.sfx("amb_crickets", 0, -19, dur=E.d + 1, fade=(.6, .8))
    for i in range(26):
        x = t_p - .5 + i * .19
        if .1 < x < E.d - .1:
            E.sfx("wood_tick", x, -17 - (i % 3), rate=1.3 + .1 * (i % 4), pan=lerp(.8, -.3, i / 26))
    E.sfx("pop", go, -14, rate=.8)
    E.sfx("step_sand", go + .1, -10)
    E.sfx("owl_hoot", t_ni + .2, -15)

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (30, -30, 1.0, 0), (30, 46, 1.10, 0), seed=9))
        sea.back(S, t)
        moon(S, 850, 260, 66)
        S.glow(850, YH + 60, 260, "#cfe6ff", .35, 1.7, .1, ey=1.4)
        sea.waves(S, t, 1370, 9, 1.)
        S.put(g, 1)
        palm_put(S, t, pl, k=.9)
        fl = flick(t, k=.06)
        Lp = Li.but(lamps=[(*q[:4], q[4] * fl) for q in lamps], rim=[(4, 5, (1, .8, .5), .4, 2)])

        def ppl(c):
            owl(c, *cam(-.42, FLH), .46 * k, look=(.9, -.6), lid=max(.3, owl_blink(t)), sq=1 + .02 * math.sin(t * 2), wear=coco_helm())
            x, y = cam(-.80, EAV)
            c.drawLine(x, y, x, y + 26, ink("#3a4147", 1, 4))
            lantern_at(c, x, y + 26, .34 * k, 4 * math.sin(t * 1.2))
            fn_peek(c, t)
        hut.draw(S, ppl, Lp, fl, ladder=True)
        x, y = cam(-.80, EAV - .28)
        S.glow(x, y, 1.25 * k, "#ff9a40", .26 * fl, 2)
        S.glow(x, y, .2 * k, "#ffe0a0", .4 * fl, 1.6)
        # крабы: идут справа, двое уносят ботинок влево
        dt = max(0, t - go)

        def cb(c):
            for i in range(6):
                x0 = 1180 + i * 92 + (i % 2) * 30
                yy = 1492 + (i % 3) * 34
                x = x0 - v_ * max(0, t - t_p + .9)
                tgt = (bx + 74 + (i % 2) * 40) if i in (0, 1) else None
                wait = False
                if i in (0, 1):                        # грузчики
                    x = max(x, bx + (-46 if i == 0 else 62))
                    if t > go:
                        x -= v_ * .72 * dt
                        yy = by + 26
                    wait = t < go and x <= bx + (62 if i else -46)
                    yy = lerp(1492 + i * 10, by + 26, seg(t, t_z - .3, go))
                else:
                    x -= 0
                s = 104 - (i % 3) * 10
                if x < -120 or x > 1300:
                    continue
                ph = 0 if wait else (t * 1.9 + i * .3)
                up = 1. if i in (0, 1) and t > go - .15 else .35 + .25 * math.sin(t * 3 + i)
                crab(c, x, yy, s, -1, ph, t + i, up=up, look=-1, bl=1 if blink(t + i * 1.3, i) < .4 else 0)
        S.dyn(lambda c: boot(c, bx - 74, by, 74), L.mul(1.4), (bx - 160, by - 120, bx + 20, by + 20))
        lift = seg(t, go - .1, go + .15, back)
        S.dyn(cb, L.mul(1.5), (-140, 1330, W + 140, 1640))
        S.dyn(lambda c: boot(c, bx + 16 - v_ * .72 * dt, by - 44 * lift + 5 * math.sin(t * 13) * (t > go), 74, -7 * lift + 5 * math.sin(t * 13) * (t > go)), L.mul(1.5), (bx - 100 - v_ * dt, by - 200, bx + 130, by + 30))
        flies(S, t, 6, 12, (60, 700, 1020, 1200))
    return draw_


# ---------- 9. Второй этаж ----------
@F5.shot(pre=.8, post=2.9, tr=1.0, how="mix", y=1640, hot=("спи", "втором"), grade=dict(vig=.48, sat=1.08, bloom=.5, bth=.66))
def sleep(E):
    YH = 890
    sea = Sea("night", YH, 13, stars=0, clouds=8)
    k = 318
    L = Light(((.40, .52, .70), (.28, .37, .52)), sun=(.5, -.8, (.5, .72, .95), .24), rim=[(-4, 5, (.6, .85, 1), .65, 2)])
    cam = Cam(0, 0, k, ox=540, oy=1370)
    Li = Light(((.34, .32, .38), (.36, .32, .36)))
    lamps = [(*cam(-.84, EAV - .30), 1.35 * k, (1, .66, .34), 1.05)]
    hut = Hut(cam, L, lamps, Li)
    pl = palms(L.mul(.8), [(-20, 1420, 800, .06, 30, 350, 5, 2), (1110, 1400, 620, .02, 26, 300, 8, 0)])
    f = lambda x: 1300 + 8 * math.sin(x * .01)
    g = bake(lambda c: sand(c, f, SEA["night"]["sand"], 12, shells=False), L.but(rim=[]))
    t_l, t_d, t_m, t_a, t_v, t_sp = E.w("листьям"), E.w("дышит"), E.w("море"), E.w("а"), E.w("втором"), E.w("спи")
    dim_ = lambda t: 1 - .52 * seg(t, t_sp - .3, t_sp + 1.6)
    E.sfx("amb_rain_leaves", 0, -4, dur=E.d + 1, fade=(.9, 2.2))
    E.sfx("amb_rain", 0, -12, dur=E.d + 1, fade=(.9, 2.2))
    E.sfx("amb_waves", 0, -8, dur=E.d + 1, fade=(.9, 2.2))
    E.sfx("thunder_far", t_a + .3, -17, pan=.4)
    E.sfx("yawn", t_a - .1, -20)
    Rw = random.Random(8)

    def draw_(S, t):
        S.begin(t, Cam2(5 * wob(t, 1, .1), lerp(-30, 46, seg(t, .5, t_m)) - 90 * seg(t, t_a - .2, t_sp + .6) + 5 * wob(t, 2, .1), lerp(1.0, 1.05, seg(t, 0, t_m)) + .14 * seg(t, t_a - .2, E.d)))
        sea.back(S, t, tint=(.74, .82, .92))
        rain_(S, t, 260, 1, 1100, (26, 60), (.08, .22), (1, 1.6))
        sea.waves(S, t, 1330, 9, 1.35)
        S.put(g, 1)
        palm_put(S, t, pl, k=1.8)
        fl = flick(t, k=.07) * dim_(t)
        Lp = Li.but(lamps=[(*q[:4], q[4] * fl) for q in lamps], rim=[(4, 5, (1, .8, .5), .4 * dim_(t), 2)])
        yb = 1392 + 26 * math.sin(t * .95)                 # море дышит под полом

        def under():
            wash(S, t, 1292, yb + 40, "#2f7a8c", "#dff2ff", .80, 15, "#1c5a74", 2)
            ripples(S, t, 1310, 1420, 18, 6, "#dff2ff", .40)
        sl = seg(t, t_sp - .4, t_sp)
        yw = pulse(t, t_a - .25, t_a + .05, t_a + .55, t_a + .9)

        def ppl(c):
            lying(c, t, k * .90, *cam(-.52, FLH + .02), mood="smile", eye=lerp(.75 * blink(t, 3), 0, max(sl, yw)), op=.9 * yw, smile=.7 * (1 - yw), hl=(.10, .86), hr=(.12, .90), fit="island", blanket=("#e8a04a", "#c46f34", "#7a3a20"), stripes="#fff0cf", br=1 + .6 * sl)
            owl(c, *cam(.98, FLH), .44 * k, sleep=lerp(.55, 1, seg(t, .5, 2.2)), lid=.5, sq=1 + .02 * math.sin(t * 1.5), tilt=4 * math.sin(t * .7), wear=coco_helm())
            x, y = cam(-.84, EAV)
            c.drawLine(x, y, x, y + 26, ink("#3a4147", 1, 4))
            lantern_at(c, x, y + 26, .34 * k, 5 * math.sin(t * 1.3))
        hut.draw(S, ppl, Lp, fl, under=under)
        x, y = cam(-.84, EAV - .28)
        S.glow(x, y, 1.4 * k, "#ff9a40", .30 * fl, 2)
        S.glow(x, y, .2 * k, "#ffe0a0", .42 * fl, 1.6)
        for i in range(4):                             # свет на воде под полом
            S.glow(x + 60 + 22 * math.sin(t * 1.7 + i), 1330 + i * 26, 130, "#ffa040", .16 * fl, 1.7, ey=.28)

        def fr_(c):                                    # волна вокруг столбов
            for s in (-1, 1):
                X = cam(s * XP, 0)[0]
                for i in range(2):
                    u = (t * .5 + i * .5 + (s > 0) * .25) % 1
                    c.drawOval(skia.Rect.MakeLTRB(X - 26 - 60 * u, yb - 32 - 11 * u, X + 26 + 60 * u, yb - 14 + 11 * u), ink("#dff2ff", .7 * (1 - u), 3.4))
            q = random.Random(5)
            for i in range(30):                        # капли с края крыши
                xx, ph, T = q.uniform(-XR + .05, XR - .05), q.random(), q.uniform(.6, 1.2)
                v = ((t + ph * T) % T) / T
                X_, Y_ = cam(xx, EAV - .10)
                yy = Y_ + (yb - 30 - Y_) * v * v
                c.drawLine(X_, yy, X_, yy + 12 + 22 * v, ink("#dff2ff", .75, 3.4))
            for i in range(34):                        # брызги на листьях
                r = random.Random(i)
                T = r.uniform(.25, .5)
                v = ((t + r.random() * 3) % T) / T
                u = r.uniform(.0, 1)
                xx, yy = cam(r.uniform(-1, 1) * (XR - .30 * u), lerp(EAV + .05, RDG + .06, u))
                for j in range(3):
                    a = -2.4 + j * .85
                    c.drawLine(xx + (4 + 20 * v) * math.cos(a), yy + (4 + 20 * v) * math.sin(a) + 12 * v * v, xx + (9 + 27 * v) * math.cos(a), yy + (9 + 27 * v) * math.sin(a) + 12 * v * v, ink("#dff0ff", .55 * (1 - v), 2))
        S.vec(fr_)
        rain_(S, t, 260, 9, 1700, (60, 150), (.12, .36), (1.5, 3.0), -.12)
        S.vec(lambda c: zzz(c, t, *cam(-.50, FLH + .42), t_sp + .5, .8))
        end_fade(S, E, t)
    return draw_


if __name__ == "__main__":
    main(F5)
