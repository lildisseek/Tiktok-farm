"""Серия 2 «Землянка»."""
from beast import *
from lib import *

F2 = mk(2, "zemlyanka", "Землянка", music=dict(key=-3, bpm=80, seed=2, form="CABC", lead="marimba", arp="orchestral_harp"), cover=(8, 4.4, ["ЗЕМЛЯНКА"], 430, dict(sub=-135, cam=(0, -215, .86))))
XL, XR, FL, CE = -1.55, 1.55, -2.3, -.52
TER = [(-9, -2.44), (-2.5, -2.42), (-1.95, -2.40), (-1.84, -2.30), (-1.80, -.70), (-1.72, -.42), (-1.3, -.08), (-.6, .18), (.4, .30), (1.6, .30), (4, .42), (9, .5)]
STX = -.66                                             # печка


def surf(x):
    return float(np.interp(x, [p[0] for p in TER], [p[1] for p in TER]))


def log_end(c, x, y, r, seed=0):
    c.drawCircle(x, y, r, ink("#2e1c12"))
    c.drawCircle(x, y, r * .97, ink("#6b4a33"))
    q = random.Random(seed)
    col = mix("#e0b684", "#c9935c", q.random())
    c.drawCircle(x, y, r * .84, ink("#000", shader=lin((x - r, y - r), (x + r, y + r), [mul(col, 1.1), mul(col, .72)])))
    for i in range(1, 5):
        c.drawCircle(x + q.uniform(-1, 1), y, r * .84 * i / 5, ink("#8a5a30", .55, max(1.2, r * .03)))
    a = q.uniform(0, 6)
    for i in range(3):
        b = a + i * 2.1
        c.drawLine(x, y, x + math.cos(b) * r * .7, y + math.sin(b) * r * .7, ink("#6b3f1e", .6, max(1, r * .025)))


def stove(c, cam, x=STX, y=FL):
    k = cam.k
    X, Y = cam(x, y)
    Q = lambda a, b: (X + a * k, Y - b * k)
    for a in (-.15, .15):
        c.drawPath(poly([Q(a - .02, .14), Q(a + .02, .14), Q(a * 1.25 + .015, 0), Q(a * 1.25 - .015, 0)]), ink("#1c2126"))
    b = blob([Q(-.20, .13), Q(-.235, .35), Q(-.21, .62), Q(-.13, .70), Q(.13, .70), Q(.21, .62), Q(.235, .35), Q(.20, .13)])
    c.drawPath(b, ink("#000", shader=lin(Q(-.24, 0), Q(.24, 0), ["#59646d", "#39424a", "#1d2328"], [0, .45, 1])))
    for v in (.18, .60):
        c.drawPath(poly([Q(-.23, v), Q(.23, v)], False), ink("#6b7780", .8, .018 * k))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(*Q(-.25, .745), *Q(.25, .69)), 6, 6), ink("#000", shader=lin(Q(-.25, 0), Q(.25, 0), ["#78848d", "#39424a"])))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(*Q(-.13, .50), *Q(.13, .26)), 10, 10), ink("#11151a"))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(*Q(-.13, .50), *Q(.13, .26)), 10, 10), ink("#7f8b94", 1, .014 * k))
    c.drawCircle(*Q(.165, .38), .018 * k, ink("#c9a25a"))
    # чайник
    kx, ky = Q(.06, .745)
    c.drawPath(blob([(kx - .10 * k, ky), (kx - .11 * k, ky - .09 * k), (kx - .05 * k, ky - .15 * k), (kx + .05 * k, ky - .15 * k), (kx + .11 * k, ky - .09 * k), (kx + .10 * k, ky)]), ink("#000", shader=lin((kx - .1 * k, 0), (kx + .1 * k, 0), ["#d86a4c", "#a8402f", "#6d2519"])))
    c.drawPath(poly(cr([(kx - .09 * k, ky - .06 * k), (kx - .16 * k, ky - .10 * k), (kx - .19 * k, ky - .15 * k)], 5), False), ink("#a8402f", 1, .035 * k))
    c.drawPath(poly(cr([(kx - .06 * k, ky - .15 * k), (kx, ky - .23 * k), (kx + .06 * k, ky - .15 * k)], 6), False), ink("#3a2418", 1, .016 * k))
    c.drawCircle(kx, ky - .16 * k, .018 * k, ink("#3a2418"))


def stove_fire(S, cam, t, k_=1.):
    k = cam.k
    X, Y = cam(STX, FL + .26)

    def d(c):
        c.save()
        c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(X - .125 * k, Y - .235 * k, X + .125 * k, Y), 9, 9), skia.ClipOp.kIntersect, True)
        c.drawPaint(ink("#5a1a08", .8 * k_))
        flame(c, t * .8, X, Y + .01 * k, .21 * k * (.35 + .65 * k_), 3, 1, 1.5)
        c.restore()
        for i in range(5):
            x = X - .10 * k + i * .05 * k
            c.drawLine(x, Y - .235 * k, x, Y, ink("#1a1f24", 1, .013 * k))
    S.vec(d)
    S.glow(X, Y - .1 * k, .95 * k, "#ff7a22", .40 * k_ * flick(t, 2, .16), 2)


class Dug:
    """Землянка в разрезе: метры → px через cam."""

    def __init__(s, cam, Lo, Li, lamps, seed=1, snow=.17, furn=True):
        s.cam, s.Li, s.lamps, s.snow = cam, Li, lamps, snow
        k = cam.k
        s.k = k
        X_ = lambda px: (px - cam.ox) / k + cam.cx if hasattr(cam, "cx") else (px - cam.ox) / k
        s.f = f = lambda px: cam(0, surf(X_(px)))[1]
        box = (-MX, cam(0, 1.3)[1], W + MX, cam(0, -7.4)[1])
        hole = skia.Path()
        hole.addPath(poly(rect(cam, XL, FL, XR, CE + .02)))
        hole.addPath(poly(rect(cam, -2.6, FL - .01, XL + .02, FL + 1.50)))

        def inside(c):
            c.drawPath(poly(rect(cam, -1.70, FL, XR + .02, CE + .06)), ink("#1d120c"))
            n = 9
            h = (CE + .05 - FL) / n
            for i in range(n):
                plank(c, rect(cam, XL, FL + i * h + .004, XR, FL + (i + 1) * h - .004), mix("#a87448", "#7d5535", (i * .37) % 1), 300 + seed + i, var=.08, knot=.5)
            for x in (-1.50, -.40, .62, 1.50):
                plank(c, rect(cam, x - .045, FL, x + .045, CE + .05), "#8a5f3c", 330 + int(x * 10), along=1, grain=.8)
            c.drawPath(poly(rect(cam, XL, CE - .02, XR, CE + .06)), ink("#160c07", .55, blur=10))
            if not furn:
                return
            # полка, банки, травы
            plank(c, rect(cam, .70, -1.00, 1.42, -.965), "#b9824c", 341)
            x = .74
            for w_, h_, col in ((.07, .13, "#c98a3a"), (.07, .13, "#8fae4a"), (.07, .13, "#b5523c")):
                g = rect(cam, x, -.965, x + w_, -.965 + h_)
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(*g[0], *g[2]), 7, 7), ink(col))
                c.drawRect(skia.Rect.MakeLTRB(g[0][0] - 1, g[0][1] - 8, g[1][0] + 1, g[0][1] + 3), ink("#e9e1cf"))
                c.drawRect(skia.Rect.MakeLTRB(g[0][0] + 4, g[0][1] + 8, g[0][0] + 8, g[2][1] - 8), ink("#fff", .35))
                x += w_ + .02
            for hx, col, cs in ((-.18, "#7d9a4a", "#c9a0d0"), (.05, "#8a9a3f", "#e0b04a"), (.30, "#6b8a4a", "#d97a5a")):
                hx_, hy_ = cam(hx, CE)
                r = random.Random(int(hx * 100))
                for j in range(16):
                    a = r.uniform(-.34, .34)
                    ln = r.uniform(.24, .36) * k
                    e_ = (hx_ + math.sin(a) * ln, hy_ + math.cos(a) * ln)
                    c.drawLine(hx_, hy_, *e_, ink(mul(col, r.uniform(.75, 1.2)), 1, 3))
                    c.drawCircle(*e_, r.uniform(3, 6.5), ink(mul(cs, r.uniform(.85, 1.1))))
                c.drawCircle(hx_, hy_ + 10, 7, ink("#c9a56a"))
            # дрова
            for j in range(2):
                for i in range(5 - j):
                    log_end(c, *cam(.20 + i * .125 + j * .062, FL + .062 + j * .108), .061 * k, i + j * 7)
            # кровать
            for x0 in (-.02, 1.44):
                plank(c, rect(cam, x0, FL, x0 + .08, FL + .52), "#9a6a42", 350, along=1)
            plank(c, rect(cam, -.02, FL + .26, 1.52, FL + .38), "#b07c4c", 352)
            c.drawPath(blob([cam(.03, FL + .38), cam(.05, FL + .47), cam(.7, FL + .48), cam(1.44, FL + .47), cam(1.46, FL + .38), cam(.7, FL + .37)]), ink("#000", shader=lin(cam(0, FL + .48), cam(0, FL + .37), ["#e8cf8e", "#a8854a"])))
            r = random.Random(9)
            for _ in range(60):
                x, y = r.uniform(.05, 1.44), r.uniform(FL + .38, FL + .47)
                c.drawLine(*cam(x, y), *cam(x + r.uniform(-.06, .06), y + r.uniform(-.04, .02)), ink(r.choice(["#f5e2a8", "#c9a55a"]), .8, 2))
            stove(c, cam)
        s.room = bake(inside, Li, lamps=lamps)

        def front(c):
            soil(c, f, cam(0, -7.4)[1], seed, ("#6d5138", "#4f3829", "#33251c"), stones=60, roots=12, strata=9, clip=hole)
            # кромка выреза
            for a, b in ((rect(cam, XR, FL - .06, XR + .075, CE), 361),):
                plank(c, a, "#cfa06c", b, along=1, var=.02)
            plank(c, rect(cam, -1.72, FL - .06, XR + .075, FL), "#c4935e", 363, var=.02)
            for i, x in enumerate(np.arange(XL - .10, XR + .36, .205)):
                log_end(c, *cam(x, CE + .10), .105 * k, i)
            r = random.Random(3)
            x = XL - .24
            while x < XR + .42:                         # береста внахлёст
                w_ = r.uniform(.42, .60)
                y0 = CE + .212 + .010 * (int(x * 7) % 2)
                q = [cam(x, y0 + .010), cam(x + w_, y0 + .034), cam(x + w_, y0 + .062), cam(x, y0 + .040)]
                c.drawPath(poly(q), ink("#000", shader=lin(q[0], q[2], ["#fbf5e8", "#d9cdb6"])))
                for _ in range(5):
                    u = r.uniform(x + .03, x + w_ - .05)
                    c.drawLine(*cam(u, y0 + .036), *cam(u + r.uniform(.02, .05), y0 + .038), ink("#4a3a30", .85, 2.4))
                x += w_ - .07
            # дверной косяк и притолока
            log_end(c, *cam(-1.70, FL + 1.58), .095 * k, 77)
            log_end(c, *cam(-1.76, FL + 1.76), .085 * k, 78)
            plank(c, rect(cam, -1.70, FL, -1.63, FL + 1.49), "#8a5a35", 365, along=1)
            for y in (.35, 1.1):
                c.drawRect(skia.Rect.MakeLTRB(*cam(-1.72, FL + y + .02), *cam(-1.61, FL + y - .02)), ink("#39424a"))
            c.drawCircle(*cam(-1.735, FL + .78), .022 * k, ink("#c9a25a"))
            grass(c, lambda x: f(x) + 4, cam(-1.72, 0)[0], W + MX, 260, 26, ["#5a5a34", "#7a7440", "#9a8c50"], 5)
        s.front = bake(front, Lo, box=box, lamps=[(*q[:4], q[4] * .22) for q in lamps])

        def sn(c):
            X = np.arange(-MX, W + MX + 14, 12)
            th = lambda x: snow * k * (1 + .22 * math.sin(x * .011 + 1) + .10 * math.sin(x * .031)) * (1 - .85 * math.exp(-((X_(x) + 1.80) / .10) ** 2))
            top = [(x, f(x) - th(x)) for x in X]
            c.clipPath(hole, skia.ClipOp.kDifference, True)
            c.drawPath(poly(top + [(x, f(x) + (4 + .42 * k * ss(clamp((X_(x) + 1.62) / .55)))) for x in X[::-1]]), ink("#000", shader=lin((0, cam(0, .62)[1]), (0, cam(0, -.5)[1]), ["#f4f9ff", "#cfe0f2", "#93b0d2"])))
            c.drawPath(poly([(x, y + 3) for x, y in top], False), ink("#ffffff", .9, 6, blur=1.5))
            r = random.Random(8)
            for _ in range(200):
                x = r.uniform(-MX, W + MX)
                c.drawCircle(x, f(x) - th(x) * r.random(), r.uniform(.8, 2), ink("#ffffff", r.uniform(.4, 1)))
            y0 = cam(0, -2.42)[1]                      # снег перед дверью
        s.sn = bake(sn, Lo, box=box) if snow else None

    def pipe(s, c, y1=.95, y0=FL + .74):
        cam, k = s.cam, s.k
        a, b = cam(STX, y0), cam(STX, y1)
        w = .052 * k
        c.drawRect(skia.Rect.MakeLTRB(a[0] - w, b[1], a[0] + w, a[1]), ink("#000", shader=lin((a[0] - w, 0), (a[0] + w, 0), ["#7d8992", "#aab5bd", "#4b555d", "#2c343a"], [0, .3, .7, 1])))
        for y in np.arange(y0 + .35, y1 - .1, .45):
            Y = cam(0, y)[1]
            c.drawRect(skia.Rect.MakeLTRB(a[0] - w * 1.18, Y - 5, a[0] + w * 1.18, Y + 5), ink("#5d6871"))
        c.drawPath(poly([(b[0] - w * 2.1, b[1] - .05 * k), (b[0], b[1] - .14 * k), (b[0] + w * 2.1, b[1] - .05 * k)]), ink("#000", shader=lin((b[0] - w * 2, 0), (b[0] + w * 2, 0), ["#8d99a2", "#4b555d"])))
        for d in (-1, 1):
            c.drawLine(b[0] + d * w * .8, b[1], b[0] + d * w * 1.1, b[1] - .06 * k, ink("#4b555d", 1, 4))

    def draw(s, S, t, fl=1., people=None, py=.95, snow_dy=0., Lp=None, fire=1., tint=(1, 1, 1), lampx=-.30):
        cam, k = s.cam, s.k
        S.put(s.room, 1, lamp=fl)
        stove_fire(S, cam, t, fire)
        L = s.Li.but(lamps=[(*q[:4], q[4] * fl) for q in s.lamps], rim=[(4, 5, (1, .78, .45), .45, 2)])

        def pp(c):
            s.pipe(c, CE + .1)
            if people:
                people(c)
            if lampx is not None:
                x, y = cam(lampx, CE + .02)
                c.drawLine(x, y, x, y + .10 * k, ink("#3a4147", 1, 4))
                lantern_at(c, x, y + .10 * k, .34 * k, 2.4 * math.sin(t * 1.2))
        S.dyn(pp, L, (cam(-2.1, 0)[0], cam(0, CE + .05)[1], cam(XR + .02, 0)[0], cam(0, FL - .02)[1]))
        if lampx is not None:
            x, y = cam(lampx, CE - .30)
            S.glow(x, y, 1.35 * k, "#ff9a40", .26 * fl, 2)
            S.glow(x, y, .24 * k, "#ffe0a0", .34 * fl, 1.6)
        if s.sn is not None:
            S.put(s.sn, 1, dy=snow_dy, tint=tint)
        S.put(s.front, 1, lamp=fl, tint=tint)
        S.dyn(lambda c: s.pipe(c, py, surf(STX) - .02), Lp or NOL, (cam(STX - .3, 0)[0], cam(0, py + .3)[1], cam(STX + .3, 0)[0], cam(0, surf(STX) - .06)[1]))


def dug_set(k, ox, oy, night=True, snow=.17, Lo=None, furn=True, amb=(.34, .28, .28)):
    cam = Cam(0, 0, k, ox=ox, oy=oy)
    Lo = Lo or (Light(((.36, .48, .64), (.24, .30, .40)), sun=(.5, -.8, (.5, .7, .95), .25), rim=[(-4, 5, (.6, .8, 1), .5, 2)]) if night else Light(((.80, .84, .95), (.62, .62, .70)), sun=(.6, -.7, (1, .85, .7), .2)))
    Li = Light((amb, amb))
    lamps = [(*cam(-.30, CE - .30), 1.12 * k, (1, .72, .42), .95), (*cam(STX, FL + .38), .95 * k, (1, .52, .20), .85)]
    return Dug(cam, Lo, Li, lamps, snow=snow, furn=furn), cam, Lo


def winter(G, seed=30, stars=60):
    return Woods(dict(FROST, snow=True), G, seed, k=1.0, mist_=.55, firn=(8, 6), stars=stars)


# ---------- 1. Мороз и тепло ----------
@F2.shot(pre=.45, post=.75, y=1500, hot=("мороз", "зимы"), grade=dict(vig=.5, sat=1.06, bloom=.5))
def hook(E):
    d, cam, Lo = dug_set(262, 540, 1330)
    k = cam.k
    w = winter(cam(0, .55)[1], 31)
    t_m, t_tr, t_2, t_z, t_t = E.w("мороз"), E.w("трещат"), E.w("двух"), E.w("зимы"), E.w("там")
    DY = 1010

    def cv(c):                                         # снег спереди: пока не нырнули, комнаты не видно
        f = d.f
        X = range(-MX, W + MX + 14, 12)
        g = lambda x: f(x) - .13 * k
        c.drawPath(poly([(x, g(x)) for x in X] + [(W + MX, H + MY + 700), (-MX, H + MY + 700)]), ink("#000", shader=lin((0, 1240), (0, 2100), ["#eef6ff", "#a9c4e2", "#6d8fb8"])))
        for i in range(8):
            q = ground_f(1330 + i * 95, 22, 40 + i, 1.5)
            P = [(x, max(q(x), g(x) + 14)) for x in X]
            c.drawPath(poly(P + [(x, y + 44) for x, y in P[::-1]]), ink("#5f82ae", .22, blur=16))
        for _ in range(260):
            c.drawCircle(R0.uniform(-MX, W + MX), R0.uniform(1300, 2050), R0.uniform(.8, 2.2), ink("#ffffff", R0.uniform(.4, 1)))
    R0 = random.Random(4)
    cover = bake(cv, Lo.but(rim=[]), box=(-MX, 1000, W + MX, 2760)) if not eng.DRY else None

    def fn(t):
        sh = .008 * math.sin(t * 52)
        q = dict(hip=(sh, .60), chest=(.01 + sh, 1.00), head=(.03 + sh, 1.215), hr=(-.04, .93), hl=(.13, .90), fl=(-.10, 0), fr=(.10, 0))
        a = pose("cold", **q)
        b = pose("scared", **dict(q, head=(.0, 1.225), tilt=10, lx=-.8, ly=1))
        p = keys(t, (t_tr - .05, a), (t_tr + .15, b), (t_tr + .9, b), (t_tr + 1.2, a), (99, a))
        return alive(dict(p, x=cam(.35, 0)[0], y=cam(0, surf(.35) + .12)[1]), t, 3)
    E.sfx("amb_howl", 0, -15, dur=t_2 + 1.2, fade=(.5, 1.6))
    E.sfx("amb_fire", t_2 - .2, -13, dur=E.d - t_2 + 1.2, fade=(1.4, .8))
    E.sfx("twig", t_tr - .02, -7, pan=-.4)
    E.sfx("twig", t_tr + .38, -11, pan=.5, rate=.8)
    E.sfx("whoosh_l", t_2 - .45, -16, rate=.8)
    E.sfx("owl_hoot", t_t + .1, -17, pan=-.1)
    E.over = title_over("землянка")

    def ppl(c):
        x, y = cam(.30, FL + .47)
        owl(c, x, y, .44 * k, look=(-.3, .5 * seg(E.t, t_t, t_t + .3)), lid=max(.30, owl_blink(E.t)), wing=(0, .30 + .05 * math.sin(E.t * 2)), wear=scarf_owl(), sq=1 + .02 * math.sin(E.t * 2))

    def draw_(S, t):
        E.t = t
        u = seg(t, t_2 - .55, t_2 + 1.25, eio)
        cy = lerp(-30, DY, u) + 12 * seg(t, t_2 + 1.2, E.d + 1)
        S.begin(t, Cam2(4 * wob(t, 1, .12), cy + 5 * wob(t, 2, .1), lerp(1.0, 1.10, seg(t, t_2 + .8, E.d + .5))))
        w.back(S, t)
        moon(S, 850, 250, 62)
        fl = flick(t, k=.06)
        d.draw(S, t, fl, ppl, Lp=Lo)
        ca = 1 - seg(t, t_2 - .35, t_2 + .35)
        if ca > 0:
            S.put(cover, 1, ca)
        if cy < 900:
            man(S, t, fn, k, Lo.mul(1.25), "snow", wind=.5)
            blizzard(S, t, .55 * (1 - seg(cy, 200, 800)), -420, 220)
            r = random.Random(5)
            for j, (x, t0) in enumerate(((210, t_tr + .1), (880, t_tr + .5))):    # снег с ветки
                if t0 < t < t0 + 1.4:
                    v = t - t0
                    S.dots([(x + r.uniform(-70, 70) * (1 + v), 520 + r.uniform(0, 120) + 760 * v * v * .6, r.uniform(4, 13), 1, 1, 1, .8 * (1 - v / 1.4)) for _ in range(40)], p=.8)

        def ruler(c):
            for i, s_ in ((1, "1 м"), (2, "2 м")):
                a = seg(t, t_2 - .25 + .45 * i, t_2 + .05 + .45 * i)
                if a > 0:
                    x, y = cam(1.90, .3 - i)
                    c.drawLine(x - 34, y, x + 24, y, ink("#0b1d36", .6 * a, 11))
                    c.drawLine(x - 34, y, x + 24, y, ink(HOT, a, 5))
                    text(c, s_, x - 4, y - 18, font(BB, 42), HOT, a, sh=(0, 3, "#000", .8 * a, 8))
            a = seg(t, t_2 - .2, t_2 + .1)
            if a > 0:
                x = cam(1.90, 0)[0]
                y0, y1 = cam(0, .3)[1], cam(0, .3 - 2 * seg(t, t_2 - .2, t_2 + 1.1))[1]
                c.drawLine(x - 34, y0, x - 34, y1, ink(HOT, a, 5))
        S.vec(ruler)
        a = seg(t, t_z - .15, t_z + .15)
        if a > 0:
            def th(c):
                x, y = cam(-1.88, -2.86)
                v = lerp(-25, 14, seg(t, t_z, t_z + 1.0))
                cl = thermo(c, x + 40, y + 20, 250, v, a=a)
                text(c, degrees(v), x + 92, y - 40, font(BB, 64), "#ffffff", a, al="l", sh=(0, 3, "#000", .8 * a, 8))
            S.vec(th)
        motes(S, t, 30, 5, (1, .8, .5), a=.4 * u)
    return draw_


# ---------- 2. Склон и бассейн ----------
@F2.shot(pre=.6, post=.95, tr=.7, how="snow", y=1640, hot=("склоне", "бассейн"), grade=dict(vig=.24, sat=1.10, bloom=.35))
def place(E):
    X2 = 1130
    ter = [(-300, 520), (0, 625), (330, 780), (424, 830), (446, 1084), (790, 1088), (900, 1102), (1080, 1130), (2600, 1130)]
    f = lambda x: float(np.interp(x, [p[0] for p in ter], [p[1] for p in ter])) + 5 * math.sin(x * .013)
    w = Woods(DAY, 1010, 90, k=.9, mist_=.6)
    L = Light(((1, 1, .95), (.86, .88, .82)), sun=(-.7, -.7, (1, .92, .7), .22), rim=[(5, 5, (1, .97, .8), .35, 2)])
    px0, px1, py1 = X2 + 230, X2 + 850, 1500
    box = (-MX, 380, X2 + W + MX, H + MY)
    hole = poly([(px0, 1120), (px1, 1120), (px1 - 14, py1), (px0 + 14, py1)])
    hx = 548                                            # домик в склоне
    hy = 1084 - 118

    def gr(c):
        soil(c, f, H + MY, 6, ("#8a6844", "#66492f", "#463223"), -MX, X2 + W + MX, 50, 26, clip=hole)
        c.save()
        c.clipPath(hole, skia.ClipOp.kIntersect, True)
        c.drawPaint(ink("#000", shader=lin((0, 1120), (0, py1), ["#5d432c", "#3a2a1d"])))
        r = random.Random(4)
        for _ in range(90):
            c.drawCircle(r.uniform(px0, px1), r.uniform(1130, py1), r.uniform(2, 7), ink(r.choice(["#7a5a3c", "#2c1f16"]), .6))
        c.restore()
        # дом в склоне: дверь, венец, дёрн
        c.save()
        c.translate(hx + 60, hy + 118)
        c.drawPath(blob([(-190, 12), (-196, -130), (-130, -236), (0, -268), (130, -236), (196, -130), (190, 12)]), ink("#5d7f3a"))
        c.drawPath(blob([(-150, 12), (-152, -110), (-96, -196), (0, -216), (96, -196), (152, -110), (150, 12)]), ink("#3a281a"))
        for i, a in enumerate(np.linspace(math.pi * 1.02, math.pi * -.02, 13)):
            log_end(c, 152 * math.cos(a), -58 - 152 * math.sin(a), 23, i)
        for i in range(6):
            plank(c, [(-74 + i * 25, -164), (-50 + i * 25, -164), (-50 + i * 25, 12), (-74 + i * 25, 12)], "#a86a3c", 40 + i, along=1)
        for y in (-128, -34):
            c.drawRect(skia.Rect.MakeLTRB(-78, y, 80, y + 13), ink("#39424a"))
        c.drawCircle(56, -78, 8, ink("#d9b05a"))
        grass(c, lambda x: -232 - 34 * math.cos(x / 130) + 20, -170, 170, 130, 34, ["#4d7a35", "#76a344", "#b4cf62"], 3)
        c.restore()
        grass(c, f, -MX, px0 - 4, 900, 50, ["#4d7a35", "#76a344", "#b4cf62"], 8)
        grass(c, f, px1 + 4, X2 + W + MX, 260, 50, ["#4d7a35", "#76a344", "#b4cf62"], 9)
    g = bake(gr, L.but(rim=[]), box=box)
    k = 262
    t_i, t_s, t_r, t_d, t_b = E.w("место"), E.w("склоне"), E.w("ровном"), E.w("дождя"), E.w("бассейн")
    wl = lambda t: lerp(py1 - 6, 1182, seg(t, t_r + .5, t_b + .1, lambda x: ss(x)))
    pan = lambda t: X2 * seg(t, t_r - .55, t_r + .45, eio)
    hx1 = 196

    def f1(t):
        p = walkto(t, -300, hx1, -.3, 1.35, f(hx1) + 6, k, mood="smile")
        p["y"] = f(p["x"]) + 6
        pt_ = pose("grin", hr=(.42, 1.02), hl=(-.14, .66), chest=(.02, 1.03), head=(.04, 1.255), x=hx1, y=f(hx1) + 6, fl=(-.12, .03), fr=(.12, -.03))
        return alive(keys(t, (1.2, p), (t_s - .1, p), (t_s + .2, pt_, back), (99, pt_)), t, 4)

    def f2(t):
        b = 5 * math.sin(t * 2.4)
        dp = seg(t, t_r + .9, t_b)
        y = py1 - 8 - 120 * seg(t, t_d + .2, t_b + .3) + b * dp
        a = pose("calm", hl=(-.13, .62), hr=(.14, .64), ly=.8, lx=.2)
        c_ = pose("cold", hl=(-.42, .86 + .03 * math.sin(t * 5)), hr=(.42, .86 - .03 * math.sin(t * 5)), ly=-.2, bt=.2, eye=.7, smile=-.8, el=1, er=1, op=0)
        return alive(dict(keys(t, (t_d - .1, a), (t_d + .5, c_), (99, c_)), x=X2 + 470, y=y, f=1, pack=False), t, 6)
    steps(E, "step_grass", -300, hx1, -.3, 1.35, k, gain=-15)
    E.sfx("amb_birds", 0, -14, dur=t_r + .6, fade=(.4, .8))
    E.sfx("pop", t_s, -16)
    E.sfx("whoosh_l", t_r - .55, -17)
    E.sfx("amb_rain", t_r + .1, -9, dur=E.d - t_r + 1, fade=(.8, .8))
    E.sfx("splash", t_d + .1, -14)
    E.sfx("splash", t_b - .05, -11, pan=.3)
    E.sfx("owl_hoot", t_b + .15, -15, pan=.3)

    def over(c, t):
        chip(c, "МЕСТО", t, .15, t_r - .2)
        if t > t_s:
            x, y = hx + 60 - pan(t), hy - 246
            tick_(c, x, y - 40, 44, t, t_s + .05)
        cross(c, X2 + 540 - pan(t), 850, 52, t, t_b + .10)
        tag(c, "бассейн", X2 + 540 - pan(t), 740, t, t_b + .28, size=62)
    E.over = over

    def draw_(S, t):
        cx = pan(t)
        S.begin(t, Cam2(cx + 4 * wob(t, 1, .12), 5 * wob(t, 2, .1), 1.0 + .03 * seg(t, 0, E.d)))
        wet = seg(t, t_r - .1, t_r + .8)
        w.back(S, t, tint=tuple(lerp(1, v, wet) for v in (.62, .72, .84)), par=(.03, .07, .12))
        S.put(g, 1, tint=tuple(lerp(1, v, wet) for v in (.72, .78, .88)))
        if cx < X2 - 40:
            man(S, t, f1, k, L, over=None)

            def wt(c):                                 # вода стекает мимо
                P = [(300, 716), (420, 770), (500, 770), (620, 752), (740, 800), (840, 1000), (930, 1070), (1070, 1090)]
                arrow(c, P, seg(t, t_s + .25, t_s + 1.1, eio), 10, "#8fd4ff")
                Q = cr(P, 10)
                for i in range(7):
                    v = (t * .55 + i / 7) % 1
                    q = Q[int(v * (len(Q) - 1))]
                    c.drawCircle(float(q[0]), float(q[1]) - 22, 7, ink("#dff2ff", .9 * math.sin(math.pi * v) * seg(t, t_s + .5, t_s + 1)))
            S.vec(wt)
        if cx > 60:
            Lw = L.mul(.82)
            yw = wl(t)
            man(S, t, f2, k, Lw, sh=0)

            def ow(c):
                u = seg(t, t_b - .15, t_b + .25, back)
                x, y = X2 + 710 - 36 * math.sin(t * .9), yw + 26 + 9 * math.sin(t * 2.1 + 1) - 420 * (1 - u)
                a = 6 * math.sin(t * 1.7)
                c.save()
                c.translate(x, y)
                c.rotate(a)
                owl(c, 0, 10, 168, look=(-.5, .1), lid=.38, wear=shades_owl, legs=False)
                for i in range(12):
                    a0 = i * 30
                    c.drawArc(skia.Rect.MakeLTRB(-96, -46, 96, 22), a0, 31, False, ink("#e8503a" if i % 2 else "#fff6ea", 1, 40, cap="b"))
                c.drawArc(skia.Rect.MakeLTRB(-100, -56, 100, 12), 200, 120, False, ink("#ffffff", .4, 8))
                c.restore()
            if t > t_b - .2:
                S.dyn(ow, Lw, (X2 + 520, 560, X2 + 900, yw + 70))

            def water(c):
                c.save()
                c.clipPath(hole, skia.ClipOp.kIntersect, True)
                pts = [(x, yw + 5 * math.sin(x * .02 + t * 3)) for x in range(px0 - 10, px1 + 20, 14)]
                c.drawPath(poly(pts + [(px1 + 10, py1 + 5), (px0 - 10, py1 + 5)]), ink("#000", shader=lin((0, yw), (0, py1), ["#8fcbe4", "#4a8fb4", "#28597a"], None, [.62, .72, .86])))
                c.drawPath(poly(pts, False), ink("#eaf8ff", .9, 5))
                r = random.Random(int(t * 5))
                c.restore()
                for i in range(7):
                    T_ = .8 + .1 * i
                    j = int(t / T_ + i * .37)
                    x = px0 + 40 + (px1 - px0 - 80) * hsh(i, j)
                    rings(c, t, x, yw + 6, (j - i * .37) * T_, 46, 1, a=.7, T=.7)
            S.vec(water)
            rain_(S, t, int(330 * wet), 3, 1700, (50, 130), (.10, .34), (1.3, 2.8))
        motes(S, t, 40, 3, a=.5 * (1 - wet))
        fall(S, t, 5, 6, ("#a9c25a", "#d9b04a", "#8fae4a"), 60, L=L, al=1 - wet)
    return draw_


# ---------- 3. Чертёж ----------
PL = dict(k=232, ox=556, oy=805)


@F2.shot(pre=.75, post=.45, tr=.7, how="paper", y=1562, grade=dict(vig=.5, sat=1.05, bloom=.25, bth=.75), hot=("рост",))
def blueprint(E):
    cam = Cam(0, 0, PL["k"], ox=PL["ox"], oy=PL["oy"])
    k = cam.k
    t2, t3, tp, tr_, tv, tw = E.w("два"), E.w("три"), E.w("потолок"), E.w("рост"), E.w("вход"), E.w("вода")

    def lines(c):
        P = [cam(x, surf(x)) for x in np.linspace(-1.96, 2.05, 60)]
        L_(c, [cam(-2.05, -2.42)] + P, 3.6)
        for i in range(11):
            x = -1.5 + i * .34
            p = cam(x, surf(x) - .02)
            L_(c, [p, (p[0] - 14, p[1] + 20)], 1.8, .6)
        L_(c, [cam(XL, CE), cam(XL, FL), cam(XR, FL), cam(XR, CE)], 3.4)
        L_(c, [cam(XR + .08, CE), cam(XR + .08, FL - .06), cam(XL - .1, FL - .06)], 2.2, .7)
        for x in np.arange(XL - .05, XR + .2, .205):
            c.drawCircle(*cam(x, CE + .10), .10 * k, ink(INK, .95, 2.4))
        L_(c, [cam(XL - .2, CE + .23), cam(XR + .2, CE + .23)], 3, 1, HOT)
        L_(c, [cam(-1.70, FL), cam(-1.70, FL + 1.5), cam(-1.62, FL + 1.5), cam(-1.62, FL)], 2.6)
        q = lambda a, b: cam(STX + a, FL + b)
        L_(c, [q(-.2, .12), q(-.22, .68), q(.22, .68), q(.2, .12)], 2.8, close=True)
        L_(c, [q(-.10, .28), q(-.10, .48), q(.10, .48), q(.10, .28)], 2, close=True)
        L_(c, [q(-.05, .68), q(-.05, 3.1)], 2.6)
        L_(c, [q(.05, .68), q(.05, 3.1)], 2.6)
        L_(c, [q(-.12, 3.14), q(0, 3.24), q(.12, 3.14)], 2.6)
        for i in range(3):
            P = [q(.02 + .05 * math.sin(v * 5 + i) + .10 * v, 3.34 + .12 * i + .34 * v) for v in np.linspace(0, 1, 9)]
            L_(c, P, 1.8, .6)
        L_(c, [cam(.0, FL), cam(.0, FL + .4), cam(1.5, FL + .4), cam(1.5, FL)], 2.6)
        L_(c, [cam(.0, FL + .28), cam(1.5, FL + .28)], 1.8, .7)

    def dims(c, t):
        pl = lambda t0: pulse(t, t0, t0 + .2, t0 + .9, t0 + 1.3)
        dim_t(c, cam(XL, FL), cam(XR, FL), "3 м", seg(t, t3 - .1, t3 + .7, lambda x: x), off=70, col=HOT, size=54, ta=(0, 58), hot=pl(t3 + .1))
        stick(c, *cam(.52 - .85, FL), k, 1.62, u=seg(t, tp, tp + .3))
        dim_t(c, cam(-.02, FL), cam(-.02, CE), "твой рост", seg(t, tr_ - .25, tr_ + .5, lambda x: x), col=HOT, size=46, ta=(26, 16, "l"), hot=pl(tr_))
        u = seg(t, tv - .1, tv + .6, eo)
        arrow(c, [cam(-1.35, FL + .10), cam(-1.75, FL + .06), cam(-2.18, FL - .10)], u, 8, "#8fd4ff")
        for i in range(3):
            v = (t * .8 + i / 3) % 1
            if t > tw - .1:
                p = np.array(cam(-1.2, FL + .07)) * (1 - v) + np.array(cam(-2.2, FL - .1)) * v
                c.drawCircle(float(p[0]), float(p[1]) - 16, 7, ink("#8fd4ff", .9 * math.sin(math.pi * v)))
        # план сверху
        z = spring(t - t2 + .1, 2.2, .55) if t > t2 - .1 else 0
        if z > 0:
            c.save()
            c.translate(880, 480)
            c.scale(z, z)
            c.drawRect(skia.Rect.MakeLTRB(-132, -122, 132, 122), ink("#0c2a52", .5, blur=8))
            L_(c, [(-90, -60), (90, -60), (90, 60), (-90, 60)], 3.4, 1, HOT, close=True)
            L_(c, [(-90, -20), (-112, -20), (-112, 20), (-90, 20)], 2.4)
            text(c, "сверху", 0, -82, font(BR, 32), INK)
            text(c, "2 × 3 м", 0, 104, font(BB, 42), HOT)
            c.restore()
    return blueprint_scene(E, lines, dims, "ЗЕМЛЯНКА", "в разрезе", b=3.2)


# ---------- 4. Макет ----------
def dug_model():
    M = Maket()
    g = M.part("ground")
    a, b, d = 2.35, 1.95, -2.05
    x0, x1, y0, y1 = -1.55, 1.55, -1.05, 1.05
    for q in ([(-a, -b, 0), (a, -b, 0), (a, y0, 0), (-a, y0, 0)], [(-a, y1, 0), (a, y1, 0), (a, b, 0), (-a, b, 0)], [(-a, y0, 0), (x0, y0, 0), (x0, y1, 0), (-a, y1, 0)], [(x1, y0, 0), (a, y0, 0), (a, y1, 0), (x1, y1, 0)]):
        g.quad(q, "grass", "#86a852")
    z = -1.5
    for q in ([(x0, y1, z), (x1, y1, z), (x1, y1, 0), (x0, y1, 0)], [(x0, y0, z), (x0, y1, z), (x0, y1, 0), (x0, y0, 0)], [(x1, y1, z), (x1, y0, z), (x1, y0, 0), (x1, y1, 0)], [(x1, y0, z), (x0, y0, z), (x0, y0, 0), (x1, y0, 0)], [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]):
        g.quad(q, "soil", "#6b4d34", two=True)
    for q in ([(-a, -b, d), (a, -b, d), (a, -b, 0), (-a, -b, 0)], [(a, -b, d), (a, b, d), (a, b, 0), (a, -b, 0)], [(a, b, d), (-a, b, d), (-a, b, 0), (a, b, 0)], [(-a, b, d), (-a, -b, d), (-a, -b, 0), (-a, b, 0)]):
        g.quad(q, "soil", "#8a6343")
    w = M.part("walls")
    n = 15
    for i in range(n):
        x = x0 + (x1 - x0) * i / n
        for y in (y0, y1 - .06):
            w.box(x, y, z + .02, (x1 - x0) / n - .012, .06, 1.92, "wood", "#c08a55", 2, wire=i in (0, n - 1))
    m = 10
    for i in range(m):
        y = y0 + (y1 - y0) * i / m
        for x in (x0, x1 - .06):
            w.box(x, y, z + .02, .06, (y1 - y0) / m - .012, 1.92, "wood", "#c08a55", 2, wire=i in (0, m - 1))
    l = M.part("logs")
    for i, x in enumerate(np.arange(-1.66, 1.70, .222)):
        l.log((x, -1.34, .54), (x, 1.34, .54), .108, .108, n=12, wire=i % 3 == 0)
    r = M.part("birch")
    for i in range(5):
        x = -1.66 + i * .655
        r.obox((x, -1.27, .655 + .012 * (i % 2)), (.70, 0, .02), (0, 2.54, 0), (0, 0, .022), "birch", "#f3ead8", 1)
    bump = lambda x, y, A, B: max(0., (1 - (abs(x) / A) ** 5)) ** .6 * max(0., (1 - (abs(y) / B) ** 5)) ** .6 * (1 + .12 * (1 - (x / A) ** 2) * (1 - (y / B) ** 2))

    def F_(A, B, h, o):
        def f_(u, v):
            x, y = lerp(-A, A, u), lerp(-B, B, v)
            return x, y, .02 + o + h * bump(x, y, A, B)
        return f_
    s = M.part("soil")
    s.surf(F_(2.22, 1.82, 1.02, 0), 30, 24, "soil", "#7a5638", wire=True)
    t = M.part("turf")
    t.surf(F_(2.30, 1.90, 1.10, .015), 32, 26, "grass", "#7fa64a", wire=True)
    q = random.Random(4)
    f = F_(2.30, 1.90, 1.10, .015)
    for i in range(150):
        x, y, z_ = f(q.uniform(.08, .92), q.uniform(.08, .92))
        h = q.uniform(.07, .15)
        t.tri([[(x - .02, y, z_), (x + .02, y, z_), (x + q.uniform(-.04, .04), y, z_ + h)]], [[(0, -.5, .8)] * 3], [[(0, 0)] * 3], None, q.choice(["#9ac25a", "#6d9a3c", "#b8d46a"]), t.nid())
    for i in range(16):
        x, y, z_ = f(q.uniform(.15, .85), q.uniform(.15, .85))
        t.box(x, y, z_ + .06, .05, .05, .04, None, q.choice(["#ffd35e", "#ffffff", "#f29ab0"]), wire=False)
    # вход спереди и труба
    e = M.part("door")
    for x in (-.52, .44):
        e.log((x + .04, -1.92, -.02), (x + .04, -1.92, .98), .07, .07, n=10)
    e.log((-.66, -1.92, 1.02), (.66, -1.92, 1.02), .08, .08, n=10)
    for i in range(6):
        e.box(-.44 + i * .148, -1.90, .0, .142, .05, .94, "wood", "#a8643a", 2, wire=i in (0, 5))
    for z_ in (.2, .7):
        e.box(-.44, -1.93, z_, .88, .03, .05, "metal", "#4a545c")
    gl = M.part("glass")
    gl.quad([(-.12, -1.935, .42), (.14, -1.935, .42), (.14, -1.935, .64), (-.12, -1.935, .64)], None, "#ffcf73", em=.95)
    e.r.random()
    p = M.part("pipe")
    p.log((1.05, .35, .9), (1.05, .35, 1.86), .085, .085, t="metal", col="#7d8992", n=14, caps=(None, "metal"), capcol="#2c343a")
    return M.seal()


@F2.shot(pre=1.0, post=2.5, tr=0, how="cut", y=1562, gaps=[(2, 1.9)], hot=("пять",), grade=dict(vig=.5, sat=1.05, bloom=.4, bth=.72))
def model(E):
    M = dug_model() if not eng.DRY else None
    bp = F2.build(2)
    t0 = E.w("слоев")
    J = [E.w(q) - .12 for q in ("стены", "бревна", "береста", "земля", "трава")]
    N = [("walls", "Стены", "доски от осыпания", 1.55), ("logs", "Брёвна", "вплотную", 2.25), ("birch", "Береста", "не пускает воду", 2.85), ("soil", "Земля", "держит тепло", 3.35), ("turf", "Трава", "держит землю", 4.55, ("door", "glass", "pipe"))]
    pops = [t0 - .1 + i * .28 for i in range(5)]

    def tick(S, t, on):
        gl = M.P["glass"]
        if len(gl.T):
            gl.T[:, 6] = .15 + .8 * on
        if on > 0:
            x, y = M.pt("glass", (0, -1.94, .55))
            S.glow(x, y, 190, "#ffb04a", .5 * on * max(0, math.cos(M.yw)), 2)
            x, y = M.pt("pipe", (1.05, .35, 1.90))
            smoke(S, t, x, y, 9, 3, 330 * on, 40, (.85, .9, .96), .34 * on, (9, 58), 50)
    return model_scene(E, M, N, bp, PL, pops, J, zx=(1.9, .30), k0=112, k1=196, yaw=(30, 10, -52), pit=(27, -3), floor=None, tick=tick, base=("ground",), snd=["wood_clack", "wood_thud", "whoosh_s", "dig", "leaves_rustle"], y0=960, y1=880)


# ---------- 5. Копаем ----------
@F2.shot(pre=.55, post=.8, tr=.7, how="zoom", y=1560, hot=("досок", "машина"), grade=dict(vig=.24, sat=1.08, bloom=.32))
def dig(E):
    G = 900
    k = 350
    X0, X1 = 330, 800
    w = Woods(DAY, G - 20, 100, k=.8, mist_=.6)
    L = Light(((1, 1, .95), (.82, .84, .80)), sun=(-.7, -.7, (1, .92, .7), .22), rim=[(5, 5, (1, .97, .8), .35, 2)])
    f = lambda x: G + 8 * math.sin(x * .011)
    Y0, Y1, Y2 = G + .26 * k, G + .62 * k, G + 1.16 * k
    t_p, t_d, t_n, t_k, t_z, t_m = E.w("пояса"), E.w("досок"), E.w("копай"), E.w("кубометр"), E.w("земли"), E.w("машина")
    bot = lambda t: lerp(Y0, Y1, seg(t, .0, t_p + .1, lambda x: x)) + (Y2 - Y1) * seg(t, t_n + .3, E.d + .4, lambda x: x)

    def gr(c):
        soil(c, f, H + MY, 11, ("#8a6844", "#66492f", "#463223"), stones=34, roots=14, strata=7)
        grass(c, f, -MX, W + MX, 560, 48, ["#4d7a35", "#76a344", "#b4cf62"], 8)
    g = bake(gr, L.but(rim=[]), box=(-MX, G - 120, W + MX, H + MY))

    def back_(c):
        c.drawRect(skia.Rect.MakeLTRB(X0 - 6, G - 30, X1 + 6, Y2 + 60), ink("#000", shader=lin((0, G), (0, Y2), ["#5d432c", "#37271b"])))
        r = random.Random(4)
        for _ in range(110):
            c.drawCircle(r.uniform(X0, X1), r.uniform(G, Y2 + 40), r.uniform(2, 8), ink(r.choice(["#7a5a3c", "#2c1f16", "#6b4f36"]), .6))
        for _ in range(9):
            stone_(c, r.uniform(X0, X1), r.uniform(G + 30, Y2), r.uniform(10, 24), r.randrange(99))
    bk = bake(back_, L.mul(.86).but(rim=[]))

    def brd(c, s):
        x = X0 - 4 if s < 0 else X1 - 40
        for i in range(2):
            plank(c, [(x + i * 22, G - 46), (x + 22 + i * 22, G - 46), (x + 22 + i * 22, Y2 + 40), (x + i * 22, Y2 + 40)], "#d0995e", 70 + i + (s > 0) * 5, along=1)
    bl, br_ = bake(lambda c: brd(c, -1), L), bake(lambda c: brd(c, 1), L)
    T = 1.15
    ph = lambda t: (t / T + .15) % 1

    def fn(t):
        q = ph(t)
        a = pose("focus", hip=(-.03, .56), chest=(.05, .93), head=(.12, 1.13), hl=(.20, .66), hr=(.34, .50), fl=(-.16, 0), fr=(.16, 0), tilt=-6)
        b = pose("focus", hip=(.0, .53), chest=(.09, .88), head=(.17, 1.07), hl=(.22, .56), hr=(.40, .38), fl=(-.16, 0), fr=(.16, 0), tilt=-8)
        c_ = pose("focus", hip=(-.02, .60), chest=(-.02, 1.00), head=(.02, 1.23), hl=(.12, .88), hr=(.30, 1.00), fl=(-.16, 0), fr=(.16, 0), tilt=4)
        d_ = pose("focus", hip=(-.04, .59), chest=(-.07, 1.00), head=(-.04, 1.23), hl=(-.05, 1.00), hr=(.06, 1.16), fl=(-.16, 0), fr=(.16, 0), tilt=8)
        p = keys(q, (0, a), (.18, b, eo), (.30, b), (.52, c_, eio), (.66, d_, eo), (.80, d_), (1, a))
        st = pose("smile", hl=(-.12, .62), hr=(.22, .72), lx=-.6, ly=.6)
        p = keys(t, (t_d - .25, p), (t_d, st), (t_n + .35, st), (t_n + .6, p), (99, p))
        return alive(dict(p, x=560, y=bot(t) + 2, pack=False), t, 5)
    ang = lambda q: kf(q, (0, 50), (.18, 62), (.30, 58), (.52, -8), (.66, -118), (.80, -122), (1, 50))
    act = lambda t: t < t_d - .12 or t > t_n + .5
    E.sfx("amb_birds", 0, -16, dur=E.d + 1, fade=(.4, .6))
    for i in range(-1, 9):
        t0 = (i + .18 - .15) * T
        if 0 < t0 < E.d and act(t0):
            E.sfx("dig", t0 - .05, -10)
            E.sfx("step_gravel", t0 + .95, -20, pan=-.5)
    E.sfx("wood_thud", t_d + .05, -8, pan=-.3)
    E.sfx("wood_thud", t_d + .25, -8, pan=.3)
    E.sfx("hammer", t_d + .6, -14)
    E.sfx("pop", t_k - .1, -16)
    E.sfx("wood_thud", t_m + .1, -10, pan=-.4)

    def over(c, t):
        chip(c, "КОПАЕМ", t, .15, t_k - .3)

        def bal(c):
            a = kf(t, (t_k, 0), (t_z + .1, 0), (t_z + .45, 13, lambda x: back(x, 1.5)), (t_m, 13), (t_m + .1, 13), (t_m + .8, 0, lambda x: back(x, 1.7)), (99, 0))
            cx, cy = 235, 150
            c.drawPath(poly([(cx - 9, cy), (cx + 9, cy), (cx + 26, 400), (cx - 26, 400)]), ink(INK, .95))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx - 80, 392, cx + 80, 410), 8, 8), ink(INK, .95))
            ar = math.radians(a)
            ex = [(cx + s * 140 * math.cos(ar), cy - s * 140 * math.sin(ar)) for s in (-1, 1)]
            c.drawLine(*ex[0], *ex[1], ink(INK, 1, 11))
            c.drawCircle(cx, cy, 15, ink(HOT))
            for j, (x, y) in enumerate(ex):
                for d in (-62, 62):
                    c.drawLine(x, y, x + d, y + 128, ink(INK, .8, 3.4))
                c.drawPath(blob([(x - 76, y + 126), (x + 76, y + 126), (x + 50, y + 150), (x - 50, y + 150)]), ink(INK, .95))
            x, y = ex[0]
            if t > t_z - .15:
                u = spring(t - t_z + .15, 2.3, .55)
                yy = y + 126 - 260 * (1 - u)
                s = 78
                P = lambda a_, b_, h_: (x + (a_ - b_) * s * .5, yy - 4 - h_ * s * .95 - (2 - a_ - b_) * s * .14 + s * .14)
                c.drawPath(poly([P(0, 1, 0), P(1, 1, 0), P(1, 1, 1), P(0, 1, 1)]), ink("#7d5a3a"))
                c.drawPath(poly([P(1, 1, 0), P(1, 0, 0), P(1, 0, 1), P(1, 1, 1)]), ink("#5a3f29"))
                c.drawPath(poly([P(0, 1, 1), P(1, 1, 1), P(1, 0, 1), P(0, 0, 1)]), ink("#8aab54"))
            x, y = ex[1]
            if t > t_m - .1:
                u = spring(t - t_m + .1, 2.3, .55)
                car(c, x, y + 124 - 260 * (1 - u), 128)
            text(c, "1 м³ земли", 118, 470, font(BB, 34), HOT, seg(t, t_z, t_z + .3))
            text(c, "машина", 372, 470, font(BB, 34), HOT, seg(t, t_m, t_m + .3))
        card(c, 46, 330, 480, 500, t, t_k - .15, 99, bal)
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (0, -20, 1.0, 0), (0, 60, 1.07, .3), seed=5))
        w.back(S, t)
        S.put(g, 1)
        yb = bot(t)
        # подложка ямы рисуется маской: копируем фон ямы
        clip_put(S, bk, [(X0, G - 34), (X1, G - 34), (X1 - 4, yb), (560, yb + 10), (X0 + 4, yb)])
        for s_, q, t0 in ((-1, bl, t_d - .12), (1, br_, t_d + .08)):
            if t > t0:
                u = spring(t - t0, 2.4, .55)
                clip_put(S, q, [(X0 - 8, G - 60), (X1 + 8, G - 60), (X1 + 8, yb + 4), (X0 - 8, yb + 4)], dy=-560 * (1 - u))
                puff(S, t, X0 if s_ < 0 else X1, G, t0 + .16, 10, 4, 1.1)
        if t > t_d + .4:
            u = back(seg(t, t_d + .4, t_d + .62, lambda x: x), 1.6)
            S.dyn(lambda c: plank(c, [(560 - 192 * u, G + 40), (560 + 192 * u, G + 40), (560 + 192 * u, G + 66), (560 - 192 * u, G + 66)], "#b9824c", 90), L.mul(.9), (320, G, 810, G + 100)) if False else None

        def tool(c, wh, h, a_, kk, z):
            if wh == "r" and z == 0:
                q = ph(t) if act(t) else .5
                shovel(c, h, math.radians(ang(q) if act(t) else 78), kk)
        man(S, t, fn, k, L, tools=tool, sh=.25)
        # комья летят
        P = []
        for i in range(-1, 9):
            t0 = (i + .60 - .15) * T
            if act(t0) and 0 < t - t0 < 1.0:
                r = random.Random(i + 50)
                v = t - t0
                for _ in range(16):
                    vx, vy = r.uniform(-620, -330), r.uniform(-820, -520)
                    x, y = 500 + vx * v, bot(t0) - 1.25 * k + vy * v + 1500 * v * v
                    if y < f(x) + 6 or v < .25:
                        P.append((x, y, r.uniform(4, 13), .44, .31, .20, 1))
        if P:
            S.dots(P, hard=.8)
        hh = seg(t, .3, E.d, lambda x: x)
        S.dyn(lambda c: (c.drawPath(blob([(-60, G + 16), (10, G - 60 - 70 * hh), (110, G - 90 - 110 * hh), (210, G - 50 - 60 * hh), (300, G + 16)]), ink("#000", shader=lin((0, G - 180), (0, G + 10), ["#8a6844", "#57402b"]))), [stone_(c, x, G - y * (1 + hh), 13, x) for x, y in ((60, 24), (140, 52), (210, 20))]), L, (-80, G - 260, 320, G + 30))
        motes(S, t, 40, 3, a=.45)
    return draw_


def clip_put(S, spr, P, **k):
    """Слой внутри многоугольника (базовые координаты): через маску поверх копии кадра."""
    if eng.DRY or isinstance(spr, eng._Nul):
        return
    A = S.D.copy()
    S.put(spr, 1, **k)
    m = np.zeros((H, W), np.uint8)
    q = np.array([S.pt(x, y) for x, y in P])
    cv2.fillPoly(m, [np.round(q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    b = m < 255
    a = (m.astype(np.float32) / 255)[..., None]
    y0, y1 = 0, H
    D = S.D[..., :3]
    D[b] = (A[..., :3][b] * (1 - a[b]) + D[b] * a[b]).astype(np.uint8)


def car(c, x, y, s, col="#d8573a"):
    """Машинка сбоку: x — центр, y — под колёсами, s — длина."""
    q = lambda P: blob([(x + a * s, y - b * s) for a, b in P])
    c.drawPath(q([(-.50, .13), (-.50, .27), (-.34, .32), (-.22, .50), (.14, .50), (.28, .33), (.48, .28), (.51, .14), (.3, .10), (-.3, .10)]), ink("#000", shader=lin((x, y - .5 * s), (x, y - .1 * s), [mul(col, 1.25), col, mul(col, .6)])))
    c.drawPath(q([(-.26, .33), (-.17, .45), (-.04, .45), (-.04, .33)]), ink("#cfe8f5"))
    c.drawPath(q([(.00, .33), (.00, .45), (.12, .45), (.21, .33)]), ink("#cfe8f5"))
    for d in (-.28, .28):
        c.drawCircle(x + d * s, y - .10 * s, .105 * s, ink("#20262b"))
        c.drawCircle(x + d * s, y - .10 * s, .05 * s, ink("#b9c3c9"))
    c.drawCircle(x + .47 * s, y - .235 * s, .028 * s, ink("#ffe9a8"))


# ---------- 6. Слои крыши ----------
@F2.shot(pre=.5, post=.85, tr=.6, how="mist", y=1560, hot=("вплотную", "воду", "холод"), grade=dict(vig=.3, sat=1.10, bloom=.35))
def layers(E):
    Y = 1080
    R_ = 92
    k = 520
    L = Light(((.98, .98, .95), (.70, .66, .64)), sun=(-.6, -.8, (1, .92, .75), .2), rim=[(4, 5, (1, .97, .85), .4, 2)])
    w = Woods(DAY, 760, 120, k=.8, mist_=.8)
    t_b, t_v, t_be, t_vo, t_ze, t_ho = E.w("бревна"), E.w("вплотную"), E.w("береста"), E.w("воду"), E.w("земля"), E.w("холод")
    n = 7
    xs = [540 + (i - 3) * (R_ * 2 + 3) for i in range(n)]
    lg = [bake(lambda c, i=i: log_end(c, xs[i], Y, R_, i + 3), L) for i in range(n)]
    yb = Y - R_ - 26

    def brc(c):
        r = random.Random(2)
        x = -MX
        while x < W + MX:
            w_ = r.uniform(300, 420)
            q = [(x, yb - 6), (x + w_, yb - 26), (x + w_, yb + 4), (x, yb + 24)]
            c.drawPath(poly([(u, v + 6) for u, v in q]), ink("#1d120c", .4, blur=6))
            c.drawPath(poly(q), ink("#000", shader=lin((0, yb - 26), (0, yb + 24), ["#fffaf0", "#ece0ca", "#c4b394"])))
            for _ in range(12):
                u, v = r.uniform(x + 10, x + w_ - 40), r.uniform(-8, 12)
                c.drawLine(u, yb - 2 + v - (u - x) * .06, u + r.uniform(14, 44), yb - 4 + v - (u - x) * .06, ink("#4a3a30", .85, r.uniform(2, 5)))
            x += w_ - 56
    birch = bake(brc, L)
    ys = yb - 14
    gt = ground_f(ys - 300, 12, 5, 1.4)

    def sl(c):
        soil(c, gt, ys + 6, 21, ("#7a5a3c", "#5f452f", "#4a3525"), stones=16, roots=22, strata=3)
        grass(c, gt, -MX, W + MX, 620, 78, ["#4d7a35", "#76a344", "#b4cf62"], 8, w=7)
    sol = bake(sl, L, box=(-MX, ys - 460, W + MX, ys + 20))

    def rm(c):
        c.drawRect(skia.Rect.MakeLTRB(-MX, Y, W + MX, H + MY), ink("#2a1a11"))
        for i in range(7):
            plank(c, [(-MX, Y + 70 + i * 150), (W + MX, Y + 70 + i * 150), (W + MX, Y + 216 + i * 150), (-MX, Y + 216 + i * 150)], "#9a6a42", 80 + i, knot=.6)
        c.drawRect(skia.Rect.MakeLTRB(-MX, Y, W + MX, Y + 190), ink("#150b06", .62, blur=40))
    room = bake(rm, Light(((.42, .34, .32), (.42, .34, .32))), lamps=[(250, 1600, 620, (1, .68, .36), 1.0)])
    Li = Light(((.50, .42, .40), (.50, .42, .40)), lamps=[(250, 1600, 640, (1, .68, .36), 1.0)], rim=[(-4, 4, (1, .8, .5), .5, 2)])
    T_ = [t_b - .30 + i * .17 for i in range(n)]
    gap = lambda t: 26 * (1 - seg(t, t_v - .05, t_v + .25, lambda x: back(x, 1.8)))
    hx, hy = 690, 1960

    def fn(t):
        a = pose("focus", hl=(-.10, 1.40), hr=(.18, 1.42), chest=(.0, 1.04), head=(-.01, 1.25), tilt=12, ly=1, el=1, er=-1)
        b = pose("smile", hl=(-.12, .80), hr=(.22, .92), chest=(.0, 1.03), head=(.0, 1.255), tilt=10, ly=1)
        g = pose("grin", hl=(-.12, .80), hr=(.26, 1.06 + .01 * math.sin(t * 6)), chest=(.0, 1.03), head=(.01, 1.255), tilt=6, ly=.8)
        p = keys(t, (t_v + .3, a), (t_be, b), (t_ho, b), (t_ho + .3, g, back), (99, g))
        push = .02 * math.exp(-max(0, t - t_v) * 5) * math.sin(max(0, t - t_v) * 26) * (t > t_v)
        p = dict(p, x=hx, y=hy, pack=False)
        p["chest"] = (p["chest"][0], p["chest"][1] + push)
        return alive(p, t, 6)
    for i in range(n):
        E.sfx("wood_clack", T_[i] + .17, -12, pan=(xs[i] - 540) / 800, rate=.8 + .04 * i)
    E.sfx("wood_thud", t_v + .12, -8)
    E.sfx("whoosh_l", t_be - .25, -14)
    E.sfx("drops", t_vo - .5, -9, dur=1.8, fade=(.2, .5))
    E.sfx("dig", t_ze - .12, -8)
    E.sfx("step_gravel", t_ze + .1, -14)
    E.sfx("shine", t_ho + .2, -20)
    E.sfx("amb_fire", 0, -22, dur=E.d + 1, fade=(.4, .6))

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (0, 30, 1.06, -3.2), (0, -20, 1.0, -3.8), seed=6))
        w.back(S, t)
        fl = flick(t, k=.06)
        S.put(room, 1, lamp=fl)
        man(S, t, fn, k, Li.but(lamps=[(250, 1600, 640, (1, .68, .36), 1.0 * fl)]), sh=0, pad=(.6, 1.62, .6, .05))
        g = gap(t)
        for i in range(n):
            if t > T_[i]:
                u = spring(t - T_[i], 2.4, .55)
                S.put(lg[i], 1, min(1, (t - T_[i]) / .08), dx=(i - 3) * g, dy=-900 * (1 - u), rot=-60 * (1 - u) + (i - 3) * (g / 26 - 1) * 8)
                puff(S, t, xs[i] + (i - 3) * g, Y - R_, T_[i] + .19, 6, i, 1.)
        u = seg(t, t_be - .2, t_be + .55, eio)
        if u > 0:
            xe = lerp(-120, W + 200, u)
            if u < 1:
                clip_put(S, birch, [(-MX, yb - 90), (xe, yb - 90), (xe, yb + 80), (-MX, yb + 80)])

                def roll(c):
                    r = 58 * (1 - .55 * u)
                    c.save()
                    c.translate(xe, yb - r * .7)
                    c.rotate(t * 520)
                    c.drawCircle(0, 0, r, ink("#fbf3e2"))
                    for j in range(5):
                        c.drawCircle(0, 0, r * (1 - j * .19), ink("#8a7252", .9, 4))
                    c.restore()
                S.dyn(roll, L, (xe - 80, yb - 140, xe + 80, yb + 50))
            else:
                S.put(birch, 1)
        # капли соскальзывают по бересте
        wt = pulse(t, t_be + .4, t_be + .7, t_ze - .1, t_ze + .15)
        if wt > 0:
            def dr(c):
                r = random.Random(3)
                for i in range(22):
                    x0, ph, T = r.uniform(120, 1160), r.random(), r.uniform(.9, 1.4)
                    v = ((t + ph * T) % T) / T
                    if v < .42:
                        q = v / .42
                        y = lerp(yb - 520, yb - 20, q * q)
                        c.drawLine(x0, y - 34, x0, y, ink("#8fd4ff", .85 * wt, 5))
                    else:
                        q = (v - .42) / .58
                        x = x0 - 330 * q * q - 40 * q
                        c.drawOval(skia.Rect.MakeLTRB(x - 14, yb - 24 + (x0 - x) * .062, x + 14, yb - 8 + (x0 - x) * .062), ink("#8fd4ff", .9 * wt * (1 - q)))
                        if q < .35:
                            for j in range(3):
                                a = -2.4 + j * .8
                                c.drawCircle(x0 + math.cos(a) * 90 * q, yb - 18 + math.sin(a) * 90 * q + 160 * q * q, 4, ink("#cfeaff", .9 * wt * (1 - q / .35)))
            S.vec(dr)
        if t > t_ze - .25:
            u = spring(t - t_ze + .25, 1.9, .62)
            S.put(sol, 1, min(1, (t - t_ze + .25) / .1), dy=-620 * (1 - u), sway=None)
            puff(S, t, 200, ys, t_ze + .02, 14, 3, 2.2)
            puff(S, t, 640, ys, t_ze + .02, 14, 5, 2.2)
            puff(S, t, 980, ys, t_ze + .02, 14, 7, 2.2)
        cd = seg(t, t_ze + .25, t_ho + .1)
        if cd > 0:
            def cold(c):
                for i in range(5):
                    x = 130 + i * 205
                    b = .5 + .5 * math.sin(t * 3.2 + i)
                    y1 = ys - 214 - 16 * b
                    arrow(c, [(x, ys - 640), (x + 8, ys - 420), (x, y1)], seg(cd, i * .08, .5 + i * .08), 11, "#8fd4ff")
                    if cd > .6:
                        for j in range(4):
                            a = -2.75 + j * .75
                            q = (t * 1.3 + i * .21) % 1
                            c.drawLine(x + math.cos(a) * (18 + 40 * q), y1 + 24 + math.sin(a) * (10 + 24 * q), x + math.cos(a) * (34 + 58 * q), y1 + 24 + math.sin(a) * (18 + 34 * q), ink("#cfeaff", .8 * (1 - q), 4))
            S.vec(cold)
        snow_(S, t, int(90 * cd), 4, (90, 220), (2, 6), -60) if cd > 0 and False else None
        S.glow(250, 1600, 760, "#ff9a40", .24 * fl, 2)
        motes(S, t, 26, 5, (1, .8, .5), a=.5, box=(0, 1200, W, H))
    return draw_


# ---------- 7. Труба и воздух ----------
@F2.shot(pre=.6, post=.9, tr=.8, how="snow", y=925, hot=("выше", "дышать"), grade=dict(vig=.42, sat=1.08, bloom=.5))
def air(E):
    Lo = Light(((.62, .62, .82), (.42, .42, .56)), sun=(-.7, -.6, (1, .72, .55), .30), rim=[(4, 5, (1, .8, .7), .45, 2)])
    d, cam, _ = dug_set(262, 540, 930, Lo=Lo, snow=.17, amb=(.40, .33, .32))
    k = cam.k
    w = Woods(dict(DUSK, snow=True), cam(0, .5)[1], 33, k=1., mist_=.6, firn=(8, 6))
    t_tr, t_vy, t_ne, t_sh, t_pe, t_dy = E.w("трубу"), E.w("выше"), E.w("не"), E.w("щели"), E.w("печке"), E.w("дышать")
    gx, gy = cam(-1.60, FL + .10)
    plug = lambda t: seg(t, t_sh - .15, t_sh + .15) * (1 - seg(t, t_pe + .05, t_pe + .35))
    fire = lambda t: 1 - .72 * seg(t, t_sh + .05, t_sh + .6) * (1 - seg(t, t_pe + .2, t_pe + .8))

    def fn(t):
        x = cam(-1.30, 0)[0]
        st = pose("calm", hl=(-.06, .66), hr=(.18, .70), ly=.4)
        bend = pose("focus", hip=(-.10, .44), chest=(.12, .74), head=(.24, .88), hl=(.36, .26), hr=(.40, .20), fl=(-.16, 0), fr=(.10, 0), tilt=-18)
        look_ = pose("wow", hip=(-.06, .50), chest=(.04, .86), head=(.08, 1.08), hl=(.26, .36), hr=(.30, .34), fl=(-.16, 0), fr=(.10, 0), tilt=8, lx=-1, eye=1.2, op=.3)
        ok = pose("grin", hl=(.02, .74), hr=(.24, .92), chest=(.0, 1.03), head=(.01, 1.255), tilt=5)
        p = keys(t, (t_ne - .1, st), (t_ne + .35, bend), (t_sh + .35, bend), (t_pe - .1, look_), (t_pe + .15, bend), (t_pe + .55, ok), (99, ok))
        return alive(dict(p, x=x + 14, y=cam(0, FL)[1], f=-1, pack=False), t, 4)
    E.sfx("amb_wind", 0, -15, dur=E.d + 1, fade=(.5, .8))
    E.sfx("amb_fire", 0, -16, dur=E.d + 1, fade=(.5, .8))
    E.sfx("wood_clack", t_tr + .2, -10, pan=-.4, rate=1.4)
    E.sfx("nail_ping", t_vy + .05, -12, pan=-.4)
    E.sfx("leaves_rustle", t_sh - .1, -13, pan=-.5)
    E.sfx("owl_hoot", t_sh + .55, -14, pan=.2)
    E.sfx("whoosh_l", t_pe + .2, -14)

    def rag(c, x, y):
        c.drawPath(blob([(x - 34, y + 26), (x - 40, y - 4), (x - 10, y - 26), (x + 26, y - 20), (x + 38, y + 10), (x + 20, y + 30)]), ink("#000", shader=lin((x, y - 26), (x, y + 30), ["#d8b46a", "#8a6a3a"])))
        for i in range(9):
            c.drawLine(x - 30 + i * 7, y + 22, x - 36 + i * 9, y - 24, ink("#f0d79a", .8, 2.4))

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (-20, -30, .98, 0), (-46, 16, 1.10, 0), seed=9))
        w.back(S, t)
        S.glow(150, 420, 900, "#ff9a6a", .35, 1.8, .1)
        fr = fire(t)
        fl = flick(t, k=.07) * (.75 + .25 * fr)

        def ppl(c):
            p = {**P0, **fn(t)}
            draw(c, t, fn, k)
            if t_ne + .1 < t < t_pe + .6:
                q = hand(p, k)
                pl = plug(t)
                x, y = q[0] * (1 - pl) + (gx + 14) * pl, (q[1] + 10) * (1 - pl) + (gy - 6) * pl
                rag(c, x, y)
            sl = seg(t, t_sh + .4, t_sh + .7) * (1 - seg(t, t_pe + .5, t_pe + .8))
            owl(c, *cam(.42, FL + .47), .42 * k, look=(-1, .2), lid=max(.2 + .2 * sl, owl_blink(t)), turn=.8 * math.sin(t * 7) * sl, f=1, wear=scarf_owl())
        rise = seg(t, t_tr, t_vy + .3)
        d.draw(S, t, fl, ppl, py=lerp(.62, 1.42, seg(t, t_vy - .15, t_vy + .2, lambda x: back(x, 1.6))), snow_dy=-.40 * k * rise, Lp=Lo, fire=fr)
        # под поднятым снегом — ещё снег
        px, py = cam(STX, 1.56)
        if t > t_vy:
            smoke(S, t, px, py - 6, 10, 3, 420, 46, (.92, .90, .94), .34 * seg(t, t_vy, t_vy + .6) * (.3 + .7 * fr), (12, 84), 90)
        if fr < .9:                                    # дымит в комнату
            smoke(S, t, *cam(STX + .1, FL + .62), 10, 5, 260, 60, (.62, .60, .62), .42 * (1 - fr), (16, 90), 120, rate=.35)
        u = seg(t, t_pe + .3, t_pe + 1.0, eo)
        if u > 0:
            def ar(c):
                arrow(c, [cam(-2.02, FL + .16), cam(-1.6, FL + .12), cam(-1.40, FL + .20), cam(STX - .22, FL + .34)], u, 10, "#8fd4ff")
                arrow(c, [cam(STX, FL + .80), cam(STX + .012, -.6), cam(STX, 1.05)], seg(t, t_pe + .7, t_pe + 1.4, eo), 10, "#ffb04a")
                for i in range(6):
                    v = (t * .7 + i / 6) % 1
                    P = np.array(cr([cam(-2.05, FL + .24), cam(-1.6, FL + .18), cam(-1.40, FL + .24), cam(STX - .2, FL + .36)], 8))
                    q = P[int(v * (len(P) - 1))]
                    c.drawCircle(float(q[0]), float(q[1]) - 14, 6, ink("#dff2ff", .8 * math.sin(math.pi * v) * u))
            S.vec(ar)
        snow_(S, t, 170, 3, (70, 210), (1.4, 5), -70, sway=30)
    return draw_


# ---------- 8. Лось ----------
@F2.shot(pre=.6, post=1.1, tr=.8, how="mix", y=985, hot=("лось", "потолок"), grade=dict(vig=.5, sat=1.06, bloom=.55))
def elk(E):
    d, cam, Lo = dug_set(262, 540, 1130)
    k = cam.k
    w = winter(cam(0, .55)[1], 31, 90)
    t_k, t_l, t_on, t_p = E.w("крыше"), E.w("лось"), E.w("он"), E.w("потолок")
    s = 1.72 * k
    v_ = .93 * .28 / .28
    X0, X1 = 1330, 520
    u_ = lambda t: seg(t, -.4, t_on + .55, lambda x: 1 - (1 - x) ** 1.35)
    mx = lambda t: lerp(X0, X1, u_(t))
    ph = lambda t: (X0 - mx(t)) / (s * .28 * 2 / .6)
    E.sfx("amb_howl", 0, -20, dur=E.d + 1, fade=(.6, .8))
    E.sfx("amb_fire", 0, -16, dur=E.d + 1, fade=(.6, .8))
    hits = []
    last = 0
    for x in np.arange(0, E.d, .01):
        n = math.floor(ph(x) * 4 + .2)
        if n > last:
            hits.append(float(x))
        last = max(last, n)
    for i, x in enumerate(hits):
        E.sfx("thump", x, -7 - (i % 2) * 2, pan=(mx(x) - 540) / 700)
        E.sfx("step_snow", x, -14, pan=(mx(x) - 540) / 700)
    E.sfx("boar_grunt", t_on + .75, -15, rate=.72)

    def ppl(c):
        t = E.t
        kn = sum(math.exp(-(t - h) * 9) * math.sin((t - h) * 50) for h in hits if t > h) * .010
        ex = clamp((mx(t) - 540) / 500, -1, 1)
        lying(c, t, k, *cam(.13, FL + .47), mood="wow", eye=1.15, lx=clamp(ex, -.6, .6), ly=.4, op=.12 if t < t_p + .2 else 0, smile=.1 if t < t_p + .2 else .7, hl=(.10, .86), hr=(.12, .90))
        owl(c, *cam(1.12, -.965), .34 * k, look=(-.2 + .6 * ex, 1), lid=max(.18, owl_blink(t)), sq=1 + kn * 3, wear=scarf_owl())

    def draw_(S, t):
        E.t = t
        sh = sum(math.exp(-(t - h) * 8) * math.sin((t - h) * 42) for h in hits if t > h) * 3.4
        S.begin(t, cam_move(t, E.d, (0, 120, 1.0, 0), (0, 160, 1.05, 0), seed=11))
        S.cam.y += sh
        w.back(S, t)
        moon(S, 240, 260, 66)
        fl = flick(t, k=.06) * .8
        Lm = Light(((.42, .52, .68), (.26, .32, .42)), sun=(-.6, -.7, (.62, .8, 1), .35), rim=[(4, 5, (.72, .88, 1), .9, 3)])
        d.draw(S, t, fl, ppl, py=.95, Lp=Lo, fire=.55)
        x = mx(t)
        gy = cam(0, surf((x - 540) / k) + .13)[1]
        nd = -.55 * seg(t, t_on + .5, t_on + 1.1) * (1 - seg(t, t_p + .5, t_p + 1.1))
        S.dyn(lambda c: moose(c, x, gy + 6, s, -1, ph(t), nod=nd, look=1, bl=blink(t, 5) < .4, snow=1), Lm, (x - 1.15 * s, gy - 1.55 * s, x + .8 * s, gy + 40))
        P = []
        for h in hits:                                 # с потолка сыплется
            v = t - h
            if 0 < v < 1.3:
                r = random.Random(int(h * 100))
                hx = mx(h)
                for _ in range(12):
                    xx = clamp(hx + r.uniform(-150, 150), cam(XL, 0)[0] + 10, cam(XR, 0)[0] - 10)
                    y = cam(0, CE - .02)[1] + 420 * v * v * r.uniform(.6, 1.2)
                    if y < cam(0, FL)[1]:
                        P.append((xx + 10 * math.sin(v * 6 + _), y, r.uniform(1.5, 4.5), .80, .62, .42, .8 * (1 - v / 1.3)))
        if P:
            S.dots(P)
        snow_(S, t, 130, 3, (60, 170), (1.4, 4.5), -40, sway=30)
        motes(S, t, 24, 5, (1, .8, .5), a=.4, box=(130, 1260, 950, 1740))
    return draw_


# ---------- 9. Спи ----------
@F2.shot(pre=.8, post=2.8, tr=1.0, how="mix", y=1520, hot=("спи", "зима"), grade=dict(vig=.5, sat=1.08, bloom=.42, bth=.7))
def sleep(E):
    d, cam, Lo = dug_set(262, 540, 1130)
    k = cam.k
    w = winter(cam(0, .55)[1], 31, 90)
    t_n, t_u, t_sp = E.w("наверху"), E.w("тебя"), E.w("спи")
    E.sfx("amb_fire", 0, -7, dur=E.d + 1, fade=(.8, 2.0))
    E.sfx("amb_howl", t_n - .5, -24, dur=E.d - t_n + 1.5, fade=(1.0, 2.0))
    E.sfx("amb_boil", 0, -26, dur=t_n, fade=(.8, 1.))
    E.sfx("yawn", t_u - .4, -20)
    dim_ = lambda t: 1 - .50 * seg(t, t_sp - .3, t_sp + 1.6)

    def ppl(c):
        t = E.t
        sl = seg(t, t_sp - .5, t_sp - .1)
        yw = pulse(t, t_u - .5, t_u - .1, t_u + .5, t_u + .9)
        lying(c, t, k, *cam(.13, FL + .47), mood="smile", eye=lerp(.62 * blink(t, 3), 0, max(sl, yw)), op=.9 * yw, smile=.6 * (1 - yw), hl=(.10, .86), hr=(.12, .90), br=1 + .6 * sl)
        owl(c, *cam(1.12, -.965), .34 * k, sleep=lerp(.5, 1, seg(t, .5, 2)), lid=.5, sq=1 + .02 * math.sin(t * 1.5), tilt=4 * math.sin(t * .7), wear=scarf_owl())

    def draw_(S, t):
        E.t = t
        u = seg(t, t_n - .6, t_n + 1.4, eio) * (1 - seg(t, t_u - .5, t_u + 1.6, eio))
        z = lerp(1.44, 1.02, u) + .05 * seg(t, t_u + 1, E.d)
        S.begin(t, Cam2(lerp(-70, 0, u) + 26 * seg(t, 0, t_n) + 46 * seg(t, t_u + .4, E.d), lerp(560, 310, u) + 5 * wob(t, 3, .1), z))
        w.back(S, t)
        moon(S, 240, 260, 66)
        fl = flick(t, k=.08) * dim_(t)
        d.draw(S, t, fl, ppl, Lp=Lo, fire=.95 * (.6 + .4 * dim_(t)))
        smoke(S, t, *cam(STX, 1.08), 9, 3, 380, 40, (.80, .86, .94), .30, (10, 70), -80)
        X, Y = cam(STX - .13, FL + .90)                # пар из чайника
        S.dots([(X - 20 - 26 * v + 8 * math.sin(v * 7 + i), Y - 80 * v, 5 + 14 * v, 1, .95, .88, .20 * math.sin(math.pi * v)) for i in range(10) for v in [(t * .5 + i / 10) % 1]], add=True)
        embers(S, t, *cam(STX, FL + .5), 8, 5, 150, 60, k=.6 * fl)
        S.vec(lambda c: zzz(c, t, *cam(.10, FL + .86), t_sp + .5, .8))
        if u > .02:
            snow_(S, t, 130, 3, (60, 170), (1.4, 4.5), -40, sway=30) if u > .5 else None
        motes(S, t, 30, 5, (1, .8, .5), a=.5 * dim_(t), box=(130, 1260, 950, 1740))
        end_fade(S, E, t)
    return draw_


if __name__ == "__main__":
    main(F2)
