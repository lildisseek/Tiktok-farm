"""Герой и сова: гибкий риг, мимика числами, инерция шарфа и рюкзака, готовые движения."""
from eng import *

MOOD = {
    "calm": dict(smile=.15), "smile": dict(smile=.75, brow=.25), "grin": dict(smile=1, op=.35, brow=.5),
    "focus": dict(smile=-.2, bt=-.55), "wow": dict(smile=.1, op=.75, eye=1.28, brow=1), "cold": dict(smile=-.6, bt=.7, eye=.8),
    "sleep": dict(eye=0, smile=.25, bt=.15), "yawn": dict(eye=.05, op=1, brow=.8, bt=.3), "scared": dict(eye=1.25, smile=-.65, bt=.9, brow=.6), "smug": dict(smile=.8, eye=.62, bt=-.2),
}
P0 = dict(x=0., y=0., hip=(0, .61), chest=(0, 1.03), head=(.02, 1.26), tilt=0., hl=(-.12, .62), hr=(.16, .62), fl=(-.09, 0), fr=(.09, 0), al=0., ar=0.,
          kl=1, kr=1, el=-1, er=-1, smile=.15, op=0., eye=1., brow=0., bt=0., lx=0., ly=0., f=1, rot=0., sqx=1., sqy=1., back=False, pack=True, gl=None, gr=None)
PAL = {
    "forest": dict(COL),
    "island": dict(COL, coat="#f0bb48", coat2="#c98a2c", leg="#3f7f8c", leg2="#2c5d69", hat="#e2553a", hat2="#f07c55"),
    "desert": dict(COL, coat="#e9d3a4", coat2="#b9965f", leg="#8d7a5c", leg2="#64553f", hat="#3f9a94", hat2="#5cb8b0", scarf="#3f9a94", scarf2="#2c726f"),
    "snow": dict(COL, leg="#46566e", leg2="#303e54", mitt="#c9503c", mitt2="#8d3428"),
    "dig": dict(COL, mitt="#8a6a48", mitt2="#5f4730"),
    "moon": dict(COL, coat="#eef1f4", coat2="#a9b4c0", leg="#dfe5ea", leg2="#9aa7b4", boot="#5d6b78", boot2="#39444f", mitt="#e8923a", mitt2="#a9602a", pack="#cfd7de", pack2="#8794a1"),
}
SKIN = dict(island=1)                                  # короткий рукав, шорты, босиком


def mixp(a, b, u):
    """Смешать две позы."""
    if u <= 0:
        return a
    if u >= 1:
        return b
    o = {}
    for k in set(a) | set(b):
        x, y = a.get(k, P0.get(k)), b.get(k, P0.get(k))
        if k in ("kl", "kr", "el", "er", "f", "back", "pack", "gl", "gr") or x is None or y is None:
            o[k] = y if u > .5 else x
        elif np.ndim(x) or np.ndim(y):
            o[k] = tuple(np.array(x, float) * (1 - u) + np.array(y, float) * u)
        else:
            o[k] = x * (1 - u) + y * u
    return o


def pose(mood=None, **k):
    p = dict(P0)
    if mood:
        p.update(MOOD[mood])
    p.update(k)
    return p


def keys(t, *K):
    """Ключевые позы: (время, поза[, кривая])."""
    if t <= K[0][0]:
        return K[0][1]
    for a, b in zip(K, K[1:]):
        if t < b[0]:
            return mixp(a[1], b[1], (b[2] if len(b) > 2 else eio)((t - a[0]) / max(1e-6, b[0] - a[0])))
    return K[-1][1]


def blink(t, seed=1):
    """Открытость глаз 0…1: редкие моргания."""
    o = 1.
    T = 3.3
    for i in range(int(t / T) - 1, int(t / T) + 2):
        c = (i + .2 + .6 * hsh(seed, i)) * T
        o = min(o, 1 - pulse(t, c - .06, c, c + .03, c + .13))
    return o


def alive(p, t, seed=1, br=1.):
    """Дыхание, моргание, микродвижения поверх любой позы."""
    p = dict(p)
    b = math.sin(t * 2.1 + seed)
    p["chest"] = (p["chest"][0] + .003 * wob(t, seed, .3) * br, p["chest"][1] + .006 * b * br)
    p["head"] = (p["head"][0] + .005 * wob(t, seed + 2, .27) * br, p["head"][1] + .008 * math.sin(t * 2.1 + seed - .5) * br)
    p["tilt"] = p["tilt"] + 1.1 * wob(t, seed + 5, .22) * br
    p["eye"] = p["eye"] * blink(t, seed)
    return p


def walk(ph, sp=1., lean=.03, arms=1., mood="calm", bob=1., **k):
    """Шаг: ph — фаза (1 = два шага), корень двигается наружу. Длина цикла — 2*st*sp метров."""
    st = .30 * sp
    p = pose(mood, **k)

    def foot(q):
        q = q % 1
        if q < .56:                                     # опора: назад по земле
            u = q / .56
            return st * (1 - 2 * u), 0., lerp(-16, 0, clamp(u / .22)) if u < .22 else 46 * max(0, (u - .72) / .28) ** 1.5
        u = (q - .56) / .44
        e = ss(u)
        return st * (-1 + 2 * e), .115 * sp ** .5 * math.sin(math.pi * u) ** .9, lerp(46, -16, ss(u * 1.15))
    a, b = foot(ph), foot(ph + .5)
    h = .032 * bob * math.cos(4 * math.pi * (ph - .06))
    p["fr"], p["ar"] = (a[0] + .02, a[1]), a[2]
    p["fl"], p["al"] = (b[0] - .02, b[1]), b[2]
    p["hip"] = (.0, .592 + h * .8)
    p["chest"] = (lean + .012 * math.sin(4 * math.pi * ph), 1.012 + h)
    p["head"] = (lean * 1.55 + .02, 1.243 + h * .75)
    p["tilt"] = p["tilt"] + 2.0 * math.sin(4 * math.pi * ph + .8)
    s = math.sin(2 * math.pi * (ph - .03))
    if "hr" not in k:
        p["hr"] = (.05 + lean - .25 * s * arms, .665 + .045 * abs(s) + h)
    if "hl" not in k:
        p["hl"] = (.02 + lean + .25 * s * arms, .665 + .045 * abs(s) + h)
    return p


STEP = 1.07                                          # метров за цикл при sp=1 (опора 0,56 цикла)


# ---------- рисование ----------
def noodle(c, pts, rad, col, col2, lit_=(-.55, -.83), sh=.5, bend=.34):
    """Гибкая конечность через сустав: плавный изгиб, объём тенью и бликом."""
    a, b, d = (np.array(p, float) for p in pts)
    u, v = b - a, d - b
    lu, lv = max(1e-6, np.linalg.norm(u)), max(1e-6, np.linalg.norm(v))
    q0, q1 = b - u / lu * lu * bend, b + v / lv * lv * bend
    t = np.linspace(0, 1, 7)[:, None]
    P = np.concatenate([[a], (1 - t) ** 2 * q0 + 2 * t * (1 - t) * b + t * t * q1, [d]])
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    s = s / max(1e-6, s[-1])
    R_ = np.interp(s, [0, lu / (lu + lv), 1], rad)
    T = np.gradient(P, axis=0)
    T /= np.maximum(1e-6, np.linalg.norm(T, axis=1))[:, None]
    N = np.stack([-T[:, 1], T[:, 0]], 1)
    p = skia.Path()
    Z = np.concatenate([P + N * R_[:, None], (P - N * R_[:, None])[::-1]])
    p.addPath(poly(Z))
    dr = skia.PathDirection.kCW if np.sum(Z[:, 0] * np.roll(Z[:, 1], -1) - np.roll(Z[:, 0], -1) * Z[:, 1]) > 0 else skia.PathDirection.kCCW
    p.addCircle(float(a[0]), float(a[1]), rad[0], dr)
    p.addCircle(float(d[0]), float(d[1]), rad[2], dr)
    p.setFillType(skia.PathFillType.kWinding)
    for x, y, r in ((*a, rad[0]), (*d, rad[2])):
        c.drawCircle(float(x), float(y), r, ink(col))
    c.drawPath(poly(np.concatenate([P + N * R_[:, None], (P - N * R_[:, None])[::-1]])), ink(col))
    w = max(rad)
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    o = np.array(lit_) * w
    ln = poly(np.concatenate([[P[0] - T[0] * rad[0] * 1.3], P, [P[-1] + T[-1] * rad[2] * 1.3]]), False)
    c.save()
    c.translate(float(-o[0] * .95), float(-o[1] * .95))
    c.drawPath(ln, ink(col2, sh + .35, w * 1.15, blur=w * .34))
    c.restore()
    c.save()
    c.translate(float(o[0] * .62), float(o[1] * .62))
    c.drawPath(ln, ink(mul(col, 1.18), .75, w * .5, blur=w * .26))
    c.restore()
    c.restore()
    return P


def face(c, T, k, p, K):
    """Лицо в местных координатах головы, смотрит вправо."""
    q = lambda pts: blob([T(x, y) for x, y in pts])
    c.drawPath(q([(-.13, .02), (-.125, -.08), (-.05, -.155), (.05, -.165), (.125, -.12), (.15, -.03), (.145, .07), (.0, .12), (-.12, .1)]), ink("#000", shader=lin(T(.12, .1), T(-.14, -.14), [mul(K["skin"], 1.04), K["skin"], K["skin2"]], [0, .55, 1])))
    c.drawPath(q([(-.15, .06), (-.155, -.03), (-.12, -.10), (-.075, -.07), (-.085, .0), (-.05, .06), (-.09, .1)]), ink(K["hair"]))
    c.drawPath(q([(-.075, .0), (-.08, -.05), (-.05, -.075), (-.022, -.05), (-.02, .005), (-.05, .018)]), ink("#000", shader=lin(T(-.03, .02), T(-.07, -.07), [mul(K["skin"], 1.02), K["skin2"]])))
    c.drawPath(poly(cr([T(-.062, -.005), T(-.04, -.008), T(-.042, -.04), T(-.055, -.048)], 5), False), ink(mul(K["skin2"], .82), .8, .008 * k))
    c.drawCircle(*T(.015, -.075), .034 * k, ink("#ef7f64", .38, blur=.012 * k))
    c.drawCircle(*T(.128, -.07), .026 * k, ink("#ef7f64", .32, blur=.012 * k))
    ox, oy = .010 * clamp(p["lx"], -1, 1), .010 * clamp(p["ly"], -1, 1)
    e = max(0, p["eye"])
    for x, w in ((.04, 1), (.117, .82)):
        x += ox
        ey = -.012 + oy
        if e < .16:
            dn = -.014 if p["smile"] > 0 else -.004
            c.drawPath(poly(cr([T(x - .026 * w, ey), T(x, ey + dn), T(x + .026 * w, ey)], 6), False), ink("#3a2218", 1, .011 * k))
        else:
            r = .019 * (1 + .30 * max(0, e - 1) / .3)
            cx, cy = T(x, ey)
            c.drawOval(skia.Rect.MakeLTRB(cx - r * w * k, cy - r * 1.5 * e ** .8 * k, cx + r * w * k, cy + r * 1.5 * e ** .8 * k), ink("#2b1a14"))
            c.drawCircle(*T(x + .005 + ox * .3, ey + .012 * min(1, e)), .0066 * k * min(1, e + .1), ink("#ffffff"))
            c.drawCircle(*T(x - .006, ey - .012 * min(1, e)), .0030 * k, ink("#ffffff", .55))
    c.drawPath(poly(cr([T(.088 + ox * .6, -.03 + oy * .5), T(.104 + ox * .6, -.052 + oy * .5), T(.085 + ox * .6, -.058 + oy * .5)], 5), False), ink(mul(K["skin2"], .86), .95, .011 * k))
    s, op = p["smile"], clamp(p["op"])
    mx, my = .077 + ox * .5, -.103 + oy * .3
    w = .024 + .008 * abs(s)
    if op > .08:
        h = .008 + .030 * op
        m = q([(mx - w * .8, my + .006 * s), (mx, my + .006 + .3 * h), (mx + w * .8, my + .006 * s), (mx + w * .45, my - h), (mx - w * .45, my - h)])
        c.drawPath(m, ink("#6b2a20"))
        c.save()
        c.clipPath(m, skia.ClipOp.kIntersect, True)
        c.drawOval(skia.Rect.MakeLTRB(*T(mx - w * .5, my - h * .55), *T(mx + w * .5, my - h * 1.5)), ink("#d9705c"))
        c.restore()
    else:
        c.drawPath(poly(cr([T(mx - w, my + .011 * s), T(mx, my - .007 * s), T(mx + w, my + .010 * s)], 6), False), ink("#8a3f2c", 1, .011 * k))


def headgear(c, T, k, p, K, back):
    q = lambda pts: blob([T(x, y) for x, y in pts])
    hat = [(-.165, .055), (-.16, .16), (-.09, .245), (.01, .27), (.105, .235), (.16, .15), (.165, .06), (0, .085)]
    c.drawPath(q(hat), ink("#000", shader=lin(T(.12, .28), T(-.16, .02), [mul(K["hat"], 1.18), K["hat"], mul(K["hat"], .66)], [0, .5, 1])))
    c.save()
    c.clipPath(q(hat), skia.ClipOp.kIntersect, True)
    for x in np.linspace(-.13, .14, 7):
        c.drawPath(poly(cr([T(x * 1.12, .05), T(x * 1.05, .16), T(x * .45, .27)], 6), False), ink(mul(K["hat"], .6), .5, .008 * k))
    c.restore()
    fold = [(-.172, .035), (-.175, .085), (-.09, .115), (0, .122), (.09, .115), (.172, .088), (.17, .038), (.085, .058), (0, .062), (-.09, .056)]
    c.drawPath(q(fold), ink("#000", shader=lin(T(.1, .13), T(-.1, .02), [mul(K["hat2"], 1.1), K["hat2"], mul(K["hat2"], .72)], [0, .5, 1])))
    for x in np.linspace(-.155, .155, 13):
        y = .078 + .027 * (1 - (x / .165) ** 2)
        c.drawLine(*T(x, y - .030), *T(x, y + .022), ink(mul(K["hat"], .72), .7, .009 * k))


def fur(c, P, r, seed=1, col=("#f3ead9", "#cdbb9d", "#fffaf0")):
    """Меховая опушка: пушистые комки вдоль линии."""
    P = cr(P, 5, True)
    R_ = random.Random(seed)
    for z, q in ((0, 1.), (1, .82)):
        for i, (x, y) in enumerate(P):
            a, b = R_.uniform(-.3, .3) * r, R_.uniform(-.3, .3) * r
            c.drawCircle(float(x + a), float(y + b), r * q * R_.uniform(.8, 1.1), ink(col[1] if z == 0 else mix(col[0], col[2], R_.random())))
    for x, y in P:
        for _ in range(3):
            a = R_.uniform(0, 6.28)
            c.drawLine(float(x + math.cos(a) * r * .5), float(y + math.sin(a) * r * .5), float(x + math.cos(a) * r * 1.22), float(y + math.sin(a) * r * 1.22), ink(col[0], .9, r * .13))


def straw(c, T, k, back):
    """Соломенная шляпа."""
    q = lambda pts: blob([T(x, y) for x, y in pts])
    A, B_, D = "#f2d48a", "#d9ad5c", "#a87a38"
    c.drawPath(q([(-.30, .075), (-.16, .115), (.0, .12), (.17, .115), (.31, .07), (.17, .03), (0, .015), (-.17, .03)]), ink("#000", shader=lin(T(.2, .12), T(-.25, .0), [A, B_, D], [0, .55, 1])))
    c.drawPath(q([(-.155, .085), (-.14, .21), (-.07, .262), (.02, .262), (.10, .245), (.145, .19), (.155, .085), (0, .10)]), ink("#000", shader=lin(T(.1, .27), T(-.14, .08), [mul(A, 1.04), B_, D], [0, .55, 1])))
    c.drawPath(q([(-.158, .085), (-.152, .125), (0, .142), (.152, .125), (.157, .085), (0, .10)]), ink("#d5523c"))
    for i in range(9):
        x = -.27 + i * .068
        c.drawPath(poly(cr([T(x, .065 + .02 * math.cos(x * 6)), T(x * .8, .10), T(x * .52, .11)], 4), False), ink(D, .45, .006 * k))
    for y in (.16, .19, .22):
        c.drawPath(poly(cr([T(-.142 + (y - .16) * .5, y), T(0, y + .016), T(.142 - (y - .16) * .5, y)], 5), False), ink(D, .45, .006 * k))


def shemagh(c, T, k, K, t, wind, z):
    """Платок от солнца: z=0 — хвост за спиной, 1 — на голове."""
    q = lambda pts: blob([T(x, y) for x, y in pts])
    A, D = K["hat2"], mul(K["hat"], .66)
    if z == 0:
        w = wind
        s_ = lambda i: .018 * math.sin(t * (2.4 + 3 * abs(w)) - i * 1.1) * (i / 3) * (1 + abs(w) * 1.5)
        P = [(-.10, .16), (-.17, .08), (-.19 - .02 * abs(w) + s_(1), -.03), (-.22 - .10 * abs(w) + s_(2), -.14 + .05 * abs(w)), (-.25 - .20 * abs(w) + s_(3), -.25 + .12 * abs(w)), (-.13 - .16 * abs(w) + s_(3), -.27 + .11 * abs(w)), (-.06, -.15), (.03, -.12), (.04, .05)]
        c.drawPath(q(P), ink("#000", shader=lin(T(0, .1), T(-.25, -.2), [K["hat"], D])))
        return
    c.drawPath(q([(-.165, .02), (-.17, .13), (-.10, .235), (.01, .262), (.105, .228), (.158, .14), (.163, .055), (.09, .075), (0, .082), (-.07, .06), (-.10, -.02), (-.115, -.10), (-.17, -.11)]), ink("#000", shader=lin(T(.12, .28), T(-.16, .0), [mul(A, 1.16), K["hat"], D], [0, .5, 1])))
    c.drawPath(q([(-.17, .062), (-.168, .10), (0, .128), (.165, .10), (.166, .058), (0, .088)]), ink("#e9d3a4"))
    c.drawPath(poly(cr([T(-.168, .08), T(0, .108), T(.166, .078)], 6), False), ink("#8a6a40", .8, .009 * k))
    for a, b in (((-.12, .13), (-.06, .22)), ((-.02, .14), (.01, .24)), ((.08, .13), (.08, .21))):
        c.drawPath(poly(cr([T(*a), T((a[0] + b[0]) / 2 - .012, (a[1] + b[1]) / 2), T(*b)], 4), False), ink(D, .6, .009 * k))


def helmet(c, T, k):
    """Стеклянный шлем скафандра."""
    x, y = T(.0, .035)
    r = .262 * k
    c.drawCircle(x, y, r, ink("#bfe3f5", .13))
    c.drawCircle(x, y, r, ink("#000", shader=radg((x, y), r, ["#ffffff"] * 3, [0, .80, 1], [0, .02, .42])))
    c.drawCircle(x, y, r, ink("#e9f4fa", .95, .016 * k))
    c.drawArc(skia.Rect.MakeLTRB(x - r * .8, y - r * .8, x + r * .8, y + r * .8), 196, 52, False, ink("#ffffff", .75, .030 * k))
    c.drawArc(skia.Rect.MakeLTRB(x - r * .8, y - r * .8, x + r * .8, y + r * .8), 256, 11, False, ink("#ffffff", .75, .030 * k))
    c.drawArc(skia.Rect.MakeLTRB(x - r * .86, y - r * .86, x + r * .86, y + r * .86), 20, 60, False, ink("#ffffff", .25, .02 * k))


def gear(c, T, k, p, K, back, fit, t, wind):
    if fit == "island":
        straw(c, T, k, back)
    elif fit == "desert":
        if back:
            shemagh(c, T, k, K, t, wind, 0)
        shemagh(c, T, k, K, t, wind, 1)
    else:
        headgear(c, T, k, p, K, back)


def brows(c, T, k, p, K):
    q = lambda pts: blob([T(x, y) for x, y in pts])
    c.drawPath(q([(-.03, .06), (.0, .026), (.03, .058)]), ink(K["hair"]))
    c.drawPath(q([(.012, .06), (.05, .034), (.07, .058)]), ink(mul(K["hair"], 1.18)))
    by = .043 + .016 * p["brow"] + .006 * clamp(p["ly"], -1, 1)
    ox = .008 * clamp(p["lx"], -1, 1)
    for x, s in ((.04, 1), (.117, -1)):
        d = .012 * p["bt"] * s
        c.drawPath(poly(cr([T(x + ox - .026, by - d), T(x + ox, by + .007), T(x + ox + .026, by + d)], 5), False), ink(mul(K["hair"], .8), 1, .011 * k))


def draw(c, t, fn, k, fit="forest", tools=None, scarf=True, wind=0., over=None):
    """Герой в момент t. fn(t) → поза с корнем x, y (пиксели, точка опоры). tools(c, side, hand, ang, k) рисует предмет в руке; over(c, T, B, p) — поверх куртки."""
    p = {**P0, **fn(t)}
    K = PAL.get(fit, COL)
    lag = [{**P0, **fn(t - d)} for d in (.06, .12, .18, .24)] if scarf or not p["back"] else [p] * 4
    x, y, f = p["x"], p["y"], p["f"]
    c.save()
    c.translate(x, y)
    if p["rot"]:
        c.rotate(p["rot"])
    c.scale(p["sqx"], p["sqy"])
    T = lambda a, b: (f * a * k, -b * k)
    A2 = lambda v: np.array(v, float)
    hip, ch = A2(p["hip"]), A2(p["chest"])
    ax = ch - hip
    L = max(1e-6, np.linalg.norm(ax))
    ax = ax / L
    h0 = ax * .7 + np.array([0, .3])
    h0 /= np.linalg.norm(h0)
    mid = hip + h0 * L * .5
    # позвоночник: дуга от таза к груди
    hem = (A2(lag[1]["hip"]) * [k, k] + [f * lag[1]["x"], 0] - A2(p["hip"]) * [k, k] - [f * x, 0]) / k
    hem = np.clip(hem, -.05, .05)

    def spine(b):
        if b <= 0:
            return hip + h0 * b, h0
        if b >= L:
            d = ch - mid
            d = d / np.linalg.norm(d)
            return ch + d * (b - L), d
        u = b / L
        P_ = (1 - u) ** 2 * hip + 2 * u * (1 - u) * mid + u * u * ch
        d = 2 * (1 - u) * (mid - hip) + 2 * u * (ch - mid)
        return P_, d / np.linalg.norm(d)

    def B(a, b):
        o, d = spine(b)
        w = max(0, (.10 - b) / .25)
        return T(*(o + np.array([d[1], -d[0]]) * a + hem * w))
    back, pk = p["back"], p["pack"]
    bare = fit == "island"

    def leg(foot, ang, off, side, col, col2):
        o = A2(foot)
        a = math.radians(-ang)
        ank = o + np.array([math.sin(a) * -.03, .075 + .02 * abs(math.sin(a))]) + (np.array([.10, 0]) - np.array([.10 * math.cos(a), .10 * math.sin(a)]) if ang > 0 else 0)
        kn, ft = ik(hip + np.array([ax[1], -ax[0]]) * off, ank, .275, .265, side)
        hp = hip + np.array([ax[1], -ax[0]]) * off
        if bare:                                       # шорты: голень открыта
            near_ = col == K["leg"]
            noodle(c, [T(*hp), T(*kn), T(*ft)], [.080 * k, .064 * k, .046 * k], K["skin"] if near_ else K["skin2"], K["skin2"] if near_ else mul(K["skin2"], .8))
            noodle(c, [T(*hp), T(*(hp + (kn - hp) * .55)), T(*(kn - (kn - hp) * .06))], [.096 * k, .090 * k, .090 * k], col, col2)
        else:
            noodle(c, [T(*hp), T(*kn), T(*ft)], [.096 * k, .080 * k, .064 * k], col, col2)
        b = [(-.075, .115), (-.085, .0), (.0, -.012), (.11, -.012), (.135, .035), (.07, .075), (.055, .125)]
        if back:
            b = [(-.07, .13), (-.075, .0), (0, -.012), (.075, .0), (.07, .13)]
        piv = np.array([.10 if ang > 0 else -.07, 0]) if not back else np.zeros(2)
        R = lambda u, v: T(*(o + piv + np.array([(u - piv[0]) * math.cos(a) - v * math.sin(a), (u - piv[0]) * math.sin(a) + v * math.cos(a)])))
        if bare:
            b = [(-.06, .10), (-.075, .01), (.0, -.012), (.105, -.012), (.12, .02), (.06, .055), (.045, .11)] if not back else [(-.05, .11), (-.055, .0), (0, -.012), (.055, .0), (.05, .11)]
        bt, bt2 = (K["skin"], K["skin2"]) if bare else (K["boot"], K["boot2"])
        c.drawPath(blob([R(*z) for z in b]), ink("#000", shader=lin(R(.1, .12), R(-.08, 0), [mul(bt, 1.15 if not bare else 1.04), bt, bt2])))
        if bare:
            return
        c.drawPath(poly(cr([R(-.085, .004), R(.02, -.008), R(.125 if not back else .075, .008)], 6), False), ink("#2a1710", 1, .018 * k))
        if not back:
            c.drawPath(poly(cr([R(-.078, .098), R(-.01, .092), R(.058, .104)], 6), False), ink(mul(K["boot"], 1.3), .9, .022 * k))

    def shoulder(off):
        o, d = spine(L * .94)
        return o + np.array([d[1], -d[0]]) * off

    def arm(hand, off, side, far, which):
        s = shoulder(off)
        e, h = ik(s, hand, .235, .235, side)
        col, col2 = (mul(K["coat"], .8), mul(K["coat2"], .8)) if far else (K["coat"], K["coat2"])
        if not far and not back:
            c.save()
            c.clipPath(body, skia.ClipOp.kIntersect, True)
            c.drawPath(poly([T(*s), T(*e), T(*h)], False), ink("#4a2608", .34, .17 * k, blur=.03 * k))
            c.restore()
        d = (h - e) / max(1e-6, np.linalg.norm(h - e))
        nn = np.array([-d[1], d[0]]) * (1 if f * d[0] >= 0 or True else -1)
        sk = K["skin"] if not far else K["skin2"]
        s2_ = K["skin2"]
        if "mitt" in K:
            sk, s2_ = (K["mitt"], K["mitt2"]) if not far else (mul(K["mitt"], .8), mul(K["mitt2"], .8))
        ang = math.atan2(-d[1] * 1, f * d[0])
        if tools:
            tools(c, which, T(*h), ang, k, 0)
        cap(c, T(*(h - d * .02 + nn * .02)), T(*(h + d * .012 + nn * .060)), .02 * k, .017 * k, sk, s2_)
        z_ = 1.18 if "mitt" in K else 1
        cap(c, T(*(h - d * .02)), T(*(h + d * .022)), .05 * z_ * k, .045 * z_ * k, sk, s2_)
        w = e + d * .188
        if bare:
            noodle(c, [T(*s), T(*e), T(*h)], [.066 * k, .054 * k, .044 * k], K["skin"] if not far else mul(K["skin2"], .95), K["skin2"])
            g_ = s + (e - s) * .72
            noodle(c, [T(*s), T(*((s + g_) / 2)), T(*g_)], [.080 * k, .078 * k, .082 * k], col, col2)
            if tools:
                tools(c, which, T(*h), ang, k, 1)
            return
        noodle(c, [T(*s), T(*e), T(*w)], [.078 * k, .067 * k, .058 * k], col, col2)
        cf = [T(*(w + nn * .062)), T(*(w + d * .035 + nn * .062)), T(*(w + d * .035 - nn * .062)), T(*(w - nn * .062))]
        c.drawPath(poly(cf), ink("#000", 1, .012 * k, shader=lin(cf[0], cf[3], [col2, mul(col2, .72)])))
        c.drawPath(poly(cf), ink("#000", shader=lin(cf[0], cf[3], [col2, mul(col2, .72)])))
        if tools:
            tools(c, which, T(*h), ang, k, 1)

    body = blob([B(-.17, .43), B(-.185, .3), B(-.205, .08), B(-.215, -.10), B(0, -.13), B(.215, -.10), B(.205, .08), B(.185, .3), B(.165, .43), B(.07, .49), B(-.07, .49)])
    # инерция рюкзака и головы
    dy = clamp((lag[1]["y"] - lag[1]["hip"][1] * k - (y - p["hip"][1] * k)) / k * .8, -.05, .05)
    if back:
        leg(p["fl"], p["al"], -.085, -.2, K["leg"], K["leg2"])
        leg(p["fr"], p["ar"], .085, .2, K["leg"], K["leg2"])
    else:
        leg(p["fl"], p["al"], -.03, p["kl"], K["leg2"], mul(K["leg2"], .75))
        if pk:
            Q = lambda a, b: B(a, b - dy)
            c.drawPath(blob([Q(-.14, .42), Q(-.30, .41), Q(-.365, .28), Q(-.36, .04), Q(-.28, -.03), Q(-.14, 0)]), ink("#000", shader=lin(Q(-.36, .4), Q(-.2, 0), [mul(K["pack"], 1.12), K["pack"], K["pack2"]])))
            Q2 = lambda a, b: B(a, b - dy * 1.7)
            c.drawPath(blob([Q2(-.17, .47), Q2(-.36, .47), Q2(-.385, .425), Q2(-.36, .38), Q2(-.17, .385)]), ink("#000", shader=lin(Q2(-.3, .48), Q2(-.3, .38), ["#c25b45", "#8d3a2b"])))
            c.drawPath(poly([Q(-.33, .16), Q(-.2, .16)], False), ink(K["pack2"], 1, .016 * k))
            c.drawPath(blob([Q(-.345, .19), Q(-.22, .19), Q(-.22, .06), Q(-.335, .05)]), ink(mul(K["pack"], .92)))
        arm(p["hl"], .10, p["el"], True, "l")
        leg(p["fr"], p["ar"], .05, p["kr"], K["leg"], K["leg2"])
    c.drawPath(blob([B(-.17, .37), B(-.2, .47), B(-.1, .55), B(.1, .55), B(.17, .46), B(.12, .38)]), ink(K["coat2"]))
    c.drawPath(body, ink("#000", shader=lin(B(.2, .5) if not back else B(-.2, .5), B(-.2, -.1) if not back else B(.2, -.1), [mul(K["coat"], 1.10), K["coat"], K["coat2"]], [0, .5, 1])))
    c.save()
    c.clipPath(body, skia.ClipOp.kIntersect, True)
    c.drawPath(poly(cr([B(-.225, -.055), B(0, -.085), B(.225, -.055)], 8), False), ink(K["coat2"], .9, .06 * k, cap="b"))
    if not back:
        c.drawPath(poly(cr([B(.075, .5), B(.10, .2), B(.085, -.12)], 8), False), ink(mul(K["coat2"], .8), .9, .012 * k))
        c.drawPath(poly(cr([B(-.08, .1), B(-.02, .085), B(.045, .1)], 6), False), ink(mul(K["coat2"], .8), .8, .014 * k))
        c.drawPath(poly(cr([B(.13, .1), B(.17, .088), B(.21, .1)], 6), False), ink(mul(K["coat2"], .8), .8, .014 * k))
    for a, b0, b1 in ((-.13, .02, .13), (-.05, -.02, .06), (.15, .18, .28)):
        c.drawPath(poly(cr([B(a, b0), B(a + .02, (b0 + b1) / 2), B(a + .008, b1)], 5), False), ink(K["coat2"], .55, .012 * k))
    c.restore()
    if back and pk:
        Q = lambda a, b: B(a, b - dy)
        c.drawPath(blob([Q(-.145, .40), Q(-.15, .05), Q(-.09, .0), Q(.09, .0), Q(.15, .05), Q(.145, .40), Q(0, .43)]), ink("#000", shader=lin(Q(-.15, .4), Q(.15, 0), [mul(K["pack"], 1.15), K["pack"], K["pack2"]])))
        c.drawPath(blob([Q(-.1, .2), Q(-.1, .05), Q(.1, .05), Q(.1, .2)]), ink(mul(K["pack"], .85)))
        c.drawPath(blob([Q(-.19, .475), Q(-.195, .4), Q(0, .385), Q(.195, .4), Q(.19, .475), Q(0, .49)]), ink("#000", shader=lin(Q(0, .49), Q(0, .38), ["#cc6550", "#8d3a2b"])))
        for a in (-.1, .1):
            c.drawLine(*Q(a, .49), *Q(a, .33), ink(K["pack2"], 1, .02 * k))
    if over:
        over(c, T, B, p, 0)
    if fit == "snow":                                  # меховой капюшон за шеей
        fur(c, [B(-.20, .50), B(-.12, .60), B(0, .62), B(.12, .60), B(.18, .50), B(.10, .42), B(-.10, .42)], .052 * k, 3)
    if fit == "moon":
        c.drawPath(blob([B(-.17, .43), B(-.17, .50), B(0, .53), B(.17, .50), B(.17, .43), B(0, .40)]), ink("#000", shader=lin(B(.1, .53), B(-.1, .40), ["#f6a44a", "#d0762a", "#8d4d1c"])))
        if not back:
            c.drawPath(blob([B(.02, .30), B(.02, .16), B(.15, .16), B(.15, .30)]), ink("#5d6b78"))
            for j, z_ in enumerate(("#7fe08a", "#ffd35e", "#f2705a")):
                c.drawCircle(*B(.05 + .035 * j, .245), .011 * k, ink(z_))
            c.drawLine(*B(.04, .195), *B(.13, .195), ink("#a9b4c0", 1, .012 * k))
    # шарф: петля и хвост с запаздыванием
    if scarf and fit not in ("moon", "island"):
        c.drawPath(blob([B(-.125, .455), B(-.13, .52), B(0, .555), B(.13, .52), B(.135, .455), B(0, .425)]), ink("#000", shader=lin(B(.1, .55), B(-.1, .43), [mul(K["scarf"], 1.15), K["scarf"], K["scarf2"]])))
        if not back:
            n0 = A2(B(.035, .45))
            W_ = []
            for i in range(5):
                q = lag[min(3, i - 1)] if i else p
                o = np.array([(q["x"] - x) + f * (q["chest"][0] - p["chest"][0]) * k, (q["y"] - y) - (q["chest"][1] - p["chest"][1]) * k]) * (.75 if i else 0)
                m = np.linalg.norm(o)
                if m > .16 * k:
                    o *= .16 * k / m
                wv = math.sin(t * (2.2 + 3.5 * abs(wind)) - i * .9) * (.006 + .02 * abs(wind)) * i
                W_.append(n0 + np.array([(-f * .012 * i + wind * .045 * i + wv) * k, (.056 * i - abs(wind) * .018 * i) * k]) + o)
            P_ = cr(W_, 5)
            u = np.linspace(0, 1, len(P_))
            tg = np.gradient(P_, axis=0)
            tg /= np.maximum(1e-6, np.linalg.norm(tg, axis=1))[:, None]
            nn = np.stack([-tg[:, 1], tg[:, 0]], 1) * ((.036 + .010 * u) * k)[:, None]
            c.drawPath(poly(np.concatenate([P_ + nn, (P_ - nn)[::-1]])), ink("#000", shader=lin(P_[0] + nn[0] * 1.2, P_[0] - nn[0] * 1.2, [K["scarf2"], K["scarf"]])))
            for z in (-3, -5):
                c.drawLine(*map(float, P_[z] + nn[z]), *map(float, P_[z] - nn[z]), ink(mul(K["scarf"], 1.35), .8, .010 * k))
            for j in range(5):
                e = P_[-1] + nn[-1] * (j / 2 - 1) * .85
                c.drawLine(*map(float, e), *map(float, e + tg[-1] * .022 * k), ink(K["scarf2"], 1, .010 * k))
    hx, hy = p["head"]
    a = math.radians(p["tilt"])
    HT = lambda u, v: T(hx + u * math.cos(a) - v * math.sin(a), hy + u * math.sin(a) + v * math.cos(a))
    if back:
        for s in (-1, 1):
            c.drawCircle(*HT(s * .135, -.055), .03 * k, ink(K["skin2"]))
        q = lambda pts: blob([HT(u, v) for u, v in pts])
        c.drawPath(q([(-.13, .0), (-.115, -.09), (-.05, -.125), (0, -.115), (.05, -.125), (.115, -.09), (.13, .0), (.1, .06), (-.1, .06)]), ink("#000", shader=lin(HT(-.1, 0), HT(.1, -.1), [mul(K["hair"], 1.25), K["hair"]])))
        gear(c, lambda u, v: HT(u, v - .065), k, p, K, True, fit, t, wind)
        if fit == "moon":
            helmet(c, lambda u, v: HT(u, v - .02), k)
        arm(p["hl"], -.155, -1, False, "l")
        arm(p["hr"], .155, 1, False, "r")
    else:
        if fit == "desert":
            shemagh(c, HT, k, K, t, wind, 0)
        face(c, HT, k, p, K)
        gear(c, HT, k, p, K, False, fit, t, wind)
        brows(c, HT, k, p, K)
        if fit == "moon":
            helmet(c, HT, k)
        arm(p["hr"], -.03, p["er"], False, "r")
    if over:
        over(c, T, B, p, 1)
    c.restore()


def contact(S, x, y, w, k=.4, p=1.):
    """Тень-опора под ногами."""
    S.vec(lambda c: c.drawOval(skia.Rect.MakeLTRB(x - w, y - w * .16, x + w, y + w * .20), ink("#05080c", k, blur=w * .16)), p)


# ---------- предметы ----------
def hammer(c, h, a, k, head=1):
    """h — кисть (px), a — угол рукояти."""
    h = np.array(h, float)
    d = np.array([math.cos(a), math.sin(a)])
    n = np.array([-d[1], d[0]])
    e = h + d * .25 * k
    c.drawLine(*map(float, h - d * .06 * k), *map(float, e), ink("#5a3820", 1, .046 * k))
    c.drawLine(*map(float, h - d * .06 * k), *map(float, e), ink("#c98f55", 1, .030 * k))
    q = [e + n * .10 * k * head + d * .038 * k, e - n * .09 * k * head + d * .038 * k, e - n * .09 * k * head - d * .038 * k, e + n * .10 * k * head - d * .038 * k]
    c.drawPath(poly(q), ink("#6b7880", 1, 4))
    c.drawPath(poly(q), ink("#000", shader=lin(q[0], q[3], ["#d5dde1", "#7f8c94"])))


# ---------- сова ----------
OWL = ("#8d6a4b", "#5c412c", "#e2cba4")


def owl(c, x, y, s, look=(0, 0), lid=.42, f=1, sleep=0., wing=0., turn=0., tilt=0., sq=1., col=OWL, legs=True, wear=None, flap=None):
    """Сова: x, y — лапы, s — рост; sleep 0…1 закрывает глаза; wing 0…1 поднимает крылья; turn −1…1 — поворот головы; sq — сжатие."""
    c.save()
    c.translate(x, y)
    c.scale(1 / math.sqrt(sq) if sq > 0 else 1, sq)
    T = lambda a, b: (f * a * s, -b * s)
    q = lambda p: blob([T(*z) for z in p])
    c.drawPath(q([(-.05, .02), (-.16, -.16), (-.06, -.2), (.04, .02)]), ink(col[1]))

    def wing_(d, w):
        an = math.radians(w * 112)
        o = np.array([d * .24, .55])
        R = lambda u, v: T(*(o + np.array([(u - o[0]) * math.cos(an * d) - (v - o[1]) * math.sin(an * d), (u - o[0]) * math.sin(an * d) + (v - o[1]) * math.cos(an * d)]) * (1 + .28 * w)))
        c.drawPath(blob([R(*z) for z in [(d * .25, .56), (d * .345, .42), (d * .33, .18), (d * .22, .04), (d * .17, .22), (d * .19, .45)]]), ink("#000", shader=lin(R(d * .2, .55), R(d * .3, .05), [col[0], col[1]])))
        for j in range(3):
            c.drawPath(poly(cr([R(d * .2, .34 - j * .09), R(d * .26, .28 - j * .09), R(d * .32, .33 - j * .09)], 4), False), ink(mul(col[1], .7), .7, s * .012))
    wl, wr = (wing, wing) if np.ndim(wing) == 0 else wing
    if wl > .25:
        wing_(-1, wl)
    if wr > .25:
        wing_(1, wr)
    b = q([(-.27, .1), (-.32, .4), (-.29, .72), (-.20, .86), (0, .90), (.20, .86), (.29, .72), (.32, .4), (.27, .1), (0, .0)])
    c.drawPath(b, ink("#000", shader=lin(T(-.3, .9), T(.3, .05), [mul(col[0], 1.2), col[0], col[1]], [0, .45, 1])))
    c.save()
    c.clipPath(b, skia.ClipOp.kIntersect, True)
    c.drawPath(q([(-.19, .02), (-.21, .3), (-.13, .5), (0, .54), (.13, .5), (.21, .3), (.19, .02)]), ink(col[2]))
    for j in range(5):
        for i in range(-3, 4):
            p = T((i + .5 * (j % 2)) * .075, .1 + j * .09)
            c.drawPath(poly(cr([(p[0] - s * .025, p[1] - s * .012), (p[0], p[1] + s * .016), (p[0] + s * .025, p[1] - s * .012)], 4), False), ink(col[0], .85, s * .014))
    c.restore()
    if wl <= .25:
        wing_(-1, wl)
    if wr <= .25:
        wing_(1, wr)
    if wear:
        wear(c, T, s, 0)
    # голова отдельно: поворот и наклон
    c.save()
    c.translate(*T(0, .66))
    c.rotate(tilt * f)
    c.translate(*(-v for v in T(0, .66)))
    hd = q([(-.29, .62), (-.33, .97), (-.16, .92), (0, .95), (.16, .92), (.33, .97), (.29, .62), (.16, .50), (0, .48), (-.16, .50)])
    c.drawPath(hd, ink("#000", shader=lin(T(-.3, .95), T(.3, .5), [mul(col[0], 1.22), col[0], mul(col[1], 1.12)], [0, .5, 1])))
    for d in (-1, 1):
        ex = d * .135 * (1 - .12 * abs(turn)) + turn * .085
        w = 1 - .30 * max(0, -d * turn)
        e = T(ex, .69)
        c.save()
        c.translate(*e)
        c.scale(w, 1)
        c.drawCircle(0, 0, s * .165, ink(mul(col[2], 1.03)))
        for a in np.linspace(0, 6.28, 14):
            c.drawLine(math.cos(a) * s * .115, math.sin(a) * s * .115, math.cos(a) * s * .155, math.sin(a) * s * .155, ink(col[0], .5, s * .012))
        L_ = max(lid, sleep)
        if L_ >= .96:
            c.drawPath(poly(cr([(-s * .09, 0), (0, s * .05), (s * .09, 0)], 6), False), ink("#3a2418", 1, s * .026))
        else:
            c.drawCircle(0, 0, s * .108, ink("#f2a93b"))
            px, py = f * look[0] * s * .036, -look[1] * s * .036
            c.drawCircle(px, py, s * .07, ink("#1c120d"))
            c.drawCircle(px - s * .024, py - s * .026, s * .021, ink("#ffffff"))
            if L_ > .01:
                c.save()
                z = skia.Path()
                z.addCircle(0, 0, s * .114)
                c.clipPath(z, skia.ClipOp.kIntersect, True)
                c.rotate(d * f * 9 * (1 - sleep))
                yy = -s * .114 + s * .228 * L_
                c.drawRect(skia.Rect.MakeLTRB(-s * .2, -s * .2, s * .2, yy), ink(mul(col[0], .92)))
                c.drawLine(-s * .2, yy, s * .2, yy, ink(col[1], 1, s * .018))
                c.restore()
        c.restore()
    bx = turn * .10
    c.drawPath(q([(bx - .045, .66), (bx, .68), (bx + .045, .66), (bx + .012 * turn, .555)]), ink("#e08a2e"))
    if wear:
        wear(c, T, s, 1)
    c.restore()
    if legs:
        for d in (-.1, .1):
            for t in (-.035, 0, .035):
                c.drawLine(*T(d, .03), *T(d + t, -.035), ink("#d98a35", 1, s * .028))
    c.restore()


def owl_blink(t, seed=2):
    """Веко: 0 открыто, 1 закрыто."""
    return 1 - blink(t * .8, seed + 9)


def owl_fly(c, x, y, s, ph, rot=0, col=OWL, look=(0, 0), wear=None):
    """Сова в полёте анфас: крылья машут, ph — фаза взмаха."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    up = math.sin(6.283 * ph)
    for d in (-1, 1):
        T = lambda a, b: (d * a * s, -b * s)
        k = .5 * up
        w = [(.18, .20), (.45, .28 + k * .5), (.85, .20 + k * 1.1), (1.05, .02 + k * 1.3), (.86, -.04 + k * 1.0), (.66, -.08 + k * .75), (.48, -.12 + k * .5), (.2, -.12)]
        c.drawPath(blob([T(*z) for z in w]), ink("#000", shader=lin(T(.2, .2), T(1, k), [mul(col[0], 1.1), col[1]])))
        for j in range(4):
            a = .40 + j * .15
            c.drawPath(poly(cr([T(a, .16 + k * a * .9), T(a + .05, .02 + k * a * .95), T(a + .03, -.08 + k * a * .9)], 4), False), ink(mul(col[1], .75), .7, s * .014))
    c.translate(0, s * (.45 - .05 * up))
    owl(c, 0, 0, s, look=look, lid=.15, legs=False, col=col, wear=wear)
    c.restore()
