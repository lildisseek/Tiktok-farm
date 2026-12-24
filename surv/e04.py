"""Серия 4 «Плот с домиком»."""
from beast import *
from lib import *
from e02 import log_end

F4 = mk(4, "plot", "Плот с домиком", music=dict(key=-5, bpm=84, seed=4, form="ABAC", lead="vibraphone", arp="acoustic_guitar_nylon"), cover=(9, 4.4, ["ПЛОТ С ДОМИКОМ"], 420, dict(sub=-125, cam=(0, -60, .92))))
PINE = dict(base="#a8764c", lo="#5c3a24", hi="#d9ab78")
WET = dict(base="#6d523c", lo="#38281d", hi="#97755a")


def cap_owl(c, T, s, z):
    """Капитанская фуражка."""
    if z == 1:
        c.drawPath(blob([T(-.29, .88), T(-.33, 1.03), T(-.10, 1.12), (T(.16, 1.12)), T(.34, 1.02), T(.28, .88)]), ink("#000", shader=lin(T(0, 1.12), T(0, .88), ["#ffffff", "#cfd9e4"])))
        c.drawPath(poly(cr([T(-.28, .89), T(0, .935), T(.28, .89)], 6), False), ink("#24375e", 1, .085 * s))
        c.drawPath(blob([T(-.20, .86), T(0, .80), T(.20, .86), T(0, .90)]), ink("#141c30"))
        c.drawCircle(*T(0, .945), .038 * s, ink("#ffc85a"))


def raft(c, cam, house="low", seed=1, deck=True, blur_back=False):
    """Плот сбоку: y=0 — ватерлиния; домик открыт к зрителю."""
    k = cam.k
    limb(c, [cam(-1.78, .02), cam(-.6, .03), cam(.7, .015), cam(1.78, .02)], [.145 * k, .150 * k, .148 * k, .140 * k], seed=seed, crack=1.2, n=30, **PINE)
    for x in (-1.45, -.5, .5, 1.45):
        log_end(c, *cam(x, -.165), .048 * k, int(x * 9))
        log_end(c, *cam(x, .205), .052 * k, int(x * 7))
        for d in (-.052, .052):
            rope(c, [cam(x + d, .235), cam(x + d * 1.25, .03), cam(x + d, -.19)], .036 * k, seed=3)
    if deck:
        for i in range(4):
            a = -1.62 + i * .81
            plank(c, rect(cam, a, .235, a + .80, .285), "#c08a55", 20 + i, var=.06)
    if house:
        h = {"low": .86, "tall": 2.15}[house]
        w0, w1 = (-1.02, .94) if house == "low" else (-.62, .56)
        y0 = .285
        n = 13 if house == "low" else 8
        for i in range(n):                             # задняя стенка — жерди
            x = w0 + (w1 - w0) * i / n
            plank(c, rect(cam, x + .004, y0, x + (w1 - w0) / n - .004, y0 + h), "#8a6440", 40 + i, along=1, var=.09)
        c.drawPath(poly(rect(cam, w0, y0 + h * .55, w1, y0 + h)), ink("#1a0f08", .42, blur=.08 * k))
        if house == "tall":
            window(c, cam, (w0 + w1) / 2, y0 + 1.42, .42, .46, "dark")
            for x in (w0 + .30, w0 + .62):
                pass
        for x in (w0 - .03, w1 - .04):
            limb(c, [cam(x + .035, y0 - .01), cam(x + .035, y0 + h + .06)], [.040 * k, .036 * k], seed=int(x * 9) + 5, crack=.9, **PINE)
        # крыша: камыш рядами
        r = random.Random(5)
        x0, x1 = w0 - .20, w1 + .20
        rows = 3
        H_ = .40 if house == "low" else .46
        for j in range(rows):
            yb = y0 + h - .07 + H_ * j / rows * .92
            ins = .055 * j
            m = int((x1 - x0) / .030)
            for i in range(m):
                x = x0 + ins + (x1 - x0 - 2 * ins) * (i + r.random()) / m
                ln = H_ / rows * 1.65
                col = r.choice(["#d9b45e", "#c49a48", "#e8c878", "#a87f3a", "#b98f45"])
                c.drawLine(*cam(x, yb - r.uniform(0, .035)), *cam(x + (0 - (x - (x0 + x1) / 2)) * .05, yb + ln), ink(mul(col, 1 - .10 * (rows - 1 - j)), 1, .026 * k))
            c.drawPath(poly([cam(x0 + ins, yb + .10), cam(x1 - ins, yb + .10)], False), ink("#7a5a2c", .55, .012 * k))
        limb(c, [cam(x0 + .14, y0 + h + H_ + .06), cam(x1 - .14, y0 + h + H_ + .06)], [.036 * k, .034 * k], seed=9, crack=.8, **PINE)
    return


def raft_set(k, x, y, L, house="low", lamps=(), extra=None, box=None):
    cam = Cam(0, 0, k, ox=x, oy=y)

    def d(c):
        raft(c, cam, house)
        if extra:
            extra(c, cam)
    return cam, bake(d, L, lamps=lamps)


def bob(t, a=1., s=0.):
    """Качка: (dy, угол)."""
    return (5.5 * math.sin(t * 1.7 + s) + 2.5 * math.sin(t * 2.9 + s * 2)) * a, (.75 * math.sin(t * 1.25 + s + .8) + .3 * math.sin(t * 2.3 + s)) * a


def mv(p, cam, dx, dy, a):
    """Точка плота после качки: поворот вокруг ватерлинии."""
    q = np.array(p, float) - np.array(cam(0, 0))
    r = math.radians(a)
    return np.array(cam(0, 0)) + np.array([q[0] * math.cos(r) - q[1] * math.sin(r), q[0] * math.sin(r) + q[1] * math.cos(r)]) + [dx, dy]


def on_raft(c, cam, dx, dy, a, fn):
    c.save()
    o = cam(0, 0)
    c.translate(dx, dy)
    c.rotate(a, *o) if False else (c.translate(*o), c.rotate(a), c.translate(-o[0], -o[1]))
    fn(c)
    c.restore()


class River:
    """Дальний берег: лес, трава у воды, камыш; отражение настоящее."""

    def __init__(s, pal, YB, seed=30, k=.9, mist_=.7, stars=0, L=None, reeds=True, grass_=("#4d7a35", "#76a344", "#b4cf62"), bank="#6b5136", firn=None):
        s.YB = YB
        s.w = Woods(pal, YB - 20, seed, k=k, mist_=mist_, stars=stars, firn=firn)
        f = lambda x: YB - 16 + 5 * math.sin(x * .012 + seed)
        L = L or NOL

        def d(c):
            c.drawPath(poly([(x, f(x)) for x in range(-MX, W + MX + 20, 20)] + [(W + MX, YB + 3), (-MX, YB + 3)]), ink("#000", shader=lin((0, YB - 20), (0, YB + 3), [bank, mul(bank, .5)])))
            grass(c, f, -MX, W + MX, 620, 34, list(grass_), seed)
            if reeds:
                r = random.Random(seed)
                for _ in range(26):
                    x = r.choice([r.uniform(-MX, 260), r.uniform(800, W + MX), r.uniform(-MX, W + MX)])
                    h = r.uniform(60, 120)
                    a = r.uniform(-12, 12)
                    c.drawLine(x, YB + 2, x + a, YB - h, ink(mul(grass_[1], .8), 1, 3))
                    if r.random() < .5:
                        c.drawLine(x + a * .9, YB - h * .92, x + a, YB - h - 6, ink("#6b4426", 1, 8))
        s.b = bake(d, L)

    def back(s, S, t, tint=(1, 1, 1), par=(.10, .22, .40), pb=.55):
        s.w.back(S, t, tint=tint, par=par)
        S.put(s.b, pb, tint=tint, sway=(3, .3, s.YB, 90))


DAYW = dict(tint=(.66, .84, .86), deep=(.05, .24, .27), k=(.86, .34))
DUSKW = dict(tint=(.80, .74, .80), deep=(.10, .12, .20), k=(.88, .36))
NIGHTW = dict(tint=(.62, .80, .96), deep=(.02, .06, .13), k=(.92, .50))


# ---------- 1. Идти или плыть ----------
@F4.shot(pre=.5, post=.95, y=1560, hot=("людям", "плыть", "лежа"), grade=dict(vig=.36, sat=1.10, bloom=.45))
def hook(E):
    YB, YR, G = 985, 1165, 1300
    k = 300
    PX = 1130
    L = Light(((1.0, .97, .88), (.80, .86, .82)), sun=(-.8, -.6, (1, .82, .55), .30), rim=[(5, 5, (1, .92, .66), .5, 2)])
    rv = River(MORN, YB, 31, L=L)
    ry = rays_bake(80, -80, 28, 74, 8, "#fff0b0", .30, 5)
    t_r, t_l, t_i, t_a, t_p, t_le = E.w("река"), E.w("людям"), E.w("идти"), E.w("а"), E.w("плыть"), E.w("лежа")
    f = lambda x: G + 10 * math.sin(x * .006) + max(0, (x - 1010)) ** 1.35 * .16
    box = (-MX, G - 160, 1950, H + MY)

    def nb(c):                                         # ближний берег с тропой
        soil(c, f, H + MY, 4, ("#8f9a4a", "#6d6a36", "#4a3c26"), -MX, 1910, 14, 0, 4)
        c.drawPath(poly(cr([(-200, G + 46), (200, G + 62), (700, G + 58), (980, G + 80), (1080, G + 190), (900, G + 200), (300, G + 130), (-200, G + 120)], 8, True)), ink("#c9a56a", .85, blur=10))
        grass(c, f, -MX, 1750, 860, 56, ["#5f8a3a", "#8fb04a", "#c9d86a"], 8)
        for x, y, s in ((90, G + 210, 26), (600, G + 230, 20), (420, G + 300, 30)):
            stone_(c, x, y, s, x)
        fern(c, 60, G + 60, 190, 1, "#8fb04a", "#567a35", 3)
        mushroom(c, 690, G + 70, 40)
    near_ = bake(nb, L.but(rim=[]), box=box)
    LR = L
    cam, rs = raft_set(270, 540, YR, LR)
    kr = cam.k
    X0, X1, tw = -260, 1000, t_a + .5

    def fn(t):
        p = walkto(t, X0, X1, -.5, tw, G + 30, k, .92, "cold", e=lambda x: x)
        tr = dict(p)
        tr["head"] = (p["head"][0] + .03, p["head"][1] - .04)
        tr["tilt"] = -10
        tr["eye"], tr["smile"] = .7, -.4
        return alive(tr, t, 3)
    pan = lambda t: PX * seg(t, t_a - .15, t_p + .35, eio)
    rx = lambda t: PX - 330 + 300 * eo(clamp((t - t_a + .1) / 1.9)) + 20 * (t - t_a)
    steps(E, "step_grass", X0, X1, -.5, tw, k, .92, -13, e=lambda x: x)
    E.sfx("amb_birds", 0, -13, dur=E.d + 1, fade=(.5, .8))
    E.sfx("amb_river", 0, -11, dur=E.d + 1, fade=(.5, .8))
    E.sfx("whoosh_l", t_a - .1, -18)
    E.sfx("splash", t_p - .15, -17)
    E.sfx("owl_hoot", t_le + .35, -15)
    E.over = title_over("плот с домиком", y=300)

    def draw_(S, t):
        x = pan(t)
        S.begin(t, Cam2(x + 5 * wob(t, 1, .12), 5 * wob(t, 2, .1), 1.02 + .05 * seg(t, 0, E.d)))
        rv.back(S, t, par=(.05, .09, .13), pb=.17)
        S.glow(130, 130, 1200, "#fff1b8", .50, 1.9, .1)
        rays_(S, t, ry, .9)
        a = seg(t, t_l - .25, t_l + .3)
        if a > 0:                                      # деревня вдали: крыша, окно, дымок
            hx, hy = 830 + x * .13, YB - 150

            def vill(c):
                c.clipRect(skia.Rect.MakeLTRB(-200, 0, 2400, YB - 20))
                for j, (ox, s) in enumerate(((0, 1.), (96, .72))):
                    X, Y = hx + ox, hy + 26 * (1 - a) + j * 8
                    c.drawRect(skia.Rect.MakeLTRB(X - 46 * s, Y - 40 * s, X + 46 * s, Y + 24 * s), ink("#9a6a48", a))
                    c.drawPath(poly([(X - 62 * s, Y - 38 * s), (X, Y - 92 * s), (X + 62 * s, Y - 38 * s)]), ink("#b5523c", a))
                    c.drawRect(skia.Rect.MakeLTRB(X - 15 * s, Y - 26 * s, X + 15 * s, Y + 4 * s), ink("#ffd36b", a))
                    c.drawRect(skia.Rect.MakeLTRB(X + 22 * s, Y - 92 * s, X + 36 * s, Y - 56 * s), ink("#7a5038", a))
                c.drawPath(blob([(hx - 170, hy + 160), (hx - 130, hy + 34), (hx, hy + 14), (hx + 170, hy + 30), (hx + 260, hy + 160)]), ink("#8fb07a", a))
            S.vec(vill, .13)
            S.glow(hx, hy - 12, 90, "#ffc85a", .55 * a, 1.8, .13)
            smoke(S, t, hx + 29, hy - 94, 7, 3, 170, 20, (1, .98, .95), .55 * a, (5, 30), 40, p=.13)
        reflect(S, t, YB, YR + 40, 6, p=.17, **DAYW)
        if t > t_a - .3:
            dx = rx(t) - 540 + 330
            dy, an = bob(t, 1.)
            q = 1
            S.put(rs, 1, dx=dx, dy=dy, rot=an, piv=cam(0, 0))

            def ppl(c):
                def z(c):
                    lying(c, t, kr * .90, *cam(-.78, .30), mood="grin" if t > t_le - .1 else "smile", hl=(-.10, 1.36), hr=(.10, 1.33), eye=lerp(1, .0, seg(t, t_le + .05, t_le + .35)), op=0, blanket=("#4f9a94", "#2f6f6c", "#1c4a4a"), stripes="#d8f0e4", cover=.80)
                    owl(c, *cam(1.36, .285), .46 * kr, look=(.9, .1), lid=max(.3, owl_blink(t)), f=1, wear=cap_owl, wing=(0, .1))
                on_raft(c, cam, dx, dy, an, z)
            S.dyn(ppl, LR, (cam(-2, 0)[0] + dx, YR - 1.7 * kr, cam(2, 0)[0] + dx, YR + 60))
            reflect(S, t, YR + 14, None, 9, **DAYW)
        else:
            reflect(S, t, YR + 14, None, 9, **DAYW)
        ripples(S, t, YB + 20, 1760, 70, 2, "#fffbe0", .40, x=(-60, 2300))
        S.put(near_, 1)
        if t < tw + .3:
            man(S, t, fn, k, L)
        mist(S, t, YB - 10, 90, "#fbf6d6", .45, seed=14, p=.2)
        motes(S, t, 50, 3, a=.55)
    return draw_


# ---------- 2. Сухое и сырое ----------
@F4.shot(pre=.5, post=.9, tr=.7, how="leaf", y=1590, hot=("сухие", "тонет", "сверху"), grade=dict(vig=.32, sat=1.12, bloom=.4))
def test(E):
    WL, G = 940, 850
    k = 300
    L = Light(((1, 1, .95), (.84, .90, .88)), sun=(-.7, -.7, (1, .92, .7), .24), rim=[(5, 5, (1, .97, .8), .4, 2)])
    w = Woods(DAY, 800, 90, k=.85, mist_=.6)
    Bx = 300                                            # край берега
    f = lambda x: G + 6 * math.sin(x * .02) + max(0, x - Bx + 40) ** 1.6 * .55
    fb = lambda x: 1500 + 30 * math.sin(x * .008) + 12 * math.sin(x * .03)

    def bk(c):
        c.drawPath(poly([(x, 792 + 4 * math.sin(x * .02)) for x in range(-MX, W + MX + 20, 20)] + [(W + MX, WL), (-MX, WL)]), ink("#86a85a"))
        grass(c, lambda x: 800, -MX, W + MX, 500, 34, ["#4d7a35", "#76a344", "#b4cf62"], 5)
    far = bake(bk, L.but(rim=[]))

    def gr(c):
        soil(c, lambda x: fb(x), H + MY, 5, ("#8d8a68", "#5f6a58", "#3c4a48"), stones=46, roots=0, strata=4)
        soil(c, f, H + MY, 6, ("#8a6844", "#66492f", "#463223"), -MX, 560, 16, 6, 5)
        grass(c, f, -MX, Bx + 10, 260, 50, ["#4d7a35", "#76a344", "#b4cf62"], 8)
    g = bake(gr, L.but(rim=[]))

    def weed(c):
        r = random.Random(4)
        for _ in range(15):
            x = r.uniform(520, W + 100)
            P = [(x, fb(x) + 10)]
            for j in range(5):
                P.append((x + 22 * math.sin(j * 1.3 + x), fb(x) - 44 * (j + 1) * r.uniform(.8, 1.1)))
            c.drawPath(poly(cr(P, 6), False), ink(r.choice(["#4f9a5a", "#3a7f58", "#7ab05a"]), .9, r.uniform(8, 14)))
    wd = bake(weed, L.but(rim=[]))
    t_k, t_v, t_s, t_n, t_d, t_o, t_sv = E.w("кинь"), E.w("воду"), E.w("сырое"), E.w("тонет"), E.w("сухое"), E.w("лежит"), E.w("сверху")
    T1, T2 = t_k + .05, t_d - .75                      # броски
    X1, X2 = 520, 850
    fly = .62
    hl = (Bx - 130, f(170))
    wetL, dryL = bake(lambda c: (limb(c, [(-118, 0), (118, 0)], [46, 44], seed=3, crack=1.4, moss=.5, **WET), log_end(c, 120, 0, 43, 4)), L, box=(-230, -90, 230, 90)), bake(lambda c: (limb(c, [(-118, 0), (118, 0)], [46, 44], seed=5, crack=1.2, **PINE), log_end(c, 120, 0, 43, 5)), L, box=(-230, -90, 230, 90))

    def logp(t, T, X, sub):
        """Положение бревна: (x, y, угол, в воде)."""
        a = np.array([230., 480.])
        if t < T:
            return a[0], a[1], -8, False
        u = (t - T) / fly
        yf = WL + 46 * (2 * sub - 1)
        if u < 1:
            return lerp(a[0], X, u), a[1] + (WL - a[1]) * u - 250 * math.sin(math.pi * u) * .9, lerp(-8, 14, u), False
        v = t - T - fly
        return X + 10 * math.sin(v * .8), yf + 120 * math.exp(-v * 2.1) * math.cos(v * 6.2 - 1.2) * (1 if sub < .8 else .6) + 4 * math.sin(v * 2), 14 * math.exp(-v * 1.6) * math.cos(v * 5) + 1.4 * math.sin(v * 1.5), True

    def fn(t):
        def thr(T):
            hold = pose("focus", hr=(.24, 1.36), hl=(-.10, 1.36), chest=(-.03, 1.03), head=(.0, 1.245), tilt=6, fl=(-.14, 0), fr=(.14, 0), hip=(-.01, .59))
            bk_ = pose("focus", hr=(.10, 1.40), hl=(-.24, 1.36), chest=(-.09, 1.02), head=(-.06, 1.235), tilt=12, fl=(-.18, 0), fr=(.14, 0), hip=(-.05, .58))
            fw = pose("focus", hr=(.46, 1.10), hl=(.34, 1.12), chest=(.10, 1.0), head=(.14, 1.225), tilt=-4, fl=(-.20, .03), fr=(.16, 0), hip=(.03, .58))
            return hold, bk_, fw
        h, b, f_ = thr(0)
        look = pose("smile", hr=(.20, .70), hl=(-.10, .66), chest=(.03, 1.02), head=(.06, 1.245), tilt=-8, lx=.8, ly=-.7)
        meh = pose("cold", hr=(.20, .70), hl=(-.10, .66), chest=(.03, 1.02), head=(.06, 1.245), tilt=-8, lx=.8, ly=-.8)
        yes = pose("grin", hr=(.30, 1.02), hl=(-.10, .66), chest=(.01, 1.03), head=(.04, 1.255), tilt=2, lx=.8, ly=-.4)
        p = keys(t, (T1 - .45, h), (T1 - .14, b), (T1 + .06, f_, eo), (T1 + .35, f_), (T1 + .75, look), (t_s, look), (t_s + .3, meh), (T2 - .75, meh), (T2 - .45, h), (T2 - .14, b), (T2 + .06, f_, eo), (T2 + .35, f_), (T2 + .75, look), (t_sv - .1, look), (t_sv + .2, yes, back), (99, yes))
        return alive(dict(p, x=170, y=f(170) + 4, pack=False), t, 4)
    E.sfx("amb_river", 0, -13, dur=E.d + 1, fade=(.5, .7))
    E.sfx("amb_birds", 0, -18, dur=E.d + 1, fade=(.5, .7))
    for T, p in ((T1, .1), (T2, .4)):
        E.sfx("whoosh_s", T, -13)
        E.sfx("splash", T + fly - .02, -2, pan=p)
        E.sfx("wood_thud", T + fly, -14, pan=p, rate=.8)

    def over(c, t):
        cross(c, X1, 730, 46, t, t_n - .1)
        tag(c, "сырое", X1, 640, t, t_s - .1, size=54)
        tick_(c, X2 + 20, 730, 46, t, t_o)
        tag(c, "сухое", X2 + 20, 640, t, t_d - .1, size=54)
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (-10, -20, 1.0, 0), (24, 16, 1.06, 0), seed=5))
        w.back(S, t)
        S.put(far, .6)
        S.vec(lambda c: c.drawRect(skia.Rect.MakeLTRB(-MX, WL - 70, W + MX, H + MY), ink("#000", shader=lin((0, WL - 70), (0, H), ["#a8d4cf", "#5fa8ac", "#2f7480", "#1c4d5c"], [0, .10, .5, 1]))))
        S.put(wd, 1, sway=(16, .22, 1520, 260))
        S.put(g, 1)
        # лучи под водой
        for i in range(5):
            x = 430 + i * 150 + 30 * math.sin(t * .5 + i)
            S.vec(lambda c, x=x, i=i: c.drawPath(poly([(x, WL), (x + 46, WL), (x + 170, H), (x - 10, H)]), ink("#d8fff0", .07 + .04 * math.sin(t * .9 + i * 1.7), blur=16)))
        L1, L2 = logp(t, T1, X1, .93), logp(t, T2, X2, .42)

        def fs(c):
            for i, (y, s, v, col) in enumerate(((1180, 92, 46, "#e8a04a"), (1330, 120, -34, "#7fb0c0"), (1260, 66, 60, "#c9d86a"))):
                X = (300 + i * 390 + v * t) % 1500 - 200
                fish(c, X if v > 0 else 1080 - X, y + 14 * math.sin(t * 1.3 + i), s, 1 if v > 0 else -1, t + i, col)
        S.dyn(fs, L.mul(.9), (360, 1080, W, 1420))
        man(S, t, fn, k, L)
        for sp, (x, y, a, wt), T in ((wetL, L1, T1), (dryL, L2, T2)):
            if sp is dryL and t < T1 + .9:
                continue
            if t < T:
                p = {**P0, **fn(t)}
                h = (hand(p, k) + hand(p, k, "hl")) / 2
                x, y = h[0], h[1] - 38
            S.put(sp, 1, dx=x, dy=y, rot=a, piv=(0, 0))

        def wt_(c):                                    # толща воды поверх погружённых частей
            P = [(x, WL + 5 * math.sin(x * .017 + t * 2.1) + 3 * math.sin(x * .041 - t * 3)) for x in range(Bx - 14, W + MX, 12)]
            c.drawPath(poly(P + [(W + MX, H + MY), (Bx + 74, H + MY)] + [(x, f(x)) for x in range(Bx + 74, Bx - 14, -4)]), ink("#000", shader=lin((0, WL), (0, H), ["#7fd0cc", "#3f97a0", "#1f5a6a"], None, [.34, .30, .42])))
            c.drawPath(poly(P, False), ink("#f0fffa", .92, 5))
            for T, X in ((T1, X1), (T2, X2)):
                rings(c, t, X, WL + 6, T + fly, 230, 3)
                splash(c, t, X, WL, T + fly, 1.5, int(X))
        S.vec(wt_)
        P = []
        for T, X in ((T1, X1), (T2, X2)):
            v = t - T - fly
            if 0 < v < 2.4:
                r = random.Random(int(X))
                for i in range(26):
                    q = r.uniform(0, .5)
                    u = (v - q) / 1.6
                    if 0 < u < 1:
                        P.append((X + r.uniform(-130, 130) + 12 * math.sin(u * 9 + i), WL + 30 + r.uniform(60, 260) * (1 - u), r.uniform(3, 10), .92, 1, 1, .7 * (1 - u)))
        if P:
            S.dots(P)
        motes(S, t, 40, 3, a=.4)
    return draw_


# ---------- 3. Чертёж ----------
PL = dict(k=214, ox=560, oy=640)


@F4.shot(pre=.75, post=.6, tr=.7, how="paper", y=1538, grade=dict(vig=.5, sat=1.05, bloom=.25, bth=.75), hot=("восемь", "ведро"))
def blueprint(E):
    k, X, Y = PL["k"], PL["ox"], PL["oy"]
    t3, t2, t8, tv = E.w("три"), E.w("два"), E.w("восемь"), E.w("ведро")
    LG = 1.75 * k
    r = .125 * k
    YE = 1240                                           # вид с торца

    def lines(c):
        for i in range(8):
            y = Y + (i - 3.5) * 2 * r
            q = random.Random(i)
            a, b = X - LG + q.uniform(-8, 8), X + LG + q.uniform(-8, 8)
            L_(c, [(a, y - r + 1), (b, y - r + 1)], 2.6)
            L_(c, [(a, y + r - 1), (b, y + r - 1)], 2.6)
            for x in (a, b):
                c.drawOval(skia.Rect.MakeLTRB(x - 7, y - r + 1, x + 7, y + r - 1), ink(INK, .95, 2.4))
            L_(c, [(a + 60, y), (a + 60 + q.uniform(120, 420), y + q.uniform(-4, 4))], 1.2, .4)
        for x in (-1.45, -.5, .5, 1.45):
            L_(c, [(X + x * k - 11, Y - 8.6 * r), (X + x * k + 11, Y - 8.6 * r), (X + x * k + 11, Y + 8.6 * r), (X + x * k - 11, Y + 8.6 * r)], 2.6, close=True)
        L_(c, [(X - .98 * k, Y - .72 * k), (X + .92 * k, Y - .72 * k), (X + .92 * k, Y + .72 * k), (X - .98 * k, Y + .72 * k)], 2.8, .9, HOT, dash=(16, 11), close=True)
        # торец
        for i in range(8):
            c.drawCircle(X + (i - 3.5) * 2 * r, YE, r - 1, ink(INK, .95, 2.8))
            c.drawCircle(X + (i - 3.5) * 2 * r, YE, r * .5, ink(INK, .5, 1.6))
        for d in (-1, 1):
            L_(c, [(X - 8.7 * r, YE + d * (r + 14) - 9), (X + 8.7 * r, YE + d * (r + 14) - 9), (X + 8.7 * r, YE + d * (r + 14) + 9), (X - 8.7 * r, YE + d * (r + 14) + 9)], 2.6, close=True)
        L_(c, [(X - 3.7 * r, YE - r - 24), (X - 3.7 * r, YE - r - 150), (X, YE - r - 215), (X + 3.7 * r, YE - r - 150), (X + 3.7 * r, YE - r - 24)], 2.8, .9, HOT)

    def dims(c, t):
        pl = lambda t0: pulse(t, t0, t0 + .2, t0 + .9, t0 + 1.3)
        dim_t(c, (X - LG, Y + 8.6 * r), (X + LG, Y + 8.6 * r), "3,5 м", seg(t, t3 - .1, t3 + .7, lambda x: x), off=44, col=HOT, size=54, ta=(0, 56), hot=pl(t3 + .1))
        dim_t(c, (X - LG, Y - 8 * r), (X - LG, Y + 8 * r), "2 м", seg(t, t2 - .1, t2 + .6, lambda x: x), off=46, col=HOT, size=54, hot=pl(t2 + .1))
        for i in range(8):                             # считаем брёвна
            u = seg(t, t8 + i * .09, t8 + .12 + i * .09)
            if u > 0:
                x = X + (i - 3.5) * 2 * r
                c.drawCircle(x, YE, r * .92, ink(HOT, .28 * u))
                text(c, str(i + 1), x, YE + 13, font(BB, 38), "#ffffff", u)
        z = spring(t - tv + .15, 2.2, .5) if t > tv - .15 else 0
        if z > 0:                                      # ведро рядом с бревном
            c.save()
            c.translate(884, YE - 176)
            c.scale(z, z)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-104, -118, 118, 104), 18, 18), ink("#0c2a52", .6, blur=8))
            L_(c, [(-46, -50), (46, -50), (34, 50), (-34, 50)], 3.4, 1, HOT, close=True)
            c.drawOval(skia.Rect.MakeLTRB(-46, -60, 46, -40), ink(HOT, 1, 3.2))
            c.drawArc(skia.Rect.MakeLTRB(-46, -104, 46, 4), 180, 180, False, ink(HOT, 1, 3))
            text(c, "Ø 25 см", 0, 92, font(BB, 38), HOT)
            c.restore()
        text(c, "сверху", 90, Y - 9.6 * r, font(BR, 36), INK, seg(t, .8, 1.2), al="l")
        text(c, "с торца", 90, YE - r - 60, font(BR, 36), INK, seg(t, 2.0, 2.4), al="l")
    return blueprint_scene(E, lines, dims, "ПЛОТ С ДОМИКОМ", "два вида", b=3.0)


# ---------- 4. Бутерброд ----------
def raft_model():
    M = Maket()
    q = random.Random(3)
    b = M.part("bot")
    for x in (-1.45, -.5, .5, 1.45):
        b.log((x, -1.14, -.19), (x, 1.14, -.19), .055, .055, n=10, col="#b98a58")
    for i in range(8):
        g = M.part(f"log{i}")
        y = -.875 + i * .25
        r = q.uniform(.120, .130)
        g.log((-1.75 + q.uniform(-.05, .05), y, 0), (1.75 + q.uniform(-.05, .05), y, 0), r, r * .95, n=14, col=q.choice(["#a8764c", "#9a6a42", "#b5825a"]))
    u = M.part("top")
    for x in (-1.45, -.5, .5, 1.45):
        u.log((x, -1.14, .19), (x, 1.14, .19), .055, .055, n=10, col="#b98a58")
    rp = M.part("rope")
    for x in (-1.45, -.5, .5, 1.45):
        for sy in (-1, 1):
            y = sy * 1.05
            for d in (-.035, .035):
                P = [(x + .075 * math.cos(a) * 1.0, y + d, .285 * math.sin(a)) for a in np.linspace(0, 6.2832, 17)]
                rp.tube(P, .020, "wood", "#e8cf9a", 6)
    d = M.part("deck")
    for i in range(11):
        d.box(-1.62 + i * .295, -.98, .245, .285, 1.96, .035, "wood", "#c08a55", 1, wire=i in (0, 10))
    h = M.part("house")
    x0, x1, y0, y1, z0, hh = -.98, .92, -.72, .72, .28, .72
    n = 12
    for i in range(n):
        x = x0 + (x1 - x0) * i / n
        h.box(x, y1 - .05, z0, (x1 - x0) / n - .008, .05, hh, "wood", "#9a6a42", 2, wire=i in (0, n - 1))
    for x in (x0, x1 - .05):
        for i in range(9):
            y = y0 + (y1 - y0) * i / 9
            h.box(x, y, z0, .05, (y1 - y0) / 9 - .008, hh, "wood", "#a8764a", 2, wire=i in (0, 8))
    for x in (x0, x1 - .07):
        h.box(x, y0, z0, .07, .07, hh, "wood", "#7d5535", 2)
    h.box(x0 + .1, -.55, z0, x1 - x0 - .2, 1.15, .10, "cloth", "#c9604a")
    f = M.part("roof")
    ey, ez, rz = 1.0, z0 + hh - .10, z0 + hh + .46
    for sy in (-1, 1):
        for j in range(5):
            v0, v1 = j / 5, min(1.03, (j + 1.3) / 5)
            S_ = lambda x, v: np.array([x, sy * ey * (1 - v), ez + (rz - ez) * v])
            m = 26
            for i in range(m):
                xa = x0 - .2 + (x1 - x0 + .4) * i / m
                f.obox(S_(xa, v0) + [0, 0, .012 * j], (.083, 0, 0), S_(xa, v1) - S_(xa, v0), (0, sy * .01, .035), "thatch", q.choice(["#e0bd6a", "#cfa552", "#efd28a"]), 1, wire=False, v=.10)
        f.E += [((x0 - .2, sy * ey, ez), (x1 + .2, sy * ey, ez)), ((x0 - .2, sy * ey, ez), (x0 - .2, 0, rz)), ((x1 + .2, sy * ey, ez), (x1 + .2, 0, rz))]
    f.log((x0 - .24, 0, rz + .05), (x1 + .24, 0, rz + .05), .045, .045, n=8, col="#a8764c")
    return M.seal()


@F4.shot(pre=.95, post=1.9, tr=0, how="cut", y=1562, hot=("снизу", "сверху", "бутерброд"), gaps=[(4, .25)], grade=dict(vig=.5, sat=1.05, bloom=.4, bth=.72))
def model(E):
    pap, pap0 = paper_bake(5, ("#235a99", "#153f75", "#0b2647")), paper_bake()
    bp = F4.build(2)
    M = raft_model() if not eng.DRY else None
    t1, t2, t3, t_st, t_ko, t_b = E.w("жерди"), E.w("жерди", 1), E.w("бревна"), E.w("стянул"), E.w("концы"), E.w("бутерброд")
    t_h = t_b + .55
    E.sfx("whoosh_l", .05, -14)
    E.sfx("wood_clack", t1 + .1, -9, rate=.9)
    E.sfx("wood_clack", t2 + .1, -9, rate=1.1)
    for i in range(8):
        E.sfx("wood_clack", t3 + i * .10 + .12, -11, rate=.75 + .03 * i, pan=-.3 + .08 * i)
    E.sfx("rope_creak", t_st, -9)
    E.sfx("rope_creak", t_ko + .1, -9, rate=1.2)
    E.sfx("wood_thud", t_ko + .2, -8)
    E.sfx("pop", t_b - .1, -15)
    E.sfx("wood_thud", t_h + .18, -7)
    E.sfx("leaves_rustle", t_h + .42, -12)
    E.sfx("shine", t_h + .75, -16)
    E.sfx("amb_room", 0, -30, dur=E.d + 1, fade=(.3, .5))

    def sand(c):
        """Бутерброд: хлеб, сыр, колбаса, хлеб."""
        t = sand.t
        for i, (y, col, w, h) in enumerate(((236, "#d9a45e", 250, 50), (196, "#8fbf4a", 270, 20), (172, "#ffd35e", 246, 22), (146, "#e07a62", 236, 24), (100, "#d9a45e", 250, 60))):
            u = spring(t - t_b + .05 - i * .07, 2.4, .5) if t > t_b - .05 + i * .07 else 0
            if u <= 0:
                continue
            yy = y - 160 * (1 - u)
            if i in (0, 4):
                q = blob([(190 - w / 2, yy + h / 2), (190 - w / 2 - 6, yy - h * .1), (190 - w * .36, yy - h * (.75 if i == 4 else .4)), (190 + w * .36, yy - h * (.75 if i == 4 else .4)), (190 + w / 2 + 6, yy - h * .1), (190 + w / 2, yy + h / 2)])
            elif i == 1:
                q = poly(cr([(190 - w / 2 + j * w / 9, yy + (10 if j % 2 else -9)) for j in range(10)] + [(190 + w / 2 - 10, yy - 12), (190 - w / 2 + 10, yy - 12)], 4, True))
            else:
                q = skia.Path()
                q.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(190 - w / 2, yy - h / 2, 190 + w / 2, yy + h / 2), h * .45, h * .45))
            c.drawPath(q, ink("#000", shader=lin((0, yy - h * .7), (0, yy + h * .5), [mul(col, 1.18), col, mul(col, .72)])))
            c.drawPath(q, ink("#4a2a12", .55, 3))

    def over(c, t):
        sand.t = t
        card(c, 46, 330, 380, 300, t, t_b - .2, 99, sand)
    E.over = over

    def draw_(S, t):
        v = seg(t, .05, .95, eio)
        S.begin(t, Cam2(0, 0, 1))
        S.put(pap0, 1)
        if v > 0:
            S.put(pap, 1, v)
        al = 1 - seg(t, 0, .35)
        if al > 0:
            S.vec(lambda c: (c.saveLayerAlpha(None, int(255 * al)), bp.lines(c, 99.), bp.dims(c, 99.), c.restore()))
        g = seg(t, t_h, E.d + .3)
        sq = seg(t, t_st, t_ko + .25, lambda x: back(x, 1.4))     # стянули
        M.cam(-34 + 8 * seg(t, .5, t_h) + 42 * g, lerp(60, 27, v) - 6 * g, lerp(180, 205, v) + 14 * g, 560, lerp(1000, 985, v), (0, 0, .15 + .18 * g))
        lift = .62 * (1 - sq)
        for nm, t0, z in (("bot", t1, -1), ("top", t2, 1)):
            p = M.P[nm]
            u = spring(t - t0 + .08, 2.2, .55) if t > t0 - .08 else 0
            p.al = clamp((t - t0 + .08) / .12)
            p.off = np.array([0, 0, z * lift + z * 1.2 * (1 - u)])
        for i in range(8):
            p = M.P[f"log{i}"]
            t0 = t3 - .05 + i * .10
            u = eo(clamp((t - t0) / .32), 3)
            p.al = clamp((t - t0) / .08)
            p.off = np.array([-3.2 * (1 - u), 0, 0])
        rp = M.P["rope"]
        rp.al = seg(t, t_st + .15, t_ko + .1)
        rp.off = np.zeros(3)
        drop(M.P["deck"], t, t_h, (0, 0, 1.6))
        drop(M.P["house"], t, t_h + .16, (0, 0, 2.0))
        drop(M.P["roof"], t, t_h + .34, (0, 0, 2.4))
        M.draw(S, floor=(-.26, 3.6) if v > .5 else None, shk=.45)

        def tx(c):
            for s, t0, y in (("жерди", t1, M.pt("bot", (-1.45, -1.14, -.19))), ("жерди", t2, M.pt("top", (-1.45, -1.14, .19))), ("брёвна", t3 + .5, M.pt("log0", (-1.75, -.9, 0)))):
                a = seg(t, t0 + .1, t0 + .35) * (1 - seg(t, t_st - .3, t_st))
                if a > 0:
                    text(c, s, 246, y[1] + 14, font(BB, 54), HOT, a, al="r", sh=(0, 3, "#06142a", .8 * a, 6))
                    c.drawLine(260, y[1], lerp(260, max(264, y[0] - 20), a), y[1], ink(INK, .8 * a, 3))
        S.vec(tx)
        text(S.c, "МАКЕТ", 90, 232, font(BB, 62), "#ffffff", v, al="l")
        S.glow(200, 240, 1500, "#ffdca0", .14, 1.4)
        if g > 0:
            motes(S, t, 40, 8, a=.5 * g)
    return draw_


# ---------- 5. Сколько держит ----------
@F4.shot(pre=.5, post=1.1, tr=.7, how="zoom", y=1590, hot=("восемьдесят", "восемь", "ужина"), gaps=[(6, .2), (12, .25)], grade=dict(vig=.30, sat=1.12, bloom=.4))
def load(E):
    WL = 1090
    k = 400
    R_ = .125 * k
    L = Light(((1, 1, .95), (.84, .90, .88)), sun=(-.7, -.7, (1, .92, .7), .24), rim=[(5, 5, (1, .97, .8), .4, 2)])
    rv = River(DAY, 930, 33, L=L, mist_=.6)
    t_1, t_80, t_8, t_t, t_d, t_s, t_u, t_ev = E.w("одно"), E.w("восемьдесят"), E.w("восемь", 1), E.w("тебя"), E.w("дом"), E.w("сову"), E.w("ужина"), E.w("даже")
    xs = [540 + (i - 3.5) * 2 * R_ * 1.01 for i in range(8)]
    lg = [bake(lambda c, i=i: log_end(c, 0, 0, R_, i + 2), L, box=(-80, -80, 80, 80)) for i in range(8)]
    T_ = [t_8 - .30 + abs(i - 3.5) * .09 for i in range(8)]
    hits = ((t_t + .08, 26, 0), (t_d + .08, 22, -.6), (t_s + .06, 9, 1.0), (t_u - .02, 16, 1.6))

    def sink(t):
        """Осадка связки и крен."""
        y, a = 0., 0.
        for t0, d, r in hits:
            if t > t0:
                u = spring(t - t0, 1.5, .28)
                y += d * u
                a += r * u
        return y, a

    def one(t):
        u = spring(t - t_80 + .15, 1.6, .3) if t > t_80 - .15 else 0
        return R_ * .02 * 0 - R_ * .34 + R_ * 1.30 * u

    def wall(c, y):                                    # домик с торца
        cam = Cam(0, 0, k, ox=430, oy=y)
        for i in range(8):
            plank(c, rect(cam, -.58 + i * .145, 0, -.58 + (i + 1) * .145 - .004, .74), "#a8764a", 60 + i, along=1)
        c.drawPath(poly([cam(-.58, .74), cam(0, 1.16), cam(.58, .74)]), ink("#8a5f3c"))
        for i in range(5):
            plank(c, [cam(-.58 + i * .11, .74 + i * .08), cam(.58 - i * .11, .74 + i * .08), cam(.58 - (i + 1) * .11, .74 + (i + 1) * .08), cam(-.58 + (i + 1) * .11, .74 + (i + 1) * .08)], "#9a6a42", 80 + i)
        c.drawPath(blob([cam(-.17, 0), cam(-.17, .40), cam(0, .56), cam(.17, .40), cam(.17, 0)]), ink("#3a2114"))
        c.drawPath(blob([cam(-.17, 0), cam(-.17, .40), cam(0, .56), cam(.17, .40), cam(.17, 0)]), ink("#d9ab78", 1, 7))
        r = random.Random(4)
        for sy in (-1, 1):
            for j in range(34):
                v = j / 33
                p = np.array([sy * .80 * (1 - v), .60 + .60 * v])
                for _ in range(2):
                    c.drawLine(*cam(p[0] + r.uniform(-.01, .01), p[1] + r.uniform(-.02, .02)), *cam(p[0] + sy * .015, p[1] + .10), ink(r.choice(["#d9b45e", "#c49a48", "#e8c878", "#a87f3a"]), 1, 12))
    hs = bake(lambda c: wall(c, WL), L)
    E.sfx("amb_river", 0, -13, dur=E.d + 1, fade=(.5, .7))
    E.sfx("splash", .12, -12)
    E.sfx("pop", t_80 - .25, -14)
    E.sfx("splash", t_80 - .05, -11)
    for i in range(8):
        E.sfx("wood_clack", T_[i] + .18, -12, rate=.8 + .04 * i, pan=(xs[i] - 540) / 700)
    E.sfx("wood_thud", t_t + .08, -7)
    E.sfx("splash", t_t + .1, -14)
    E.sfx("wood_thud", t_d + .08, -6)
    E.sfx("splash", t_d + .1, -13)
    E.sfx("wood_tick", t_s + .06, -9)
    E.sfx("owl_hoot", t_s + .25, -15)
    E.sfx("splash", t_u, -12)
    E.sfx("boar_grunt", t_u + .30, -20, rate=2.2)

    def kg(c, x, y, s, a=1.):
        """Гиря 80 кг."""
        c.drawPath(poly(cr([(x - s * .20, y - s * .78), (x - s * .24, y - s * 1.06), (x, y - s * 1.20), (x + s * .24, y - s * 1.06), (x + s * .20, y - s * .78)], 6), False), ink("#39424a", a, s * .11))
        c.drawPath(blob([(x - s * .62, y), (x - s * .50, y - s * .72), (x - s * .30, y - s * .84), (x + s * .30, y - s * .84), (x + s * .50, y - s * .72), (x + s * .62, y)]), ink("#000", a, shader=lin((x - s * .5, y - s), (x + s * .5, y), ["#78848d", "#4a545c", "#252c32"])))
        text(c, "80", x, y - s * .34, font("Rubik", s * .44, 900), "#ffffff", a)
        text(c, "кг", x, y - s * .10, font(BB, s * .22), "#dfe6ea", a)

    def fn(t):
        u = spring(t - t_t + .12, 2.2, .6) if t > t_t - .12 else 0
        sy, sa = sink(t)
        a = pose("smile", hip=(0, .13), chest=(-.03, .55), head=(.0, .785), fl=(.40, .02), fr=(.44, .02), kl=1, kr=1, hr=(.24, .42), hl=(.20, .40), tilt=-2)
        lk = pose("wow", hip=(0, .13), chest=(-.03, .55), head=(.0, .785), fl=(.40, .02), fr=(.44, .02), kl=1, kr=1, hr=(.24, .42), hl=(.20, .40), tilt=3, lx=1, ly=.2, op=.1)
        g_ = pose("grin", hip=(0, .13), chest=(-.03, .55), head=(.0, .785), fl=(.40, .02), fr=(.44, .02), kl=1, kr=1, hr=(.24, .42), hl=(.20, .40), tilt=1, lx=1)
        p = keys(t, (t_s, a), (t_s + .3, lk), (t_u + .2, lk), (t_u + .5, g_), (99, g_))
        return alive(dict(p, x=690, y=WL - R_ * .62 - 22 - 900 * (1 - u), pack=False), t, 5)

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (0, 26, 1.10, 0), (0, -6, 1.0, 0), seed=5))
        rv.back(S, t)
        S.glow(860, 160, 1100, "#fffbe0", .34, 1.9, .1)
        reflect(S, t, 930, WL + 10, 5, p=.55, **DAYW)
        sy, sa = sink(t)
        rf = t > t_8 - .35
        sg = 1 - seg(t, t_8 - .42, t_8 - .22)
        S.vec(lambda c: c.drawRect(skia.Rect.MakeLTRB(-MX, WL, W + MX, H + MY), ink("#000", shader=lin((0, WL), (0, H), ["#7cc4bf", "#3f8f98", "#205a68", "#143f4c"]))))

        def solo(c):
            y = WL + one(t) * 1. + 5 * math.sin(t * 2) - 460 * (1 - spring(t + .1, 2, .5)) * 0
            c.save()
            c.translate(540, y - 700 * (1 - sg) * 0)
            log_end(c, 0, 0, R_ * 1.9, 5)
            c.restore()
            u = spring(t - t_80 + .35, 2.3, .55) if t > t_80 - .35 else 0
            if u > 0:
                kg(c, 540, y - R_ * 1.86 - 700 * (1 - u), 120, min(1, (t - t_80 + .35) / .1))
        if sg > 0:
            S.dyn(solo, L, (340, WL - 520, 740, WL + 220), al=sg)
        if rf:
            y0 = WL - R_ * .30 + sy

            def grp(c):
                c.save()
                c.translate(540, y0)
                c.rotate(sa)
                c.translate(-540, -y0)
                for i in range(8):
                    if t > T_[i]:
                        pass
                c.restore()
            r = math.radians(sa)
            for i in range(8):
                if t > T_[i]:
                    u = spring(t - T_[i], 2.3, .5)
                    d = (i - 3.5) * 2 * R_ * 1.01
                    S.put(lg[i], 1, min(1, (t - T_[i]) / .08), dx=540 + d * math.cos(r) + (1 if i > 3 else -1) * 620 * (1 - u), dy=y0 + d * math.sin(r) + 4 * math.sin(t * 2 + i * .3), rot=sa + (1 - u) * 90)
            pa = seg(t, t_8 + .30, t_8 + .5)
            if pa > 0:
                def pol(c):
                    c.save()
                    c.translate(540, y0)
                    c.rotate(sa)
                    for d in (-1, 1):
                        limb(c, [(-8.8 * R_ * pa, d * (R_ + 15)), (8.8 * R_ * pa, d * (R_ + 15))], [16, 15], seed=3, crack=.8, **PINE)
                    for x in (-7.6, 7.6):
                        rope(c, [(x * R_, -R_ - 30), (x * R_ + 5, 0), (x * R_, R_ + 30)], 13)
                    c.restore()
                S.dyn(pol, L, (20, y0 - 130, 1060, y0 + 130))
            top = y0 - R_ - 30

            def crew(c):
                c.save()
                c.translate(540, y0)
                c.rotate(sa)
                c.translate(-540, -y0)
                if t > t_d - .14:
                    u = spring(t - t_d + .14, 2.2, .6)
                    c.save()
                    c.translate(0, top - WL - 900 * (1 - u))
                    c.scale(1, 1)
                    crew.h(c)
                    c.restore()
                if t > t_t - .12:
                    q = lambda x: dict(fn(x), y=fn(x)["y"] - (WL - R_ * .62 - 22) + top + 4)
                    draw(c, t, q, k * .86, fit="forest")
                if t > t_s - .15:
                    u = spring(t - t_s + .15, 2.2, .55)
                    ft = seg(t, t_ev, t_u + .1)
                    x, y = 930, top + 4 - 800 * (1 - u)
                    c.save()
                    c.translate(x, y)
                    c.scale(1 + .34 * ft, 1 + .06 * ft)
                    owl(c, 0, 0, 170, look=(-.4, .3), lid=max(lerp(.25, .62, ft), owl_blink(t)), sq=1 + .03 * math.sin(t * 3), wear=napkin if ft > .02 else None)
                    c.restore()
                c.restore()
            crew.h = lambda c: wall(c, WL)
            if t > t_d - .14:                          # домик — готовый слой
                u = spring(t - t_d + .14, 2.2, .6)
                S.put(hs, 1, dy=top - WL + 3 - 900 * (1 - u), rot=sa, piv=(540, y0 - top + WL))
            crew.h = lambda c: None
            S.dyn(crew, L, (330, 300, W, top + 40))
        # вода спереди

        def wt_(c):
            P = [(x, WL + 5 * math.sin(x * .017 + t * 2.1) + 3 * math.sin(x * .041 - t * 3)) for x in range(-MX, W + MX, 12)]
            c.drawPath(poly(P + [(W + MX, H + MY), (-MX, H + MY)]), ink("#000", shader=lin((0, WL), (0, H), ["#7fd0cc", "#3f97a0", "#1f5a6a"], None, [.46, .40, .5])))
            c.drawPath(poly(P, False), ink("#f0fffa", .92, 5))
            for t0, x in ((t_80 - .05, 540), (t_t + .1, 690), (t_d + .1, 430), (t_s + .1, 900), (t_u, 930)):
                rings(c, t, x, WL + 6, t0, 330, 3)
                splash(c, t, x - 120, WL, t0, .8, int(x))
                splash(c, t, x + 120, WL, t0, .8, int(x) + 1)
        S.vec(wt_)

        def fs(c):
            for i, (y, s, v, col) in enumerate(((1370, 104, 50, "#e8a04a"), (1720, 130, -36, "#7fb0c0"))):
                X = (200 + i * 500 + v * t) % 1500 - 200
                fish(c, X if v > 0 else 1080 - X, y + 14 * math.sin(t * 1.3 + i), s, 1 if v > 0 else -1, t + i, col)
        S.dyn(fs, L.mul(.8), (-100, 1290, W + 60, 1800))
        ripples(S, t, WL + 40, 1300, 14, 3, "#eafffa", .22)

        def tx(c):
            tag(c, "× 8", 540, 560, t, t_8 - .1, t_t + .1, size=96, col=HOT)
        S.vec(tx)
    return draw_


def napkin(c, T, s, z):
    if z == 0:
        c.drawPath(poly(cr([T(-.20, .52), T(0, .47), T(.20, .52), T(.12, .26), T(0, .16), T(-.12, .26)], 5, True)), ink("#fff6ea"))
        c.drawPath(poly(cr([T(-.20, .52), T(0, .47), T(.20, .52)], 5), False), ink("#c9503c", 1, .035 * s))


# ---------- 6. Низкий и высокий ----------
@F4.shot(pre=.5, post=1.1, tr=.6, how="mist", y=1570, hot=("низкий", "высокий", "бок"), grade=dict(vig=.34, sat=1.06, bloom=.38))
def tall(E):
    YB, YR = 980, 1150
    k = 262
    L = Light(((.92, .95, .98), (.72, .80, .84)), sun=(-.7, -.6, (1, .95, .85), .16), rim=[(5, 4, (.95, 1, 1), .4, 2)])
    pal = dict(DAY, sky=(["#a9bfc6", "#c4d4d2", "#b9cfca", "#9dbdb6"], [0, .3, .65, 1]))
    rv = River(pal, YB, 35, L=L, mist_=.6)
    cam, low = raft_set(k, 540, YR, L)
    _, tl = raft_set(k, 540, YR, L, "tall")
    t_n, t_p, t_v, t_ve, t_pl, t_b = E.w("низкий"), E.w("посередине"), E.w("высокий"), E.w("ветром"), E.w("положит"), E.w("бок")
    t_c = t_v - .05
    fall_ = lambda t: 82 * seg(t, t_ve + .15, t_b + .12, lambda x: x ** 2.2)
    wind = lambda t: .35 * pulse(t, t_n - .4, t_n, t_v - .6, t_v - .2) + seg(t, t_ve - .7, t_ve)
    E.sfx("amb_river", 0, -13, dur=E.d + 1, fade=(.5, .7))
    E.sfx("amb_wind", 0, -15, dur=E.d + 1, fade=(.5, .7))
    E.sfx("amb_howl", t_ve - .8, -6, dur=E.d - t_ve + 1.6, fade=(.6, .6))
    E.sfx("wood_clack", t_n - .05, -11)
    E.sfx("tick", t_p + .1, -14)
    E.sfx("rope_creak", t_c, -10, rate=.8)
    E.sfx("tree_creak", t_ve + .1, -7, rate=1.2)
    E.sfx("splash", t_b + .10, 0)
    E.sfx("splash", t_b + .28, -4, pan=.3)

    def over(c, t):
        tick_(c, 540, 470, 56, t, t_n + .1) if t < t_c - .1 else None
        cross(c, 540, 330, 56, t, t_b + .15)
    E.over = over

    def draw_(S, t):
        wn = wind(t)
        S.begin(t, cam_move(t, E.d, (0, 20, 1.08, 0), (0, -20, 1.0, 0), seed=6))
        rv.back(S, t)
        S.vec(lambda c: c.drawRect(skia.Rect.MakeLTRB(-MX, -MY, W + MX, YB), ink("#5f7a88", .20 * seg(t, t_ve - .8, t_ve))))
        reflect(S, t, YB, YR + 90, 5 + 5 * wn, p=.55, spd=1 + wn, **DAYW)
        fa = fall_(t)
        up = seg(t, t_c - .15, t_c + .40, lambda x: back(x, 1.3))
        dy, an = bob(t, 1 + 1.6 * wn)
        an += 3.2 * wn * (1 - up) * .5 + (6 * wn * up) * (fa < 1)
        A_ = an + fa
        dx = 40 * wn + 60 * seg(t, t_ve, t_b)
        dy += 150 * ss(clamp((fa - 30) / 52))
        sp = low if up < .5 else tl
        z = (1 + .9 * up) if up < .5 else lerp(.62, 1, (up - .5) * 2)
        S.put(sp, 1, dx=dx, dy=dy, rot=A_, piv=cam(0, .285), scy=z, sc=1.)

        def ppl(c):
            def zz(c):
                if up < .5:
                    lying(c, t, k * .86, *cam(-.76, .30), mood="calm", eye=.9, hl=(-.10, 1.36), hr=(.10, 1.33), blanket=("#4f9a94", "#2f6f6c", "#1c4a4a"), stripes="#d8f0e4", cover=.80)
                if fa < 40:
                    owl(c, *cam(1.36, .285), .44 * k, look=(-.6, .5), lid=max(.25, owl_blink(t)), wear=cap_owl, wing=.35 * wn * up)
            on_raft(c, cam, dx, dy, A_, zz)
            if fa >= 40:                               # сова взлетела
                v = t - crossing(fall_, 40, 0, E.d + 2)
                q = mv(cam(1.36, .285), cam, dx, 0, 40)
                owl_fly(c, q[0] - 260 * v, q[1] - 420 * v ** .8 - 60, .44 * k, t * 4, 8, wear=cap_owl)
        S.dyn(ppl, L, (0, 100, W, YR + 260))
        if up > .5 and fa > 60:                        # голова выныривает
            u = seg(t, t_b + .35, t_b + .8, back)
            if u > 0:
                def hd(c):
                    draw(c, t, lambda q: alive(pose("cold", hr=(.40, 1.02), hl=(-.40, 1.02), x=250, y=YR + 90 + 1.05 * k - 40 * 0 + 170 * (1 - u) + 6 * math.sin(q * 3), f=1, tilt=4, el=1, er=1, ly=.3), q, 5), k * .9, scarf=False)
                S.dyn(hd, L, (60, YR - 330, 460, YR + 74))
        reflect(S, t, YR + 14 if fa < 5 else YR + 74, None, 9 + 7 * wn, spd=1 + wn, **DAYW)
        ripples(S, t, YB + 20, 1760, 70, 2, "#f4fffb", .34 + .3 * wn, spd=30 + 120 * wn)

        def wv(c):
            for j, x in enumerate((640, 800, 520)):
                rings(c, t, x + dx, YR + 70, t_b + .10 + j * .1, 420, 3)
                splash(c, t, x + dx, YR + 60, t_b + .08 + j * .08, 2.2, j)
        S.vec(wv)
        if wn > .05:                                   # порывы
            def gs(c):
                for i in range(9):
                    v = (t * (1.1 + .12 * i) + i * .23) % 1
                    x, y = -300 + 1700 * v, 260 + i * 96
                    P = [(x + q, y + 14 * math.sin(q * .012 + i + t * 2)) for q in range(0, 320, 40)]
                    c.drawPath(poly(cr(P, 4), False), ink("#ffffff", .55 * wn * math.sin(math.pi * v), 5))
                    if i % 3 == 0:
                        e = P[-1]
                        c.drawPath(poly(cr([e, (e[0] + 46, e[1] - 6), (e[0] + 58, e[1] - 42), (e[0] + 26, e[1] - 48), (e[0] + 22, e[1] - 24)], 6), False), ink("#ffffff", .55 * wn * math.sin(math.pi * v), 5))
            S.vec(gs)
            fall(S, t, int(14 * wn), 6, ("#a9c25a", "#d9b04a", "#8fae4a"), 60, L=L, wind=700)
    return draw_


# ---------- 7. Порог ----------
@F4.shot(pre=.5, post=1.0, tr=.7, how="mix", y=1590, hot=("берегу", "порог"), grade=dict(vig=.42, sat=1.08, bloom=.45))
def rapids(E):
    L = Light(((.98, .90, .84), (.80, .74, .78)), sun=(-.7, -.5, (1, .75, .5), .22))
    cxr = lambda y: 560 + 120 * math.sin(y * .0021 + 1.0) + 30 * math.sin(y * .006)
    hw = lambda y: 250 + 26 * math.sin(y * .0043 + 2)
    Yp = 250                                            # порог
    box = (-MX, -1500, W + MX, H + MY)

    def land(c):
        r = random.Random(5)
        c.drawRect(skia.Rect.MakeLTRB(-MX, -1500, W + MX, H + MY), ink("#6f9a48"))
        for _ in range(240):
            x, y = r.uniform(-MX, W + MX), r.uniform(-1500, H + MY)
            c.drawCircle(x, y, r.uniform(30, 120), ink(r.choice(["#7fab50", "#5f8a3f", "#8ab558"]), .35, blur=14))
        P = [(cxr(y) - hw(y), y) for y in range(-1520, H + MY + 20, 24)]
        Q = [(cxr(y) + hw(y), y) for y in range(-1520, H + MY + 20, 24)]
        rv = poly(P + Q[::-1])
        c.drawPath(rv, ink("#d9c08a", 1, 74, blur=6))
        c.drawPath(rv, ink("#b99a62", 1, 34))
        c.drawPath(rv, ink("#000", shader=lin((0, -400), (0, H), ["#3f8f9c", "#4fa3a8", "#3a8490"])))
        c.save()
        c.clipPath(rv, skia.ClipOp.kIntersect, True)
        for q, a in ((150, .30), (70, .30)):
            c.drawPath(poly([((x0 + x1) / 2 + (x0 - (x0 + x1) / 2) * q / 250, y) for (x0, y), (x1, _) in zip(P, Q)] + [((x0 + x1) / 2 + (x1 - (x0 + x1) / 2) * q / 250, y) for (x0, y), (x1, _) in list(zip(P, Q))[::-1]]), ink("#1f6472", a, blur=30))
        c.restore()
    base = bake(land, L, box=box, q=1.0)
    R0 = random.Random(8)
    TR_ = []
    for _ in range(150):
        y = R0.uniform(-1450, H + 150)
        s = R0.choice([-1, 1])
        x = cxr(y) + s * (hw(y) + R0.uniform(70, 520))
        if -MX < x < W + MX:
            TR_.append((x, y, R0.uniform(56, 104), R0.randrange(999)))
    TR_.sort(key=lambda q: q[1])

    def tr_top(c):
        for x, y, q, s in TR_:
            r = random.Random(s)
            c.drawCircle(x + q * .28, y + q * .34, q, ink("#1c2f1a", .42, blur=12))
            for j, (z, col) in enumerate(((1, "#24542c"), (.80, "#3a7436"), (.55, "#5f9a42"), (.30, "#93bd50"))):
                P = [(x - j * q * .06 + math.cos(a) * q * z * r.uniform(.86, 1.12), y - j * q * .07 + math.sin(a) * q * z * r.uniform(.86, 1.12)) for a in np.linspace(0, 6.28, 11)[:-1]]
                c.drawPath(blob(P), ink(mul(col, r.uniform(.9, 1.1))))
    trs = bake(tr_top, L, box=box, q=1.0)
    RK = [(cxr(Yp + dy) + dx, Yp + dy, s) for dx, dy, s in ((-150, 10, 50), (-40, -40, 62), (90, 20, 56), (190, -30, 44), (20, 90, 34), (-110, 110, 30), (150, 120, 30))]

    def rk(c):
        for x, y, s in RK:
            c.drawCircle(x + 8, y + 12, s * 1.02, ink("#123840", .5, blur=8))
            stone_(c, x, y, s, int(x), "#8b8f92", .92)
    rks = bake(rk, L)

    def top(c, k):                                      # плот сверху
        for i in range(8):
            y = -.875 + i * .25
            limb(c, [(-1.72 * k, y * k), (1.72 * k, y * k)], [.12 * k, .115 * k], seed=i, crack=.8, n=14, **PINE)
        for x in (-1.45, 1.45):
            limb(c, [(x * k, -1.08 * k), (x * k, 1.08 * k)], [.05 * k, .05 * k], seed=9, crack=.6, **PINE)
        c.drawRect(skia.Rect.MakeLTRB(-1.05 * k, -.80 * k, 1.0 * k, .86 * k), ink("#0b1a10", .4, blur=8))
        r = random.Random(3)
        for i in range(60):
            x = -1.05 + 2.05 * i / 60
            for s in (-1, 1):
                c.drawLine(x * k, 0, x * k + r.uniform(-2, 2), s * .80 * k, ink(r.choice(["#d9b45e", "#c49a48", "#e8c878", "#a87f3a"] if s < 0 else ["#b98f45", "#a87f3a", "#c9a350"]), 1, 2.05 * k / 60 + 1.6))
        c.drawLine(-1.08 * k, 0, 1.03 * k, 0, ink("#8a6236", 1, .07 * k))
    kt = 74
    rt = bake(lambda c: top(c, kt), L, box=(-190, -130, 190, 130), q=1.6)
    t_u, t_sh, t_b, t_p, t_v, t_t, t_n = E.w("услышал"), E.w("шум"), E.w("берегу"), E.w("порог"), E.w("и"), E.w("темноте"), E.w("не")
    ys = lambda t: lerp(1540, 905, seg(t, -.4, t_b + .5, lambda x: 1 - (1 - x) ** 1.5))
    sd = lambda t: seg(t, t_sh + .25, t_b + .7, eio)

    def pos(t):
        y = ys(t)
        x0 = cxr(y)
        bx = cxr(y) - hw(y) + 78
        return lerp(x0 + 16 * math.sin(t * 1.1), bx, sd(t)), y

    def ang0(t):
        a, b = pos(t - .05), pos(t + .05)
        return math.hypot(b[0] - a[0], b[1] - a[1]), math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    ts = next((x for x in np.arange(.5, 9, .05) if ang0(x)[0] < 1.2), 9)
    ang = lambda t: lerp(max(-140, ang0(min(t, ts - .3))[1]), -97, seg(t, t_b - .1, t_b + .8)) + 2 * math.sin(t * 1.1) * seg(t, ts, ts + 1)
    E.sfx("amb_river", 0, -8, dur=E.d + 1, fade=(.5, .7))
    E.sfx("amb_fall", 0, -12, dur=E.d + 1, fade=(1.4, .7))
    E.sfx("amb_crickets", t_v - .4, -14, dur=E.d - t_v + 1.2, fade=(.8, .6))
    E.sfx("tick", t_sh, -16)
    E.sfx("whoosh_s", t_sh + .3, -15)
    E.sfx("wood_thud", t_b + .62, -10, pan=-.3)
    E.sfx("rope_creak", t_b + .9, -14, pan=-.3)
    night = lambda t: seg(t, t_p + .6, t_t + .5)

    def draw_(S, t):
        S.begin(t, Cam2(-20 * sd(t) + 4 * wob(t, 1, .1), lerp(60, -30, seg(t, 0, t_b)) + 5 * wob(t, 2, .1), 1.02 + .08 * seg(t, t_b, E.d)))
        nt = night(t)
        tn = tuple(lerp(1, v, nt) for v in (.26, .36, .56))
        S.put(base, 1, tint=tn)

        def flow(c):
            r = random.Random(3)
            for i in range(120):
                y = 2050 - ((r.uniform(0, 2300) + 210 * t * r.uniform(.8, 1.2)) % 2300)
                q = r.uniform(-.86, .86)
                P = [(cxr(yy) + q * hw(yy), yy) for yy in np.linspace(y, y - r.uniform(40, 130), 5)]
                c.drawPath(poly(cr(P, 4), False), ink("#e2fbf8", (.12 + .30 * r.random()) * (1 - .5 * nt), r.uniform(2, 4.6)))
        S.vec(flow)
        S.put(rks, 1, tint=tn)
        # пена порога
        r = np.random.default_rng(4)
        m = 420
        P = []
        i = r.integers(0, len(RK), m)
        u = (r.random(m) + t * r.uniform(.5, 1.1, m)) % 1
        rx, ry, rs = np.array([q[0] for q in RK])[i], np.array([q[1] for q in RK])[i], np.array([q[2] for q in RK])[i]
        sd_ = r.choice([-1, 1], m)
        x = rx + sd_ * rs * (1.05 + .25 * u) + r.normal(0, 12, m)
        y = ry + rs * .7 - (190 * u) + r.normal(0, 10, m)
        S.dots(np.stack([x, y, 5 + 15 * np.sin(np.pi * u), np.full(m, .95), np.ones(m), np.ones(m), .55 * np.sin(np.pi * u) * (1 - .45 * nt)], 1))
        x, y = pos(t)
        S.vec(lambda c: c.drawOval(skia.Rect.MakeLTRB(x - 128, y - 112, x + 150, y + 140), ink("#0f3038", .45, blur=20)))
        S.put(rt, 1, dx=x, dy=y, rot=ang(t), piv=(0, 0), tint=tuple(lerp(1, v, nt * .7) for v in (.40, .46, .60)))

        def dk(c):
            a = seg(t, t_sh - .15, t_sh + .1) * (1 - seg(t, t_p + .4, t_p + .8))
            if a > 0:                                  # шум: дуги от порога
                for i in range(4):
                    u = (t * .8 + i / 4) % 1
                    R_ = 170 + 330 * u
                    cx = cxr(Yp)
                    c.drawArc(skia.Rect.MakeLTRB(cx - R_, Yp + 60 - R_, cx + R_, Yp + 60 + R_), 58, 64, False, ink(HOT, a * math.sin(math.pi * u), 9))
            u = seg(t, t_sh + .3, t_b + .1, eo)
            if u > 0 and t < t_p + .4:
                q0 = (cxr(1120) + 10, 1120)
                arrow(c, [q0, (q0[0] - 40, 990), (cxr(900) - hw(900) + 120, 930)], u, 11, HOT, 1 - seg(t, t_p, t_p + .4))
        S.vec(dk)
        S.put(trs, 1, tint=tn)
        if t > t_b + .8:                               # причал: верёвка к дереву
            q = (cxr(y) - hw(y) - 66, y - 40)
            S.vec(lambda c: rope(c, [(x - 60, y - 60), ((x + q[0]) / 2 - 40, y - 96), q], 8))
        if nt > 0:
            S.glow(x + 20, y - 10, 300, "#ffa040", .75 * nt * flick(t, k=.08), 2)
            S.glow(x + 20, y - 10, 70, "#ffe0a0", .8 * nt, 1.6)
            flies(S, t, int(9 * nt), 12, (60, 300, 1020, 1500))

        def tx(c):
            tag(c, "порог", cxr(Yp) + 6, Yp - 128, t, t_p - .1, t_v + .2, size=66, col="#ffb0a0")
            u = seg(t, t_t - .1, t_t + .25, back)
            if u > 0:                                  # луна в углу
                c.save()
                c.translate(880, 330)
                c.scale(u, u)
                c.drawPath(poly(cr([(60 * math.cos(a), 60 * math.sin(a)) for a in np.linspace(.9, 5.4, 14)] + [(18 + 46 * math.cos(a), 46 * math.sin(a)) for a in np.linspace(4.6, 1.7, 12)], 3, True)), ink("#fff3d6"))
                c.restore()
        S.vec(tx)
    return draw_


# ---------- 8. Верёвка с запасом ----------
@F4.shot(pre=.55, post=1.2, tr=.8, how="mix", y=1590, hot=("запасом", "подняться"), grade=dict(vig=.45, sat=1.08, bloom=.5))
def rope_(E):
    k = 252
    WL0, RISE = 1230, 190
    L = Light(((.40, .54, .72), (.26, .36, .50)), sun=(.6, -.7, (.55, .78, 1), .28), rim=[(-4, 5, (.6, .85, 1), .7, 2)])
    pal = dict(NIGHT)
    YB = 1010
    w = Woods(pal, YB - 30, 40, k=.9, mist_=.6, stars=120)
    t_p, t_d, t_v, t_z, t_no, t_vo, t_u = E.w("привяжи"), E.w("дереву"), E.w("веревку"), E.w("запасом"), E.w("ночь"), E.w("вода"), E.w("подняться")
    rise = lambda t: RISE * seg(t, t_no - .1, t_u + .55, lambda x: ss(x))
    f = lambda x: 1075 + 8 * math.sin(x * .02) + max(0, x - 300) ** 1.45 * .52
    LP = []

    def bank(c):
        soil(c, f, H + MY + 60, 8, ("#5f6a3a", "#4a4a2c", "#33301f"), -MX, 900, 26, 8, 6)
        limb(c, [(120, 1120), (112, 860), (128, 520), (96, 120), (110, -240)], [128, 88, 74, 66, 56], seed=12, crack=1.5, moss=.7, n=34, **BARK_)
        limb(c, [(118, 520), (260, 360), (420, 300)], [44, 30, 14], seed=13, crack=1.2, **BARK_)
        grass(c, f, -MX, 470, 420, 54, ["#3f6a38", "#5f8a42", "#8fae5a"], 8)
    bk = bake(bank, L)
    crw = bake(lambda c: crown(c, [(-40, 60, 330, 210, .6), (240, 40, 260, 160, .8), (420, 250, 170, 100, .7), (60, 260, 190, 110, .3)], 7, 46, ["#0f2a22", "#1c4430", "#2f6238", "#4f8246"]), L)
    lx, ly = -.98, 1.02
    cam, rs = raft_set(k, 650, WL0, L, lamps=[(650 + lx * k + 24, WL0 - .62 * k, 1.1 * k, (1, .66, .34), .95)])
    TX, TY = 196, 850                                   # узел на дереве

    kh = k * .98
    j0, j1, f0 = t_v + .55, t_v + 1.15, t_v + 1.45      # прыжок на плот, потом плюхается на спину
    fx = cam(-.76, 0)[0] + 1.27 * k * .86

    def fn(t):
        w_ = .03 * math.sin(t * 14)
        a = dict(pose("focus", hr=(.36 + w_, .92 - w_), hl=(.30 - w_, .84 + w_), chest=(.05, 1.01), head=(.08, 1.235), tilt=-2), f=-1)
        b = dict(pose("smile", hr=(.20, .72), hl=(-.10, .66), chest=(.0, 1.03), head=(.02, 1.255), tilt=6, ly=.4), f=1)
        c_ = dict(pose("focus", hip=(-.02, .50), chest=(.06, .88), head=(.12, 1.08), hr=(-.18, .60), hl=(-.26, .62), tilt=-8), f=1)
        fl_ = dict(pose("grin", hr=(.36, 1.18), hl=(-.30, 1.14), chest=(.03, 1.05), head=(.05, 1.265), fr=(.18, .14), fl=(-.12, .05), tilt=4), f=1)
        ld = dict(pose("smile", hip=(.0, .53), chest=(.02, .93), head=(.03, 1.15), hr=(.30, .80), hl=(-.26, .82), fr=(.12, 0), fl=(-.12, 0)), f=1)
        p = keys(t, (t_d + .45, a), (t_d + .75, b), (j0 - .22, b), (j0 - .05, c_), (j0 + .12, fl_, eo), (j1 - .12, fl_), (j1 + .05, ld, eo), (j1 + .24, b), (99, b))
        u = seg(t, j0 - .05, j1, lambda x: x)
        dk = cam(0, .285)[1] + bob(t, .8)[0] - rise(t)
        x, y = lerp(345, fx, u), lerp(f(345) + 4, dk, u) - 150 * math.sin(math.pi * u)
        return alive(dict(p, x=x, y=y, pack=False), t, 5)
    E.sfx("amb_crickets", 0, -13, dur=E.d + 1, fade=(.5, .8))
    E.sfx("amb_river", 0, -13, dur=E.d + 1, fade=(.5, .8))
    E.sfx("rope_creak", t_p + .1, -10, pan=-.4)
    E.sfx("rope_creak", t_d + .1, -10, pan=-.4, rate=1.2)
    E.sfx("whoosh_s", j0, -16)
    E.sfx("wood_thud", j1, -9)
    E.sfx("wood_thud", f0 + .32, -8, rate=.85)
    E.sfx("amb_fall", t_no - .1, -16, dur=t_u - t_no + 1.2, fade=(.6, .7))
    E.sfx("wood_thud", t_u + .1, -13)

    def crd(c):                                        # короткая верёвка: плот накренило
        t = crd.t
        u = seg(t, t_no + .1, t_u + .3)
        yw = lerp(300, 200, u)
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(4, 4, 396, 376))
        c.drawRect(skia.Rect.MakeLTRB(0, 0, 80, 400), ink("#6b4a34"))
        for i in range(6):
            c.drawLine(10 + i * 13, 0, 14 + i * 12, 400, ink("#3f2a20", .6, 3))
        a = 24 * u
        px, py = 250, yw - 14 + 20 * u
        c.save()
        c.translate(px, py)
        c.rotate(a)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-120, -14, 120, 14), 12, 12), ink("#b5825a"))
        c.drawRect(skia.Rect.MakeLTRB(-60, -64, 56, -14), ink("#8a6440"))
        c.drawPath(poly([(-78, -60), (-54, -98), (50, -98), (74, -60)]), ink("#d9b45e"))
        c.restore()
        r = math.radians(a)
        c.drawLine(80, 296, px - 120 * math.cos(r), py - 120 * math.sin(r), ink("#e8cf9a", 1, 7))
        P = [(x, yw + 5 * math.sin(x * .05 + t * 3)) for x in range(80, 404, 10)]
        c.drawPath(poly(P + [(404, 400), (80, 400)]), ink("#4f9fc8", .72))
        c.drawPath(poly(P, False), ink("#dff4ff", 1, 4))
        c.restore()
        cross(c, 332, 322, 34, t, t_u - .1, w=10)

    def over(c, t):
        crd.t = t
        card(c, 634, 330, 400, 380, t, t_no - .3, 99, crd, "короткая")
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (-14, 0, 1.0, 0), (20, -6, 1.05, 0), seed=8))
        w.back(S, t)
        moon(S, 790, 210, 60) if False else None
        ry_ = rise(t)
        wl = WL0 - ry_
        dy, an = bob(t, .8)
        dy -= ry_
        # вода до плота
        S.vec(lambda c: c.drawRect(skia.Rect.MakeLTRB(-MX, YB - 34, W + MX, YB + 4), ink("#0f2a30")), .5)
        reflect(S, t, YB, None, 6, p=.5, **NIGHTW)
        S.put(bk, 1)
        fl = flick(t, k=.07)
        lp = mv((cam(lx, 0)[0] + 24, cam(0, .62)[1]), cam, 0, dy, an)
        S.put(rs, 1, dy=dy, rot=an, piv=cam(0, 0), lamp=fl)
        Lr = L.but(lamps=[(lp[0], lp[1], 1.15 * k, (1, .66, .34), .9 * fl)])

        def ppl(c):
            def zz(c):
                owl(c, *cam(1.36, .285), .44 * k, look=(-.8, .3), lid=max(.3, owl_blink(t)), wear=cap_owl)
                x, y = cam(lx + .10, 1.10)
                c.drawLine(x, y, x, y + 14, ink("#3a4147", 1, 4))
                lantern_at(c, x, y + 14, .30 * k, 5 * math.sin(t * 1.4) - an)
            on_raft(c, cam, 0, dy, an, zz)
        S.dyn(ppl, Lr, (cam(-1.3, 0)[0], cam(0, 1.7)[1] + dy, cam(1.5, 0)[0], cam(0, .1)[1] + dy))
        S.glow(lp[0], lp[1], 330, "#ff9a40", .45 * fl, 2)
        S.glow(lp[0], lp[1], 60, "#ffe0a0", .5 * fl, 1.6)
        Lm = L.mul(1.15).but(lamps=[(lp[0], lp[1], 420, (1, .66, .34), .5 * fl)])
        if t < f0:
            man(S, t, fn, kh, Lm, sh=.3 if t < j0 else 0)
        else:
            v = seg(t, f0, f0 + .34, lambda x: x * x) + .05 * math.exp(-max(0, t - f0 - .34) * 7) * math.sin(max(0, t - f0 - .34) * 22) * (t > f0 + .34)

            def bed(c):
                def zz(c):
                    if v < .98 and t < f0 + .36:
                        p0 = dict(fn(t), x=fx, y=cam(0, .285)[1] - .215 * k * .86 * v, rot=-90 * v)
                        draw(c, t, lambda q: p0, k * lerp(.98, .86, v), scarf=False)
                    else:
                        lying(c, t, k * .86, *cam(-.76, .30), mood="grin", eye=lerp(1, 0, seg(t, f0 + 1.1, f0 + 1.5)), op=0, hl=(-.10, 1.36), hr=(.10, 1.33), blanket=("#4f9a94", "#2f6f6c", "#1c4a4a"), stripes="#d8f0e4", cover=.80)
                on_raft(c, cam, 0, dy, an, zz)
            S.dyn(bed, Lr, (cam(-1.2, 0)[0], cam(0, 1.9)[1] + dy, cam(1.0, 0)[0], cam(0, .15)[1] + dy))
        # верёвка: узел на дереве, провис, плот
        q = mv(cam(-1.45, .24), cam, 0, dy, an)
        on = seg(t, t_p - .1, t_d + .1)
        Ln = 470
        d = math.hypot(q[0] - TX, q[1] - TY)
        sag = math.sqrt(max(0, (Ln / 2) ** 2 - (d / 2) ** 2)) * .92 + 8

        def rp(c):
            for i in range(3):
                c.drawPath(poly(cr([(TX - 158, TY - 14 + i * 15), (TX - 80, TY + 8 + i * 15), (TX, TY - 6 + i * 15)], 6), False), ink("#4b3218", 1, 15))
                c.drawPath(poly(cr([(TX - 158, TY - 14 + i * 15), (TX - 80, TY + 8 + i * 15), (TX, TY - 6 + i * 15)], 6), False), ink("#c9a56a", 1, 10))
            m = ((TX + q[0]) / 2, (TY + q[1]) / 2 + sag)
            P = cr([(TX, TY + 6), ((TX + m[0]) / 2 - 8, (TY + m[1]) / 2 + sag * .30), m, ((m[0] + q[0]) / 2 + 8, (m[1] + q[1]) / 2 + sag * .28), tuple(q)], 8)
            rope(c, [tuple(z) for z in P[::2]], 13)
        S.dyn(rp, L.mul(1.2), (0, 700, 760, 1700))
        y_ = wl + 14
        reflect(S, t, y_, None, 8, x0=None, **NIGHTW) if False else None
        # вода спереди (уровень растёт)

        def wt(c):
            P = [(x, y_ + 5 * math.sin(x * .017 + t * 2.1) + 3 * math.sin(x * .041 - t * 3)) for x in range(-MX, W + MX, 12)]
            xs = next((x for x in range(200, 900, 4) if f(x) > y_), 300)
            P = [p for p in P if p[0] >= xs - 8]
            c.drawPath(poly([(xs - 8, y_)] + P + [(W + MX, H + MY), (xs - 8 + (H - y_) * .9 * 0 + 500, H + MY)] + [(x, f(x)) for x in range(900, xs, -20)]), ink("#000", shader=lin((0, y_), (0, H), ["#2f6f8f", "#174a68", "#0a2438"], None, [.72, .84, .95])))
            c.drawPath(poly(P, False), ink("#cfeaff", .85, 4.5))
        S.vec(wt)
        ripples(S, t, y_ + 24, 1800, 44, 2, "#bfe0ff", .34, x=(420, 1200))
        for i in range(5):                             # свет фонаря на воде
            S.glow(lp[0] + 16 * math.sin(t * 2 + i), y_ + 40 + i * 52, 120, "#ffa040", .16 * fl * (1 - i * .16), 1.6, ey=.3)
        S.put(crw, 1.25, sway=(10, .17, 900, 900))
        u = seg(t, t_z - .15, t_z + .35, eo) * (1 - seg(t, t_no, t_no + .4))
        if u > 0:
            def ht(c):
                m = ((TX + q[0]) / 2, (TY + q[1]) / 2 + sag)
                tag(c, "запас", m[0] + 10, m[1] + 74, t, t_z - .15, t_no + .4, size=52, col=HOT)
            S.vec(ht)
        a = seg(t, t_vo - .1, t_vo + .3) * 1
        if a > 0:
            S.vec(lambda c: arrow(c, [(980, WL0 + 10), (980, WL0 - RISE + 6)], seg(t, t_vo - .1, t_u + .4, eio), 13, "#8fd4ff"))
        flies(S, t, 9, 12, (420, 560, 1050, 1000))
        S.vec(lambda c: None)
    return draw_


BARK_ = dict(base="#7a5540", lo="#3f2a20", hi="#b48a63")


# ---------- 9. Звёзды ----------
@F4.shot(pre=.8, post=2.9, tr=1.0, how="mix", y=1590, hot=("спи", "звезды"), grade=dict(vig=.46, sat=1.10, bloom=.55, bth=.62))
def stars_(E):
    YB, YR = 1010, 1130
    k = 262
    L = Light(((.40, .54, .76), (.24, .34, .50)), sun=(-.6, -.8, (.55, .75, 1), .28), rim=[(4, 5, (.55, .8, 1), .65, 2)])
    lx = -.98
    cam, rs = raft_set(k, 540, YR, L, lamps=[(540 + lx * k + 26, YR - .66 * k, 1.35 * k, (1, .64, .32), 1.05)])
    pal = dict(NIGHT, sky=(["#040915", "#0a1a38", "#123258", "#2a5a7a"], [0, .4, .75, 1]))
    t_k, t_z, t_s, t_n, t_sp = E.w("качает"), E.w("звезды"), E.w("сверху"), E.w("снизу"), E.w("спи")
    r = np.random.default_rng(7)

    def night_sky():
        if eng.DRY:
            return eng._Nul()
        q = .5
        w, h = int((W + 2 * MX) * q), int((H + 2 * MY) * q)
        y = (np.arange(h, dtype=np.float32) / q - MY) / H
        g = np.stack([np.interp(y, [0, .22, .42, .56], [rgb(c)[k] for c in pal["sky"][0]]) for k in range(3)], 1) / 255
        o = np.repeat(g[:, None], w, 1).astype(np.float32)
        n, m = noise(w, h, 90, 5, 5), noise(w, h, 24, 9, 4)
        Y, X = np.mgrid[0:h, 0:w].astype(np.float32)
        d = (X / w - .52) * .62 + (Y / h - .28) * .78
        b = np.exp(-(d / .105) ** 2) * (.25 + 1.1 * n) * (.5 + .8 * m)
        dk = np.exp(-((d + .010) / .030) ** 2) * np.clip(n * 1.6 - .3, 0, 1)
        b = np.clip(b - .60 * dk, 0, 1.4) * np.clip(1.25 - Y / h * 1.9, 0, 1)
        o = o + b[..., None] * np.array([.46, .44, .66], np.float32) * .78 + (b ** 3)[..., None] * np.array([.30, .22, .20], np.float32) * .6
        return bake_rgb(np.clip(o, 0, 1), -MX, -MY, q)
    sk = night_sky()
    N = 760
    ST = np.stack([r.uniform(-120, W + 120, N), r.uniform(-120, YB - 40, N) * 1., 1.1 + 3.0 * r.random(N) ** 4, r.uniform(.80, 1, N), r.uniform(.88, 1, N), np.ones(N), r.uniform(.45, 1, N)], 1)
    fr_, ph_ = r.uniform(.4, 1.9, N), r.uniform(0, 6.3, N)
    fs = bake(lambda c: firs(c, 5, 17, YB - 4, (160, 330), ("#0a1c28", "#0f2836")), None, blur=1.2)
    fs2 = bake(lambda c: firs(c, 9, 12, YB + 2, (220, 420), ("#06131c", "#0a1e2a")), None)
    E.sfx("amb_river", 0, -13, dur=E.d + 1, fade=(.9, 2.0))
    E.sfx("amb_crickets", 0, -15, dur=E.d + 1, fade=(.9, 2.0))
    E.sfx("amb_frogs", 0, -22, dur=E.d + 1, fade=(.9, 2.0))
    E.sfx("rope_creak", t_k + .2, -20)
    E.sfx("owl_hoot", t_n + .8, -21)
    dim_ = lambda t: 1 - .55 * seg(t, t_sp - .3, t_sp + 1.6)
    sh = (t_s + .25, t_s + .95)                          # падающая звезда

    def draw_(S, t):
        S.begin(t, Cam2(5 * wob(t, 1, .1), lerp(-30, 20, seg(t, 0, t_s)) + 24 * seg(t, t_s, t_n + .4) + 4 * wob(t, 2, .1), lerp(1.10, 1.0, seg(t, .2, t_n)) + .05 * seg(t, t_n + .4, E.d)))
        S.put(sk, .03)
        P = ST.copy()
        P[:, 6] *= .55 + .45 * np.sin(t * fr_ + ph_)
        S.dots(P, add=True, p=.03)
        for i in np.argsort(-ST[:, 2])[:34]:
            S.glow(ST[i, 0], ST[i, 1], 15 + 5 * ST[i, 2], "#cfe6ff", .8 * P[i, 6], 1.6, .03)
        u = (t - sh[0]) / (sh[1] - sh[0])
        if 0 < u < 1:
            x, y = 880 - 560 * u, 210 + 250 * u
            S.vec(lambda c: c.drawPath(poly([(x, y), (x + 170 * min(1, u * 3), y - 76 * min(1, u * 3))], False), ink("#000", math.sin(math.pi * u), 5, shader=lin((x, y), (x + 170, y - 76), ["#ffffff", "#9fc6ff"], None, [1, 0]))), .03)
            S.glow(x, y, 40, "#ffffff", math.sin(math.pi * u), 1.4, .03)
        S.put(fs, .10)
        S.put(fs2, .2)
        mist(S, t, YB - 30, 90, "#3f6f8a", .34, seed=14, p=.2)
        reflect(S, t, YB, YR + 30, 4, p=.2, tint=(.80, .90, 1.0), deep=(.01, .03, .08), k=(.96, .80))
        dy, an = bob(t, 1.1)
        fl = flick(t, k=.07) * dim_(t)
        S.put(rs, 1, dy=dy, rot=an, piv=cam(0, 0), lamp=fl)
        lp = mv((cam(lx, 0)[0] + 26, cam(0, .66)[1]), cam, 0, dy, an)
        Lr = L.but(lamps=[(lp[0], lp[1], 1.45 * k, (1, .64, .32), 1.0 * fl)])
        sl = seg(t, t_sp - .4, t_sp)

        def ppl(c):
            def zz(c):
                lying(c, t, k * .90, *cam(-.76, .30), mood="smile", eye=lerp(blink(t, 3), 0, sl), ly=.6 * (1 - sl), lx=.3, smile=.8, hl=(-.10, 1.36) if sl < .5 else (-.10, 1.36), hr=(.10, 1.33), blanket=("#4f9a94", "#2f6f6c", "#1c4a4a"), stripes="#d8f0e4", cover=.80, br=1 + .5 * sl)
                owl(c, *cam(.02, 1.62), .42 * k, sleep=seg(t, .5, 2.2), lid=.5, sq=1 + .02 * math.sin(t * 1.5), tilt=4 * math.sin(t * .7), wear=cap_owl)
                x, y = cam(lx + .11, 1.10)
                c.drawLine(x, y, x, y + 14, ink("#3a4147", 1, 4))
                lantern_at(c, x, y + 14, .32 * k, 5 * math.sin(t * 1.3) - an)
            on_raft(c, cam, 0, dy, an, zz)
        S.dyn(ppl, Lr, (cam(-1.4, 0)[0], cam(0, 2.3)[1], cam(1.5, 0)[0], cam(0, .1)[1] + 20))
        S.glow(lp[0], lp[1], 420, "#ff9a40", .42 * fl, 2)
        S.glow(lp[0], lp[1], 64, "#ffe0a0", .5 * fl, 1.6)
        reflect(S, t, YR + 16, None, 7, tint=(.80, .90, 1.0), deep=(.01, .03, .08), k=(.98, .74), spd=.8)
        ripples(S, t, YB + 14, 1800, 46, 2, "#a8d0ff", .20)
        flies(S, t, 8, 12, (60, 760, 1020, 1060))
        S.vec(lambda c: zzz(c, t, *mv(cam(-.70, .72), cam, 0, dy, an), t_sp + .5, .8))
        end_fade(S, E, t)
    return draw_


if __name__ == "__main__":
    main(F4)
