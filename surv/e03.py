"""Серия 3 «Снежный дом»."""
from beast import *
from lib import *

F3 = mk(3, "snezhny-dom", "Снежный дом", music=dict(key=2, bpm=78, seed=3, form="ACBA", lead="celesta", arp="orchestral_harp"), cover=(8, 4.7, ["СНЕЖНЫЙ ДОМ"], 420, dict(sub=-125, cam=(0, -120, .95))))
R1, R2 = 1.5, 1.7
PIT = [(-2.75, .04), (-2.35, -.18), (-1.98, -.66), (-.66, -.66), (-.55, -.60), (-.53, .001), (-1.5, .001), (-1.5, .03), (-1.72, .03), (-1.72, .001), (-1.95, .04)]


class Igloo:
    """Иглу в разрезе. Пол — y=0, приямок у входа слева ниже пола."""

    def __init__(s, cam, Lo, Li, lamps, king=True, hole=False, rows=7):
        s.cam, s.k, s.Li, s.lamps = cam, cam.k, Li, lamps
        k, (cx, cy) = cam.k, cam(0, 0)
        s.inner = skia.Path()
        s.inner.addArc(skia.Rect.MakeLTRB(cx - R1 * k, cy - R1 * k, cx + R1 * k, cy + R1 * k), 180, 180)
        s.inner.close()
        pit = poly([cam(-2.75, .06), cam(-2.35, -.18), cam(-1.98, -.66), cam(-.66, -.66), cam(-.55, -.60), cam(-.53, .002), cam(-1.42, .002), cam(-1.42, -.13), cam(-1.80, -.13), cam(-1.80, .06)])
        s.pit = pit

        def back(c):
            c.save()
            c.clipPath(s.inner, skia.ClipOp.kIntersect, True)
            dome_blocks(c, cx, cy, R1 * k, rows, 13, ("#dce9f8", "#a9c4e2", "#6f8fb8"), 4, inside=True)
            c.drawPaint(ink("#000", shader=radg((cx + .1 * k, cy - .3 * k), 1.6 * k, ["#1a2c4a"] * 3, [0, .55, 1], [0, .05, .55])))
            c.restore()
            c.drawPath(pit, ink("#000", shader=lin(cam(0, 0), cam(0, -.66), ["#5f82ae", "#35527c"])))
        s.back = bake(back, Li, lamps=lamps)

        def gr(c):
            f = lambda x: cy + 3 * math.sin(x * .02)
            snowcut(c, f, H + MY + 300, 7, clip=pit, strata=9)
            c.drawPath(poly([cam(-1.80, .02), cam(-1.42, .02), cam(-1.42, -.13), cam(-1.80, -.13)]), ink("#d5e5f6"))
            # лежанка: шкуры
            c.drawPath(blob([cam(-.44, .0), cam(-.42, .055), cam(.4, .075), cam(1.24, .06), cam(1.32, .0), cam(.4, -.01)]), ink("#000", shader=lin(cam(0, .08), cam(0, -.01), ["#a8764a", "#5f3e26"])))
            r = random.Random(4)
            for _ in range(120):
                x = r.uniform(-.44, 1.30)
                c.drawLine(*cam(x, .05 + r.uniform(-.03, .015)), *cam(x + r.uniform(-.03, .03), .075 + r.uniform(0, .035)), ink(r.choice(["#c99a6a", "#7d5535", "#e2c39a"]), .9, 2.6))
            # полочка под свечу
            c.drawPath(poly([cam(1.02, .40), cam(1.47, .40), cam(1.44, .33), cam(1.10, .33)]), ink("#000", shader=lin(cam(0, .40), cam(0, .33), ["#ffffff", "#a9c4e2"])))
        s.gr = bake(gr, Lo.but(rim=[]), lamps=[(*q[:4], q[4] * .45) for q in lamps], box=(-MX, cy - .6 * k, W + MX, H + MY + 200))
        n = 19
        A = np.linspace(0, math.pi, n + 1)
        mid = n // 2
        w = math.pi / n

        def seg_(c, a0, a1, i):
            e = .006
            q = [cam(R1 * math.cos(a), R1 * math.sin(a)) for a in np.linspace(a0 + e, a1 - e, 5)] + [cam(R2 * math.cos(a), R2 * math.sin(a)) for a in np.linspace(a1 - e * .9, a0 + e * .9, 5)]
            m = (a0 + a1) / 2
            c.drawPath(poly(q), ink("#000", shader=lin(cam(R2 * math.cos(m), R2 * math.sin(m)), cam(R1 * math.cos(m), R1 * math.sin(m)), ["#ffffff", "#e3eefa", "#b7cfe8"])))
            r = random.Random(i)
            for _ in range(16):
                a, u = r.uniform(a0, a1), r.uniform(R1 + .02, R2 - .02)
                c.drawCircle(*cam(u * math.cos(a), u * math.sin(a)), r.uniform(1, 2.6), ink(r.choice(["#ffffff", "#8fb0d2"]), .8))
            c.drawPath(poly(q), ink("#4f76a4", .85, 2.6))

        def ring(c):
            for i in range(n):
                if i != mid or (king and not hole):
                    seg_(c, A[i], A[i + 1], i)
        s.ring = bake(ring, Lo, lamps=[(*q[:4], q[4] * .30) for q in lamps])
        s.king = bake(lambda c: seg_(c, A[mid], A[mid + 1], mid), Lo, lamps=[(*q[:4], q[4] * .30) for q in lamps])
        s.kw = w

    def lamp(s, fl=1.):
        return s.Li.but(lamps=[(*q[:4], q[4] * fl) for q in s.lamps], rim=[(-4, 5, (1, .8, .5), .45, 2)])

    def draw(s, S, t, fl=1., people=None, cnd=1., over_ring=None, king=None):
        cam, k = s.cam, s.k
        S.put(s.back, 1, lamp=fl)
        S.put(s.gr, 1, lamp=fl)
        L = s.lamp(fl)
        x, y = cam(1.20, .40)
        S.dyn(lambda c: candle(c, x, y, .20 * k, t, cnd), None, (x - 60, y - .5 * k, x + 60, y + 10))
        S.glow(x, y - .18 * k, 1.35 * k, "#ff9a40", .30 * fl, 2)
        S.glow(x, y - .18 * k, .22 * k, "#ffe0a0", .42 * fl, 1.6)
        if people:
            S.dyn(people, L, (cam(-2.6, 0)[0], cam(0, R1 + .06)[1], cam(1.5, 0)[0], cam(0, -.72)[1]))
        S.put(s.ring, 1, lamp=fl)


def iset(k, ox, oy, king=True, hole=False, night=True, amb=(.27, .32, .45)):
    cam = Cam(0, 0, k, ox=ox, oy=oy)
    Lo = Light(((.36, .47, .66), (.19, .27, .41)), sun=(-.6, -.7, (.45, .85, .85), .24), rim=[(4, 5, (.6, 1, .92), .55, 2)]) if night else Light(((.78, .84, .98), (.56, .64, .80)), sun=(-.7, -.6, (1, .80, .66), .26), rim=[(4, 5, (1, .85, .72), .45, 2)])
    Li = Light((amb, amb))
    lamps = [(*cam(1.20, .58), 1.45 * k, (1, .62, .30), .92), (*cam(.3, .5), 1.6 * k, (1, .66, .36), .34)]
    return Igloo(cam, Lo, Li, lamps, king, hole), cam, Lo


DUSKSKY = (["#23305c", "#5b5f92", "#c08a9a", "#f2b98c"], [0, .34, .72, 1])
DUSKR = (("#6a6f9a", "#a08fae"), ("#7d86b0", "#b7a8c4"), ("#93a0c8", "#cfc2d6"))


# ---------- 1. Палатку унесло ----------
@F3.shot(pre=.5, post=.95, y=1545, hot=("сорок", "снег"), gaps=[(6, .35)], grade=dict(vig=.45, sat=1.04, bloom=.45))
def hook(E):
    G = 1270
    A = Arctic(G, 5, (["#101c36", "#24456a", "#4d7c9c", "#a4c4d4"], [0, .4, .75, 1]), aur=False, stars=0)
    L = Light(((.88, .90, .98), (.62, .68, .80)), sun=(-.7, -.5, (1, .97, .92), .2), rim=[(5, 3, (.9, .97, 1), .5, 2)])
    sn = Snow(G, L, 5, 30)
    k = 330
    t_s, t_p, t_u, t_v, t_t, t_sn = E.w("сорок"), E.w("палатку"), E.w("унесло"), E.w("ветром"), E.w("тебя"), E.w("снег")
    X = 285
    t0 = t_u - .15

    def tent(c, x, y, s, t, fl, rot=0., op=0.):
        c.save()
        c.translate(x, y)
        c.rotate(rot)
        P = []
        for i in range(25):
            a = math.pi * i / 24
            q = 1 + (.012 + .11 * fl ** 2) * math.sin(a * 7 + t * 15) * math.sin(a) + .10 * fl ** 1.5 * math.sin(a * 3 - t * 11)
            P.append((-math.cos(a) * s * .60 * q + fl * s * .10 * math.sin(a), -math.sin(a) ** .8 * s * .62 * q))
        c.drawPath(poly(P), ink("#000", shader=lin((-s * .5, -s * .6), (s * .4, 0), ["#ffb04a", "#ef7a2e", "#a8431c"])))
        for i in (6, 12, 18):
            z = P[i]
            c.drawPath(poly(cr([(z[0] * .92, 0), (z[0] * 1.02, z[1] * .55), z], 6), False), ink("#8a3414", .8, s * .012))
        c.drawPath(poly(cr([(-s * .12, 0), (-s * .02, -s * .40), (s * .16, 0)], 6)), ink("#3a1a10"))
        c.drawPath(poly(cr([(-s * .12, 0), (-s * .20 - fl * s * .1 * math.sin(t * 17), -s * .20), (-s * .02, -s * .40)], 6)), ink("#ffcf7a"))
        c.drawPath(poly(P, False), ink("#7a2f12", .8, s * .014))
        c.restore()

    def tpos(t):
        u = max(0, t - t0)
        return X + 330 - 470 * u ** 1.25 * 1.2, G + 26 - 760 * u ** 1.15 + 60 * math.sin(u * 7), -46 * u - 26 * math.sin(u * 5), .25 + .75 * clamp(u * 3 + .2)

    def fn(t):
        shv = .008 * math.sin(t * 50)
        hold = pose("scared", hip=(.03, .57), chest=(.10, .96), head=(.15, 1.18), hr=(.46, 1.00), hl=(.42, .88), fl=(-.26, 0), fr=(.18, 0), tilt=4)
        pull = pose("scared", hip=(-.02, .60), chest=(-.03, 1.05), head=(.02, 1.27), hr=(.12, 1.50), hl=(-.04, 1.46), fl=(-.14, .16), fr=(.08, .20), tilt=16, ly=1, op=.8)
        fallp = pose("wow", hip=(-.04, .13), chest=(-.10, .55), head=(-.08, .79), hr=(.20, .19), hl=(-.26, .09), fl=(.40, .03), fr=(.44, .02), kl=1, kr=1, tilt=16, ly=1, lx=-.4)
        cold = pose("cold", hip=(-.02 + shv, .13), chest=(-.03 + shv, .55), head=(.01 + shv, .775), hr=(.20, .45), hl=(.10, .49), fl=(.40, .03), fr=(.44, .02), kl=1, kr=1, tilt=-6)
        scoop = pose("focus", hip=(-.02, .13), chest=(.04, .53), head=(.10, .74), hr=(.42, .05), hl=(.38, .07), fl=(.40, .03), fr=(.44, .02), kl=1, kr=1, tilt=-14, ly=-1)
        show = pose("smile", hip=(-.02, .13), chest=(-.02, .56), head=(.02, .79), hr=(.32, .55), hl=(.26, .53), fl=(.40, .03), fr=(.44, .02), kl=1, kr=1, tilt=-2, lx=.6, ly=-.2, brow=1)
        p = keys(t, (t_u - .25, hold), (t_u + .05, pull, eo), (t_u + .35, pull), (t_u + .75, fallp, ei), (t_v + .55, fallp), (t_t, cold), (t_t + .55, cold), (t_sn - .55, scoop), (t_sn - .30, scoop), (t_sn + .05, show, back), (99, show))
        y = G + 30 - 40 * pulse(t, t_u - .05, t_u + .2, t_u + .35, t_u + .75)
        return alive(dict(p, x=X - 60 * seg(t, t_u + .4, t_u + .8), y=y, pack=False), t, 3)
    E.sfx("amb_howl", 0, -4, dur=E.d + 1, fade=(.3, .8))
    E.sfx("rope_creak", .25, -12)
    E.sfx("rope_creak", t_p + .1, -10, rate=1.2)
    for i in range(3):
        E.sfx("pop", t_p + .15 + i * .16, -12, rate=.7, pan=.3)
    E.sfx("whoosh_l", t_u - .15, -5)
    E.sfx("snowblock", t_u + .72, -8)
    E.sfx("step_snow", t_sn - .5, -8)
    E.sfx("shine", t_sn + .1, -17)
    E.over = title_over("снежный дом", y=330)

    def draw_(S, t):
        cz = seg(t, t_t - .3, t_sn + .3, eio)
        S.begin(t, Cam2(lerp(-10, -200, cz) + 6 * wob(t, 1, .5), lerp(-20, 160, cz) + 5 * wob(t, 2, .4), lerp(1.0, 1.24, cz), .5 * wob(t, 3, .3)))
        A.back(S, t)
        blizzard(S, t, .5, -1300, 200, 8)
        sn.back(S, t)
        if t < t0 + 1.6:
            x, y, r, fl = tpos(t)
            S.dyn(lambda c: tent(c, x, y, 640, t, fl, r), L, (x - 560, y - 620, x + 560, y + 330))
            p = {**P0, **fn(t)}
            h = hand(p, k)
            if t < t_u + .38:
                a = math.radians(r)
                q = np.array([x - 370 * math.cos(a), y - 370 * math.sin(a) - 10])
                S.dyn(lambda c: rope(c, [tuple(h), tuple((h + q) / 2 + [0, 14 * math.sin(t * 30)]), tuple(q)], 11), L, (min(h[0], q[0]) - 60, min(h[1], q[1]) - 60, max(h[0], q[0]) + 60, max(h[1], q[1]) + 60))
        man(S, t, fn, k, L, "snow", wind=-1.0)
        if t > t_sn - .30:
            p = {**P0, **fn(t)}
            h = (hand(p, k) + hand(p, k, "hl")) / 2
            u = back(seg(t, t_sn - .2, t_sn + .1, lambda x: x), 1.5)
            S.glow(h[0] + 10, h[1] - 40, 250, "#dff2ff", .5 * u, 1.8)
            S.dyn(lambda c: snow_block(c, h[0] + 6, h[1] + 6, 104 * u, 64 * u), L.mul(1.15), (h[0] - 110, h[1] - 150, h[0] + 120, h[1] + 40))
        puff(S, t, X - 40, G + 26, t_u + .75, 22, 3, 2.2, (.94, .97, 1), .9)
        sn.front(S, t)
        blizzard(S, t, 1.15 - .5 * cz, -1500, 300, 3)
        a = seg(t, .55, .8) * (1 - seg(t, t_t - .3, t_t))
        if a > 0:
            def th(c):
                v = lerp(-8, -40, seg(t, t_s - .5, t_s + .35))
                thermo(c, 930, 850, 250, v, a=a)
                text(c, degrees(v), 920, 560, font(BB, 78), "#ffffff", a, sh=(0, 4, "#0b1d36", .9 * a, 10))
            S.vec(th)
    return draw_


# ---------- 2. Проверка снега ----------
@F3.shot(pre=.5, post=1.1, tr=.7, how="snow", y=1600, hot=("плотный", "след", "режь"), grade=dict(vig=.3, sat=1.08, bloom=.4))
def test(E):
    G = 1130
    A = Arctic(G, 9, DUSKSKY, DUSKR, aur=False, stars=0)
    L = Light(((.86, .88, 1.0), (.66, .72, .86)), sun=(-.7, -.6, (1, .82, .66), .28), rim=[(5, 4, (1, .86, .74), .5, 2)])
    k = 335
    B_ = 610                                            # граница рыхлого и плотного
    X1, X2 = 330, 1150
    f = lambda x: G + 6 * math.sin(x * .01)
    box = (-MX, G - 80, 1900, H + MY)

    def gr(c):
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(-MX, 0, B_ + 2, H + MY))
        snowcut(c, f, H + MY, 3, ("#ffffff", "#e2eefb", "#b9d0ea"), strata=2, dots=3.2)
        r = random.Random(3)
        for _ in range(260):
            x, y = r.uniform(-MX, B_), r.uniform(G + 20, H)
            c.drawCircle(x, y, r.uniform(6, 26), ink("#ffffff", r.uniform(.10, .32), blur=6))
        c.restore()
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(B_ - 2, 0, 2000, H + MY))
        snowcut(c, f, H + MY, 5, ("#eaf3fd", "#b5cde8", "#7fa2ca"), x1=1960, strata=13, dots=.8)
        c.restore()
        c.drawPath(poly(cr([(B_ - 10, G), (B_ + 24, G + 260), (B_ - 16, G + 520), (B_ + 10, H + MY)], 8), False), ink("#ffffff", .8, 16, blur=8))
    g = bake(gr, L.but(rim=[]), box=box)
    t_n, t_p, t_i, t_o, t_sl, t_r = E.w("наступи"), E.w("провалился"), E.w("ищи"), E.w("остался"), E.w("след"), E.w("режь")
    pan = lambda t: 620 * seg(t, t_i - .1, t_o + .1, eio)
    t_h = t_o + .05                                     # приземление на плотный

    def fn(t):
        w1 = walkto(t, -230, X1, -.3, t_n + .35, G + 4, k, mood="calm")
        up = dict(pose("focus", fr=(.16, .20), fl=(-.06, 0), hr=(.20, .84), hl=(-.18, .80), chest=(.0, 1.02), head=(.03, 1.25), tilt=-8, ly=-1), x=X1, y=G + 4)
        sk = dict(pose("wow", hr=(.40, .92), hl=(-.40, .92), chest=(.02, 1.02), head=(.02, 1.245), fr=(.06, 0), fl=(-.06, 0), tilt=4, el=1, er=1), x=X1 + 20, y=G + 4 + .66 * k)
        j = seg(t, t_i + .1, t_h, lambda x: x)
        jp = dict(pose("focus", hr=(.36, 1.2), hl=(-.2, 1.15), chest=(.06, 1.02), head=(.10, 1.24), fr=(.18, .12), fl=(-.12, .05), ar=-10), x=lerp(X1 + 20, X2, j), y=lerp(G + 4 + .66 * k, G + 4, min(1, j * 1.6)) - 300 * math.sin(math.pi * j))
        ld = dict(pose("focus", hip=(-.02, .50), chest=(.05, .88), head=(.10, 1.09), hr=(.24, .62), hl=(-.10, .66), fr=(.14, 0), fl=(-.12, 0), tilt=-8, ly=-1), x=X2, y=G + 4)
        ok = dict(pose("smile", hr=(.24, .62), hl=(-.14, .62), chest=(.03, 1.01), head=(.06, 1.235), fr=(.12, 0), fl=(-.12, 0), tilt=-10, ly=-1), x=X2, y=G + 4)
        s = .5 + .5 * math.sin((t - t_r) * 13)
        cut = dict(pose("focus", hip=(-.08, .42), chest=(.10, .72), head=(.20, .90), hr=(.40 + .10 * s, .20 + .04 * s), hl=(.34, .30), fr=(.10, 0), fl=(-.24, 0), tilt=-14, ly=-1), x=X2, y=G + 4)
        if t < t_i + .1:
            p = keys(t, (t_n + .3, w1), (t_n + .75, up), (t_p - .1, up), (t_p + .14, sk, ei), (99, sk))
        elif t < t_h:
            p = mixp(sk, jp, seg(t, t_i + .1, t_i + .3))
            p["x"], p["y"] = jp["x"], jp["y"]
        else:
            p = keys(t, (t_h, jp), (t_h + .14, ld, eo), (t_h + .5, ok), (t_r - .45, ok), (t_r - .05, cut), (99, cut))
        return alive(dict(p, pack=False), t, 4)
    steps(E, "step_snow", -230, X1, -.3, t_n + .35, k, gain=-9)
    E.sfx("amb_wind", 0, -13, dur=E.d + 1, fade=(.4, .7))
    E.sfx("snowblock", t_p + .02, -4)
    E.sfx("whoosh_s", t_i + .1, -14)
    E.sfx("step_snow", t_h, -4)
    E.sfx("thump", t_h, -14)
    for i in range(4):
        E.sfx("saw", t_r - .02 + i * .48, -12)
    E.sfx("snowblock", E.d - .45, -9)

    def over(c, t):
        chip(c, "ПРОВЕРЬ СНЕГ", t, .15, t_p - .2)
        x = pan(t)
        cross(c, X1 + 230 - x, 900, 50, t, t_p + .2) if t < t_o - .3 else None
        tag(c, "рыхлый", X1 + 230 - x, 790, t, t_p + .32, t_o - .3, size=54)
        if t > t_sl - .1:
            tick_(c, X2 - 250 - x, 900, 50, t, t_sl)
            tag(c, "плотный", X2 - 250 - x, 790, t, t_sl + .1, size=54)
    E.over = over

    def draw_(S, t):
        x = pan(t)
        S.begin(t, Cam2(x + 4 * wob(t, 1, .12), lerp(0, 24, seg(t, 0, E.d)) + 5 * wob(t, 2, .1) + 9 * math.exp(-max(0, t - t_h) * 8) * math.sin(max(0, t - t_h) * 40) * (t > t_h), 1.0 + .04 * seg(t, 0, E.d)))
        A.back(S, t)
        S.glow(860, 900, 900, "#ffc89a", .30, 1.8, .1)
        S.put(g, 1)
        dp = seg(t, t_p - .1, t_p + .14)
        if t > t_p - .1:                               # яма в рыхлом снегу
            def pt_(c):
                z = .66 * k * dp
                c.drawPath(blob([(X1 - 130, G - 6), (X1 - 104, G + z * .6), (X1 - 60, G + z + 14), (X1 + 70, G + z + 16), (X1 + 128, G + z * .6), (X1 + 158, G - 6)]), ink("#000", shader=lin((0, G), (0, G + z), ["#cfe0f3", "#93b2d6"])))
            S.vec(pt_)
        S_ = lambda q: S.dyn(q, L, (X2 - 300, G - 40, X2 + 420, G + 330))
        if t > t_h:                                    # след на плотном
            S.vec(lambda c: [c.drawOval(skia.Rect.MakeLTRB(X2 + a - 34, G - 1, X2 + a + 40, G + 12), ink("#6f93bd", .75, blur=1.5)) for a in (-44, 52)])
        man(S, t, fn, k, L, "snow", sh=.25 if t < t_p or t > t_h else 0, tools=lambda c, w, h, a, kk, z: saw(c, h, math.radians(38), kk * .9) if w == "r" and z == 0 and t > t_r - .3 else None)
        if t > t_p - .1 and t < t_h + 1:               # край ямы перед ногами
            def fr_(c):
                z = .66 * k * dp * (1 if t < t_i + .2 else 1)
                c.drawPath(blob([(X1 - 150, G + 6), (X1 - 60, G + 26 + 14 * dp), (X1 + 60, G + 30 + 14 * dp), (X1 + 180, G + 6), (X1 + 150, G + z + 70), (X1 - 120, G + z + 70)]), ink("#eff5fd", .90, blur=7))
            S.vec(fr_)
        puff(S, t, X1 + 10, G + 6, t_p + .02, 26, 3, 2.6, (1, 1, 1), .95)
        puff(S, t, X2, G + 6, t_h, 12, 5, 1.0, (1, 1, 1), .8)
        u = seg(t, E.d - .75, E.d - .2, eio)
        if t > t_r:
            bx, by = X2 + 215, G + 6
            S.vec(lambda c: c.drawPath(poly([(bx - 74, by), (bx - 74, by + 74), (bx + 104, by + 74), (bx + 104, by)], False), ink("#4f76a4", .9 * seg(t, t_r, t_r + .3), 4, dash=(12, 7))))
            if u > 0:
                S.vec(lambda c: c.drawRect(skia.Rect.MakeLTRB(bx - 74, by - 2, bx + 104, by + 74), ink("#7fa2ca", u)))
                S.dyn(lambda c: snow_block(c, bx + 10, by + 74 - 130 * u, 176, 74, -8 * u), L, (bx - 160, G - 260, bx + 220, G + 110))
            P = []
            for i in range(26):
                r = random.Random(i)
                v = ((t - t_r) * 1.6 + r.random()) % 1
                P.append((X2 + 150 + r.uniform(-20, 40) + 70 * v * r.uniform(-1, 1), G + 10 - 70 * v + 130 * v * v, r.uniform(1.5, 4.5), 1, 1, 1, .9 * (1 - v)))
            S.dots(P)
        snow_(S, t, 120, 3, (50, 150), (1.4, 4.5), -110, sway=30)
        motes(S, t, 30, 3, (1, .9, .8), a=.4)
    return draw_


# ---------- 3. Чертёж ----------
PL = dict(k=236, ox=520, oy=1010)


@F3.shot(pre=.75, post=.5, tr=.7, how="paper", y=1538, grade=dict(vig=.5, sat=1.05, bloom=.25, bth=.75))
def blueprint(E):
    cam = Cam(0, 0, PL["k"], ox=PL["ox"], oy=PL["oy"])
    k = cam.k
    t3, tk, tm, td = E.w("три"), E.w("кирпич"), E.w("метр"), E.w("двадцать")

    def arc(c, R_, a0, a1, w=3.2, a=.95):
        L_(c, [cam(R_ * math.cos(q), R_ * math.sin(q)) for q in np.linspace(a0, a1, 40)], w, a)

    def lines(c):
        L_(c, [cam(-2.05, 0), cam(-1.95, -.2), cam(-1.78, -.66), cam(-.6, -.66), cam(-.53, 0), cam(R1, 0)], 3.4)
        L_(c, [cam(R2, 0), cam(2.02, 0)], 3.4)
        arc(c, R2, math.pi, 0)
        arc(c, R1, math.pi, 0)
        for i in range(20):
            a = math.pi * (1 - i / 19)
            L_(c, [cam(R1 * math.cos(a), R1 * math.sin(a)), cam(R2 * math.cos(a), R2 * math.sin(a))], 2.2, .85)
        for j in range(1, 6):                          # ряды спирали внутри
            y = R1 * math.sin(j * math.pi / 12)
            x = R1 * math.cos(j * math.pi / 12) * .985
            L_(c, [cam(-x + 2 * x * v, y + .06 * (v - .5) - .10 * math.sin(math.pi * v)) for v in np.linspace(0, 1, 12)], 1.6, .5)
        L_(c, [cam(-.45, .0), cam(-.42, .09), cam(1.25, .09), cam(1.32, 0)], 2.4)
        L_(c, [cam(.22, R1 * .99), cam(.30, R2 * 1.02)], 2.6, 1, HOT)
        L_(c, [cam(.34, R1 * .975), cam(.43, R2)], 2.6, 1, HOT)

    def dims(c, t):
        pl = lambda t0: pulse(t, t0, t0 + .2, t0 + .9, t0 + 1.3)
        dim_t(c, cam(-R1, 0), cam(R1, 0), "3 м", seg(t, t3 - .1, t3 + .7, lambda x: x), off=214, col=HOT, size=56, ta=(0, 60), hot=pl(t3 + .1))
        stick(c, *cam(.62, .09), k, 1.2, u=seg(t, t3 + .5, t3 + .8))
        z = spring(t - tk + .1, 2.1, .55) if t > tk - .1 else 0
        if z > 0:
            c.save()
            c.translate(540, 460)
            c.scale(z, z)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-330, -150, 330, 160), 20, 20), ink("#0c2a52", .45, blur=10))
            w, h, e = 330, 118, 62
            P = [(-w / 2 - 20, h / 2), (w / 2 - 20, h / 2), (w / 2 - 20, -h / 2), (-w / 2 - 20, -h / 2)]
            L_(c, P, 3.6, 1, close=True)
            L_(c, [P[3], (P[3][0] + e, P[3][1] - e * .8), (P[2][0] + e, P[2][1] - e * .8), P[2]], 3.6)
            L_(c, [P[1], (P[1][0] + e, P[1][1] - e * .8), (P[2][0] + e, P[2][1] - e * .8)], 3.6)
            dim_t(c, P[0], P[1], "90 см", seg(t, tm - .15, tm + .5, lambda x: x), off=34, col=HOT, size=46, ta=(0, 50), hot=pl(tm))
            dim_t(c, P[1], (P[1][0] + e, P[1][1] - e * .8), "20 см", seg(t, td - .1, td + .5, lambda x: x), off=26, col=HOT, size=46, ta=(26, 22, "l"), hot=pl(td))
            dim_t(c, P[0], P[3], "40", seg(t, tm + .3, tm + .9, lambda x: x), off=-34, size=38, ta=(-20, 12, "r"))
            c.restore()
    return blueprint_scene(E, lines, dims, "СНЕЖНЫЙ ДОМ", "в разрезе", b=3.0)


# ---------- 4. Спираль ----------
def spiral_blocks(rows=7, n0=15):
    """[(θ0, θ1, φ низ в начале/конце, φ верх в начале/конце)] по спирали, первый виток — пандус."""
    d = math.radians(81) / rows
    B, turn = [], 0.
    while True:
        ph = d * max(0, turn - .5)
        w = 1 / max(3.2, n0 * math.cos(min(1.45, ph)))
        t1 = turn + w
        b0, b1 = d * max(0, turn - 1), d * max(0, t1 - 1)
        u0, u1 = d * turn, d * t1
        if b0 > math.radians(76):
            break
        B.append((turn * 2 * math.pi, t1 * 2 * math.pi, b0, b1, min(u0, math.radians(83)), min(u1, math.radians(83))))
        turn = t1
    return B


@F3.shot(pre=.9, post=1.2, tr=0, how="cut", y=1562, hot=("спирали", "внутрь"), gaps=[(6, .5)], grade=dict(vig=.5, sat=1.05, bloom=.4, bth=.75))
def spiral(E):
    pap, pap0 = paper_bake(5, ("#235a99", "#153f75", "#0b2647")), paper_bake()
    bp = F3.build(2)
    M = Maket()
    B = spiral_blocks()
    n = len(B)
    pt3 = lambda R_, th, ph: (R_ * math.cos(ph) * math.sin(th), -R_ * math.cos(ph) * math.cos(th), R_ * math.sin(ph))
    if not eng.DRY:
        r = random.Random(2)
        for i, (a0, a1, b0, b1, u0, u1) in enumerate(B):
            p = M.part(f"b{i}")
            g = .010
            a0, a1 = a0 + g, a1 - g
            col = mix("#f6faff", "#cfe0f2", r.random() * .8)
            am = (a0 + a1) / 2
            V = {(R_, s, z): pt3(R_, (a0, a1)[s], ((b0, b1), (u0, u1))[z][s]) for R_ in (R1, R2) for s in (0, 1) for z in (0, 1)}
            mid = {(R_, z): pt3(R_, am, ((b0 + b1) / 2, (u0 + u1) / 2)[z]) for R_ in (R1, R2) for z in (0, 1)}
            if u0 - b0 < .012 and u1 - b1 < .03:
                continue
            for s in (0, 1):                           # две половинки: дуга мягче
                x = lambda R_, z, q: V[(R_, s, z)] if q == s else mid[(R_, z)]
                q0, q1 = (0, .5) if s == 0 else (.5, 1)
                A = lambda R_, z: (V[(R_, 0, z)], mid[(R_, z)]) if s == 0 else (mid[(R_, z)], V[(R_, 1, z)])
                o, o2, i_, i2 = A(R2, 0), A(R2, 1), A(R1, 0), A(R1, 1)
                p.quad([o[0], o[1], o2[1], o2[0]], "snow", col, idn=i * 3 + 100)
                p.quad([i_[1], i_[0], i2[0], i2[1]], "snow", mul(col, .92), idn=i * 3 + 101)
                p.quad([o2[0], o2[1], i2[1], i2[0]], "snow", "#ffffff", idn=i * 3 + 102)
                p.quad([o[1], o[0], i_[0], i_[1]], "snow", mul(col, .8), idn=i * 3 + 102)
            for s, sg in ((0, 1), (1, -1)):
                q = [V[(R1, s, 0)], V[(R2, s, 0)], V[(R2, s, 1)], V[(R1, s, 1)]]
                p.quad(q if sg > 0 else q[::-1], "snow", mul(col, .95), idn=i * 3 + 102)
        gr = M.part("base")
        gr.surf(lambda u, v: ((2.75 * v + .001) * math.cos(-6.2832 * u), (2.75 * v + .001) * math.sin(-6.2832 * u), -.02 - .10 * v ** 6), 40, 5, "snow", "#dbe9f7")
        kb = M.part("king")
        P = [pt3(R1 * .99, th, math.radians(79)) for th in np.linspace(0, 6.2832, 9)[:-1]]
        Q = [pt3(R2 * 1.005, th, math.radians(78)) for th in np.linspace(0, 6.2832, 9)[:-1]]
        for j in range(8):
            h = (j + 1) % 8
            kb.quad([P[j], P[h], Q[h], Q[j]], "snow", "#dbe9f7", idn=9001)
            kb.tri([[Q[j], Q[h], (0, 0, R2 * 1.0)]], [[(0, 0, 1)] * 3], [[(0, 0), (.4, 0), (.2, .4)]], "snow", "#ffffff", 9002)
        M.seal()
    t_k, t_r, t_a, t_sp, t_ev, t_n, t_in = E.w("клади"), E.w("рядами"), E.w("а"), E.w("спирали"), E.w("каждый"), E.w("наклоняй"), E.w("внутрь")
    a, b = 1.0, E.d - .55
    T_ = [a + (b - a) * (i / n) ** .86 for i in range(n)]
    E.sfx("whoosh_l", .05, -14)
    for i in range(n):
        if i % 2 == 0 or T_[i] < t_a:
            E.sfx("snowblock", T_[i] + .16, -11 - 2 * (i % 3), rate=.85 + .5 * i / n, pan=.5 * math.sin(B[i][0]))
    E.sfx("shine", b + .25, -17)
    E.sfx("amb_room", 0, -30, dur=E.d + 1, fade=(.3, .5))
    E.M, E.B = M, B

    def tl(c):
        cx, cy = 250, 330
        R_ = 215
        c.save()
        c.translate(cx - 215, cy)
        a_ = 17 * spring(tl.t - t_n + .1, 2.0, .45) if tl.t > t_n - .1 else 0
        x0, y0 = 60, 0
        for j in range(4):
            ph = math.radians(j * a_)
            w, h = 62, 78
            c.save()
            c.translate(x0, y0)
            c.rotate(math.degrees(ph))
            c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h, w / 2, 0), ink("#000", shader=lin((-w / 2, 0), (w / 2, 0), ["#ffffff", "#b4cde6"])))
            c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h, w / 2, 0), ink("#4f76a4", 1, 3))
            c.restore()
            x0 += h * math.sin(ph)
            y0 -= h * math.cos(ph)
        c.drawLine(-10, 2, 400, 2, ink(INK, .9, 5))
        if tl.t > t_in - .15:
            arrow(c, [(96, -300), (190, -262), (262, -190)], seg(tl.t, t_in - .15, t_in + .35, eo), 9, HOT)
        c.restore()

    def over(c, t):
        tl.t = t
        card(c, 46, 330, 400, 400, t, t_ev - .1, 99, tl)
        if t_k < t < t_a + .3:                         # рядами — нет
            pass
    E.over = over

    def draw_(S, t):
        v = seg(t, .05, .95, eio)
        S.begin(t, Cam2(0, 0, 1))
        S.put(pap0, 1)
        if v > 0:
            S.put(pap, 1, v)
        g = seg(t, a, E.d, lambda x: x)
        k = lerp(PL["k"], 236, v)
        M.cam(lerp(0, 26, v) + 118 * g, lerp(0, 30, v) - 6 * g, k, lerp(PL["ox"], 560, v), lerp(PL["oy"], 1130, v), (0, 0, lerp(0, .12, v)))
        al = 1 - seg(t, 0, .4)
        if al > 0:
            S.vec(lambda c: (c.saveLayerAlpha(None, int(255 * al)), bp.lines(c, 99.), bp.dims(c, 99.), c.restore()))
        M.P["base"].al = seg(t, .35, .8)
        for i in range(n):
            p = M.P.get(f"b{i}")
            if p is None:
                continue
            if t < T_[i]:
                p.al = 0
                continue
            u = spring(t - T_[i], 2.3, .62)
            am = (B[i][0] + B[i][1]) / 2
            p.al = min(1, (t - T_[i]) / .08)
            p.off = np.array([math.sin(am) * .9, -math.cos(am) * .9, .55]) * (1 - u)
        kp = M.P["king"]
        drop(kp, t, b + .02, (0, 0, 1.1))
        M.draw(S, floor=None, amb=((.80, .88, 1.02), (.46, .55, .70)), sun=(.60, .56, .48))
        # линия спирали
        w = seg(t, t_a - .1, t_sp + .7, lambda x: x) * (1 - seg(t, t_ev - .2, t_ev + .2))
        if w > 0:
            m = sum(1 for x in T_ if x < t)
            P, vis = [], []
            for i in range(max(0, m)):
                for s_ in (0, .5):
                    th = lerp(B[i][0], B[i][1], s_)
                    ph = lerp(B[i][4], B[i][5], s_)
                    q = M.view(np.array([pt3(R2 * 1.01, th, ph)]))[0]
                    P.append((float(q[0]), float(q[1])))
                    vis.append(math.cos(th - M.yw) * math.cos(ph) * math.cos(M.pt_) + math.sin(ph) * math.sin(M.pt_) > -.05)

            def ln(c):
                run = []
                for q, z in list(zip(P, vis)) + [((0, 0), False)]:
                    if z:
                        run.append(q)
                    else:
                        if len(run) > 1:
                            pa = poly(cr(run, 4), False)
                            c.drawPath(pa, ink("#0b1d36", .4 * w, 14, blur=4))
                            c.drawPath(pa, ink(HOT, w, 7))
                        run = []
            S.vec(ln)
        text(S.c, "МАКЕТ", 90, 232, font(BB, 62), "#ffffff", v, al="l")
        S.glow(200, 240, 1500, "#ffdca0", .14, 1.4)
        snow_(S, t, int(60 * v), 6, (40, 110), (1.2, 3.4), 0, a=(.2, .6))
    return draw_


# ---------- 5. Пробка ----------
@F3.shot(pre=.55, post=1.0, tr=.8, how="snow", y=1600, hot=("пробку", "сам"), grade=dict(vig=.36, sat=1.08, bloom=.45))
def king(E):
    I, cam, Lo = iset(262, 556, 1200, king=False, night=False, amb=(.58, .62, .76))
    k = cam.k
    A = Arctic(cam(0, .1)[1], 9, DUSKSKY, DUSKR, aur=False, stars=0)
    t_p, t_v, t_pr, t_vs, t_ku, t_d, t_s = E.w("последний"), E.w("вставь"), E.w("пробку"), E.w("все"), E.w("купол"), E.w("держит"), E.w("сам")
    kh = .80 * k
    t_l = t_pr - .05                                    # момент посадки

    def up(t):
        """Высота пробки над местом, м."""
        return kf(t, (0, .34), (t_v, .34), (t_v + .3, .30), (t_l - .28, .32), (t_l, 0, lambda x: x * x), (99, 0))

    def fn(t):
        u = up(t)
        h = (R1 + u - .02 - .0) * k / kh
        d = clamp((t - t_l) / .3)
        y0 = cam(0, .09)[1]
        reach = lambda q: pose("focus", hr=(.16, min(1.47, q)), hl=(-.12, min(1.47, q)), chest=(.01, 1.05), head=(.0, 1.26), tilt=14, ly=1, el=1, er=-1)
        dn = pose("grin", hr=(.26, 1.02), hl=(-.18, .92), chest=(.0, 1.03), head=(.01, 1.25), tilt=8, ly=.8)
        lk = pose("smile", hr=(.18, .66), hl=(-.14, .64), chest=(.0, 1.03), head=(.02, 1.255), tilt=10, ly=.8, lx=.2)
        p = keys(t, (t_l + .05, reach(1.47)), (t_l + .4, dn), (t_ku - .1, dn), (t_ku + .3, lk), (99, lk))
        return alive(dict(p, x=cam(.04, 0)[0], y=y0, pack=False), t, 5)
    t_o = t_d - .25                                     # сова садится
    E.sfx("amb_wind", 0, -14, dur=E.d + 1, fade=(.5, .7))
    E.sfx("snowblock", t_l, -1, rate=.8)
    E.sfx("thump", t_l, -5)
    E.sfx("shine", t_l + .15, -17)
    E.sfx("whoosh_s", t_o - .35, -16)
    for i in range(3):
        E.sfx("thump", t_o + .06 + i * .34, -12, rate=1.25)
    E.sfx("owl_hoot", t_s + .15, -15)

    def draw_(S, t):
        jx = 6 * math.exp(-max(0, t - t_l) * 8) * math.sin(max(0, t - t_l) * 44) * (t > t_l)
        S.begin(t, cam_move(t, E.d, (0, -40, 1.12, 0), (0, 0, 1.0, 0), seed=5))
        S.cam.y += jx
        A.back(S, t)
        S.glow(300, 1000, 900, "#ffc89a", .28, 1.8, .1)
        I.draw(S, t, flick(t, k=.05) * .9, lambda c: draw(c, t, fn, kh, fit="snow"))
        u = up(t)
        S.put(I.king, 1, dy=-u * k, rot=7 * math.sin(t * 3) * clamp(u * 4))
        P = []
        for i in range(60):                            # снежная пыль
            r = random.Random(i)
            v = (t - t_l) / 1.4
            if 0 < v < 1:
                P.append((cam(0, 0)[0] + r.uniform(-90, 90) * (1 + v), cam(0, R1)[1] + 520 * v * v * r.uniform(.4, 1.2), r.uniform(1.5, 5), 1, 1, 1, .85 * (1 - v)))
        if P:
            S.dots(P)
        # силы расходятся по своду
        q = seg(t, t_ku, t_s + .3, eio)
        if q > 0:
            def fo(c):
                for s in (-1, 1):
                    R_ = (R1 + R2) / 2
                    A_ = [cam(s * R_ * math.sin(a), R_ * math.cos(a)) for a in np.linspace(.10, 1.50, 30)]
                    arrow(c, A_[::3], q, 13, HOT)
                    if q > .5:
                        for i in range(5):
                            v = (t * .55 + i / 5) % 1
                            z = A_[int(v * 29)]
                            c.drawCircle(*z, 9, ink("#fff6da", .9 * math.sin(math.pi * v)))
            S.vec(fo)

        def ow(c):
            j = max(0, t - t_o)
            hop = 26 * abs(math.sin((j - .06) * math.pi / .34)) if .06 < j < 1.08 else 0
            x, y = cam(0, R2)
            if j < .02:
                v = seg(t, t_o - .6, t_o, eo)
                owl_fly(c, lerp(x + 520, x, v), lerp(y - 420, y - 6, v) - 60 * math.sin(math.pi * v), .40 * k, t * 3.2, -12 * (1 - v), wear=scarf_owl(hat="#c9503c"))
            else:
                sq = 1 - .14 * math.exp(-((j * 1 % .34) / .06) ** 2) * (j < 1.15)
                owl(c, x, y + 3 - hop, .40 * k, look=(.2, -.6), lid=max(.25, owl_blink(t)), sq=sq, wing=.5 if hop > 4 else 0, wear=scarf_owl(hat="#c9503c"))
        if t > t_o - .6:
            S.dyn(ow, Lo, (0, 0, W, cam(0, 1.3)[1]))
        snow_(S, t, 110, 3, (50, 150), (1.4, 4.5), -80, sway=30)
    return draw_


# ---------- 6. Холод вниз ----------
@F3.shot(pre=.5, post=1.0, tr=.6, how="mix", y=1590, hot=("ниже", "вниз"), grade=dict(vig=.45, sat=1.10, bloom=.45))
def cold(E):
    I, cam, Lo = iset(262, 600, 1090)
    k = cam.k
    A = Arctic(cam(0, .1)[1], 5)
    t_n, t_h, t_t, t_s, t_o = E.w("ниже"), E.w("холод"), E.w("тяжелый"), E.w("стечет"), E.w("останется")
    kh = .80 * k
    R0 = np.random.default_rng(3)
    N = 150
    p0, sp, ln = R0.random(N), R0.uniform(.16, .30, N), R0.uniform(-1, 1, N)
    path = np.array(cr([cam(1.15, 1.02), cam(.95, .62), cam(.55, .26), cam(.0, .16), cam(-.42, .10), cam(-.66, -.22), cam(-.88, -.50), cam(-1.4, -.56)], 12))

    def fn(t):
        a = pose("smile", hip=(0, .12), chest=(-.03, .54), head=(.0, .775), fl=(.40, .02), fr=(.44, .02), kl=1, kr=1, hr=(.24, .40), hl=(.20, .42), tilt=-4)
        b = pose("wow", hip=(0, .12), chest=(.03, .53), head=(.09, .755), fl=(.40, .02), fr=(.44, .02), kl=1, kr=1, hr=(.30, .30), hl=(.24, .34), tilt=-16, lx=1, ly=-1, op=.2, eye=1.1)
        p = keys(t, (t_h, a), (t_h + .4, b), (t_o - .1, b), (t_o + .3, a), (99, a))
        return alive(dict(p, x=cam(.42, 0)[0], y=cam(0, .09)[1], f=-1, pack=False), t, 5)
    E.sfx("amb_wind", 0, -17, dur=E.d + 1, fade=(.5, .7))
    E.sfx("dig", .35, -10, pan=-.4)
    E.sfx("dig", .95, -12, pan=-.4)
    E.sfx("whoosh_l", t_h - .1, -13, rate=.8)
    E.sfx("tick", t_n + .2, -15)
    E.sfx("shine", t_o + .1, -20)

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (10, -20, 1.02, 0), (-24, 6, 1.09, 0), seed=6))
        A.back(S, t)
        fl = flick(t, k=.06)

        def ppl(c):
            draw(c, t, fn, kh, fit="snow")
            owl(c, *cam(.98, .08), .36 * k, look=(-1, -.5), lid=max(.3, owl_blink(t)), f=1, wear=scarf_owl(hat="#c9503c"))
        I.draw(S, t, fl, ppl)
        q = seg(t, t_h - .1, t_h + .5)
        fill = seg(t, t_s - .2, t_o + .3)
        if fill > 0:                                   # озеро холода в приямке
            S.c.save()
            a, b, c_, d, e, f = S.m(1)
            S.c.concat(skia.Matrix.MakeAll(a, b, c_, d, e, f, 0, 0, 1))
            S.c.clipPath(I.pit, skia.ClipOp.kIntersect, True)
            y0 = cam(0, lerp(-.66, -.10, fill))[1]
            P = [(x, y0 + 7 * math.sin(x * .035 + t * 2.2) + 4 * math.sin(x * .08 - t * 3)) for x in range(0, 620, 12)]
            S.c.drawPath(poly(P + [(620, cam(0, -.8)[1]), (0, cam(0, -.8)[1])]), ink("#000", shader=lin((0, y0), (0, cam(0, -.66)[1]), ["#7fd0ff", "#2f8fe0", "#1c5fc0"], None, [.35, .62, .80])))
            S.c.drawPath(poly(P, False), ink("#d8f2ff", .9, 5, blur=1.5))
            S.c.restore()
        if q > 0:
            u = (p0 + sp * t) % 1
            i = np.minimum((u * (len(path) - 1)).astype(int), len(path) - 2)
            b_ = path[i]
            dv = path[i + 1] - path[i]
            nv = np.stack([-dv[:, 1], dv[:, 0]], 1) / np.maximum(1e-6, np.linalg.norm(dv, axis=1))[:, None]
            w = (26 + 26 * np.sin(np.pi * u))[:, None]
            X = b_ + nv * (ln[:, None] * w) + np.stack([6 * np.sin(t * 2 + p0 * 20), 5 * np.cos(t * 2.4 + p0 * 30)], 1)
            al = np.sin(np.pi * np.clip(u, 0, 1)) ** .6 * q
            S.dots(np.stack([X[:, 0], X[:, 1], 6 + 7 * R0_s(N, 5), np.full(N, .45), np.full(N, .78), np.ones(N), .75 * al], 1))
            S.vec(lambda c: arrow(c, [tuple(z) for z in path[::12]], seg(t, t_h, t_s + .4, eio), 10, "#8fd4ff", .9))

        def tx(c):
            a = seg(t, t_n - .1, t_n + .2)
            if a > 0:                                  # вход ниже пола
                x = cam(-.42, 0)[0]
                dim_t(c, cam(-.58, 0), cam(-.58, -.66), "", seg(t, t_n - .1, t_n + .5, lambda x: x), col=HOT) if False else None
                arrow(c, [cam(-.98, .22), cam(-.98, -.44)], seg(t, t_n - .1, t_n + .35, eo) , 12, HOT, 1 - seg(t, t_h + .4, t_h + .7))
            tag(c, "0°", *cam(.62, 1.10), t, t_s + .1, size=58, col="#ffd9a0")
            tag(c, "−30°", *cam(-1.26, -.86), t, t_o - .1, size=58, col="#bfe6ff")
        S.vec(tx)
        snow_(S, t, 90, 3, (50, 150), (1.4, 4.5), -80, sway=30, p=.4) if False else None
    return draw_


def R0_s(n, seed):
    return np.random.default_rng(seed).random(n)


# ---------- 7. Дырка ----------
@F3.shot(pre=.5, post=1.1, tr=.6, how="mix", y=1570, hot=("дырку", "дышать"), grade=dict(vig=.45, sat=1.08, bloom=.45))
def vent(E):
    I, cam, Lo = iset(262, 600, 1120)
    k = cam.k
    A = Arctic(cam(0, .1)[1], 5)
    t_p, t_d, t_k, t_b, t_n, t_y = E.w("проткни"), E.w("дырку"), E.w("кулак"), E.w("без"), E.w("нечем"), E.w("дышать")
    kh = .80 * k
    an = math.radians(68)                               # место отверстия
    hx, hy = cam((R1 + R2) / 2 * math.cos(an), (R1 + R2) / 2 * math.sin(an))
    ux = np.array([math.cos(an), -math.sin(an)])
    t_h = t_d + .02

    def fn(t):
        q = kf(t, (0, 0), (t_p, 0), (t_h - .16, -.25), (t_h, 1, lambda x: x * x), (t_h + .25, .8), (t_k + .2, .1), (99, 0))
        aim = pose("focus", hr=(.30 + .06 * q, .96 + .22 * q), hl=(.14 + .06 * q, .78 + .20 * q), chest=(.0 + .03 * q, 1.02 + .02 * q), head=(-.02, 1.25), tilt=18, ly=1, lx=.5)
        ok = pose("grin", hr=(.24, .74), hl=(-.12, .64), chest=(.0, 1.03), head=(.0, 1.255), tilt=12, ly=.9)
        br = pose("smile", hr=(.16, .64), hl=(-.14, .64), chest=(-.01, 1.045 + .012 * math.sin(t * 2.6)), head=(-.01, 1.265 + .012 * math.sin(t * 2.6)), tilt=12, eye=0, ly=.6)
        p = keys(t, (t_k + .1, aim), (t_k + .5, ok), (t_y - .2, ok), (t_y + .1, br), (99, br))
        return alive(dict(p, x=cam(-.02, 0)[0], y=cam(0, .09)[1], pack=False), t, 5)
    E.sfx("amb_wind", 0, -17, dur=E.d + 1, fade=(.5, .7))
    E.sfx("snowblock", t_h, -3, rate=1.2)
    E.sfx("wood_thud", t_h, -12)
    E.sfx("whoosh_l", t_h + .1, -12, rate=1.2)
    E.sfx("amb_howl", t_h, -22, dur=E.d - t_h + .6, fade=(.2, .6))

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (30, -30, 1.10, 0), (0, 0, 1.0, 0), seed=7))
        S.cam.y += 5 * math.exp(-max(0, t - t_h) * 9) * math.sin(max(0, t - t_h) * 50) * (t > t_h)
        A.back(S, t)
        op = seg(t, t_h, t_h + .08)
        air = seg(t, t_h + .1, t_h + 1.8)
        fl = flick(t, k=.06) * (.62 + .38 * air)
        p = {**P0, **fn(t)}
        st = seg(t, t_k + .1, t_k + .5)

        def ppl(c):
            h, h2 = hand(p, kh), hand(p, kh, "hl")
            d = (h - h2) / max(1e-6, np.linalg.norm(h - h2))
            if st < 1:
                a_, b_ = h2 - d * .30 * k, h + d * .72 * k
                c.drawLine(*map(float, a_), *map(float, b_), ink("#4d2f1b", 1, 15))
                c.drawLine(*map(float, a_), *map(float, b_), ink("#c08a55", 1, 9.5))
            draw(c, t, fn, kh, fit="snow")
            owl(c, *cam(.86, .08), .36 * k, look=(-.6, .8), lid=max(lerp(.62, .22, air), owl_blink(t)), wear=scarf_owl(hat="#c9503c"))
        I.draw(S, t, fl, ppl, cnd=lerp(.45, 1.1, air))
        # душный воздух
        st_ = (1 - air) * .8
        if st_ > .02:
            S.c.save()
            a, b, c_, d, e, f = S.m(1)
            S.c.concat(skia.Matrix.MakeAll(a, b, c_, d, e, f, 0, 0, 1))
            S.c.clipPath(I.inner, skia.ClipOp.kIntersect, True)
            S.c.drawPaint(ink("#6b6a78", .34 * st_))
            S.c.restore()
        if op > 0:
            def ho(c):
                c.save()
                c.translate(hx, hy)
                c.rotate(90 - math.degrees(an))
                w = .056 * k * back(op, 1.4)
                g = (R2 - R1) / 2 * k + 5
                c.drawRect(skia.Rect.MakeLTRB(-w, -g, w, g), ink("#000", shader=lin((-w, 0), (w, 0), ["#1b3a66", "#35608f", "#1b3a66"])))
                c.drawLine(-w, -g, -w, g, ink("#4f76a4", 1, 3))
                c.drawLine(w, -g, w, g, ink("#ffffff", .9, 3))
                c.restore()
            S.vec(ho)
            if st < 1 and t < t_k + .1:
                h, h2 = hand(p, kh), hand(p, kh, "hl")
                d = (h - h2) / max(1e-6, np.linalg.norm(h - h2))
                a_, b_ = h + d * .30 * k, h + d * .72 * k
                S.dyn(lambda c: (c.drawLine(*map(float, a_), *map(float, b_), ink("#4d2f1b", 1, 15)), c.drawLine(*map(float, a_), *map(float, b_), ink("#c08a55", 1, 9.5))), Lo, (hx - 200, hy - 220, hx + 200, hy + 200))
        P = []
        for i in range(26):
            r = random.Random(i)
            v = (t - t_h) / 1.1
            if 0 < v < 1:
                P.append((hx + r.uniform(-20, 20) + 70 * v * r.uniform(-1, 1), hy + 40 + 460 * v * v * r.uniform(.5, 1.1), r.uniform(2, 6), 1, 1, 1, .9 * (1 - v)))
        if P:
            S.dots(P)
        u = seg(t, t_h + .35, t_b + .3, eo)
        if u > 0:
            o = np.array([hx, hy])

            def ar(c):
                arrow(c, [tuple(o - ux * 210 + [30, 60]), tuple(o - ux * 90), tuple(o + ux * 170)], u, 11, "#d5d2dc")
                arrow(c, [cam(-2.3, -.05), cam(-1.75, -.46), cam(-.95, -.40), cam(-.62, .16)], seg(t, t_b, t_n + .3, eo), 11, "#8fd4ff")
                for i in range(6):
                    v = (t * .6 + i / 6) % 1
                    Q = cr([cam(-2.3, .05), cam(-1.75, -.36), cam(-.95, -.30), cam(-.62, .26)], 8)
                    q = Q[int(v * (len(Q) - 1))]
                    if t > t_n:
                        c.drawCircle(float(q[0]), float(q[1]) - 18, 6, ink("#dff2ff", .85 * math.sin(math.pi * v)))
            S.vec(ar)
            for i in range(9):
                v = (t * .5 + i / 9) % 1
                q = o - ux * 230 * (1 - v) + ux * 260 * v * (v > .5) * 1.0
                S.dots([(q[0] + 10 * math.sin(v * 9 + i), q[1], 8 + 16 * v, .84, .82, .88, .34 * math.sin(math.pi * v) * u)])

        def tx(c):
            z = seg(t, t_k - .15, t_k + .1) * (1 - seg(t, t_b + .1, t_b + .4))
            if z > 0:
                x, y = hx + 128, hy - 96
                c.drawCircle(hx, hy, 58 + 8 * math.sin(t * 6), ink(HOT, z, 6))
                tag(c, "с кулак", x + 30, y - 50, t, t_k - .15, t_b + .4, size=54, al="l") if False else None
            tag(c, "с кулак", hx - 40, hy - 190, t, t_k - .15, t_b + .5, size=58)
        S.vec(tx)
    return draw_


# ---------- 8. Песец ----------
@F3.shot(pre=.6, post=1.3, tr=.9, how="mix", y=1590, hot=("песец", "настоящий"), gaps=[(3, .25)], grade=dict(vig=.45, sat=1.12, bloom=.65))
def fox_(E):
    G = 1230
    A = Arctic(G, 5)
    Lo = Light(((.42, .56, .74), (.28, .38, .54)), sun=(-.5, -.8, (.45, .95, .85), .28), rim=[(4, 5, (.55, 1, .85), .8, 3)])
    cx, cy, R_ = 430, G + 6, 330
    LP = [(cx + 330, G + 40, 330, (1, .70, .38), .55)]
    sn = Snow(G, Lo, 6, 16, lamps=LP, cols=("#d5e7fa", "#9fbfe2", "#5f86b6"))

    def ig(c):
        dome_blocks(c, cx, cy, R_, 7, 14, seed=6)
        # вход-арка
        ex, ey = cx + 236, cy + 26
        c.drawPath(blob([(ex - 118, ey), (ex - 112, ey - 120), (ex - 10, ey - 176), (ex + 96, ey - 118), (ex + 104, ey)]), ink("#000", shader=lin((ex - 100, 0), (ex + 100, 0), ["#dfeaf8", "#8fb0d2"])))
        for i in range(8):
            a = math.pi * i / 7
            c.drawLine(ex - 74 * math.cos(a), ey - 10 - 108 * math.sin(a), ex - 114 * math.cos(a), ey - 6 - 166 * math.sin(a), ink("#5f86b0", .8, 3))
        c.drawPath(blob([(ex - 72, ey + 4), (ex - 68, ey - 72), (ex, ey - 112), (ex + 66, ey - 72), (ex + 70, ey + 4)]), ink("#1d2a44"))
    igl = bake(ig, Lo.mul(.52))

    def gl(c):                                         # свет изнутри: сквозь швы и стенки
        c.save()
        p = skia.Path()
        p.addArc(skia.Rect.MakeLTRB(cx - R_, cy - R_, cx + R_, cy + R_), 180, 180)
        p.close()
        c.clipPath(p, skia.ClipOp.kIntersect, True)
        c.drawPaint(ink("#000", shader=radg((cx - 10, cy - 90), 330, ["#ff9a3a", "#ff8a30", "#ff7a20"], [0, .5, 1], [.62, .34, .02])))
        d = math.pi / 14
        for j in range(7):
            n = max(4, int(round(14 * math.cos((j + .35) * d))))
            for i in range(-1, n + 1):
                th = -math.pi / 2 + (i + (.5 if j % 2 else 0)) * math.pi / n
                if abs(th) > 1.45:
                    continue
                P = [(cx + R_ * math.cos(ph) * math.sin(th), cy - R_ * math.sin(ph)) for ph in (j * d, (j + 1) * d)]
                c.drawLine(*P[0], *P[1], ink("#ffd08a", .75, 5, blur=2))
            c.drawPath(poly([(cx + R_ * math.cos(j * d) * math.sin(th), cy - R_ * math.sin(j * d)) for th in np.linspace(-1.5, 1.5, 20)], False), ink("#ffd08a", .75, 5, blur=2))
        c.restore()
        ex, ey = cx + 236, cy + 26
        c.drawPath(blob([(ex - 72, ey + 4), (ex - 68, ey - 72), (ex, ey - 112), (ex + 66, ey - 72), (ex + 70, ey + 4)]), ink("#000", shader=lin((ex, ey - 112), (ex, ey), ["#c9601c", "#ffb858"], None, [.7, .95])))
    glo = bake(gl, None)
    t_n, t_p, t_r, t_po, t_l, t_ry = E.w("ночью"), E.w("песец"), E.w("настоящий"), E.w("понюхает"), E.w("ляжет"), E.w("рядом")
    s = 300
    X0, X1 = 1330, 868
    yy = G + 52
    u_ = lambda t: seg(t, .1, t_r + .15, lambda x: 1 - (1 - x) ** 1.5)
    X = lambda t: lerp(X0, X1, u_(t)) - 34 * seg(t, t_po - .1, t_po + .6)
    ph = lambda t: (X0 - X(t)) / (s * .15 * 2 / .6)
    cu = lambda t: seg(t, t_l - .1, t_l + .45, eio)
    E.sfx("amb_wind", 0, -16, dur=E.d + 1, fade=(.7, .8))
    last = 0
    for x in np.arange(0, t_r + .3, .01):
        n = math.floor(ph(x) * 2 + .3)
        if n > last:
            E.sfx("step_snow", float(x), -14, pan=(X(x) - 540) / 700, rate=1.3)
        last = max(n, last)
    for i in range(4):
        E.sfx("sip", t_po + .05 + i * .2, -13, rate=1.7, pan=.3)
    E.sfx("step_snow", t_l + .15, -10, pan=.4)
    E.sfx("yawn", t_ry + .35, -22, rate=1.8, pan=.4)

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (-30, -30, 1.0, 0), (40, 24, 1.12, 0), seed=8))
        A.back(S, t, au=1.25)
        fl = flick(t, k=.07)
        sn.back(S, t, lamp=fl)
        S.put(igl, 1)
        S.put(glo, 1, .95 * fl, mode=1)
        S.glow(cx, cy - 110, 620, "#ff9a40", .26 * fl, 2)
        S.glow(cx + 236, cy - 30, 260, "#ffb050", .50 * fl, 1.8)

        def ow(c):
            sl = seg(t, .3, 1.2)
            lk = clamp((X(t) - 500) / 400, -1, 1)
            wk = seg(t, t_p - .1, t_p + .1)
            owl(c, cx + 6, cy - R_ + 8, 132, look=(lk, -.7), lid=max(lerp(.75, .2, wk), owl_blink(t)), turn=.5 * wk, wear=scarf_owl(hat="#c9503c"), sq=1 + .02 * math.sin(t * 2))
        S.dyn(ow, Lo, (cx - 140, cy - R_ - 200, cx + 140, cy - R_ + 40))
        q = cu(t)
        x = X(t)
        sf = pulse(t, t_po - .15, t_po + .1, t_l - .25, t_l) * (.8 + .2 * math.sin(t * 17))
        Lf = Lo.but(lamps=[(cx + 260, G - 10, 360, (1, .70, .38), .75 * fl)]).mul(1.22)
        contact(S, x, yy + 4, 120, .35)

        def fx(c):
            if q < 1:
                c.save()
                c.translate(x, yy)
                c.scale(1 + .06 * q, 1 - .45 * q)
                c.translate(-x, -yy)
                if q > 0:
                    c.saveLayerAlpha(None, int(255 * (1 - seg(q, .55, 1))))
                fox(c, x, yy, s, -1, ph(t), sniff=sf, t=t, bl=1 if blink(t, 6) < .4 else 0)
                if q > 0:
                    c.restore()
                c.restore()
            if q > .45:
                c.saveLayerAlpha(None, int(255 * seg(q, .45, .85)))
                fox(c, x, yy + 6, s * 1.02, -1, curl=1, t=t)
                c.restore()
        S.dyn(fx, Lf, (x - 380, yy - 250, x + 420, yy + 40))
        P = [(x + 330 + i * 46, yy + 6 + (i % 2) * 7) for i in range(14)]
        S.vec(lambda c: [c.drawOval(skia.Rect.MakeLTRB(a - 9, b - 4, a + 9, b + 4), ink("#4f76a8", .5)) for a, b in P if a < X0])
        sn.glints(S, t, .8)
        if t > t_ry + .4:
            S.vec(lambda c: zzz(c, t, x - 90, yy - 120, t_ry + .4, .7))
        snow_(S, t, 80, 3, (30, 100), (1.2, 3.8), -30, sway=30, a=(.25, .8))
        sn.front(S, t, (.62, .74, .92))
    return draw_


# ---------- 9. Спи ----------
@F3.shot(pre=.8, post=2.8, tr=1.0, how="mix", y=1600, hot=("спи", "лето"), grade=dict(vig=.5, sat=1.08, bloom=.45, bth=.7))
def sleep(E):
    I, cam, Lo = iset(262, 560, 1130)
    k = cam.k
    A = Arctic(cam(0, .1)[1], 5)
    t_s, t_40, t_v, t_0, t_l, t_sp = E.w("снаружи"), E.w("сорок"), E.w("внутри"), E.w("нуля"), E.w("лето"), E.w("спи")
    dim_ = lambda t: 1 - .52 * seg(t, t_sp - .3, t_sp + 1.6)
    E.sfx("amb_howl", 0, -13, dur=t_v + .6, fade=(.8, 1.2))
    E.sfx("amb_wind", t_v - .4, -21, dur=E.d - t_v + 1.4, fade=(.8, 2.0))
    E.sfx("amb_fire", 0, -27, dur=E.d + 1, fade=(.8, 2.0))
    E.sfx("pop", t_l - .1, -15)
    E.sfx("yawn", t_sp - 1.1, -21)

    def ppl(c):
        t = E.t
        sl = seg(t, t_sp - .4, t_sp)
        yw = pulse(t, t_sp - 1.2, t_sp - .85, t_sp - .5, t_sp - .2)
        lying(c, t, k * .92, *cam(-.18, .075), mood="smile", eye=lerp(.8 * blink(t, 3), 0, max(sl, yw)), op=.9 * yw, smile=.7 * (1 - yw), hl=(.10, .86), hr=(.12, .90), fit="snow", blanket=("#b88a5c", "#8a5f3a", "#573a22"), stripes=None, br=1 + .6 * sl, pillow="#f3ead9")
        sh = pulse(t, t_l - .15, t_l + .05, t_sp - .3, t_sp)
        x, y = cam(.86, .40)
        owl(c, *cam(.80, .385 + .006 * math.sin(t * 1.55 + 3)), .40 * k, sleep=seg(t, t_sp - .2, t_sp + .3), lid=.4, look=(.6, .4), sq=1 + .02 * math.sin(t * 1.5), tilt=3 * math.sin(t * .7), wear=(lambda c_, T, s, z: (scarf_owl(hat=None if sh > .3 else "#c9503c")(c_, T, s, z), shades_owl(c_, T, s, z) if sh > .3 else None)))
        if sh > .05:                                   # веер
            hx, hy = cam(1.03, .60)
            c.save()
            c.translate(hx, hy)
            c.rotate(20 * math.sin(t * 9))
            c.scale(sh, sh)
            c.drawPath(blob([(0, 0), (-44, -62), (0, -96), (44, -62)]), ink("#000", shader=lin((0, -96), (0, 0), ["#ffd35e", "#e8743a"])))
            for i in range(-2, 3):
                c.drawLine(0, 0, i * 17, -84 + abs(i) * 8, ink("#a8431c", .8, 3))
            c.restore()

    def draw_(S, t):
        E.t = t
        u = 1 - seg(t, t_40 - .1, t_v + .7, eio)
        S.begin(t, Cam2(4 * wob(t, 1, .1), lerp(6, -60, u) + 5 * wob(t, 2, .1) + 14 * seg(t, t_l, E.d), lerp(1.0, .94, u) + .15 * seg(t, t_v, E.d)))
        A.back(S, t, au=1.1)
        fl = flick(t, k=.07) * dim_(t)
        I.draw(S, t, fl, ppl, cnd=lerp(1, .7, seg(t, t_sp, t_sp + 2)))

        def tx(c):
            tag(c, "−40°", *cam(1.34, 1.72), t, t_40 - .15, t_sp - .2, size=62, col="#bfe6ff")
            tag(c, "0°", *cam(.10, 1.02), t, t_0 - .15, t_sp - .2, size=62, col="#ffd9a0")
            zzz(c, t, *cam(-.16, .52), t_sp + .5, .8)
        S.vec(tx)
        snow_(S, t, 130, 3, (40, 130), (1.3, 4.2), -60, sway=30, p=.5) if u > .3 else None
        motes(S, t, 26, 5, (1, .85, .6), a=.5 * dim_(t), box=(200, 760, 920, 1130))
        end_fade(S, E, t)
    return draw_


if __name__ == "__main__":
    main(F3)
