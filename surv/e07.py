"""Серия 7 «Шалаш за час»."""
from desert import *

F7 = mk(7, "shalash", "Шалаш за час", music=dict(key=-4, bpm=80, seed=7, form="ABAC", lead="music_box", arp="acoustic_guitar_nylon"), cover=(9, 3.4, ["ШАЛАШ", "ЗА ЧАС"], 410, dict(sub=100, size=170, cam=(0, -40, .92))))
AUT = ["#c8662b", "#e0a03a", "#a8482a", "#d9b04a", "#8a4a28", "#b5762e", "#e8c25a", "#d2822f"]
TL, HR = 2.65, .92                                       # длина жерди, пояс
ridge = lambda x: lerp(HR, .05, clamp(x / TL))
DUSKL = Light(((.90, .74, .74), (.62, .48, .56)), sun=(-.8, -.35, (1, .62, .38), .30), rim=[(-5, 3, (1, .72, .46), .7, 2)])
NIGHTL = Light(((.42, .54, .74), (.27, .34, .50)), sun=(.5, -.8, (.55, .75, 1), .24), rim=[(4, 5, (.6, .84, 1), .65, 2)])


def heap(c, P, n, s=34, seed=1, cols=AUT, base="#5a3018", lo=.52, hi=1.12, fringe=1.):
    """Куча листьев внутри контура P: тёмная подложка, листья от тени к свету, бахрома по краю."""
    r = random.Random(seed)
    A = np.array(P, np.float32)
    c.drawPath(poly(P), ink(base))
    (x0, y0), (x1, y1) = A.min(0), A.max(0)
    q = A.reshape(-1, 1, 2)
    it = []
    m = 0
    while len(it) < n and m < n * 9:
        m += 1
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        d = cv2.pointPolygonTest(q, (float(x), float(y)), True)
        if d < -s * .10:
            continue
        v = clamp((y - y0) / max(1, y1 - y0))
        b = lerp(hi, lo, v ** .8) * r.uniform(.86, 1.12) * (1.08 if d < s * .8 and v < .8 else 1)
        it.append((r.random() + b * .8, x, y, s * r.uniform(.72, 1.28), r.random() * 6.283, mul(r.choice(cols), min(1.25, b)), r.randrange(4)))
    if fringe:
        n2 = int(sum(np.linalg.norm(A[i] - A[i - 1]) for i in range(1, len(A))) / (s * .34) * fringe)
        for _ in range(n2):
            i = r.randrange(1, len(A))
            u = r.random()
            x, y = A[i - 1] * (1 - u) + A[i] * u
            v = clamp((y - y0) / max(1, y1 - y0))
            it.append((1.6 + r.random(), float(x) + r.uniform(-.2, .2) * s, float(y) + r.uniform(-.25, .2) * s, s * r.uniform(.7, 1.2), r.random() * 6.283, mul(r.choice(cols), lerp(hi, lo, v) * r.uniform(.95, 1.15)), r.randrange(4)))
    it.sort(key=lambda z: z[0])
    leaves(c, [z[1:] for z in it])


def outer(cam, th=1., n=8):
    """Контур кучи на каркасе; th — толщина слоя 0…1."""
    P = [(-.14 - .24 * th, -.02), (-.13 - .24 * th, .34 + .10 * th), (-.09 - .16 * th, HR - .06 + .34 * th), (.05, HR + .06 + .56 * th), (.50, ridge(.5) + .05 + .62 * th), (1.2, ridge(1.2) + .05 + .58 * th), (1.95, ridge(1.95) + .05 + .48 * th), (2.55, ridge(2.55) + .05 + .34 * th), (2.92 + .10 * th, .10 + .10 * th), (3.02 + .20 * th, -.02)]
    return [tuple(map(float, cam(*z))) for z in cr(P, n)]


def cavity(cam, n=6):
    P = [(-.06, -.02), (-.05, .40), (.0, HR - .10), (.30, ridge(.3) - .05), (1.2, ridge(1.2) - .05), (2.0, ridge(2.0) - .04), (2.30, .10), (2.34, -.02)]
    return [tuple(map(float, cam(*z))) for z in cr(P, n)]


def frame_(c, cam, k, ribs=1., net=1., far=False):
    """Каркас: рогатина, жердь, рёбра, решётка веток."""
    B = dict(base="#7a5234", lo="#3c2617", hi="#b98a5c")
    r = random.Random(3)
    xs = [.16 + i * .235 for i in range(10)]
    for i, x in enumerate(xs):
        if (i + 1) / len(xs) > ribs + 1e-6:
            break
        a, b = cam(x - .02, ridge(x) + .07), cam(x + .05 + r.uniform(-.03, .03), -.10 if not far else .05)
        limb(c, [a, ((a[0] + b[0]) / 2 + r.uniform(-5, 5), (a[1] + b[1]) / 2), b], [.024 * k, .026 * k, .022 * k], 40 + i, **(B if not far else dict(base="#5a3b26", lo="#2a1a10", hi="#7d5a3c")), crack=.5)
    if net > 0 and not far:
        for j in range(4):
            y = .18 + .20 * j
            xe = TL * (1 - (y + .02) / HR)
            n = max(3, int(xe * 6))
            Q = cr([cam(-.06 + (xe * net + .06) * i / n, y + .022 * (-1) ** i) for i in range(n + 1)], 5)
            c.drawPath(poly(Q, False), ink("#4a2f1c", 1, .020 * k))
            c.drawPath(poly(Q - [0, 2], False), ink("#a87b4e", 1, .010 * k))


def pole_(c, cam, k):
    """Рогатина и длинная жердь."""
    B = dict(base="#855a38", lo="#40291a", hi="#c79a68")
    limb(c, [cam(-.02, -.12), cam(.0, .45), cam(.01, HR - .10)], [.050 * k, .046 * k, .040 * k], 21, **B)
    limb(c, [cam(.01, HR - .14), cam(-.07, HR + .02), cam(-.11, HR + .14)], [.034 * k, .028 * k, .018 * k], 22, **B)
    limb(c, [cam(.01, HR - .14), cam(.08, HR - .02), cam(.12, HR + .12)], [.034 * k, .028 * k, .018 * k], 23, **B)
    limb(c, [cam(-.28, ridge(0) + .10), cam(.6, ridge(.6)), cam(1.6, ridge(1.6) - .01), cam(TL + .14, -.02)], [.044 * k, .042 * k, .036 * k, .028 * k], 24, base="#9a6a42", lo="#4d3220", hi="#d8ab78")


def leaffall(S, t, n=26, seed=3, wind=60, v=(70, 170), box=(-60, -60, W + 60, 1500), s=(18, 34), p=1., a=1., cols=AUT):
    r = random.Random(seed)
    it = []
    x0, y0, x1, y1 = box
    for _ in range(n):
        vy = r.uniform(*v)
        y = y0 + (r.uniform(0, y1 - y0) + vy * t) % (y1 - y0)
        ph = r.uniform(0, 6.3)
        w = r.uniform(.8, 1.7)
        x = x0 + (r.uniform(0, x1 - x0) + wind * t * (vy / 120) + 46 * math.sin(t * w + ph)) % (x1 - x0)
        it.append((x, y, r.uniform(*s), ph + 1.3 * math.sin(t * w * 1.3 + ph) + t * r.uniform(-.8, .8), r.choice(cols), r.randrange(4)))
    S.dyn(lambda c: leaves(c, it), Light(((1, 1, 1), (1, 1, 1))).mul(a) if a < 1 else Light(((1, 1, 1), (1, 1, 1))), (0, max(0, y0), W, min(H, y1)), p) if False else S.vec(lambda c: leaves(c, [(*q[:4], mul(q[4], a), q[5]) for q in it]), p)


def burst(S, t, t0, x0, y0, x1, y1, n=40, seed=1, sp=(260, 90), T=.62, h=150, k=1.):
    """Охапка летит дугой и рассыпается."""
    v = (t - t0) / T
    if not -.0 <= v < 2.2:
        return
    r = random.Random(seed)
    it = []
    for _ in range(n):
        d = r.uniform(0, .18)
        w = clamp(v - d)
        q = seg(w, .55, 1.0)
        x = lerp(x0, x1, w) + r.gauss(0, 30) * (1 - q) + r.uniform(-1, 1) * sp[0] * q
        y = lerp(y0, y1, w) - h * 4 * w * (1 - w) + r.gauss(0, 24) * (1 - q) + r.uniform(-1, .4) * sp[1] * q + 40 * max(0, v - 1 - d)
        a = 1 - seg(v, 1.25 + d, 1.6 + d * 2)
        if a > 0:
            it.append((x, y, r.uniform(20, 36) * k * (.4 + .6 * a), r.random() * 6 + v * r.uniform(-5, 5), r.choice(AUT), r.randrange(4)))
    S.vec(lambda c: leaves(c, it))


def armful(c, x, y, s, seed=2):
    r = random.Random(seed)
    leaves(c, [(x + r.gauss(0, .30) * s, y + r.gauss(0, .22) * s, s * r.uniform(.22, .34), r.random() * 6.28, mul(r.choice(AUT), r.uniform(.75, 1.1)), r.randrange(4)) for _ in range(46)])


# ---------- 1. Согреешься листьями ----------
def ic_tent(c, w, h):
    c.drawPath(poly([(w * .5, h * .20), (w * .90, h * .76), (w * .10, h * .76)]), ink("#ef8a4a"))
    c.drawPath(poly([(w * .5, h * .20), (w * .90, h * .76), (w * .58, h * .76)]), ink("#c4622c"))
    c.drawPath(poly([(w * .5, h * .34), (w * .62, h * .76), (w * .40, h * .76)]), ink("#5a2a18"))


def ic_bag(c, w, h):
    c.save()
    c.translate(w * .5, h * .5)
    c.rotate(-24)
    c.drawPath(blob([(-.36 * w, -.10 * h), (-.20 * w, -.19 * h), (.22 * w, -.14 * h), (.38 * w, -.06 * h), (.38 * w, .08 * h), (.22 * w, .15 * h), (-.20 * w, .20 * h), (-.36 * w, .12 * h)]), ink("#5fa8c8"))
    c.drawPath(blob([(-.32 * w, -.05 * h), (-.18 * w, -.10 * h), (-.12 * w, .0), (-.18 * w, .11 * h), (-.32 * w, .07 * h)]), ink("#f3e2b4"))
    for i in range(4):
        x = (-.02 + i * .095) * w
        c.drawPath(poly(cr([(x, -.165 * h + i * 5), (x + 8, 0), (x, .17 * h - i * 5)], 5), False), ink("#3a7a98", 1, 5))
    c.restore()


def ic_match(c, w, h):
    c.save()
    c.translate(w * .5, h * .5)
    c.rotate(-10)
    c.drawRect(skia.Rect.MakeLTRB(-.30 * w, -.04 * h, .30 * w, .26 * h), ink("#d8503a"))
    c.drawRect(skia.Rect.MakeLTRB(-.30 * w, .17 * h, .30 * w, .26 * h), ink("#6b3a28"))
    c.drawRect(skia.Rect.MakeLTRB(-.27 * w, -.12 * h, .27 * w, -.03 * h), ink("#f0dcb0"))
    for i in range(5):
        x = (-.20 + i * .10) * w
        c.drawLine(x, -.04 * h, x + (i - 2) * 7, -.26 * h, ink("#e8c890", 1, 8))
        c.drawCircle(x + (i - 2) * 7, -.27 * h, 9, ink("#b8322a"))
    c.restore()


@F7.shot(pre=.5, post=1.4, y=1660, hot=("час", "листьями"), grade=dict(vig=.36, sat=1.10, bloom=.5))
def hook(E):
    G, k, X = 1370, 330, 540
    w = Woods(SUNSET, G - 20, 141, k=.95, mist_=.6)
    md = Meadow(G, "autumn", DUSKL, 5, leaves_=260)
    fr = front_leaves(False, top=True, ferns=False, cols=["#3a1f22", "#5a2e24", "#8a4a2a", "#b8682e"])
    t_n1, t_n2, t_n3, t_s, t_l = E.w("палатки"), E.w("спальника"), E.w("спичек"), E.w("согреешься"), E.w("листьями")
    f = md.f
    y0 = f(X) + 44
    hp = lambda q, s, n, sd: bake(lambda c: heap(c, [tuple(z) for z in cr([(X - 430 * q, y0 + 6), (X - 330 * q, y0 - 60 * s), (X - 180 * q, y0 - 205 * s), (X - 20, y0 - 262 * s), (X + 160 * q, y0 - 214 * s), (X + 320 * q, y0 - 70 * s), (X + 430 * q, y0 + 6), (X, y0 + 12)], 7, close=True)], n, 36, sd), DUSKL)
    hb, hf = hp(1.0, 1.12, 900, 5), hp(1.06, .92, 1300, 7)
    tb = t_l + .02

    def fn(t):
        s = math.sin(t * 2.2)
        a = pose("calm", hr=(.20, .64), hl=(-.14, .62), tilt=2)
        sh = pose("cold", hr=(.44, .92), hl=(-.42, .92), chest=(0, 1.02), head=(.02, 1.24), tilt=-6)
        up = pose("wow", hr=(.22, .70), hl=(-.18, .70), tilt=16, ly=1, eye=1.2, op=.5)
        g = pose("smile", hr=(.24, .78), hl=(-.20, .78), tilt=2)
        p = keys(t, (.5, a), (t_n1 - .25, a), (t_n1 + .05, sh), (t_s - .25, sh), (t_s + .1, up), (tb - .05, up), (tb + .35, g), (99, g))
        return alive(dict(p, x=X, y=y0 - 10, pack=False), t, 3)
    E.sfx("amb_birds", 0, -17, dur=t_s, fade=(.4, .8))
    E.sfx("amb_windtrees", 0, -14, dur=E.d + 1, fade=(.4, .6))
    for x in (t_n1, t_n2, t_n3):
        E.sfx("pop", x - .16, -15)
        E.sfx("nail_ping", x + .16, -20, rate=.7)
    E.sfx("whoosh_leaf", t_s - .1, -9)
    E.sfx("leaves_rustle", tb - .05, -2)
    E.sfx("thump", tb + .05, -12)
    E.sfx("owl_hoot", tb + .75, -13)
    ttl = title_over("шалаш за час", y=290)

    def over(c, t):
        ttl(c, t)
        for i, (x, ic) in enumerate(((60, ic_tent), (390, ic_bag), (720, ic_match))):
            t0 = (t_n1, t_n2, t_n3)[i] - .18
            card(c, x, 470, 300, 290, t, t0, t_s + .05, lambda c, ic=ic: ic(c, 300, 290))
            if t < t_s - .1:
                cross(c, x + 150, 615, 104, t, t0 + .30, w=20)
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (0, -20, 1.0, 0), (0, 40, 1.09, 0), seed=4))
        w.back(S, t)
        S.glow(300, 900, 900, "#ffb060", .55, 1.7, .15)
        S.glow(300, 940, 120, "#fff0c0", .9, 1.2, .15)
        md.back(S, t)
        u = seg(t, tb - .02, tb + .18, eo) * (1 + .10 * math.exp(-max(0, t - tb - .1) * 7) * math.sin(max(0, t - tb - .1) * 26))
        if u > 0:
            S.put(hb, 1, scy=u, piv=(X, y0 + 30))
        contact(S, X, y0 - 6, 80, .3 * (1 - min(1, u)))
        man(S, t, fn, k, DUSKL, "forest", sh=0, wind=.5)
        ow = lambda c: owl(c, X + 235, y0 - 16 - 190 * min(1.1, u) + 6 * math.sin(t * 2), 158, look=(-.5, .2), lid=max(.3, owl_blink(t)), wear=leaf_hat, tilt=6 * math.sin(t * 1.4), wing=.3 * pulse(t, tb, tb + .1, tb + .5, tb + .8)) if t > tb else owl(c, X + 235, y0 + 6, 158, look=(-.6, .6), lid=max(.3, owl_blink(t)), wing=.45 * pulse(t, t_n1 - .2, t_n1, t_s - .2, t_s))
        S.dyn(ow, DUSKL, (X + 80, y0 - 480, X + 400, y0 + 30))
        if u > 0:
            S.put(hf, 1, scy=u, piv=(X, y0 + 30))
            S.dyn(lambda c: leaves(c, [(X + 6 + 3 * math.sin(t), y0 - 1.49 * k + 12, 60, .5, "#e0a03a", 0)]), DUSKL, (X - 60, y0 - 1.7 * k, X + 80, y0 - 1.3 * k))
        md.front(S, t)
        g = seg(t, t_s - .3, t_s + .3)
        if g > 0:                                      # порыв
            leaffall(S, t, int(150 * g), 8, 520, (240, 520), (-60, 200, W + 60, 1500), (22, 44))
            r = random.Random(4)
            D = []
            for i in range(90):                         # обвал сверху
                t0 = tb - .55 + r.uniform(0, .5)
                v = (t - t0) / .55
                if 0 < v < 1.1:
                    D.append((X + r.gauss(0, 170), lerp(-80, y0 - 160 + r.uniform(-40, 120), v * v), r.uniform(26, 50), r.random() * 6 + v * 6, r.choice(AUT), r.randrange(4)))
            S.vec(lambda c: leaves(c, D))
        leaffall(S, t, 18, 3, 40)
        front_draw(S, fr, t)
        motes(S, t, 30, 3, (1, .8, .5), a=.5)
    return draw_


def leaf_hat(c, T, s, z):
    """Лист на голове у совы."""
    if z == 1:
        x, y = T(.02, 1.0)
        leaves(c, [(x, y, .52 * s, 1.2, "#e0a03a", 0), (x + .10 * s, y + .02 * s, .36 * s, 2.4, "#c8662b", 1)])


# ---------- 2. Печка — это ты ----------
@F7.shot(pre=.5, post=1.2, tr=.7, how="autumn", y=1660, hot=("тесным", "печка", "сам"), grade=dict(vig=.42, sat=1.10, bloom=.5))
def rule(E):
    G, k, X = 1410, 380, 540
    w = Woods(DUSK, G - 20, 150, k=1.0, mist_=.7)
    L = Light(((.62, .62, .82), (.42, .40, .58)), rim=[(4, 4, (.7, .85, 1), .6, 2)])
    md = Meadow(G, "dusk", L, 6, leaves_=200)
    t_t, t_p, t_ty, t_s = E.w("тесным"), E.w("печка"), E.w("ты"), E.w("сам")
    HW, HH = 660, 1010                                     # большой шалаш, px
    B0 = (X, G + 30)

    def out(c):
        P = [(X - HW, G + 40), (X - HW * .62, G - HH * .42), (X - HW * .10, G - HH * .99), (X, G - HH * 1.04), (X + HW * .10, G - HH * .99), (X + HW * .62, G - HH * .42), (X + HW, G + 40)]
        P = [tuple(z) for z in cr(P, 8)]
        heap(c, P, 3600, 46, 5)

    def inn(c):
        q = .78
        P = [(X - HW * q, G + 30), (X - HW * .47, G - HH * .40), (X - 14, G - HH * .87), (X + 14, G - HH * .87), (X + HW * .47, G - HH * .40), (X + HW * q, G + 30)]
        c.drawPath(poly(P), ink("#000", shader=lin((X, G - HH * .85), (X, G), ["#2a1a18", "#4a2c1e"])))
        c.save()
        c.clipPath(poly(P), skia.ClipOp.kIntersect, True)
        r = random.Random(4)
        leaves(c, [(r.uniform(X - HW, X + HW), r.uniform(G - HH, G + 20), r.uniform(34, 58), r.random() * 6, mul(r.choice(AUT), r.uniform(.28, .44)), r.randrange(4)) for _ in range(1500)])
        for s in (-1, 1):
            for i in range(9):
                a, b = (X + s * 6, G - HH * (.86 - .09 * i)), (X + s * HW * (.09 + .085 * i), G - HH * (.78 - .115 * i))
        for i in range(1, 7):
            y = G - HH * .87 * i / 7.2
            hw = HW * q * (1 - i / 7.2) * .96
            c.drawPath(poly(cr([(X - hw, y), (X, y + 14), (X + hw, y)], 6), False), ink("#6b4630", .9, 13))
            c.drawPath(poly(cr([(X - hw, y - 4), (X, y + 10), (X + hw, y - 4)], 6), False), ink("#a87b52", .5, 4))
        c.restore()
        for s in (-1, 1):
            limb(c, [(X - s * 30, G - HH * .93), (X + s * HW * .40, G - HH * .42), (X + s * HW * (q + .02), G + 30)], [15, 17, 16], 60 + s, base="#855a38", lo="#40291a", hi="#c79a68")
    o_ = bake(out, L)
    i_ = bake(inn, L.mul(1.1), lamps=[(X, G - 170, 520, (1, .60, .30), 1.0)])
    sq = lambda t: 1 - .555 * back(seg(t, t_t - .12, t_t + .30, lambda x: x), 1.3)

    def fn(t):
        s = .006 * math.sin(t * 48)
        q = dict(hip=(0, .13), kl=1, kr=1)
        a = pose("cold", chest=(-.03 + s, .535), head=(.02 + s, .755), hr=(.24, .30), hl=(.16, .34), fl=(.20, .0), fr=(.25, .01), tilt=-6, **q)
        b = pose("wow", chest=(-.03, .545), head=(.0, .775), hr=(.24, .34), hl=(.14, .36), fl=(.18, .0), fr=(.23, .01), tilt=6, ly=.8, **q)
        c_ = pose("smile", chest=(-.05, .54), head=(-.02, .765), hr=(.22, .44), hl=(-.20, .20), fl=(.19, .0), fr=(.24, .01), tilt=2, ly=-.6, **q)
        d_ = pose("grin", chest=(-.05, .54), head=(-.02, .765), hr=(.22, .44), hl=(-.20, .20), fl=(.19, .0), fr=(.24, .01), tilt=6, **q)
        p = keys(t, (t_t - .1, a), (t_t + .12, b), (t_p - .1, b), (t_p + .3, c_), (t_s, c_), (t_s + .25, d_), (99, d_))
        return alive(dict(p, x=X - 10, y=G + 8, pack=False), t, 4)
    E.sfx("amb_windtrees", 0, -14, dur=E.d + 1, fade=(.5, .7))
    E.sfx("whoosh_l", t_t - .15, -10)
    E.sfx("leaves_rustle", t_t + .05, -5)
    E.sfx("door_creak", t_p + .05, -16, rate=1.5, dur=.5)
    E.sfx("amb_fire", t_p + .25, -9, dur=E.d - t_p + 1, fade=(.3, .7))
    E.sfx("match", t_p + .2, -13)
    E.sfx("pop", t_ty, -15)

    def over(c, t):
        a = pulse(t, .5, .7, t_t - .15, t_t + .05)
        plate(c, 640, 760, "+4°", "холодно", a, "#a9d8ff") if a > 0 else None
        a = seg(t, t_ty - .05, t_ty + .15)
        if a > 0:
            v = spring(t - t_ty + .05, 2.4, .6)
            c.save()
            c.translate(830, 760)
            c.scale(v, v)
            plate(c, -112, 0, "36,6°", "это ты", a, HOT)
            c.restore()
    E.over = over

    def draw_(S, t):
        sc = sq(t)
        S.begin(t, cam_move(t, E.d, (0, -10, 1.0, 0), (0, -30, 1.10, 0), seed=7))
        w.back(S, t)
        md.back(S, t)
        S.put(o_, 1, sc=sc, piv=B0)
        ht = seg(t, t_t + .1, t_p + .6)
        fl = flick(t, k=.08)
        S.put(i_, 1, sc=sc, piv=B0, lamp=ht * fl)
        cold = 1 - seg(t, t_t - .1, t_t + .2)
        if cold > 0:                                   # холодный воздух гуляет
            def cw(c):
                for i in range(7):
                    r = random.Random(i)
                    v = (t * .30 + r.random()) % 1
                    y = G - 120 - i * 92
                    hw = 430 * (1 - (G - y) / 1000)
                    Q = [(X + (-1 + 2 * s) * hw, y + 16 * math.sin(s * 7 + t * 2 + i)) for s in np.linspace(clamp(v - .14), clamp(v + .14), 9)]
                    c.drawPath(poly(cr(Q, 3), False), ink("#a9d8ff", .55 * cold * math.sin(math.pi * v), 7))
            S.vec(cw)
        S.glow(X, G - 190, lerp(150, 330, ht), "#ff9a4a", lerp(.12, .50, ht) * fl, 1.8)
        Lh = Light(tuple(tuple(lerp(a, b, ht) for a, b in zip(p, q)) for p, q in zip(L.amb, ((.98, .76, .62), (.72, .50, .44)))), rim=L.rim)
        man(S, t, fn, k, Lh, "forest", sh=.3)
        # дверца печки на животе
        u = seg(t, t_p - .02, t_p + .30, lambda x: back(x, 1.4))
        if u > 0:
            p = {**P0, **fn(t)}
            x, y = p["x"] + (p["chest"][0] + .035) * k, p["y"] - (p["chest"][1] - .17) * k
            s = .115 * k

            def door(c):
                c.save()
                c.translate(x, y)
                c.scale(u, u)
                R_ = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-s, -s * .92, s, s * .92), 9, 9)
                c.drawRRect(R_, ink("#23282d"))
                c.save()
                c.clipRRect(R_, skia.ClipOp.kIntersect, True)
                c.drawRect(skia.Rect.MakeLTRB(-s * .84, -s * .76, s * .84, s * .78), ink("#3a1408"))
                flame(c, t, -s * .30, s * .84, s * 1.35, 1)
                flame(c, t, s * .32, s * .84, s * 1.15, 4)
                flame(c, t, 0, s * .86, s * 1.5, 7)
                c.restore()
                c.drawRRect(R_, ink("#565f66", 1, 6))
                d = lerp(0, 1, seg(t, t_p + .05, t_p + .35, eo))      # распахнутая створка
                c.drawPath(poly([(s, -s * .92), (s + s * 1.0 * d + 2, -s * 1.12), (s + s * 1.0 * d + 2, s * 1.12), (s, s * .92)]), ink("#3a4147"))
                c.drawPath(poly([(s, -s * .92), (s + s * 1.0 * d + 2, -s * 1.12), (s + s * 1.0 * d + 2, s * 1.12), (s, s * .92)]), ink("#7d878f", 1, 4))
                c.restore()
            S.vec(door)
            S.glow(x, y, 210, "#ffa040", .42 * u * fl, 1.7)
        S.dyn(lambda c: owl(c, X + lerp(300, 118, seg(t, t_t - .1, t_t + .25)), G + 14, 150, look=(-1, .1 if t > t_p else .4), lid=max(.3, owl_blink(t)), wing=.35 * pulse(t, t_p + .3, t_p + .5, t_s + .4, t_s + .8), wear=leaf_hat), Lh, (X + 20, G - 180, X + 420, G + 30))
        md.front(S, t)
        leaffall(S, t, 14, 5, 40, a=.7)
    return draw_


# ---------- 3. Чертёж ----------
PL = dict(k=286, ox=208, oy=1270)


@F7.shot(pre=.75, post=.65, tr=.7, how="paper", y=1538, grade=dict(vig=.5, sat=1.05, bloom=.25, bth=.75), hot=("пояса", "земле", "тебя"))
def blueprint(E):
    cam = Cam(0, 0, PL["k"], ox=PL["ox"], oy=PL["oy"])
    k = cam.k
    t_d, t_o, t_p, t_v, t_z, t_vn, t_t = E.w("длинная"), E.w("один"), E.w("пояса"), E.w("второй"), E.w("земле"), E.w("внутри"), E.w("тебя")

    def lines(c):
        L_(c, [cam(-.5, 0), cam(.8, .012), cam(1.9, -.008), cam(2.95, 0)], 3.6)
        L_(c, [cam(-.03, -.10), cam(-.02, HR - .14), cam(-.12, HR + .10)], 3.4)
        L_(c, [cam(.05, -.10), cam(.04, HR - .14), cam(.13, HR + .08)], 3.4)
        L_(c, [cam(-.24, ridge(0) + .15), cam(TL + .10, .03)], 4)
        L_(c, [cam(-.26, ridge(0) + .07), cam(TL - .10, 0)], 4)
        P = outer(cam, 1.)
        L_(c, P[::4] + [P[-1]], 2.4, .8, dash=(13, 9))
        for i in range(8):
            x = .25 + i * .28
            L_(c, [cam(x, ridge(x)), cam(x + .05, 0)], 1.8, .6)
        q = Cam(0, 0, 150, ox=770, oy=690)               # вид с торца
        L_(c, [q(-1.3, 0), q(1.3, 0)], 3)
        L_(c, [q(-.62, 0), q(0, HR), q(.62, 0)], 3.6)
        L_(c, [tuple(z) for z in cr([q(-1.05, 0), q(-.62, .86), q(0, 1.48), q(.62, .86), q(1.05, 0)], 8)], 2.4, .8, dash=(11, 8))
        text(c, "с торца", 770, 745, font(BB, 34), INK, .85)

    def dims(c, t):
        a = seg(t, t_d - .1, t_d + .5)
        if 0 < a:
            h = pulse(t, t_d - .1, t_d + .2, t_o, t_o + .4)
            if h > 0:
                c.drawPath(poly([cam(-.25, ridge(0) + .11), cam(lerp(-.25, TL, a), lerp(ridge(0) + .11, .015, a))], False), ink(HOT, h, 11))
        dim_t(c, cam(0, 0), cam(TL, 0), "2,5 м", seg(t, t_d + .2, t_d + .9, lambda x: x), off=66, size=46, ta=(0, 52))
        u = seg(t, t_o - .1, t_o + .4)
        if u > 0:
            stick(c, *cam(-.40, 0), k, 1.62, u=u, arm=[(.12, 1.05), (.30, .98)])
        v = seg(t, t_p - .15, t_p + .2)
        if v > 0:
            c.drawPath(poly([cam(-.52, HR + .03), cam(.30, HR + .03)], False), ink(HOT, v, 4, dash=(13, 8)))
            tag(c, "по пояс", *cam(.66, HR + .30), t, t_p - .1, size=46, col=HOT)
        v = seg(t, t_z - .1, t_z + .2)
        if v > 0:
            x, y = cam(TL, .02)
            c.drawCircle(x, y, 44 * lerp(1.6, 1, v), ink(HOT, v, 6))
        v = seg(t, t_vn - .05, t_vn + .5)
        if v > 0:
            stick(c, *cam(1.98, .10), k, 1.50, u=v, rot=-90)
            q = Cam(0, 0, 150, ox=770, oy=690)
            c.drawPath(blob([q(-.30, .10), q(-.26, .34), q(0, .44), q(.26, .34), q(.30, .10), q(0, .04)]), ink(HOT, .30 * v))
            c.drawPath(blob([q(-.30, .10), q(-.26, .34), q(0, .44), q(.26, .34), q(.30, .10), q(0, .04)]), ink(HOT, v, 4))
            c.drawCircle(*q(0, .25), 15, ink(HOT, v, 4))
    sf = blueprint_scene(E, lines, dims, "ШАЛАШ", view="вид сбоку", b=3.3)
    E.sfx("pop", t_p - .1, -16)
    E.sfx("pop", t_z - .1, -16, rate=.9)
    E.sfx("pop", t_vn, -17, rate=1.1)
    return sf


# ---------- 4. Макет ----------
def hut3():
    M = Maket()
    q = random.Random(5)
    g = M.part("ground")
    g.surf(lambda u, v: (lerp(-.95, 3.25, u), lerp(-1.5, 1.5, v), .03 * math.sin(u * 9) * math.sin(v * 7) - .14 * (abs(2 * u - 1) ** 8 + abs(2 * v - 1) ** 8)), 26, 18, "soil", "#b98046")
    p = M.part("ridge")
    p.log((0, 0, -.12), (0, 0, HR - .06), .055, .05, n=12, col="#8f6440")
    p.log((0, 0, HR - .10), (-.03, -.12, HR + .15), .034, .022, n=8, col="#8f6440")
    p.log((0, 0, HR - .10), (-.03, .12, HR + .15), .034, .022, n=8, col="#8f6440")
    p.log((-.32, 0, HR + .16), (TL + .12, 0, .02), .046, .032, n=12, col="#b98a5a")
    xs = [.14 + i * .27 for i in range(9)]
    for i, x in enumerate(xs):
        r = M.part(f"rib{i}")
        z = ridge(x) + .06
        w = .16 + .56 * (z / HR)
        for s in (-1, 1):
            r.log((x + q.uniform(-.02, .02), s * w, -.05), (x, s * .03, z + .05), .024, .022, n=8, col=q.choice(["#9a6d45", "#8a5f3c", "#a87a50"]))
    n = M.part("net")
    for s in (-1, 1):
        for j in range(4):
            a = .16 + .22 * j
            P = []
            for i in range(9):
                x = -.02 + 2.35 * (1 - a * .82) * i / 8
                z = ridge(x) + .06
                w = .16 + .56 * (z / HR)
                P.append((x, s * lerp(w, .03, a) + s * .03 * (1 if i % 2 else -1) * .6 + s * .02, z * a + .02))
            for i in range(8):
                n.log(P[i], P[i + 1], .013, .013, n=5, col="#6b4a2e", wire=False) if False else n.log(P[i], P[i + 1], .013, .013, n=5, col="#7d5838")
        for i in range(16):
            x = .10 + i * .14
            z = ridge(x) + .06
            w = .16 + .56 * (z / HR)
            a0, a1 = q.uniform(.05, .3), q.uniform(.6, .95)
            n.log((x + q.uniform(-.1, .1), s * lerp(w, .03, a0) + s * .035, z * a0), (x + q.uniform(-.12, .12), s * lerp(w, .03, a1) + s * .035, z * a1), .010, .008, n=5, col="#6b4a2e")
    lv = M.part("lv")
    for _ in range(520):
        x, s, a = q.uniform(-.05, 2.35), q.choice((-1, 1)), q.uniform(.02, 1.0)
        z = ridge(x) + .06
        w = .16 + .56 * (z / HR)
        c_ = np.array([x, s * lerp(w, .03, a) + s * .055, z * a + .05])
        t1 = np.array([math.cos(b := q.uniform(0, 6.28)), 0, 0]) * .075
        up = np.array([0, -s * (w - .03), z])
        up /= np.linalg.norm(up)
        e1, e2 = np.array([1., 0, 0]), up
        u_, v_ = (math.cos(b) * e1 + math.sin(b) * e2) * .085, (-math.sin(b) * e1 + math.cos(b) * e2) * .055
        nn = np.array([0, s * z, w])
        nn /= np.linalg.norm(nn)
        Q = [c_ - u_ - v_ * .2, c_ - v_, c_ + u_, c_ + v_]
        lv.quad(Q if s < 0 else Q[::-1], None, q.choice(AUT), n=nn + np.array([q.uniform(-.3, .3), 0, 0]), two=True)
    M.seal()
    for p in M.P.values():                             # центр вращения — середина шалаша
        p.V[..., 0] -= 1.2
        if len(p.E):
            p.E = [((a[0] - 1.2, *a[1:]), (b[0] - 1.2, *b[1:])) for a, b in p.E]
    return M


@F7.shot(pre=1.0, post=1.8, tr=0, how="cut", y=1562, hot=("ребра", "рыбы", "ветки"), grade=dict(vig=.5, sat=1.05, bloom=.4, bth=.72))
def model(E):
    M = hut3() if not eng.DRY else None
    bp = F7.build(2)
    t_b, t_r, t_f, t_s, t_v, t_p = E.w("бокам"), E.w("ребра"), E.w("рыбы"), E.w("сверху"), E.w("ветки"), E.w("проваливались")
    N = [("ridge", "Жердь", "2,5 м", .7), ("rib0", "Рёбра", "палки по бокам", .8), ("net", "Ветки", "держат листья", .9)]
    J = [.80, t_b - .02, t_v - .05]
    pops = [.48, t_b - .30, t_v - .40]
    for i in range(1, 9):
        E.sfx("wood_clack", t_b + .10 + i * .13, -12, rate=1 + .05 * i, pan=.06 * i)
    E.sfx("leaves_rustle", t_p - .2, -5)

    def fish_(c, w, h):
        x0, x1, y = 60, w - 60, h * .52
        c.drawPath(poly(cr([(x0 + 70, y), (w * .55, y - 6), (x1 - 40, y)], 6), False), ink(INK, 1, 8))
        c.drawPath(blob([(x0 + 84, y - 52), (x0 + 10, y - 26), (x0 - 14, y + 4), (x0 + 14, y + 32), (x0 + 84, y + 50), (x0 + 96, y)]), ink(INK))
        c.drawCircle(x0 + 34, y - 10, 10, ink("#123a6e"))
        for i in range(7):
            X = x0 + 122 + i * 32
            hh = 62 * (1 - i / 8.5)
            for s in (-1, 1):
                c.drawPath(poly(cr([(X, y - 2), (X + 14, y + s * hh * .6), (X + 34, y + s * hh)], 5), False), ink(INK, 1, 6))
        c.drawPath(poly([(x1 - 44, y), (x1 + 14, y - 46), (x1 - 4, y), (x1 + 14, y + 46)]), ink(INK))

    def over(c, t):
        card(c, 600, 300, 420, 230, t, t_f - .25, t_v + .1, lambda c: fish_(c, 420, 230))
    E.over = over
    ms = model_scene(E, M, N, bp, dict(PL, ox=PL["ox"] + 1.2 * PL["k"]), pops, J, zx=(.42, .40), k0=146, k1=224, yaw=(-34, -10, -70), pit=(24, -6), floor=None, base=("ground",), snd=["wood_thud", "wood_clack", "leaves_rustle"], y0=1010, y1=980, gap=112, late=t_v + .75, x0=726, x1=540, wire=False)

    def draw_(S, t):
        if M is not None:
            for i in range(1, 9):
                p = M.P[f"rib{i}"]
                t0 = t_b + i * .13 - .10
                a = spring(t - t0, 2.6, .55) if t > t0 else 0
                p.al, p.off = clamp((t - t0) / .08) if t > t0 else 0, np.array([0, 0, .55 * (1 - a)])
            u = seg(t, t_p - .35, t_p + .15, ei)
            M.P["lv"].al, M.P["lv"].off = clamp(u * 4), np.array([0, 0, .9 * (1 - u)])
        ms(S, t)
    return draw_


# ---------- 5. Мало. Ещё ----------
@F7.shot(pre=.5, post=1.2, tr=.7, how="autumn", y=1660, hot=("мало", "еще", "руку"), grade=dict(vig=.38, sat=1.12, bloom=.42))
def pile(E):
    G, k = 1330, 292
    cam = Cam(0, 0, k, ox=318, oy=G + 40)
    w = Woods(DUSK, G - 20, 160, k=1.0, mist_=.6)
    md = Meadow(G, "autumn", DUSKL, 9, leaves_=320)
    fb = bake(lambda c: frame_(c, cam, k, far=True), DUSKL.mul(.7))
    ff = bake(lambda c: (pole_(c, cam, k), frame_(c, cam, k)), DUSKL)
    TH = [.12, .38, .66, 1.0]
    hs = [bake(lambda c, i=i, th=th: heap(c, outer(cam, th), int(900 + 1500 * th), 34, 20 + i), DUSKL) for i, th in enumerate(TH)]
    t_l, t_m, t_e, t_n, t_e2, t_s, t_v, t_r = E.w("листья"), E.w("мало"), E.w("еще"), E.w("нет"), E.w("еще", 1), E.w("слой"), E.w("вытянутую"), E.w("руку")
    D = [t_l + .15, t_e - .20, t_e2 - .15, t_s - .10]       # броски
    HIT = [x + .55 for x in D]
    X = 128

    def fn(t):
        c0 = pose("focus", hip=(.02, .52), chest=(.10, .86), head=(.18, 1.04), hr=(.34, .34), hl=(.26, .32), tilt=-14, ly=-1)
        c1 = pose("smile", hr=(.24, .92), hl=(.14, .88), chest=(-.02, 1.02), head=(-.02, 1.24), tilt=4)
        c2 = pose("grin", hr=(.36, 1.46), hl=(.22, 1.44), chest=(.04, 1.05), head=(.06, 1.28), tilt=8, ly=.6)
        wt = pose("wow", hr=(.18, .66), hl=(-.10, .64), tilt=2, lx=1, ly=.3)
        ar = pose("focus", hip=(.05, .60), chest=(.12, 1.01), head=(.10, 1.225), hr=(.74, 1.00), hl=(-.10, .70), tilt=2, lx=1, fr=(.14, 0))
        K = [(0, c1)]
        for i, x in enumerate(D):
            K += [(x - .10, c1), (x + .06, c2, eo), (x + .30, wt if i < 3 else c1)]
            if i < 3:
                n = D[i + 1]
                K += [(n - .62, wt), (n - .42, c0), (n - .32, c0)]
        K += [(t_v - .25, wt), (t_v + .15, ar, back), (99, ar)]
        x = X + 6 * seg(t, t_v - .3, t_v + .1)
        return alive(dict(keys(t, *K), x=x, y=G + 46, pack=False), t, 5)

    def st(t):
        """Текущий слой и его подскок."""
        i = sum(1 for x in HIT if t > x) - 1
        return i, (spring(t - HIT[i], 2.6, .5) if i >= 0 else 0)
    th = lambda t: (0 if st(t)[0] < 0 else lerp(TH[st(t)[0] - 1] if st(t)[0] else 0, TH[st(t)[0]], min(1.1, st(t)[1])))
    ox = 1.55
    otop = lambda h: ridge(ox) + .05 + .54 * h
    E.sfx("amb_windtrees", 0, -14, dur=E.d + 1, fade=(.5, .7))
    for i, x in enumerate(D):
        E.sfx("whoosh_leaf", x, -9, pan=-.4)
        E.sfx("leaves_rustle", x + .5, -3 + (2 if i == 3 else 0), rate=.9 + .06 * i, pan=.1)
        if i:
            E.sfx("step_leaves", x - .45, -10, pan=-.6)
    for x in (t_m, t_n):
        E.sfx("owl_hoot", x + .15, -13, pan=.3, rate=.9 if x == t_n else 1)
    E.sfx("leaves_rustle", t_v + .05, -7, pan=-.2)

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (-6, -10, 1.0, 0), (0, 30, 1.05, 0), seed=5))
        w.back(S, t)
        S.glow(180, 900, 800, "#ff9a5a", .35, 1.7, .15)
        md.back(S, t)
        S.put(fb, 1)
        S.put(ff, 1)
        i, u = st(t)
        if i > 0:
            S.put(hs[i - 1], 1)
        if i >= 0:
            S.put(hs[i], 1, min(1, (t - HIT[i]) / .10), scy=.72 + .28 * u, piv=(cam(1.2, 0)[0], G + 40))
        h = th(t)
        no = pulse(t, t_m - .1, t_m + .1, t_m + .9, t_m + 1.1) + pulse(t, t_n - .1, t_n + .1, t_n + .7, t_n + .9)
        sh = math.sin(t * 11) * no
        bur = seg(t, HIT[3], HIT[3] + .1) * (1 - seg(t, HIT[3] + .5, HIT[3] + .9))
        x, y = cam(ox, otop(h) - .02 - .36 * bur)
        S.dyn(lambda c: owl(c, x, y, .52 * k, look=(sh, .2), turn=.8 * sh, lid=max(.3 + .3 * no, owl_blink(t)), tilt=5 * sh, wear=leaf_hat if t > HIT[1] else None, wing=.3 * pulse(t, HIT[3], HIT[3] + .1, HIT[3] + .5, HIT[3] + .8)), DUSKL, (x - 120, y - 210, x + 120, y + 6))
        if bur > 0:
            S.put(hs[3], 1, scy=.72 + .28 * u, piv=(cam(1.2, 0)[0], G + 40))
        arm_in = t > t_v - .05
        if not arm_in:
            md.front(S, t)

        def tool(c, wh, hh, a, kk, z):
            if wh == "r" and z == 1:
                for x in D:
                    if x - .34 < t < x + .02:
                        armful(c, hh[0] + 10, hh[1] - 10, 190, int(x * 10))
        man(S, t, fn, k * 1.06, DUSKL, "forest", sh=.3, tools=tool)
        if arm_in:                                     # рука ушла в листья по плечо
            S.put(hs[3], 1)
            md.front(S, t)
        for i, x in enumerate(D):
            p = {**P0, **fn(x)}
            burst(S, t, x, X + 80, G - 1.40 * k, cam(1.15, 0)[0], cam(0, ridge(1.15) + .2 + .5 * TH[i])[1], (46, 60, 70, 170)[i], i, (300, 100), .55, 170, 1.1)

        def rl(c):
            u = seg(t, t_v + .15, t_r + .1, eo)
            if u > 0:
                a, b = cam(.62, ridge(.62) + .02), cam(.62 + .24, ridge(.62) + .72)
                m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                for q in (a, b):
                    arrow(c, [m, q], u, 8, HOT, 1, 2.6)
                tag(c, "60 см", b[0] + 90, b[1] - 40, t, t_r - .1, size=62, col=HOT)
        S.vec(rl)
        leaffall(S, t, 14, 3, 40, a=.9)
        motes(S, t, 24, 3, (1, .8, .5), a=.4)
    return draw_


class Cut:
    """Шалаш в разрезе: куча, нутро, подстилка."""

    def __init__(s, cam, L, Li, lamps=(), bed=.40, seed=30):
        s.cam, s.k = cam, cam.k
        k = cam.k
        s.C = cavity(cam)

        def hp(c):
            heap(c, outer(cam, 1.), 2600, .116 * k, seed)
        s.hp = bake(hp, L, lamps=[(*q[:4], q[4] * .22) for q in lamps])

        def cv(c):
            b = poly(s.C)
            c.drawPath(b, ink("#000", shader=lin(cam(0, .9), cam(0, 0), ["#2a1a16", "#3f261a"])))
            c.save()
            c.clipPath(b, skia.ClipOp.kIntersect, True)
            r = random.Random(4)
            leaves(c, [(*cam(r.uniform(-.1, 2.4), r.uniform(0, .95)), .13 * k * r.uniform(.8, 1.3), r.random() * 6, mul(r.choice(AUT), r.uniform(.30, .50)), r.randrange(4)) for _ in range(620)])
            for i in range(9):
                x = .12 + i * .25
                limb(c, [cam(x, ridge(x)), cam(x + .05, -.05)], [.020 * k, .020 * k], 80 + i, base="#6b472d", lo="#2f1d12", hi="#9a7048", crack=.4)
            c.restore()
            for (x0, y0), (x1, y1) in zip(s.C[:-1], s.C[1:]):
                pass
            c.drawPath(poly(s.C, False), ink("#1a0f0a", .55, .030 * k, blur=6))
            limb(c, [cam(-.30, ridge(0) + .10), cam(.6, ridge(.6)), cam(1.6, ridge(1.6)), cam(TL + .10, -.01)], [.040 * k, .038 * k, .033 * k, .026 * k], 24, base="#9a6a42", lo="#4d3220", hi="#d8ab78")
        s.cv = bake(cv, Li, lamps=lamps)

        def bd(c):
            P = [(-.05, -.03), (-.045, bed * .92), (.3, bed), (.9, bed * .96), (1.5, min(bed, ridge(1.5) - .12)), (2.0, min(bed, ridge(2.) - .08)), (2.28, .10), (2.33, -.03)]
            heap(c, [tuple(map(float, cam(*z))) for z in cr(P, 5)], 1100, .105 * k, seed + 4, lo=.62, hi=1.05, fringe=.5)
        s.bd = bake(bd, Li, lamps=lamps)

    def rim(s, S, lamp=1., al=1., tint=(1, 1, 1)):
        pass


# ---------- 6. Холод от земли ----------
@F7.shot(pre=.5, post=1.1, tr=.6, how="mix", y=1660, hot=("колено", "земли"), grade=dict(vig=.40, sat=1.10, bloom=.45))
def bed(E):
    G, k = 1300, 330
    cam = Cam(0, 0, k, ox=346, oy=G)
    w = Woods(DUSK, G - 40, 160, k=1.0, mist_=.7)
    L = Light(((.74, .64, .76), (.50, .42, .56)), rim=[(-4, 3, (1, .72, .5), .6, 2)])
    Li = Light(((.86, .74, .74), (.62, .50, .54)))
    f = lambda x: G + 6 * math.sin(x * .01)

    def gr(c):
        soil(c, f, H + MY, 12, ("#6b4a34", "#4a3226", "#2f2019"), stones=26, roots=10, strata=6)
        grass(c, f, -MX, W + MX, 420, 40, ["#5a4a30", "#7d6638", "#a88a4a"], 8)
        r = random.Random(6)
        leaves(c, [(r.uniform(-MX, W + MX), f(0) + r.uniform(-10, 16), r.uniform(20, 32), r.random() * 6, r.choice(AUT), r.randrange(4)) for _ in range(130)])
    g = bake(gr, L.but(rim=[]), box=(-MX, G - 80, W + MX, H + MY))
    ct = Cut(cam, L, Li)
    t_t, t_k, t_h, t_n, t_s, t_o, t_z = E.w("тоже"), E.w("колено"), E.w("холод"), E.w("не"), E.w("сверху"), E.w("от"), E.w("земли")
    lv = lambda t: seg(t, .2, t_k + .2, lambda x: x)

    def fn(t):
        q = dict(hip=(-.10, .30), fl=(-.42, .02), fr=(.06, .02), kl=1, kr=1)
        s = math.sin(t * 8.5)
        a = pose("focus", chest=(.08, .68 + .02 * s), head=(.18, .88 + .02 * s), hr=(.44 + .10 * s, .40), hl=(.40 - .10 * s, .34), tilt=-8, ly=-.5, **q)
        b = pose("wow", chest=(-.02, .72), head=(.0, .95), hr=(.16, .50), hl=(-.14, .50), tilt=-14, ly=-1, lx=.6, **q)
        p = keys(t, (t_k + .2, a), (t_k + .5, b), (99, b))
        return alive(dict(p, x=cam(-.40, 0)[0], y=G + 8, pack=False), t, 5)
    E.sfx("amb_windtrees", 0, -15, dur=E.d + 1, fade=(.5, .7))
    for i in range(6):
        x = .15 + i * .36
        if x < t_k + .3:
            E.sfx("leaves_rustle", x, -8, rate=1 + .05 * i, dur=.4)
    E.sfx("amb_howl", t_h, -19, dur=E.d - t_h + 1, fade=(.6, .7))
    E.sfx("whoosh_l", t_o - .1, -16, rate=.7)

    def over(c, t):
        cross(c, cam(1.30, 0)[0], cam(0, 1.62)[1], 44, t, t_s + .15, w=12) if t < t_o + .5 else None
        tag(c, "холод", 560, G + 250, t, t_o, size=60, col="#a9d8ff")
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (0, 0, 1.03, 0), (0, 60, 1.03, 0), seed=6))
        w.back(S, t)
        S.put(ct.hp, 1)
        S.put(ct.cv, 1)
        u = lv(t)
        clip_put(S, ct.bd, ct.C + [ct.C[0]], dy=150 * (1 - u)) if u < 1 else S.put(ct.bd, 1)
        S.put(g, 1)
        man(S, t, fn, k, L, "forest", sh=.3)
        if u < 1:                                      # запихивает охапки
            for i in range(7):
                t0 = .1 + i * .30
                v = (t - t0) / .34
                if 0 < v < 1:
                    S.dyn(lambda c: armful(c, lerp(cam(-.10, 0)[0], cam(.4 + .22 * i, 0)[0], eo(v)), cam(0, .30 - .10 * v)[1], 150 * (1 - .3 * v), i), Li, (cam(-.3, 0)[0], cam(0, .7)[1], cam(2.3, 0)[0], G + 10))
        S.dyn(lambda c: owl(c, *cam(.30, .38 * u), .46 * k, look=(-.6, -.2 if t < t_h else -.8), lid=max(.3, owl_blink(t)), wear=leaf_hat, tilt=4 * math.sin(t * 1.4)), Li, (cam(.0, 0)[0], cam(0, .95)[1], cam(.65, 0)[0], G + 4))
        S.put(ct.bd, 1) if False else None

        def ar(c):
            a = pulse(t, t_n - .1, t_n + .15, t_o + .1, t_o + .4)
            for i in range(3):                         # сверху не страшно
                x = cam(.85 + .45 * i, 0)[0]
                if a > 0:
                    arrow(c, [(x, cam(0, 2.15)[1]), (x - 14, cam(0, 1.78 - .20 * i)[1])], a, 9, "#a9d8ff", .85 * a)
            b = seg(t, t_o - .15, t_o + .5)
            for i in range(6):                         # холод от земли упирается в листья
                x = cam(.12 + .38 * i, 0)[0]
                v = seg(t, t_o - .15 + i * .06, t_o + .35 + i * .06, eo)
                if v > 0:
                    q = 10 * math.sin(t * 4 + i)
                    arrow(c, [(x, G + 190 + q), (x + 6, G + 110 + q), (x, G + 34 + q)], v, 13, "#8fd0ff", .95)
        S.vec(ar)
        v = seg(t, t_o, t_o + .5)
        if v > 0:
            S.glow(cam(1.1, 0)[0], G + 150, 620, "#4aa0ff", .30 * v, 1.7, ey=.32)
        a = seg(t, t_k - .15, t_k + .2) * (1 - seg(t, t_h, t_h + .3))
        if a > 0:
            def dm(c):
                X = cam(1.05, 0)[0]
                arrow(c, [(X, G - 60), (X, G - 4)], a, 7, HOT, a)
                arrow(c, [(X, G - 60), (X, cam(0, .40)[1])], a, 7, HOT, a)
            S.vec(dm)
            tag(S.c, "40 см", cam(1.42, 0)[0], cam(0, .16)[1], t, t_k - .1, t_h + .3, size=52, col=HOT)
        leaffall(S, t, 10, 3, 40, a=.75, box=(-60, -60, W + 60, G))
    return draw_


# ---------- 7. Пробка ----------
@F7.shot(pre=.5, post=1.2, tr=.6, how="mix", y=1660, hot=("ногами", "пробкой"), grade=dict(vig=.44, sat=1.08, bloom=.45))
def cork(E):
    G, k = 1300, 366
    cam = Cam(0, 0, k, ox=430, oy=G)
    w = Woods(NIGHT, G - 40, 170, k=1.0, mist_=.8, stars=60)
    L = Light(((.56, .60, .80), (.38, .40, .56)), rim=[(4, 4, (.65, .85, 1), .6, 2)])
    Li = Light(((.66, .60, .68), (.48, .42, .50)))
    lamps = [(*cam(.9, .45), 1.5 * k, (1, .62, .34), .55)]
    f = lambda x: G + 6 * math.sin(x * .01)

    def gr(c):
        soil(c, f, H + MY, 12, ("#5a4236", "#3d2c28", "#261b1a"), stones=26, roots=10, strata=6)
        grass(c, f, -MX, W + MX, 420, 40, ["#3a4a34", "#566a40", "#7d8a50"], 8)
        r = random.Random(6)
        leaves(c, [(r.uniform(-MX, W + MX), f(0) + r.uniform(-10, 16), r.uniform(20, 34), r.random() * 6, r.choice(AUT), r.randrange(4)) for _ in range(150)])
    g = bake(gr, L.but(rim=[]), box=(-MX, G - 80, W + MX, H + MY))
    ct = Cut(cam, L, Li, lamps)
    plug = bake(lambda c: heap(c, [tuple(map(float, z)) for z in cr([(-.44 * k, 0), (-.40 * k, -.40 * k), (-.14 * k, -.76 * k), (.12 * k, -.80 * k), (.30 * k, -.44 * k), (.32 * k, 0)], 6)], 520, .115 * k, 77), L, box=(-.6 * k, -.95 * k, .5 * k, .1 * k))
    t_z, t_n, t_v, t_vh, t_za, t_o, t_p = E.w("залезай"), E.w("ногами"), E.w("вперед"), E.w("вход"), E.w("закрой"), E.w("охапкой"), E.w("пробкой")
    HX = .56                                               # голова
    pl = lambda t: seg(t, t_o - .2, t_p + .05, eio)

    def ppl(c, t):
        q = dict(hip=(0, .13), kl=1, kr=1)
        u = seg(t, t_n + .15, t_v + .55, eio)               # скользит внутрь
        if t < t_n + .15:
            a = pose("smile", chest=(-.02, .55), head=(-.01, .785), hr=(.14, .16), hl=(-.24, .12), fl=(.42, .30), fr=(.46, .32), tilt=0, lx=1, ly=-.4, **q)
            draw(c, t, lambda z: alive(dict(a, x=cam(-.32, 0)[0], y=cam(0, .12)[1], pack=False), z, 3), k * .96, fit="forest")
        else:
            x = lerp(-.62, HX, u)
            y = lerp(.16, .36, seg(u, .2, .8))
            v = seg(t, t_n + .15, t_n + .45)
            if v < 1 and u < .15:
                p = pose("smile", chest=(-.02 - .22 * v, .55 - .20 * v), head=(-.01 - .44 * v, .785 - .34 * v), hr=(.10, .20), hl=(-.26, .10), fl=(.42, .30 - .2 * v), fr=(.46, .32 - .2 * v), tilt=50 * v, **q)
                draw(c, t, lambda z: dict(p, x=cam(-.32, 0)[0], y=cam(0, .12)[1], pack=False), k * .96, fit="forest")
            else:
                rch = pulse(t, t_za - .1, t_za + .2, t_p + .1, t_p + .4)
                lying(c, t, k * .92, *cam(x, y), mood="smile", eye=.8 * blink(t, 3) + .2 * rch, hl=(.10 + .06 * rch, .86 + .62 * rch), hr=(.12 + .10 * rch, .88 + .66 * rch), pil=False, blanket=("#a8602c", "#8a4a24", "#5a2e18"), stripes=None, cover=.80, thick=.24)
    E.sfx("amb_windtrees", 0, -15, dur=E.d + 1, fade=(.5, .7))
    E.sfx("amb_crickets", 0, -20, dur=E.d + 1, fade=(.5, .7))
    E.sfx("leaves_rustle", t_n + .2, -5, rate=.8)
    E.sfx("leaves_rustle", t_o, -5, pan=-.3)
    E.sfx("pop", t_p + .05, -4, rate=.62)
    E.sfx("owl_hoot", t_p + .7, -14)

    def over(c, t):
        def bot(c):
            x, y = 150, 340
            c.drawPath(blob([(x - 62, y), (x - 66, y - 130), (x - 40, y - 186), (x - 24, y - 214), (x - 24, y - 250), (x + 24, y - 250), (x + 24, y - 214), (x + 40, y - 186), (x + 66, y - 130), (x + 62, y)]), ink("#5f9a72", .9))
            c.drawPath(blob([(x - 44, y - 20), (x - 48, y - 120), (x - 36, y - 160), (x - 30, y - 120), (x - 30, y - 24)]), ink("#cfeedd", .6))
            u = seg(t, t_p - .25, t_p + .06, ei)
            yy = y - 246 - 90 * (1 - u)
            c.drawPath(poly([(x - 21, yy), (x + 21, yy), (x + 26, yy - 50), (x - 26, yy - 50)]), ink("#c9965c"))
            r = random.Random(3)
            for _ in range(14):
                c.drawCircle(x + r.uniform(-18, 18), yy - r.uniform(6, 44), 2.6, ink("#8a5e34"))
        card(c, 700, 300, 300, 380, t, t_o - .1, 99, bot)
    E.over = over

    def draw_(S, t):
        S.begin(t, cam_move(t, E.d, (-60, 0, 1.0, 0), (10, 10, 1.05, 0), seed=8))
        w.back(S, t)
        S.put(ct.hp, 1)
        ht = seg(t, t_v, t_p + .6)
        S.put(ct.cv, 1, lamp=ht)
        S.put(ct.bd, 1, lamp=ht)
        S.put(g, 1)
        Lp = Li.but(lamps=[(*q[:4], q[4] * ht) for q in lamps], rim=[(-4, 4, (.7, .85, 1), .5, 2)])
        ot = seg(t, t_v + .4, t_v + .9, eio)
        S.dyn(lambda c: (ppl(c, t), owl(c, *cam(lerp(-.78, .24, ot), lerp(.02, .38, ot) + .30 * math.sin(math.pi * ot)), .42 * k, look=(.8, 0) if ot < 1 else (.4, -.3), lid=max(.3, owl_blink(t)), wear=leaf_hat, wing=.6 * math.sin(math.pi * ot))), Lp, (cam(-1.25, 0)[0], cam(0, 1.15)[1], cam(2.35, 0)[0], G + 14))
        u = pl(t)
        x = lerp(-1.02, -.16, u)
        b = 1 - .10 * pulse(t, t_p, t_p + .06, t_p + .10, t_p + .4)
        S.put(plug, 1, dx=cam(x, 0)[0], dy=G + 6, rot=-10 * (1 - u) + 4 * math.sin(t * 9) * (0 < u < 1), sc=1, scy=b, piv=(0, 0), lamp=0)
        if t > t_p:
            burst(S, t, t_p - .35, cam(-.2, 0)[0], cam(0, .6)[1], cam(-.2, 0)[0], cam(0, .5)[1], 26, 4, (150, 120), .4, 30, .8)
        flies(S, t, 6, 12, (60, 500, 1020, 1150))
        leaffall(S, t, 8, 3, 40, a=.55, box=(-60, -60, W + 60, G))
    return draw_


# ---------- 8. Ёж ----------
@F7.shot(pre=.6, post=1.4, tr=.9, how="mix", y=1660, hot=("еж", "весны"), grade=dict(vig=.48, sat=1.08, bloom=.5))
def hog(E):
    G, k = 1290, 262
    cam = Cam(0, 0, k, ox=130, oy=G)
    w = Woods(NIGHT, G - 40, 176, k=1.05, mist_=.8, stars=90)
    lamps = [(*cam(.95, .45), 1.5 * k, (1, .60, .34), .56)]
    Li = Light(((.60, .58, .68), (.44, .40, .50)))
    f = lambda x: G + 6 * math.sin(x * .01)

    def gr(c):
        soil(c, f, H + MY, 14, ("#4a3a38", "#332829", "#1f191c"), stones=26, roots=10, strata=6)
        grass(c, f, -MX, W + MX, 460, 42, ["#2f4a38", "#48663f", "#74844c"], 8)
        r = random.Random(6)
        leaves(c, [(r.uniform(-MX, W + MX), f(0) + r.uniform(-12, 18), r.uniform(20, 32), r.random() * 6, r.choice(AUT), r.randrange(4)) for _ in range(160)])
    g = bake(gr, NIGHTL.but(rim=[]), box=(-MX, G - 80, W + MX, H + MY))
    ct = Cut(cam, NIGHTL, Li, lamps)
    fw = bake(lambda c: heap(c, [tuple(map(float, z)) for z in cr([cam(-.40, -.02), cam(-.36, .42), cam(-.12, .80), cam(.10, .80), cam(.20, .4), cam(.22, -.02)], 5)], 300, .116 * k, 78), NIGHTL)
    PX_, PW = 885, 150
    P = lambda q: [tuple(map(float, z)) for z in cr([(PX_ - PW * q, G + 6), (PX_ - PW * .8 * q, G - 62 * q), (PX_ - 34, G - 160 * q), (PX_ + 46, G - 154 * q), (PX_ + PW * .85 * q, G - 58 * q), (PX_ + PW * q, G + 6)], 6)]
    ph_ = bake(lambda c: heap(c, P(1.), 480, 28, 91), NIGHTL)
    pc = bake(lambda c: (c.drawPath(blob([(PX_ - 84, G + 2), (PX_ - 74, G - 62), (PX_, G - 98), (PX_ + 74, G - 62), (PX_ + 84, G + 2)]), ink("#2a1a16")), leaves(c, [(PX_ + random.Random(i).uniform(-70, 70), G - random.Random(i + 99).uniform(0, 80), 26, i, mul(AUT[i % 8], .4), i % 4) for i in range(40)])), Li, lamps=[(PX_, G - 50, 170, (1, .62, .34), .8)])
    t_r, t_z, t_e, t_o, t_s, t_t, t_d, t_v = E.w("рядом"), E.w("зашуршит"), E.w("еж"), E.w("он"), E.w("спит"), E.w("точно"), E.w("до"), E.w("весны")
    ti = t_e + .30                                          # нырнул
    cu = lambda t: seg(t, t_o + .1, t_s + .3)
    MON = ["НОЯБРЬ", "ДЕКАБРЬ", "ЯНВАРЬ", "ФЕВРАЛЬ", "МАРТ"]

    def hx(t):
        return lerp(1216, PX_ + 82, seg(t, t_r - .7, ti - .05, lambda x: ss(x) * .5 + x * .5))
    E.sfx("amb_crickets", 0, -15, dur=E.d + 1, fade=(.6, .8))
    E.sfx("amb_windtrees", 0, -19, dur=E.d + 1, fade=(.6, .8))
    for i in range(5):
        E.sfx("step_leaves", max(0, t_r - .35 + i * .30), -14, pan=.7, rate=1.4)
    E.sfx("leaves_rustle", t_z, -5, pan=.6, rate=1.25)
    E.sfx("leaves_rustle", ti, -7, pan=.6)
    for i in range(4):
        E.sfx("paper", t_d + .05 + i * .24, -15, rate=1.3)
    E.sfx("shine", t_v + .35, -18)

    def over(c, t):
        def cal(c):
            i = min(4, int(max(0, (t - t_d - .05) / .24)))
            u = ((t - t_d - .05) / .24) % 1 if i < 4 else 1
            c.drawRect(skia.Rect.MakeLTRB(30, 30, 370, 110), ink("#d8503a" if i < 4 else "#5fae4f"))
            for x in (110, 290):
                c.drawCircle(x, 30, 11, ink("#f3f7fb"))
            c.drawRect(skia.Rect.MakeLTRB(30, 110, 370, 330), ink("#f6fafc"))
            text(c, MON[i], 200, 89, font(BB, 52), "#ffffff")
            if i < 4:
                for a in range(3):                     # снежинка
                    q = a * math.pi / 3 + t
                    c.drawLine(200 - 62 * math.cos(q), 222 - 62 * math.sin(q), 200 + 62 * math.cos(q), 222 + 62 * math.sin(q), ink("#6fb4e6", 1, 10))
            else:                                      # подснежник
                v = spring(t - t_d - 1.01, 2.4, .5)
                c.drawPath(poly(cr([(200, 326), (194, 270), (214, 326 - 130 * v)], 6), False), ink("#4f9a42", 1, 11))
                c.drawPath(blob([(196, 322), (150, 276), (146, 236), (180, 282)]), ink("#5fae4f"))
                x, y = 214, 326 - 130 * v
                for d in (-1, 0, 1):
                    c.drawPath(blob([(x, y - 6), (x + d * 34 - 17, y + 40), (x + d * 40, y + 66), (x + d * 34 + 17, y + 40)]), ink("#ffffff" if d else "#e6eef6"))
                    c.drawPath(blob([(x, y - 6), (x + d * 34 - 17, y + 40), (x + d * 40, y + 66), (x + d * 34 + 17, y + 40)]), ink("#a9bccd", 1, 3))
            if u < 1 and i < 4:                        # лист отрывается
                c.save()
                c.translate(0, -260 * u * u)
                c.rotate(-14 * u, 30, 110)
                c.drawRect(skia.Rect.MakeLTRB(30, 110, 370, 330), ink("#e9f0f6", 1 - u))
                c.restore()
        card(c, 340, 330, 400, 360, t, t_d - .12, 99, cal)
    E.over = over

    def draw_(S, t):
        z = seg(t, ti + .25, t_s + .55, eio)
        S.begin(t, Cam2(lerp(306, 8, z) + 4 * wob(t, 1, .1), lerp(176, 0, z) + 4 * wob(t, 2, .1), lerp(1.45, 1.0, z) + .04 * seg(t, t_s, E.d)))
        w.back(S, t)
        moon(S, 210, 260, 56)
        u = cu(t)
        S.put(ct.hp, 1)
        fl = flick(t, k=.03)
        if u > 0:                                      # видно, что внутри
            S.put(ct.cv, 1, u, lamp=u)
            S.put(ct.bd, 1, u, lamp=u)
            Lp = Li.but(lamps=[(*q[:4], q[4] * fl) for q in lamps])
            S.dyn(lambda c: (c.saveLayerAlpha(None, int(255 * u)), lying(c, t, k * .92, *cam(.56, .36), mood="sleep", eye=0, hl=(.10, .86), hr=(.12, .90), pil=False, blanket=("#a8602c", "#8a4a24", "#5a2e18"), stripes=None, cover=.80, thick=.24, br=1.3), owl(c, *cam(.24, .38), .42 * k, sleep=1, sq=1 + .02 * math.sin(t * 1.5), wear=leaf_hat), c.restore()), Lp, (cam(-.05, 0)[0], cam(0, 1.0)[1], cam(2.3, 0)[0], G + 6))
        S.put(fw, 1)
        S.put(ph_, 1)
        if u > 0:
            S.put(pc, 1, u, lamp=u)
            S.dyn(lambda c: (c.saveLayerAlpha(None, int(255 * u)), hedgehog(c, PX_, G - 2, 160, -1, curl=1, t=t), c.restore()), Light(((.92, .80, .74), (.66, .54, .54))), (PX_ - 100, G - 120, PX_ + 100, G + 10))
            for x, y, r_ in ((cam(.95, 0)[0], cam(0, .5)[1], 330), (PX_, G - 50, 170)):
                S.glow(x, y, r_, "#ff9a4a", .20 * u, 1.8)
        S.put(g, 1)
        if t < ti + .25:                               # ёж идёт к своей куче
            x = hx(t)
            v = seg(t, ti - .05, ti + .2)
            S.dyn(lambda c: hedgehog(c, x - 60 * v, G + 14 - 14 * v, 186 * (1 - .15 * v), -1, ph=t * 1.9 if t < ti else None, t=t, nod=.5 * math.sin(t * 5)), NIGHTL.mul(1.35), (x - 280, G - 160, x + 160, G + 34))
        burst(S, t, ti - .30, PX_ + 60, G - 60, PX_ + 10, G - 90, 40, 5, (110, 90), .40, 40, .75)
        S.vec(lambda c: (zzz(c, t, *cam(.50, .86), t_s + .3, .7), zzz(c, t, PX_ - 40, G - 120, t_s + .5, .6)) if u > .5 else None)
        flies(S, t, 7, 12, (60, 500, 1020, 1150))
        leaffall(S, t, 9, 3, 40, a=.45, box=(-60, -60, W + 60, G))
    return draw_


# ---------- 9. Пахнет осенью ----------
@F7.shot(pre=.8, post=2.9, tr=1.0, how="mix", y=1660, hot=("осенью", "спи"), grade=dict(vig=.50, sat=1.08, bloom=.5, bth=.66))
def sleep(E):
    G, k = 1300, 330
    cam = Cam(0, 0, k, ox=212, oy=G)
    w = Woods(NIGHT, G - 40, 182, k=1.05, mist_=.95)
    lamps = [(*cam(.85, .50), 1.45 * k, (1, .58, .32), .60)]
    L = Light(((.40, .52, .72), (.27, .34, .50)), sun=(.4, -.85, (.5, .72, .95), .22), rim=[(3, 5, (.6, .84, 1), .6, 2)])
    Li = Light(((.44, .40, .46), (.38, .32, .38)))
    f = lambda x: G + 6 * math.sin(x * .01)

    def gr(c):
        soil(c, f, H + MY, 15, ("#443a3e", "#2e282d", "#1b181d"), stones=26, roots=10, strata=6)
        grass(c, f, -MX, W + MX, 460, 42, ["#2a4438", "#3f5e42", "#66784c"], 8)
        r = random.Random(6)
        leaves(c, [(r.uniform(-MX, W + MX), f(0) + r.uniform(-12, 18), r.uniform(22, 34), r.random() * 6, r.choice(AUT), r.randrange(4)) for _ in range(160)])
    g = bake(gr, L.but(rim=[]), box=(-MX, G - 80, W + MX, H + MY))
    ct = Cut(cam, L, Li, lamps)
    fw = bake(lambda c: heap(c, [tuple(map(float, z)) for z in cr([cam(-.40, -.02), cam(-.36, .42), cam(-.12, .80), cam(.10, .80), cam(.20, .4), cam(.22, -.02)], 5)], 330, .116 * k, 78), L)
    fr = front_leaves(False, top=True, ferns=True, cols=["#0c161e", "#142430", "#2a2a30", "#4a3428"])
    t_s, t_l, t_v, t_t, t_p, t_o, t_sp = E.w("стекает"), E.w("листьям"), E.w("внутри"), E.w("тепло"), E.w("пахнет"), E.w("осенью"), E.w("спи")
    O = np.array(outer(cam, 1.))
    top = O[int(np.argmin(O[:, 1])):]                          # правый скат
    lft = O[:int(np.argmin(O[:, 1])) + 1][::-1]
    dim_ = lambda t: 1 - .45 * seg(t, t_sp - .3, t_sp + 1.6)
    E.sfx("amb_rain_leaves", 0, -3, dur=E.d + 1, fade=(.9, 2.2))
    E.sfx("amb_rain", 0, -13, dur=E.d + 1, fade=(.9, 2.2))
    E.sfx("amb_drops", 0, -16, dur=E.d + 1, fade=(.9, 2.2))
    E.sfx("yawn", t_t - .1, -19)

    def draw_(S, t):
        u = seg(t, t_v - .3, t_sp + .6, eio)
        S.begin(t, Cam2(5 * wob(t, 1, .1) + lerp(20, 30, u), lerp(-40, 40, u) + 5 * wob(t, 2, .1), lerp(.98, 1.20, u) + .02 * seg(t, t_sp, E.d)))
        w.back(S, t)
        rain_(S, t, 220, 1, 1200, (26, 60), (.08, .22), (1, 1.6))
        fl = (.96 + .04 * math.sin(t * 1.55)) * dim_(t)
        S.put(ct.hp, 1, lamp=fl)
        S.put(ct.cv, 1, lamp=fl)
        S.put(ct.bd, 1, lamp=fl)
        Lp = Li.but(lamps=[(*q[:4], q[4] * fl) for q in lamps], rim=[(3, 4, (1, .78, .5), .35 * dim_(t), 2)])
        yw = pulse(t, t_t - .15, t_t + .15, t_t + .7, t_t + 1.0)
        sl = seg(t, t_p - .1, t_o)
        S.dyn(lambda c: (lying(c, t, k * .92, *cam(.56, .36), mood="smile", eye=lerp(.7 * blink(t, 3), 0, max(sl, yw)), op=.9 * yw, smile=.7 * (1 - yw), hl=(.10, .86), hr=(.12, .90), pil=False, blanket=("#b56a30", "#8f4f26", "#5a2e18"), stripes=None, cover=.80, thick=.24, br=1 + .6 * sl), leaves(c, [(*cam(.74 + .075 * i + .01 * math.sin(i * 3), .62 - .012 * (i % 3) + .012 * math.sin(t * 1.55 + 3)), 32 + 5 * (i % 3), i * 1.3, AUT[i % 8], i % 4) for i in range(15)]), owl(c, *cam(.22, .38), .42 * k, sleep=lerp(.55, 1, seg(t, .5, 2.4)), lid=.5, sq=1 + .02 * math.sin(t * 1.5), tilt=4 * math.sin(t * .7), wear=leaf_hat)), Lp, (cam(-.05, 0)[0], cam(0, 1.0)[1], cam(2.3, 0)[0], G + 6))
        S.put(fw, 1, lamp=fl)
        S.glow(*cam(.85, .5), 1.25 * k, "#ff9a4a", .13 * fl, 1.9)
        S.put(g, 1, lamp=fl)

        def dr(c):                                     # вода бежит по листьям, как по черепице
            r = random.Random(5)
            for P, n, sd in ((top, 40, 1), (lft, 10, 2)):
                m = len(P) - 1
                for i in range(n):
                    T = r.uniform(1.5, 2.8)
                    v = ((t + r.random() * T) % T) / T
                    q = v * m
                    j = min(m - 1, int(q))
                    x, y = P[j] + (P[j + 1] - P[j]) * (q - j)
                    d = P[j + 1] - P[j]
                    a = math.degrees(math.atan2(d[1], d[0])) if sd == 1 else math.degrees(math.atan2(d[1], d[0]))
                    off = r.uniform(-4, 34)
                    n_ = d / max(1e-6, np.linalg.norm(d))
                    y = float(y) + off + 5 * abs(math.sin(q * 1.7))
                    c.drawLine(float(x), y, float(x + n_[0] * 19), y + float(n_[1] * 19), ink("#bfe2ff", .62 * math.sin(math.pi * clamp(v * 1.05)) ** .5, 3.6))
            for i in range(30):                        # брызги
                T = r.uniform(.25, .5)
                v = ((t + r.random() * 3) % T) / T
                j = r.randrange(4, len(O) - 6)
                x, y = map(float, O[j])
                for z in range(3):
                    a = -2.4 + z * .85
                    c.drawLine(x + (4 + 20 * v) * math.cos(a), y + (4 + 20 * v) * math.sin(a) + 12 * v * v, x + (9 + 27 * v) * math.cos(a), y + (9 + 27 * v) * math.sin(a) + 12 * v * v, ink("#dff0ff", .6 * (1 - v), 2.2))
        S.vec(dr)
        rain_(S, t, 240, 9, 1700, (60, 150), (.12, .34), (1.4, 2.8), -.10)
        S.vec(lambda c: zzz(c, t, *cam(.52, .84), t_sp + .4, .8))
        leaffall(S, t, 7, 3, 30, a=.45, box=(-60, -60, W + 60, G))
        front_draw(S, fr, t, 1.4, .9)
        end_fade(S, E, t)
    return draw_


if __name__ == "__main__":
    main(F7)
