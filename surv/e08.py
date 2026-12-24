"""Серия 8 «Машина в метель»."""
from auto import *

F8 = mk(8, "mashina", "Машина в метель", music=dict(key=0, bpm=76, seed=8, form="ACAB", lead="electric_piano_1", arp="celesta"), cover=(8, 3.2, ["МАШИНА", "В МЕТЕЛЬ"], 394, dict(sub=100, size=150, cam=(0, -110, .90))))
INL = Light(((.56, .56, .66), (.44, .42, .50)))


def lampx(cam, k_=1., r=1.7):
    return [(*cam(-.35, 1.46), r * cam.k, (1, .72, .42), 1.0 * k_)]


def sit(mood="calm", **q):
    """Сидит в кресле: корень на подушке."""
    d = dict(hip=(0, .13), fl=(.50, -.06), fr=(.56, -.04), kl=1, kr=1, chest=(-.06, .55), head=(-.05, .785), hl=(.36, .42), hr=(.44, .46))
    d.update(q)
    return pose(mood, **d)


def flakes_in(S, t, k=1.):
    pass


# ---------- 1. Не выходи ----------
@F8.shot(pre=.5, post=1.3, y=1660, hot=("метель", "нет", "не", "выходи"), grade=dict(vig=.42, sat=1.08, bloom=.55))
def hook(E):
    G, k = 1300, 262
    fd = Field("night", G, 3, YH=1010)
    cam = Cam(0, 0, k, ox=540, oy=G + 40)
    ca = Auto(cam, NL, INL, lampx(cam, .9), cut=False)
    dr = bake(lambda c: drift(c, cam, .42, 3, FLD["night"]["snow"][:2]), None)
    t_m, t_s, t_n, t_z, t_ne, t_v = E.w("метель"), E.w("связи"), E.w("нет"), E.w("запомни"), E.w("не", 1), E.w("выходи")
    zin = lambda t: seg(t, .6, t_z + .2, eio)
    op = lambda t: pulse(t, t_z + .15, t_z + .45, t_ne - .06, t_ne + .06)       # приоткрыл дверь

    def fn(t):
        a = sit("calm", hr=(.44, .48), hl=(.38, .42))
        ph = sit("focus", hr=(.24, .66), hl=(.30, .40), tilt=-12, ly=-.6, lx=.4)
        sd = sit("cold", hr=(.22, .62), hl=(.30, .40), tilt=2)
        dv = sit("focus", hr=(.40, .56), hl=(.30, .40), tilt=-4, lx=1)
        no = sit("scared", hr=(.18, .62), hl=(-.10, .60), chest=(-.12, .56), head=(-.13, .80), tilt=8, lx=1)
        ok = sit("smile", hr=(.30, .44), hl=(.26, .40), tilt=2)
        p = keys(t, (t_s - .3, a), (t_s, ph), (t_n + .1, ph), (t_n + .35, sd), (t_z + .1, sd), (t_z + .4, dv), (t_ne - .1, dv), (t_ne + .06, no, eo), (t_v + .3, no), (t_v + .6, ok), (99, ok))
        return alive(dict(p, x=cam(-.12, 0)[0], y=cam(0, .52)[1], pack=False), t, 3)
    E.sfx("amb_howl", 0, -9, dur=E.d + 1, fade=(.4, .7))
    E.sfx("engine", 0, -20, dur=1.6, rate=.8) if False else None
    E.sfx("beep", t_n + .02, -17, rate=.7)
    E.sfx("beep", t_n + .22, -17, rate=.55)
    E.sfx("door_creak", t_z + .15, -12)
    E.sfx("amb_howl", t_z + .2, -7, dur=t_ne - t_z, fade=(.1, .1))
    E.sfx("wood_thud", t_ne - .02, -5, rate=.8)
    E.sfx("ratchet", t_v + .12, -8, dur=.18)
    for i in range(12):
        E.sfx("tick", .3 + i * .55, -21, rate=.8 if i % 2 else 1)
    ttl = title_over("машина в метель", y=290)

    def over(c, t):
        ttl(c, t)

        def ph(c):
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(50, 24, 230, 316), 26, 26), ink("#10161c"))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(60, 44, 220, 296), 14, 14), ink("#dfe9f2"))
            for i in range(4):
                c.drawRect(skia.Rect.MakeLTRB(92 + i * 26, 176 - 24 * (i + 1), 110 + i * 26, 176), ink("#b9c6d2"))
            cross(c, 140, 126, 46, t, t_n - .12, w=13)
            text(c, "нет сети", 140, 236, font(BB, 34), "#c8402e", seg(t, t_n - .05, t_n + .15))
        card(c, 720, 420, 280, 340, t, t_s - .25, t_z + .05, ph)
    E.over = over

    def draw_(S, t):
        z = zin(t)
        q = seg(t, t_z, t_v + .2, eio)
        S.begin(t, Cam2(lerp(0, -30, z) + 5 * wob(t, 1, .2), lerp(20, 176, z) + 5 * wob(t, 2, .2), lerp(1.0, 1.42, z) + .10 * q))
        fd.back(S, t)
        blizzard(S, t, .7, -760, 240, 5)
        x, y = cam(1.90, .74)
        S.glow(x + 260, y + 10, 420, "#fff0c0", .34, 1.6, ey=.45)       # свет фар
        S.vec(lambda c: c.drawPath(poly([(x, y - 20), (x + 700, y - 190), (x + 700, y + 150), (x, y + 26)]), ink("#fff3cc", .16, blur=18)))
        fl = flick(t, k=.03)
        o = op(t)

        def ppl(c):
            owl(c, *cam(-1.22, .90), .50 * k, look=(1, .1), lid=max(.25, owl_blink(t)), tilt=3 * math.sin(t * 1.4))
            draw(c, t, fn, k * .98, fit="snow", scarf=False)
        ca.draw(S, t, ppl, fl=fl, sx=2.4 * math.sin(t * 7) * (.4 + o))
        S.glow(*cam(-.35, 1.30), .9 * k, "#ffb860", .20 * fl, 1.8)
        if o > 0:                                      # створка распахнулась
            def dv(c):
                w = .52 * o
                P = [cam(.74, 1.52), cam(.74 + w, 1.56 + .05 * o), cam(.74 + w, .36 - .06 * o), cam(.74, .42)]
                c.drawPath(poly(P), ink("#000", shader=lin(P[0], P[1], ["#aebfd0", "#e9eef2"])))
                c.drawPath(poly([cam(.77, 1.46), cam(.74 + w * .92, 1.49 + .05 * o), cam(.74 + w * .92, 1.06), cam(.77, 1.07)]), ink("#33506b", .8))
                c.drawPath(poly(P), ink("#39434c", 1, 5))
            S.vec(dv)
        S.put(dr, 1)
        for sx, col in ((-1.93, "#ff9a2a"), (1.90, "#ff9a2a")):          # аварийка
            b = max(0, math.sin(t * 5.7)) ** .5 if math.sin(t * 5.7) > 0 else 0
            S.glow(*cam(sx, .74), 230, col, .55 * b, 1.7)
            S.vec(lambda c, sx=sx, b=b: c.drawCircle(*cam(sx, .72), 11, ink("#ffc56a", b)))
        blizzard(S, t, 1.0 + 1.2 * o, -900 - 500 * o, 260, 9)
        if o > .05:                                    # снег в салон
            r = np.random.default_rng(3)
            m = 90
            v = (t * 2.2 + r.random(m)) % 1
            S.dots(np.stack([cam(.70, 0)[0] - v * 330, cam(0, 1.25)[1] + r.uniform(-90, 150, m) + 60 * v * v, r.uniform(2, 6, m), np.ones(m), np.ones(m), np.ones(m), o * (1 - v)], 1))
        fd.sn.front(S, t)
    return draw_


# ---------- 2. Тридцать метров ----------
def car_top(c, x, y, s, a=0., snow=.5):
    c.save()
    c.translate(x, y)
    c.rotate(a)
    R_ = lambda x0, y0, x1, y1, r: skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 * s, y0 * s, x1 * s, y1 * s), r * s, r * s)
    c.drawRRect(R_(-.98, -.40, 1.0, .46, .16), ink("#1c3352", .5, blur=.05 * s))
    for u in (-.60, .60):
        for v in (-.44, .36):
            c.drawRRect(R_(u - .14, v, u + .14, v + .08, .02), ink("#14181c"))
    c.drawRRect(R_(-1.0, -.42, 1.0, .42, .18), ink("#000", shader=lin((0, -.42 * s), (0, .42 * s), ["#ffffff", "#e3eaf0", "#a9bacb"])))
    c.drawPath(blob([(.12 * s, -.34 * s), (.36 * s, -.30 * s), (.42 * s, 0), (.36 * s, .30 * s), (.12 * s, .34 * s), (.18 * s, 0)]), ink("#2f4a62"))
    c.drawPath(blob([(-.66 * s, -.30 * s), (-.78 * s, 0), (-.66 * s, .30 * s), (-.56 * s, 0)]), ink("#2f4a62"))
    for v in (-1, 1):
        c.drawPath(poly([(-.52 * s, v * .36 * s), (.08 * s, v * .36 * s), (.02 * s, v * .31 * s), (-.50 * s, v * .31 * s)]), ink("#2f4a62"))
        c.drawCircle(.94 * s, v * .28 * s, .055 * s, ink("#fff0b8"))
        c.drawCircle(-.95 * s, v * .30 * s, .045 * s, ink("#e2473a"))
    c.drawRRect(R_(-.52, -.29, .10, .29, .10), ink("#ffffff"))
    c.restore()


@F8.shot(pre=.5, post=1.3, tr=.7, how="snow", y=1690, hot=("тридцати", "метрах", "первой"), grade=dict(vig=.46, sat=1.10, bloom=.5))
def lost(E):
    L = Light(((.60, .72, .98), (.50, .60, .86)))
    HX, HY = 250, 560
    CX, CY = 700, 1215
    t_l, t_30, t_m, t_d, t_a, t_s, t_n, t_p = E.w("терялись"), E.w("тридцати"), E.w("метрах"), E.w("двери"), E.w("а"), E.w("спасатели"), E.w("найдут"), E.w("первой")

    def top(c):
        c.drawRect(skia.Rect.MakeLTRB(-MX, -MY, W + MX, H + MY), ink("#000", shader=lin((0, 0), (W, H), ["#e9f3fd", "#cfe0f0", "#a9c3de"])))
        r = random.Random(4)
        for _ in range(46):                            # заструги
            x, y, a = r.uniform(-MX, W + MX), r.uniform(-MY, H + MY), r.uniform(120, 330)
            Q = cr([(x - a, y + 10), (x - a * .3, y - 16), (x + a * .4, y - 6), (x + a, y + 14)], 7)
            c.drawPath(poly(Q + [6, 12], False), ink("#7f9fc6", .34, 20, blur=11))
            c.drawPath(poly(Q, False), ink("#ffffff", .75, 9, blur=4))
        rd = [(-MX, 1440), (260, 1360), (620, 1262), (900, 1212), (W + MX, 1190)]      # дорога
        c.drawPath(poly(cr(rd, 10), False), ink("#8fabcb", .40, 210, blur=30))
        for d in (-74, 74):
            c.drawPath(poly(cr([(x, y + d) for x, y in rd], 10), False), ink("#ffffff", .7, 14, blur=6))
        for x, y in ((880, 300), (960, 430), (820, 430), (110, 1010), (60, 880), (990, 640)):  # ёлки сверху
            for i in range(4):
                q = 74 - i * 17
                P = [(x + math.cos(a) * q * (1 if j % 2 else .66), y + math.sin(a) * q * (1 if j % 2 else .66)) for j, a in enumerate(np.linspace(0, 6.283, 19)[:-1])]
                if i == 0:
                    c.drawPath(poly([(u + 16, v + 20) for u, v in P]), ink("#4a6a94", .4, blur=9))
                c.drawPath(poly(P), ink(["#24485a", "#2f5a68", "#5f8a92", "#eef6ff"][i]))
        # дом сверху
        w_, h_ = 150, 112
        c.drawRect(skia.Rect.MakeLTRB(HX - w_ + 20, HY - h_ + 26, HX + w_ + 26, HY + h_ + 30), ink("#3a5a86", .5, blur=14))
        c.drawPath(poly([(HX - w_, HY - h_), (HX + w_, HY - h_), (HX + w_, HY), (HX - w_, HY)]), ink("#000", shader=lin((0, HY - h_), (0, HY), ["#ffffff", "#e6f0fa"])))
        c.drawPath(poly([(HX - w_, HY), (HX + w_, HY), (HX + w_, HY + h_), (HX - w_, HY + h_)]), ink("#000", shader=lin((0, HY), (0, HY + h_), ["#c9dbec", "#9fb9d6"])))
        for i in range(9):
            c.drawLine(HX - w_ + 8 + i * 36, HY + h_ - 3, HX - w_ + 8 + i * 36, HY + h_ - 30, ink("#7a4a34", .5, 14))
        c.drawLine(HX - w_, HY, HX + w_, HY, ink("#ffffff", 1, 8))
        c.drawRect(skia.Rect.MakeLTRB(HX + 60, HY - 66, HX + 98, HY - 28), ink("#8a4a38"))
        c.drawRect(skia.Rect.MakeLTRB(HX + 68, HY - 58, HX + 90, HY - 36), ink("#2a1a18"))
    g = bake(top, L)
    D0 = (HX + 10, HY + 118)                             # дверь
    PT = cr([D0, (290, 760), (380, 850), (520, 880), (640, 820), (650, 700), (560, 640), (470, 700), (480, 820), (600, 900), (740, 860), (770, 740), (690, 640)], 14)
    ds = np.r_[0, np.cumsum(np.linalg.norm(np.diff(PT, axis=0), axis=1))]
    n_ = int(ds[-1] / 27)
    FT = [(np.interp(i * 27., ds, PT[:, 0]), np.interp(i * 27., ds, PT[:, 1]), np.interp(i * 27. + 5, ds, PT[:, 0]) - np.interp(i * 27. - 5, ds, PT[:, 0]), np.interp(i * 27. + 5, ds, PT[:, 1]) - np.interp(i * 27. - 5, ds, PT[:, 1])) for i in range(n_)]
    U = lambda t: seg(t, .15, t_d + .2, lambda x: x)
    E.sfx("amb_howl", 0, -10, dur=E.d + 1, fade=(.5, .7))
    for i in range(9):
        E.sfx("step_snow", .3 + i * .30, -13 - i * .7, pan=-.5 + .1 * i)
    E.sfx("engine", t_a + .2, -15, dur=E.d - t_a + .6, fade=(.6, .6), rate=.7)
    E.sfx("shine", t_n, -15)

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (-46, -70, 1.10, -1.2), (40, 40, 1.03, 1.), seed=7))
        S.put(g, 1)
        fl = flick(t, k=.05)
        S.glow(*D0, 170, "#ffb050", .75 * fl, 1.6)
        S.vec(lambda c: c.drawPath(poly([(D0[0] - 24, D0[1] - 8), (D0[0] + 24, D0[1] - 8), (D0[0] + 74, D0[1] + 130), (D0[0] - 60, D0[1] + 130)]), ink("#ffd38a", .40 * fl, blur=9)))
        smoke(S, t, HX + 79, HY - 50, 9, 3, 200, 60, (.96, .98, 1), .34, (12, 46), 120)
        u = U(t) * n_

        def ft(c):
            for i, (x, y, dx, dy) in enumerate(FT):
                if i > u:
                    break
                l_ = math.hypot(dx, dy) + 1e-6
                nx, ny = -dy / l_, dx / l_
                s = 9 if i % 2 else -9
                age = u - i
                a = clamp(1 - (age - 16) / 22) * .85 + .10   # старые следы заметает
                c.save()
                c.translate(x + nx * s, y + ny * s)
                c.rotate(math.degrees(math.atan2(dy, dx)))
                c.drawOval(skia.Rect.MakeLTRB(-10, -5.5, 10, 5.5), ink("#4a6c9c", a))
                c.restore()
            a = seg(t, t_30 - .1, t_30 + .3)
            if a > 0:
                p = (690, 640)
                q = (D0[0] + 40, D0[1] - 60)
                c.drawPath(poly([D0, (lerp(D0[0], p[0], a), lerp(D0[1], p[1], a))], False), ink("#0c2a52", .55, 13, dash=(24, 15)))
                c.drawPath(poly([D0, (lerp(D0[0], p[0], a), lerp(D0[1], p[1], a))], False), ink(HOT, 1, 7, dash=(24, 15)))
        S.vec(ft)
        i = min(n_ - 1, int(u))
        x, y, dx, dy = FT[i]
        if t < t_a + .5:                                # человечек сверху
            a = 1 - seg(t, t_a, t_a + .5)

            def mn(c):
                c.save()
                c.translate(x, y)
                c.rotate(math.degrees(math.atan2(dy, dx)) + 9 * math.sin(t * 12))
                c.drawOval(skia.Rect.MakeLTRB(-20, -15, 30, 40), ink("#3a5a86", .4 * a, blur=6))
                c.drawOval(skia.Rect.MakeLTRB(-17, -28, 17, 28), ink("#f0b02e", a))
                c.drawOval(skia.Rect.MakeLTRB(-4, -36, 22, -20), ink("#d18a1c", a))
                c.drawOval(skia.Rect.MakeLTRB(-4, 20, 22, 36), ink("#d18a1c", a))
                c.drawCircle(3, 0, 17, ink("#d8442e", a))
                c.drawCircle(-4, 0, 7, ink("#f6e6d0", a))
                c.restore()
                q = seg(t, t_d - .2, t_d + .1) * a
                if q > 0:
                    text(c, "?", x + 6, y - 52, font(BB, 96), HOT, q, sh=(0, 4, "#0c2a52", .9 * q, 9))
            S.vec(mn)
            tag(S.c, "30 м", 560, 545, t, t_30 - .05, t_a + .5, size=66, col=HOT)
        # машина и спасатели
        S.vec(lambda c: car_top(c, CX, CY, 118, -8))
        v = seg(t, t_s - .35, t_n + .35, eo)
        px, py = lerp(1330, 980, v), lerp(1196, 1206, v)
        if v > 0:
            S.vec(lambda c: c.drawPath(poly([(px - 86, py - 30), (CX - 90, CY - 150), (CX - 90, CY + 170), (px - 86, py + 34)]), ink("#fff0b8", .55 * seg(t, t_n - .3, t_n), blur=26)))
            S.glow(CX, CY, 280, "#fff0c0", .5 * seg(t, t_n - .3, t_n + .1), 1.6)

            def tr_(c):
                c.save()
                c.translate(px, py)
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-70, -48, 150, 62), 16, 16), ink("#2a4a78", .5, blur=10))
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-64, -48, 150, 48), 14, 14), ink("#f0932a"))
                c.drawRect(skia.Rect.MakeLTRB(16, -40, 142, 40), ink("#d9d2c4"))
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-52, -36, -14, 36), 8, 8), ink("#27465e"))
                c.drawPath(poly([(-78, -76), (-62, -76), (-70, 76), (-86, 76)]), ink("#e2b03a"))
                c.drawPath(poly([(-78, -76), (-62, -76), (-70, 76), (-86, 76)]), ink("#7a5a1c", 1, 4))
                c.restore()
            S.vec(tr_)
            b = .5 + .5 * math.sin(t * 9)
            S.glow(px + 6, py, 200, "#ffb020", .8 * b, 1.7)
            S.vec(lambda c: c.drawCircle(px + 6, py, 13, ink("#ffe9a8")))
        S.vec(lambda c: tick_(c, CX + 6, CY - 128, 62, t, t_n + .1, w=18))
        blizzard(S, t, .8, -620, 240, 4)
    return draw_


# ---------- 3. Чертёж ----------
PL = dict(k=232, ox=535, oy=1150)


def ic_mat(c, x, y, s):
    L_(c, [(x - .42 * s, y - .30 * s), (x + .34 * s, y - .36 * s), (x + .44 * s, y + .30 * s), (x - .34 * s, y + .36 * s)], 4, close=True)
    for i in range(5):
        u = (i + 1) / 6
        L_(c, [(x + lerp(-.42, .34, u) * s, y + lerp(-.30, -.36, u) * s + 10), (x + lerp(-.34, .44, u) * s, y + lerp(.36, .30, u) * s - 10)], 2.4, .8)


def ic_cover(c, x, y, s):
    L_(c, cr([(x - .22 * s, y - .42 * s), (x, y - .50 * s), (x + .22 * s, y - .42 * s), (x + .28 * s, y + .10 * s), (x + .40 * s, y + .34 * s), (x, y + .44 * s), (x - .40 * s, y + .34 * s), (x - .28 * s, y + .10 * s)], 6, close=True), 4, close=True)
    L_(c, cr([(x - .26 * s, y + .12 * s), (x, y + .20 * s), (x + .26 * s, y + .12 * s)], 5), 2.6, .8)


def ic_news(c, x, y, s):
    L_(c, [(x - .34 * s, y - .42 * s), (x + .34 * s, y - .42 * s), (x + .34 * s, y + .42 * s), (x - .34 * s, y + .42 * s)], 4, close=True)
    text(c, "НОВОСТИ", x, y - .24 * s, font(BB, .15 * s), INK)
    L_(c, [(x - .28 * s, y - .14 * s), (x, y - .14 * s), (x, y + .10 * s), (x - .28 * s, y + .10 * s)], 2.4, .9, close=True)
    for i in range(6):
        y0 = y + (-.12 + .085 * i) * s
        L_(c, [(x + (.05 if i < 3 else -.28) * s, y0 + (0 if i < 3 else .02 * s)), (x + .28 * s, y0 + (0 if i < 3 else .02 * s))], 2, .7)


@F8.shot(pre=.75, post=.6, tr=.7, how="paper", y=1538, grade=dict(vig=.5, sat=1.05, bloom=.25, bth=.75), hot=("дом", "утеплить", "куртку"))
def blueprint(E):
    cam = Cam(0, 0, PL["k"], ox=PL["ox"], oy=PL["oy"])
    k = cam.k
    t_d, t_u, t_k, t_c, t_g, t_s, t_ku = E.w("дом"), E.w("утеплить"), E.w("коврики"), E.w("чехлы"), E.w("газеты"), E.w("себя"), E.w("куртку")

    def lines(c):
        L_(c, [cam(-2.15, 0), cam(-1, .008), cam(.6, -.006), cam(2.12, 0)], 3)
        L_(c, cr([cam(*p) for p in BODY[1:-1]], 4), 4)
        for a, b in ((-1.80, -1.62), (-.76, .80), (1.64, 1.86)):
            L_(c, [cam(a, .30), cam(b, .30)], 3.6)
        for x in WX:
            for r_ in (.325, .18):
                L_(c, [cam(x + r_ * math.cos(a), .325 + r_ * math.sin(a)) for a in np.linspace(0, 6.283, 28)], 3.2 if r_ > .2 else 2.2)
            L_(c, [cam(x + .42 * math.cos(a), .33 + .42 * math.sin(a)) for a in np.linspace(0, 3.14, 16)], 2.6)
        for Q in (WR, WF):
            L_(c, [cam(*p) for p in Q], 3, close=True)
        L_(c, [cam(-.965, 1.05), cam(-.96, .44)], 2.2, .8)
        L_(c, [cam(.74, 1.05), cam(.70, .44)], 2.2, .8)
        L_(c, cr([cam(-.40, .48), cam(-.44, .62), cam(.18, .66), cam(.22, .48)], 5), 2.6, .9)
        L_(c, cr([cam(-.34, .62), cam(-.48, 1.18), cam(-.38, 1.24), cam(-.20, .64)], 5), 2.6, .9)
        L_(c, [cam(.46, 1.10), cam(.60, .84)], 3)

    def dims(c, t):
        a = seg(t, t_d - .25, t_d + .45)               # «это уже дом»
        if a > 0:
            h = 1 if t < t_k else 1 - .55 * seg(t, t_k, t_k + .4)
            Q = [cam(-2.02, .02), cam(-2.02, 1.95), cam(0, 2.95), cam(2.02, 1.95), cam(2.02, .02)]
            q = poly(Q, False)
            c.drawPath(q, ink(HOT, h, 5, dash=(20, 12))) if a >= 1 else L_(c, [Q[0], Q[1], tuple(lerp(np.array(Q[1]), np.array(Q[2]), a))], 5, h, HOT)
            if a >= 1:
                x, y = cam(1.15, 2.40)
                c.drawPath(poly([(x - 26, y + 16), (x - 26, y - 78), (x + 26, y - 78), (x + 26, y + 40)], False), ink(HOT, h, 5))
                for i in range(3):
                    v = (t * .5 + i / 3) % 1
                    c.drawCircle(x + 26 * math.sin(v * 5 + i), y - 96 - 110 * v, 8 + 18 * v, ink(HOT, h * .8 * (1 - v), 3.6))
        u = seg(t, 2.4, 3.0)
        p = dict(hip=(-.12, .74), chest=(-.24, 1.10), head=(-.24, 1.33), hand=(.42, .98), knee=(.26, .80), foot=(.40, .48))
        if u > 0:                                      # человечек в кресле
            q = lambda n: cam(*p[n])
            for A, B in (("hip", "chest"), ("chest", "hand"), ("hip", "knee"), ("knee", "foot")):
                a_, b_ = np.array(q(A)), np.array(q(B))
                c.drawLine(*map(float, a_), *map(float, a_ + (b_ - a_) * u), ink(HOT, .95, 6))
            c.drawCircle(*q("head"), .115 * k, ink(HOT, u, 5))
        for i, (t0, ic, s) in enumerate(((t_k, ic_mat, "коврики"), (t_c, ic_cover, "чехлы"), (t_g, ic_news, "газеты"))):
            if t > t0 - .12:
                v = spring(t - t0 + .12, 2.4, .55)
                x, y = 215 + i * 320, 1318
                c.save()
                c.translate(x, y)
                c.scale(v, v)
                ic(c, 0, 0, 128)
                text(c, s, 0, 106, font(BB, 40), HOT)
                c.restore()
        a = seg(t, t_s - .25, t_s + .15)
        if a > 0:                                      # под себя
            c.drawPath(poly(cr([cam(-.42, .665), cam(-.05, .70), cam(.26, .69)], 6), False), ink(HOT, a, 13))
            arrow(c, [(300, 1236), cam(-.62, .44), cam(-.14, .60)], a, 6, HOT)
        a = seg(t, t_ku - .25, t_ku + .15)
        if a > 0:                                      # под куртку
            x, y = cam(-.18, .93)
            c.drawOval(skia.Rect.MakeLTRB(x - 34, y - 46, x + 34, y + 46), ink(HOT, .45 * a))
            c.drawOval(skia.Rect.MakeLTRB(x - 34, y - 46, x + 34, y + 46), ink(HOT, a, 5))
            arrow(c, [(850, 1236), cam(1.0, 1.35), cam(.08, .98)], a, 6, HOT)
    sf = blueprint_scene(E, lines, dims, "МАШИНА", view="вид сбоку", b=2.8)
    E.sfx("shine", t_d, -19)
    for i, x in enumerate((t_k, t_c, t_g)):
        E.sfx("pop", x - .1, -15, rate=1 + .1 * i)
    E.sfx("paper", t_ku - .1, -13)
    return sf


# ---------- 4. Макет: выхлоп ----------
def snow3():
    M = Maket()
    g = M.part("snow")

    def f(x, y):
        z = .10 * math.exp(-((x - 1.2) / .5) ** 2 - ((y + .9) / .28) ** 2) + .16 * math.exp(-((x + .1) / 1.2) ** 2 - ((y - 1.05) / .22) ** 2)
        return z + .03 * math.sin(x * 2.3) * math.sin(y * 3) - .20 * (abs(x / 2.75) ** 10 + abs(y / 1.55) ** 10)
    g.surf(lambda u, v: (lerp(-2.75, 2.45, u), lerp(-1.55, 1.55, v), f(lerp(-2.75, 2.45, u), lerp(-1.55, 1.55, v))), 34, 22, "snow", "#f2f8ff")
    car3(M)
    c = M.part("cap")
    for (x0, x1, z0, z1, h) in ((-1.58, .34, 1.62, 1.60, .15), (.98, 1.84, 1.05, .88, .11)):
        c.surf(lambda u, v, a=(x0, x1, z0, z1, h): (lerp(a[0], a[1], u), lerp(-.72, .72, v), lerp(a[2], a[3], u) + .02 * math.sin(u * 9) + a[4] * (max(0, 1 - abs(2 * u - 1) ** 5) * max(0, 1 - abs(2 * v - 1) ** 5)) ** .5), 18, 12, "snow", "#f7fbff")
    p = M.part("pile", (-2.22, -.42, -.02))
    q = random.Random(3)

    def pz(u, v):
        a, b = 2 * u - 1, 2 * v - 1
        r2 = a * a + b * b
        if r2 > 1:                                     # лишнее сворачиваем в кромку
            a, b, r2 = a / math.sqrt(r2), b / math.sqrt(r2), 1.
        z = .66 * (1 - r2) ** .62 + .03 * math.sin(u * 11) * math.sin(v * 9) * (1 - r2) if r2 < 1 else -.03
        return (-2.22 + .74 * a, -.42 + .66 * b, z)
    p.surf(pz, 26, 22, "snow", "#f7fbff")
    s = M.part("gas")
    for z in (-1, 1):
        for Q in (WR, WF):
            m = np.array(Q).mean(0)
            q_ = np.array(Q)
            T = []
            for i in range(len(q_)):
                a, c_ = q_[i], q_[(i + 1) % len(q_)]
                t = [(m[0], z * .772, m[1]), (a[0], z * .772, a[1]), (c_[0], z * .772, c_[1])]
                nz = np.cross(np.array(t[1]) - t[0], np.array(t[2]) - t[0])[1]
                T.append(t if nz * z > 0 else [t[0], t[2], t[1]])
            s.tri(np.array(T), np.tile([0., z, 0], (len(T), 3, 1)), np.zeros((len(T), 3, 2)), None, "#a3b56a", 900 + z + int(Q[0][0] * 10))
    s.quad([(-1.68, -.62, 1.475), (-1.82, -.68, 1.145), (-1.82, .68, 1.145), (-1.68, .62, 1.475)], None, "#a3b56a", n=(-.92, 0, .39), two=True)
    return M.seal()


@F8.shot(pre=1.0, post=1.9, tr=0, how="cut", y=1562, hot=("выхлопную", "трубу", "газ", "салон"), grade=dict(vig=.5, sat=1.05, bloom=.4, bth=.72))
def exhaust(E):
    M = snow3() if not eng.DRY else None
    bp = F8.build(2)
    pap = paper_bake(5, ("#235a99", "#153f75", "#0b2647"))
    pap0 = paper_bake()
    t_s, t_o, t_v, t_t, t_e, t_sn, t_g, t_sa = E.w("сначала"), E.w("откопай"), E.w("выхлопную"), E.w("трубу"), E.w("если"), E.w("снегу"), E.w("газ"), E.w("салон")
    # сугроб: есть → откопали → «если» снова → откопали
    pile = lambda t: 1 - seg(t, t_o, t_t + .1, eio) + seg(t, t_e + .15, t_sn + .1, eio) - seg(t, t_sa + .75, t_sa + 1.35, eio)
    gas = lambda t: seg(t, t_g, t_sa + .35) * (1 - seg(t, t_sa + 1.0, t_sa + 1.8))
    E.sfx("whoosh_l", .05, -14)
    for i in range(3):
        E.sfx("dig", t_o + .05 + i * .30, -7)
    E.sfx("step_snow", t_sn, -5)
    E.sfx("engine", t_t, -19, dur=E.d - t_t + .6, fade=(.3, .6), rate=.8)
    E.sfx("amb_wind", t_g, -16, dur=1.8, fade=(.3, .5))
    for i in range(3):
        E.sfx("beep", t_sa + .05 + i * .22, -17, rate=.8)
    E.sfx("dig", t_sa + .85, -8)
    E.sfx("shine", t_sa + 1.35, -16)
    E.sfx("amb_room", 0, -30, dur=E.d + 1, fade=(.3, .5))

    def draw_(S, t):
        v = seg(t, .05, 1.0, eio)
        w = seg(t, t_o - .2, t_t + .1, eio)
        w2 = seg(t, t_g - .1, t_sa + .4, eio)
        k = lerp(lerp(PL["k"], 172, v), 330, w) - 120 * w2
        yw = lerp(0, 52, v) + 8 * seg(t, 1, E.d, ss) - 12 * w2
        S.begin(t, Cam2(0, 0, 1))
        S.put(pap0, 1)
        S.put(pap, 1, v)
        cx = (lerp(lerp(0, 0, v), -1.75, w) + 1.55 * w2, 0, lerp(lerp(0, .75, v), .42, w) + .25 * w2)
        M.cam(yw, lerp(0, 17, v), k, lerp(PL["ox"], 540, v), lerp(PL["oy"], 940, v), cx)
        p = clamp(pile(t))
        for n in ("snow", "cap"):
            M.P[n].al = seg(t, .3, .8)
        for n in ("body", "glass", "wheels", "pipe"):
            M.P[n].al = seg(t, .25, .65)
        M.P["pile"].al = seg(t, .4, .9) * clamp(p * 6)
        M.P["pile"].sc = .15 + .85 * p
        g = gas(t)
        M.P["gas"].al = .85 * g
        al = 1 - seg(t, 0, .35)
        if al > 0:
            S.vec(lambda c: (c.saveLayerAlpha(None, int(255 * al)), bp.lines(c, 99.), c.restore()))
        M.draw(S, floor=None, amb=((.80, .88, 1.02), (.46, .55, .70)), sun=(.60, .56, .48))
        P = []
        x0, y0 = M.pt("pipe", (-2.18, -.46, .27))
        sc = k / 330
        r = random.Random(4)
        fr_ = seg(t, t_t, t_t + .4) * (1 - seg(t, t_e + .2, t_sn))  + seg(t, t_sa + 1.2, t_sa + 1.6)      # дым свободно
        for i in range(16):
            T, ph = r.uniform(1.0, 1.7), r.random()
            u = ((t + ph * T) % T) / T
            if fr_ > 0:
                P.append((x0 - 210 * u * sc + 16 * math.sin(u * 6 + i), y0 - 60 * u * u * sc + r.uniform(-10, 10), (10 + 44 * u) * sc, .82, .86, .90, .40 * fr_ * (1 - u) * min(1, u * 8)))
        if g > 0:                                      # газ идёт в салон
            for i in range(26):
                T, ph = r.uniform(1.1, 1.9), r.random()
                u = ((t + ph * T) % T) / T
                a = np.array(M.pt("pipe", (-2.05, -.60, .45)))
                b = np.array(M.pt("body", (-1.70, -.84, .95)))
                c_ = np.array(M.pt("body", (-1.0, -.86, 1.25)))
                q = (1 - u) ** 2 * a + 2 * u * (1 - u) * b + u * u * c_
                P.append((q[0] + 12 * math.sin(u * 7 + i), q[1] + r.uniform(-14, 14), (13 + 32 * u) * sc, .66, .74, .42, .50 * g * math.sin(math.pi * u)))
            for i in range(14):
                a = M.pt("body", (r.uniform(-1.4, .4), -.80, r.uniform(1.1, 1.45)))
                P.append((a[0] + 10 * math.sin(t * 1.3 + i), a[1] + 6 * math.cos(t * 1.7 + i), r.uniform(20, 46) * sc, .68, .76, .42, .30 * g))
        if P:
            S.dots(P)
        D = []
        for t0 in (t_o + .12, t_o + .42, t_o + .72, t_sa + .85, t_sa + 1.05):    # комья снега
            u = t - t0
            if 0 < u < .9:
                q = random.Random(int(t0 * 50))
                for _ in range(26):
                    D.append((x0 - 30 + q.uniform(-520, -60) * u, y0 - 40 + q.uniform(-620, -260) * u + 1300 * u * u, q.uniform(4, 15), .95, .98, 1, 1 - u))
        if D:
            S.dots(D, hard=.8)

        def an(c):
            text(c, "МАКЕТ", 90, 232, font(BB, 62), "#ffffff", v, al="l")
            a = pulse(t, t_v - .05, t_v + .25, t_e, t_e + .3)
            if a > 0:
                c.drawCircle(x0 + 26, y0, lerp(150, 86, a), ink(HOT, a, 8))
                tag(c, "выхлоп", x0 + 40, y0 + 176, t, t_v, t_e + .3, size=58, col=HOT)
            a = pulse(t, t_g + .1, t_g + .3, t_sa + .95, t_sa + 1.2)
            if a > 0:
                x, y = 860, 560
                b = 1 + .05 * math.sin(t * 12)
                c.save()
                c.translate(x, y)
                c.scale(b * a, b * a)
                c.drawPath(blob([(0, -92), (30, -60), (92, 50), (84, 74), (-84, 74), (-92, 50), (-30, -60)], 6), ink("#ff6a50"))
                c.drawPath(blob([(0, -92), (30, -60), (92, 50), (84, 74), (-84, 74), (-92, 50), (-30, -60)], 6), ink("#ffffff", 1, 7))
                text(c, "!", 0, 58, font(BB, 128), "#ffffff")
                c.restore()
            tick_(c, 860, 560, 84, t, t_sa + 1.35, w=22)
        S.vec(an)
        S.glow(200, 240, 1500, "#ffdca0", .14, 1.4)
    return draw_


# ---------- 5. Десять минут в час ----------
def cabin(E, seed=4, k=452, ox=590, oy=1470, kind="night", rec=12., lk=1.):
    cam = Cam(0, 0, k, ox=ox, oy=oy)
    fd = Field(kind, oy - 40, seed, YH=cam(0, 1.12)[1], poles=False)
    ca = Auto(cam, NL, INL, lampx(cam, lk * .52, 1.9), cut=True)
    dr = bake(lambda c: drift(c, cam, .30, 3, FLD["night"]["snow"][:2]), None, box=(-MX, cam(0, .55)[1], W + MX, H + MY))
    return cam, fd, ca, dr


@F8.shot(pre=.5, post=1.2, tr=.7, how="mix", y=1680, hot=("десять", "минут", "палец"), grade=dict(vig=.40, sat=1.08, bloom=.5))
def heat(E):
    cam, fd, ca, dr = cabin(E, 6)
    k = cam.k
    t_v, t_10, t_ch, t_p, t_o, t_pa, t_g, t_ve = E.w("включай"), E.w("десять"), E.w("час"), E.w("приоткрой"), E.w("окно"), E.w("палец"), E.w("где"), E.w("ветра")
    on = lambda t: seg(t, t_v + .05, t_v + .25)

    def fn(t):
        s = .006 * math.sin(t * 47) * (1 - on(t))
        a = sit("cold", chest=(-.03 + s, .54), head=(-.01 + s, .77), hr=(.20, .56), hl=(.12, .54))
        b = sit("focus", hr=(.66, .52), hl=(.30, .42), chest=(.0, .55), head=(.02, .785), tilt=-6, lx=.8, ly=-.2)
        w = sit("smile", hr=(.50, .62), hl=(.46, .54), chest=(-.03, .55), head=(-.01, .785), tilt=2)
        c_ = sit("smile", hr=(.16, 1.00), hl=(.40, .46), chest=(-.05, .55), head=(-.05, .79), tilt=10, ly=.7)
        p = keys(t, (t_v - .35, a), (t_v, b), (t_v + .25, b), (t_v + .6, w), (t_p - .1, w), (t_p + .3, c_), (99, c_))
        j = 1.6 * math.sin(t * 90) * on(t)
        return alive(dict(p, x=cam(-.14, 0)[0], y=cam(0, .52)[1] + j, pack=False), t, 4)
    E.sfx("amb_howl", 0, -14, dur=E.d + 1, fade=(.5, .7))
    E.sfx("ratchet", t_v - .1, -9, dur=.3)
    E.sfx("engine", t_v + .05, -8, dur=E.d - t_v + .6, fade=(.15, .7))
    E.sfx("pop", t_10 - .2, -15)
    E.sfx("servo", t_p + .1, -13, dur=.8) if False else E.sfx("ratchet", t_p + .15, -13, dur=.6, rate=.7)
    E.sfx("amb_wind", t_p + .3, -14, dur=E.d - t_p + .6, fade=(.4, .7))

    def over(c, t):
        def ck(c):
            x, y, r = 160, 160, 124
            c.drawCircle(x, y, r, ink("#f6fafc"))
            u = seg(t, t_10, t_10 + .8, eio)
            q = skia.Path()
            q.moveTo(x, y)
            q.arcTo(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), -90, 60 * u + .01, False)
            q.close()
            c.drawPath(q, ink("#ff8a2a"))
            c.drawCircle(x, y, r, ink(HOT, 1, 12))
            for i in range(12):
                a = i * math.pi / 6
                c.drawLine(x + math.cos(a) * r * .76, y + math.sin(a) * r * .76, x + math.cos(a) * r * .87, y + math.sin(a) * r * .87, ink("#0c2a52", .9, 7))
            a = math.radians(60 * u)
            c.drawLine(x, y, x + math.sin(a) * r * .70, y - math.cos(a) * r * .70, ink("#0c2a52", 1, 9))
            c.drawCircle(x, y, 11, ink("#d8573a"))
            text(c, "10 минут", x, 336, font(BB, 50), HOT, seg(t, t_10, t_10 + .2))
        card(c, 60, 300, 320, 370, t, t_10 - .25, 99, ck)

        def wn(c):
            c.save()
            c.clipRect(skia.Rect.MakeWH(420, 370))
            c.drawRect(skia.Rect.MakeLTRB(0, 0, 420, 78), ink("#e9eff4"))
            c.drawRect(skia.Rect.MakeLTRB(0, 66, 420, 80), ink("#2b343c"))
            g = 62 * seg(t, t_o - .1, t_pa + .1, eio)
            c.drawRect(skia.Rect.MakeLTRB(0, 80 + g, 420, 370), ink("#7fb4d6", .55))
            c.drawLine(0, 80 + g, 420, 80 + g, ink("#e6f4ff", 1, 8))
            for i in range(4):
                c.drawLine(60 + i * 90, 370, 150 + i * 90, 110 + g, ink("#ffffff", .22, 16))
            v = seg(t, t_pa - .35, t_pa + .05, eo)
            if v > 0:                                  # палец в щели
                y = 80 + g / 2
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(420 - 250 * v, y - 26, 460, y + 26), 26, 26), ink("#000", shader=lin((0, y - 26), (0, y + 26), ["#ffd9b8", "#f0b58e", "#c98662"])))
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(420 - 244 * v, y - 17, 420 - 204 * v, y + 9), 11, 11), ink("#fff0e2", .9))
            for i in range(3):                         # воздух
                z = (t * .8 + i / 3) % 1
                if g > 30:
                    c.drawPath(poly(cr([(40 + i * 40, 70 + g * .5 + 120 * z - 30), (60 + i * 40, 90 + g * .5 + 120 * z), (44 + i * 40, 112 + g * .5 + 120 * z)], 5), False), ink("#dff4ff", .9 * math.sin(math.pi * z), 7))
            c.restore()
        card(c, 560, 300, 460, 370, t, t_o - .3, t_g + .05, wn)

        def sd(c):                                     # с подветренной стороны
            car_top(c, 230, 205, 128, 0)
            for i in range(4):
                z = (t * 1.1 + i * .27) % 1
                x = 90 + i * 92
                a = seg(t, t_g, t_g + .3) * math.sin(math.pi * z)
                arrow(c, [(x - 16, -6 + 66 * z), (x + 10, 62 + 66 * z)], 1, 9, "#a9d8ff", a)
            u = seg(t, t_ve - .25, t_ve + .05)
            if u > 0:
                c.drawLine(180, 256, 236, 256, ink(HOT, u, 15))
                tick_(c, 262, 318, 34, t, t_ve - .1, w=12)
        card(c, 560, 300, 460, 370, t, t_g - .08, 99, sd)
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (0, -10, 1.0, 0), (6, 0, 1.05, 0), seed=8))
        fd.back(S, t)
        blizzard(S, t, .7, -760, 240, 5)
        o = on(t)
        fl = lerp(.62, 1.0, o) * flick(t, k=.03)
        sx = 1.5 * math.sin(t * 83) * o

        def ppl(c):
            owl(c, *cam(-1.16, .68), .50 * k, look=(.9, .1), lid=max(.3, owl_blink(t)), wear=scarf_owl(), sq=1 + .02 * math.sin(t * 2) + .008 * math.sin(t * 90) * o)
            draw(c, t, fn, k * .98, fit="snow", scarf=False)
        ca.draw(S, t, ppl, fl=fl, sx=sx)
        S.glow(*cam(-.35, 1.36), 1.0 * k, "#ffb860", .11 * fl, 1.8)
        if o > 0:                                      # тёплый воздух из печки
            def hw(c):
                for i in range(6):
                    r = random.Random(i)
                    v = (t * .55 + r.random()) % 1
                    y = .94 + .06 * i * (1 if i % 2 else -1) * .9
                    Q = [cam(.66 - s * 1.0, y + .10 * s + .025 * math.sin(s * 12 - t * 6 + i)) for s in np.linspace(clamp(v - .22), clamp(v), 11)]
                    c.drawPath(poly(cr(Q, 3), False), ink("#ff9a3a", .85 * o * math.sin(math.pi * v), 9))
            S.vec(hw)
            S.glow(*cam(.55, .92), .55 * k, "#ff8a30", .26 * o, 1.8)
        S.put(dr, 1)
        keep(S, cam, lambda: blizzard(S, t, .9, -900, 230, 9))
        wa = seg(t, t_g - .1, t_g + .3)
        if wa > 0:                                     # ветер с другой стороны
            for i in range(4):
                y = 800 + i * 92
                S.vec(lambda c: arrow(c, [(-40 + 24 * math.sin(t * 5 + i), y), (120 + 24 * math.sin(t * 5 + i), y + 6)], wa, 9, "#bfe4ff", .9)) if False else None
    return draw_


# ---------- 6. Красная тряпка ----------
@F8.shot(pre=.5, post=1.3, tr=.7, how="snow", y=1660, hot=("красную", "тряпку", "белом", "видно"), grade=dict(vig=.18, sat=1.10, bloom=.38))
def flag(E):
    G, k = 1290, 262
    fd = Field("white", G, 9, YH=1010)
    L = Light(((.98, 1.0, 1.03), (.86, .92, 1.0)), rim=[(4, 4, (1, 1, 1), .3, 2)])
    cam = Cam(0, 0, k, ox=520, oy=G + 36)
    ca = Auto(cam, L, Light(((.80, .80, .84), (.62, .62, .68))), (), cut=False, col="#f6f9fb", sh="#c6d3df")
    dr = bake(lambda c: drift(c, cam, .42, 3, FLD["white"]["snow"][:2]), None)
    t_a, t_p, t_k, t_t, t_b, t_n, t_v = E.w("антенну"), E.w("привяжи"), E.w("красную"), E.w("тряпку"), E.w("белую"), E.w("не"), E.w("видно")
    ax, ay = cam(.905, 1.93)
    tie = lambda t: seg(t, t_k - .1, t_t + .1)

    def fn(t):
        s = math.sin(t * 15) * (t_p - .1 < t < t_t + .1)
        rch = pulse(t, t_a - .25, t_a + .15, t_t + .25, t_t + .6)
        a = pose("focus", hip=(-.26, .30), chest=(.02, .62), head=(.10, .84), hr=(.60, 1.03 + .02 * s), hl=(.56, .96 - .02 * s), tilt=6, lx=.9, ly=.7)
        b = pose("smile", hip=(-.46, .22), chest=(-.36, .48), head=(-.34, .70), hr=(-.10, .44), hl=(-.20, .40), tilt=2, lx=.7)
        p = keys(rch, (0, b), (1, a))
        return alive(dict(p, x=cam(.24, 0)[0], y=cam(0, .86)[1], pack=False), t, 4)
    E.sfx("amb_howl", 0, -10, dur=E.d + 1, fade=(.5, .7))
    E.sfx("rope_creak", t_p + .1, -14, rate=1.5)
    E.sfx("amb_sail", t_t - .1, -7, dur=E.d - t_t + 1, fade=(.2, .7))
    E.sfx("whoosh_l", t_b - .1, -12, rate=.7)
    E.sfx("owl_hoot", t_v + .5, -14, pan=-.2)
    wh = lambda t: seg(t, t_b - .1, t_n + .25, eio)

    def draw_(S, t):
        S.begin(t, Cam2(lerp(-20, 70, seg(t, 0, t_t)) + 5 * wob(t, 1, .2), lerp(60, 110, seg(t, 0, t_t)) - 60 * wh(t) + 5 * wob(t, 2, .2), lerp(1.12, 1.24, seg(t, 0, t_t, eio)) - .12 * wh(t)))
        fd.back(S, t)
        blizzard(S, t, .7, -760, 240, 5)
        lean = seg(t, t_a - .3, t_a + .1) * (1 - seg(t, t_t + .3, t_t + .65))
        if lean < .02:
            ca.draw(S, t, lambda c: (owl(c, *cam(-1.22, .90), .50 * k, look=(1, .1), lid=max(.25, owl_blink(t))), draw(c, t, lambda q: alive(dict(sit("smile"), x=cam(-.12, 0)[0], y=cam(0, .52)[1], pack=False), q, 3), k * .98, fit="snow", scarf=False)))
        else:
            ca.draw(S, t, lambda c: owl(c, *cam(-1.22, .90), .50 * k, look=(1, .1), lid=max(.25, owl_blink(t))))

            def lm(c):                                 # высунулся по пояс
                c.save()
                c.clipRect(skia.Rect.MakeLTRB(-MX, -MY, W + MX, cam(0, 1.075)[1]))
                draw(c, t, fn, k * 1.05, fit="snow", scarf=False)
                c.restore()
            S.dyn(lm, L, (cam(-.6, 0)[0], cam(0, 2.3)[1], cam(1.35, 0)[0], cam(0, 1.0)[1]))
        S.put(dr, 1)
        blizzard(S, t, 1.0 + .8 * wh(t), -900, 260, 9)
        w = wh(t)
        if w > 0:                                      # всё белое
            S.vec(lambda c: c.drawRect(skia.Rect.MakeLTRB(-MX, -MY, W + MX, H + MY), ink("#f3f7fa", .90 * w)))
            r = random.Random(3)
            b = 1 - owl_blink(t * 1.3)
            q = seg(t, t_n, t_v) * w
            if q > 0:                                  # только совиные глаза
                x, y = cam(-1.22, 1.27)
                S.vec(lambda c: [(c.drawCircle(x + d, y, 13, ink("#ffb52a", q)), c.drawCircle(x + d + 3, y, 6, ink("#1a1410", q))) if b > .3 else c.drawLine(x + d - 11, y, x + d + 11, y, ink("#8a6a3a", q, 4)) for d in (-17, 17)])
        a = seg(t, t_a - .2, t_a + .2)
        sw = 5 * math.sin(t * 8)
        if w > 0:
            S.vec(lambda c: c.drawLine(*cam(.98, 1.04), ax + sw * .4, ay - 24, ink("#4a545e", .5 * w, 4)))
        u = tie(t)
        if u > 0:
            S.dyn(lambda c: rag(c, ax + sw * .4, ay, lerp(40, 128, u) * (1 + .22 * w), t, u=.35 + .65 * u), Light(((1.05, 1.02, 1.02), (.96, .92, .92))), (ax - 220, ay - 90, ax + 40, ay + 130))
        if w > .5:
            snow_(S, t, 70, 12, (160, 420), (1.4, 5), -900, (.3, .7), (.80, .86, .92), 20)
    return draw_


# ---------- 7. Хлопай, топай, пой ----------
@F8.shot(pre=.5, post=1.2, tr=.7, how="snow", y=1690, hot=("хлопай", "топай", "пой", "не"), grade=dict(vig=.40, sat=1.10, bloom=.5))
def sing(E):
    cam, fd, ca, dr = cabin(E, 7)
    k = cam.k
    t_p, t_h, t_t, t_po, t_s, t_n, t_pe = E.w("полчаса"), E.w("хлопай"), E.w("топай"), E.w("пой"), E.w("сова"), E.w("не"), E.w("петь")
    bt = 2 * math.pi * 2.6
    sg = lambda t: seg(t, t_po - .08, t_po + .1) * (1 - seg(t, t_pe + .15, t_pe + .35))

    def fn(t):
        cl = seg(t, t_h - .12, t_h + .05) * (1 - seg(t, t_pe + .2, t_pe + .4))
        st = seg(t, t_t - .1, t_t + .05) * (1 - seg(t, t_pe + .2, t_pe + .4))
        s = math.sin((t - t_h) * bt)
        o = max(0, s)
        g = sg(t)
        a = sit("calm")
        m = "grin" if g < .5 else "grin"
        b = sit(m, hr=(.34 + .10 * o, .74 + .05 * o), hl=(.24 - .14 * o, .72 + .05 * o), fl=(.50, -.06 + .15 * st * max(0, s)), fr=(.56, -.04 + .15 * st * max(0, -s)), chest=(-.06, .55 + .015 * abs(s)), head=(-.05, .785 + .02 * abs(s)), tilt=8 * math.sin((t - t_h) * bt / 2) + 10 * g, ly=.6 * g)
        if g > 0:
            b.update(op=g * (.55 + .45 * abs(math.sin(t * 8.2))), eye=lerp(1, .15, g))
        sh = sit("wow", hr=(.30, .46), hl=(.26, .42), tilt=-2, lx=-1, ly=.1)
        p = keys(cl, (0, a if t < t_h else sh), (1, b))
        return alive(dict(p, x=cam(-.12, 0)[0], y=cam(0, .52)[1], pack=False), t, 4)
    E.sfx("amb_howl", 0, -16, dur=E.d + 1, fade=(.5, .7))
    T = 1 / 2.6
    i = 0
    while t_h + i * T < t_pe + .2:
        x = t_h + i * T
        E.sfx("snip", x, -8, rate=.55) if False else E.sfx("wood_tick", x, -8, rate=.8)
        if x > t_t - .05:
            E.sfx("thump", x + T / 2, -12, rate=1.4)
        i += 1
    E.sfx("pop", t_s + .1, -15)
    E.sfx("owl_hoot", t_n - .1, -10, pan=-.4, rate=1.15)

    def over(c, t):
        def ck(c):
            clock(c, 150, 150, 116, 30 * seg(t, .4, t_p + .1, eio))
            text(c, "30 мин", 150, 322, font(BB, 50), HOT, seg(t, t_p - .3, t_p))
        card(c, 60, 300, 300, 350, t, .35, t_s - .1, ck)
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (0, -10, 1.0, 0), (-10, 0, 1.06, 0), seed=9))
        fd.back(S, t)
        blizzard(S, t, .7, -760, 240, 5)
        g = sg(t)
        fl = flick(t, k=.03)
        bj = 3 * abs(math.sin((t - t_t) * bt / 2)) * seg(t, t_t, t_t + .1) * (1 - seg(t, t_pe + .2, t_pe + .4))
        u = seg(t, t_s - .05, t_s + .25)
        sf = g * (.5 + .5 * math.sin(t * 30))

        def ppl(c):
            sq = g * (1 - .3 * u)
            owl(c, *cam(-1.16, .68), .52 * k, look=(.9, 0), lid=lerp(max(.3, owl_blink(t)), .9 if sq > .3 else .4, g), sleep=.75 * g * (1 - u), wing=(.92 * g * (1 - u) + .15 * u, .92 * g * (1 - u) + .72 * u), tilt=5 * g * math.sin(t * 9), sq=1 - .06 * g + .02 * math.sin(t * 2), wear=lambda c, T, s, z: muffs(c, T, s, z, u))
            if u > 0:                                  # табличка «не петь»
                x, y = cam(-.66, 1.30)
                y += 120 * (1 - back(u, 1.4))
                c.save()
                c.translate(x, y)
                c.rotate(5 * math.sin(t * 6))
                c.drawLine(-18, 66, -44, 160, ink("#8a5e3a", 1, 12))
                c.drawCircle(0, 0, 74, ink("#ffffff"))
                note(c, -14, 26, 64, "#1c2733", b=True)
                c.drawCircle(0, 0, 74, ink("#e2402e", 1, 13))
                c.drawLine(-50, -50, 50, 50, ink("#e2402e", 1, 13))
                c.restore()
            draw(c, t, fn, k * .98, fit="snow", scarf=False)
        ca.draw(S, t, ppl, fl=fl, sx=bj * math.sin(t * 40) * .5)
        S.glow(*cam(-.35, 1.36), 1.0 * k, "#ffb860", .11 * fl, 1.8)
        if g > 0 or t > t_po:                           # ноты
            def nt(c):
                for i in range(7):
                    t0 = t_po + i * .32
                    v = (t - t0) / 1.5
                    if 0 < v < 1 and t0 < t_pe + .1:
                        x = cam(.20 + .10 * (i % 3), 0)[0] + 150 * v + 30 * math.sin(v * 6 + i)
                        y = cam(0, 1.36)[1] - 330 * v
                        note(c, x, y, 62 + 8 * (i % 3), [HOT, "#ff8a6a", "#8fe0ff"][i % 3], math.sin(math.pi * min(1, v * 1.1)), b=i % 2 == 0)
                a = pulse(t, t_h - .05, t_h + .08, t_t + .1, t_t + .3)
                if a > 0:                              # хлопки
                    p = {**P0, **fn(t)}
                    h = (hand(p, k) + hand(p, k, "hl")) / 2
                    q = max(0, -math.sin((t - t_h) * bt))
                    for j in range(5):
                        an_ = -2.5 + j * .47
                        c.drawLine(h[0] + math.cos(an_) * 44, h[1] + math.sin(an_) * 44, h[0] + math.cos(an_) * (44 + 34 * q), h[1] + math.sin(an_) * (44 + 34 * q), ink("#fff2c4", a * q, 8))
            S.vec(nt)
        S.put(dr, 1)
        keep(S, cam, lambda: blizzard(S, t, .9, -900, 230, 9))
    return draw_


def muffs(c, T, s, z, u):
    """Наушники на сове."""
    if z == 1 and u > 0:
        a = back(clamp(u), 1.3)
        o = .5 * (1 - a)
        c.drawPath(poly(cr([T(-.36, .74 + o), T(-.30, 1.0 + o), T(0, 1.10 + o), T(.30, 1.0 + o), T(.36, .74 + o)], 7), False), ink("#c8402e", 1, .06 * s))
        for d in (-1, 1):
            x, y = T(d * .37, .70 + o)
            c.drawCircle(x, y, .135 * s, ink("#000", shader=lin((x - .1 * s, y - .1 * s), (x + .1 * s, y + .12 * s), ["#ff7a5a", "#d8442e", "#8a2418"])))


# ---------- 8. Сова ночью не спит ----------
@F8.shot(pre=.6, post=1.5, tr=.7, how="mix", y=1690, hot=("очереди", "сова", "не", "спит"), grade=dict(vig=.50, sat=1.08, bloom=.6, bth=.62))
def watch(E):
    cam, fd, ca, dr = cabin(E, 8, lk=.55)
    k = cam.k
    t_o, t_t, t_p, t_s, t_n, t_ne, t_sp = E.w("очереди"), E.w("тут"), E.w("повезло"), E.w("сова"), E.w("ночью"), E.w("не"), E.w("спит")
    E.sfx("amb_howl", 0, -13, dur=E.d + 1, fade=(.6, .8))
    E.sfx("yawn", t_o - .5, -17)
    E.sfx("owl_hoot", t_n + .1, -9)
    E.sfx("blip_eye", t_s + .02, -12)
    E.sfx("rope_creak", t_ne - .1, -17, rate=1.6)
    OX, OY = .36, .86

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (-10, -10, 1.0, 0), (24, -20, 1.08, 0), seed=10))
        fd.back(S, t, tint=(.80, .86, .95))
        blizzard(S, t, .6, -700, 220, 5)
        e = seg(t, t_s - .05, t_s + .15)
        dm = 1 - .55 * seg(t, t_t - .4, t_s)
        fl = flick(t, k=.03) * dm
        sl = seg(t, t_o - .2, t_o + .3)
        yw = pulse(t, .3, .6, t_o - .3, t_o - .05)
        tr = t_ne - .05                                 # голова кругом
        a = clamp((t - tr) / .9)
        tn = math.sin(t * 1.5) * .5 * e if not 0 < a < 1 else None
        x, y = cam(OX, OY)

        def ppl(c):
            c.save()
            c.translate(*cam(-.86, 1.02))
            c.rotate(17)
            lying(c, t, k * .92, 0, 0, mood="smile", eye=lerp(.7 * blink(t, 3), 0, max(sl, yw)), op=.9 * yw, smile=.7 * (1 - yw), hl=(.10, .86), hr=(.12, .90), fit="snow", blanket=("#c9604a", "#a8402f", "#6d2519"), pil=True, pillow="#efe3c8", br=1 + .5 * sl)
            c.restore()
            q = tn if tn is not None else (lerp(0, 1, a * 4) if a < .25 else (lerp(-1, 0, (a - .75) * 4) if a > .75 else 0))
            owl(c, x, y, .56 * k, look=(math.sin(t * 1.5) * .9, .05), turn=q, lid=lerp(max(.4, owl_blink(t)), 0, e), sq=1 + .02 * math.sin(t * 2), wear=(lambda c, T, s, z: nape(c, T, s, z)) if .25 <= a <= .75 else None)
        ca.draw(S, t, ppl, fl=fl, rec=58)
        S.glow(*cam(-.35, 1.36), 1.0 * k, "#ffb860", .16 * fl, 1.8)
        if e > 0 and not .2 < a < .8:                    # взгляд-прожектор
            ey = cam(0, OY + .56 * .72)[1]
            d = math.sin(t * .9) * .10
            for s_ in (-1, 1):
                S.glow(x + s_ * .075 * k, ey, 74, "#ffcf50", .75 * e, 1.7)
            x1, y1 = x + 34, ey
            L_1 = 760

            def bm(c):
                P = [(x1, y1 - 10), (x1 + L_1, y1 - 170 + 500 * d), (x1 + L_1, y1 + 130 + 500 * d), (x1, y1 + 12)]
                c.drawPath(poly(P), ink("#000", .34 * e, shader=lin((x1, 0), (x1 + L_1, 0), ["#ffe08a", "#ffe08a", "#ffe08a"], [0, .4, 1], [.95, .45, 0]), blur=10))
            S.vec(bm)
        S.put(dr, 1)
        keep(S, cam, lambda: blizzard(S, t, .9, -900, 230, 9))
        S.vec(lambda c: zzz(c, t, *cam(-.86, 1.36), t_o + .2, 1.1))
    return draw_


def nape(c, T, s, z):
    """Затылок совы."""
    if z == 1:
        P = [T(-.33, .60), T(-.36, .80), T(-.34, 1.02), T(-.16, .95), T(0, .97), T(.16, .95), T(.34, 1.02), T(.36, .80), T(.33, .60), T(0, .50)]
        c.drawPath(blob(P), ink("#000", shader=lin(T(-.3, 1.0), T(.3, .5), ["#a37c5a", "#7d5b3e", "#5a3f2a"])))
        for i in range(3):
            for j in range(-2 + i % 2, 3):
                x, y = T(j * .12 - .06 * (i % 2), .86 - .11 * i)
                c.drawPath(poly(cr([(x - .045 * s, y), (x, y + .04 * s), (x + .045 * s, y)], 5), False), ink("#4a3322", .8, .018 * s))


# ---------- 9. Жёлтый огонёк ----------
@F8.shot(pre=.8, post=3.0, tr=1.1, how="mix", y=1660, hot=("желтый", "огонек", "спи"), grade=dict(vig=.40, sat=1.08, bloom=.55, bth=.66))
def rescue(E):
    G, k = 1300, 262
    fn_, fd = Field("night", G, 3, YH=1000, stars=120), Field("dawn", G, 3, YH=1000)
    LD = Light(((.94, .82, .88), (.70, .62, .78)), sun=(.8, -.4, (1, .74, .52), .26), rim=[(4, 4, (1, .80, .62), .6, 2)])
    cam = Cam(0, 0, k, ox=500, oy=G + 40)
    ca = Auto(cam, LD, INL, lampx(cam, .7), cut=True)
    dr = bake(lambda c: drift(c, cam, .52, 3, FLD["dawn"]["snow"][:2]), None)
    t_u, t_v, t_st, t_vd, t_m, t_z, t_og, t_e, t_t, t_mo, t_s = E.w("утро"), E.w("ветер"), E.w("стихнет"), E.w("вдалеке"), E.w("мигнет"), E.w("желтый"), E.w("огонек"), E.w("это"), E.w("теперь"), E.w("можно"), E.w("спи")
    w = lambda t: 1 - seg(t, t_v, t_st + .7)
    dn = lambda t: seg(t, .1, t_vd + .3)
    E.sfx("amb_howl", 0, -10, dur=t_st + .8, fade=(.6, 1.4))
    E.sfx("amb_wind", t_st, -20, dur=E.d - t_st + 1, fade=(1, 2.2))
    E.sfx("shine", t_m, -14, pan=.6)
    E.sfx("engine", t_og, -25, dur=E.d - t_og + 1, fade=(2., 2.2), rate=.65, pan=.6)
    E.sfx("yawn", t_t - .2, -18)
    ay = cam(0, 1.93)[1]

    def draw_(S, t):
        S.begin(t, Cam2(5 * wob(t, 1, .1) + lerp(20, 0, seg(t, .5, t_t)), lerp(20, 70, seg(t, t_e, E.d - .5)) + 5 * wob(t, 2, .1), lerp(1.0, 1.05, seg(t, 0, t_e)) + .18 * seg(t, t_e - .1, E.d - .4, eio)))
        d = dn(t)
        fn_.back(S, t)
        fd.back(S, t, d)
        S.glow(760, 1000, 620, "#ffb070", .50 * d, 1.7, .12, ey=.5)
        # огонёк на дороге
        u = seg(t, t_m - .1, E.d, lambda x: x)
        bx, by = lerp(930, 850, u), lerp(1012, 1066, u ** 1.3)
        s = lerp(.35, 1.25, u)
        on = seg(t, t_m - .1, t_m + .1)
        if on > 0:
            b = .30 + .70 * max(0, math.sin((t - t_m) * 5.2 + .8)) ** 1.4

            def tk(c):
                c.save()
                c.translate(bx, by)
                c.scale(s, s)
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-30, -58, 30, -4), 6, 6), ink("#e8862a", on))
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-23, -50, 23, -28), 4, 4), ink("#2d4a62", on))
                c.drawPath(poly([(-44, -16), (44, -16), (50, 4), (-50, 4)]), ink("#e2b03a", on))
                for q in (-17, 17):
                    c.drawCircle(q, -20, 5, ink("#fff6d0", on))
                c.drawRect(skia.Rect.MakeLTRB(-7, -68, 7, -58), ink("#ffcf4a", on))
                c.restore()
            S.vec(tk)
            S.glow(bx, by - 64 * s, 240 * (.6 + .5 * s), "#ffb51e", .95 * b * on, 1.7)
            S.glow(bx, by - 64 * s, 46 * (.6 + .5 * s), "#fff0b0", 1.0 * b * on, 1.4)
            S.glow(bx, by + 46, 300, "#ffb51e", .30 * b * on, 1.8, ey=.25)
        blizzard(S, t, .7 * w(t), -760, 240, 5) if w(t) > .02 else None
        fl = flick(t, k=.03) * (1 - .4 * seg(t, t_mo, t_s + 1.2))
        os_ = seg(t, t_t, t_mo + .5)
        ha = pulse(t, t_m, t_m + .15, t_e + .3, t_e + .7)

        def ppl(c):
            c.save()
            c.translate(*cam(-.86, 1.02))
            c.rotate(17)
            lying(c, t, k * .92, 0, 0, mood="sleep", eye=0, hl=(.10, .86), hr=(.12, .90), fit="snow", blanket=("#c9604a", "#a8402f", "#6d2519"), pil=True, pillow="#efe3c8", br=1.4)
            c.restore()
            owl(c, *cam(.36, .86), .56 * k, look=(1, .1), lid=lerp(.0 if ha > .3 else .25, .6, os_), sleep=os_, wing=.30 * ha, sq=1 + .05 * ha + .02 * math.sin(t * 1.6), tilt=-6 * os_ + 3 * math.sin(t * .7) * os_)
        ca.draw(S, t, ppl, fl=fl, rec=58)
        S.glow(*cam(-.35, 1.36), 1.0 * k, "#ffb860", .16 * fl, 1.8)
        ax = cam(.905, 0)[0]
        W_ = w(t)
        S.dyn(lambda c: rag(c, ax, ay, 122, t * lerp(.35, 1, W_), u=lerp(.42, 1, W_)), LD, (ax - 170, ay - 70, ax + 30, ay + 120))
        S.put(dr, 1)
        fd.sn.glints(S, t, .8 * d)
        if W_ > .02:
            blizzard(S, t, 1.0 * W_, -900, 260, 9)
        if W_ < .7:
            snow_(S, t, int(46 * (1 - W_)), 14, (26, 70), (1.4, 4), -20, (.3, .8), (1, .97, .97), 26)
        S.vec(lambda c: (zzz(c, t, *cam(-.80, 1.42), .5, .7), zzz(c, t, *cam(.42, 1.56), t_s + .3, .6)))
        end_fade(S, E, t)
    return draw_


if __name__ == "__main__":
    main(F8)
