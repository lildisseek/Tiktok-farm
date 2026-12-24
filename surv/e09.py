"""Серия 9 «Пещера в грозу»."""
from cave import *

F9 = mk(9, "peshchera", "Пещера в грозу", music=dict(key=-3, bpm=74, seed=9, form="ACBA", lead="ocarina", arp="orchestral_harp"), cover=(9, 6.2, ["ПЕЩЕРА", "В ГРОЗУ"], 400, dict(sub=100, size=160, cam=(0, -20, .92))))
STL = Light(((.62, .66, .92), (.42, .44, .66)), sun=(.6, -.7, (.75, .82, 1), .20), rim=[(4, 4, (.75, .85, 1), .6, 2)])
CVL = Light(((.44, .42, .56), (.34, .31, .42)))
MK = lambda k=285, ox=24, oy=1300: Cam(0, 0, k, ox=ox, oy=oy)
FX, WX_ = 2.20, 2.62                                      # костёр, стенка


def firelamps(cam, k_=1., x=FX):
    return [(*cam(x, .30), 1.75 * cam.k, FIREL, 1.15 * k_)]


def moss_owl(c, T, s, z):
    pass


# ---------- 1. Кто дома ----------
@F9.shot(pre=.5, post=1.5, y=1660, hot=("гроза", "пещера", "кто", "дома"), grade=dict(vig=.42, sat=1.08, bloom=.55))
def hook(E):
    G, k = 1370, 316
    pk = Peaks("storm", 1080, 3, 8)
    f = lambda x: G + 10 * math.sin(x * .008)
    CXX, CYY = 800, G - 8                                  # вход

    def cl(c):
        A = ragged([(470, H + MY), (505, G + 60), (548, G - 170), (520, G - 330), (596, G - 520), (570, G - 690), (668, G - 860), (742, G - 1020), (860, G - 1090), (W + MX, G - 1150)], 15, 5, 7)
        P = [tuple(map(float, z)) for z in A] + [(W + MX, H + MY)]
        c.drawPath(poly(P), ink("#000", shader=lin((500, 300), (900, G), ["#8d8aa8", "#6b6786", "#45415c"])))
        rock_tex(c, poly(P), 440, 200, W + MX, H, 8, ["#b0adc8", "#827e9c", "#5d5975", "#383449"], 80, 18)
        c.drawPath(poly(A, False), ink("#c9c8e2", .7, 6))
        q = blob([(CXX - 178, CYY + 14), (CXX - 172, CYY - 200), (CXX - 110, CYY - 372), (CXX + 14, CYY - 432), (CXX + 130, CYY - 384), (CXX + 190, CYY - 210), (CXX + 196, CYY + 14)])
        c.drawPath(q, ink("#2c293c", 1, 46))
        c.drawPath(q, ink("#a5a2bf", .55, 8))
        c.drawPath(q, ink("#000", shader=lin((CXX, CYY - 420), (CXX, CYY), ["#0a0a12", "#100f18", "#1a1824"])))
        for i, (x, y, s) in enumerate(((CXX - 214, CYY + 6, 66), (CXX - 160, CYY + 26, 40), (CXX + 214, CYY + 14, 74), (CXX + 160, CYY + 32, 38))):
            stone_(c, x, y - s * .4, s, i + 3, "#8a86a2")
    clf = bake(cl, STL.but(rim=[]))

    def gr(c):
        X = range(-MX - 40, W + MX + 60, 14)
        b = poly([(x, f(x)) for x in X] + [(W + MX + 60, H + MY), (-MX - 40, H + MY)])
        c.drawPath(b, ink("#000", shader=lin((0, G), (0, H), ["#6a6684", "#4a4662", "#2f2c42"])))
        rock_tex(c, b, -MX, G, W + MX, H + MY, 12, ["#9a96b4", "#6e6a88", "#4b4763", "#2c293c"], 60, 16)
        c.drawPath(poly([(x, f(x)) for x in X], False), ink("#aeabc8", .8, 6))
        grass(c, f, -MX, 560, 120, 40, ["#4a5a58", "#647672", "#7f918a"], 4, lean=.4)
    g = bake(gr, STL.but(rim=[]), box=(-MX, G - 70, W + MX, H + MY))
    t_z, t_g, t_v, t_p, t_n, t_s, t_k, t_d = E.w("застала"), E.w("горах"), E.w("вот"), E.w("пещера"), E.w("но"), E.w("спроси"), E.w("кто"), E.w("дома")
    FT = (t_z + .02, t_p + .30, t_d + .62)
    X = 420

    def fn(t):
        a = walkto(t, -260, X, -.6, t_v + .1, 0, k, sp=1.12, mood="scared")
        w = pose("wow", hr=(.40, .98), hl=(-.10, .66), chest=(.02, 1.02), head=(.05, 1.245), tilt=2, lx=1)
        sh = pose("wow", hr=(.26, 1.24), hl=(-.12, .66), chest=(.05, 1.0), head=(.10, 1.21), tilt=-4, lx=1, op=.9, eye=.8)
        bk = pose("scared", hip=(-.04, .59), chest=(-.10, .99), head=(-.12, 1.21), hr=(.10, 1.02), hl=(-.22, .96), tilt=8, lx=1, eye=1.35)
        o = .55 + .45 * abs(math.sin(t * 9))
        if t < t_v + .1:
            p = a
        else:
            s2 = dict(sh, op=o if t_s - .1 < t < t_d + .3 else .2)
            p = keys(t, (t_v + .1, a), (t_v + .35, w), (t_n + .1, w), (t_s - .15, s2), (t_d + .55, s2), (t_d + .72, bk, eo), (99, bk))
        x = p.get("x", X) if t < t_v + .1 else X - 54 * seg(t, t_d + .56, t_d + .74)
        return alive(dict(p, x=x, y=f(x) + 6), t, 3)
    steps(E, "step_gravel", -260, X, -.6, t_v + .1, k, 1.12, gain=-9)
    E.sfx("amb_rain", 0, -7, dur=E.d + 1, fade=(.3, .7))
    E.sfx("amb_wind", 0, -14, dur=E.d + 1, fade=(.3, .7))
    E.sfx("thunder", FT[0] + .10, -6)
    E.sfx("thunder", FT[1] + .25, -8, rate=.9)
    E.sfx("thunder_far", FT[2] + .3, -8)
    for i in range(5):
        E.sfx("blip_eye", t_d + .20 + i * .13, -14, rate=1 + .1 * i, pan=.4)
    ttl = title_over("пещера в грозу", y=290)
    E.over = ttl

    def draw_(S, t):
        fl = flash(t, *FT)
        u = seg(t, t_n, t_d + .4, eio)
        S.begin(t, Cam2(lerp(-30, 150, u) + 6 * wob(t, 1, .2) + 10 * fl * math.sin(t * 60), lerp(-20, 130, u) + 5 * wob(t, 2, .2), lerp(1.0, 1.32, u)))
        pk.back(S, t, fl)
        pk.clouds(S, t, fl, v=2.4)
        for i, t0 in enumerate(FT[:2]):
            a = max(0, 1 - (t - t0) / .22) if t > t0 else 0
            if a > 0:
                S.vec(lambda c: bolt_(c, ((250, 60), (380, 120))[i], ((150, 900), (300, 980))[i], 5 + i * 3, 11, a), .12)
        rain_(S, t, 220, 1, 1500, (30, 70), (.10, .26), (1, 1.8), -.34)
        tn = tuple(1 + 1.0 * fl * q for q in (.8, .9, 1.2))
        S.put(clf, 1, tint=tn)
        S.put(g, 1, tint=tn)
        if t > t_s - .1:                                # крик уходит в темноту
            for i in range(4):
                v = (t - t_s - i * .22) / .7
                if 0 < v < 1 and t < t_d + 1.0:
                    x, y = X + 90 + 210 * v, G - 1.16 * k
                    S.vec(lambda c: c.drawArc(skia.Rect.MakeLTRB(x - 40 - 40 * v, y - 60 - 60 * v, x + 20 + 20 * v, y + 60 + 60 * v), -42, 84, False, ink("#fff3d6", .85 * math.sin(math.pi * v), 8)))
        eyes(S, t, CXX + 10, CYY - 262, 2.2, "#ffb52a", t_d + .20, 1, 1)
        for i, (x, y, s, cl_) in enumerate(((-96, -330, .75, "#ff7a5a"), (100, -350, .72, "#ff7a5a"), (-60, -110, .85, "#9af06a"), (112, -140, .80, "#9af06a"))):
            eyes(S, t, CXX + x, CYY + y, s, cl_, t_d + .33 + i * .13, i + 2, 1)
        q = {**P0, **fn(t)}
        ox = q["x"] - 118 + (28 * seg(t, t_d + .56, t_d + .74))
        contact(S, q["x"], f(q["x"]) + 8, 76, .35)
        Lh = Light(tuple(tuple(v * (1 + .8 * fl) for v in z) for z in STL.amb), STL.sun, (), STL.rim)
        S.dyn(lambda c: owl(c, ox, f(ox) + 10 - 14 * abs(math.sin(t * 10)) * (t < t_v), 134, look=(.9, .3), lid=lerp(max(.3, owl_blink(t)), 0, seg(t, t_d + .5, t_d + .6)), wing=.5 * pulse(t, t_d + .5, t_d + .62, t_d + 1.0, t_d + 1.3), sq=1 - .12 * seg(t, t_d + .5, t_d + .65), wear=hood), Lh, (ox - 130, G - 200, ox + 130, G + 40))
        man(S, t, fn, k, Lh, "forest", sh=0, wind=1.)
        rain_(S, t, 260, 9, 1900, (70, 170), (.12, .34), (1.4, 3.0), -.34)
        if fl > .02:
            S.vec(lambda c: c.drawRect(skia.Rect.MakeLTRB(-MX, -MY, W + MX, H + MY), ink("#cfd8ff", .30 * fl)))
    return draw_


def hood(c, T, s, z):
    """Сова в дождевике."""
    if z == 1:
        P = [T(-.36, .50), T(-.40, .78), T(-.30, 1.04), T(0, 1.16), T(.30, 1.04), T(.40, .78), T(.36, .50), T(.28, .60), T(.31, .80), T(.20, .95), T(0, 1.0), T(-.20, .95), T(-.31, .80), T(-.28, .60)]
        c.drawPath(blob(P, 6), ink("#000", shader=lin(T(-.3, 1.1), T(.3, .5), ["#ff8a5a", "#e2553a", "#a2341f"])))


# ---------- 2. Извинись и уходи ----------
@F9.shot(pre=.5, post=1.4, tr=.7, how="dark", y=1690, hot=("следы", "кости", "подстилка", "уходи"), grade=dict(vig=.46, sat=1.08, bloom=.5))
def guest(E):
    G, k = 1400, 316
    L = Light(((.98, .94, .90), (.76, .70, .68)))
    f = lambda x: G + 8 * math.sin(x * .01)
    BX, BY = 806, G + 8

    def bg(c):
        c.drawRect(skia.Rect.MakeLTRB(-MX, -MY, W + MX, H + MY), ink("#000", shader=lin((0, 0), (0, G), ["#6d6270", "#8f8084", "#9c8b86"])))
        rock_tex(c, poly([(-MX, -MY), (W + MX, -MY), (W + MX, G + 20), (-MX, G + 20)]), -MX, -MY, W + MX, G, 21, ["#b9a59a", "#8d7c7c", "#6d5f66", "#4a4048"], 110, 26)
        r = random.Random(6)
        for i in range(9):                             # сталактиты
            x = -60 + i * 145 + r.uniform(-30, 30)
            h, w_ = r.uniform(120, 330), r.uniform(34, 62)
            c.drawPath(blob([(x - w_, -MY), (x - w_ * .8, 60), (x - w_ * .3, h * .7), (x, h), (x + w_ * .25, h * .66), (x + w_ * .8, 50), (x + w_, -MY)], 6), ink("#000", shader=lin((x - w_, 0), (x + w_, 0), ["#a3949a", "#7d7078", "#4f454e"])))
    b_ = bake(bg, L)

    def gr(c):
        X = range(-MX - 40, W + MX + 60, 14)
        b = poly([(x, f(x)) for x in X] + [(W + MX + 60, H + MY), (-MX - 40, H + MY)])
        c.drawPath(b, ink("#000", shader=lin((0, G), (0, H), ["#a59080", "#74655f", "#453c40"])))
        rock_tex(c, b, -MX, G + 30, W + MX, H + MY, 22, ["#b9a594", "#8f7f78", "#655858", "#40373c"], 50, 12)
        c.drawPath(poly([(x, f(x)) for x in X], False), ink("#d8c6b2", .8, 6))
        tracks(c, 250, G + 78, 62, 5, 66)
        for x, y, s, a in ((566, G + 26, 120, -14), (628, G + 52, 92, 24), (520, G + 62, 80, 62)):
            bone(c, x, y, s, a)
        r = random.Random(8)
        for i in range(260):                           # лежанка
            x = BX + r.gauss(0, 120)
            if abs(x - BX) > 285:
                continue
            y = G + r.uniform(2, 44) * (1 - (abs(x - BX) / 300) ** 2) + 2
            c.drawLine(x, y, x + r.uniform(-54, 54), y + r.uniform(-15, 12), ink(r.choice(["#c9a45e", "#a8803f", "#e0c27e", "#8a6a34"]), .95, 5))
    g = bake(gr, L.but(rim=[]), box=(-MX, G - 40, W + MX, H + MY))
    t_p, t_ps, t_sl, t_ko, t_te, t_pd, t_iz, t_u = E.w("посвети"), E.w("послушай"), E.w("следы"), E.w("кости"), E.w("теплая"), E.w("подстилка"), E.w("извинись"), E.w("уходи")
    on = lambda t: seg(t, t_p + .05, t_p + .10)
    HX0 = 150

    def tgt(t):
        return kf(t, (0, (330, G - 260)), (t_p + .1, (330, G - 260)), (t_ps + .6, (560, G - 420), eio), (t_sl - .1, (400, G + 40), eio), (t_ko - .15, (400, G + 40)), (t_ko + .12, (582, G + 10), eio), (t_te - .1, (582, G + 10)), (t_te + .55, (1010, G - 40), eio), (t_pd + .75, (760, G - 90), eio), (t_u + .1, (760, G - 90)), (t_u + .7, (430, G - 20), eio), (99, (300, G)))

    def fn(t):
        a = pose("focus", hr=(.34, .92), hl=(-.10, .64), chest=(.02, 1.01), head=(.05, 1.235), tilt=0, lx=1)
        ls = pose("wow", hr=(.34, .92), hl=(.12, 1.26), chest=(.04, 1.0), head=(.08, 1.22), tilt=-10, lx=.6, ly=.6)
        dn = pose("focus", hr=(.34, .80), hl=(-.10, .64), chest=(.05, .98), head=(.10, 1.19), tilt=-12, ly=-1, lx=.6)
        sc = pose("scared", hr=(.32, .92), hl=(-.02, 1.16), chest=(-.05, 1.0), head=(-.06, 1.23), tilt=6, lx=1, eye=1.4, op=.3)
        bw = pose("smile", hr=(.30, .82), hl=(.10, .84), hip=(-.10, .58), chest=(.12, .90), head=(.26, 1.06), tilt=-26, eye=0)
        u = seg(t, t_u + .05, t_u + 1.7, lambda x: x)
        x = HX0 - 420 * u
        p = keys(t, (t_ps - .3, a), (t_ps, ls), (t_ps + .7, ls), (t_sl, dn), (t_te - .1, dn), (t_te + .2, a), (t_pd + .35, a), (t_pd + .55, sc, eo), (t_iz - .1, sc), (t_iz + .2, bw), (t_u - .15, bw), (t_u + .1, dict(sc, hl=(-.10, .70), op=0)), (99, dict(sc, hl=(-.10, .70), op=0)))
        if u > 0:                                      # на цыпочках назад
            w = math.sin(t * 9)
            p = dict(p, fl=(-.09 + .10 * w, .06 + .05 * max(0, -math.cos(t * 9))), fr=(.09 - .10 * w, .06 + .05 * max(0, math.cos(t * 9))), hip=(0, .64))
        return alive(dict(p, x=x, y=G + 14, pack=False), t, 4)
    E.sfx("amb_drops", 0, -8, dur=E.d + 1, fade=(.5, .7))
    E.sfx("amb_room", 0, -24, dur=E.d + 1, fade=(.5, .7))
    E.sfx("ratchet", t_p + .02, -10, dur=.12)
    for x in (t_sl, t_ko):
        E.sfx("pop", x - .05, -17, rate=.8)
    for i in range(3):
        E.sfx("boar_grunt", t_te + .55 + i * 1.35, -10 if i else -7, rate=.55, pan=.4)
    for i in range(5):
        E.sfx("step_gravel", t_u + .15 + i * .32, -20, pan=-.6)

    def over(c, t):
        for t0, s, t1 in ((t_sl, "следы", t_ko - .1), (t_ko, "кости", t_te - .1)):
            tag(c, s, 540, 330, t, t0 - .1, t1, size=62, col=HOT)
        tag(c, "занято", 540, 330, t, t_pd + .55, t_u + .4, size=62, col="#ff9a7a")
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (-20, 0, 1.0, 0), (20, 20, 1.05, 0), seed=6))
        S.put(b_, .92)
        S.put(g, 1)
        S.dyn(lambda c: bear(c, BX + 20, BY + 14, 520, t), L, (BX - 340, BY - 330, BX + 330, BY + 40))
        S.vec(lambda c: zzz(c, t, BX - 200, BY - 250, t_te + .2, 1.2))
        smoke(S, t, BX + 40, BY - 250, 7, 5, 190, 90, (1, .95, .9), .16, (16, 64), 10)
        q = {**P0, **fn(t)}
        h = hand(q, k)
        contact(S, q["x"], G + 16, 74, .3)

        def tl(c, wh, hh, a, kk, z):
            if wh == "r" and z == 1:
                x, y = tgt(t)
                an = math.atan2(y - hh[1], x - hh[0])
                d = np.array([math.cos(an), math.sin(an)])
                p0, p1 = np.array(hh) - d * 26, np.array(hh) + d * 44
                c.drawLine(*map(float, p0), *map(float, p1), ink("#2a3036", 1, 24))
                c.drawLine(*map(float, p1), *map(float, p1 + d * 12), ink("#ffe9a8" if on(t) else "#7d878f", 1, 32, cap="b"))
        S.dyn(lambda c: owl(c, q["x"] - 104, G + 18 - 6 * abs(math.sin(t * 9)) * (t > t_u), 132, look=(1, .2), lid=lerp(max(.3, owl_blink(t)), 0, seg(t, t_pd + .5, t_pd + .6)), wear=hood), L, (q["x"] - 230, G - 170, q["x"] + 20, G + 40))
        man(S, t, fn, k, L, "forest", tools=tl, sh=0)
        o = on(t)
        x, y = tgt(t)
        x += 7 * wob(t, 3, 1.1)
        y += 6 * wob(t, 4, 1.3)
        an = math.atan2(y - h[1], x - h[0])
        n = np.array([-math.sin(an), math.cos(an)])
        big = seg(t, t_te + .3, t_pd + .6)
        r_ = lerp(150, 285, big)
        A = np.array(h) + np.array([math.cos(an), math.sin(an)]) * 52
        torch(S, [tuple(A - n * 12), tuple(np.array([x, y]) - n * r_ * .8), tuple(np.array([x, y]) + n * r_ * .8), tuple(A + n * 12)], (x, y, r_, .82 * r_), amb=(.21, .22, .33), k=o)
        S.glow(float(A[0]), float(A[1]), 60, "#fff0b8", .8 * o, 1.5)
        S.dots([(random.Random(i).uniform(0, W), (random.Random(i + 50).uniform(300, G) + 14 * t * (1 + i % 3)) % G, 2.4, 1, .95, .8, .35 * o) for i in range(24)], add=True)
    return draw_


# ---------- 3. Молния прыгает ----------
@F9.shot(pre=.5, post=1.5, tr=.7, how="mix", y=1690, hot=("входа", "молния", "прыгать"), grade=dict(vig=.42, sat=1.08, bloom=.6))
def jump(E):
    cam = MK()
    k = cam.k
    pk = Peaks("storm", 1240, 5, 7, cy=(40, 420))
    cv = Cave(cam, STL, Light(((.60, .60, .82), (.44, .44, .62))))
    t_v, t_n, t_l, t_m, t_u, t_p, t_ch = E.w("входа"), E.w("не"), E.w("ложись"), E.w("молния"), E.w("умеет"), E.w("прыгать"), E.w("через")
    T1, T2 = t_m + .05, t_p + .02
    TP, BT = cam(1.36, 4.22), cam(3.02, .02)
    LIP = cam(2.97, 1.98)

    def fn(t):
        q = dict(hip=(0, .13), kl=1, kr=1)
        a = pose("smile", chest=(-.16, .52), head=(-.18, .75), hr=(-.10, .84), hl=(-.34, .82), fl=(.44, .02), fr=(.48, .03), tilt=14, eye=0, **q)
        b = pose("wow", chest=(-.06, .55), head=(-.05, .79), hr=(.12, .14), hl=(-.26, .12), fl=(.42, .02), fr=(.46, .03), tilt=10, lx=.6, ly=.9, **q)
        z = pose("scared", hip=(0, .62), chest=(0, 1.03), head=(0, 1.26), hr=(.36, 1.18 + .02 * math.sin(t * 60)), hl=(-.36, 1.16), fl=(-.16, .06), fr=(.18, .02), eye=1.5, op=.7, lx=1, tilt=2)
        s = pose("cold", hip=(0, .13), chest=(-.04, .54), head=(-.02, .77), hr=(.22, .34), hl=(.14, .36), fl=(.19, .0), fr=(.24, .01), kl=1, kr=1, tilt=-4, lx=1)
        u = seg(t, T2 + .02, T2 + .42)
        x = lerp(2.10, .95, u)
        j = .55 * math.sin(math.pi * u)
        p = keys(t, (T1, a), (T1 + .14, b), (T2, b), (T2 + .10, z, eo), (T2 + .60, z), (T2 + 1.0, s), (99, s))
        return alive(dict(p, x=cam(x, 0)[0], y=cam(0, j)[1] + 4, pack=False), t, 5)
    E.sfx("amb_rain", 0, -8, dur=E.d + 1, fade=(.5, .7))
    E.sfx("amb_wind", 0, -16, dur=E.d + 1, fade=(.5, .7))
    E.sfx("thunder", T1 + .02, -7)
    E.sfx("thunder", T2 + .02, -6, rate=1.15)
    E.sfx("nail_ping", T2, -10, rate=.5)
    E.sfx("step_gravel", T2 + .44, -8, pan=-.2)
    E.sfx("owl_hoot", T2 + .9, -12, pan=.1)

    def draw_(S, t):
        fl = max(flash(t, T1), flash(t, T2, T2 + .22, T2 + .44))
        S.begin(t, cam_move(t, E.d, (-10, -10, 1.0, 0), (20, 10, 1.05, 0), seed=7))
        S.cam.x += 16 * fl * math.sin(t * 70)
        pk.back(S, t, fl)
        pk.clouds(S, t, fl, v=2.2)
        rain_(S, t, 200, 1, 1500, (30, 70), (.10, .26), (1, 1.8), -.30)
        a1 = max(0, 1 - (t - T1) / .30) if t > T1 else 0
        if a1 > 0:
            S.vec(lambda c: bolt_(c, (900, -120), TP, 7, 13, a1), 1)
        tn = tuple(1 + .9 * fl * q for q in (.8, .9, 1.2))
        zp = seg(t, T2, T2 + .05) * (1 - seg(t, T2 + 1.1, T2 + 1.5))     # волосы и перья дыбом

        def ppl(c):
            x = lerp(1.62, .52, seg(t, T2 + .05, T2 + .5))
            X, Y = cam(x, .01 + .5 * math.sin(math.pi * seg(t, T2 + .05, T2 + .5)))
            owl(c, X, Y, .47 * k, look=(1, .2), lid=lerp(max(.3, owl_blink(t)), 0, zp), wing=.6 * zp, wear=lambda c, T, s, z: puffed(c, T, s, z, zp), sq=1 + .10 * zp)
            draw(c, t, fn, k, fit="forest", scarf=False)
        cv.draw(S, t, ppl, CVL.but(rim=[(6, 3, (.75, .85, 1), .7 + 1.2 * fl, 2)]).mul(1.35 + .9 * fl), tint=tn)
        rain_(S, t, 160, 9, 1900, (70, 170), (.10, .28), (1.4, 3.0), -.30) if False else None
        a2 = max(0, 1 - ((t - T2) % .22) / .20) * (T2 < t < T2 + .66)
        n = int((t - T2) / .055) if t > T2 else 0
        if a2 > 0:
            def bz(c):
                bolt_(c, TP, cam(2.70, 2.66), 20 + n % 5, 9, a2, 2, amp=.05)
                bolt_(c, cam(2.70, 2.66), LIP, 30 + n % 5, 10, a2, 1, amp=.08)
                bolt_(c, LIP, BT, 40 + n % 7, 14, a2, 3, amp=.12)
            S.vec(bz)
            for p in (LIP, BT):
                S.glow(*p, 260, "#b8c8ff", .9 * a2, 1.6)
        cross(S.c, cam(2.62, 0)[0], cam(0, .95)[1], 74, t, t_l - .05, w=17) if t < T2 - .05 else None
        if t > T2 + .65:
            def dm(c):
                u = seg(t, T2 + .7, T2 + 1.0)
                a, b = cam(1.45, .34), cam(2.95, .34)
                arrow(c, [((a[0] + b[0]) / 2, a[1]), a], u, 8, HOT)
                arrow(c, [((a[0] + b[0]) / 2, a[1]), b], u, 8, HOT)
                tag(c, "вглубь", cam(2.2, 0)[0], cam(0, .64)[1], t, T2 + .75, size=56, col=HOT)
            S.vec(dm)
        if fl > .02:
            S.vec(lambda c: c.drawRect(skia.Rect.MakeLTRB(-MX, -MY, W + MX, H + MY), ink("#d8e0ff", .32 * fl)))
    return draw_


def puffed(c, T, s, z, k):
    """Перья дыбом."""
    if z == 1 and k > .02:
        for i in range(22):
            a = lerp(-.4, 3.54, i / 21)
            x, y = .34 * math.cos(a), .60 + .40 * math.sin(a)
            d = .15 * k * (1 + .4 * (i % 2))
            c.drawPath(poly([T(x - .035 * math.sin(a), y + .035 * math.cos(a)), T(x + d * math.cos(a), y + d * math.sin(a)), T(x + .035 * math.sin(a), y - .035 * math.cos(a))]), ink("#a37c5a"))


# ---------- 4. Чертёж ----------
PL = dict(k=268, ox=96, oy=1190)


@F9.shot(pre=.75, post=.6, tr=.7, how="paper", y=1538, grade=dict(vig=.5, sat=1.05, bloom=.25, bth=.75), hot=("костер", "стенка", "ты"))
def blueprint(E):
    cam = Cam(0, 0, PL["k"], ox=PL["ox"], oy=PL["oy"])
    k = cam.k
    t_k, t_kr, t_z, t_s, t_t, t_o, t_sk = E.w("костер"), E.w("краем"), E.w("за"), E.w("стенка"), E.w("ты"), E.w("огнем"), E.w("скалой")
    FX2 = 2.55

    def lines(c):
        L_(c, cr([cam(*p) for p in CEIL], 5), 4)
        L_(c, cr([cam(*p) for p in CLIFF[:7]], 4), 3.6)
        L_(c, [cam(-.10, 0), cam(1, .01), cam(2.4, -.01), cam(3.10, 0), cam(3.34, -.10), cam(3.44, -.42), cam(3.62, -.60)], 4)
        r = random.Random(4)
        for i in range(24):                            # штриховка породы
            u = i / 23
            P = cr([cam(*p) for p in CEIL], 7)
            p = P[int(u * (len(P) - 1))]
            L_(c, [(float(p[0]), float(p[1]) - 5), (float(p[0]) - 26, float(p[1]) - 40 - r.uniform(0, 16))], 1.8, .55)
        for i in range(11):
            x = .05 + i * .29
            L_(c, [cam(x, -.03), cam(x - .10, -.15)], 1.8, .55)
        c.drawPath(poly([cam(2.95, 1.98), cam(2.95, .02)], False), ink(INK, .55, 2.4, dash=(10, 9)))

    def dims(c, t):
        a = seg(t, t_k - .1, t_k + .3)
        if a > 0:                                      # костёр
            x, y = cam(FX2, .0)
            for d in (-1, 1):
                c.drawLine(x - 40 * d, y - 4, x + 34 * d, y - 26, ink(HOT, a, 7))
            for q, h in ((0, 118), (-22, 82), (22, 76)):
                h *= a * (1 + .10 * math.sin(t * 11 + q))
                c.drawPath(blob([(x + q - 17, y - 26), (x + q - 13, y - 26 - h * .5), (x + q + 3 * math.sin(t * 9 + q), y - 26 - h), (x + q + 15, y - 26 - h * .45), (x + q + 17, y - 26)]), ink(HOT, a, 4.5))
        b = pulse(t, t_kr - .15, t_kr + .2, t_z + .2, t_z + .6)
        if b > 0:
            c.drawPath(poly([cam(2.95, 1.98), cam(2.95, .3)], False), ink(HOT, b, 6, dash=(16, 11)))
            c.drawCircle(*cam(2.95, 2.0), 34 * lerp(1.7, 1, b), ink(HOT, b, 5))
        s = t - t_s + .2
        if s > 0:                                      # стенка по камню
            n = 0
            for j in range(4):
                for i in range(2):
                    v = spring(s - n * .055, 2.6, .55) if s > n * .055 else 0
                    n += 1
                    if v > 0:
                        x, y = cam(3.02 + .13 * i - .02 * (j % 2), .075 + .145 * j)
                        c.drawOval(skia.Rect.MakeLTRB(x - 20 * v, y - 17 * v, x + 20 * v, y + 17 * v), ink(HOT, 1, 4.5))
        u = seg(t, t_t - .1, t_t + .45)
        if u > 0:
            stick(c, *cam(2.12, .11), k, 1.52, u=u, rot=-90)
        for t0, p0, p1 in ((t_o, (2.12, .62), (FX2 - .16, .50)), (t_sk, (.48, .62), (.06, .62))):
            v = seg(t, t0 - .1, t0 + .25)
            if v > 0:
                arrow(c, [cam(*p0), cam(*p1)], v, 7, HOT)
        if t > t_o - .1:
            tag(c, "ты", *cam(1.28, .62), t, t_o - .1, size=50, col=HOT)
    sf = blueprint_scene(E, lines, dims, "ПЕЩЕРА", view="в разрезе", b=2.6)
    E.sfx("match", t_k - .1, -14)
    for i in range(4):
        E.sfx("stone", t_s - .15 + i * .12, -14, rate=1 + .1 * i)
    return sf


# ---------- 5. Макет ----------
def earclip(P):
    """Триангуляция простого многоугольника (вершины против часовой)."""
    P = [tuple(p) for p in P]
    ar = sum(P[i - 1][0] * P[i][1] - P[i][0] * P[i - 1][1] for i in range(len(P)))
    I = list(range(len(P))) if ar > 0 else list(range(len(P)))[::-1]
    o = []
    cr_ = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    g = 0
    while len(I) > 3 and g < 9999:
        g += 1
        for j in range(len(I)):
            a, b, c = I[j - 1], I[j], I[(j + 1) % len(I)]
            if cr_(P[a], P[b], P[c]) <= 1e-9:
                continue
            if any(cr_(P[a], P[b], P[m]) >= 0 and cr_(P[b], P[c], P[m]) >= 0 and cr_(P[c], P[a], P[m]) >= 0 for m in I if m not in (a, b, c)):
                continue
            o.append((a, b, c))
            I.pop(j)
            break
        else:
            break
    if len(I) == 3:
        o.append(tuple(I))
    return [(P[a], P[b], P[c]) for a, b, c in o]


def cave3():
    M = Maket()
    q = random.Random(4)
    y0, y1 = -1.05, 1.05
    top = [(2.95, 2.00), (3.02, 2.24), (2.66, 2.56), (2.10, 2.92), (1.2, 3.16), (.2, 3.10), (-.62, 2.62), (-.80, 1.5), (-.84, -.02)]
    ce = [(-.02, -.02), (-.06, .45), (.10, 1.00), (.60, 1.42), (1.30, 1.64), (2.10, 1.74), (2.70, 1.83)]
    R_ = M.part("rock")
    prof = ce + top                                     # (x, z)
    T = earclip(prof)
    A = np.array([[(p[0], y0, p[1]) for p in t] for t in T])
    B = np.array([[(p[0], y1, p[1]) for p in t[::-1]] for t in T])
    uv = lambda X: np.stack([X[..., 0] * .5, X[..., 2] * .5], -1)
    R_.tri(A, np.tile([0., -1, 0], (len(A), 3, 1)), uv(A), "soil", "#8d8496", 801)
    R_.tri(B, np.tile([0., 1, 0], (len(B), 3, 1)), uv(B), "soil", "#8d8496", 802)
    n = len(prof)
    for i in range(n - 1):
        a, b = np.array(prof[i]), np.array(prof[i + 1])
        d = (b - a) / np.linalg.norm(b - a)
        # наружу от тела: проверяем знаком площади
        nn = np.array([d[1], -d[0]])
        ar = sum(prof[j - 1][0] * prof[j][1] - prof[j][0] * prof[j - 1][1] for j in range(n))
        nn = nn if ar > 0 else -nn
        m = 5
        for j in range(m):
            ya, yb = lerp(y0, y1, j / m), lerp(y0, y1, (j + 1) / m)
            Q = [(a[0], ya, a[1]), (b[0], ya, b[1]), (b[0], yb, b[1]), (a[0], yb, a[1])]
            w = nn + np.array([q.uniform(-.13, .13), q.uniform(-.13, .13)])
            R_.quad(Q, "soil", mul("#9a90a4" if i >= len(ce) - 1 else "#b09a8c", q.uniform(.92, 1.08)), n=(w[0], q.uniform(-.12, .12), w[1]), two=True, idn=811 + (i >= len(ce) - 1))
        R_.E.append(((a[0], y0, a[1]), (b[0], y0, b[1])))
        R_.E.append(((a[0], y1, a[1]), (b[0], y1, b[1])))
    g = M.part("ground")
    g.box(-.84, y0, -.26, 4.35, y1 - y0, .25, "soil", "#a39482")
    w = M.part("wall")
    r = random.Random(3)

    def ball(p, c, a, b, h, col):
        p.surf(lambda u, v: (c[0] + a * math.cos(2 * math.pi * u) * math.sin(math.pi * v), c[1] + b * math.sin(2 * math.pi * u) * math.sin(math.pi * v), c[2] - h * math.cos(math.pi * v)), 11, 7, None, col)
    for j in range(4):
        for i in range(7):
            y = lerp(-.62, .62, (i + (.5 if j % 2 else .0) + .25) / 7)
            ball(w, (2.98 + r.uniform(-.02, .02), y, .09 + .15 * j), .125, .118, .092, r.choice(["#b0a7b4", "#9a909c", "#c2b9c2"]))
    b = M.part("bed")
    for i in range(70):
        x, y = r.uniform(.35, 1.95), r.uniform(-.42, .42)
        a = r.uniform(-.5, .5)
        b.log((x - .20 * math.cos(a), y - .20 * math.sin(a), .03 + .03 * r.random()), (x + .20 * math.cos(a), y + .20 * math.sin(a), .03 + .04 * r.random()), .014, .010, n=5, col=r.choice(["#4f7a4a", "#3f6640", "#6a8f52"]), t="wood")
    b.box(.42, -.24, .09, 1.40, .48, .09, "cloth", "#c9604a")
    ball(b, (.36, 0, .20), .15, .15, .15, "#e2553a")
    f = M.part("logs")
    for a in (.2, 1.25, 2.3):
        f.log((2.42 - .24 * math.cos(a), -.24 * math.sin(a), .04), (2.42 + .24 * math.cos(a), .24 * math.sin(a), .10), .045, .040, n=8, col="#7a4f33")
    return M.seal()


@F9.shot(pre=1.0, post=1.9, tr=0, how="cut", y=1562, hot=("тепло", "тебе", "дым"), grade=dict(vig=.5, sat=1.05, bloom=.45, bth=.72))
def model(E):
    M = cave3() if not eng.DRY else None
    bp = F9.build(3)
    t_s, t_v, t_t, t_te, t_d, t_u, t_n = E.w("стенка"), E.w("возвращает"), E.w("тепло"), E.w("тебе"), E.w("дым"), E.w("уходит"), E.w("наружу")
    N = [("bed", "Ты", "на ветках", .7), ("logs", "Костёр", "под краем", .8, ()), ("wall", "Стенка", "из камней", .9)]
    J = [.62, .84, 1.06]
    pops = [j - .36 for j in J]
    E.sfx("amb_fire", .9, -10, dur=E.d, fade=(.4, .7))
    E.sfx("whoosh_s", t_te - .1, -15)
    E.sfx("amb_wind", t_d, -18, dur=E.d - t_d + 1, fade=(.5, .7))

    def tick(S, t, on):
        lit = seg(t, 1.05, 1.35)
        k = M.k if hasattr(M, "k") else 200
        x, y = M.pt("logs", (2.42, 0, .10))
        s = .30 * k
        if lit > 0:
            S.vec(lambda c: (flame(c, t, x - s * .3, y, s * 1.1 * lit, 1), flame(c, t, x + s * .3, y, s * 1.0 * lit, 4), flame(c, t, x, y, s * 1.6 * lit, 7)))
            S.glow(x, y - s * .5, 2.6 * k * .5, "#ff8a2a", .50 * lit * flick(t), 1.9)
        h = seg(t, t_v - .3, t_v + .1) * (1 - .6 * seg(t, t_d, t_d + .4))
        if h > 0:                                      # тепло: к стенке и обратно
            def hw(c):
                for j, yy in enumerate((-.42, 0., .42)):
                    for z0, d in ((.36, 0), (.20, .5)):
                        A = [(2.50, yy, z0), (2.72, yy, z0 + .02), (2.84, yy, z0 + .06)]
                        B = [(2.82, yy, z0 + .08), (2.3, yy, z0 + .34), (1.6, yy, z0 + .30), (1.05, yy, z0 + .10)]
                        P = [M.pt("wall", p) for p in cr3(A + B)]
                        v = (t * .75 + j * .33 + d) % 1.3
                        i0, i1 = int(clamp(v - .34) * (len(P) - 1)), int(clamp(v) * (len(P) - 1))
                        if i1 - i0 > 1:
                            c.drawPath(poly(P[i0:i1 + 1], False), ink("#ff7a2a", .95 * h, 9))
                            c.drawPath(poly(P[i0:i1 + 1], False), ink("#ffe08a", .95 * h, 4))
            S.vec(hw)
            q = seg(t, t_te - .1, t_te + .3)
            if q > 0:
                X, Y = M.pt("bed", (1.0, 0, .2))
                S.glow(X, Y, 1.0 * k, "#ff9a3a", .40 * q * h, 1.8)
        d = seg(t, t_d - .15, t_d + .3)
        if d > 0:                                      # дым за край
            P = []
            r = random.Random(4)
            for i in range(34):
                T, ph, yy = r.uniform(1.7, 2.7), r.random(), r.uniform(-.3, .3)
                u = ((t + ph * T) % T) / T
                p = kf(u, (0, (2.42, .5)), (.35, (2.52, 1.35)), (.55, (2.86, 1.72)), (.72, (3.20, 2.2)), (1, (3.5, 3.3)))
                X, Y = M.pt("rock", (p[0], yy, p[1]))
                P.append((X + 12 * math.sin(u * 8 + i), Y, (13 + 46 * u) * k / 200, .86, .89, .94, .42 * d * math.sin(math.pi * min(1, u * 1.05))))
            S.dots(P)
            a = seg(t, t_u, t_u + .5)
            S.vec(lambda c: arrow(c, [M.pt("rock", (2.66, -.6, 1.2)), M.pt("rock", (3.05, -.6, 1.75)), M.pt("rock", (3.55, -.6, 2.6))], a, 10, "#ffffff", .95))
    return model_scene(E, M, N, bp, PL, pops, J, zx=(1.35, 1.40), k0=138, k1=206, yaw=(-34, -8, 22), pit=(16, -5), floor=None, tick=tick, base=("rock", "ground"), snd=["leaves_rustle", "wood_clack", "stone"], y0=1000, y1=1010, gap=110, late=.40, x0=600, x1=310, wire=False)


def cr3(P, n=7):
    A = np.array(P, float)
    o = []
    for i in range(len(A) - 1):
        p0, p1, p2, p3 = A[max(0, i - 1)], A[i], A[i + 1], A[min(len(A) - 1, i + 2)]
        for j in range(n):
            u = j / n
            o.append(.5 * ((2 * p1) + (p2 - p0) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (3 * p1 - p0 - 3 * p2 + p3) * u ** 3))
    return [tuple(x) for x in o] + [tuple(A[-1])]


def pot_owl(c, T, s, z, u=1.):
    """Сова под котелком."""
    if z == 1:
        o = 1.1 * (1 - back(clamp(u), 1.3))
        P = [T(-.40, .74 + o), T(-.38, 1.14 + o), T(.38, 1.14 + o), T(.40, .74 + o)]
        c.drawPath(poly(P), ink("#000", shader=lin(T(-.4, 1), T(.4, 1), ["#a9b4bd", "#6d7882", "#39424a"])))
        c.drawLine(*T(-.43, .74 + o), *T(.43, .74 + o), ink("#4a545d", 1, .07 * s))
        c.drawPath(poly(cr([T(-.40, .80 + o), T(-.56, .92 + o), T(-.40, 1.04 + o)], 6), False), ink("#39424a", 1, .05 * s))
        c.drawLine(*T(-.28, 1.06 + o), *T(-.28, .82 + o), ink("#ffffff", .5, .045 * s))


# ---------- 6. Потолок сыплется ----------
@F9.shot(pre=.5, post=1.3, tr=.7, how="mix", y=1690, hot=("не", "потолок", "сыпаться"), grade=dict(vig=.44, sat=1.10, bloom=.55))
def crumble(E):
    cam = MK(330, 60, 1330)
    k = cam.k
    pk = Peaks("storm", 1240, 5, 6, cy=(40, 420))
    lamps = [(*cam(.95, .35), 1.6 * k, FIREL, 1.15)]
    cv = Cave(cam, STL.mul(.85), CVL, lamps, 9)
    t_g, t_o, t_n, t_r, t_p, t_na, t_s = E.w("глубине"), E.w("огонь"), E.w("не"), E.w("разводи"), E.w("потолок"), E.w("нагреется"), E.w("сыпаться")
    ht = lambda t: seg(t, t_p - .1, t_s, lambda x: x)
    HX, HY = cam(.95, 1.52)
    FALL = [(t_s - .30 + i * .16, .55 + .11 * ((i * 5) % 9), i) for i in range(13)]

    def fn(t):
        q = dict(hip=(0, .13), kl=1, kr=1, fl=(.20, .0), fr=(.25, .01))
        a = pose("smile", chest=(-.05, .54), head=(-.03, .77), hr=(.36, .52), hl=(.28, .48), tilt=2, **q)
        up = pose("wow", chest=(-.08, .54), head=(-.08, .78), hr=(.26, .40), hl=(.16, .38), tilt=16, ly=1, eye=1.2, **q)
        cv_ = pose("scared", chest=(.02, .48), head=(.06, .68), hr=(.10, .90), hl=(-.04, .90), tilt=-12, eye=0, **q)
        p = keys(t, (t_na - .1, a), (t_na + .25, up), (t_s - .25, up), (t_s - .05, cv_, eo), (99, cv_))
        j = 5 * abs(math.sin(t * 22)) * (t > t_s - .05)
        return alive(dict(p, x=cam(1.78, 0)[0], y=cam(0, 0)[1] + 4 - j, f=-1, pack=False), t, 5)
    E.sfx("amb_rain", 0, -15, dur=E.d + 1, fade=(.5, .7))
    E.sfx("amb_fire", 0, -7, dur=E.d + 1, fade=(.3, .7))
    E.sfx("rope_creak", t_na, -12, rate=.6)
    E.sfx("twig", t_s - .45, -6, rate=.7)
    for t0, x, i in FALL:
        if i % 2 == 0:
            E.sfx("stone", t0 + .34, -5 - i * .5, rate=.8 + .05 * (i % 5), pan=-.2)
    E.sfx("thump", t_s + .10, -6)

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (-10, -10, 1.0, 0), (-10, 10, 1.08, 0), seed=8))
        S.cam.y += 6 * math.sin(t * 50) * pulse(t, t_s - .1, t_s, t_s + .9, t_s + 1.3)
        pk.back(S, t)
        pk.clouds(S, t, v=2)
        rain_(S, t, 180, 1, 1500, (30, 70), (.10, .26), (1, 1.8), -.30)
        fl = flick(t, k=.12)
        Lp = CVL.but(lamps=[(*q[:4], q[4] * fl) for q in lamps])
        x0, y0 = cam(.95, .03)

        def mid():
            fire(S, t, x0, y0, .34 * k, 1.05)

        def ppl(c):
            hm = seg(t, t_s - .25, t_s - .05)
            owl(c, *cam(2.38, .01), .46 * k, f=-1, look=(1, .9 * seg(t, t_na, t_na + .2)), lid=max(.3, owl_blink(t)), wear=(lambda c, T, s, z: pot_owl(c, T, s, z, hm)) if hm > .02 else hood, sq=1 - .10 * hm)
            draw(c, t, fn, k, fit="forest", scarf=False)
        cv.draw(S, t, ppl, Lp, fl, mid=mid)
        h = ht(t)
        if h > 0:                                      # потолок накаляется и трещит
            S.glow(HX, HY - 8, .95 * k, "#ff4a1a", .75 * h, 1.7, ey=.42)
            S.glow(HX, HY - 4, .40 * k, "#ffb04a", .55 * h, 1.6, ey=.40)

            def crk(c):
                r = random.Random(6)
                for i in range(9):
                    x, y = HX + r.uniform(-.55, .55) * k, HY + r.uniform(-8, 6)
                    a = r.uniform(-2.5, -.6)
                    z = [(x, y)]
                    for _ in range(4):
                        a += r.uniform(-.5, .5)
                        z.append((z[-1][0] + math.cos(a) * 34, z[-1][1] + math.sin(a) * 34))
                    n = 1 + int(4 * clamp(h * 1.3 - i * .05))
                    if n > 1:
                        c.drawPath(poly(z[:n + 1], False), ink("#ff8a3a", .9 * h, 7))
                        c.drawPath(poly(z[:n + 1], False), ink("#2a0f08", .9, 3))
            S.vec(crk)
            for i in range(7):                         # жар бьёт в потолок
                v = (t * .9 + i / 7) % 1
                x = x0 + (i - 3) * 22
                S.vec(lambda c: c.drawPath(poly(cr([(x + 10 * math.sin(v * 9 + q), lerp(y0 - .5 * k, HY + 20, v) - q * 22) for q in range(3)], 4), False), ink("#ff9a4a", .55 * h * math.sin(math.pi * v), 7)))
        for t0, x, i in FALL:                          # камни
            v = t - t0
            if 0 < v < 2.2:
                X = cam(x, 0)[0]
                T = .40
                if v < T:
                    Y = lerp(cam(0, 1.40)[1], cam(0, .04)[1], (v / T) ** 2)
                    r_ = 0
                else:
                    w = v - T
                    Y = cam(0, .04)[1] - max(0, 120 * w - 420 * w * w) * (1 + i % 2)
                    X += 60 * min(w, .4) * (1 if i % 2 else -1)
                s_ = 15 + 5 * (i % 4)
                S.dyn(lambda c: stone_(c, X, Y - s_ * .4, s_, i, "#8f8088"), Lp, (X - 40, Y - 60, X + 40, Y + 20))
        for t0, x, i in FALL[::3]:
            puff(S, t, cam(x, 0)[0], cam(0, 0)[1], t0 + .4, 14, i, 1.5, (.62, .55, .56), .7)
        cross(S.c, cam(.95, 0)[0], cam(0, .52)[1], 96, t, t_r - .05, w=20) if t < t_p else None
        if t > t_s - .2:
            r = np.random.default_rng(4)
            m = 60
            v = ((t - t_s) * 1.7 + r.random(m)) % 1
            S.dots(np.stack([cam(.95, 0)[0] + r.uniform(-.65, .8, m) * k, cam(0, 1.44)[1] + v * v * 1.4 * k, r.uniform(2, 5, m), np.full(m, .70), np.full(m, .62), np.full(m, .60), (1 - v) * .9], 1))
    return draw_


# ---------- 7. Камень из реки ----------
@F9.shot(pre=.5, post=1.5, tr=.7, how="mix", y=1690, hot=("реки", "вода", "взрывается"), grade=dict(vig=.44, sat=1.10, bloom=.55))
def pop_(E):
    cam = MK(372, -40, 1350)
    k = cam.k
    FX7 = 1.86
    lamps = [(*cam(FX7, .35), 1.7 * k, FIREL, 1.10)]
    pk = Peaks("storm", 1280, 5, 6, cy=(40, 420))
    cv = Cave(cam, STL.mul(.85), CVL, lamps, 12)
    t_n, t_k, t_r, t_v, t_vo, t_ko, t_ka, t_b = E.w("не"), E.w("камни"), E.w("реки"), E.w("внутри"), E.w("вода"), E.w("костре"), E.w("камень"), E.w("взрывается")
    tt = t_vo + .78                                        # бросил
    tl = tt + .40                                          # в огне
    tb = t_b + .22                                         # бах
    sx0, sy0 = cam(FX7, .20)
    HX = cam(.98, 0)[0]

    def fn(t):
        q = dict(hip=(0, .13), kl=1, kr=1, fl=(.20, .0), fr=(.25, .01))
        a = pose("smile", chest=(-.04, .54), head=(-.02, .775), hr=(.34, .66), hl=(.26, .60), tilt=2, lx=.8, **q)
        lk = pose("focus", chest=(-.02, .54), head=(.02, .77), hr=(.32, .76), hl=(.24, .66), tilt=-4, lx=.8, ly=.2, **q)
        th = pose("grin", chest=(.02, .55), head=(.05, .785), hr=(.52, .82), hl=(.10, .44), tilt=2, lx=1, **q)
        w = pose("smile", chest=(-.05, .54), head=(-.03, .77), hr=(.36, .50), hl=(.28, .46), tilt=2, lx=1, ly=-.2, **q)
        wr = pose("wow", chest=(-.09, .54), head=(-.09, .775), hr=(.26, .44), hl=(.18, .42), tilt=6, lx=1, eye=1.2, **q)
        bm = pose("scared", chest=(-.20, .50), head=(-.24, .72), hr=(.12, .86), hl=(-.12, .80), tilt=22, eye=0, **q)
        st = pose("wow", chest=(-.08, .54), head=(-.07, .77), hr=(.28, .30), hl=(.18, .30), tilt=2, eye=1.45, lx=.3, op=.15, brow=.4, **q)
        p = keys(t, (t_v - .3, a), (t_v, lk), (tt - .15, lk), (tt, th, eo), (tt + .2, th), (tl + .1, w), (t_ka, w), (t_ka + .25, wr), (tb, wr), (tb + .06, bm, eo), (tb + .45, bm), (tb + .75, st), (99, st))
        return alive(dict(p, x=HX, y=cam(0, 0)[1] + 4, pack=False), t, 5, .6 if t > tb + .7 else 1.)
    E.sfx("amb_rain", 0, -15, dur=E.d + 1, fade=(.5, .7))
    E.sfx("amb_fire", 0, -7, dur=tb, fade=(.3, .1))
    E.sfx("amb_fire", tb + .2, -14, dur=E.d - tb + .8, fade=(.4, .7))
    E.sfx("splash", t_r, -14)
    E.sfx("pop", t_v - .1, -14)
    E.sfx("whoosh_s", tt, -11)
    E.sfx("stone", tl, -6)
    E.sfx("amb_boil", tl + .1, -8, dur=tb - tl - .1, fade=(.3, .05))
    E.sfx("thunder", tb - .03, -3, rate=1.5, dur=1.2, fade=(.0, .7))
    E.sfx("thump", tb, -2)
    for i in range(6):
        E.sfx("stone", tb + .35 + i * .09, -9 - i, rate=1.1 + .1 * i, pan=(-1) ** i * .5)
    E.sfx("owl_hoot", tb + .95, -12, pan=-.5, rate=.85)

    def riv(c, x, y, s, wet=1.):
        """Речной окатыш."""
        c.drawPath(blob([(x - s, y + .1 * s), (x - .8 * s, y - .5 * s), (x, y - .72 * s), (x + .85 * s, y - .46 * s), (x + s, y + .12 * s), (x + .7 * s, y + .6 * s), (x - .6 * s, y + .62 * s)]), ink("#000", shader=lin((x - s, y - s), (x + s, y + s), ["#a9bccb", "#74899a", "#435260"])))
        c.drawPath(poly(cr([(x - .85 * s, y + .05 * s), (x, y - .12 * s), (x + .9 * s, y + .02 * s)], 6), False), ink("#d5e2ec", .6, s * .10))
        c.drawPath(poly(cr([(x - .6 * s, y - .40 * s), (x - .2 * s, y - .56 * s), (x + .2 * s, y - .56 * s)], 5), False), ink("#ffffff", .85 * wet, s * .11))

    def pos(t):
        """Камень: в руке → дуга → в огне."""
        if t < tt:
            p = {**P0, **fn(t)}
            h = hand(p, k)
            return h[0] + 20, h[1] - 16
        p = {**P0, **fn(tt)}
        h = hand(p, k)
        u = clamp((t - tt) / (tl - tt))
        return lerp(h[0] + 20, sx0, u), lerp(h[1] - 16, sy0, u) - 260 * u * (1 - u)

    def over(c, t):
        a = seg(t, t_v - .15, t_v + .1, lambda x: back(x, 1.3)) * (1 - seg(t, tt - .15, tt + .05))
        if a > .02:                                    # разрез камня в лупе
            x, y, r_ = 700, 520, 188 * a
            c.drawCircle(x + 8, y + 12, r_ + 12, ink("#04101f", .4, blur=16))
            c.drawCircle(x, y, r_, ink("#12386b"))
            c.save()
            q = skia.Path()
            q.addCircle(x, y, r_)
            c.clipPath(q, skia.ClipOp.kIntersect, True)
            s = 150 * a
            c.drawPath(blob([(x - s, y + .1 * s), (x - .8 * s, y - .5 * s), (x, y - .72 * s), (x + .85 * s, y - .46 * s), (x + s, y + .12 * s), (x + .7 * s, y + .6 * s), (x - .6 * s, y + .62 * s)]), ink("#8fa3b4"))
            c.drawPath(blob([(x - .72 * s, y + .06 * s), (x - .56 * s, y - .34 * s), (x, y - .50 * s), (x + .6 * s, y - .30 * s), (x + .72 * s, y + .08 * s), (x + .5 * s, y + .40 * s), (x - .42 * s, y + .42 * s)]), ink("#55697a"))
            w = seg(t, t_vo - .25, t_vo + .1)
            if w > 0:
                y0 = y - .06 * s + (1 - w) * .5 * s
                c.save()
                c.clipPath(blob([(x - .64 * s, y + .06 * s), (x - .50 * s, y - .28 * s), (x, y - .43 * s), (x + .53 * s, y - .25 * s), (x + .64 * s, y + .08 * s), (x + .44 * s, y + .34 * s), (x - .37 * s, y + .36 * s)]), skia.ClipOp.kIntersect, True)
                c.drawPath(poly([(X, y0 + 5 * math.sin(X * .05 + t * 6)) for X in np.linspace(x - s, x + s, 30)] + [(x + s, y + s), (x - s, y + s)]), ink("#5fc4ee"))
                for i in range(6):
                    v = (t * .7 + i / 6) % 1
                    c.drawCircle(x + (-.4 + .16 * i) * s, lerp(y + .34 * s, y0, v), 5 + 2 * (i % 3), ink("#e6f8ff", .9, 2.6))
                c.restore()
            c.restore()
            c.drawCircle(x, y, r_, ink("#ffffff", 1, 13))
            c.drawLine(x + r_ * .72, y + r_ * .72, x + r_ * 1.25, y + r_ * 1.25, ink("#ffffff", 1, 30))
        tag(c, "из реки", 700, 420, t, t_r - .15, t_v - .1, size=62, col="#8fdcf5")
    E.over = over

    def draw_(S, t):
        bo = math.exp(-max(0, t - tb) * 6) * (t > tb)
        S.begin(t, cam_move(t, E.d, (0, -10, 1.0, 0), (0, 0, 1.05, 0), seed=9))
        S.cam.x += 30 * bo * math.sin(t * 66)
        S.cam.y += 24 * bo * math.cos(t * 58)
        pk.back(S, t)
        pk.clouds(S, t, v=2)
        rain_(S, t, 160, 1, 1500, (30, 70), (.10, .26), (1, 1.8), -.30)
        dead = seg(t, tb + .02, tb + .10) * (1 - .55 * seg(t, tb + .8, tb + 1.6))      # огонь сбило
        fl = flick(t, k=.12) * (1 - .55 * dead) + 1.6 * bo
        Lp = CVL.but(lamps=[(*q[:4], q[4] * fl) for q in lamps])
        ht = seg(t, tl, tb)

        def mid():
            fire(S, t, sx0, cam(0, .03)[1], .36 * k, 1.05 * (1 - .75 * dead))
        soot = t > tb + .08

        def ppl(c):
            owl(c, *cam(.36, .01), .46 * k, look=(.9, .3), lid=0 if soot else max(.3, owl_blink(t)), col=("#3d3431", "#282120", "#6b5d52") if soot else OWL, wear=None if soot else hood, wing=.4 * pulse(t, tb, tb + .05, tb + .3, tb + .6), sq=1 - .1 * bo)
            draw(c, t, fn, k, fit="forest", scarf=False)
            if soot:                                   # лицо в саже
                p = {**P0, **fn(t)}
                hx, hy = p["x"] + p["head"][0] * k, p["y"] - p["head"][1] * k
                r = random.Random(3)
                c.drawOval(skia.Rect.MakeLTRB(hx - .10 * k, hy - .10 * k, hx + .17 * k, hy + .13 * k), ink("#17110f", .62, blur=13))
                for d in (.045, .125):
                    c.drawCircle(hx + d * k, hy - .005 * k, .034 * k, ink("#ffffff"))
                    c.drawCircle(hx + d * k + 2, hy - .004 * k, .014 * k, ink("#17110f"))
                c.drawOval(skia.Rect.MakeLTRB(hx - .20 * k, hy + .28 * k, hx + .18 * k, hy + .60 * k), ink("#17110f", .30, blur=22))
        cv.draw(S, t, ppl, Lp, fl, mid=mid)
        x, y = pos(t)
        if t < tb:
            j = 7 * ht * math.sin(t * 90)
            s = 46 * (1 + .30 * ht ** 3)
            S.dyn(lambda c: riv(c, x + j, y, s, 1 - ht), Lp.mul(1.25), (x - 90, y - 80, x + 90, y + 80))
            if ht > 0:
                S.glow(x, y, 120, "#ff5a1a", .8 * ht, 1.6)
                smoke(S, t, x, y - 30, 10, 3, 330, 60, (.94, .97, 1), .55 * ht, (10, 60), 20, rate=.10)
            if t < t_v:                                # капает
                S.vec(lambda c: [c.drawPath(blob([(x + d, y + 30 + 190 * v * v), (x + d - 6, y + 44 + 190 * v * v), (x + d, y + 52 + 190 * v * v), (x + d + 6, y + 44 + 190 * v * v)]), ink("#9fe0ff", 1 - v)) for d, v in ((-16, (t * 1.6) % 1), (14, (t * 1.6 + .5) % 1))])
        else:
            u = t - tb
            S.glow(sx0, sy0, 900, "#fff0c0", 1.0 * bo, 1.4)
            if u < 1.4:
                r = random.Random(7)
                D = []
                for i in range(26):                    # осколки и угли
                    a, v = r.uniform(-3.05, -.10), r.uniform(500, 1500)
                    X, Y = sx0 + math.cos(a) * v * u, sy0 + math.sin(a) * v * u + 1500 * u * u
                    if Y < cam(0, 0)[1] + 10:
                        D.append((X, Y, r.uniform(9, 24), i))
                S.vec(lambda c: [c.drawPath(poly([(X + s_ * math.cos(z + i + 9 * u), Y + s_ * .8 * math.sin(z + i + 9 * u)) for z in (0, 1.7, 3.0, 4.6)]), ink("#6d8292" if i % 3 else "#ff8a3a")) for X, Y, s_, i in D])
                P = []
                for i in range(80):
                    a, v = r.uniform(-3.1, 0), r.uniform(300, 1300)
                    P.append((sx0 + math.cos(a) * v * u, sy0 + math.sin(a) * v * u + 900 * u * u, r.uniform(2, 6), 1, .7, .3, max(0, 1 - u * 1.1)))
                S.dots(P, add=True)
            P = []
            r = random.Random(9)
            for i in range(34):                        # облако пара и пепла
                a, d = r.uniform(0, 6.28), r.uniform(40, 330)
                v = eo(min(1, u / 1.1))
                P.append((sx0 + math.cos(a) * d * v, sy0 - 60 - 190 * v + math.sin(a) * d * .7 * v, 50 + 100 * v, .62, .60, .64, .55 * max(0, 1 - u / 1.9)))
            S.dots(P)
            if bo > .02:
                S.vec(lambda c: c.drawRect(skia.Rect.MakeLTRB(-MX, -MY, W + MX, H + MY), ink("#fff4d8", .80 * bo ** 1.5)))
    return draw_


# ---------- 8. Камень пьёт тепло ----------
@F9.shot(pre=.5, post=1.3, tr=.7, how="mix", y=1720, hot=("ветки", "ладонь", "камень"), grade=dict(vig=.44, sat=1.10, bloom=.5))
def sip_(E):
    cam = MK(372, 40, 1150)
    k = cam.k
    lamps = [(*cam(2.30, .35), 1.7 * k, FIREL, 1.10)]
    pk = Peaks("storm", 1080, 5, 6, cy=(0, 340))
    cv = Cave(cam, STL.mul(.85), CVL, lamps, 12)
    t_p, t_v, t_s, t_l, t_k, t_pi, t_t, t_n = E.w("положи"), E.w("ветки"), E.w("слоем"), E.w("ладонь"), E.w("камень"), E.w("пьет"), E.w("тепло"), E.w("ночь")
    HB = .20                                               # толщина веток
    grow = lambda t: seg(t, t_p - .3, t_s + .2, lambda x: x)
    X0 = .34

    def br(c, n0, n1):                                     # лапник
        r = random.Random(5)
        for i in range(46):
            x = X0 - .12 + (i * .37 % 1) * 1.62
            y = .02 + HB * (i / 46) * .88
            a = r.uniform(-.30, .30)
            if not n0 <= i < n1:
                r.random()
                continue
            c.save()
            c.translate(*cam(x, y))
            c.rotate(math.degrees(a))
            c.scale(1 if i % 2 else -1, 1)
            L = .30 * k
            c.drawLine(-L * .5, 0, L * .5, 0, ink("#6b4a30", 1, 6))
            for j in range(15):
                u = -L * .45 + j * L * .064
                for d in (-1, 1):
                    c.drawLine(u, 0, u + 22, d * (17 - .5 * j), ink(["#3f7a4e", "#2f6040", "#5c9a5e"][(i + j) % 3], 1, 6.5))
            c.restore()
    nb = 5
    bs = [bake(lambda c, i=i: br(c, int(46 * i / nb), int(46 * (i + 1) / nb)), CVL.but(rim=[]), lamps=lamps) for i in range(nb)]
    tb_ = [lerp(t_p - .35, t_s + .05, i / (nb - 1)) for i in range(nb)]
    FCX, FCY = cam(.74, -.78)                              # лицо горы

    def ppl(c, t):
        ly = seg(t, t_l + .60, t_l + .85)
        if ly < 1:
            if ly > 0:
                c.saveLayerAlpha(None, int(255 * (1 - ly)))
            q = dict(hip=(-.06, .34), kl=1, kr=1, fl=(-.36, .02), fr=(.10, .02))
            s = math.sin(t * 7.5)
            a = pose("focus", chest=(.10, .72 + .02 * s), head=(.20, .92 + .02 * s), hr=(.48, .34 + .06 * s), hl=(.42, .34 - .06 * s), tilt=-12, ly=-1, **q)
            m = pose("smile", chest=(.06, .73), head=(.14, .945), hr=(.46, .25), hl=(.04, .44), tilt=-8, ly=-.8, **q)
            p = keys(t, (t_s - .05, a), (t_s + .25, m), (99, m))
            draw(c, t, lambda z: alive(dict(p, x=cam(.06, 0)[0], y=cam(0, 0)[1] + 4, pack=False), z, 5), k, fit="forest", scarf=False)
            if t > t_s + .1:                           # ладонь меряет слой
                x, y = cam(.62, 0)
                u = seg(t, t_s + .1, t_l)
                c.drawLine(x, y, x, y - HB * k * u, ink(HOT, 1, 6))
                for v in (0, 1):
                    c.drawLine(x - 15, y - HB * k * u * v, x + 15, y - HB * k * u * v, ink(HOT, 1, 6))
            if ly > 0:
                c.restore()
        if ly > 0:
            c.saveLayerAlpha(None, int(255 * ly))
            lying(c, t, k * .94, *cam(X0 + .06, HB - .01), mood="smile", eye=lerp(.8, 0, seg(t, t_n - .2, t_n + .1)) * blink(t, 3), hl=(.10, .86), hr=(.12, .90), pil=False, blanket=("#c9604a", "#a8402f", "#6d2519"))
            c.restore()
    dr = lambda t: seg(t, t_pi - .15, t_pi + .1) * (1 - seg(t, t_n + .1, t_n + .3))
    E.sfx("amb_rain", 0, -15, dur=E.d + 1, fade=(.5, .7))
    E.sfx("amb_fire", 0, -9, dur=E.d + 1, fade=(.3, .7))
    for x in tb_:
        E.sfx("leaves_rustle", max(0, x), -8, rate=1.2, dur=.4)
    E.sfx("pop", t_l - .1, -15)
    E.sfx("stone", t_k - .05, -6, rate=.6)
    for i in range(3):
        E.sfx("sip", t_pi + i * .55, -3, rate=.62)

    def face(c, t):
        """У скалы сонное лицо и соломинка."""
        a = seg(t, t_k - .25, t_k + .05)
        if a <= 0:
            return
        d = dr(t)
        bl = 1 if (t * .7) % 1 > .07 else .1
        R_ = "#3b354c"
        for P_ in ([(-190, -70), (-150, -128), (-60, -120), (-20, -84)], [(190, -70), (150, -128), (60, -120), (20, -84)]):     # надбровья
            c.drawPath(poly(cr([(FCX + u, FCY + v) for u, v in P_], 7), False), ink("#8d86a2", .75 * a, 13))
            c.drawPath(poly(cr([(FCX + u, FCY + v + 12) for u, v in P_], 7), False), ink("#16131f", .8 * a, 9))
        for s_ in (-1, 1):
            x = FCX + s_ * 102
            e_ = blob([(x - 62, FCY - 40), (x, FCY - 80), (x + 62, FCY - 40), (x + 48, FCY - 8), (x, FCY + 4), (x - 48, FCY - 8)])
            c.drawPath(e_, ink("#14111c", a))
            c.save()
            c.clipPath(e_, skia.ClipOp.kIntersect, True)
            c.drawCircle(x, FCY - 34, 34, ink("#ffd98a", a))
            c.drawCircle(x + 8, FCY - 40, 14, ink("#14111c", a))
            ld = lerp(-2, -42, bl) + 8 * d
            c.drawPath(poly(cr([(x - 70, FCY + ld + 10), (x, FCY + ld - 4), (x + 70, FCY + ld + 10)], 6).tolist() + [(x + 70, FCY - 110), (x - 70, FCY - 110)]), ink(R_, a))
            c.restore()
            c.drawPath(e_, ink("#8d86a2", .55 * a, 5))
        c.drawPath(blob([(FCX - 34, FCY + 22), (FCX - 14, FCY - 30), (FCX + 14, FCY - 30), (FCX + 34, FCY + 22), (FCX, FCY + 38)]), ink("#5b546e", a))
        c.drawPath(poly(cr([(FCX - 34, FCY + 24), (FCX, FCY + 40), (FCX + 34, FCY + 24)], 6), False), ink("#16131f", .8 * a, 7))
        q = 1 + .16 * d * math.sin(t * 11)
        for w_, cl_ in ((1.5, "#7a7290"), (1.0, "#14111c")):
            c.drawOval(skia.Rect.MakeLTRB(FCX + 14 - 30 * q * w_, FCY + 84 - 24 * w_, FCX + 14 + 30 * q * w_, FCY + 84 + 24 * w_), ink(cl_, a))
        # соломинка к спине
        P = cr([(FCX + 14, FCY + 84), (FCX + 120, FCY + 74), (FCX + 232, FCY - 40), cam(1.42, -.02)], 10)
        u = seg(t, t_pi - .35, t_pi - .05, eo)
        n = max(2, int(len(P) * u))
        if u > 0:
            c.drawPath(poly(P[:n], False), ink("#ffffff", a, 27, cap="b"))
            for i in range(0, n - 1, 5):
                c.drawPath(poly(P[i:i + 3], False), ink("#e2553a", a, 27, cap="b"))
            if d > 0:                                  # тепло уходит вниз
                for i in range(6):
                    v = (t * .9 + i / 6) % 1
                    p = P[int((1 - v) * (len(P) - 1))]
                    c.drawCircle(float(p[0]), float(p[1]), 15, ink("#ff9a2a", d * math.sin(math.pi * v)))

    def over(c, t):
        tag(c, "8 см", 330, 720, t, t_l - .1, t_k - .1, size=66, col=HOT) if False else None
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (-20, -20, 1.0, 0), (0, 40, 1.05, 0), seed=10))
        pk.back(S, t)
        pk.clouds(S, t, v=2)
        rain_(S, t, 160, 1, 1500, (30, 70), (.10, .26), (1, 1.8), -.30)
        fl = flick(t, k=.12)
        Lp = CVL.but(lamps=[(*q[:4], q[4] * fl) for q in lamps])

        def mid():
            fire(S, t, *cam(2.30, .03), .34 * k, 1.05)
        cv.draw(S, t, None, Lp, fl, mid=mid)
        for i, b in enumerate(bs):
            if t > tb_[i]:
                u = spring(t - tb_[i], 2.4, .62)
                S.put(b, 1, min(1, (t - tb_[i]) / .08), dy=-170 * (1 - u), lamp=fl)
        S.dyn(lambda c: (ppl(c, t), owl(c, *cam(2.0 if t < t_l + .3 else 1.98, .01), .46 * k, f=-1, look=(.9, -.3 if t < t_k else -1), lid=max(.3, owl_blink(t)), wear=hood)), Lp, (cam(-.4, 0)[0], cam(0, 1.7)[1], cam(2.4, 0)[0], cam(0, -.06)[1]))
        S.vec(lambda c: face(c, t))
        a = pulse(t, t_l - .1, t_l + .1, t_k - .2, t_k)
        tag(S.c, "ладонь", *cam(.86, .52), t, t_l - .15, t_k - .05, size=58, col=HOT)
        d = dr(t)
        if d > 0:
            S.glow(FCX, FCY + 60, 260, "#ff8a2a", .35 * d, 1.8)
    return draw_


# ---------- 9. Десятки тысяч лет ----------
@F9.shot(pre=.8, post=3.0, tr=1.1, how="mix", y=1690, hot=("тени", "тысяч", "спи"), grade=dict(vig=.50, sat=1.08, bloom=.55, bth=.66))
def sleep(E):
    cam = MK(300, 6, 1300)
    k = cam.k
    lamps = firelamps(cam, .84)
    pk = Peaks("night", 1330, 5, 9, stars=200, cy=(1150, 1420), cs=(170, 300))
    NLT = Light(((.48, .56, .82), (.32, .38, .58)), rim=[(4, 4, (.7, .84, 1), .6, 2)])
    cv = Cave(cam, NLT, CVL.mul(.92), lamps, 5, art=art)
    wl = bake(lambda c: stones_wall(c, cam, 2.60, 2.94, .60), CVL, lamps=lamps)
    bd = bake(lambda c: [c.drawLine(*cam(random.Random(i).uniform(.22, 1.70), .02 + .10 * (i / 150)), *cam(random.Random(i).uniform(.22, 1.70) + random.Random(i + 7).uniform(-.2, .2), .02 + .10 * (i / 150) + random.Random(i + 9).uniform(-.04, .04)), ink(["#3f7a4e", "#2f6040", "#5c9a5e", "#6b4a30"][i % 4], 1, 7)) for i in range(150)], CVL, lamps=lamps)
    t_v, t_vn, t_s, t_h, t_t, t_l, t_z, t_d, t_ty, t_sp = E.w("ворчит"), E.w("внизу"), E.w("стене"), E.w("ходят"), E.w("тени"), E.w("люди"), E.w("засыпали"), E.w("десятки"), E.w("тысяч"), E.w("спи")
    FL_ = (t_v + .1, t_h + .3, t_ty + .2, t_sp + .7)
    dim_ = lambda t: 1 - .42 * seg(t, t_sp - .2, t_sp + 1.7)
    E.sfx("amb_fire", 0, -7, dur=E.d + 1, fade=(.9, 2.2))
    E.sfx("amb_crickets", 0, -22, dur=E.d + 1, fade=(.9, 2.2))
    for i, x in enumerate(FL_):
        E.sfx("thunder_far", x + .25, -10 - i * 2.5, pan=.6)
    E.sfx("amb_drops", 0, -19, dur=E.d + 1, fade=(.9, 2.2))
    E.sfx("yawn", t_vn - .1, -19)

    def person(c, x, y, s, kind, a, t, seed=0):
        """Тень древнего человека на стене."""
        q = ink("#1a0c08", a)
        b = .012 * math.sin(t * 1.4 + seed)
        T = lambda u, v: cam(x + u * s, y + v * s)
        P = lambda Z: c.drawPath(blob([T(*z) for z in Z]), q)
        if kind == "sit":                              # сидит у огня с копьём
            P([(-.26, .0), (-.30, .30), (-.16, .58 + b), (.04, .60 + b), (.14, .40), (.34, .34), (.40, .0)])
            c.drawCircle(*T(.02, .74 + b), .125 * s * k, q)
            P([(-.12, .72 + b), (-.10, .90 + b), (.04, .92 + b), (.15, .82 + b), (.10, .70 + b)])
            c.drawLine(*T(.36, .0), *T(.46, 1.30), ink("#1a0c08", a, .035 * s * k))
            c.drawPath(poly([T(.42, 1.24), T(.475, 1.44), T(.52, 1.25)]), q)
        elif kind == "lie":
            P([(-.75, .0), (-.72, .16), (-.40, .26 + b), (.10, .30 + 1.4 * b), (.55, .20), (.80, .10), (.80, .0)])
            c.drawCircle(*T(-.82, .13), .125 * s * k, q)
        elif kind == "kid":
            P([(-.30, .0), (-.28, .14), (-.05, .22 + b), (.25, .15), (.32, .0)])
            c.drawCircle(*T(-.36, .10), .10 * s * k, q)
        else:                                          # собака клубком
            P([(-.34, .0), (-.32, .16), (-.08, .27 + b), (.20, .22 + b), (.32, .08), (.30, .0)])
            P([(-.30, .12), (-.36, .24), (-.26, .20), (-.20, .27), (-.14, .14)])

    def draw_(S, t):
        u = seg(t, t_s - .4, t_ty + .3, eio)
        S.begin(t, Cam2(lerp(26, -4, u) + 4 * wob(t, 1, .1), lerp(-30, 40, seg(t, .5, E.d)) + 4 * wob(t, 2, .1), lerp(1.0, 1.06, seg(t, .5, E.d))))
        fl0 = max([.0] + [math.exp(-(t - x) * 4) * (.6 + .4 * math.sin(t * 40)) for x in FL_ if t > x])
        pk.back(S, t, 0)
        moon(S, 950, 190, 50, .04)
        pk.clouds(S, t, 1.6 * fl0, p=.14, v=.6)
        if fl0 > .02:                                  # гроза ушла вниз, под облака
            S.glow(960, 1330, 420, "#aab8ff", .7 * fl0, 1.6, .14, ey=.4)
        fl = flick(t, k=.13) * dim_(t)
        Lp = CVL.but(lamps=[(*q[:4], q[4] * fl) for q in lamps], rim=[(-3, 4, (1, .72, .42), .4 * dim_(t), 2)])
        x0, y0 = cam(FX, .03)

        def mid():
            w = math.sin(t * 2.1) * .5 + math.sin(t * 3.7 + 1) * .3
            a = pulse(t, t_s - .3, t_t, t_l - .1, t_l + .6)
            if a > 0:                                  # тени героя и совы ходят
                def sh(c):
                    q = ink("#1a0c08", .42 * a, blur=6)
                    X, Y = cam(.92 + .05 * w, .16)
                    c.save()
                    c.translate(X, Y)
                    c.scale(1.18 + .05 * w, 1.55 + .22 * w)
                    c.drawPath(blob([(-.72 * k, .02 * k), (-.66 * k, -.20 * k), (-.30 * k, -.28 * k), (.20 * k, -.32 * k), (.62 * k, -.24 * k), (.74 * k, .02 * k)]), q)
                    c.restore()
                    X, Y = cam(1.86 - .05 * w, .10)
                    c.save()
                    c.translate(X, Y)
                    c.scale(1.25 + .06 * w, 2.0 + .25 * w)
                    c.drawPath(blob([(-.18 * k, 0), (-.20 * k, -.30 * k), (-.17 * k, -.47 * k), (-.06 * k, -.41 * k), (.06 * k, -.41 * k), (.17 * k, -.47 * k), (.20 * k, -.30 * k), (.18 * k, 0)]), q)
                    c.restore()
                S.vec(sh)
            b = seg(t, t_l - .1, t_z + .5) * (.92 + .08 * math.sin(t * 5))
            if b > 0:                                  # тени превращаются в древних людей
                def anc(c):
                    c.saveLayerAlpha(None, int(255 * .52 * b))
                    d = .012 * w
                    person(c, 1.00 + d, .22, .92, "lie", 1, t, 1)
                    person(c, 1.96 - d, .20, 1.0, "sit", 1, t, 2)
                    person(c, .40 + d, .58, .62, "kid", 1, t, 3)
                    person(c, 1.40, .52, .60, "dog", 1, t, 4)
                    c.restore()
                S.vec(anc)
            S.put(bd, 1, lamp=fl)
        sl = seg(t, t_vn + .3, t_s + .2)
        yw = pulse(t, t_vn - .2, t_vn + .1, t_vn + .6, t_vn + .9)

        def ppl(c):
            lying(c, t, k * .92, *cam(.40, .12), mood="smile", eye=lerp(.75 * blink(t, 3), 0, max(sl, yw)), op=.9 * yw, smile=.7 * (1 - yw), hl=(.10, .86), hr=(.12, .90), blanket=("#c9604a", "#a8402f", "#6d2519"), br=1 + .6 * sl)
            owl(c, *cam(1.86, .01), .46 * k, f=-1, sleep=lerp(.5, 1, seg(t, .5, 2.6)), lid=.5, sq=1 + .02 * math.sin(t * 1.5), tilt=4 * math.sin(t * .7), wear=hood)
        cv.draw(S, t, ppl, Lp, fl, mid=mid)
        fire(S, t, x0 + .06 * k, y0, .30 * k, 1.0 * lerp(1, .72, seg(t, t_sp, t_sp + 2)))
        S.put(wl, 1, lamp=fl)
        P = []
        r = random.Random(4)
        for i in range(16):                            # дым под козырёк
            T, ph = r.uniform(3.0, 4.6), r.random()
            q = ((t + ph * T) % T) / T
            p = kf(q, (0, (FX + .05, .8)), (.4, (2.36, 1.45)), (.62, (2.86, 1.72)), (.8, (3.12, 2.15)), (1, (3.24, 2.9)))
            X, Y = cam(p[0], p[1])
            P.append((X + 12 * math.sin(q * 7 + i), Y, 14 + 44 * q, .80, .80, .86, .16 * math.sin(math.pi * q)))
        S.dots(P)
        S.vec(lambda c: zzz(c, t, *cam(.44, .50), t_sp + .4, .8))
        motes(S, t, 26, 3, (1, .7, .4), a=.35)
        end_fade(S, E, t)
    return draw_


if __name__ == "__main__":
    main(F9)
