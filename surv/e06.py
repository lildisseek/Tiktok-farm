"""Серия 6 «Укрытие в пустыне»."""
from desert import *

F6 = mk(6, "pustynya", "Укрытие в пустыне", music=dict(key=-1, bpm=80, seed=6, form="ABCB", lead="kalimba", arp="dulcimer"), cover=(9, 2.6, ["УКРЫТИЕ", "В ПУСТЫНЕ"], 390, dict(sub=95, size=140, cam=(0, 60, .92))))
FEN = dict(col="#f0cc94", sh="#c8945c", ears=1.)


# ---------- 1. Кто днём спит ----------
@F6.shot(pre=.5, post=1.3, y=1600, hot=("сорок", "три", "градуса", "шестьдесят", "спит"), grade=dict(vig=.30, sat=1.10, bloom=.5))
def hook(E):
    YH, G, DY = 860, 1290, 640
    ds = Desert("day", YH, 3)
    k = 300
    f = lambda x: G + 14 * math.sin(x * .006 + .5) + 4 * math.sin(x * .023)
    P = DES["day"]["sand"]
    TU = cr([(930, G - 30), (925, 1400), (965, 1520), (900, 1650), (760, 1770), (600, 1810)], 14)
    CH = (520, 1810, 285, 150)

    def den(c, d=0, col=None, a=1.):
        """Нора: лаз и спальня."""
        q = ink(col, a, 128 + d * 2)
        c.drawPath(poly(TU, False), q)
        x, y, rx, ry = CH
        c.drawPath(blob([(x - rx - d, y + 10), (x - rx * .7 - d * .7, y - ry * .8 - d * .7), (x, y - ry - d), (x + rx * .75 + d * .7, y - ry * .75 - d * .7), (x + rx + d, y + 20), (x + rx * .7, y + ry * .72 + d), (x - rx * .7, y + ry * .72 + d)]), ink(col, a))

    def gr(c):
        sand(c, f, P, 6, y1=1470, shells=False)
        b = poly([(x, 1430 + 16 * math.sin(x * .008)) for x in range(-MX - 40, W + MX + 60, 14)] + [(W + MX + 60, 2900), (-MX - 40, 2900)])
        c.drawPath(b, ink("#000", shader=lin((0, 1420), (0, 2700), [P[2], "#9a6234", "#6d4224", "#46291a"], [0, .2, .6, 1])))
        r = random.Random(5)
        for i in range(11):
            y = 1470 + i * 105
            c.drawPath(poly(cr([(x, y + 22 * math.sin(x * .007 + i * 1.7)) for x in range(-MX - 40, W + MX + 90, 90)], 5), False), ink(r.choice(["#7d4c2a", "#c98f50", "#5a351e"]), .34, r.uniform(8, 24), blur=3))
        for _ in range(38):
            stone_(c, r.uniform(-MX, W + MX), r.uniform(1480, 2560), r.uniform(9, 34), r.randrange(99), "#a87a52")
        for _ in range(700):
            c.drawCircle(r.uniform(-MX, W + MX), r.uniform(1420, 2600), r.uniform(1, 3), ink(r.choice(["#e8b46e", "#4a2c1a"]), .5))
        c.save()
        c.clipPath(poly([(x, f(x) + 3) for x in range(-MX - 40, W + MX + 60, 14)] + [(W + MX + 60, 2900), (-MX - 40, 2900)]), skia.ClipOp.kIntersect, True)
        den(c, 16, "#4a2c1a", .55)
        den(c, 0, "#3a2216")
        c.restore()
        c.save()
        x, y, rx, ry = CH
        c.drawOval(skia.Rect.MakeLTRB(x - rx * .9, y - ry * .75, x + rx * .9, y + ry * .8), ink("#6a4128", .75, blur=36))
        for i in range(5):
            c.drawPath(poly(cr([(x - rx * .8, y - ry * .3 + i * 34), (x, y - ry * .45 + i * 38), (x + rx * .8, y - ry * .3 + i * 34)], 8), False), ink("#8a5a38", .22, 5))
        c.drawPath(blob([(x - rx * .74, y + ry * .74), (x - rx * .4, y + ry * .60), (x + rx * .3, y + ry * .62), (x + rx * .72, y + ry * .74), (x, y + ry * .84)]), ink("#c08a55"))
        for i in range(60):
            X = x + r.uniform(-.66, .6) * rx
            c.drawLine(X, y + ry * r.uniform(.60, .74), X + r.uniform(-34, 34), y + ry * r.uniform(.56, .74), ink(r.choice(["#e0b878", "#a87844", "#d0a060"]), .95, 4))
        c.restore()
        for q in ([(770, f(770) + 8), (812, G - 12), (846, G - 13), (866, G + 8), (868, G + 44), (820, G + 34)], [(1096, f(1096) + 8), (1052, G - 18), (1016, G - 18), (996, G + 4), (992, G + 42), (1040, G + 34)]):
            c.drawPath(blob(q), ink("#000", shader=lin((0, G - 24), (0, G + 40), [mul(P[0], 1.08), P[1]])))
    g = bake(gr, DAY_.but(rim=[], sun=None), box=(-MX, G - 90, W + MX, H + MY + DY + 60))
    t_43, t_p, t_60, t_v, t_k, t_s = E.w("сорок"), E.w("песок"), E.w("шестьдесят"), E.w("в", 1), E.w("кто"), E.w("спит")
    X = 470

    def fn(t):
        a = walkto(t, -230, X, -.5, t_p + .05, 0, k, sp=.80, mood="cold")
        s = math.sin(t * 10.5)
        h = pose("scared", hip=(0, .63), chest=(0, 1.045), head=(.02 + .02 * s, 1.27), hl=(-.36, .98 + .10 * s), hr=(.38, .98 - .10 * s), fl=(-.10, .19 * max(0, s)), fr=(.10, .19 * max(0, -s)), tilt=5 * s, ly=1)
        p = a if t < t_p + .05 else keys(t, (t_p + .05, a), (t_p + .35, pose("focus", hip=(-.02, .60), chest=(.02, 1.01), head=(.05, 1.22), tilt=-14, ly=-1)), (t_60 - .12, pose("wow", tilt=-8, ly=-1)), (t_60 + .1, h), (99, h))
        j = 13 * abs(math.sin(t * 10.5)) * seg(t, t_60 - .1, t_60 + .1)
        x = p.get("x", X) if t < t_p + .05 else X
        return alive(dict(p, x=x, y=f(x) + 4 - j, pack=False), t, 3)
    steps(E, "step_sand", -230, X, -.5, t_p + .05, k, .80, gain=-9)
    for i in range(12):
        x = t_60 + .05 + i * .299
        if x < t_v + .6:
            E.sfx("step_sand", x, -10, pan=-.1, rate=1.25)
    E.sfx("amb_wind", 0, -13, dur=t_v + 1.1, fade=(.4, 1.4))
    E.sfx("amb_under", t_v + .1, -15, dur=E.d - t_v + 1.2, fade=(1.2, .7))
    E.sfx("pop", t_43 - .1, -15)
    E.sfx("pop", t_60 - .1, -15, rate=1.2)
    E.sfx("whoosh_l", t_v - .25, -16, rate=.8)
    E.over = title_over("укрытие в пустыне", y=280)

    def draw_(S, t):
        u = seg(t, t_v - .40, t_v + 1.15, eio)
        cy = lerp(-60, DY, u) + 12 * seg(t, t_v + 1.2, E.d + 1)
        S.begin(t, Cam2(5 * wob(t, 1, .12) + lerp(20, -10, u), cy + 5 * wob(t, 2, .1), lerp(1.0, 1.08, seg(t, t_v + .5, E.d + .6))))
        ds.back(S, t)
        sun_(S, 830, 470, 74)
        haze(S, t, YH - 130, YH + 260, 6 * (1 - u))
        S.put(g, 1)
        x = fn(t)["x"]
        S.vec(lambda c: c.drawOval(skia.Rect.MakeLTRB(x - 250, f(x) - 14, x + 40, f(x) + 26), ink("#7a4526", .42, blur=9)))
        if cy < 640:
            def ow(c):                                 # сова идёт в тени героя
                xo = x - 150
                h = abs(math.sin(t * 7)) * 10 * (t < t_p) + 10 * abs(math.sin(t * 10.5)) * (t > t_60)
                owl(c, xo, f(xo) + 14 - h, 128, look=(.9, .3), lid=max(.35, owl_blink(t)), wear=shades_owl, tilt=5 * math.sin(t * 7), wing=.25 * seg(t, t_60, t_60 + .2))
            S.dyn(ow, SHADE.mul(1.06), (x - 260, f(x) - 170, x - 50, f(x) + 40))
            man(S, t, fn, k, DAY_, "desert", sh=.3, wind=.3)
            p = {**P0, **fn(t)}
            S.vec(lambda c: sweat(c, t, p["x"] + p["head"][0] * k + 30, p["y"] - (p["head"][1] + .06) * k, k))
        S.dyn(lambda c: lizard(c, 262, G + 122, 250, 1, t, spd=5.2, col="#a8742f", sh="#5f3b1c"), DAY_, (40, G + 40, 340, G + 135))
        S.dyn(lambda c: (fox(c, CH[0] + 10, CH[1] + CH[3] * .66, 330, curl=1, t=t, **FEN)), Light(((1.0, .90, .80), (.80, .66, .58)), rim=[(4, -5, (1, .82, .55), .7, 2)]), (CH[0] - 220, CH[1] - 130, CH[0] + 220, CH[1] + 120))
        S.glow(930, 1420, 190, "#ffd890", .34 * u, 1.8)

        def th(c):
            a = pulse(t, t_43 - .1, t_43 + .1, t_v + .1, t_v + .4)
            if a > 0:
                v = 43 * seg(t, t_43 - .1, t_43 + .7, eo)
                thermo(c, 700, 800, 210, v, 0, 70, col="#ff8a3a", a=a)
                plate(c, 742, 716, f"{v:.0f}°", "воздух", a, "#ffc07a")
            a = pulse(t, t_60 - .1, t_60 + .1, t_v + .1, t_v + .4)
            if a > 0:
                v = 60 * seg(t, t_60 - .1, t_60 + .6, eo)
                thermo(c, 700, G + 40, 210, v, 0, 70, col="#ff4a2a", a=a)
                plate(c, 742, G - 70, f"{v:.0f}°", "песок", a, "#ff9a7a")
            zzz(c, t, CH[0] - 120, CH[1] - 40, t_k - .6, .95)
            a = seg(t, t_k - .2, t_k + .1)
            if a > 0:
                thermo(c, 800, 1960 - 130, 170, 25, 0, 70, col="#5fd0b0", a=a) if False else None
        S.vec(th)
        motes(S, t, 40, 3, (1, .92, .7), a=.45)
    return draw_


# ---------- 2. Тень от камня ----------
@F6.shot(pre=.5, post=1.1, tr=.7, how="sand", y=1640, hot=("час", "свою"), grade=dict(vig=.26, sat=1.10, bloom=.45))
def shade(E):
    YH, G = 860, 1380
    ds = Desert("day", YH, 8, near=False)
    k = 330
    f = lambda x: 1130 + 10 * math.sin(x * .007)
    P = DES["day"]["sand"]
    g = bake(lambda c: sand(c, f, P, 9, shells=False), DAY_.but(rim=[], sun=None))
    RX = 560
    B = [(RX - 30, G + 26), (RX - 6, G - 190), (RX + 60, G - 390), (RX + 200, G - 500), (RX + 350, G - 440), (RX + 440, G - 250), (RX + 470, G + 10), (RX + 330, G + 48), (RX + 120, G + 50)]
    rk = bake(lambda c: rock(c, [tuple(p) for p in cr(B, 5, close=True)], 7, "#b98560", "#6e4632", "#e8bb8a", lines=9), Light(((.94, .90, .88), (.70, .60, .58)), sun=(.7, -.7, (1, .93, .74), .34), rim=[(-6, 6, (1, .95, .8), .5, 3)]))
    t_u, t_c, t_h, t_po, t_sd, t_sv = E.w("уползет"), E.w("через"), E.w("час"), E.w("поэтому"), E.w("сделаем"), E.w("свою")
    ta, tb = t_u - .15, t_h + .55
    u_ = lambda t: seg(t, ta, tb, lambda x: ss(x))
    Ls = lambda t: lerp(520, 26, u_(t))
    hops = [(ta + .30, 235, 330), (ta + .72, 330, 415), (ta + 1.10, 415, 480)]
    X2 = 330

    def fn(t):
        x, j, sq = 235, 0, 0
        for t0, a, b in hops:
            v = seg(t, t0, t0 + .24)
            x = lerp(a, b, v) if t > t0 else x
            j += 40 * math.sin(math.pi * clamp((t - t0) / .24)) if t0 < t < t0 + .24 else 0
        q = dict(hip=(0, .13), fl=(.42, .02), fr=(.46, .03), kl=1, kr=1)
        a = pose("smile", chest=(-.10, .54), head=(-.11, .78), hr=(-.04, .86), hl=(-.28, .84), tilt=12, eye=0, **q)
        b = pose("wow", chest=(-.04, .55), head=(-.02, .79), hr=(.12, .14), hl=(-.24, .12), tilt=-4, lx=-.9, ly=-.4, **q)
        c_ = pose("cold", chest=(.02, .55), head=(.06, .785), hr=(.16, .30), hl=(-.10, .30), tilt=2, lx=.6, **q)
        st = pose("focus", hr=(.24, .72), hl=(-.06, .70), tilt=0)
        tk = pose("focus", hip=(-.04, .57), chest=(-.02, .97), head=(.0, 1.19), hr=(.16, .52), hl=(-.10, .52), tilt=-10)
        up = pose("grin", hip=(0, .62), chest=(0, 1.05), head=(.0, 1.28), hr=(.34, 1.62), hl=(-.32, 1.62), tilt=6, ly=.8)
        if t < t_po - .15:
            p = keys(t, (ta, a), (ta + .22, b), (tb - .2, b), (tb + .1, c_), (99, c_))
            return alive(dict(p, x=x, y=G + 14 - j, pack=False), t, 5)
        X = lerp(480, X2, seg(t, t_po, t_po + .55, eio))
        p = keys(t, (t_po - .15, c_), (t_po + .2, st), (t_sd - .15, st), (t_sd + .15, tk), (t_sv - .12, tk), (t_sv + .16, up, back), (99, up))
        return alive(dict(p, x=X, y=G + 14, pack=False), t, 5)
    E.sfx("amb_wind", 0, -13, dur=E.d + 1, fade=(.5, .7))
    E.sfx("whoosh_l", ta, -18, rate=1.2)
    for i, (t0, a, b) in enumerate(hops):
        E.sfx("step_sand", t0 + .22, -7, rate=.85 + .1 * i)
    E.sfx("tick", ta + .1, -14)
    for i in range(6):
        E.sfx("tick", ta + .15 + i * .22, -16)
    E.sfx("whoosh_l", t_sv - .1, -9)
    E.sfx("pop", t_h, -16)

    def over(c, t):
        def ck(c):
            clock(c, 150, 150, 112, 60 * 13 + 60 * u_(t))
            text(c, "1 час", 150, 322, font(BB, 54), HOT, seg(t, t_h - .1, t_h + .1))
        card(c, 60, 330, 300, 350, t, ta - .05, t_sd, ck)
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (10, -10, 1.0, 0), (-30, 10, 1.06, 0), seed=6))
        ds.back(S, t)
        u = u_(t)
        a = lerp(.35, 1.45, u)
        sun_(S, 540 + 520 * math.cos(a), 900 - 640 * math.sin(a), 70)
        haze(S, t, YH - 130, YH + 230, 6)
        S.put(g, 1)
        L_s = Ls(t)

        def sh(c):
            q = blob([(RX + 380, G + 40), (RX + 60, G - 40), (RX - L_s * .45, G - 58), (RX - L_s * .9, G - 46), (RX - L_s - 20, G - 8), (RX - L_s * .85, G + 52), (RX - L_s * .3, G + 74), (RX + 160, G + 74)])
            c.drawPath(q, ink("#7a4526", .50, blur=9))
        S.vec(sh)
        S.put(rk, 1)
        p = fn(t)
        ins = 1 - seg(t, tb - .35, tb)
        big = seg(t, t_sv + .02, t_sv + .25)
        if big > 0:
            S.vec(lambda c: c.drawOval(skia.Rect.MakeLTRB(p["x"] - 330 * big, G - 46, p["x"] + 310 * big, G + 62), ink("#7a4526", .52 * big, blur=9)))

        def ow(c):
            if t < t_po + .1:
                xo = p["x"] - 132
                owl(c, xo, G + 34 - 16 * abs(math.sin(t * 9)) * (ta < t < tb), 140, look=(.7, .4), lid=max(.3, owl_blink(t)), wear=shades_owl, wing=.35 * (ta < t < tb))
            else:
                xo = lerp(480 - 132, X2 + 170, seg(t, t_sv + .1, t_sv + .5, eio))
                owl(c, xo, G + 34 - 14 * abs(math.sin(t * 11)) * (t_sv + .1 < t < t_sv + .5), 140, look=(-.6, .8), lid=max(.3, owl_blink(t)), wear=shades_owl)
        S.dyn(ow, SHADE if ins > .5 or big > .5 else DAY_, (0, G - 180, 760, G + 60))
        Lh = Light(tuple(tuple(lerp(b_, a_, max(ins, big)) for a_, b_ in zip(x, y)) for x, y in zip(SHADE.amb, DAY_.amb)), DAY_.sun if max(ins, big) < .5 else None, (), DAY_.rim)
        man(S, t, fn, k, Lh, "desert", sh=.3, wind=.3)
        if tb - .2 < t < t_sv:
            q = {**P0, **p}
            S.vec(lambda c: sweat(c, t, q["x"] + q["head"][0] * k + 24, q["y"] - (q["head"][1] + .06) * k, k))
        if t > t_sd - .05:                               # ткань
            q = {**P0, **p}
            a_, b_ = hand(q, k, "hl"), hand(q, k)
            v = back(seg(t, t_sv - .05, t_sv + .30, lambda x: x), 1.3)
            if v < .05:
                S.dyn(lambda c: c.drawPath(blob([(a_[0] - 20, a_[1] - 26), (b_[0] + 30, b_[1] - 30), (b_[0] + 40, b_[1] + 24), ((a_[0] + b_[0]) / 2, b_[1] + 40), (a_[0] - 30, a_[1] + 26)]), ink("#c4623a")), Lh, (a_[0] - 60, a_[1] - 60, b_[0] + 70, b_[1] + 70))
            else:
                e = 190 * v
                S.dyn(lambda c: tarp(c, (a_[0] - e, a_[1] + 34 * (2 - v)), (b_[0] + e, b_[1] + 26 * (2 - v)), -52 * v, t, 0, 62, "#c4623a", "#f3e2b4", 11, dep=84), DAY_, (a_[0] - e - 20, a_[1] - 130, b_[0] + e + 20, a_[1] + 140))
        motes(S, t, 34, 3, (1, .92, .7), a=.4)
    return draw_


# ---------- 3. Чертёж ----------
PL = dict(k=290, ox=520, oy=1130)


@F6.shot(pre=.75, post=.65, tr=.7, how="paper", y=1538, grade=dict(vig=.5, sat=1.05, bloom=.25, bth=.75), hot=("полметра", "две", "крыши"))
def blueprint(E):
    cam = Cam(0, 0, PL["k"], ox=PL["ox"], oy=PL["oy"])
    k = cam.k
    t_g, t_d, t_t, t_2, t_o = E.w("глубиной"), E.w("длиной"), E.w("тебя"), E.w("две"), E.w("одна")

    def lines(c):
        H_ = lambda x: .38 * math.exp(-((x + 1.38) / .16) ** 2)
        L_(c, [cam(x, H_(x)) for x in np.linspace(-1.62, -TR, 16)], 3.6)
        L_(c, [cam(-TR, 0), cam(-TR + .02, -.5), cam(TR - .02, -.5), cam(TR, 0)], 3.8)
        L_(c, [cam(TR, 0), cam(1.62, 0)], 3.6)
        for i in range(9):
            x = -1.5 + i * .375
            y = -.5 if -TR < x < TR else 0
            L_(c, [cam(x, y - .04), cam(x - .09, y - .14)], 1.8, .55)
        for x in (-1.24, 1.24):
            L_(c, [cam(x, -.06), cam(x, RF2 + .05)], 3.4)
        for y in (RF1, RF2):
            L_(c, [cam(x, y - .07 * (1 - (x / 1.24) ** 2)) for x in np.linspace(-1.26, 1.26, 15)], 4)
            L_(c, [cam(x, y - .05 - .07 * (1 - (x / 1.24) ** 2)) for x in np.linspace(-1.26, 1.26, 15)], 2, .75)
        for s in (-1, 1):
            L_(c, [cam(s * 1.24, RF2), cam(s * 1.56, .02 + (.12 if s < 0 else 0))], 2, .7)

    def dims(c, t):
        dim_t(c, cam(TR - .10, 0), cam(TR - .10, -.5), "50 см", seg(t, t_g, t_g + .7, lambda x: x), off=-52, col=HOT, size=50, hot=pulse(t, t_g + .3, t_g + .5, t_d, t_d + .4), ta=(-96, 6)) if False else None
        u = seg(t, t_g, t_g + .6, eo)
        if u > 0:
            a, b = cam(1.36, 0), cam(1.36, -.5)
            c.drawLine(*cam(TR + .02, -.5), b[0] + 20, b[1], ink(HOT, .7 * u, 2.4))
            arrow(c, [((a[0]), (a[1] + b[1]) / 2), a], u, 5, HOT, 1, 3)
            arrow(c, [((a[0]), (a[1] + b[1]) / 2), b], u, 5, HOT, 1, 3)
            text(c, "50 см", a[0] + 6, b[1] + 62, font(BB, 54), HOT, u)
        v = seg(t, t_d - .1, t_d + .5)
        if v > 0:
            stick(c, *cam(-.86, -.43), k, 1.62, u=v, rot=90)
        dim_t(c, cam(-.86, -.5), cam(.76, -.5), "твой рост", seg(t, t_d + .15, t_t + .3, lambda x: x), off=74, col=HOT, size=48, ta=(0, 54))
        for i, y in enumerate((RF1, RF2)):
            a = seg(t, t_2 - .05 + i * .28, t_2 + .2 + i * .28)
            if a > 0:
                h = .55 + .45 * math.sin(max(0, t - t_2) * 7) ** 2 if t < t_o + 1 else .8
                c.drawPath(poly(cr([cam(x, y - .07 * (1 - (x / 1.24) ** 2)) for x in np.linspace(-1.26, lerp(-1.26, 1.26, a), 12)], 4), False), ink(HOT, h, 9))
                X, Y = cam(-1.42, y + .10)
                c.drawCircle(X - 8, Y, 27, ink(HOT, a))
                text(c, str(i + 1), X - 8, Y + 15, font(BB, 44), "#123a6e", a)
        w = seg(t, 1.6, 2.4)
        if w > 0:                                      # солнце
            X, Y = 870, 470
            c.drawCircle(X, Y, 50 * w, ink(HOT, .95, 4))
            for i in range(12):
                a = i * math.pi / 6 + t * .12
                c.drawLine(X + math.cos(a) * 66, Y + math.sin(a) * 66, X + math.cos(a) * (66 + 26 * w), Y + math.sin(a) * (66 + 26 * w), ink(HOT, .95 * w, 4))
    sf = blueprint_scene(E, lines, dims, "УКРЫТИЕ", view="в разрезе", b=3.0)
    E.sfx("pop", t_2 - .05, -16)
    E.sfx("pop", t_2 + .23, -16, rate=1.15)
    return sf


# ---------- 4. Макет ----------
def camp_model():
    M = Maket()
    g = M.part("ground")
    a, b, d = 2.05, 1.45, -.95
    x0, x1, y0, y1, z = -1.08, 1.08, -.40, .40, -.5
    for q in ([(-a, -b, 0), (a, -b, 0), (a, y0, 0), (-a, y0, 0)], [(-a, y1, 0), (a, y1, 0), (a, b, 0), (-a, b, 0)], [(-a, y0, 0), (x0, y0, 0), (x0, y1, 0), (-a, y1, 0)], [(x1, y0, 0), (a, y0, 0), (a, y1, 0), (x1, y1, 0)]):
        g.quad(q, "sand", "#f0cd90")
    for q in ([(x0, y1, z), (x1, y1, z), (x1, y1, 0), (x0, y1, 0)], [(x0, y0, z), (x0, y1, z), (x0, y1, 0), (x0, y0, 0)], [(x1, y1, z), (x1, y0, z), (x1, y0, 0), (x1, y1, 0)], [(x1, y0, z), (x0, y0, z), (x0, y0, 0), (x1, y0, 0)], [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]):
        g.quad(q, "sand", "#b98350", two=True)
    for q in ([(-a, -b, d), (a, -b, d), (a, -b, 0), (-a, -b, 0)], [(a, -b, d), (a, b, d), (a, b, 0), (a, -b, 0)], [(a, b, d), (-a, b, d), (-a, b, 0), (a, b, 0)], [(-a, b, d), (-a, -b, d), (-a, -b, 0), (-a, b, 0)]):
        g.quad(q, "soil", "#c08a54")
    m = M.part("mat")
    m.box(-.98, -.30, z + .01, 1.85, .60, .05, "cloth", "#c4623a")
    m.box(-.96, -.26, z + .05, .34, .52, .08, "cloth", "#fff3e0")
    bm = M.part("berm")
    for s in (-1, 1):
        bm.surf(lambda u, v, s=s: (lerp(-1.35, 1.30, u), s * (.86 + (v - .5) * .56 * -s), .30 * math.cos(math.pi * (v - .5)) ** 1.2 * min(1, 7 * u, 7 * (1 - u)) + .004), 22, 8, "sand", "#f4d49a")
    bm.surf(lambda u, v: (-1.62 + (u - .5) * .60, lerp(-.80, .80, v), .30 * math.cos(math.pi * (u - .5)) ** 1.2 * min(1, 7 * v, 7 * (1 - v)) + .004), 8, 18, "sand", "#f4d49a")
    p = M.part("poles")
    for x in (-1.25, 1.25):
        for y in (-.62, .62):
            p.log((x, y, -.1), (x, y, RF2 + .06), .028, .026, n=8, col="#a87444", t="wood")

    def cloth(P, z0, e, sg, col, em=0., dz=0.):
        for i in range(2):
            fn = lambda u, v: (lerp(-1.27 - e, 1.27 + e, u), lerp(-.66 - e, .66 + e, v), z0 + dz - sg * math.sin(math.pi * u) * math.sin(math.pi * v) + .012 * math.sin(u * 14) * math.sin(math.pi * v) - i * .018)
            P.surf(fn, 26, 14, "cloth", mul(col, 1 - .25 * i)) if i == 0 else P.surf(lambda u, v: fn(1 - u, v), 26, 14, "cloth", mul(col, .7))
        for s in (-1, 1):                              # край
            for i in range(26):
                u0, u1 = i / 26, (i + 1) / 26
                z_ = lambda u: z0 + dz + .0
                q = [(lerp(-1.27 - e, 1.27 + e, u0), s * (.66 + e), z_(u0) - .075), (lerp(-1.27 - e, 1.27 + e, u1), s * (.66 + e), z_(u1) - .075), (lerp(-1.27 - e, 1.27 + e, u1), s * (.66 + e), z_(u1) + .01), (lerp(-1.27 - e, 1.27 + e, u0), s * (.66 + e), z_(u0) + .01)]
                P.quad(q if s < 0 else [q[1], q[0], q[3], q[2]], "cloth", mul(col, .92 if i % 2 else 1.05), idn=7, two=True)
    cloth(M.part("low"), RF1, .0, .05, "#4fa59c")
    cloth(M.part("top"), RF2, .06, .04, "#efdcae")
    cloth(M.part("hot"), RF2, .062, .04, "#ff7a3c", dz=.004)
    r = M.part("ropes")
    for x in (-1.25, 1.25):
        for y in (-.62, .62):
            s, w = (1 if x > 0 else -1), (1 if y > 0 else -1)
            r.log((x, y, RF2 + .02), (x + s * .50, y + w * .52, .0), .010, .010, n=5, col="#d8c090", t="wood")
    return M.seal()


@F6.shot(pre=1.0, post=1.6, tr=0, how="cut", y=1562, hot=("локоть", "жарится", "прохладной"), gaps=[(5, .30)], grade=dict(vig=.5, sat=1.05, bloom=.4, bth=.72))
def model(E):
    M = camp_model() if not eng.DRY else None
    bp = F6.build(2)
    t_l, t_v, t_z, t_n, t_p = E.w("локоть"), E.w("верхняя"), E.w("жарится"), E.w("нижняя"), E.w("прохладной")
    J = [.62, .92, 1.22]
    N = [("poles", "Колья", "четыре палки", .9, ("berm",)), ("low", "Нижняя крыша", "ткань", 1.1), ("top", "Верхняя крыша", "ткань", 1.3, ("ropes",))]
    pops = [j - .36 for j in J]
    E.sfx("nail_ping", t_z, -20, rate=.6)
    E.sfx("amb_fire", t_z - .1, -22, dur=E.d - t_z + 1.2, fade=(.4, .6))
    E.sfx("shine", t_p, -17)
    E.sfx("amb_wind", .9, -20, dur=2.8, fade=(.4, .8))

    def tick(S, t, on):
        h = seg(t, t_z - .1, t_z + .8)
        M.P["hot"].al, M.P["hot"].off = h * .95, M.P["top"].off
        y = -.70
        a, b = np.array(M.pt("top", (1.30, y, RF2 - .06))), np.array(M.pt("low", (1.30, y, RF1)))

        def an(c):
            u = pulse(t, t_l - .45, t_l - .05, t_n + .3, t_n + .6)
            if u > 0:
                m = (a + b) / 2
                for q in (a, b):
                    arrow(c, [tuple(m + [26, 0]), tuple(q + [26, 0])], u, 7, HOT, 1, 2.6)
                tag(c, "45 см", float(m[0]) + 34 if m[0] < 850 else 930, float(m[1]) + 130, t, t_l - .1, t_n + .6, size=58, col=HOT)
            v = pulse(t, 1.3, 1.7, t_z, t_z + .5)       # ветер в зазоре
            if v > 0:
                for j, yy in enumerate((-.45, 0., .45)):
                    P = [M.pt("low", (x, yy, RF1 + .22 + .03 * math.sin(x * 4 + t * 3 + j))) for x in np.linspace(2.1, -2.1, 26)]
                    s_ = (t * .9 + j * .3) % 1.35
                    i0, i1 = int(clamp(s_ - .35) * 25), int(clamp(s_) * 25)
                    if i1 - i0 > 1:
                        c.drawPath(poly(P[i0:i1 + 1], False), ink("#dff4ff", .85 * v, 8))
            w = seg(t, t_z - .3, t_z)
            if w > 0:                                  # жар над верхней
                for i in range(6):
                    x0, y0 = M.pt("top", (-1.0 + i * .4, 0, RF2 + .06))
                    P = [(x0 + 12 * math.sin(q * .06 + t * 6 + i), y0 - q) for q in range(8, 100, 8)]
                    c.drawPath(poly(P, False), ink("#ffb060", .75 * w * (.6 + .4 * math.sin(t * 5 + i)), 7))
                x0, y0 = M.pt("top", (-.2, 0, RF2))
                tag(c, "60°", 300, float(y0) - 190, t, t_z, size=72, col="#ff9a6a")
            if t > t_n:
                x0, y0 = M.pt("low", (-.2, 0, RF1))
                tag(c, "35°", 300, float(y0) + 150, t, t_p - .3, size=72, col="#9fe6ff")
        S.vec(an)
    ms = model_scene(E, M, N, bp, PL, pops, J, zx=(.42, .52), k0=136, k1=212, yaw=(30, 8, -64), pit=(20, -9), floor=None, tick=tick, base=("ground", "mat"), snd=["wood_clack", "whoosh_s", "whoosh_s"], y0=960, y1=960, gap=110, late=t_l - .75, x0=738, wire=False)

    def draw_(S, t):
        if M is not None:                              # раскалённая ткань — тем же листом поверх
            M.P["hot"].al = seg(t, t_z - .1, t_z + .8) * .95
            M.P["hot"].off = M.P["top"].off
        ms(S, t)
    return draw_


# ---------- 5. Копай до рассвета ----------
@F6.shot(pre=.6, post=.9, tr=.7, how="zoom", y=1600, hot=("рассвета", "глотка"), grade=dict(vig=.30, sat=1.10, bloom=.42))
def dig(E):
    G, k = 1010, 350
    X0, X1 = 300, 860
    dw, dy = Desert("dawn", 760, 11, stars=60, near=False), Desert("day", 760, 11, near=False)
    f = lambda x: G + 7 * math.sin(x * .010)
    P = DES["day"]["sand"]
    L = DAY_
    Ld = Light(((.72, .64, .78), (.56, .48, .62)), rim=[(-5, 4, (1, .72, .55), .7, 2)])
    t_r, t_d, t_k, t_v, t_s, t_g = E.w("рассвета"), E.w("днем"), E.w("каждый"), E.w("взмах"), E.w("стоит"), E.w("глотка")
    day = lambda t: seg(t, t_r + .35, t_d + .35)
    bot = lambda t: lerp(G + .16 * k, G + .50 * k, seg(t, -.3, t_d + .2, lambda x: x))
    Y2 = G + .50 * k

    def gr(c):
        X = range(-MX - 40, W + MX + 60, 14)
        c.drawPath(poly([(x, f(x)) for x in X] + [(W + MX + 60, H + MY), (-MX - 40, H + MY)]), ink("#000", shader=lin((0, G), (0, H), [P[0], P[1], P[2], mul(P[2], .66)], [0, .16, .6, 1])))
        r = random.Random(5)
        for i in range(9):
            c.drawPath(poly(cr([(x, G + 50 + i * 92 + 16 * math.sin(x * .008 + i * 1.8)) for x in range(-MX - 40, W + MX + 90, 90)], 5), False), ink(mul(P[2], .74), .30, r.uniform(7, 16), blur=2))
        for _ in range(30):
            stone_(c, r.uniform(-MX, W + MX), r.uniform(G + 210, H + MY), r.uniform(9, 30), r.randrange(99), mul(P[2], .94))
        c.drawPath(poly([(x, f(x)) for x in X], False), ink(mul(P[0], 1.14), 1, 8))
    g = bake(gr, L.but(rim=[], sun=None), box=(-MX, G - 40, W + MX, H + MY))

    def back_(c):
        c.drawRect(skia.Rect.MakeLTRB(X0 - 8, G - 30, X1 + 8, Y2 + 40), ink("#000", shader=lin((0, G), (0, Y2), [mul(P[1], .86), mul(P[1], .66)])))
        for i in range(6):
            c.drawPath(poly(cr([(x, G + 24 + i * 30 + 6 * math.sin(x * .02 + i)) for x in range(X0 - 10, X1 + 30, 40)], 4), False), ink(mul(P[1], .56), .30, 7, blur=2))
        r = random.Random(8)
        for _ in range(240):
            c.drawCircle(r.uniform(X0, X1), r.uniform(G, Y2), r.uniform(1, 3), ink(r.choice([P[1], mul(P[1], .5)]), .6))
    bk = bake(back_, L.mul(.9).but(rim=[], sun=None))
    T = 1.02
    ts = t_v + .02 - .60 * T
    ph = lambda t: ((t - ts) / T) % 1
    ang = lambda q: kf(q, (0, 50), (.18, 62), (.30, 58), (.52, -8), (.66, -118), (.80, -122), (1, 50))
    TH = [ts + (i + .60) * T for i in range(-4, 6)]

    def fn(t):
        q = ph(t)
        md = "focus" if day(t) < .6 else "cold"
        a = pose(md, hip=(-.03, .56), chest=(.05, .93), head=(.12, 1.13), hl=(.20, .66), hr=(.34, .50), fl=(-.16, 0), fr=(.16, 0), tilt=-6)
        b = pose(md, hip=(.0, .53), chest=(.09, .88), head=(.17, 1.07), hl=(.22, .56), hr=(.40, .38), fl=(-.16, 0), fr=(.16, 0), tilt=-8)
        c_ = pose(md, hip=(-.02, .60), chest=(-.02, 1.00), head=(.02, 1.23), hl=(.12, .88), hr=(.30, 1.00), fl=(-.16, 0), fr=(.16, 0), tilt=4)
        d_ = pose(md, hip=(-.04, .59), chest=(-.07, 1.00), head=(-.04, 1.23), hl=(-.05, 1.00), hr=(.06, 1.16), fl=(-.16, 0), fr=(.16, 0), tilt=8)
        return alive(dict(keys(q, (0, a), (.18, b, eo), (.30, b), (.52, c_, eio), (.66, d_, eo), (.80, d_), (1, a)), x=600, y=bot(t) + 4, pack=False), t, 5)
    lev = lambda t: 1 - sum(.17 * seg(t, x - .05, x + .30) for x in TH if x > t_d)
    E.sfx("amb_wind", 0, -14, dur=E.d + 1, fade=(.5, .7))
    E.sfx("amb_birds", 0, -22, dur=t_d + .3, fade=(.4, .8))
    for x in TH:
        if -.2 < x < E.d + .4:
            E.sfx("dig", max(0, x - .45), -9, rate=1.15)
            E.sfx("step_sand", x + .55, -13, pan=-.5, rate=.8)
            if x > t_d:
                E.sfx("sip", x + .02, -8, pan=.4)

    def over(c, t):
        def fl(c):
            flask(c, 150, 205, 224, 0, max(0, lev(t)), t)
            n = sum(1 for x in TH if t_d < x < t)
            text(c, f"−{n}" if n else "", 150, 382, font(BB, 58), "#9fe6ff")
        card(c, 60, 270, 300, 410, t, t_k - .15, 99, fl)
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (0, -20, 1.0, 0), (0, 40, 1.07, .3), seed=5))
        d_ = day(t)
        dw.back(S, t)
        dy.back(S, t, d_)
        v = seg(t, t_r - .5, t_d + 1.0, lambda x: ss(x))
        sun_(S, 850 - 60 * v, lerp(840, 420, v), 72, .25 + .75 * v, col=mix("#ffb070", "#fff8dc", d_), halo=mix("#ff8a5a", "#ffcf74", d_))
        if v < 1:                                      # солнце выходит из-за гряды
            S.put(dw.d[0], .10, 1 - d_)
            S.put(dy.d[0], .10, d_)
            S.put(dw.d[1], .20, 1 - d_)
            S.put(dy.d[1], .20, d_)
        haze(S, t, 640, 1000, 6 * d_)
        tn = tuple(lerp(a, 1, d_) for a in (.70, .58, .74))
        S.put(g, 1, tint=tn)
        yb = bot(t)
        clip_(S, bk, [(X0, G + 1), (X1, G + 1), (X1 - 6, yb), (580, yb + 8), (X0 + 6, yb)], tint=tn)
        S.vec(lambda c: c.drawLine(X0 + 2, G + 3, X1 - 2, G + 3, ink(mul(mul(P[0], .98), .55 + .45 * d_), 1, 7)))

        def tool(c, wh, h, a_, kk, z):
            if wh == "r" and z == 0:
                shovel(c, h, math.radians(ang(ph(t))), kk)
        Lh = Light(tuple(tuple(lerp(a, b, d_) for a, b in zip(x, y)) for x, y in zip(Ld.amb, L.amb)), L.sun if d_ > .5 else None, (), [L.rim[0] if d_ > .5 else Ld.rim[0]])
        man(S, t, fn, k, Lh, "desert", tools=tool, sh=.25)
        if d_ > .5:
            q = {**P0, **fn(t)}
            S.vec(lambda c: sweat(c, t, q["x"] + q["head"][0] * k + 24, q["y"] - (q["head"][1] + .06) * k, k, n=3))
        D = []
        cs = [tuple(v_ / 255 * u for v_, u in zip(rgb(c), tn)) for c in (P[0], P[1], mul(P[2], 1.1))]
        for i, x in enumerate(TH):
            v = t - x
            if 0 < v < 1.0:
                r = random.Random(i + 50)
                for _ in range(46):
                    vx, vy = r.uniform(-640, -300), r.uniform(-760, -420)
                    X, Y = 540 + vx * v, bot(x) - 1.22 * k + vy * v + 1500 * v * v
                    if Y < f(X) + 6 or v < .25:
                        D.append((X, Y, r.uniform(2.5, 8), *r.choice(cs), 1))
        hh = seg(t, -.5, E.d, lambda x: x)

        def pile(c):
            c.drawPath(blob([(-90, G + 14), (0, G - 56 - 60 * hh), (100, G - 86 - 96 * hh), (200, G - 50 - 50 * hh), (292, G + 12)]), ink("#000", shader=lin((0, G - 170), (0, G + 10), [mul(P[0], 1.05), P[1]])))
        S.dyn(pile, Lh.but(rim=[]), (-100, G - 240, 310, G + 30))
        S.dyn(lambda c: owl(c, 110, G - 78 - 88 * hh, 128, look=(.9, .2), lid=max(.3, owl_blink(t)), wear=shades_owl if d_ > .5 else None, sleep=0), Lh, (20, G - 340, 200, G - 40))
        if D:
            S.dots(D, hard=.8)
        motes(S, t, 34, 3, (1, .9, .7), a=.4)
    return draw_


def clip_(S, spr, P, **k):
    if eng.DRY or isinstance(spr, eng._Nul):
        return
    A = S.D.copy()
    S.put(spr, 1, **k)
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [np.round(np.array([S.pt(x, y) for x, y in P]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    b = m < 255
    a = (m.astype(np.float32) / 255)[..., None]
    D = S.D[..., :3]
    D[b] = (A[..., :3][b] * (1 - a[b]) + D[b] * a[b]).astype(np.uint8)


# ---------- 6. Валы и ветер ----------
@F6.shot(pre=.5, post=1.3, tr=.7, how="mist", y=1660, hot=("трех", "ветру"), grade=dict(vig=.30, sat=1.10, bloom=.35))
def berms(E):
    P = DES["day"]["sand"]
    CX, CY, A_, B_ = 500, 860, 330, 150                    # канава сверху
    k = 400
    L = Light(((1, .98, .94), (1, .98, .94)))

    def top(c):
        c.drawRect(skia.Rect.MakeLTRB(-MX, -MY, W + MX, H + MY), ink("#000", shader=lin((0, 0), (W, H), [mul(P[0], 1.02), mix(P[0], P[1], .45), mix(P[0], P[1], .9)])))
        r = random.Random(4)
        for i in range(38):                            # рябь сверху
            y = -MY + i * 66
            Q = cr([(x, y + 26 * math.sin(x * .006 + i * .5) + 10 * math.sin(x * .017 + i)) for x in range(-MX - 60, W + MX + 120, 70)], 6)
            c.drawPath(poly(Q + [0, 9], False), ink(mul(P[1], .86), .42, 11, blur=4))
            c.drawPath(poly(Q, False), ink("#fff2cf", .55, 6, blur=2))
        for _ in range(1200):
            c.drawCircle(r.uniform(-MX, W + MX), r.uniform(-MY, H + MY), r.uniform(.8, 2.4), ink(r.choice(["#ffffff", mul(P[2], .9)]), .4))
        for x, y, q in ((120, 330, 46), (930, 1420, 60), (860, 260, 30), (180, 1500, 36)):
            c.drawOval(skia.Rect.MakeLTRB(x - q + 14, y - q * .7 + 16, x + q + 22, y + q * .8 + 14), ink("#7a4526", .4, blur=8))
            stone_(c, x, y, q, int(x), "#b98a62", .9)
        # канава
        R_ = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(CX - A_, CY - B_, CX + A_, CY + B_), 46, 46)
        c.drawRRect(R_, ink("#7d4c2a"))
        c.save()
        c.clipRRect(R_, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeLTRB(CX - A_ - 30, CY - B_ - 30, CX + A_, CY + B_), ink("#4a2a18", .75, 90, blur=26))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(CX - A_ + 34, CY - B_ + 44, CX + A_ + 40, CY + B_ + 40), 30, 30), ink("#a8703f"))
        c.restore()
        c.drawRRect(R_, ink(mul(P[0], 1.12), .9, 7))
    g = bake(top, None)
    BR = [((CX - 20, CY - B_ - 74), 330, 74, 0), ((CX - A_ - 84, CY), 210, 78, 90), ((CX - 20, CY + B_ + 74), 330, 74, 0)]
    t_n, t_t, t_s, t_c, t_v = E.w("насыпь"), E.w("трех"), E.w("сторон"), E.w("четвертую"), E.w("ветру")
    T_ = [t_n - .1, t_t - .05, t_s + .12]

    def bm(c, i, u):
        (x, y), a, b, rot = BR[i]
        c.save()
        c.translate(x, y)
        c.rotate(rot)
        w, h = a * (.35 + .65 * u), b * u
        r = random.Random(i)
        Q = lambda q, dx=0, dy=0: blob([(math.cos(z) * w * q * r.uniform(.96, 1.04) + dx, math.sin(z) * h * q * r.uniform(.92, 1.08) + dy) for z in np.linspace(0, 2 * math.pi, 15)[:-1]])
        s = (12, 16) if rot == 0 else (16, -12)
        q0 = Q(1.02, *s)
        c.drawPath(q0, ink("#6a3a20", .46, blur=13))
        n = 22
        U = np.linspace(-1, 1, n)
        e_ = np.sqrt(np.clip(1 - np.abs(U) ** 2.4, 0, 1))
        up = np.stack([U * w, -h * e_ * (1 + .07 * np.sin(U * 9 + i * 2))], 1)
        dn_ = np.stack([U * w, h * e_ * (1 + .07 * np.sin(U * 8 - i))], 1)
        rg = np.stack([U * w * .97, h * (.10 * np.sin(U * 7 + i * 1.3) - .06) * e_], 1)
        lit, shd = (up, dn_) if rot == 0 else (dn_, up)
        c.drawPath(poly(np.concatenate([up, dn_[::-1]])), ink("#000", shader=lin((0, float(shd[n // 2][1])), (0, 0), [mul(P[1], .94), mul(P[1], .72)])))
        c.drawPath(poly(np.concatenate([lit, rg[::-1]])), ink("#000", shader=lin((0, float(lit[n // 2][1])), (0, 0), [mul(P[0], 1.0), mul(P[0], 1.14)])))
        for j in range(4):
            v = .25 + .18 * j
            c.drawPath(poly(cr(rg * (1 - v) + lit * v, 3), False), ink(mul(P[1], .92), .40, 3.4))
        for _ in range(130):
            z = r.uniform(-.92, .92)
            c.drawCircle(z * w, r.uniform(-1, 1) * h * .86 * math.sqrt(1 - z * z), r.uniform(1, 2.8), ink(r.choice(["#fff4d8", mul(P[2], .95)]), .55))
        c.drawPath(poly(rg, False), ink("#fff6dc", .9, 4.5))
        c.restore()
    E.sfx("amb_wind", 0, -15, dur=E.d + 1, fade=(.5, .7))
    for i, x in enumerate(T_):
        E.sfx("dig", x, -8, rate=1.0 + .08 * i, pan=(-.1, -.5, .1)[i])
        E.sfx("step_sand", x + .30, -7, rate=.8)
    E.sfx("amb_wind", t_c, -7, dur=E.d - t_c + 1.2, fade=(.7, .7))
    E.sfx("whoosh_l", t_v - .1, -13)

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (0, 0, 1.10, -1.5), (20, 0, 1.0, .6), seed=9))
        S.put(g, 1)
        S.dyn(lambda c: scarab(c, -60 + 150 * t, 1330 + 10 * math.sin(t * 2), 44, 1, t, t * 4), L, (-180, 1240, 1240, 1420))
        S.vec(lambda c: [c.drawCircle(-60 + 150 * (t - .08 * i) - 30, 1330 + (12 if i % 2 else -12), 3.6, ink("#a86a3a", .7 * (1 - i / 60))) for i in range(4, 60)])
        wd = seg(t, t_c - .1, t_v + .3)

        def ppl(c):
            lying(c, t, k * .94, CX - A_ + 110, CY + 84, mood="smile", eye=.0 if t > t_v else .7 * blink(t, 3), fit="desert", blanket=("#efdcae", "#d8bd86", "#a88a58"), stripes="#c4623a", pillow="#fff3e0")
            owl(c, CX + A_ - 62, CY + 118, 150, look=(1, 0) if t > t_c else (-.6, 0), sleep=.9 * seg(t, t_v, t_v + .4), wing=(.1, .30 + .25 * wd + .05 * math.sin(t * 9) * wd), wear=shades_owl if t < t_v else None, tilt=-5 * wd)
        S.dyn(ppl, L.mul(.96), (CX - A_, CY - B_ - 20, CX + A_ + 90, CY + B_ + 10))
        for i, x in enumerate(T_):
            u = spring(t - x - .26, 1.9, .66) if t > x + .26 else 0
            if u > .02:
                S.vec(lambda c, i=i, u=u: bm(c, i, u))
        D = []
        for i, x in enumerate(T_):                      # лопата и песок
            v = (t - x) / .55
            (bx, by), *_ = BR[i]
            if -.25 < v < 1.25:
                q = clamp(v)
                px, py = lerp(CX - 40, bx, .35 + .5 * q), lerp(CY, by, .35 + .5 * q)
                an = math.degrees(math.atan2(by - CY, bx - CX))
                al = clamp((v + .25) / .2) * clamp((1.25 - v) / .25)

                def shv(c):
                    if al < 1:
                        c.saveLayerAlpha(None, int(255 * al))
                    shovel(c, (px, py), math.radians(an + 40 * math.sin(q * math.pi)), 330)
                    if al < 1:
                        c.restore()
                S.vec(shv)
            if .15 < v < 1.6:
                r = random.Random(i + 3)
                for _ in range(70):
                    w = clamp((v - .15) / .8 * r.uniform(.8, 1.3))
                    tx, ty = bx + r.uniform(-1, 1) * (240 if i != 1 else 60), by + r.uniform(-1, 1) * (44 if i != 1 else 150)
                    D.append((lerp(CX, tx, w), lerp(CY, ty, w) - 70 * math.sin(math.pi * w), r.uniform(3, 7.5) * (1 + .6 * math.sin(math.pi * w)), .97, .80, .52, 1 - clamp(w - .85) * 5))
        if D:
            S.dots(D, hard=.8)

        def wn(c):
            for i in range(3):
                (x, y), *_ = BR[i]
                a = spring(t - T_[i] - .3, 2.6, .55) if t > T_[i] + .3 else 0
                if a > 0:
                    c.drawCircle(x, y, 36 * a, ink("#0c2a52", .92))
                    text(c, str(i + 1), x, y + 18 * a, font(BB, 52 * max(.1, a)), HOT)
            if wd > 0:
                for i in range(9):                     # струи ветра входят справа
                    r = random.Random(i)
                    y = CY + (i - 4) * 34
                    v = (t * .62 + r.random()) % 1.25
                    Q = [(1160 - s * 860, lerp(y + 60 * math.sin(s * 3 + i) * (1 - s), y, s) + 9 * math.sin(s * 9 - t * 3 + i)) for s in np.linspace(clamp(v - .30), clamp(v), 14)]
                    if len(Q) > 1 and v > .02:
                        c.drawPath(poly(cr(Q, 3), False), ink("#ffffff", .85 * wd * math.sin(math.pi * clamp(v / 1.25)), 7 if i % 2 else 5))
                tag(c, "ветер", 960, CY - 210, t, t_c + .1, size=60, col="#dff4ff")
        S.vec(wn)
    return draw_


# ---------- 7. Сова довольна ----------
def hammock(c, cam, x0, x1, y, sag, col="#c4623a"):
    k = cam.k
    a, b = cam(x0, y + .16), cam(x1, y + .16)
    P = cr([cam(x0 + .07, y + .08), cam((x0 + x1) / 2, y - sag), cam(x1 - .07, y + .08)], 12)
    for q, w in ((a, P[0]), (b, P[-1])):
        for d in (-6, 0, 6):
            c.drawLine(q[0], q[1], float(w[0]), float(w[1]) + d, ink("#e9d7a6", 1, 3))
    return P


@F6.shot(pre=.55, post=1.3, tr=.7, how="sand", y=1660, hot=("двадцать", "сова", "довольна"), grade=dict(vig=.32, sat=1.10, bloom=.45))
def cool(E):
    k = 344
    cam = Cam(0, 0, k, ox=530, oy=1290)
    ds = Desert("day", 1010, 14)
    cp = Camp(cam)
    t_v, t_p, t_20, t_d, t_s, t_do = E.w("внутри"), E.w("прохладнее"), E.w("двадцать"), E.w("даже"), E.w("сова"), E.w("довольна")
    HX = .62

    def fn(t):
        q = dict(hip=(0, .13), fl=(.44, .04), fr=(.48, .05), kl=1, kr=1)
        a = pose("cold", chest=(-.03, .55), head=(-.01, .79), hr=(.16, .74), hl=(-.18, .20), tilt=0, **q)
        b = pose("grin", chest=(-.16, .52), head=(-.18, .75), hr=(-.10, .84), hl=(-.34, .82), tilt=14, eye=.2, **q)
        lk = pose("smile", chest=(-.14, .53), head=(-.14, .765), hr=(-.08, .84), hl=(-.32, .82), tilt=6, lx=1, ly=.6, **q)
        p = keys(t, (t_v, a), (t_p + .1, b), (t_d, b), (t_s, lk), (99, lk))
        return alive(dict(p, x=cam(-.62, 0)[0], y=cam(0, -.50)[1], pack=False), t, 5)
    E.sfx("amb_wind", 0, -12, dur=E.d + 1, fade=(.5, .8))
    E.sfx("rope_creak", t_s - .2, -18)
    E.sfx("sip", t_do + .15, -8, pan=.3)
    E.sfx("owl_hoot", t_do + .7, -13, pan=.3)
    E.sfx("shine", t_20, -18)

    def ppl(c, t):
        draw(c, t, fn, k * .98, fit="desert")
        sw = 3 * math.sin(t * 1.3)
        P = hammock(c, cam, .30, 1.20, .22, .03)
        c.save()
        c.rotate(sw * .5, *cam(.75, .6))
        # сова лежит в гамаке с кокосом
        X, Y = cam(1.06, .20)
        c.save()
        c.translate(X, Y)
        c.rotate(-72)
        owl(c, 0, 0, .50 * k, look=(0, .2), lid=.5, wear=shades_owl, wing=(.05, .55), legs=False)
        c.restore()
        B = list(map(tuple, P)) + [(float(P[-1][0]), float(P[-1][1]) + 26), (cam(.75, 0)[0], cam(0, .22 - .03)[1] + .13 * k), (float(P[0][0]), float(P[0][1]) + 26)]
        c.drawPath(blob([tuple(map(float, z)) for z in (P[0], P[len(P) // 4], P[len(P) // 2], P[3 * len(P) // 4], P[-1])] + [(float(P[-1][0]) - 20, float(P[-1][1]) + .09 * k), (cam(.75, 0)[0], cam(0, .19)[1] + .16 * k), (float(P[0][0]) + 20, float(P[0][1]) + .09 * k)]), ink("#000", shader=lin(cam(0, .3), cam(0, 0), ["#e07a48", "#c4623a", "#7d3820"])))
        for i in range(5):
            u = (i + 1) / 6
            p = P[int(u * (len(P) - 1))]
            c.drawLine(float(p[0]), float(p[1]) + 4, float(p[0]) + 4, float(p[1]) + .12 * k, ink("#f3e2b4", .9, 5))
        x, y = cam(.52, .33)
        coconut(c, x, y, .075 * k)
        c.drawOval(skia.Rect.MakeLTRB(x - .055 * k, y - .085 * k, x + .055 * k, y - .055 * k), ink("#fff3dc"))
        c.drawPath(poly([(x + 4, y - .06 * k), (x + 16, y - .17 * k), (x + 40, y - .185 * k)], False), ink("#ff6a8a", 1, 6))
        c.restore()

    def draw_(S, t):
        u = seg(t, t_d - .1, t_do + .4, eio)
        S.begin(t, Cam2(lerp(-20, 235, u) + 4 * wob(t, 1, .12), lerp(-20, 30, u) + 4 * wob(t, 2, .1), lerp(1.0, 1.52, u)))
        ds.back(S, t)
        sun_(S, 840, 330, 80)
        haze(S, t, 860, 1290, 6)
        cp.draw(S, t, lambda c: ppl(c, t))

        def th(c):
            a = pulse(t, .5, .7, t_do - .3, t_do)
            if a > 0:
                X, Y = cam(-1.10, RF2 + .52)
                thermo(c, X, Y, 190, 43, 0, 70, col="#ff7a3a", a=a)
                plate(c, X + 40, Y - 70, "43°", "снаружи", a, "#ffb07a")
                v = lerp(43, 23, seg(t, t_p, t_20 + .3))
                X, Y = cam(-.30, .14)
                plate(c, X, Y, f"{v:.0f}°", "внутри", a * seg(t, t_v, t_v + .2), pal(["#ffb07a", "#ffd35e", "#8ff0d8"], (43 - v) / 20))
        S.vec(th)
        for i in range(4):                             # ветерок в зазоре и под крышей
            r = random.Random(i)
            y = (RF1 + .22, RF1 + .30, .52, .38)[i]
            v = (t * .45 + r.random()) % 1.3
            Q = [cam(1.75 - s * 3.4, y + .03 * math.sin(s * 9 - t * 2 + i)) for s in np.linspace(clamp(v - .26), clamp(v), 12)]
            S.vec(lambda c, Q=Q, v=v: c.drawPath(poly(cr(Q, 3), False), ink("#ffffff", .55 * math.sin(math.pi * clamp(v / 1.3)), 5)) if v > .02 else None)
        motes(S, t, 40, 3, (1, .92, .7), a=.45)
    return draw_


# ---------- 8. Жажда опаздывает ----------
@F6.shot(pre=.5, post=1.4, tr=.6, how="mix", y=1660, hot=("час", "жажды", "опаздывает"), grade=dict(vig=.30, sat=1.10, bloom=.45))
def thirst(E):
    k = 400
    cam = Cam(0, 0, k, ox=404, oy=1270)
    ds = Desert("day", 960, 18)
    cp = Camp(cam, seed=8)
    t_p, t_k, t_ch, t_n, t_z, t_o, t_op = E.w("пей"), E.w("каждый"), E.w("час"), E.w("не"), E.w("жажды"), E.w("она"), E.w("опаздывает")
    SP = [t_p + .35, t_p + 1.15, t_ch + .05]                # глотки
    hr = lambda t: sum(seg(t, x - .55, x - .12, eio) for x in SP)
    X = cam(-.15, 0)[0]

    def fn(t):
        q = dict(hip=(0, .13), fl=(.42, .02), fr=(.46, .03), kl=1, kr=1)
        a = pose("smile", chest=(-.02, .55), head=(-.01, .785), hr=(.26, .44), hl=(-.18, .18), tilt=2, ly=-.4, **q)
        d_ = pose("sleep", chest=(-.05, .55), head=(-.07, .78), hr=(.11, .73), hl=(-.18, .18), tilt=22, **q)
        lk = pose("wow", chest=(.0, .555), head=(.02, .79), hr=(.26, .44), hl=(-.18, .18), tilt=4, lx=1, ly=.5, eye=1.1, op=.2, **q)
        hi = pose("grin", chest=(.0, .555), head=(.02, .79), hr=(.36, .80), hl=(-.18, .18), tilt=6, lx=1, ly=.4, **q)
        K = [(0, a)]
        for x in SP:
            K += [(x - .16, a), (x, d_), (x + .20, d_), (x + .36, a)]
        K += [(t_z + .2, a), (t_z + .5, lk), (t_op + .3, lk), (t_op + .6, hi), (99, hi)]
        return alive(dict(keys(t, *K), x=X, y=cam(0, -.50)[1], pack=False), t, 4)
    r_ = 100
    te = t_op + .25                                       # докатилась

    def roll(t):
        u = clamp((t - t_z + .2) / (te - t_z + .2))
        x = lerp(1330, cam(1.42, 0)[0] - 40, eo(u) * .55 + u * .45)
        n = 3.2
        y = cam(0, 0)[1] - r_ * .92 - 120 * abs(math.sin(math.pi * u * n)) * (1 - u) ** .7
        return x, y, -(1330 - x) * .75 * 1.0, u
    E.sfx("amb_wind", 0, -12, dur=E.d + 1, fade=(.5, .7))
    for x in SP:
        E.sfx("sip", x + .02, -5, pan=-.1)
        E.sfx("tick", x - .35, -12)
    for i in range(4):
        E.sfx("leaves_rustle", t_z - .1 + i * .42, -11 + i, pan=.8 - .1 * i, rate=1.3, dur=.4)
    E.sfx("step_sand", te, -8, pan=.5)
    E.sfx("owl_hoot", te + .6, -14, pan=-.5)

    def over(c, t):
        card(c, 60, 300, 300, 300, t, t_p + .0, t_z + .3, lambda c: clock(c, 150, 150, 116, 600 + 60 * hr(t)))
        if t > t_o - .1:
            x, y, *_ = roll(t)
            tag(c, "жажда", min(930, x), y - r_ - 40, t, t_o, size=58, col="#ffd9a0")
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (-10, 0, 1.02, 0), (20, 10, 1.07, 0), seed=11))
        ds.back(S, t)
        v = hr(t) / 3
        sun_(S, lerp(300, 830, v), lerp(330, 420, v), 76)
        haze(S, t, 820, 1250, 6)

        def ppl(c):
            owl(c, cam(-.78, 0)[0], cam(0, -.49)[1], .52 * k, look=(1, .3 if t < t_z else .7), lid=max(.3, owl_blink(t)), wear=shades_owl, sq=1 + .02 * math.sin(t * 2), tilt=3 * math.sin(t * 1.1))

            def fl(c, wh, h, a, kk, z):
                if wh == "r" and z == 0:
                    pr = max(pulse(t, x - .16, x, x + .20, x + .36) for x in SP)
                    flask(c, h[0] + 6, h[1] - 16 * pr, .26 * k, -112 * pr + 8)
            draw(c, t, fn, k, fit="desert", tools=fl)
        cp.draw(S, t, ppl)
        if t > t_z - .2:
            x, y, rt, u = roll(t)
            contact(S, x, cam(0, 0)[1] + 6, 88, .30)
            pn = seg(t, te - .1, te + .2)
            br = 1 + .05 * math.sin(t * 13) * pn
            S.dyn(lambda c: tumble(c, x, y + 4 * math.sin(t * 13) * pn, r_ * br, rt, t, pn, look=(-.9, .1), tilt=12 * (1 - u) * math.sin(t * 9)), DAY_, (x - 140, y - 140, x + 140, y + 150))
            for i in range(3):
                puff(S, t, 1240 - i * 90, cam(0, 0)[1], t_z + .15 + i * .42, 10, i, .8, (.96, .82, .56), .6)
            if pn > 0:
                S.vec(lambda c: sweat(c, t, x, y - r_ * .9, 360, .5, 3))
        motes(S, t, 40, 3, (1, .92, .7), a=.45)
    return draw_


# ---------- 9. До звёзд ----------
@F6.shot(pre=.8, post=3.0, tr=1.0, how="mix", y=1660, hot=("звезды", "спи"), grade=dict(vig=.40, sat=1.08, bloom=.5, bth=.68))
def sleep(E):
    k = 352
    cam = Cam(0, 0, k, ox=520, oy=1250)
    YH = 980
    dd, du, dn = Desert("day", YH, 14), Desert("dusk", YH, 14), Desert("night", YH, 14, stars=260)
    lamps = [(*cam(.98, .40), 1.5 * k, (1, .66, .34), 1.0)]
    cp = Camp(cam, lamps=lamps)
    LN = Light(((.62, .72, .98), (.46, .54, .80)), rim=[(-4, 5, (.65, .85, 1), .7, 2)])
    cn = Camp(cam, "night", LN, LN.mul(.80), lamps)
    t_a, t_t, t_v, t_p, t_z, t_po, t_s = E.w("а"), E.w("тень"), E.w("ветерок"), E.w("пойдем"), E.w("звезды"), E.w("пока"), E.w("спи")
    u1 = lambda t: seg(t, t_p + .2, t_po + .2)              # закат
    u2 = lambda t: seg(t, t_po + .1, t_s + 1.5)             # ночь
    E.sfx("amb_wind", 0, -11, dur=E.d + 1, fade=(.9, 2.2))
    E.sfx("amb_crickets", t_po - .3, -13, dur=E.d - t_po + 1.3, fade=(1.6, 2.2))
    E.sfx("yawn", t_v + .3, -19)
    E.sfx("shine", t_z, -19)

    def draw_(S, t):
        a, b = u1(t), u2(t)
        S.begin(t, Cam2(5 * wob(t, 1, .1), lerp(-10, 20, seg(t, 0, E.d)) + 5 * wob(t, 2, .1), lerp(1.0, 1.10, seg(t, .3, E.d))))
        dd.back(S, t)
        du.back(S, t, a)
        if b > 0:
            S.put(dn.sky, .03, b)
            S.glow(540, 420, 560, "#8a7ad0", .16 * b, 1.6, .03, ey=.55)
            P = dn.st.copy()
            P[:, 6] *= b * (.6 + .4 * np.sin(t * dn.sr[0] * 2 + dn.sr[1]))
            S.dots(P, add=True, p=.03)
        s = seg(t, t_p + .1, t_po + .7, lambda x: x)
        if s < 1:
            sun_(S, lerp(800, 860, s), lerp(330, YH + 110, s ** 1.2), 78, 1 - .4 * s, mix("#fff8dc", "#ffb070", s), mix("#ffcf74", "#ff7a4a", s))
        for i, q in enumerate(((dd, 1.), (du, a), (dn, b))):
            if q[1] > 0:
                S.put(q[0].mesa, .05, q[1])
                for z, p in zip(q[0].d, (.10, .20, .36)):
                    S.put(z, p, q[1]) if i == 0 or True else None
        haze(S, t, 880, 1290, 6 * (1 - a))
        tn = tuple(lerp(lerp(1, u, a), v, b) for u, v in ((1.0, .42), (.72, .52), (.70, .80)))
        fl = flick(t, k=.06) * b * (1 - .35 * seg(t, t_s + 1.0, E.d))
        Lp = Light(tuple(tuple(x * lerp(1, .82, b) for x, _ in zip([p * q for p, q in zip(z, tn)], z)) for z in SHADE.amb), None, [(*q[:4], q[4] * fl) for q in lamps], [(5, -3, tuple(lerp(p, q, b) for p, q in zip((1, .90, .66), (.6, .75, 1))), .5, 2)])
        sl = seg(t, t_v + .9, t_p + .2)
        yw = pulse(t, t_v + .1, t_v + .4, t_v + .9, t_v + 1.2)

        def ppl(c):
            lying(c, t, k * .94, *cam(-.78, -.49), mood="smile", eye=lerp(.75 * blink(t, 3), 0, max(sl, yw)), op=.9 * yw, smile=.7 * (1 - yw), hl=(.10, .86), hr=(.12, .90), fit="desert", blanket=("#efdcae", "#d8bd86", "#a88a58"), stripes="#c4623a", pillow="#fff3e0", br=1 + .5 * sl)
            owl(c, *cam(.84, -.49), .46 * k, sleep=lerp(.0, 1, seg(t, t_t, t_t + 1.4)) if t < t_z else 1, lid=.5, sq=1 + .02 * math.sin(t * 1.5), tilt=4 * math.sin(t * .7), wear=shades_owl)
            if b > 0:
                x, y = cam(1.02, -.49)
                lantern_at(c, x, y - .30 * k, .30 * k, 0, on=True) if False else None
        cp.draw(S, t, ppl, Lp, tint=tn, lamp=fl, alt=(cn, b))
        x, y = cam(.98, .56)
        if b > 0:                                      # фонарь под нижней крышей
            S.dyn(lambda c: (c.drawLine(x, cam(0, RF1 - .05)[1], x, y, ink("#3a4147", 1, 4)), lantern_at(c, x, y, .30 * k, 4 * math.sin(t * 1.2))), Lp, (x - 60, y - 120, x + 60, y + 120))
            S.glow(x, y + .16 * k, 1.2 * k, "#ff9a40", .30 * fl, 2)
            S.glow(x, y + .16 * k, .2 * k, "#ffe0a0", .40 * fl, 1.6)
        tw = t - t_po - .1
        if tw > 0:                                     # фенек пришёл на ночлег
            te = t_po + 2.0
            X = lerp(1220, 940, seg(t, t_po + .1, te, lambda x: ss(x)))
            cu = seg(t, te + .1, te + .45)
            Lf = Light(tuple(tuple(lerp(p, q, b) for p, q in zip(x, y)) for x, y in zip(((.95, .74, .74), (.70, .52, .56)), ((.62, .70, .94), (.42, .48, .70)))), rim=[(-5, 4, (1, .80, .5), .5 * b, 2)])
            yy = cam(0, 0)[1] + 8
            if cu < 1:
                S.dyn(lambda c: fox(c, X, yy, 158, -1, ph=(t * 1.25) if t < te else None, t=t, sniff=.5 * cu, **FEN), Lf, (X - 200, yy - 190, X + 200, yy + 12))
            if cu > 0:
                S.dyn(lambda c: (c.saveLayerAlpha(None, int(255 * cu)), fox(c, X, yy, 158, -1, curl=1, t=t, **FEN), c.restore()), Lf, (X - 200, yy - 190, X + 200, yy + 12))
        S.vec(lambda c: zzz(c, t, *cam(-.72, -.08), t_s + .4, .8))
        motes(S, t, 40, 3, (1, .92, .7), a=.4 * (1 - b))
        end_fade(S, E, t)
    return draw_


if __name__ == "__main__":
    main(F6)
