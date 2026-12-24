"""Серия 1 «Дом на дереве»."""
from plan import *
import script

F1 = Film(1, "dom-na-dereve", "Дом на дереве")
F1.text = script.text(1)
F1.grade = dict(vig=.40, sat=1.08, bloom=.45, bth=.66)
F1.cover = (8, 4.4, ["ДОМ НА ДЕРЕВЕ"], 420, dict(dy=170, sub=-125))
F1.music = dict(key=0, bpm=84, seed=1, form="ABCA")
SW = skia.Matrix


def cam_move(t, d, a, b, e=ss, sh=1.0, seed=0):
    """Плавный ход камеры от a к b (x, y, z, r) за план плюс лёгкое дыхание руки."""
    u = e(clamp(t / d))
    v = [lerp(p, q, u) for p, q in zip(a, b)]
    return Cam2(v[0] + 5 * sh * wob(t, seed + 1, .13), v[1] + 6 * sh * wob(t, seed + 2, .11), v[2], v[3] + .16 * sh * wob(t, seed + 3, .09))


# ---------- 1. Ночь ----------
@F1.shot(pre=.5, post=.55, hot=("землю", "ходят"), grade=dict(vig=.55, sat=1.06, bloom=.6))
def hook(E):
    G = 1390
    w = Woods(NIGHT, G, 40, k=1.1, mist_=.55, stars=70)
    ry = rays_bake(560, -60, 62, 118, 7, "#8fc4dc", .34, 3)
    X, Y, k1 = 500, 1440, 296
    lx, ly = X + .40 * k1, Y - .98 * k1
    A = ((.22, .33, .46), (.13, .21, .29))
    L = Light(A, sun=(0, -.8, (.42, .62, .85), .25))
    lamp = [(lx, ly + 60, 300, (1, .64, .3), 1.75)]
    gf = ground_f(G, 20, 5, 1.3)

    def gr(c):
        ground2(c, gf, G, 20, ["#3c4a30", "#26301f", "#10170f"])
        c.drawPath(poly(cr([(430, G - 6), (400, 1540), (230, 1960), (180, 2200)], 10).tolist() + cr([(920, 2200), (880, 1960), (670, 1540), (590, G - 6)], 10).tolist()), ink("#6d563c", .85, blur=16))
        r = random.Random(2)
        leaves(c, [(r.uniform(-MX, W + MX), r.uniform(G + 16, H + MY), r.uniform(18, 40), r.random() * 6, r.choice(["#a5652f", "#c48a38", "#7a7a38", "#6a4a2a"]), r.randrange(4)) for _ in range(380)])
    base = bake(gr, L, lamps=lamp)
    g0 = ["#2f5230", "#48703a", "#7c9a4a"]
    gl = bake(lambda c: (grass(c, gf, -MX, 380, 230, 64, g0, 3), grass(c, gf, 640, W + MX, 260, 64, g0, 4)), L, lamps=lamp)

    def fr_(c):
        for a in ([(120, 1330), (250, 1520), (420, 1600)], [(930, 1360), (800, 1560), (640, 1640)], [(90, 1400), (190, 1680), (270, 1800)], [(980, 1400), (900, 1720), (820, 1830)]):
            limb(c, a, [92, 46, 7], seed=int(a[0][0]), crack=.9, **BARK)
        limb(c, [(70, 2200), (62, 1500), (60, 1000), (95, 450), (60, -240)], [360, 185, 146, 130, 118], seed=31, crack=1.7, moss=.8, n=34, **BARK)
        limb(c, [(1035, 2200), (1025, 1500), (1008, 1040), (985, 500), (1030, -240)], [360, 200, 160, 140, 128], seed=33, crack=1.7, moss=.8, n=34, **BARK)
    roots = bake(fr_, L.but(rim=[(4, 3, (.4, .65, .85), .45, 2)]), lamps=lamp)
    fr = front_leaves(False)
    t_no, t_cold, t_walk, t_go = E.w("не"), E.w("забирает"), E.w("ночью"), E.w("ходят")
    stop = 2.2

    def root(t):
        u = seg(t, -.4, stop, lambda x: eo(x, 1.8))
        return lerp(528, X, u), lerp(1680, Y, u), lerp(420, k1, u), 4.2 * u
    hand = lambda t: kf(t, (0, (.40, .98)), (t_no - .1, (.40, .98)), (t_no + .5, (.40, .74)), (t_cold + .5, (.41, .70)), (t_go - .3, (.40, .74)), (t_go + .15, (.44, 1.16), lambda x: back(x, 1.4)), (t_go + 9, (.44, 1.14)))

    def fn(t):
        x, y, k, ph = root(t)
        mv = 1 - seg(t, stop - .5, stop + .1)
        s = math.sin(6.283 * ph)
        look = seg(t, t_no, t_no + .5) * (1 - seg(t, t_go - .1, t_go + .1))
        shiv = .006 * math.sin(t * 46) * pulse(t, t_cold, t_cold + .2, t_cold + .8, t_cold + 1.1)
        jump = pulse(t, t_go, t_go + .1, t_go + .12, t_go + .34)
        p = pose(back=True, x=x + 0 * k, y=y - 26 * jump, hr=tuple(hand(t)), hl=(-.2 - .03 * s * mv, .62 + .03 * s * mv + .30 * jump),
                 fl=(-.055, .09 * mv * max(0, s)), fr=(.055, .09 * mv * max(0, -s)), hip=(.014 * s * mv + shiv, .61 - .014 * abs(s) * mv),
                 chest=(.022 * s * mv + shiv, 1.03 - .012 * abs(s) * mv), head=(.018 * s * mv + shiv, 1.26 - .012 * abs(s) * mv - .035 * look), tilt=2 * s * mv - 6 * look)
        return alive(p, t, 3)

    def lampos(t):
        p = fn(t)
        x, y, k, _ = root(t)
        sw = 16 * math.sin(6.283 * 2.1 * seg(t, 0, stop, lambda x: x) * 2) * (1 - seg(t, stop - .4, stop + 1.6)) + 9 * math.exp(-max(0, t - stop) * 1.3) * math.sin(max(0, t - stop) * 5.2) + 1.6 * math.sin(t * 1.7)
        sw += 22 * math.exp(-max(0, t - t_go) * 2.2) * math.sin(max(0, t - t_go) * 8) * (t > t_go)
        return p["x"] + p["hr"][0] * k, p["y"] - p["hr"][1] * k, k, sw
    EY = [(286, 1040, 1.0, "#ffe07a", .75), (752, 960, .8, "#ffd35e", 1.25), (842, 1160, 1.15, "#ff9d4a", 1.9), (330, 830, .62, "#d9f07a", 2.35), (666, 780, .5, "#ffe07a", 2.8), (716, 1226, .8, "#ffc04e", t_cold),
          (246, 1190, .9, "#ffd35e", t_walk + .2), (596, 700, .45, "#d9f07a", t_walk + .5), (812, 860, .7, "#ffe07a", t_walk + .7), (398, 1240, .7, "#ff9d4a", t_walk + .9)]
    dark = Light(((.20, .27, .36), (.08, .11, .15)), rim=[(4, 8, (1, .60, .28), 1.3, 4), (-4, 4, (.4, .62, .9), .7, 2)])

    E.sfx("amb_night", 0, -9, dur=E.d + 1, fade=(.6, .8))
    E.sfx("amb_windtrees", 0, -17, dur=E.d + 1, fade=(.6, .8))
    for i in range(5):
        E.sfx("step_leaves", .05 + i * .47, -13 - i, pan=.1 * (-1) ** i)
    for q in EY[:6]:
        E.sfx("blip_eye", q[4], -24, pan=(q[0] - 540) / 700)
    E.sfx("twig", t_go - .02, -8, pan=-.3)
    E.sfx("lamp_creak", t_go + .1, -18)
    E.sfx("boar_grunt", t_go + .35, -10, pan=.4)
    E.sfx("steps_heavy", t_go - .2, -13, dur=2.2, pan=.2)

    def over(c, t):
        if t > 2.9:
            return
        a = min(1, .25 + t / .25) * (1 - seg(t, 2.35, 2.8))
        f = font("Rubik", 108, 900)
        for i, s in enumerate(("ДОЖИТЬ", "ДО УТРА")):
            u = eo((t + .25 - i * .1) / .5)
            c.save()
            c.translate(W / 2, 352 + i * 112 + 26 * (1 - u) - 60 * seg(t, 2.35, 2.9, ei))
            q = 1.0 + .03 * t
            c.scale(q, q)
            text(c, s, 0, 0, f, "#fff3d6", a, sh=(0, 7, "#000", .75 * a, 18))
            c.restore()
        text(c, "дом на дереве", W / 2, 532 - 60 * seg(t, 2.35, 2.9, ei), font("BalsamiqSans-Bold", 46), "#ffc85a", a * seg(t, .15, .5), sh=(0, 3, "#000", .8 * a, 9))
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (0, 26, 1.0, 0), (6, -14, 1.13, -.5), lambda x: eo(x, 1.6), seed=1))
        w.back(S, t)
        S.glow(560, 330, 900, "#4f86a4", .42, 2.2, .1)
        rays_(S, t, ry, .9)
        lx_, ly_, k, sw = lampos(t)
        fl = flick(t) * (.55 + .45 * seg(t, -.2, 1.6))
        near = clamp(1 - (k - k1) / 200)
        S.put(gl, 1, sway=(8, .3, G + 16, 70), lamp=fl * near)
        S.put(base, 1, lamp=fl * near)
        for q in EY:
            eyes(S, t, q[0], q[1], q[2] * (1 + .25 * seg(t, t_go, t_go + .1)), q[3], q[4], q[0] % 3, .55)
        S.put(roots, 1.18, lamp=fl * near)
        cold = pulse(t, t_no + .2, t_cold + .3, t_cold + 1.2, t_go)
        contact(S, root(t)[0], root(t)[1] + 4, .26 * k, .55)
        if cold > 0:
            S.glow(X, Y + 20, 520, "#5fb4e6", .30 * cold, 1.6, ey=.34)
        an = math.radians(sw)
        cx, cy = lx_ - math.sin(an) * .21 * k, ly_ + math.cos(an) * .21 * k
        Ld = Light(A, L.sun, [(cx, cy, 300 * k / k1, (1, .64, .3), 1.75 * fl)], [(-5, 3, (1, .7, .35), .9, 2.2), (4, 4, (.45, .7, .95), .35, 2)])

        def hero(c):
            draw(c, t, fn, k)
            lantern_at(c, lx_, ly_, .34 * k, sw)
        S.dyn(hero, Ld.mul(.9), (X - 330, 700, X + 420, 1790))
        S.glow(cx, cy, 520 * k / k1, "#ff8f33", .5 * fl, 2.2)
        S.glow(cx, cy, 90 * k / k1, "#ffdf9a", .7 * fl, 1.6)
        mist(S, t, 1400, 150, "#4d8794", .36 + .3 * cold, seed=14, v=22, p=1)
        if t > t_go - .9:
            u = t - (t_go - .9)
            bx = W + 520 - 560 * u
            S.dyn(lambda c: boar(c, bx, 1870, 800, -1, .12 + .05 * math.sin(u * 6), "#4a3a32", ph=u * 1.15), dark, (bx - 560, 1250, bx + 560, 1960), p=1.35)
            for j, (o, s_) in enumerate(((620, 300), (900, 260))):
                S.dyn(lambda c: boar(c, bx + o, 1890, s_, -1, .1, "#6b5344", ph=u * 2.2 + j * .4), dark, (bx + o - 220, 1640, bx + o + 220, 1960), p=1.35)
        front_draw(S, fr, t)
        motes(S, t, 34, 5, (1, .7, .4), (1.2, 3), .5 * fl, 16, (220, 900, 900, 1600))
    return draw_


# ---------- 2. Дерево ----------
def rope_diagram(c, t, t0, t_un, t_cut, t_30, t1):
    """Карточка: обхват ÷ 3 = толщина."""
    if t < t0 or t > t1:
        return
    v = spring(t - t0, 2.2, .6)
    a = min(1, (t - t0) / .15) * (1 - seg(t, t1 - .25, t1))
    x0, y0, w, h = 48, 480, 440, 470
    c.save()
    c.translate(x0 + w / 2, y0 + h / 2)
    c.scale(.7 + .3 * v, .7 + .3 * v)
    c.translate(-w / 2, -h / 2)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeWH(w, h), 26, 26)
    c.drawRRect(r, ink("#04101f", .4 * a, blur=16))
    c.drawRRect(r, ink("#123a6e", .95 * a))
    for i in range(1, 11):
        c.drawLine(i * 40, 0, i * 40, h, ink(INK, .07 * a, 1))
        if i < 12:
            c.drawLine(0, i * 40, w, i * 40, ink(INK, .07 * a, 1))
    c.drawRRect(r, ink(INK, .9 * a, 3))
    cx, cy, R_ = w / 2, 150, 88
    for i in range(6):
        q = R_ * (1 - i / 6.3)
        c.drawCircle(cx, cy, q, ink(["#e4c193", "#cda06c"][i % 2], a))
    c.drawCircle(cx, cy, R_ - 3, ink("#6b4a34", a, 8))
    # верёвка: кольцо → прямая
    u = seg(t, t0 + .15, t0 + .75, eio)
    m = seg(t, t_un, t_un + .7, eio)
    Lr = 2 * math.pi * R_
    yl, wl = 330, 372
    s = np.linspace(0, 1, 60)
    th = -math.pi / 2 + (s - .5) * 2 * math.pi
    ring = np.stack([cx + (R_ + 9) * np.cos(th + math.pi), cy + (R_ + 9) * np.sin(th + math.pi)], 1)
    line = np.stack([cx + (s - .5) * wl, np.full(60, yl) + 5 * np.sin(s * 9)], 1)
    P = ring * (1 - m) + line * m
    P[:, 1] += -40 * math.sin(math.pi * m) * np.sin(np.pi * s)
    n = max(2, int(60 * u))
    cut = seg(t, t_cut, t_cut + .3, eo)
    fly = seg(t, t_cut + .45, t_cut + 1.0, eio)
    if cut <= 0:
        rope(c, P[:n:3] if n > 9 else P[:n], 13)
    else:
        for j in range(3):
            q = P[j * 20:(j + 1) * 20].copy()
            q[:, 0] += (j - 1) * 14 * cut
            if j == 0:
                tg = np.stack([np.linspace(cx - R_ * .98, cx + R_ * .98, 20), np.full(20, cy)], 1)
                q = q * (1 - fly) + tg * fly
                q[:, 1] -= 46 * math.sin(math.pi * fly)
            rope(c, q[::3], 13, ["#ffc85a", "#c9a56a", "#c9a56a"][j])
        for j in (-1, 1):
            xx = cx + j * (wl / 6 + 7)
            c.drawLine(xx, yl - 30, xx, yl + 30, ink("#ff8a66", cut * a, 5, dash=(9, 7)))
        text(c, "÷ 3", w - 66, 76, font("BalsamiqSans-Bold", 54), HOT, cut * a)
    k = spring(t - t_30, 2.4, .5) if t > t_30 else 0
    if k > 0:
        c.save()
        c.translate(cx, 428)
        c.scale(k, k)
        text(c, "от 30 см", 0, 0, font("BalsamiqSans-Bold", 58), "#ffffff", a)
        c.restore()
    elif t > t0 + .5:
        text(c, "обхват", cx, 428, font("BalsamiqSans-Bold", 46), INK, a * seg(t, t0 + .5, t0 + .8))
    c.restore()


@F1.shot(pre=.55, post=.6, tr=.7, how="leaf", y=1520, hot=("три", "верёвкой"), grade=dict(vig=.22, sat=1.12, bloom=.35))
def tree(E):
    G = 1410
    w = Woods(MORN, G, 60, k=.9, mist_=.7)
    ry = rays_bake(60, -80, 28, 74, 8, "#fff0b0", .32, 5)
    cam = Cam(0, 0, 330, ox=655, oy=G)
    k = cam.k
    L = Light(((1.0, .97, .86), (.80, .86, .78)), sun=(-.9, -.6, (1, .82, .5), .32), rim=[(5, 5, (1, .9, .6), .5, 2)])
    hx, hy = cam(-.03, 3.12)
    hol = blob([(hx - 62, hy + 70), (hx - 74, hy - 10), (hx - 40, hy - 88), (hx + 22, hy - 98), (hx + 66, hy - 40), (hx + 62, hy + 50), (hx + 12, hy + 92)])

    def tr_(c):
        oak(c, cam, crack=1.25)
        c.drawPath(hol, ink("#2a1810", 1, 26))
        c.drawPath(hol, ink("#8a6143", 1, 12))
        c.drawPath(hol, ink("#1c0f09"))
    trunk = bake(tr_, L)
    crw = bake(lambda c: crowns(c, cam, which=[z for z in CROWN if z[4] < .6], seed=5), L)
    md = Meadow(G, "day", L, 3)

    def near_(c):
        fern(c, 905, G + 30, 260, 1, "#79ab4a", "#467a35", 2)
        fern(c, 1010, G + 40, 210, -1, "#79ab4a", "#467a35", 5)
        fern(c, 60, G + 40, 210, 1, "#79ab4a", "#467a35", 7)
    fn_ = bake(near_, L)
    mush = bake(lambda c: (mushroom(c, 850, G + 44, 62), mushroom(c, 900, G + 52, 40)), L)
    fr = front_leaves(True)
    t_oak, t_rope, t_un, t_3, t_30 = E.w("дуб"), E.w("обмотай"), E.w("раздели"), E.w("три"), E.w("от")
    X1, Y1 = cam(-1.02, -.06)
    walk_t = min(2.1, t_oak + .6)
    x0, r0 = trunk_x(1.02)
    e = [cam(x0 - r0 * 1.02, 1.10), cam(x0 - r0 * .5, .985), cam(x0 + r0 * .4, .965), cam(x0 + r0 * 1.02, 1.07)]
    dist = (X1 + 420) / k / (STEP * .95)

    def fn(t):
        u = seg(t, -.3, walk_t, lambda x: eo(x, 1.35))
        x = lerp(-420, X1, u)
        p1 = walk(dist * u + .06, .95, mood="smile")
        look = pose("wow", chest=(.0, 1.02), head=(-.01, 1.25), tilt=16, hl=(-.06, .66), hr=(.14, .68), ly=1, lx=.5, op=.25, smile=.6)
        grab = pose("focus", hip=(0, .60), chest=(.05, 1.01), head=(.09, 1.235), hr=(.30, .95), hl=(.32, .90), fl=(-.17, 0), fr=(.13, 0), tilt=3)
        thr = pose("focus", hip=(-.02, .60), chest=(-.01, 1.02), head=(.04, 1.25), hr=(.10, 1.20), hl=(.16, 1.12), fl=(-.17, 0), fr=(.13, 0), tilt=6)
        wrap = pose("focus", hip=(.02, .60), chest=(.09, 1.00), head=(.14, 1.22), hr=(.60, 1.15), hl=(.62, 1.05), fl=(-.17, 0), fr=(.13, 0), tilt=2)
        pull = pose("smile", hip=(-.05, .59), chest=(-.03, 1.00), head=(.02, 1.23), hr=(.50, 1.10), hl=(.55, 1.04), fl=(-.20, 0), fr=(.13, 0), tilt=4)
        p = keys(t, (walk_t - .25, p1), (walk_t + .25, look), (t_rope - .25, look), (t_rope + .05, grab), (t_rope + .28, thr), (t_rope + .52, wrap, eo), (t_rope + 1.0, wrap), (t_rope + 1.35, pull), (t_rope + 1.7, wrap), (t_rope + 2.1, pull), (99, pull))
        p = dict(p)
        p["x"], p["y"] = x, Y1
        p["lx"] = p["lx"] if t < t_un else lerp(p["lx"], -.2, seg(t, t_un, t_un + .3))
        return alive(p, t, 4)

    def own(t):
        """Сова в дупле: спит, просыпается от шагов, недовольна."""
        wk = t_oak - .1
        lid = 1 - .60 * seg(t, wk, wk + .18) + .1 * seg(t, wk + 1.2, wk + 1.6)
        return dict(lid=max(lid, owl_blink(t)), look=(-.75, -.9 * seg(t, wk, wk + .3)), sq=1 + .05 * math.exp(-max(0, t - wk) * 5) * math.sin(max(0, t - wk) * 20) + .012 * math.sin(t * 2.2), tilt=-7 * seg(t, wk + .5, wk + .8) * (1 - seg(t, t_un, t_un + .4)))
    E.sfx("amb_birds", 0, -12, dur=E.d + 1, fade=(.4, .8))
    E.sfx("amb_windtrees", 0, -20, dur=E.d + 1, fade=(.4, .8))
    n = int(dist * 2)
    for i in range(n):
        tt = next((x for x in np.arange(-.2, walk_t + .1, .01) if dist * seg(x, -.3, walk_t, lambda z: eo(z, 1.35)) * 2 >= i + .25), None)
        if tt is not None and tt > 0:
            E.sfx("step_grass", tt, -15, pan=-.4 + .06 * i)
    E.sfx("owl_hoot", t_oak + .1, -14, pan=.15)
    E.sfx("rope_throw", t_rope + .22, -13)
    E.sfx("rope_creak", t_rope + 1.0, -17)
    E.sfx("pop", t_rope + .9, -20)
    E.sfx("whoosh_s", t_un, -20)
    E.sfx("snip", t_3 - .02, -15)
    E.sfx("pop", t_30, -16)

    def over(c, t):
        chip(c, "ДЕНЬ 1", t, .15, t_un + .2)
        rope_diagram(c, t, t_rope + .9, t_un, t_3 - .05, t_30, E.d + 1)
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (-60, 10, 1.0, 0), (22, -10, 1.07, 0), seed=4))
        w.back(S, t)
        S.glow(120, 120, 1300, "#fff1b8", .50, 1.9, .1)
        rays_(S, t, ry, .95)
        S.put(crw, .92, sway=(9, .16, 1400, 1300))
        S.put(trunk, 1)

        def ow(c):
            c.clipPath(hol, skia.ClipOp.kIntersect, True)
            q = own(t)
            owl(c, hx - 2, hy + 118 + 14 * (1 - seg(t, t_oak - .1, t_oak + .3, back)), 186, **q)
        S.dyn(ow, L, (hx - 90, hy - 120, hx + 90, hy + 110))
        md.back(S, t)
        S.put(fn_, 1, sway=(7, .27, G + 50, 240))
        S.put(mush, 1)
        contact(S, fn(t)["x"], Y1 + 2, 74, .30)
        u = seg(t, t_rope + .34, t_rope + .74, eo)
        ten = .5 + .5 * math.cos((t - t_rope - 1.0) * 8.4) if t_rope + 1.0 < t < t_rope + 2.3 else 0

        def hero(c):
            p = fn(t)
            hx_, hy_ = p["x"] + p["hr"][0] * k, p["y"] - p["hr"][1] * k
            if u > 0:
                P = cr(e, 10)
                m = max(2, int(len(P) * u))
                rope(c, [tuple(q + np.array([0, 5 * ten * math.sin(math.pi * i / len(P))])) for i, q in enumerate(P[:m:4])] + [tuple(P[m - 1])], 17)
            coil = t_rope - .15 < t < t_rope + .30
            draw(c, t, fn, k)
            if coil:
                for i in range(4):
                    c.drawOval(skia.Rect.MakeLTRB(hx_ - 26 + i * 3, hy_ - 8, hx_ + 26 - i * 2, hy_ + 86 - i * 6), ink("#4b3218", 1, 10))
                    c.drawOval(skia.Rect.MakeLTRB(hx_ - 26 + i * 3, hy_ - 8, hx_ + 26 - i * 2, hy_ + 86 - i * 6), ink("#c9a56a", 1, 6.5))
            if u > 0:
                sw = 8 * math.sin(t * 3.1)
                rope(c, [e[0], (e[0][0] - 26, e[0][1] + 6 + 3 * ten), (hx_, hy_), (hx_ - .06 * k + sw * .4, hy_ + .33 * k), (hx_ + sw, hy_ + .68 * k)], 15, seed=2)
        S.dyn(hero, L, (-460, 850, 860, 1470))
        md.front(S, t)
        front_draw(S, fr, t)
        mist(S, t, 1360, 130, "#fbf6d6", .30, seed=14, p=1)
        motes(S, t, 60, 3, a=.55)
        fall(S, t, 7, 6, ("#a9c25a", "#d9b04a", "#8fae4a"), 60, L=L)
    return draw_


# ---------- 3. Чертёж ----------
PL = dict(k=138, ox=566, oy=1335)


def ep1_lines(c):
    cam = Cam(0, 0, PL["k"], ox=PL["ox"], oy=PL["oy"])
    elevation(c, cam)


@F1.shot(pre=.75, post=.45, tr=.7, how="paper", y=1562, cap=True, grade=dict(vig=.5, sat=1.05, bloom=.25, bth=.75))
def blueprint(E):
    pap = paper_bake()
    dr = Draw(ep1_lines) if not DRY and not eng.DRY else None
    fr = Draw(lambda c: sheet_frame(c, "ДОМ НА ДЕРЕВЕ"), c0=2) if dr else None
    cam = Cam(0, 0, PL["k"], ox=PL["ox"], oy=PL["oy"])
    k = cam.k
    t_h, t_p, t_n = E.w("два", 0), E.w("площадка"), E.w("два", 2, d=E.w("на"))
    a, b = .25, max(t_h + .9, 3.4)
    uf = lambda t: clamp(seg(t, a, b, lambda x: x ** .92))
    E.sfx("paper", .0, -10)
    E.sfx("pencil", a, -16, dur=b - a, fade=(.05, .2))
    E.sfx("tick", t_h + .15, -15)
    E.sfx("tick", t_p + .25, -15)
    E.sfx("tick", t_n + .1, -16)
    x_, y_ = cam(-.86, F)

    def lines(c, t, al=1.):
        fr.show(c, seg(t, .1, 1.5, lambda x: x), al)
        dr.show(c, uf(t), al)
        v = seg(t, b - .5, b, eo)
        if v > 0:
            wv = .10 * math.sin(max(0, t - b) * 9) * pulse(t, b, b + .2, b + 1.3, b + 1.6)
            for q in ([(-.07, 0), (-.05, .66)], [(.07, 0), (.05, .66)], [(-.05, .66), (-.11, 1.16), (.11, 1.16), (.05, .66)], [(-.11, 1.13), (-.17, .7)], [(.11, 1.13), (.17 + .06 * (wv != 0), .7 + (.62 if wv != 0 else 0) + wv)]):
                L_(c, [(x_ + z * k, y_ - w_ * k) for z, w_ in q], 2.6, .95 * v * al, HOT)
            c.drawCircle(x_, y_ - 1.34 * k, .12 * k, ink(HOT, .95 * v * al, 2.8))

    def dims(c, t):
        pl = lambda t0: pulse(t, t0, t0 + .2, t0 + .9, t0 + 1.3)
        dim_t(c, cam(-1.3, 0), cam(-1.3, F), "2,5 м", seg(t, t_h - .1, t_h + .7, lambda x: x), off=-186, col=HOT, size=52, hot=pl(t_h + .1))
        dim_t(c, cam(-1.3, 0), cam(1.2, 0), "2,5 м", seg(t, t_p + .1, t_p + .9, lambda x: x), off=62, col=HOT, size=50, ta=(0, 54), hot=pl(t_p + .3))
        dim_t(c, cam(-1.3, F), cam(-1.3, F + 2.58), "2,6 м", seg(t, t_h + .5, t_h + 1.2, lambda x: x), off=-186)
        dim_t(c, cam(1.14, F), cam(1.14, F + 1.62), "1,7 м", seg(t, t_h + .8, t_h + 1.5, lambda x: x), off=176)
        x0, r0 = trunk_x(.82)
        dim_t(c, cam(x0 - r0, .82), cam(x0 + r0, .82), "Ø от 30 см", seg(t, t_h + 1.1, t_h + 1.8, lambda x: x), ta=(104, 14, "l"), size=44, col=HOT)
        v = seg(t, t_h + 1.3, t_h + 1.8, eo)
        if v > 0:
            p = cam(.25, 1.42)
            c.drawArc(skia.Rect.MakeLTRB(p[0] - 92, p[1] - 92, p[0] + 92, p[1] + 92), -90, 44 * v, False, ink(HOT, 1, 3.4))
            c.drawLine(p[0], p[1], p[0], p[1] - 116 * v, ink(HOT, .8, 2, dash=(10, 8)))
            text(c, "45°", p[0] - 22, p[1] - 58, font("BalsamiqSans-Bold", 44), HOT, v, al="r")
        # вид сверху: площадка 2,5 × 2,5
        z = spring(t - t_n + .15, 2.2, .55) if t > t_n - .15 else 0
        if z > 0:
            c.save()
            c.translate(925, 655)
            c.scale(z * .86, z * .86)
            s = 78
            c.drawRect(skia.Rect.MakeLTRB(-s - 16, -s - 50, s + 16, s + 56), ink("#0c2a52", .55, blur=8))
            for i in range(1, 6):
                c.drawLine(-s, -s + i * s / 3, s, -s + i * s / 3, ink(INK, .5, 1.6))
            L_(c, [(-s, -s), (s, -s), (s, s), (-s, s)], 3.4, 1, HOT, close=True)
            c.drawCircle(0, 0, 24, ink("#123a6e"))
            c.drawCircle(0, 0, 24, ink(INK, 1, 3))
            text(c, "сверху", 0, -s - 16, font("BalsamiqSans-Regular", 30), INK)
            text(c, "2,5 × 2,5", 0, s + 40, font("BalsamiqSans-Bold", 36), HOT)
            c.restore()
    E.lines, E.dims = lines, dims

    def draw_(S, t):
        z = 1.10 - .10 * seg(t, 0, 2.6)
        S.begin(t, Cam2(20 * (1 - seg(t, 0, 3)), 40 * (1 - seg(t, 0, 3)), z, -1.6 * (1 - seg(t, 0, 3)) + .15 * wob(t, 1, .1), W / 2, 1000))
        S.put(pap, 1)

        def ln(c):
            lines(c, t)
            dims(c, t)
        S.vec(ln)
        u = uf(t)
        dn = seg(t, b, b + .5, eio)
        tp = pencil_track(dr, uf, t) if u < 1 else pencil_track(dr, uf, b)
        rest = np.array([150, 1770])
        q = tp * (1 - dn) + rest * dn
        S.vec(lambda c: pencil_at(c, q[0], q[1], lerp(-52 + 3 * math.sin(t * 13), -15, dn), lift=.15 * math.sin(math.pi * dn) + .10 * dn))
        S.glow(180, 260, 1500, "#ffdca0", .16, 1.4)
    return draw_


# ---------- 4. Макет ----------
def house_model():
    M = Maket()
    p = M.part("trunk")
    p.log((0, 0, -.55), (0, 0, F + 1.45), .37, .31, col="#8a6248", n=22)
    b = M.part("brace")
    for x in (-1, 1):
        for y in (-1, 1):
            b.bar((x * .25, y * .44, 1.30), (x * 1.02, y * .44, 2.18), .115)
    b = M.part("beam")
    for y in (-.49, .39):
        b.box(-1.25, y, 2.14, 2.4, .10, .20, col=BEAM)
    j = M.part("joist")
    for x in (-1.2, -.8, -.42, .35, .75, 1.1):
        j.box(x, -1.25, 2.34, .07, 2.5, .115, col=BEAM)
    d = M.part("deck")
    n = 13
    w, hole = 2.5 / n, .42
    for i in range(n):
        y = -1.25 + i * w
        m = 0 if y < 0 < y + w else min(abs(y), abs(y + w))
        if m < hole:
            h = math.sqrt(hole ** 2 - m ** 2)
            d.box(-1.3, y, 2.455, 1.3 - h, w - .012, .045)
            d.box(h, y, 2.455, 1.2 - h, w - .012, .045)
        else:
            d.box(-1.3, y, 2.455, 2.5, w - .012, .045)
    wl = M.part("walls")
    x0, x1, y0, y1, hh = -.5, 1.14, -.92, .92, 1.66

    def wall(P, Q, out, n=9):
        P, Q = np.array(P, float), np.array(Q, float)
        o = np.array(out, float) * .045
        for i in range(n):
            a, b_ = P + (Q - P) * i / n, P + (Q - P) * (i + 1) / n - (Q - P) * .004
            wl.obox(a + np.array([0, 0, F]), b_ - a, o, (0, 0, hh), "wood", mix(WOOD, "#a8683c", .35), 2, wire=i in (0, n - 1))
    wall((x0, y0, 0), (x1, y0, 0), (0, 1, 0))
    wall((x0, y1, 0), (x1, y1, 0), (0, -1, 0))
    wall((x0, y0, 0), (x0, y1, 0), (1, 0, 0))
    wall((x1, y0, 0), (x1, y1, 0), (-1, 0, 0))
    for i in range(4):
        wl.box(x0 - .05, -.30 + i * .15, F + .02, .03, .145, 1.32, "wood", "#8a4f32", 2, wire=False)
    for z in (.3, 1.02):
        wl.box(x0 - .07, -.28, F + z, .03, .56, .07, "wood", "#4a2a1a", 1, wire=False)
    rl = M.part("rail")
    for x, y in ((-1.25, -1.2), (-.9, -1.2), (-.56, -1.2), (-1.25, 1.14), (-.9, 1.14), (-.56, 1.14), (-1.25, -.4), (-1.25, .4)):
        rl.box(x, y, F, .055, .055, .95, col=BEAM, long=2)
    for q_ in ((-1.28, -1.22, .78, .09), (-1.28, 1.12, .78, .09)):
        rl.box(q_[0], q_[1], F + .93, q_[2], q_[3], .05, col=WOOD)
    rl.box(-1.28, -1.22, F + .93, .09, 2.43, .05, col=WOOD)
    for z in (.33, .63):
        rl.box(-1.26, -1.19, F + z, .72, .03, .035, "wood", "#c9a56a")
        rl.box(-1.26, 1.15, F + z, .72, .03, .035, "wood", "#c9a56a")
        rl.box(-1.24, -1.18, F + z, .03, 2.34, .035, "wood", "#c9a56a")
    for x in (-1.17, -.83):
        rl.box(x, -1.33, -.5, .03, .03, F + .5, "wood", "#c9a56a", 2)
    for i in range(9):
        rl.box(-1.2, -1.34, -.3 + i * .3, .41, .05, .045, col="#b07c4c")
    for sx, x in ((-1, x0), (1, x1)):
        wl.tri([[(x, y0, F + hh), (x, y1, F + hh), (x, 0, F + 2.52)]], [[(sx, 0, 0)] * 3], [[(0, 0), (1, 0), (.5, .5)]], "wood", mix(WOOD, "#a8683c", .35), wl.nid())
    g = M.part("glass")
    g.quad([(.15, y0 - .012, F + .67), (.85, y0 - .012, F + .67), (.85, y0 - .012, F + 1.33), (.15, y0 - .012, F + 1.33)], None, "#ffcf73", em=.95)
    q = M.part("frame")
    for a in ((.11, .67, .06, .66), (.83, .67, .06, .66), (.48, .67, .04, .66)):
        q.box(a[0], y0 - .05, F + a[1], a[2], .05, a[3], col="#8f5d38")
    for z in (.63, 1.31, .98):
        q.box(.09, y0 - .055, F + z, .82, .05, .05, col="#8f5d38")
    r = M.part("roof")
    rx0, rx1, ez, rz, ey = -.74, 1.38, F + 1.60, F + 2.60, 1.18
    S_ = lambda t, v, sy: np.array([rx0 + (rx1 - rx0) * t, sy * ey * (1 - v), ez + (rz - ez) * v])
    for sy in (-1, 1):
        r.quad([S_(0, 0, sy), S_(1, 0, sy), S_(1, 1, sy), S_(0, 1, sy)] if sy < 0 else [S_(1, 0, sy), S_(0, 0, sy), S_(0, 1, sy), S_(1, 1, sy)], "wood", "#6e4a2f")
        for jx in range(7):
            for i in range(-1, 15):
                a0 = (i + (.5 if jx % 2 else 0)) / 14
                a1 = min(1, a0 + 1 / 14)
                a0 = max(0, a0)
                if a1 - a0 < .01:
                    continue
                v0, v1 = jx / 7, min(1.02, (jx + 1.3) / 7)
                up = np.array([0, sy * .012, .02])
                o = S_(a0, v0, sy) + up * 1.4
                r.obox(o, S_(a1, v0, sy) - S_(a0, v0, sy) - np.array([.006, 0, 0]), S_(a0, v1, sy) - S_(a0, v0, sy) - up * .8, np.array([0, sy * .012, .022]), "shingle", r.r.choice(ROOF), 1, wire=False, v=.12)
    r.box(rx0 - .03, -.05, rz - .02, rx1 - rx0 + .06, .1, .07, col="#8a5238")
    r.E += [(S_(0, 0, -1), S_(1, 0, -1)), (S_(0, 0, -1), S_(0, 1, -1)), (S_(1, 0, -1), S_(1, 1, -1)), (S_(0, 0, 1), S_(1, 0, 1)), (S_(0, 0, 1), S_(0, 1, 1)), (S_(1, 0, 1), S_(1, 1, 1))]
    return M.seal()


@F1.shot(pre=1.0, post=2.9, tr=0, how="cut", y=1562, gaps=[(2, 2.3)], hot=("снизу", "вверх"), grade=dict(vig=.5, sat=1.05, bloom=.4, bth=.72))
def model(E):
    pap = paper_bake(5, ("#235a99", "#153f75", "#0b2647"))
    pap0 = paper_bake()
    M = house_model() if not eng.DRY else None
    bp = F1.build(2)
    t_d, t_s, t_u = E.w("деталей"), E.w("собираем"), E.w("вверх", end=True)
    N = [("brace", "Укосины", "4 шт, под 45°", (1.02, -.44, 1.6), .55), ("beam", "Балки", "2 шт, на болтах", (1.15, -.49, 2.24), .85), ("joist", "Лаги", "через 40 см", (1.17, -.9, 2.40), 1.25), ("deck", "Пол", "зазор у ствола 5 см", (1.2, -.6, 2.5), 1.75), ("walls", "Стены", "доски", (1.14, -.2, F + .9), 2.5), ("roof", "Крыша", "скат, чтобы стекало", (1.2, -.5, F + 2.0), 3.55)]
    if M:
        N = [(n, s, s2, M.anchor(n, 44, 25, -1), u) for n, s, s2, q, u in N]
    pops = [t_d - .15 + i * .30 for i in range(6)]
    joins = [t_s + .05 + i * .24 for i in range(6)]
    E.sfx("whoosh_l", .05, -14)
    for i in range(6):
        E.sfx("pop", pops[i], -17 - .3 * i, rate=1 + .06 * i)
        E.sfx("wood_clack", joins[i] + .19, -9, rate=.86 + .05 * i, pan=.1 * (-1) ** i)
    E.sfx("shine", joins[5] + .5, -16)
    E.sfx("amb_room", 0, -30, dur=E.d + 1, fade=(.3, .5))

    def draw_(S, t):
        v = seg(t, .05, 1.0, eio)
        g = seg(t, joins[5] + .2, E.d + .3, lambda x: ss(x))
        yaw = lerp(0, 34, v) + 10 * seg(t, 1, joins[0], ss) - lerp(0, 74, g)
        pit = lerp(0, 25, v) - 5 * g
        ex = 1 - seg(t, joins[0], joins[0] + .1)
        k = lerp(PL["k"], 118, v)
        k = lerp(k, 196, seg(t, joins[3], joins[5] + .9, eio))
        S.begin(t, Cam2(0, 0, 1))
        S.put(pap0, 1)
        if v > 0:
            S.put(pap, 1, v)
        zc = lerp(0, 2.55 + 1.75 * 1, v)
        zc = lerp(zc, 2.35, seg(t, joins[3], joins[5] + .9, eio))
        oy = lerp(PL["oy"], 905, v)
        ox = lerp(PL["ox"], 716, v)
        ox = lerp(ox, 540, seg(t, joins[2], joins[5] + .9, eio))
        M.cam(yaw, pit, k, ox, oy, (0, 0, zc))
        for i, (n, *_r) in enumerate(N):
            p = M.P[n]
            up = _r[3]
            lift = up * (1 - spring(t - joins[i], 2.3, .52)) if t > joins[i] else up
            a = spring(t - pops[i], 2.4, .55) if t > pops[i] else 0
            p.al = clamp((t - pops[i]) / .12) if t > pops[i] else 0
            p.off = np.array([0, 0, lift * lerp(1, 1, ex) + .5 * (1 - a)])
            p.sc = 1.
        for n in ("glass", "frame"):
            M.P[n].al, M.P[n].off = M.P["walls"].al, M.P["walls"].off
        rl = M.P["rail"]
        rl.al = clamp((t - joins[4]) / .12) if t > joins[4] else 0
        rl.off = np.array([0, 0, .9 * (1 - spring(t - joins[4], 2.3, .52))])
        M.P["trunk"].al = seg(t, .3, .8)
        on = seg(t, joins[5] + .45, joins[5] + .7)
        gl = M.P["glass"]
        gl.T[:, 6] = .15 + .8 * on
        gl.T[:, 2:5] = np.array([.16, .26, .36]) * (1 - on) + np.array([1, .81, .45]) * on
        al = 1 - seg(t, .0, .35)
        if al > 0:
            S.vec(lambda c: (c.saveLayerAlpha(None, int(255 * al)), bp.lines(c, 99.), bp.dims(c, 99.), c.restore()))
        wa = seg(t, 0, .25) * (1 - seg(t, joins[4], joins[5] + .3))
        if wa > 0:
            sv = {n: (p.off, p.al) for n, p in M.P.items()}
            f0 = seg(t, .7, pops[0] + .4)
            for i, (n, *_r) in enumerate(N):
                M.P[n].off = np.array([0, 0, _r[3] * f0 if t < joins[i] else M.P[n].off[2]])
            M.wire(S.c, .85 * wa * (1 - .55 * seg(t, pops[0], pops[5])), w=2.2, only=[n for n in M.order if n not in ("glass", "rail")])
            for n, (o, a_) in sv.items():
                M.P[n].off, M.P[n].al = o, a_
        M.draw(S, floor=(-.55, 4.2), lamps=[(*M.pt("glass", (.5, -.95, F + 1.0)), 150, (1, .62, .25), .55 * on)] if on > 0 else ())
        if on > 0:
            x, y = M.pt("glass", (.5, -.93, F + 1.0))
            f = max(0, math.cos(math.radians(yaw)))
            S.glow(x, y, 260, "#ffb04a", .42 * on * f, 2)
        lab = 1 - seg(t, joins[0] + .1, joins[0] + .5)
        if lab > 0:
            c = S.c
            if lab < 1:
                c.saveLayerAlpha(None, int(255 * lab))
            A_ = [M.pt(n, q) for n, _s, _s2, q, _u in N]
            Y_ = spread([a_[1] for a_ in A_])
            for i, (n, s, s2, q, _u) in enumerate(N):
                label(c, *A_[i], 382, Y_[i], i + 1, s, s2, t - pops[i] - .12)
            if lab < 1:
                c.restore()
        text(S.c, "МАКЕТ", 90, 232, font("BalsamiqSans-Bold", 62), "#ffffff", v, al="l")
        S.glow(200, 240, 1500, "#ffdca0", .14, 1.4)
        if g > 0:
            motes(S, t, 40, 8, a=.5 * g)
    return draw_


# ---------- 5. Балки, укосины, болт ----------
def wrench(c, a, b, k):
    a, b = np.array(a, float), np.array(b, float)
    d = (b - a) / max(1e-6, np.linalg.norm(b - a))
    c.drawPath(poly([a - d * .10 * k, b], False), ink("#5b6871", 1, .042 * k))
    c.drawPath(poly([a - d * .10 * k, b], False), ink("#c3ccd2", 1, .022 * k))
    c.drawCircle(*map(float, b), .062 * k, ink("#6b7880"))
    c.drawCircle(*map(float, b), .050 * k, ink("#b9c3c9"))


def inset(c, ox, oy, r, u, fn):
    """Круглая врезка-лупа."""
    if u <= 0:
        return
    c.save()
    c.translate(ox, oy)
    c.scale(u, u)
    c.translate(-ox, -oy)
    c.drawCircle(ox, oy + 6, r + 12, ink("#04101f", .35, blur=12))
    c.drawCircle(ox, oy, r + 9, ink(INK))
    c.save()
    z = skia.Path()
    z.addCircle(ox, oy, r)
    c.clipPath(z, skia.ClipOp.kIntersect, True)
    fn(c)
    c.restore()
    c.restore()


def wood_cut(c, ox, oy, r):
    for i in range(16):
        x = ox - r + i * 15
        plank(c, [(x, oy - r), (x + 15.5, oy - r), (x + 15.5, oy + r), (x, oy + r)], ["#e3b985", "#d6a671"][i % 2], 400 + i, along=1, grain=.5, edge=.2, var=.02, knot=0)
    c.drawRect(skia.Rect.MakeLTRB(ox + 36, oy - r, ox + 62, oy + r), ink("#5a3a28"))


def bolt_side(c, x, oy, tw):
    """Болт сбоку: x — где шляпка садится, tw — поворот резьбы."""
    c.drawRect(skia.Rect.MakeLTRB(x - 258, oy - 25, x + 4, oy + 25), ink("#000", shader=lin((0, oy - 25), (0, oy + 25), ["#76838b", "#dbe2e6", "#5c6870"], [0, .35, 1])))
    c.drawPath(poly([(x - 258, oy - 25), (x - 258, oy + 25), (x - 284, oy)]), ink("#8a969d"))
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(x - 262, oy - 40, x - 88, oy + 40))
    for i in range(-1, 14):
        q = x - 252 + i * 13.5 + (tw % 1) * 13.5
        c.drawPath(poly([(q - 5, oy - 32), (q + 6, oy - 32), (q + 1, oy + 32), (q - 10, oy + 32)]), ink("#4d5961"))
        c.drawPath(poly([(q - 4, oy - 31), (q + 1, oy - 31), (q - 4, oy + 31), (q - 9, oy + 31)]), ink("#c9d2d7"))
    c.restore()
    c.drawRect(skia.Rect.MakeLTRB(x, oy - 46, x + 9, oy + 46), ink("#7d8a92"))
    f = tw * 6 % 1
    for j in range(4):
        y0, y1 = oy - 36 + (j - f) * 25, oy - 36 + (j + 1 - f) * 25
        y0, y1 = max(oy - 36, y0), min(oy + 36, y1)
        if y1 > y0:
            c.drawRect(skia.Rect.MakeLTRB(x + 9, y0, x + 38, y1), ink(["#8d9aa2", "#d5dde1", "#aab6bd", "#66737b"][int(j + tw * 6) % 4]))


@F1.shot(pre=.55, post=.7, tr=.7, how="zoom", y=1545, hot=("болты", "гвозди"), grade=dict(vig=.22, sat=1.10, bloom=.35))
def beams(E):
    G = 1420
    w = Woods(DAY, G, 80, k=1.0, mist_=.65)
    ry = rays_bake(1010, -80, 106, 150, 7, "#fffbe0", .26, 9)
    cam = Cam(0, 0, 400, ox=590, oy=G)
    k = cam.k
    L = Light(((1.0, 1.0, .95), (.84, .88, .82)), sun=(.7, -.7, (1, .92, .7), .24), rim=[(-5, 5, (1, .97, .8), .4, 2)])
    trunk = bake(lambda c: oak(c, cam, crack=1.25), L)
    crw = bake(lambda c: crowns(c, cam, which=[z for z in CROWN if z[4] < .5 and z[1] < 8], seed=5), L, blur=1.2)
    beam = bake(lambda c: base(c, cam, beams=1, braces=0, joists=0, deck=0, bolts=1), L)
    br_l = bake(lambda c: base(c, cam, beams=0, braces="left", joists=0, deck=0, bolts=0), L)

    def right(c):
        c.clipRect(skia.Rect.MakeLTRB(590, 0, 1300, 2000))
        base(c, cam, beams=0, braces=1, joists=0, deck=0, bolts=0)
    br_r = bake(right, L)
    shd = bake(lambda c: c.drawRect(skia.Rect.MakeLTRB(*cam(-.36, F - .36), *cam(.40, F - .52)), ink("#140a05", .5, blur=16)))
    sx, sy = cam(-.80, -.03)

    def stump(c, f):
        for i, (x, y, a) in enumerate(((800, G + 70, -3), (815, G + 44, 2), (790, G + 20, -1))):
            c.save()
            c.translate(x, y)
            c.rotate(a)
            plank(c, [(-190, -15), (190, -15), (190, 13), (-190, 13)], BEAM, 300 + i)
            c.drawOval(skia.Rect.MakeLTRB(183, -15, 197, 13), ink("#e0b684"))
            c.restore()
        limb(c, [(sx, sy + 8), (sx, sy - 104)], [118, 104], seed=6, crack=1.6, **BARK)
        c.drawOval(skia.Rect.MakeLTRB(sx - 105, sy - 126, sx + 105, sy - 80), ink("#5c3c29"))
        for i in range(6):
            q = .92 - i * .15
            c.drawOval(skia.Rect.MakeLTRB(sx - 105 * q, sy - 103 - 23 * q, sx + 105 * q, sy - 103 + 23 * q), ink(["#e6bf90", "#d0a06e"][i % 2]))
    md = Meadow(G, "day", L, 4, extra=stump)
    fnn = bake(lambda c: (fern(c, 940, G + 34, 240, 1, "#6fa347", "#3f7033", 2), fern(c, 40, G + 30, 200, 1, "#6fa347", "#3f7033", 7)), L)
    fr = front_leaves(True)
    t_b, t_u, t_45, t_n, t_no, t_bolt = E.w("балки"), E.w("укосины"), E.w("сорок"), E.w("гвозди"), E.w("удержат"), E.w("толстые")
    b_l = np.array(cam(trunk_x(1.4)[0] - .215, 1.44))
    b_r = cam(trunk_x(1.4)[0] + .235, 1.44)
    t_wr = t_n - .5
    ratch = lambda t: (t - t_bolt) * 1.35                 # обороты ключа

    def wr_ang(t):
        """Угол ключа: тянет вниз, перехватывает вверх."""
        q = max(0, (t - t_wr - .7)) * 1.35
        f = q % 1
        return lerp(-26, 34, eio(f / .6, 2)) if f < .6 else lerp(34, -26, ss((f - .6) / .4))

    def fn(t):
        a = math.radians(wr_ang(t))
        pul = (wr_ang(t) + 26) / 60
        hand = np.array([b_l[0] - .30 * k * math.cos(a), b_l[1] + .30 * k * math.sin(a)])
        hr = ((hand[0] - sx) / k, (sy - 100 - hand[1]) / k)
        work = pose("focus", hip=(-.01, .60 - .025 * pul), chest=(.03 - .03 * pul, 1.02 - .035 * pul), head=(.06 - .02 * pul, 1.245 - .035 * pul), hr=hr, hl=(hr[0] + .03, hr[1] - .06), fl=(-.12, 0), fr=(.12, 0), tilt=5 - 4 * pul)
        watch = pose("wow", chest=(-.01, 1.03), head=(-.005, 1.26), tilt=15, hl=(-.10, .64), hr=(.12, .66), ly=1, op=.15, smile=.5, fl=(-.10, 0), fr=(.10, 0))
        duck = pose("focus", hip=(-.02, .55), chest=(-.01, .95), head=(.0, 1.17), tilt=6, hl=(-.02, 1.22), hr=(.06, 1.24), eye=.3, fl=(-.12, 0), fr=(.12, 0))
        nod = pose("smile", chest=(.01, 1.03), head=(.03, 1.255), tilt=3, hl=(-.14, .60), hr=(.16, .80), lx=.6, ly=.4, fl=(-.10, 0), fr=(.10, 0))
        p = keys(t, (t_b - .3, watch), (t_b + .12, duck), (t_b + .45, duck), (t_b + .8, watch), (t_u + .7, nod), (t_wr, nod), (t_wr + .6, work), (99, work))
        p = dict(p, x=sx, y=sy - 100, pack=False)
        return alive(p, t, 6)
    E.sfx("amb_birds", 0, -14, dur=E.d + 1, fade=(.4, .6))
    E.sfx("amb_windtrees", 0, -22, dur=E.d + 1, fade=(.4, .6))
    E.sfx("whoosh_s", t_b - .12, -17)
    E.sfx("wood_thud", t_b + .12, -6)
    E.sfx("leaves_rustle", t_b + .16, -16)
    E.sfx("wood_clack", t_u + .16, -9, pan=-.2)
    E.sfx("wood_clack", t_u + .46, -9, pan=.2, rate=1.1)
    E.sfx("tick", t_45 + .1, -16)
    E.sfx("hammer", t_n + .10, -12, pan=.4)
    E.sfx("hammer", t_n + .42, -12, pan=.4)
    E.sfx("nail_ping", t_no + .05, -10, pan=.4)
    for i in range(6):
        if t_wr + .7 + i / 1.35 < E.d:
            E.sfx("ratchet", t_wr + .72 + i / 1.35, -15, pan=-.25)
    E.sfx("bolt_turn", t_bolt, -18, dur=1.6, pan=.4)
    gb = [(-1.25, F - .36, 1.15, F - .16)]

    def over(c, t):
        chip(c, "ДЕНЬ 2", t, .15, t_n - .1)
    E.over = over
    ox, oy, r = 850, 1130, 178

    def draw_(S, t):
        sh = 7 * math.exp(-max(0, t - t_b - .14) * 7) * math.sin(max(0, t - t_b - .14) * 46) * (t > t_b + .14)
        S.begin(t, cam_move(t, E.d, (18, -26, 1.0, 0), (-10, 14, 1.06, 0), seed=7))
        S.cam.y += sh
        w.back(S, t)
        S.glow(900, 60, 1200, "#fffbe0", .42, 1.9, .1)
        rays_(S, t, ry)
        S.put(crw, .92, sway=(9, .16, 1400, 1300))
        S.put(trunk, 1)
        # линии-призраки, потом настоящие детали
        g1 = seg(t, .2, t_b - .15) * (1 - seg(t, t_b + .1, t_b + .3))
        g2 = seg(t, .4, t_u - .1) * (1 - seg(t, t_u + .4, t_u + .6))
        if g1 > 0 or g2 > 0:
            def gh(c):
                if g1 > 0:
                    for q in gb:
                        P = rect(cam, *q)
                        L_(c, P, 3.4, .95 * min(1, g1 * 3) * (1 if t < t_b + .1 else g1), close=True)
                if g2 > 0:
                    for s in (-1, 1):
                        x0, r0 = trunk_x(1.4)
                        a, b = np.array([x0 + s * (r0 - .10), 1.36]), np.array([s * 1.03 - .03, F - .33])
                        d = (b - a) / np.linalg.norm(b - a)
                        n = np.array([-d[1], d[0]]) * .062
                        L_(c, [cam(*(a + n)), cam(*(b + n)), cam(*(b - n)), cam(*(a - n))], 3.4, .95 * min(1, g2 * 3) * (1 if t < t_u + .4 else g2), close=True)
            S.vec(gh)
        if t > t_b - .22:
            u = spring(t - t_b + .22, 2.2, .52)
            S.put(shd, 1, seg(t, t_b, t_b + .3))
            S.put(beam, 1, min(1, (t - t_b + .22) / .1), dy=-620 * (1 - u), rot=5 * (1 - u))
            puff(S, t, *cam(-.3, F - .36), t_b + .12, 12, 3, 1.3)
            puff(S, t, *cam(.3, F - .36), t_b + .12, 12, 4, 1.3)
        for q, t0, s in ((br_l, t_u, -1), (br_r, t_u + .3, 1)):
            if t > t0:
                u = spring(t - t0, 2.5, .5)
                S.put(q, 1, min(1, (t - t0) / .1), dx=s * 420 * (1 - u), dy=260 * (1 - u), rot=s * 26 * (1 - u))
                puff(S, t, *cam(s * .95, F - .4), t0 + .17, 8, 5, .9)
        if t > t_u + .3:
            def bolts(c):
                for x, y, t0 in ((-.99, F - .305, t_u + .25), (.93, F - .305, t_u + .5), (trunk_x(1.4)[0] - .215, 1.44, t_u + .4), (trunk_x(1.4)[0] + .235, 1.44, t_u + .62)):
                    z = back(seg(t, t0, t0 + .2, lambda x: x), 2.2)
                    if t > t0:
                        bolt(c, *cam(x, y), .038 * k * z)
            S.dyn(bolts, L, (150, 400, 1100, 900))
        md.back(S, t)
        S.put(fnn, 1, sway=(7, .27, G + 50, 240))

        def hero(c):
            draw(c, t, fn, k)
            if t > t_wr + .1:
                a = math.radians(wr_ang(t))
                v = seg(t, t_wr + .1, t_wr + .6)
                p = fn(t)
                h = np.array([p["x"] + p["hr"][0] * k, p["y"] - p["hr"][1] * k])
                e_ = h + (b_l - h) * (.35 + .65 * v)
                wrench(c, h, e_, k)
                cap(c, h - np.array([6, 0]), h + np.array([8, -3]), .046 * k, .04 * k, COL["skin"], COL["skin2"])
        contact(S, sx, sy - 98, 88, .35)
        S.dyn(hero, L, (sx - 260, 640, sx + 420, sy - 60))
        md.front(S, t)
        # угол 45°
        v = seg(t, t_45 - .1, t_45 + .5, eo) * (1 - seg(t, t_n - .1, t_n + .15))
        if v > 0:
            def ang_(c):
                p = cam(.27, 1.40)
                rr = skia.Rect.MakeLTRB(p[0] - 200, p[1] - 200, p[0] + 200, p[1] + 200)
                c.drawArc(rr, -90, 44 * v, False, ink("#0d2b54", .6, 11))
                c.drawArc(rr, -90, 44 * v, False, ink(HOT, 1, 5))
                c.drawLine(p[0], p[1], p[0], p[1] - 236 * v, ink("#0d2b54", .6, 9))
                c.drawLine(p[0], p[1], p[0], p[1] - 236 * v, ink(HOT, 1, 4, dash=(14, 10)))
                z = spring(t - t_45 - .15, 2.4, .5) if t > t_45 + .15 else 0
                if z > 0:
                    c.save()
                    c.translate(p[0] + 104, p[1] - 244)
                    c.scale(z, z)
                    text(c, "45°", 0, 0, font("BalsamiqSans-Bold", 72), HOT, stroke=("#0d2b54", 13))
                    c.restore()
            S.vec(ang_)
        front_draw(S, fr, t)
        mist(S, t, 1370, 120, "#f3f7e6", .22, seed=14, p=1)
        fall(S, t, 6, 6, ("#a9c25a", "#d9b04a", "#8fae4a"), 60)
        if t_b + .1 < t < t_b + 2.5:
            fall(S, t - t_b + 1.1, 16, 9, ("#a9c25a", "#7fae4a", "#8fae4a"), 420, al=1 - seg(t, t_b + 1.6, t_b + 2.5))
        # врезка: гвоздь гнётся, болт держит
        ui = spring(t - t_n + .25, 2.2, .58) if t > t_n - .25 else 0
        if ui > 0:
            c = S.c
            vl = seg(t, t_n - .2, t_n + .1, eo)
            q0 = S.pt(*b_r)
            e_ = (lerp(q0[0], ox - 60, vl), lerp(q0[1], oy - 160, vl))
            c.drawLine(*q0, *e_, ink("#0d2b54", .6, 9))
            c.drawLine(*q0, *e_, ink(INK, 1, 4))
            sw = seg(t, t_bolt - .35, t_bolt - .05, eio)

            def cont(c):
                wood_cut(c, ox, oy, r)
                bend = seg(t, t_no, t_no + .35, lambda x: back(x, 1.2))
                sag = 26 * bend * (1 - sw)
                c.save()
                c.translate(0, sag)
                plank(c, [(ox + 62, oy - r - 60), (ox + 126, oy - r - 60), (ox + 126, oy + r + 60), (ox + 62, oy + r + 60)], BEAM, 420, along=1)
                c.restore()
                c.drawRect(skia.Rect.MakeLTRB(ox + 126, oy - r, ox + r, oy + r), ink("#a9cbbb"))
                if sw < 1:
                    # гвоздь: тонкий, два удара, потом гнётся
                    dx = 60 * (1 - .5 * seg(t, t_n + .08, t_n + .13) - .5 * seg(t, t_n + .40, t_n + .45)) + 260 * ei(sw)
                    P = cr([(ox - 60 + dx, oy), (ox + 40 + dx, oy + sag * .15), (ox + 90 + dx, oy + sag * .8), (ox + 130 + dx, oy + sag * 1.2)], 8)
                    c.drawPath(poly(P, False), ink("#3f4a52", 1, 13, cap="b"))
                    c.drawPath(poly(P, False), ink("#c3ccd2", 1, 7, cap="b"))
                    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(ox + 126 + dx, oy + sag * 1.2 - 17, 10, 34), 3, 3), ink("#8d9aa2"))
                if sw > 0:
                    go = seg(t, t_bolt - .2, t_bolt + 1.7, lambda x: eo(x, 1.6))
                    bolt_side(c, ox + 126 + 300 * (1 - sw) + 96 * (1 - go), oy, 6 * go)
            inset(c, ox, oy, r, ui, cont)
            z = spring(t - t_no - .1, 2.6, .45) * (1 - sw) if t > t_no + .1 else 0
            if z > 0:
                c.save()
                c.translate(ox + 128, oy - 128)
                c.scale(z, z)
                c.drawCircle(0, 0, 44, ink("#d8483a"))
                c.drawCircle(0, 0, 44, ink("#ffffff", 1, 5))
                for s in (-1, 1):
                    c.drawLine(-17, -17 * s, 17, 17 * s, ink("#ffffff", 1, 10))
                c.restore()
            z = spring(t - t_bolt - .1, 2.4, .5) if t > t_bolt + .1 else 0
            if z > 0:
                fb = font("BalsamiqSans-Bold", 42)
                wd = fb.measureText("болт от 20 мм")
                c.save()
                c.translate(ox, oy + 161)
                c.scale(z, z)
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-wd / 2 - 20, -33, wd + 40, 66), 16, 16), ink("#0d2b54", .92))
                text(c, "болт от 20 мм", 0, 14, fb, "#ffffff")
                c.restore()
                gc = spring(t - t_bolt - 1.6, 2.6, .45) if t > t_bolt + 1.6 else 0
                if gc > 0:
                    c.save()
                    c.translate(ox + 128, oy - 128)
                    c.scale(gc, gc)
                    c.drawCircle(0, 0, 44, ink("#4f9a4a"))
                    c.drawCircle(0, 0, 44, ink("#ffffff", 1, 5))
                    c.drawPath(poly([(-19, 1), (-5, 16), (20, -15)], False), ink("#ffffff", 1, 10))
                    c.restore()
    return draw_


# ---------- 6. Пол, вид сверху ----------
def man_top(c, mx, my, k, hl, hr, hd=(0, 84), K=COL, legs=0.):
    """Герой сверху на коленях, лицом вниз кадра; hl, hr — кисти относительно туловища (px)."""
    c.drawPath(blob([(mx - 86, my - 120), (mx + 96, my - 120), (mx + 110, my + 60), (mx, my + 120), (mx - 92, my + 60)]), ink("#0a0502", .4, blur=16))
    for s in (-1, 1):
        o = 9 * legs * s
        tube(c, [(mx + s * 34, my + 4), (mx + s * 50, my - 62 + o), (mx + s * 40, my - 118 + o)], [30, 26, 21], K["leg"], K["leg2"])
        c.drawPath(blob([(mx + s * 40 - 20, my - 108 + o), (mx + s * 40 + 20, my - 108 + o), (mx + s * 41 + 21, my - 156 + o), (mx + s * 41, my - 172 + o), (mx + s * 41 - 21, my - 156 + o)]), ink("#000", shader=lin((0, my - 110), (0, my - 170), [K["boot"], K["boot2"]])))
    c.drawPath(blob([(mx - 66, my - 34), (mx + 66, my - 34), (mx + 82, my + 26), (mx + 60, my + 70), (mx, my + 82), (mx - 60, my + 70), (mx - 82, my + 26)]), ink("#000", shader=lin((mx - 60, my - 30), (mx + 60, my + 70), [mul(K["coat"], 1.1), K["coat"], K["coat2"]])))
    c.drawPath(poly(cr([(mx - 60, my - 26), (mx, my - 34), (mx + 60, my - 26)], 8), False), ink(K["coat2"], 1, 15))
    for s, h in ((-1, hl), (1, hr)):
        a = np.array([mx + s * 62, my + 44], float)
        b = np.array([mx + h[0], my + h[1]], float)
        e, b = ik(a, b, 66, 66, -s)
        noodle(c, [a, e, b], [27, 23, 20], K["coat"], K["coat2"])
        d = (b - e) / max(1e-6, np.linalg.norm(b - e))
        cap(c, b + d * 6, b + d * 20, 18, 15, K["skin"], K["skin2"])
    c.drawPath(blob([(mx - 46, my + 58), (mx + 46, my + 58), (mx + 50, my + 92), (mx, my + 104), (mx - 50, my + 92)]), ink(K["scarf"]))
    hx, hy = mx + hd[0], my + hd[1]
    c.drawCircle(hx + 4, hy + 7, 56, ink("#0a0502", .35, blur=8))
    c.drawPath(blob([(hx - 9, hy + 48), (hx + 9, hy + 48), (hx + 6, hy + 62), (hx - 6, hy + 62)]), ink(K["skin2"]))
    c.drawCircle(hx, hy, 55, ink(K["hat2"]))
    for i in range(34):
        a = i / 34 * 6.283
        c.drawLine(hx + 44 * math.cos(a), hy + 44 * math.sin(a), hx + 54 * math.cos(a), hy + 54 * math.sin(a), ink(mul(K["hat"], .72), .7, 3))
    c.drawCircle(hx, hy, 45, ink("#000", shader=radg((hx - 14, hy - 16), 62, [mul(K["hat"], 1.2), K["hat"], mul(K["hat"], .68)], [0, .5, 1])))
    for i in range(14):
        a = i / 14 * 6.283
        c.drawPath(poly(cr([(hx, hy), (hx + 24 * math.cos(a + .12), hy + 24 * math.sin(a + .12)), (hx + 43 * math.cos(a), hy + 43 * math.sin(a))], 6), False), ink(mul(K["hat"], .6), .5, 2.6))


@F1.shot(pre=.5, post=.75, tr=.6, how="leaf", y=1530, hot=("пять", "сантиметров", "растет"), grade=dict(vig=.3, sat=1.10, bloom=.3))
def floor_(E):
    k = 330
    cx, cy = 540, 800
    T = lambda x, y: (cx + x * k, cy + y * k)
    R = lambda x0, y0, x1, y1: [T(x0, y0), T(x1, y0), T(x1, y1), T(x0, y1)]

    def under(c):
        r = random.Random(3)
        c.drawRect(skia.Rect.MakeLTRB(-MX, -MY, W + MX, H + MY), ink("#000", shader=lin((0, 0), (0, H), ["#4c6a38", "#3a5730"])))
        for _ in range(110):
            c.drawCircle(r.uniform(-MX, W + MX), r.uniform(-MY, H + MY), r.uniform(60, 200), ink(r.choice(["#5d7f3e", "#46652f", "#6e5a34", "#3a5529"]), .35, blur=50))
        leaves(c, [(r.uniform(-MX, W + MX), r.uniform(-MY, H + MY), r.uniform(16, 32), r.random() * 6, r.choice(["#a5652f", "#c48a38", "#7d8a3a", "#6b8a3c", "#8a5a30"]), r.randrange(4)) for _ in range(1300)])
        for x, y, s in ((90, 1330, 170), (980, 260, 190), (960, 1430, 210), (70, 300, 150), (560, 1650, 230), (200, 1780, 170), (980, 1800, 160), (520, 60, 170)):
            for i in range(9):
                a = i / 9 * 6.283 + x
                P0 = cr([(x, y), (x + math.cos(a) * s * .5, y + math.sin(a) * s * .5), (x + math.cos(a + .25) * s, y + math.sin(a + .25) * s)], 8)
                c.drawPath(poly(P0, False), ink("#3f7033", 1, 3))
                for t in range(3, len(P0) - 1):
                    d_ = P0[t + 1] - P0[t]
                    d_ /= np.linalg.norm(d_)
                    n_ = np.array([-d_[1], d_[0]])
                    ln = s * .22 * math.sin(math.pi * (t / len(P0) * .9 + .08))
                    for sd in (-1, 1):
                        e = P0[t] + n_ * sd * ln + d_ * ln * .5
                        c.drawPath(poly([P0[t] - d_ * 3, (P0[t] + e) / 2 + d_ * 5, e, (P0[t] + e) / 2 - d_ * 5]), ink(pal(["#4d8038", "#7fae4a"], r.random())))
    ug = bake(under, blur=2.6, trim=False)
    sh = bake(lambda c: c.drawRect(skia.Rect.MakeLTRB(*T(-1.02, -.95), *T(1.55, 1.62)), ink("#06120a", .62, blur=40)), blur=1)

    def frame_(c):
        for i, y in enumerate((-.47, .37)):
            plank(c, R(-1.25, y, 1.25, y + .1), mul(BEAM, .72), 10 + i)
        for i, x in enumerate((-1.2, -.8, -.4, 0, .4, .8, 1.13)):
            plank(c, R(x, -1.25, x + .07, 1.25), mul(BEAM, .95), 20 + i, along=1, grain=.6)
    fr0 = bake(frame_)
    m, w = 12, 2.5 / 12
    rr = random.Random(3)
    bo = []
    for i in range(m):
        y = -1.25 + i * w
        o = [rr.uniform(-.02, .02), rr.uniform(-.02, .02)]

        def one(c, y=y, i=i, o=o):
            c.drawPath(poly(R(-1.25, y + w - .01, 1.25, y + w + .02)), ink("#140a05", .35, blur=5))
            plank(c, R(-1.25 + o[0], y + .006, 1.25 + o[1], y + w - .006), WOOD, 50 + i, var=.12, knot=.5)
        bo.append(bake(one, box=(cx - 1.35 * k, cy + (y - .06) * k, cx + 1.35 * k, cy + (y + w + .08) * k)))

    def trunk_(c):
        c.drawCircle(cx, cy, .415 * k, ink("#0d0704"))
        c.drawCircle(cx + 5, cy + 7, .40 * k, ink("#000", .5, blur=6))
    hole = bake(trunk_)

    def rings(c):
        pts = [(cx + (.345 + .012 * math.sin(a * 7) + .008 * math.sin(a * 13 + 1)) * k * math.cos(a), cy + (.345 + .012 * math.sin(a * 7) + .008 * math.sin(a * 13 + 1)) * k * math.sin(a)) for a in np.linspace(0, 6.283, 60, endpoint=False)]
        c.drawPath(blob(pts), ink("#4a3022"))
        for i in range(70):
            a = i / 70 * 6.283
            c.drawLine(cx + .315 * k * math.cos(a), cy + .315 * k * math.sin(a), cx + .35 * k * math.cos(a + .03), cy + .35 * k * math.sin(a + .03), ink("#2a1910" if i % 2 else "#7a5540", .8, 4))
        for i in range(15):
            q = .305 * (1 - i / 15.5)
            P1 = [(cx + 6 * i / 15 + q * k * (1 + .02 * math.sin(a * 3 + i * .3)) * math.cos(a), cy - 5 * i / 15 + q * k * (1 + .02 * math.sin(a * 4 + i * .2)) * math.sin(a)) for a in np.linspace(0, 6.283, 40, endpoint=False)]
            c.drawPath(blob(P1), ink(["#e8c396", "#d3a46f"][i % 2] if i < 12 else ["#c78f5c", "#b57d4c"][i % 2]))
        for a, q in ((.4, .27), (2.5, .22), (4.4, .25)):
            c.drawLine(cx + 6, cy - 5, cx + q * k * math.cos(a), cy + q * k * math.sin(a), ink("#8a5a34", .5, 2.4))
    trk = bake(rings)

    def nails_(c):
        r = random.Random(7)
        for i in range(12):
            x, y = T(.35 + r.uniform(-.1, .1), -.92 + r.uniform(-.09, .09))
            a = r.random() * 6
            c.drawLine(x, y, x + 24 * math.cos(a), y + 24 * math.sin(a), ink("#5c6870", 1, 5))
            c.drawLine(x, y, x + 24 * math.cos(a), y + 24 * math.sin(a), ink("#d5dde1", 1, 2.2))
    nl = bake(nails_)
    if not eng.DRY:
        dp = []
        for q in (31, 57):
            n = noise(W // 2 + MX, H // 2 + MY, 105, q, 3)
            a = np.clip((n - .47) * 5, 0, 1)
            a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 6)
            o = np.zeros((*a.shape, 4), np.uint8)
            o[..., :3] = (a[..., None] * np.array([92, 88, 62])).astype(np.uint8)
            dp.append(Spr(np.ascontiguousarray(o), -MX, -MY, .5))
    top_ = bake(lambda c: crown(c, [(-40, 40, 280, 190, .8), (1120, 10, 260, 190, .8), (1130, 1180, 150, 230, .7)], 5, 54, ["#1d3b22", "#2a5229", "#3d6b2f", "#5a8a3a", "#83ad48"]), blur=8)
    t_f, t_g, t_5, t_gr, t_sw = E.w("пол"), E.w("ствола"), E.w("пять"), E.w("растет"), E.w("качается")
    # доски ложатся: первые семь быстро, последние руками героя
    at = [.15 + i * .13 for i in range(7)] + [t_f + .25, t_g + .55, t_5 + .9, t_gr + .55, t_sw + .75]
    for i, a in enumerate(at):
        if a < E.d - .2:
            E.sfx("wood_clack", a + .16, -13 if i < 7 else -8, rate=.9 + .03 * i, pan=.15 * (-1) ** i)
            if i >= 7:
                E.sfx("hammer", a + .52, -11, pan=-.2)
                E.sfx("hammer", a + .78, -12, pan=.2)
    E.sfx("amb_birds", 0, -15, dur=E.d + 1, fade=(.3, .6))
    E.sfx("amb_windtrees", 0, -20, dur=E.d + 1, fade=(.3, .6))
    E.sfx("tick", t_5, -14)
    E.sfx("tree_creak", t_gr, -13)
    E.sfx("tree_creak", t_sw, -13, rate=.85)

    def last(t):
        return max([i for i, a in enumerate(at) if t >= a - .45] or [0])

    def over(c, t):
        chip(c, "ДЕНЬ 3", t, .15, t_5 - .1)
    E.over = over
    dap = Light(((1.0, .98, .90), (.94, .93, .86)))

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (0, 20, 1.05, -2.2), (0, -10, 1.0, 1.4), seed=9))
        S.put(ug, .72)
        S.put(sh, .8)
        S.put(fr0, 1)
        n = last(t)

        def ghosts(c):
            for i in range(m):
                if t < at[i] + .1 and i <= n + 3:
                    y = -1.25 + i * w
                    L_(c, R(-1.25, y + .012, 1.25, y + w - .012), 3.2, .9, close=True, seed=i)
        S.vec(ghosts)
        for i in range(m):
            t0 = at[i]
            if t < t0 - (.3 if i >= 7 else 0):
                continue
            if i < 7:
                u = spring(t - t0, 2.6, .55)
                S.put(bo[i], 1, min(1, (t - t0) / .08), dx=(-1) ** i * 190 * (1 - u), sc=1 + .10 * (1 - min(1, u)))
            else:
                u = seg(t, t0 - .3, t0 + .16, eio)
                z = 1 - spring(t - t0 - .10, 3, .5) if t > t0 + .1 else 1
                S.put(bo[i], 1, min(1, (t - t0 + .3) / .1), dy=150 * (1 - u), rot=-5 * (1 - u) + 1.2 * z * (u >= 1), sc=1 + .05 * (1 - u))
        # гвозди
        def nn(c):
            for i in range(m):
                y = -1.25 + i * w
                for j, x in enumerate((-1.165, -.765, -.365, .435, .835, 1.165)):
                    t1 = at[i] + (.22 + .02 * j if i < 7 else .52 + (.26 if j > 2 else 0))
                    if t > t1:
                        for d_ in (.28, .72):
                            q = T(x, y + w * d_)
                            z = 1 + .8 * math.exp(-(t - t1) * 16)
                            c.drawCircle(*q, 3.6 * z, ink("#2b1a12", .9))
                            c.drawCircle(q[0] - 1, q[1] - 1, 1.4, ink("#e9d7bd", .7))
        S.vec(nn)
        S.put(hole, 1)
        grow = 1 + .075 * seg(t, t_gr - .1, t_gr + .9)
        sw = pulse(t, t_sw - .1, t_sw + .2, E.d, E.d + 1)
        S.put(trk, 1, sc=grow, dx=11 * sw * math.sin((t - t_sw) * 4.4), dy=6 * sw * math.sin((t - t_sw) * 3.1), piv=(cx, cy))
        S.put(nl, 1)
        for i, d_ in enumerate(dp):
            S.put(d_, 1.02, .34 + .18 * math.sin(t * .9 + i * 2), mode=1, dx=22 * math.sin(t * .5 + i * 3), dy=16 * math.sin(t * .37 + i))
        # герой у текущей доски
        i = max(7, n)
        prev = max(7, i - 1)
        y1, y0 = -1.25 + i * w, -1.25 + prev * w
        mv = seg(t, at[i] - .45, at[i] - .1, eio) if i > 7 else seg(t, at[7] - .9, at[7] - .3, eo)
        sx_ = {7: -.63, 8: -.66, 9: -.60, 10: -.52, 11: -.60}
        px = lerp(sx_[prev] if i > 7 else -1.9, sx_[i], mv)
        py = lerp(y0, y1, mv) - .42 + (.0 if abs(px) > .5 else 0)
        # обходит ствол по дуге
        py -= .42 * math.sin(math.pi * mv) * (1 if i > 7 and y1 > -.2 and y1 < .75 else .0)
        tt = t - at[i]
        reach = seg(tt, -.35, -.1) * (1 - seg(tt, .2, .4))
        hit = 0.
        for h in (.52, .78):
            hit = max(hit, pulse(tt, h - .20, h - .06, h - .05, h))
        hl = np.array([-84, 150 - 30 * (1 - reach)])
        hr = np.array([84, 150 - 30 * (1 - reach)])
        hr = hr + np.array([10, -46]) * hit

        def hero(c):
            x, y = T(px, py)
            c.save()
            c.translate(x, y)
            c.rotate(7 * math.sin(6.283 * mv) if 0 < mv < 1 else 0)
            c.translate(-x, -y)
            man_top(c, x, y, k, hl, hr, (2 * math.sin(t * 2), 84 + 5 * hit), legs=math.sin(mv * 12.6) if 0 < mv < 1 else 0)
            if .35 < tt < 1.05:
                h = np.array([x, y]) + hr + np.array([0, 16])
                c.save()
                c.translate(*map(float, h))
                c.rotate(62 - 26 * hit)
                c.scale(1 + .12 * hit, 1 + .12 * hit)
                c.drawRect(skia.Rect.MakeLTRB(-8, -4, 118, 22), ink("#0a0502", .30, blur=7))
                plank(c, [(-10, -8), (112, -8), (112, 8), (-10, 8)], "#c98f55", 91)
                c.drawPath(blob([(104, -30), (128, -30), (130, 0), (128, 30), (104, 30), (102, 0)]), ink("#000", shader=lin((102, 0), (130, 0), ["#8d9aa2", "#dbe2e6", "#5c6870"])))
                c.restore()
        S.dyn(hero, dap, (-300, 200, 1400, 1560))
        # зазор
        v = seg(t, t_g, t_g + .6, eo)
        if v > 0:
            def gap(c):
                pl = 1 + .5 * pulse(t, t_5 - .1, t_5 + .1, t_5 + .5, t_5 + .9)
                c.drawArc(skia.Rect.MakeLTRB(cx - .382 * k, cy - .382 * k, cx + .382 * k, cy + .382 * k), -90, 359.9 * v, False, ink(HOT, .95, 5 * pl, dash=(16, 11)))
                note(c, cx + .382 * k * math.cos(-.5), cy + .382 * k * math.sin(-.5), 742, 560, "зазор 5 см", "по кругу", t=t - t_5 + .1)
                dim_t(c, T(.435, 1.31), T(.835, 1.31), "40 см", seg(t, .9, 1.7, lambda x: x), col=INK, size=44, ta=(0, 52))
            S.vec(gap)
        S.put(top_, 1.5, sway=(12, .17, 99999, 0))
        fall(S, t, 8, 6, ("#a9c25a", "#d9b04a", "#8fae4a"), 50)
    return draw_


# ---------- 7. Крыша на закате ----------
@F1.shot(pre=.5, post=.9, tr=.7, how="leafup", y=1530, hot=("скатом", "сова"), grade=dict(vig=.35, sat=1.10, bloom=.5))
def roof(E):
    w = Woods(SUNSET, 2060, 90, k=1.0, mist_=.5)
    ry = rays_bake(150, 640, -62, 58, 13, "#ffc070", .30, 4, 1500)
    cam = Cam(.3, 4.3, 268, ox=560, oy=770)
    k = cam.k
    L = Light(((.86, .70, .72), (.60, .50, .60)), sun=(-1.0, -.1, (1, .62, .34), .40), lamps=[(150, 700, 760, (1, .56, .26), .62)], rim=[(6, 1, (1, .72, .38), 1.0, 2.4)])
    c_back = bake(lambda c: crowns(c, cam, which=[z for z in CROWN if z[4] < .5], seed=5), L.mul(.9))
    oak_ = bake(lambda c: oak(c, cam, crack=1.25), L)
    M_ = [z for z in CROWN if z[4] >= .5 and not (.2 < z[0] < 1.9 and z[1] < 7.0) and not (-.9 < z[0] <= .2 and z[1] < 6.5)]
    c_front = bake(lambda c: crowns(c, cam, which=M_, seed=9), L)

    def house(c):
        base(c, cam)
        walls(c, cam, win="dark")
        railing(c, cam)
        ladder(c, cam)
    hs = bake(house, L)
    # гонт рядами: каждый ряд отдельным слоем, чтобы ложился на глазах
    E_ = lambda t, v: cam(-.74 + 2.12 * t + (.10 * v if t < .5 else -.10 * v) * abs(1 - 2 * t), F + 1.62 + v - .045 * math.sin(math.pi * t) * (1 - .3 * v))
    deck_ = bake(lambda c: c.drawPath(poly([E_(t, 0) for t in np.linspace(0, 1, 20)] + [E_(t, 1) for t in np.linspace(1, 0, 20)]), ink("#5a3622")), L)
    rr = random.Random(2)
    rows, tiles = 8, []
    for j in range(rows):
        v0 = j / rows
        x = -.06 + (.5 if j % 2 else 0) / 15
        while x < 1.0:
            wd = rr.uniform(.055, .078)
            a, b = max(0, x), min(1, x + wd)
            x += wd
            if b - a < .012:
                continue
            tiles.append((j, a, b, v0, rr.uniform(-.012, .012), mul(rr.choice(ROOF), rr.uniform(.86, 1.14) * (.86 + .22 * v0)), rr.randrange(999)))

    def tile(c, q):
        j, a, b, v0, dy, col, sd = q
        r = random.Random(sd)
        p0, p1, p2, p3 = E_(a, v0 + 1.28 / rows), E_(b, v0 + 1.28 / rows), E_(b, v0 + dy), E_(a, v0 + dy)
        h = p3[1] - p0[1]
        z = skia.Path()
        z.moveTo(*p0)
        z.lineTo(*p1)
        z.lineTo(p2[0], p2[1] - h * .16)
        z.quadTo(p2[0], p2[1], (p2[0] + p3[0]) / 2, p2[1] + h * .03)
        z.quadTo(p3[0], p3[1], p3[0], p3[1] - h * .16)
        z.close()
        c.save()
        c.translate(0, h * .07)
        c.drawPath(z, ink("#160806", .5))
        c.restore()
        c.drawPath(z, ink("#000", shader=lin(p0, p3, [mul(col, .62), col, mul(col, 1.16)], [0, .45, 1])))
        for _ in range(3):
            t = r.uniform(.15, .85)
            c.drawLine(p0[0] + (p1[0] - p0[0]) * t, p0[1], p0[0] + (p1[0] - p0[0]) * t + r.uniform(-2, 2), p3[1] - h * .12, ink("#2a120b", .22, 1.2))
        c.drawLine(p0[0], p0[1], p3[0], p3[1] - h * .16, ink("#1a0a06", .5, 1.4))
    n0 = sum(1 for q in tiles if q[0] < 3)
    done = bake(lambda c: [tile(c, q) for q in tiles[:n0]], L)
    rest = tiles[n0:]
    fr = front_leaves(False, top=False, cols=["#2a1a22", "#3a222a", "#543036", "#74443c"])
    t_kr, t_sk, t_d, t_owl, t_help = E.w("крыша"), E.w("скатом"), E.w("дождь"), E.w("сова"), E.w("помогает")
    hx, hy = cam(.98, F + 2.60)
    HK = k * 1.06
    beat = .46                                            # удар молотка
    t0h = .55
    tt = [t0h + i * (E.d - .7 - t0h) / len(rest) for i in range(len(rest))]
    hits = [t0h + i * beat for i in range(int((t_owl - .5 - t0h) / beat))]
    give = t_owl + .25                                    # сова подаёт гонтину

    def ham(t):
        """0 — замах, 1 — удар."""
        q = [h for h in hits if h >= t - .02]
        if not q:
            return .0
        u = 1 - (q[0] - t) / beat
        return ei(clamp((u - .62) / .38), 2.2) if u > .62 else (1 - eo(clamp(u / .4), 2)) * .9

    def fn(t):
        u = ham(t)
        up = np.array([.34, .84])
        dn = np.array([.44, .30])
        h = up * (1 - u) + dn * u + np.array([.10, 0]) * math.sin(math.pi * u)
        p = pose("smile", hip=(0, .10), chest=(.05 + .03 * u, .52 - .015 * u), head=(.09 + .03 * u, .755 - .025 * u), fl=(.40, -.20), fr=(.50, -.10), hr=tuple(h), hl=(.42, .16), tilt=6 + 5 * u, ly=-.8, lx=.3)
        turn = pose("smile", hip=(0, .10), chest=(.02, .54), head=(.05, .78), fl=(.40, -.20), fr=(.50, -.10), hr=(.52, .40), hl=(.58, .48), tilt=-2, lx=.8, ly=0, brow=.6)
        got = pose("grin", hip=(0, .10), chest=(.0, .54), head=(.03, .785), fl=(.40, -.20), fr=(.50, -.10), hr=(.40, .56), hl=(.44, .50), tilt=-4, lx=.6, ly=0)
        p = keys(t, (t_owl - .15, p), (t_owl + .3, turn), (give + .75, turn), (give + 1.15, got), (99, got))
        return alive(dict(p, x=hx, y=hy, f=-1, pack=False), t, 5)
    ox, oy = cam(-.30, F + 2.60)
    os_ = .46 * k

    def owlp(t):
        w1 = pulse(t, t_owl - .1, give + .1, give + .75, give + 1.1)
        hop = abs(math.sin(clamp((t - t_help - .1) / .7) * math.pi * 2)) * (t_help + .1 < t < t_help + .8)
        return dict(wing=(.05, .05 + .72 * w1), look=(.9, -.2 + .4 * w1), lid=max(.34 - .2 * w1, owl_blink(t)), turn=.55 * seg(t, t_sk, t_sk + .3), tilt=6 * w1 + 5 * math.sin(t * 1.3) * (1 - w1), sq=1 + .015 * math.sin(t * 2.2) + .05 * hop, dy=-16 * hop)

    def shg(c, x, y, a, s=1.):
        c.save()
        c.translate(x, y)
        c.rotate(a)
        c.scale(s, s)
        q = poly([(-20, -24), (20, -24), (20, 20), (0, 28), (-20, 20)])
        c.drawPath(q, ink("#5a2f20", 1, 3))
        c.drawPath(q, ink("#b36a45"))
        for x_ in (-9, 3, 12):
            c.drawLine(x_, -22, x_, 20, ink("#5a2f20", .35, 2))
        c.restore()
    E.sfx("amb_crickets", 0, -21, dur=E.d + 1, fade=(.5, .8))
    E.sfx("amb_birds", 0, -20, dur=E.d + 1, fade=(.3, .8))
    for i, h in enumerate(hits):
        if h > .2:
            E.sfx("hammer", h, -10 - (i % 2), pan=.25, rate=1 + .04 * (i % 3 - 1))
    E.sfx("owl_hoot", t_owl - .05, -15, pan=-.2)
    E.sfx("pop", give + .1, -20)
    E.sfx("drops", t_sk + .1, -17, dur=1.9, pan=.1)

    def over(c, t):
        chip(c, "ДЕНЬ 5", t, .15, t_owl - .2, x=250)
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (-22, 40, 1.0, -.4), (16, -24, 1.09, .3), seed=11))
        w.back(S, t)
        S.glow(150, 640, 1250, "#ffb35a", .72, 1.8, .12)
        S.glow(150, 640, 230, "#ffe9b0", .9, 1.5, .12)
        rays_(S, t, ry)
        S.put(c_back, .94, sway=(9, .15, 1300, 1300))
        S.put(oak_, 1)
        S.put(hs, 1)
        S.put(deck_, 1)
        S.put(done, 1)
        n = sum(1 for q in tt if t > q)

        def gh(c):
            for j in range(3, 9):
                L_(c, [E_(t_, j / 8) for t_ in np.linspace(0, 1, 16)], 2.6, .75, wob=0)
        S.vec(gh)

        def tl(c):
            for i in range(n):
                u = (t - tt[i]) / .16
                if u < 1:
                    c.save()
                    q = rest[i]
                    p = E_((q[1] + q[2]) / 2, q[3] + .06)
                    c.translate(p[0], p[1] - 46 * (1 - eo(u)))
                    c.scale(1.25 - .25 * eo(u), 1.25 - .25 * eo(u))
                    c.translate(-p[0], -p[1])
                    tile(c, q)
                    c.restore()
                else:
                    tile(c, rest[i])
        S.dyn(tl, L, (250, 380, 960, 900))
        S.put(c_front, 1.03, sway=(8, .17, 1200, 1100))
        o = owlp(t)
        dy = o.pop("dy")
        gv = seg(t, give + .45, give + .95, eio)

        def hero(c):
            draw(c, t, fn, HK, tools=lambda c, wh, h, a, k_, z: None)
            p = fn(t)
            h = np.array([hx - p["hr"][0] * HK, hy - p["hr"][1] * HK])
            if t < t_owl + .1:
                u = ham(t)
                a = math.radians(lerp(-120, -192, u))
                hammer(c, h, a, HK, head=-1)
                cap(c, h, h + np.array([3, -2]), .05 * HK, .046 * HK, COL["skin"], COL["skin2"])

        def ow(c):
            owl(c, ox, oy + dy, os_, **o)
            wx, wy = ox + (.24 + .30 * o["wing"][1]) * os_ + 8, oy + dy - (.34 + .32 * o["wing"][1]) * os_
            if t > t_sk - .3:
                a0 = np.array([wx, wy])
                p = fn(t)
                hnd = np.array([hx - p["hl"][0] * HK, hy - p["hl"][1] * HK - 18])
                q = a0 * (1 - gv) + hnd * gv + np.array([0, -40 * math.sin(math.pi * gv)])
                shg(c, q[0], q[1], lerp(8, -14, gv) + 6 * math.sin(t * 3), .95 * back(seg(t, t_sk - .3, t_sk, lambda x: x)))
        S.dyn(hero, L.mul(1.05), (hx - 330, hy - 330, hx + 160, hy + 90))
        S.dyn(ow, L.mul(.88), (ox - 130, oy - 190, hx, oy + 40))
        # вода скатывается по скату: тонкие голубые стрелки
        v = pulse(t, t_sk, t_sk + .3, t_d + .7, t_d + 1.1)
        if v > 0:
            def wt(c):
                for i in range(7):
                    x = .10 + i * .135
                    u = ((t - t_sk) * .85 + i * .37) % 1
                    P = [E_(x, 1.0 - .98 * z) for z in np.linspace(max(0, u - .28), u, 8)]
                    c.drawPath(poly(P, False), ink("#0d2b54", .35 * v, 13))
                    c.drawPath(poly(P, False), ink("#9fe0ff", .95 * v, 6))
                    e = P[-1]
                    c.drawPath(poly([(e[0] - 13, e[1] - 4), (e[0] + 13, e[1] - 4), (e[0], e[1] + 18)]), ink("#9fe0ff", .95 * v))
                    if u > .9:
                        p = E_(x, 0)
                        c.drawCircle(p[0], p[1] + 160 * (u - .9) * 10 * .5, 5, ink("#9fe0ff", v * (1 - (u - .9) * 10)))
            S.vec(wt)
        front_draw(S, fr, t)
        motes(S, t, 70, 3, (1, .75, .45), a=.6)
        fall(S, t, 7, 6, ("#c98b36", "#d9a33f", "#a5652f"), 55, L=L)
    return draw_


# ---------- 8. Ночь ----------
@F1.shot(pre=.6, post=1.0, tr=.8, how="mix", y=1300, hot=("лестницу", "останется"), grade=dict(vig=.5, sat=1.08, bloom=.6))
def night(E):
    G = 1500
    w = Woods(NIGHT, G, 20, stars=130)
    cam = Cam(0, 0, 212, ox=520, oy=G)
    k = cam.k
    lamp, win, rw = cam(-.70, F + 1.32), cam(.5, F + 1.0), cam(-.17, F + 1.12)
    A = ((.30, .42, .56), (.17, .27, .36))
    RM = [(-5, 4, (.55, .8, 1), .75, 1.8)]
    LP = [(lamp[0], lamp[1] + 30, 230, (1, .66, .32), 1.05), (win[0], win[1] + 20, 170, (1, .66, .3), .75), (*cam(-1.0, .5), 150, (1, .6, .25), .25)]
    L = Light(A, sun=(.7, -.6, (.42, .62, .85), .30), rim=RM)
    LL = L.but(lamps=LP)
    c_back = bake(lambda c: crowns(c, cam, which=[z for z in CROWN if z[4] < .5], seed=5), L.mul(.8), lamps=LP)
    oak_ = bake(lambda c: oak(c, cam), L, lamps=LP)
    c_front = bake(lambda c: crowns(c, cam, which=[z for z in CROWN if z[4] >= .5], seed=9), L, lamps=LP)
    md = Meadow(G, "night", L, 3, lamps=LP)

    def ferns(c):
        fern(c, 120, G + 22, 190, 1, "#5b8f45", "#2c5030", 1)
        fern(c, 880, G + 18, 230, -1, "#5b8f45", "#2c5030", 2)
        fern(c, 985, G + 30, 170, 1, "#6a9c4a", "#2c5030", 5)
        mushroom(c, 300, G + 26, 44)
        mushroom(c, 336, G + 30, 28)
    fnn = bake(ferns, L)

    def house(c):
        base(c, cam)
        walls(c, cam)
        shingles(c, cam)
    hs = bake(house, L, lamps=LP)
    rail = bake(lambda c: railing(c, cam), L, lamps=LP)
    f2 = ground_f(G + 158, 14, 9)

    def low(c):
        ground2(c, f2, G + 158, 14, ["#2c4429", "#16241a", "#0b140e"])
        r = random.Random(4)
        leaves(c, [(r.uniform(-MX, W + MX), f2(0) + r.uniform(24, 300), r.uniform(18, 34), r.random() * 6, r.choice(["#8a5a2f", "#a8742f", "#6f7a34"]), r.randrange(4)) for _ in range(100)])
    lowg = bake(low, L.but(rim=[]))
    lowb = bake(lambda c: grass(c, f2, -MX, W + MX, 560, 58, ["#25422a", "#3b5f34", "#6b8a45"], 15), L.but(rim=[(-3, 3, (.5, .75, 1), .4, 1.2)]))
    fr = front_leaves(False)
    t_up, t_lad, t_who, t_st = E.w("подними"), E.w("лестницу"), E.w("кто"), E.w("останется")
    pulls = [t_up - .1 + i * .52 for i in range(5)]
    X, Y = cam(-.93, F)

    def lift(t):
        """Сколько метров лестницы уже втянуто."""
        return sum(.46 * seg(t, p, p + .34, eio) for p in pulls)

    def fn(t):
        ph = next((i for i, p in enumerate(pulls) if p - .18 <= t < p + .34), None)
        idle = pose("smile", hr=(.24, .86), hl=(.24, .66), tilt=-8, ly=-.6, lx=.4)
        wave = pose("smug", hr=(.22, .98), hl=(.20, .98), chest=(.05, 1.0), head=(.10, 1.21), tilt=-10, ly=-.8, lx=.5, hip=(-.02, .60))
        if ph is None:
            p = idle if t < pulls[0] else keys(t, (pulls[-1] + .34, idle), (pulls[-1] + .8, wave), (99, wave))
        else:
            q = pulls[ph]
            u = seg(t, q - .18, q, ss)
            v = seg(t, q, q + .34, eio)
            lo, hi = (.30, .40), (.20, 1.02)
            a = np.array([.24, .7]) * (1 - u) + np.array(lo) * u if v <= 0 else np.array(lo) * (1 - v) + np.array(hi) * v
            b = np.array([.22, 1.0]) * (1 - u * .4) + np.array([.26, .62]) * u * .4 if v <= 0 else np.array([.24, .84]) * (1 - v) + np.array([.28, .46]) * v
            hr, hl = (a, b) if ph % 2 == 0 else (b, a)
            p = pose("focus", hr=tuple(hr), hl=tuple(hl), hip=(-.04 * v, .59 - .03 * u + .02 * v), chest=(.07 * u - .11 * v, 1.0 - .03 * u + .03 * v), head=(.12 * u - .10 * v + .02, 1.22 - .03 * u + .03 * v), tilt=-9 + 6 * v, ly=-.7, lx=.3)
        return alive(dict(p, x=X, y=Y, f=-1, pack=False), t, 7)
    ox, oy = cam(1.12, F + 2.60)
    E.sfx("amb_night", 0, -10, dur=E.d + 1, fade=(.6, .8))
    E.sfx("amb_crickets", 0, -17, dur=E.d + 1, fade=(.6, .8))
    for i, p in enumerate(pulls):
        E.sfx("rope_creak", p, -14, pan=-.3, rate=1 + .05 * i)
        E.sfx("wood_tick", p + .3, -17, pan=-.3, rate=1 + .06 * i)
    E.sfx("boar_grunt", t_who - .2, -12, pan=.4)
    E.sfx("boar_grunt", t_st + .55, -11, pan=.35, rate=1.25)
    E.sfx("steps_heavy", .4, -22, dur=2.2, pan=.5)
    E.sfx("owl_hoot", t_st + .9, -13, pan=.3)

    def draw_(S, t):
        u, v = seg(t, .1, 2.9, lambda x: eio(x, 1.7)), seg(t, E.d - 1.25, E.d + .5, lambda x: x * x * (1.7 - .7 * x))
        z = math.exp(lerp(math.log(1.378), 0, u) + math.log(2.02) * v)
        S.begin(t, Cam2(lerp(40, 6, u) * (1 - v) + 47.8 * v + 4 * wob(t, 14, .13), lerp(-228, 10, u) * (1 - v) - 63.4 * v + 5 * wob(t, 15, .11), z, .3 * (1 - u)))
        w.back(S, t)
        S.glow(820, 260, 520, "#9cc8e8", .20, 2.2, .05)
        fl = flick(t)
        S.put(c_back, .94, sway=(8, .15, 1500, 1300), lamp=fl)
        S.put(oak_, 1, lamp=fl)
        md.back(S, t, lamp=fl)
        S.put(fnn, 1, sway=(6, .25, G + 30, 220))
        S.put(hs, 1, lamp=fl)
        Ld = LL.but(lamps=[(*q[:4], q[4] * fl) for q in LP])
        li = lift(t)

        def crew(c):
            q = pulse(t, t_st + .85, t_st + 1.0, t_st + 1.3, t_st + 1.5)
            owl(c, ox, oy, .40 * k, look=(-.5, -.95), lid=max(.12, owl_blink(t, 5)), turn=-.5, tilt=5 * math.sin(t * .8), sq=1 + .015 * math.sin(t * 2.1) + .06 * q)
            draw(c, t, fn, k)
        S.dyn(crew, Ld, (60, 290, 840, 1010))
        S.put(rail, 1, lamp=fl)

        def lad(c):
            y0 = .12 + li
            sw = .05 * math.sin(t * 2.6) * (1 if li > 0 else .3)
            if y0 < F - .25:
                c.save()
                c.clipRect(skia.Rect.MakeLTRB(-200, cam(0, F + .02)[1], W, 2000))
                n = int((F + .02 - .12) / .29)
                f = lambda s, u: cam(-1.0 + s * .175 + sw * (1 - u) ** 1.5 * (F - y0) / F * 1.6, y0 + (F + .02 - .12) * u)
                for s in (-1, 1):
                    rope(c, [f(s, u) for u in np.linspace(1, 0, 6)], .028 * k)
                for i in range(n):
                    u = (i + .35) / n
                    a, b = f(-1.28, u), f(1.28, u)
                    h = .02 * k
                    plank(c, [(a[0], a[1] - h), (b[0], b[1] - h), (b[0], b[1] + h), (a[0], a[1] + h)], "#b07c4c", 200 + i, grain=.5, var=.12)
                c.restore()
            for i in range(int(li / .29)):                # втянутые перекладины лежат стопкой
                yy = F + .02 + .035 * i
                a, b = cam(-1.22 + .01 * (i % 2), yy), cam(-.78 + .01 * (i % 2), yy)
                h = .02 * k
                plank(c, [(a[0], a[1] - h), (b[0], b[1] - h), (b[0], b[1] + h), (a[0], a[1] + h)], "#b07c4c", 220 + i, grain=.5, var=.12)
            x, y = cam(-.5, F + 1.62)
            c.drawLine(x, y, *cam(-.70, F + 1.66), ink("#3a2a1c", 1, 9))
            lantern_at(c, *cam(-.70, F + 1.66), .42 * k, 3.5 * math.sin(t * 1.5) + 2 * math.sin(t * 2.3))
        S.dyn(lad, Ld, (180, 560, 700, G + 20))
        for (x, y), q in ((win, .40), (rw, .17)):
            S.glow(x, y, q * k * 3.4, "#ff8a30", .42 * fl, 2.0)
        S.glow(lamp[0], lamp[1] + 22, 340, "#ff8f33", .5 * fl, 2.1)
        S.glow(lamp[0], lamp[1] + 22, 70, "#ffd890", .6 * fl, 1.6)
        S.put(c_front, 1.03, sway=(8, .17, 1300, 1100), lamp=fl)
        # кабаны приходят и смотрят вверх
        Lb = Ld.mul(1.55).but(rim=[(-4, 3, (.6, .85, 1), .9, 1.6), (5, 3, (1, .65, .3), .35, 2.5)])
        for i, (x1, y, s, dl, col, up) in enumerate(((815, G + 112, 318, 0, "#5a463c", .62), (1000, G + 124, 148, .5, "#6b5344", .5), (610, G + 132, 140, .25, "#6b5344", .55))):
            u = seg(t, .1 + dl, t_who - .1 + dl * .4, lambda x: eo(x, 1.4))
            x = lerp(x1 + 760, x1, u)
            mv = u < .995
            jmp = 0
            if i == 2:                                     # поросёнок подпрыгивает к лестнице
                for j in range(3):
                    z = (t - t_st - .5 - j * .42) / .36
                    if 0 < z < 1:
                        jmp = 44 * 4 * z * (1 - z)
            nod_ = 0 if mv else .06 * math.sin(t * 2.4 + i)
            up_ = up * seg(t, t_who - .3 + dl * .3, t_who + .3 + dl * .3)
            if jmp <= 0:
                contact(S, x, y + 2, s * .42, .4)
            S.dyn(lambda c: boar(c, x, y - jmp, s, -1, up_, col, ph=(x1 + 760 - x) / (s * .34 * 2) if mv else None, blink_=pulse((t + i) % 3.1, 1, 1.06, 1.1, 1.2), nod=nod_), Lb, (x - s * .75, y - s * .9 - jmp, x + s * .75, y + 24))
        S.put(lowb, 1.08, sway=(10, .33, G + 170, 60))
        S.put(lowg, 1.08)
        mist(S, t, 1530, 120, "#5f9aa6", .36, seed=11, v=20, p=1)
        flies(S, t, 26)
        front_draw(S, fr, t)
    return draw_


# ---------- 9. Дождь, дом в разрезе ----------
@F1.shot(pre=.8, post=2.6, tr=1.0, how="mix", y=1500, hot=("спи", "молния"), grade=dict(vig=.5, sat=1.08, bloom=.38, bth=.7))
def rain_in(E):
    w = Woods(NIGHT, 1980, 120, k=1.2, mist_=.8)
    cam = Cam(.32, F + .95, 430, ox=540, oy=760)
    k = cam.k
    xl, xr, top = -.5, 1.14, F + 1.62
    lx = cam(.60, 0)[0]
    lamp = (lx, cam(0, F + 1.30)[1])
    Lo = Light(((.27, .38, .52), (.17, .26, .36)), sun=(.6, -.7, (.42, .62, .85), .26), lamps=[(*cam(.3, F + .4), 420, (1, .6, .28), .16)], rim=[(-5, 4, (.5, .75, 1), .7, 2)])
    LP = [(lamp[0], lamp[1], 300, (1, .72, .40), 1.02), (lamp[0] - 60, lamp[1] + 300, 330, (1, .62, .32), .22)]
    Li = Light(((.40, .33, .34), (.40, .33, .34)))
    E_ = lambda t, v: cam(-.74 + 2.12 * t + (.10 * v if t < .5 else -.10 * v) * abs(1 - 2 * t), F + 1.62 + v - .045 * math.sin(math.pi * t))
    c_back = bake(lambda c: crowns(c, cam, which=[z for z in CROWN if z[4] < .5], seed=5), Lo.mul(.8))
    oak_ = bake(lambda c: oak(c, cam, crack=1.25), Lo)
    wx, wy, ww, wh = .83, F + 1.02, .44, .50

    def room(c):
        c.drawPath(poly(rect(cam, xl, F, xr, top + .06)), ink("#2b170d"))
        n = 10
        w_ = (xr - xl) / n
        for i in range(n):
            plank(c, rect(cam, xl + i * w_ + .003, F, xl + (i + 1) * w_ - .003, top + .06), mix(WOOD, "#a8683c", .3), 130 + i, along=1, var=.10, knot=.4)
        m = 9
        for j in range(m):
            v0, v1 = j / m, (j + 1) / m
            plank(c, [E_(.035, v1), E_(.965, v1), E_(.965, v0), E_(.035, v0)], mul("#9a653c", .80 - .025 * j), 160 + j, var=.07)
        for i, t in enumerate(np.linspace(.09, .91, 6)):
            plank(c, [E_(t - .012, 1), E_(t + .012, 1), E_(t + .012, -.02), E_(t - .012, -.02)], mul(BEAM, .9), 180 + i, along=1, grain=.6)
        plank(c, rect(cam, xl, top - .02, xr, top + .07), BEAM, 190, grain=1.1)
        window(c, cam, wx, wy, ww, wh, "dark", box=False)
    rm = bake(room, Li, lamps=LP)

    def trk(c):
        c.save()
        c.clipPath(poly([cam(-.6, F - .02), cam(.9, F - .02), cam(.9, F + 2.62), cam(-.6, F + 2.62)]), skia.ClipOp.kIntersect, True)
        oak(c, cam, limbs=False, crack=1.2, moss=0)
        c.restore()
        x0, r0 = trunk_x(F)
        c.drawOval(skia.Rect.MakeLTRB(cam(x0 - r0 - .07, 0)[0], cam(0, F + .035)[1], cam(x0 + r0 + .07, 0)[0], cam(0, F - .03)[1]), ink("#120805", .75))
    tin = bake(trk, Li.but(rim=[(-7, 1, (1, .72, .4), .55, 4)]), lamps=LP)

    def things(c):
        sx0, sx1, sy = .50, 1.06, F + 1.42
        plank(c, rect(cam, sx0, sy - .03, sx1, sy), WOOD, 201)
        x = sx0 + .03
        for bw, bh, col in ((.035, .15, "#b5523c"), (.03, .17, "#3f7f7a"), (.04, .14, "#d9a441"), (.03, .16, "#6b4a7a")):
            c.drawPath(poly(rect(cam, x, sy, x + bw, sy + bh)), ink("#000", shader=lin(cam(x, 0), cam(x + bw, 0), [mul(col, 1.15), mul(col, .7)])))
            c.drawLine(*cam(x + bw * .2, sy + bh * .75), *cam(x + bw * .8, sy + bh * .75), ink("#f3dfb4", .8, 2.4))
            x += bw + .004
        for jx, col in ((.74, "#d98b3a"), (.83, "#8fae4a"), (.93, "#c0503c")):
            g = rect(cam, jx - .034, sy, jx + .034, sy + .105)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(*g[0], *g[2]), 8, 8), ink(col, .92))
            c.drawRect(skia.Rect.MakeLTRB(g[0][0] + 5, g[0][1] + 8, g[0][0] + 10, g[2][1] - 8), ink("#fff", .35))
            c.drawRect(skia.Rect.MakeLTRB(g[0][0] - 1, g[0][1] - 11, g[1][0] + 1, g[0][1] + 2), ink("#b9c3c9"))
        c.drawPath(blob([cam(.30, F + .01), cam(.31, F + .13), cam(.6, F + .15), cam(1.0, F + .14), cam(1.10, F + .10), cam(1.10, F + .01), cam(.7, F)]), ink("#000", shader=lin(cam(.6, F + .15), cam(.6, F), ["#e9dcc0", "#a88f68"])))
        c.drawPath(blob([cam(.33, F + .16), cam(.35, F + .55), cam(.45, F + .62), cam(.52, F + .42), cam(.50, F + .16)]), ink("#000", shader=lin(cam(.5, F + .6), cam(.34, F + .2), ["#f6ead2", "#c7b089"])))
        bx, by = cam(-.40, F)
        c.drawPath(blob([(bx - 36, by), (bx - 42, by - 88), (bx - 20, by - 132), (bx + 26, by - 132), (bx + 40, by - 84), (bx + 38, by)]), ink("#000", shader=lin((bx + 30, by - 130), (bx - 30, by), [mul(COL["pack"], 1.2), COL["pack"], COL["pack2"]])))
        c.drawPath(blob([(bx - 24, by - 14), (bx - 26, by - 62), (bx + 24, by - 62), (bx + 26, by - 14)]), ink(mul(COL["pack"], .86)))
        c.drawPath(blob([(bx - 46, by - 128), (bx - 46, by - 156), (bx + 44, by - 156), (bx + 44, by - 128)]), ink("#000", shader=lin((0, by - 156), (0, by - 126), ["#cc6550", "#8d3a2b"])))
        rx, ry = cam(-.40, F + 1.18)
        for i in range(4):
            for col, q in (("#4b3218", 10), ("#c9a56a", 6.5)):
                c.drawOval(skia.Rect.MakeLTRB(rx - 25 + i * 3, ry - 8 + i * 2, rx + 25 - i * 2, ry + 86 - i * 6), ink(col, 1, q))
        c.drawCircle(rx, ry - 8, 6, ink("#59656d"))
        c.drawPath(poly([cam(-.30, F + .012), cam(.26, F + .012), cam(.30, F - .012), cam(-.34, F - .012)]), ink("#3f7f7a"))
        plank(c, rect(cam, wx - ww / 2 - .06, wy - wh / 2 - .055, wx + ww / 2 + .06, wy - wh / 2 - .015), WOOD, 208)
    th = bake(things, Li.but(rim=[(4, 5, (1, .8, .5), .45, 2)]), lamps=LP)

    def cut(c):
        base(c, cam)
        for x, s in ((xl - .07, 210), (xr, 211)):
            plank(c, rect(cam, x, F, x + .07, top + .02), "#dcae78", s, along=1, grain=1.4, var=.02)
            c.drawPath(poly(rect(cam, x, F, x + .07, top + .02)), ink("#3a2014", 1, 3))
        for t0, t1 in ((0, .035), (.965, 1)):
            plank(c, [E_(t0, 1), E_(t1, 1), E_(t1, 0), E_(t0, 0)], "#dcae78", 213, along=1, var=.02)
        r = random.Random(5)
        for i in range(24):
            t = i / 24
            p0, p1 = E_(t - .004, 1.0), E_(t + 1 / 24 + .004, 1.0)
            col = mul(r.choice(ROOF), r.uniform(.9, 1.2))
            q = poly([(p0[0], p0[1] - 24), (p1[0], p1[1] - 24), (p1[0], p1[1] + 7), (p0[0], p0[1] + 7)])
            c.drawPath(q, ink(col))
            c.drawPath(q, ink("#1d0b06", .7, 2))
        for t0, t1 in ((-.03, .0), (1.0, 1.03)):
            for j in range(8):
                q = poly([E_(t0, (j + 1.15) / 8), E_(t1, (j + 1.15) / 8), E_(t1, j / 8), E_(t0, j / 8)])
                c.drawPath(q, ink(mul(r.choice(ROOF), r.uniform(.9, 1.15))))
                c.drawPath(q, ink("#1d0b06", .7, 2))
        railing(c, cam)
    ct = bake(cut, Lo.mul(1.0), lamps=[(*q[:4], q[4] * .30) for q in LP])
    c_front = bake(lambda c: crowns(c, cam, which=[z for z in CROWN if z[4] >= .5 and z[1] > 6.4], seed=9), Lo)
    rp = poly([E_(-.03, 1.03), E_(1.03, 1.03), E_(1.03, 0), cam(xr + .07, top), cam(xr + .07, F), cam(xl - .07, F), cam(xl - .07, top), E_(-.03, 0)])
    t_dry, t_gr, t_mol, t_but, t_sp = E.w("сухой"), E.w("грозу"), E.w("молния"), E.w("но"), E.w("спи")
    ux0, uy0 = .765, F + .47
    flash = lambda t: max(pulse(t, t_mol - .05, t_mol, t_mol + .05, t_mol + .16), .75 * pulse(t, t_mol + .2, t_mol + .24, t_mol + .28, t_mol + .75))
    low = lambda t: 1 - .55 * seg(t, t_sp - .3, t_sp + 1.6)      # лампа притухает

    def fn(t):
        q0 = dict(hip=(0, .11), fl=(.44, .02), fr=(.46, .03), kl=1, kr=1)
        sip = pose("smile", chest=(-.05, .53), head=(-.02, .77), tilt=-3, hl=(.24, .36), hr=(.22, .33), ly=-.4, lx=.4, eye=.9, **q0)
        up = pose("calm", chest=(-.055, .53), head=(-.02, .77), tilt=4, hl=(.13, .62), hr=(.11, .60), eye=0, **q0)
        look_ = pose("wow", chest=(-.05, .535), head=(-.01, .78), tilt=3, hl=(.23, .34), hr=(.21, .31), lx=1, ly=.5, op=.2, eye=1.1, smile=0, **q0)
        rel = pose("smile", chest=(-.06, .53), head=(-.03, .77), tilt=-4, hl=(.22, .31), hr=(.20, .28), eye=.55, lx=.2, **q0)
        slp = pose("sleep", chest=(-.07, .525), head=(-.045, .76), tilt=-13, hl=(.22, .30), hr=(.20, .27), **q0)
        yw = pose("yawn", chest=(-.07, .545), head=(-.06, .79), tilt=8, hl=(.22, .30), hr=(.20, .27), **q0)
        p = keys(t, (.7, sip), (1.35, up), (1.95, up), (2.5, sip), (t_mol - .1, sip), (t_mol + .15, look_, eo), (t_mol + 1.0, look_), (t_but + .2, rel), (t_but + .9, yw), (t_but + 1.5, yw), (t_sp - .25, slp), (99, slp))
        p = dict(p, x=cam(.56, 0)[0], y=cam(0, F + .13)[1], pack=False)
        sl = seg(t, t_sp - .3, t_sp)
        q = alive(p, t, 8, 1 + .7 * sl)
        q["head"] = (q["head"][0], q["head"][1] + .006 * math.sin(t * 1.5) * sl)
        return q
    Rw = random.Random(8)
    spl = [(Rw.uniform(0, 1), Rw.random(), Rw.uniform(.25, .5)) for _ in range(34)]
    E.sfx("amb_rain_roof", 0, -8, dur=E.d + 1, fade=(.9, 1.6))
    E.sfx("amb_rain_leaves", 0, -17, dur=E.d + 1, fade=(.9, 1.6))
    E.sfx("thunder_far", t_mol + .35, -11, pan=.3)
    E.sfx("sip", 1.45, -22)
    E.sfx("yawn", t_but + .85, -99)
    E.end = True

    def draw_(S, t):
        u = seg(t, -.5, 1.9, lambda x: eo(x, 2.2))
        z = math.exp(lerp(math.log(.79), math.log(1.09), u)) * lerp(1, .93, seg(t, 2, E.d))
        S.begin(t, Cam2(10 * u + 4 * wob(t, 16, .13), 14 * u + 5 * wob(t, 17, .11), z, .12 * wob(t, 18, .09)))
        fz = flash(t)
        dk = (.72, .80, .92)
        w.back(S, t, tint=tuple(q * (1 + 1.6 * fz) for q in dk))
        if fz > 0:
            S.glow(900, 200, 1500, "#cfe4ff", .55 * fz, 1.5, .05)
        rain_(S, t, 360, 1, 1100, (26, 60), (.08, .22), (1, 1.6))
        S.put(c_back, .95, sway=(12, .2, 1500, 1300))
        S.put(oak_, 1, tint=(1 + fz, 1 + fz, 1 + fz))
        fl = flick(t, k=.07) * low(t)
        S.put(rm, 1, lamp=fl)
        # дождь в окне
        S.c.save()
        a, b, c_, d, e, f = S.m(1)
        S.c.concat(skia.Matrix.MakeAll(a, b, c_, d, e, f, 0, 0, 1))
        S.c.clipRect(skia.Rect.MakeLTRB(*cam(wx - ww / 2, wy + wh / 2), *cam(wx + ww / 2, wy - wh / 2)))
        if fz > 0:
            S.c.drawRect(skia.Rect.MakeLTRB(*cam(wx - ww / 2, wy + wh / 2), *cam(wx + ww / 2, wy - wh / 2)), ink("#cfe4ff", .5 * fz))
        r = random.Random(6)
        x0, y0 = cam(wx - ww / 2, wy + wh / 2)
        for i in range(26):
            yy = (r.uniform(0, 260) + 620 * t * r.uniform(.8, 1.2)) % 260 - 20
            xx = x0 + r.uniform(0, 200)
            q = r.uniform(22, 46)
            S.c.drawLine(xx, y0 + yy, xx - .16 * q, y0 + yy + q, ink("#cfe8ff", r.uniform(.25, .55), 1.8))
        for i in range(9):                                # капли ползут по стеклу
            v = (t * r.uniform(.05, .12) + r.random()) % 1
            xx, yy = x0 + r.uniform(8, 182) + 4 * math.sin(v * 20), y0 + v * 220
            S.c.drawLine(xx, yy - 16, xx, yy, ink("#dff0ff", .35, 2.4))
            S.c.drawCircle(xx, yy, 3.4, ink("#eaf6ff", .8))
        S.c.restore()
        S.put(tin, 1, lamp=fl)
        S.put(th, 1, lamp=fl)
        Ld = Li.but(lamps=[(*q[:4], q[4] * fl) for q in LP], rim=[(4, 5, (1, .8, .5), .45 * low(t), 2)])
        br = math.sin(t * 2.1 + 8 - .5)

        def ppl(c):
            slo = seg(t, t_mol + .1, t_mol + .3) * (1 - seg(t, t_but, t_but + .6))
            owl(c, *cam(wx + .10, wy - wh / 2 - .015), .29 * k, sleep=1 - slo * .55, lid=.45, f=-1, look=(.6, .2), sq=1 + .018 * math.sin(t * 1.6), tilt=3 * math.sin(t * .8))
            draw(c, t, fn, k)
            bl = [cam(.47, F + .16), cam(.52, F + .36), cam(.62, F + .43 + .004 * br), cam(.74, F + .47 + .004 * br), cam(.86, F + .46), cam(1.0, F + .37), cam(1.12, F + .22), cam(1.12, F + .05), cam(.8, F + .04), cam(.5, F + .05)]
            bp = blob(bl)
            c.drawPath(bp, ink("#000", shader=lin(cam(.6, F + .42), cam(.9, F + .03), ["#c9604a", "#a8402f", "#6d2519"], [0, .5, 1])))
            c.save()
            c.clipPath(bp, skia.ClipOp.kIntersect, True)
            for i in range(9):
                x = .46 + i * .085
                c.drawPath(poly(cr([cam(x, F + .44), cam(x + .02, F + .24), cam(x + .05, F)], 6), False), ink("#f0d9a8", .55, 7))
                c.drawPath(poly(cr([cam(x + .035, F + .44), cam(x + .055, F + .24), cam(x + .085, F)], 6), False), ink("#4a1a14", .40, 4))
            for y in (.09, .17, .25, .33, .41):
                c.drawPath(poly(cr([cam(.44, F + y + .02), cam(.7, F + y + .025), cam(1.14, F + y - .025)], 8), False), ink("#f0d9a8", .45, 6))
            c.restore()
            c.drawPath(poly(cr(bl[:7], 8), False), ink("#e98a6e", .8, 4))
            p = fn(t)
            hx_, hy_ = p["x"] + (p["hr"][0] + p["hl"][0]) / 2 * k + 14, p["y"] - (p["hr"][1] + p["hl"][1]) / 2 * k
            ux, uy = hx_ + 18, hy_ - 6
            c.drawPath(poly(cr([(ux + 20, uy - 12), (ux + 38, uy - 8), (ux + 36, uy + 14), (ux + 19, uy + 14)], 6), False), ink("#dfe6ea", 1, 6))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(ux - 21, uy - 26, ux + 22, uy + 24), 6, 6), ink("#000", shader=lin((ux - 21, 0), (ux + 22, 0), ["#8fa0aa", "#f2f6f8", "#a9b7bf"], [0, .6, 1])))
            c.drawOval(skia.Rect.MakeLTRB(ux - 21, uy - 32, ux + 22, uy - 20), ink("#5a3420"))
            cap(c, (hx_ - 6, hy_ + 8), (hx_ + 6, hy_ + 6), .043 * k, .038 * k, COL["skin"], COL["skin2"])
            c.drawLine(lx, cam(0, F + 1.62)[1], lx, cam(0, F + 1.50)[1], ink("#3a4147", 1, 5))
            lantern_at(c, lx, cam(0, F + 1.50)[1], .36 * k, 2.2 * math.sin(t * 1.3))
            ppl.mug = (ux, uy)
        S.dyn(ppl, Ld, (cam(-.1, 0)[0], cam(0, F + 1.64)[1], cam(1.16, 0)[0], cam(0, F - .02)[1]))
        # пар
        ux, uy = getattr(ppl, "mug", (0, 0))
        P = []
        for i in range(14):
            v = (t * .42 + i / 14) % 1
            P.append((ux + 12 * math.sin(v * 6 + i) * (.4 + v), uy - 34 - 110 * v, 6 + 15 * v, 1, .93, .82, .17 * math.sin(math.pi * v)))
        S.dots(P, add=True)
        S.glow(lx, lamp[1] + 6, 430, "#ff9a40", .30 * fl, 2.0)
        S.glow(lx, lamp[1] + 6, 80, "#ffe0a0", .34 * fl, 1.6)
        S.put(ct, 1, lamp=fl, tint=(1 + .8 * fz,) * 3)
        S.put(c_front, 1.05, sway=(12, .2, 1200, 1000))
        # дождь снаружи дома
        a, b, c_, d, e, f = S.m(1)
        mk = Layer()
        mk.c.concat(skia.Matrix.MakeAll(a, b, c_, d, e, f, 0, 0, 1))
        mk.c.drawPath(rp, skia.Paint(Color=skia.ColorWHITE))
        rain_(S, t, 300, 9, 1700, (60, 150), (.14, .42), (1.6, 3.2), mask=np.ascontiguousarray(mk.a[..., 3]))

        def sp(c):
            for i, (x, ph, T_) in enumerate(spl):
                v = ((t + ph * 3) % T_) / T_
                if i < 22:
                    p = E_(x, 1.0)
                    p = (p[0], p[1] - 24)
                else:
                    p = cam(-1.3 + .7 * x, F)
                for j in range(3):
                    a_ = -2.4 + j * .85 + .3 * math.sin(i)
                    q0, q1 = 4 + 24 * v, 10 + 30 * v
                    c.drawLine(p[0] + q0 * math.cos(a_), p[1] + q0 * math.sin(a_) + 14 * v * v, p[0] + q1 * math.cos(a_), p[1] + q1 * math.sin(a_) + 14 * v * v, ink("#dff0ff", .6 * (1 - v), 2))
            for i in range(17):
                p = E_(i / 16 * 1.04 - .02, -.02)
                if p[0] < cam(xl - .07, 0)[0] or p[0] > cam(xr + .07, 0)[0]:
                    v = (t * 1.7 + i * .37) % 1
                    c.drawLine(p[0], p[1] + 420 * v * v, p[0] - 2, p[1] + 420 * v * v + 14 + 50 * v, ink("#dff0ff", .7, 3))
        S.vec(sp)
        mist(S, t, 1760, 240, "#2f6272", .5, seed=16, p=1)
        e_ = seg(t, E.d - 1.0, E.d - .05)
        S.pp["fade"] = 1 - e_
    return draw_


if __name__ == "__main__":
    main(F1)
