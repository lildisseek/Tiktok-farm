"""Места действия: лес в разном свете, поляна, передний план, звери леса."""
from film import *

NIGHT = dict(sky=(["#050d1a", "#0a1c2e", "#143548", "#1f5260"], [0, .35, .7, 1]), layers=(("#16394a", "#1d4757", "#2a6070"), ("#102c3b", "#173b4b", "#1f4c5c"), ("#0b202c", "#123040", "#163a48")), dark=True)
MORN = dict(sky=(["#fbe6ae", "#f2ecc0", "#cfe2bd", "#a5cbb0"], [0, .3, .65, 1]), layers=(("#c3d9b0", "#d3e2b8", "#eef0cb"), ("#97bf9a", "#abcda4", "#dfe9c2"), ("#6ba085", "#82b292", "#c2d9b0")))
DAY = dict(sky=(["#e6f1da", "#d5e9d2", "#b4d6c3", "#93c1ae"], [0, .3, .65, 1]), layers=(("#a9d0ba", "#bcdcc4", "#dcecd6"), ("#7fb3a0", "#94c3ad", "#c6dfcc"), ("#578f7d", "#6ca18c", "#a5c9b4")))
SUNSET = dict(sky=(["#4a4a78", "#b46d7c", "#f39a5e", "#fbc777"], [0, .28, .6, 1]), layers=(("#b77468", "#d08a6c", "#f3b278"), ("#7d5163", "#97626a", "#d98d6e"), ("#4c3a52", "#61475a", "#a86970")))
AUTUMN = dict(sky=(["#f7e3b4", "#f3d49a", "#e6b98a", "#c99a7c"], [0, .3, .65, 1]), layers=(("#dcb98c", "#e6c79a", "#f3dcb4"), ("#b98a63", "#cc9c70", "#e8c394"), ("#8a5e48", "#a06f52", "#cf9d74")), leaf=(("#d9b27a", "#e8c37e", "#f0cf8a", "#f3d999", "#f7e2ac"), ("#c08a4a", "#cf9850", "#dda85c", "#e6b96c", "#eec983"), ("#8f4f28", "#a9612d", "#c27a35", "#d4933f", "#e2ab52")))
DUSK = dict(sky=(["#1b2440", "#4b4468", "#a86a72", "#e79a68"], [0, .3, .66, 1]), layers=(("#6f5468", "#87647a", "#b97f7c"), ("#47405a", "#5a4c66", "#7f5f72"), ("#2a2c42", "#383650", "#54465e")), leaf=(("#7a5a62", "#8c6668", "#a0766c", "#b08470", "#c09274"), ("#5a3f46", "#6f4a48", "#87584c", "#9a6850", "#a87656"), ("#3a2630", "#4e3034", "#673e38", "#7e4e3c", "#8f5c40")))
FROST = dict(sky=(["#0a1424", "#16304a", "#2b5570", "#5b8a9c"], [0, .35, .7, 1]), layers=(("#3b6078", "#4a7088", "#6f96a8"), ("#27465c", "#35566c", "#4f7488"), ("#182f42", "#233e52", "#3a5a6e")), dark=True, snow=True)


def trees(c, seed, n, gy, w=(26, 60), cols=("#0d2430", "#123240"), foliage=None, top=-MY - 60, x0=-MX - 40, x1=W + MX + 40, twigs=True, avoid=None, snow=None):
    """Дальние стволы и листва на готовом холсте."""
    r = random.Random(seed)
    n = int(n * (x1 - x0) / 1200 + .5)
    xs = [x0 + (x1 - x0) * (i + r.uniform(.15, .85)) / n for i in range(n)]
    for x in xs:
        ww = r.uniform(*w)
        lean = r.uniform(-.05, .05) * gy
        if avoid and avoid[0] < x < avoid[1]:
            continue
        ax = [(x, gy + 30), (x + lean * .2, gy * .66), (x + lean * .6, gy * .33), (x + lean, top)]
        P = cr(ax, 10)
        t = np.linspace(0, 1, len(P))
        rr = ww * (.62 - .3 * t + .5 * np.exp(-t * 14))
        L__, R__ = np.stack([P[:, 0] - rr, P[:, 1]], 1), np.stack([P[:, 0] + rr, P[:, 1]], 1)
        c.drawPath(poly(np.concatenate([L__, R__[::-1]])), ink("#000", shader=lin((x - ww * .6, 0), (x + ww * .6, 0), [cols[1], cols[0], mul(cols[0], .8)], [0, .45, 1])))
        for _ in range(int(ww / 7)):
            u, s0 = r.uniform(-.7, .7), r.uniform(.05, .8)
            i0 = int(s0 * len(P))
            sg = P[i0:i0 + r.randint(3, 9)] + np.array([u * ww * .5, 0])
            if len(sg) > 2:
                c.drawPath(poly(sg, False), ink(mul(cols[0], .72), .6, ww * .035))
        if snow:
            c.drawPath(poly(np.concatenate([L__ + [ww * .04, 0], (L__ + [ww * .26, 0])[::-1]])), ink(snow, .8))
        if twigs:
            for _ in range(r.randint(1, 3)):
                s0 = r.uniform(.45, .85)
                p = P[int(s0 * len(P))]
                d = r.choice([-1, 1])
                q = r.uniform(1.6, 3.4) * ww
                b = cr([p, (p[0] + d * q * .5, p[1] - q * .25), (p[0] + d * q, p[1] - q * .75)], 8)
                c.drawPath(poly(b, False), ink(cols[0], 1, ww * .2))
                if snow:
                    c.drawPath(poly(b - [0, ww * .09], False), ink(snow, .85, ww * .09))
    if foliage:
        cr_, cy, ry, size, fc = foliage
        crown(c, [(r.uniform(x0, x1), cy + r.uniform(-ry, ry), r.uniform(.12, .24) * W, r.uniform(.05, .1) * W, r.random()) for _ in range(int(cr_ * (x1 - x0) / 1200))], seed, size, fc, dens=.8)


def firs(c, seed, n, gy, h=(500, 900), cols=("#16394a", "#1d4757"), snow=None, x0=-MX - 40, x1=W + MX + 40):
    """Ели силуэтом, можно со снегом."""
    r = random.Random(seed)
    for i in range(n):
        x, H_ = x0 + (x1 - x0) * (i + r.uniform(.1, .9)) / n, r.uniform(*h)
        w = H_ * r.uniform(.17, .23)
        m = 9
        c.drawRect(skia.Rect.MakeLTRB(x - w * .07, gy - H_ * .12, x + w * .07, gy + 20), ink(mul(cols[0], .7)))
        for j in range(m):
            t = j / m
            yb, ww = gy - H_ * (.07 + .86 * t), w * (1 - t) ** .85 + 6
            yt = yb - H_ * .19 * (1 - t * .4)
            z = [(x, yt)]
            k = 7
            L_e = [(x + ww * (1 - 2 * q / k), yb + (r.uniform(4, 20) if q % 2 else -r.uniform(2, 10)) * (1 - t * .5)) for q in range(k + 1)]
            c.drawPath(poly(z + L_e), ink("#000", shader=lin((x - ww, 0), (x + ww, 0), [mul(cols[1], 1.08), cols[0], mul(cols[0], .8)])))
            if snow:
                s = [(x, yt)] + [(x - ww * q, yt + (yb - yt) * q - 2) for q in (.35, .7, 1)] + [(x - ww * .72, yb - (yb - yt) * .12), (x - ww * .45, yt + (yb - yt) * .62), (x - ww * .1, yt + (yb - yt) * .55), (x + ww * .28, yt + (yb - yt) * .5), (x + ww * .3, yt + (yb - yt) * .34)]
                c.drawPath(poly(cr(s, 4, True)), ink(snow, .92))


class Woods:
    """Фон-лес слоями: параллакс, туман, лучи, звёзды."""

    def __init__(s, pal, G, seed=20, k=1., mist_=.75, fol=True, n=(9, 7, 5), stars=0, moon=None, firn=None, extra=None, avoid=None):
        s.p, s.G, s.mk = pal, G, mist_
        dk = pal.get("dark")
        s.sky = sky(*pal["sky"], extra=extra)
        s.L = []
        for i, (m, w, bl) in enumerate(((n[0], (16, 34), 4), (n[1], (26, 52), 2.2), (n[2], (46, 84), 1.0))):
            c0, c1, fg = pal["layers"][i]
            cols = pal["leaf"][i] if "leaf" in pal else [mul(c0, .8 if dk else .82), c0, c1, mul(c1, 1.2 if dk else 1.08), mul(c1, 1.35 if dk else 1.16)]
            sn = mix(fg, "#eaf4ff", .45) if pal.get("snow") else None
            f = (16, 170 + i * 60, 150, 30 + i * 6, cols) if fol and not pal.get("snow") else None

            def d(c, i=i, m=m, w=w, c0=c0, c1=c1, f=f, sn=sn):
                if firn and i < 2:
                    firs(c, seed + i, firn[i], G - 60 + i * 30, (620 + i * 160, 1000 + i * 240), (c0, c1), sn)
                else:
                    trees(c, seed + i, m, G - 60 + i * 30, (w[0] * k, w[1] * k), (c0, c1), f, snow=sn, avoid=avoid)
            s.L.append(bake(d, blur=bl))
        r = np.random.default_rng(seed)
        s.st = np.stack([r.uniform(-60, W + 60, stars), r.uniform(-60, G * .62, stars), r.uniform(.8, 2.4, stars), r.uniform(.8, 1, stars), r.uniform(.88, 1, stars), np.ones(stars), r.uniform(.25, .95, stars)], 1) if stars else None
        s.sr = r.uniform(.3, 1.4, stars), r.uniform(0, 6.3, stars)

    def back(s, S, t, mist=True, sway=6, tint=(1, 1, 1), par=(.10, .22, .40)):
        S.put(s.sky, .03, tint=tint)
        if s.st is not None:
            P = s.st.copy()
            P[:, 6] *= .62 + .38 * np.sin(t * s.sr[0] * 2 + s.sr[1])
            S.dots(P, add=True, p=.03)
        for i, l in enumerate(s.L):
            S.put(l, par[i], sway=(sway * (.6 + .3 * i), .10 + .02 * i, s.G, s.G * .8, i), tint=tint)
            if mist:
                S_m = s.mk - .12 * i
                globals()["mist"](S, t, s.G - 280 + i * 70, 200, s.p["layers"][i][2], S_m * .86, seed=3 + i, v=9 + 6 * i, p=par[i])


def ground_f(y0, amp, seed=1, bumps=2.2):
    r = random.Random(seed)
    ph = [r.random() * 6 for _ in range(3)]
    return lambda x: y0 + amp * (math.sin(x / W * bumps * 3.14 + ph[0]) + .4 * math.sin(x / W * bumps * 8 + ph[1]) + .15 * math.sin(x / W * 40 + ph[2]))


def ground2(c, f, y0, amp, cols, h=None):
    c.drawPath(poly([(x, f(x)) for x in range(-MX - 40, W + MX + 60, 12)] + [(W + MX + 60, H + MY + 40), (-MX - 40, H + MY + 40)]), ink("#000", shader=lin((0, y0 - amp), (0, h or H), cols)))


GRASS = {"day": (["#7ea24d", "#527a3a", "#2f4d2a"], ["#4d7a35", "#76a344", "#b4cf62"], ["#b57434", "#d39a3c", "#8a9a3f", "#7a5a30"]),
         "night": (["#3f5a34", "#22361f", "#0f1a12"], ["#2f5230", "#48703a", "#7c9a4a"], ["#8a5a2f", "#a8742f", "#6f7a34"]),
         "autumn": (["#b08a48", "#7d5c33", "#46331f"], ["#8a7a38", "#b89c48", "#dcc268"], ["#c8662b", "#e0a03a", "#a8482a", "#d9b04a", "#8a4a28"]),
         "dusk": (["#6a5238", "#443426", "#231c18"], ["#5a4a30", "#7d6638", "#a88a4a"], ["#a8482a", "#c87a35", "#8a5a2f"])}


class Meadow:
    """Земля с листьями и две полосы травы: за героем и перед ним."""

    def __init__(s, G, kind="day", L=None, seed=3, amp=16, h=52, n=520, leaves_=120, extra=None, lamps=(), blades=True, y2=74, rim=None):
        g, b, lf = GRASS[kind]
        s.f = f = ground_f(G + 6, amp, seed)
        s.G = G
        L = L or NOL

        def d(c):
            ground2(c, f, G + 6, amp, g)
            r = random.Random(seed + 5)
            for _ in range(26):
                x, y = r.uniform(-MX, W + MX), r.uniform(G + 60, H + 100)
                c.drawOval(skia.Rect.MakeLTRB(x - 190, y - 26, x + 190, y + 26), ink(r.choice([mul(g[0], 1.12), mul(g[1], .9)]), .28, blur=18))
            leaves(c, [(r.uniform(-MX, W + MX), f(0) + r.uniform(16, H + MY - G), r.uniform(16, 32), r.random() * 6, r.choice(lf), r.randrange(4)) for _ in range(leaves_)])
            if extra:
                extra(c, f)
        s.base = bake(d, L.but(rim=[]), lamps=lamps)
        s.back_ = bake(lambda c: grass(c, f, -MX, W + MX, n, h, b, seed + 1), L if rim else L.but(rim=[]), lamps=lamps, box=(-MX, G - 130, W + MX, G + 120)) if blades else None
        s.front_ = bake(lambda c: grass(c, lambda x: f(x) + y2, -MX, W + MX, int(n * .8), h * 1.15, [mul(q, .92) for q in b], seed + 9, w=6), L.but(rim=[]), lamps=lamps, box=(-MX, G - 90, W + MX, G + 230)) if blades else None
        s.y2 = y2

    def back(s, S, t, wind=1., lamp=1., tint=(1, 1, 1)):
        if s.back_:
            S.put(s.back_, 1, sway=(9 * wind, .33, s.G + 14, 60), lamp=lamp, tint=tint)
        S.put(s.base, 1, lamp=lamp, tint=tint)

    def front(s, S, t, wind=1., lamp=1., tint=(1, 1, 1)):
        if s.front_:
            S.put(s.front_, 1, sway=(11 * wind, .36, s.G + s.y2 + 14, 66, 1), lamp=lamp, tint=tint)


def front_leaves(day=True, seed=21, top=True, ferns=True, cols=None, blur=7):
    """Размытый передний план: два слоя, листва сверху и папоротник снизу."""
    cols = cols or (["#1d3b22", "#2a5229", "#3d6b2f", "#5a8a3a"] if day else ["#0a1a1c", "#0f2627", "#143230", "#1b423c"])

    def a(c):
        crown(c, [(-60, 10, 300, 170, .6), (1150, -20, 270, 150, .6)], seed, 46, cols)

    def b(c):
        fern(c, -60, 1990, 320, 1, cols[1], cols[0], 3)
        fern(c, 60, 2060, 280, 1, cols[1], cols[0], 6)
        fern(c, 1140, 2000, 340, -1, cols[1], cols[0], 4)
    return bake(a, blur=blur) if top else None, bake(b, blur=blur) if ferns else None


def front_draw(S, fr, t, p=1.55, k=1.):
    if fr[0] is not None:
        S.put(fr[0], p, k, sway=(13, .16, 2400, 1500, 2))
    if fr[1] is not None:
        S.put(fr[1], p, k, sway=(16, .2, 2010, 320))


# ---------- звери ----------
def boar(c, x, y, s, f=1, up=0., col="#5a463c", eye="#ffd27a", ph=None, blink_=0., nod=0.):
    """Кабан: x, y — под серединой туловища, s — длина; up — задранная морда; ph — фаза шага."""
    T = lambda a, b: (x + f * a * s, y - b * s)
    q = lambda p: blob([T(*z) for z in p])
    d2 = mul(col, .55)
    bob = .012 * math.sin(12.566 * ph) if ph is not None else 0.
    for a, k_, o in ((-.27, .8, .5), (.16, .8, 0.), (-.33, 1, 0.), (.23, 1, .5)):
        cl = d2 if k_ < 1 else mul(col, .78)
        dx = lf = 0.
        if ph is not None:
            u = (ph + o) % 1
            dx = .085 * (1 - 4 * u if u < .5 else -1 + 4 * (u - .5))
            lf = .05 * math.sin(math.pi * (u - .5) / .5) if u > .5 else 0
        cap(c, T(a, .26 + bob), T(a + .01 + dx, .05 + lf), .055 * s, .032 * s, cl)
        c.drawPath(poly([T(a + dx - .035, .055 + lf), T(a + dx + .045, .055 + lf), T(a + dx + .055, lf), T(a + dx - .035, lf)]), ink("#241713"))
    B = lambda a, b: T(a, b + bob)
    q = lambda p: blob([B(*z) for z in p])
    c.drawPath(poly(cr([B(-.47, .42), B(-.54, .36), B(-.53, .27)], 6), False), ink(col, 1, .018 * s))
    c.drawPath(q([(-.47, .35), (-.42, .5), (-.22, .57), (.02, .62), (.2, .56), (.3, .4), (.24, .22), (0, .17), (-.3, .18), (-.45, .24)]), ink("#000", shader=lin(B(-.1, .62), B(0, .15), [mul(col, 1.25), col, d2], [0, .4, 1])))
    r = random.Random(3)
    for i in range(46):
        t = i / 45
        p = np.array([-.42 + .66 * t, .47 + .16 * math.sin(math.pi * min(1, t * 1.06)) ** .8])
        c.drawLine(*B(*p), *B(p[0] - .03 - r.uniform(0, .02), p[1] + r.uniform(.03, .062)), ink(mul(col, r.uniform(.5, .9)), 1, .012 * s))
    a = up * .75 + nod
    R = lambda u, v: B(.24 + u * math.cos(a) - v * math.sin(a), .40 + u * math.sin(a) + v * math.cos(a))
    h = lambda p: blob([R(*z) for z in p])
    c.drawPath(h([(-.1, .14), (.06, .15), (.19, .06), (.32, .0), (.325, -.075), (.2, -.105), (.05, -.15), (-.1, -.13)]), ink("#000", shader=lin(R(0, .15), R(.05, -.15), [mul(col, 1.2), col, d2], [0, .45, 1])))
    c.drawPath(h([(.295, .02), (.345, .0), (.345, -.075), (.3, -.09), (.285, -.03)]), ink("#b98274"))
    for v in (-.018, -.052):
        c.drawCircle(*R(.33, v), .010 * s, ink("#4a2a24"))
    c.drawPath(h([(.2, -.06), (.235, -.02), (.25, .02), (.225, -.055)]), ink("#f3e8cf"))
    c.drawPath(h([(-.03, .12), (-.055, .235), (.02, .22), (.055, .13)]), ink(mul(col, .7)))
    c.drawPath(h([(-.01, .13), (-.03, .2), (.015, .195), (.035, .135)]), ink("#8d6257"))
    if blink_ < .6:
        c.drawCircle(*R(.125, .045), .019 * s, ink("#140c09"))
        c.drawCircle(*R(.13, .051), .0075 * s, ink(eye))
    else:
        c.drawPath(poly(cr([R(.105, .045), R(.125, .036), R(.145, .045)], 4), False), ink("#140c09", 1, .008 * s))


def eyes(S, t, x, y, s, col, t0, seed=1, p=.5, t1=99):
    """Пара глаз в темноте: открываются в t0, моргают."""
    if t < t0 or t > t1:
        return
    o = min(1, eo((t - t0) / .16)) * (1 - pulse((t + seed) % 2.9, 1.2, 1.27, 1.32, 1.42)) * (1 - seg(t, t1 - .15, t1))
    S.glow(x, y, 85 * s, col, .5 * o, 2.2, p)

    def d(c):
        for k in (-1, 1):
            c.save()
            c.translate(x + k * 21 * s, y)
            c.rotate(k * 13)
            c.scale(1, max(.04, o))
            c.drawOval(skia.Rect.MakeLTRB(-12 * s, -8 * s, 12 * s, 8 * s), ink(col))
            c.drawOval(skia.Rect.MakeLTRB(-3 * s, -7 * s, 3 * s, 7 * s), ink("#1a1208"))
            c.restore()
    S.vec(d, p)


def lantern_at(c, x, y, s, a=0., on=True):
    """Фонарь висит в точке x, y и качается на угол a (градусы)."""
    c.save()
    c.translate(x, y)
    c.rotate(a)
    lantern(c, 0, 0, s, on)
    c.restore()


def flick(t, seed=0, k=.10):
    """Мерцание огня вокруг 1."""
    return 1 + k * (.5 * math.sin(t * 11 + seed) + .3 * math.sin(t * 17.3 + seed * 2) + .2 * math.sin(t * 29 + seed * 3))
