"""Общие заготовки планов для серий 2–10: титул, чертёж, макет, снег, вода, земля, огонь, сон."""
from plan import *
import script
import eng
from eng import _q, _fx
from draft import L_, INK, HOT
from props import rect, bolt, window, lantern, COL, cap, ladder

BB, BR = "BalsamiqSans-Bold", "BalsamiqSans-Regular"


def mk(num, slug, title, music=None, cover=None, **grade):
    F = Film(num, slug, title)
    F.text = script.text(num)
    F.grade = {**dict(vig=.40, sat=1.08, bloom=.45, bth=.66), **grade}
    F.music = music or {}
    F.cover = cover
    return F


def cam_move(t, d, a, b, e=ss, sh=1.0, seed=0):
    """Плавный ход камеры от a к b (x, y, z, r) за план плюс лёгкое дыхание руки."""
    u = e(clamp(t / d))
    v = [lerp(p, q, u) for p, q in zip(a, b)]
    return Cam2(v[0] + 5 * sh * wob(t, seed + 1, .13), v[1] + 6 * sh * wob(t, seed + 2, .11), v[2], v[3] + .16 * sh * wob(t, seed + 3, .09))


# ---------- герой ----------
def man(S, t, fn, k, L, fit="forest", tools=None, over=None, under=None, sh=.35, wind=0., pad=(1.15, 1.75, 1.15, .30), scarf=True, gy=None):
    p = {**P0, **fn(t)}
    x, y = p["x"], p["y"]
    if sh:
        contact(S, x, (gy if gy is not None else y) + 4, .27 * k, sh)

    def d(c):
        if under:
            under(c, p)
        draw(c, t, fn, k, fit=fit, tools=tools, scarf=scarf, wind=wind)
        if over:
            over(c, p)
    S.dyn(d, L, (x - pad[0] * k, y - pad[1] * k, x + pad[2] * k, y + pad[3] * k))
    return p


def hand(p, k, w="hr"):
    return np.array([p["x"] + p["f"] * p[w][0] * k, p["y"] - p[w][1] * k])


E_WALK = lambda x: eo(x, 1.35)


def walkto(t, x0, x1, t0, t1, y, k, sp=.95, mood="calm", e=E_WALK, **kw):
    """Пройти от x0 к x1 без проскальзывания ног."""
    u = seg(t, t0, t1, e)
    p = dict(walk(abs(x1 - x0) / k / (STEP * sp) * u + .06, sp, mood=mood, **kw))
    p["x"], p["y"], p["f"] = lerp(x0, x1, u), y, 1 if x1 >= x0 else -1
    return p


def steps(E, name, x0, x1, t0, t1, k, sp=.95, gain=-14, e=E_WALK, pan=None):
    d = abs(x1 - x0) / k / (STEP * sp)
    i = 0
    for x in np.arange(max(t0, 0), min(t1, E.d), .01):
        u = seg(x, t0, t1, e)
        if d * u * 2 >= i + .3:
            if x > .02:
                E.sfx(name, float(x), gain, pan=pan if pan is not None else (lerp(x0, x1, u) - 540) / 900)
            i = int(d * u * 2 - .3) + 1


def crossing(fn, lo, a, b):
    """Момент, когда fn(t) впервые ≥ lo на [a, b]."""
    for x in np.arange(a, b, .01):
        if fn(x) >= lo:
            return float(x)
    return None


# ---------- титул и карточки ----------
def title_over(sub, t1=2.35, y=352, col="#fff3d6"):
    def over(c, t):
        if t > t1 + .55:
            return
        a = min(1, .25 + t / .25) * (1 - seg(t, t1, t1 + .45))
        f = font("Rubik", 108, 900)
        dy = 60 * seg(t, t1, t1 + .55, ei)
        for i, s in enumerate(("ДОЖИТЬ", "ДО УТРА")):
            u = eo((t + .25 - i * .1) / .5)
            c.save()
            c.translate(W / 2, y + i * 112 + 26 * (1 - u) - dy)
            q = 1.0 + .03 * t
            c.scale(q, q)
            text(c, s, 0, 0, f, col, a, sh=(0, 7, "#000", .75 * a, 18))
            c.restore()
        text(c, sub, W / 2, y + 180 - dy, font(BB, 46), "#ffc85a", a * seg(t, .15, .5), sh=(0, 3, "#000", .8 * a, 9))
    return over


def card(c, x, y, w, h, t, t0, t1, fn, title=None, grid=40, col="#123a6e"):
    """Синяя карточка-врезка: выскакивает в t0, гаснет к t1. fn(c) рисует в координатах 0…w, 0…h."""
    if t < t0 or t > t1:
        return
    v = spring(t - t0, 2.2, .6)
    a = min(1, (t - t0) / .15) * (1 - seg(t, t1 - .25, t1))
    c.save()
    c.translate(x + w / 2, y + h / 2)
    c.scale(.7 + .3 * v, .7 + .3 * v)
    c.translate(-w / 2, -h / 2)
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))
    r = skia.RRect.MakeRectXY(skia.Rect.MakeWH(w, h), 26, 26)
    c.drawRRect(r, ink("#04101f", .45, blur=16))
    c.drawRRect(r, ink("#000", .97, shader=lin((0, 0), (0, h), [mul(col, 1.18), col, mul(col, .82)])))
    c.save()
    c.clipRRect(r, skia.ClipOp.kIntersect, True)
    for i in range(1, int(w / grid) + 1):
        c.drawLine(i * grid, 0, i * grid, h, ink(INK, .07, 1))
    for i in range(1, int(h / grid) + 1):
        c.drawLine(0, i * grid, w, i * grid, ink(INK, .07, 1))
    fn(c)
    c.restore()
    c.drawRRect(r, ink(INK, .92, 3.4))
    if title:
        text(c, title, w / 2, 48, font(BB, 40), "#ffffff")
    if a < 1:
        c.restore()
    c.restore()


def arrow(c, P, u=1., w=9, col=HOT, a=1., hd=2.6, out=True, dash=None):
    """Стрелка по кривой P, u — насколько выросла."""
    if u <= .02 or a <= .01:
        return
    P = cr([tuple(p) for p in P], 10) if len(P) > 2 else np.array(P, float)
    if len(P) == 2:
        P = np.linspace(P[0], P[1], 12)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    L = s[-1] * min(1, u)
    n = max(2, int(np.searchsorted(s, L)))
    Q = P[:n]
    e = np.array([np.interp(L, s, P[:, 0]), np.interp(L, s, P[:, 1])])
    j = max(0, n - 4)
    d = e - P[j]
    d = d / max(1e-6, np.linalg.norm(d))
    m = np.array([-d[1], d[0]])
    b = e - d * w * hd
    Q = np.concatenate([Q[np.linalg.norm(Q - e, axis=1) > w * hd * .8], [b]]) if len(Q) else np.array([b, e])
    hp = poly([e + d * w * .6, b + m * w * hd * .62, b - m * w * hd * .62])
    if len(Q) < 2:
        Q = np.array([b - d * 2, b])
    ln = poly(Q, False)
    if out:
        c.drawPath(ln, ink("#0b1d36", .55 * a, w + 7))
        c.drawPath(hp, ink("#0b1d36", .55 * a, 7))
    c.drawPath(ln, ink(col, a, w, dash=dash))
    c.drawPath(hp, ink(col, a))


def tag(c, s, x, y, t, t0, t1=99, size=50, col="#ffffff", bg="#0c2a52", al="c"):
    """Плашка с надписью: пружиной появляется и гаснет."""
    if t < t0 or t > t1:
        return
    v = spring(t - t0, 2.4, .5)
    a = min(1, (t - t0) / .1) * (1 - seg(t, t1 - .25, t1))
    f = font(BB, size)
    w = f.measureText(s)
    x0 = {"c": x, "l": x + w / 2 + 24, "r": x - w / 2 - 24}[al]
    c.save()
    c.translate(x0, y)
    c.scale(.5 + .5 * v, .5 + .5 * v)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w / 2 - 24, -size * .78, w / 2 + 24, size * .52), size * .5, size * .5)
    c.drawRRect(r, ink("#04101f", .35 * a, blur=9))
    c.drawRRect(r, ink(bg, .92 * a))
    c.drawRRect(r, ink(INK, .9 * a, 2.6))
    text(c, s, 0, size * .24, f, col, a)
    c.restore()


def cross(c, x, y, r, t, t0, col="#ff6a50", w=13):
    """Красный крест рисуется в два штриха."""
    for i, (p, q) in enumerate((((-1, -1), (1, 1)), ((1, -1), (-1, 1)))):
        u = seg(t, t0 + i * .13, t0 + i * .13 + .15, eo)
        if u > 0:
            a, b = np.array([x + p[0] * r, y + p[1] * r]), np.array([x + q[0] * r, y + q[1] * r])
            c.drawPath(poly([a, a + (b - a) * u], False), ink("#0b1d36", .5, w + 8))
            c.drawPath(poly([a, a + (b - a) * u], False), ink(col, 1, w))


def tick_(c, x, y, r, t, t0, col="#8fe08a", w=13):
    u = seg(t, t0, t0 + .28, eo)
    if u > 0:
        P = np.array([(x - r, y), (x - r * .3, y + r * .7), (x + r, y - r * .8)])
        s = np.linspace(0, 1, 20)
        q = np.array([P[0] + (P[1] - P[0]) * min(1, v / .36) if v < .36 else P[1] + (P[2] - P[1]) * (v - .36) / .64 for v in s[:max(2, int(20 * u))]])
        c.drawPath(poly(q, False), ink("#0b1d36", .5, w + 8))
        c.drawPath(poly(q, False), ink(col, 1, w))


# ---------- чертёж ----------
def blueprint_scene(E, lines, dims, title, view="вид спереди", a=.25, b=None, uf=None, pre=None):
    pap = paper_bake()
    dry = DRY or eng.DRY
    dr = Draw(lines) if not dry else None
    fr = Draw(lambda c: sheet_frame(c, title, view=view), c0=2) if dr else None
    b = b or min(3.4, E.d * .45)
    uf = uf or (lambda t: clamp(seg(t, a, b, lambda x: x ** .92)))
    E.sfx("paper", .0, -10)
    E.sfx("pencil", a, -16, dur=b - a, fade=(.05, .2))
    E.sfx("amb_room", 0, -30, dur=E.d + 1, fade=(.3, .5))
    E.lines = lambda c, t, al=1.: (fr.show(c, seg(t, .1, 1.5, lambda x: x), al), dr.show(c, uf(t), al))
    E.dims = dims

    def draw_(S, t):
        z = 1.10 - .10 * seg(t, 0, 2.6)
        S.begin(t, Cam2(20 * (1 - seg(t, 0, 3)), 40 * (1 - seg(t, 0, 3)), z, -1.6 * (1 - seg(t, 0, 3)) + .15 * wob(t, 1, .1), W / 2, 1000))
        S.put(pap, 1)
        if pre:
            pre(S, t)
        S.vec(lambda c: (E.lines(c, t), dims(c, t)))
        u = uf(t)
        dn = seg(t, b, b + .5, eio)
        tp = pencil_track(dr, uf, t) if u < 1 else pencil_track(dr, uf, b)
        q = tp * (1 - dn) + np.array([150, 1770]) * dn
        S.vec(lambda c: pencil_at(c, q[0], q[1], lerp(-52 + 3 * math.sin(t * 13), -15, dn), lift=.15 * math.sin(math.pi * dn) + .10 * dn))
        S.glow(180, 260, 1500, "#ffdca0", .16, 1.4)
    return draw_


def stick(c, x, y, k, h=1.62, col=HOT, a=.95, u=1., rot=0, arm=None):
    """Человечек на чертеже: метры → k."""
    if u <= 0:
        return
    s = k * h / 1.46
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    for q in ([(-.07, 0), (-.05, .66)], [(.07, 0), (.05, .66)], [(-.05, .66), (-.11, 1.16), (.11, 1.16), (.05, .66)], [(-.11, 1.13), (-.17, .7)], arm or [(.11, 1.13), (.17, .7)]):
        L_(c, [(z * s, -w_ * s) for z, w_ in q], 2.6, a * u, col)
    c.drawCircle(0, -1.34 * s, .12 * s, ink(col, a * u, 2.8))
    c.restore()


# ---------- макет ----------
def model_scene(E, M, N, BP, pl, pops, joins, zx=(3.0, 1.6), k0=118, k1=190, yaw=(34, 10, -74), pit=(25, -5), x0=716, x1=540, y0=905, y1=905, floor=(0, 4.2), tick=None, name="МАКЕТ", lab=44, flat=.35, base=(), snd="wood_clack", gap=92, wire=True, lamps=None, late=None):
    """N: [(деталь, подпись, пояснение, подъём[, спутники])] — выскакивают в pops, садятся в joins.
    base — детали, которые видны сразу. tick(S, t, on) — добавка поверх (свет в окне); lamps(on) → лампы."""
    pap = paper_bake(5, ("#235a99", "#153f75", "#0b2647"))
    pap0 = paper_bake()
    n = len(N)
    N = [(*q, ()) if len(q) == 4 else q for q in N]
    if not eng.DRY:
        A = [M.anchor(q[0], lab, pit[0], -1) for q in N]
    E.sfx("whoosh_l", .05, -14)
    for i in range(n):
        E.sfx("pop", pops[i], -17 - .3 * i, rate=1 + .06 * i)
        s = snd[i] if isinstance(snd, (list, tuple)) else snd
        E.sfx(s, joins[i] + .19, -9, rate=.86 + .05 * i, pan=.1 * (-1) ** i)
    E.sfx("shine", joins[-1] + .5, -16)
    E.sfx("amb_room", 0, -30, dur=E.d + 1, fade=(.3, .5))
    mid = joins[len(joins) // 2] if late is None else late - .1
    end = joins[-1] if late is None else late

    def draw_(S, t):
        v = seg(t, .05, 1.0, eio)
        g = seg(t, end + .2, E.d + .3, lambda x: ss(x))
        yw = lerp(0, yaw[0], v) + yaw[1] * seg(t, 1, joins[0], ss) + yaw[2] * g
        pt_ = lerp(0, pit[0], v) + pit[1] * g
        w = seg(t, mid, end + .9, eio)
        k = lerp(lerp(pl["k"], k0, v), k1, w)
        S.begin(t, Cam2(0, 0, 1))
        S.put(pap0, 1)
        if v > 0:
            S.put(pap, 1, v)
        zc = lerp(lerp(0, zx[0], v), zx[1], w)
        M.cam(yw, pt_, k, lerp(lerp(pl["ox"], x0, v), x1, w), lerp(lerp(pl["oy"], y0, v), y1, w), (0, 0, zc))
        for nm in base:
            M.P[nm].al = seg(t, .3, .8)
        for i, (nm, _s, _s2, up, sat) in enumerate(N):
            p = M.P[nm]
            lift = up * (1 - spring(t - joins[i], 2.3, .52)) if t > joins[i] else up
            a = spring(t - pops[i], 2.4, .55) if t > pops[i] else 0
            p.al = clamp((t - pops[i]) / .12) if t > pops[i] else 0
            p.off = np.array([0, 0, lift + .5 * (1 - a)])
            for z in sat:
                M.P[z].al, M.P[z].off = p.al, p.off
        on = seg(t, joins[-1] + .45, joins[-1] + .7)
        al = 1 - seg(t, .0, flat)
        if al > 0:
            S.vec(lambda c: (c.saveLayerAlpha(None, int(255 * al)), BP.lines(c, 99.), BP.dims(c, 99.), c.restore()))
        wa = seg(t, 0, .25) * (1 - seg(t, mid, joins[-1] + .3))
        if wa > 0 and wire:
            sv = {q: (p.off, p.al) for q, p in M.P.items()}
            f0 = seg(t, .7, pops[0] + .4)
            for i, q in enumerate(N):
                for z in (q[0], *q[4]):
                    M.P[z].off = np.array([0, 0, q[3] * f0 if t < joins[i] else M.P[z].off[2]])
            M.wire(S.c, .85 * wa * (1 - .55 * seg(t, pops[0], pops[-1])), w=2.2)
            for q, (o, a_) in sv.items():
                M.P[q].off, M.P[q].al = o, a_
        M.draw(S, floor=floor, lamps=lamps(on) if lamps and on > 0 else ())
        if tick:
            tick(S, t, on)
        lb = 1 - seg(t, joins[0] + .1, joins[0] + .5) if late is None else 1 - seg(t, late, late + .3)
        if lb > 0:
            c = S.c
            if lb < 1:
                c.saveLayerAlpha(None, int(255 * lb))
            A_ = [M.pt(q[0], a_) for q, a_ in zip(N, A)]
            Y_ = spread([a_[1] for a_ in A_], gap=gap)
            for i, q in enumerate(N):
                label(c, *A_[i], 382, Y_[i], i + 1, q[1], q[2], t - (pops[i] + .12 if late is None else joins[i] + .22))
            if lb < 1:
                c.restore()
        text(S.c, name, 90, 232, font(BB, 62), "#ffffff", v, al="l")
        S.glow(200, 240, 1500, "#ffdca0", .14, 1.4)
        if g > 0:
            motes(S, t, 40, 8, a=.5 * g)
    return draw_


def pops_joins(E, a, b, n, dp=.30, dj=.24):
    """Моменты появления и сборки: детали от слова a, сборка от b."""
    return [a + i * dp for i in range(n)], [b + i * dj for i in range(n)]


# ---------- огонь ----------
def flame(c, t, x, y, s, seed=0, a=1., w=1.):
    """Живое пламя: три слоя языков; x, y — основание, s — высота."""
    for j, (col, q, n, o) in enumerate((("#ff6a1c", 1.0, 5, .92), ("#ffa726", .74, 4, .95), ("#ffe48a", .46, 3, 1.))):
        P = skia.Path()
        for i in range(n):
            u = (i + .5) / n * 2 - 1
            ph = t * (5.1 + i * .7 + j) + i * 2.3 + seed * 1.7
            h = s * q * (1 - .42 * u * u) * (.80 + .16 * math.sin(ph) + .10 * math.sin(ph * 1.83 + 1))
            bx = x + u * s * .34 * q * w
            bw = s * .20 * q * w * (1.15 - .25 * abs(u))
            tx = bx - u * s * .16 * q + s * .10 * q * math.sin(ph * .77 + 2)
            m = [(bx - bw, y - s * .05), (bx - bw * 1.05, y - h * .30), (bx - bw * .45 + (tx - bx) * .4, y - h * .66), (tx, y - h), (bx + bw * .5 + (tx - bx) * .4, y - h * .62), (bx + bw * 1.05, y - h * .28), (bx + bw, y - s * .05), (bx, y + s * .06)]
            P.addPath(blob(m))
        P.setFillType(skia.PathFillType.kWinding)
        c.drawPath(P, ink(col, o * a, blur=s * .012))


def fire_glow(S, t, x, y, s, k=1., seed=0):
    f = flick(t, seed, .14)
    S.glow(x, y - s * .4, s * 3.6, "#ff7a22", .42 * k * f, 2.0)
    S.glow(x, y - s * .35, s * 1.1, "#ffd27a", .40 * k * f, 1.6)
    return f


def logs(c, x, y, s, seed=1):
    """Дрова шалашиком."""
    for i, (a, b) in enumerate((((-.5, 0), (.28, -.34)), ((.5, .02), (-.26, -.32)), ((-.42, .10), (.46, .07)))):
        limb(c, [(x + a[0] * s, y + a[1] * s), (x + b[0] * s, y + b[1] * s)], [s * .09, s * .08], seed=seed + i, crack=1.2, base="#6b452f", lo="#331d12", hi="#a5744b")
        c.drawCircle(x + a[0] * s, y + a[1] * s, s * .078, ink("#d9b27e"))
        c.drawCircle(x + a[0] * s, y + a[1] * s, s * .045, ink("#b98a58", 1, s * .012))


# ---------- снег ----------
class Snow:
    """Снежное поле: гладкие сугробы, синие тени, искры, размытый передний нанос."""

    def __init__(s, G, L=None, seed=3, amp=26, lamps=(), cols=("#eef6ff", "#b9d2ec", "#7f9fc6"), front=True, bumps=1.6, extra=None, h=None):
        s.G, s.f = G, ground_f(G, amp, seed, bumps)
        L = L or NOL
        r = random.Random(seed)

        def d(c):
            ground2(c, s.f, G, amp, list(cols), h)
            for i in range(9):
                y = G + 40 + (H + MY - G) * ((i + .5) / 9) ** 1.1
                g = ground_f(y, 20 + i * 3, seed + 7 + i, r.uniform(.9, 1.9))
                P = [(x, g(x)) for x in range(-MX - 40, W + MX + 60, 24)]
                c.drawPath(poly(P + [(x, y_ + 46 + i * 7) for x, y_ in P[::-1]]), ink(cols[2], .20, blur=16))
                c.drawPath(poly([(x, y_ - 7) for x, y_ in P], False), ink("#ffffff", .30, 9, blur=6))
            c.drawPath(poly([(x, s.f(x) + 5) for x in range(-MX - 40, W + MX + 60, 14)], False), ink("#ffffff", .75, 8, blur=2))
            for _ in range(420):
                x, y = r.uniform(-MX, W + MX), r.uniform(G + 14, H + MY)
                c.drawCircle(x, y, r.uniform(.8, 2.2), ink("#ffffff", r.uniform(.4, 1)))
            if extra:
                extra(c, s.f)
        s.base = bake(d, L.but(rim=[]), lamps=lamps)

        def fr(c):
            g = ground_f(1790, 40, seed + 40, 1.3)
            ground2(c, g, 1790, 40, [mul(cols[0], .92), cols[1], cols[2]])
        s.fr = bake(fr, L.but(rim=[]), blur=7) if front else None
        q = np.random.default_rng(seed)
        s.sp = q.uniform(-MX, W + MX, 60), q.uniform(G + 20, H, 60), q.uniform(0, 6.3, 60), q.uniform(1.5, 4, 60)

    def back(s, S, t, lamp=1., tint=(1, 1, 1)):
        S.put(s.base, 1, lamp=lamp, tint=tint)

    def glints(s, S, t, k=1.):
        x, y, ph, v = s.sp
        a = np.maximum(0, np.sin(t * v * .7 + ph)) ** 14 * k
        S.dots(np.stack([x, y, np.full(60, 3.6), np.ones(60), np.ones(60), np.ones(60), a], 1), add=True)

    def front(s, S, t, tint=(1, 1, 1)):
        if s.fr:
            S.put(s.fr, 1.5, tint=tint)


def snowcap(c, P, h, seed=1, col="#f3f9ff", sh="#a9c4e2"):
    """Шапка снега на линии P (слева направо), h — толщина."""
    P = cr(P, 8) if len(P) > 2 else np.linspace(np.array(P[0], float), np.array(P[1], float), 14)
    r = random.Random(seed)
    n = len(P)
    u = np.linspace(0, 1, n)
    e = np.minimum(1, np.minimum(u, 1 - u) * 9) ** .5
    top = P - np.stack([np.zeros(n), h * e * (1 + .18 * np.sin(u * 17 + seed))], 1)
    bot = P + np.stack([np.zeros(n), h * .22 * (np.sin(u * 40 + seed * 2) ** 2) * e + 2], 1)
    q = poly(np.concatenate([top, bot[::-1]]))
    c.drawPath(q, ink("#000", shader=lin((0, float(top[:, 1].min())), (0, float(bot[:, 1].max())), [col, col, sh], [0, .45, 1])))
    c.drawPath(poly(top + [0, 3], False), ink("#ffffff", .9, max(2, h * .10)))


def blizzard(S, t, k=1., wind=-900, n=300, seed=3):
    """Метель: крупные хлопья, полосы и серая мгла."""
    snow_(S, t, int(n * k), seed, (160, 420), (1.4, 6.5), wind, (.35, .95), (1, 1, 1), 20)
    r = np.random.default_rng(seed + 5)
    m = int(150 * k)
    v = r.uniform(1.2, 2.4, m) * wind
    x = (r.uniform(0, W + 700, m) + v * t) % (W + 700) - 350
    y = (r.uniform(0, H + 200, m) + 260 * t * r.uniform(.6, 1.3, m)) % (H + 200) - 100
    q = r.uniform(60, 190, m) * np.sign(wind)
    S.streaks(np.stack([x, y, q, np.abs(q) * .17, r.uniform(1, 2.6, m), r.uniform(.08, .34, m) * k], 1), "#eef6ff")


def moon(S, x, y, r, p=.05, k=1., col="#f4f8ff", glow="#bcd8ff"):
    """Луна с мягким ореолом и пятнами."""
    S.glow(x, y, r * 7, glow, .40 * k, 1.9, p)
    S.glow(x, y, r * 2.4, glow, .35 * k, 1.5, p)

    def d(c):
        c.drawCircle(x, y, r, ink("#000", k, shader=lin((x - r, y - r), (x + r, y + r), [col, col, mul(col, .80)], [0, .5, 1])))
        q = random.Random(4)
        for _ in range(7):
            a, d_ = q.uniform(0, 6.28), q.uniform(0, .72) * r
            c.drawCircle(x + math.cos(a) * d_, y + math.sin(a) * d_, q.uniform(.08, .22) * r, ink("#9fb6d4", .30 * k, blur=r * .03))
    S.vec(d, p)


# ---------- земля в разрезе ----------
def soil(c, f, y1, seed=1, cols=("#7a5a3c", "#5a3f2b", "#3a2a20"), x0=-MX - 40, x1=W + MX + 40, stones=26, roots=9, strata=5, clip=None):
    """Толща земли под линией f(x) до y1: слои, камни, корни."""
    r = random.Random(seed)
    X = list(range(int(x0), int(x1) + 20, 16))
    top = [(x, f(x)) for x in X]
    y0 = min(p[1] for p in top)
    body = poly(top + [(x1 + 20, y1), (x0, y1)])
    c.save()
    c.clipPath(body, skia.ClipOp.kIntersect, True)
    if clip is not None:
        c.clipPath(clip, skia.ClipOp.kDifference, True)
    c.drawPaint(ink("#000", shader=lin((0, y0), (0, y1), list(cols))))
    for i in range(strata):
        g = ground_f(y0 + (y1 - y0) * (i + .7) / strata, 16, seed + i, 1.8)
        P = [(x, g(x) + (f(x) - y0) * (1 - i / strata)) for x in X]
        th = r.uniform(24, 70)
        c.drawPath(poly(P + [(x, y + th) for x, y in P[::-1]]), ink(r.choice([mul(cols[0], 1.15), mul(cols[1], .8), mul(cols[1], 1.18)]), .38, blur=3))
    for _ in range(int((x1 - x0) * (y1 - y0) / 5200)):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        q = r.uniform(1.5, 5)
        c.drawCircle(x, y, q, ink(r.choice([mul(cols[0], 1.45), mul(cols[2], .7), mul(cols[1], 1.3)]), r.uniform(.3, .75)))
    for _ in range(stones):
        x, y, q = r.uniform(x0, x1), r.uniform(y0 + 60, y1), r.uniform(12, 44)
        stone_(c, x, y, q, r.randrange(999), r.choice(["#8d8175", "#a3978a", "#776c63"]))
    for _ in range(roots):
        x = r.uniform(x0, x1)
        P = [(x, f(x) - 4)]
        d = r.uniform(-1, 1)
        for j in range(r.randint(3, 5)):
            P.append((P[-1][0] + d * r.uniform(6, 46), P[-1][1] + r.uniform(28, 66)))
        P = cr(P, 6)
        for j in range(len(P) - 1):
            c.drawLine(*map(float, P[j]), *map(float, P[j + 1]), ink("#b08a5c", .75, 7 * (1 - j / len(P)) + 1))
    c.restore()


def stone_(c, x, y, q, seed=0, col="#8d8175", sq=.74):
    r = random.Random(seed)
    P = [(x + math.cos(a) * q * r.uniform(.82, 1.1), y + math.sin(a) * q * sq * r.uniform(.82, 1.1)) for a in np.linspace(0, 6.28, 8)[:-1]]
    b = blob(P)
    c.drawPath(b, ink("#000", shader=lin((x - q * .5, y - q * .6), (x + q * .5, y + q * .7), [mul(col, 1.28), col, mul(col, .58)])))
    c.drawPath(b, ink(mul(col, .42), .55, max(1.2, q * .05)))
    c.drawPath(poly(cr([(x - q * .55, y - q * .18), (x - q * .2, y - q * .46), (x + q * .3, y - q * .42)], 5), False), ink("#ffffff", .30, max(1.5, q * .10)))


# ---------- вода ----------
def reflect(S, t, y0, y1=None, amp=9., tint=(.62, .78, .84), deep=(.05, .16, .22), k=(.80, .30), p=1., sq=.92, spd=1., x0=None, x1=None):
    """Отражение кадра в воде от линии y0 (мировая) вниз: переворот, рябь, цвет глубины."""
    _, ys = S.pt(0, y0, p)
    ye = H if y1 is None else int(min(H, S.pt(0, y1, p)[1]))
    ys = int(round(ys))
    n = ye - ys
    if n <= 2 or ys <= 4:
        return
    ys0 = max(0, ys)
    j = np.arange(ys0 - ys, n, dtype=np.float32)
    u = j / max(1, n)
    X = np.arange(W, dtype=np.float32)
    A = amp * (.25 + 1.6 * u)
    fr = 95 / (1 + 3.2 * u)                                # волны крупнее к зрителю
    dx = A * (np.sin(j / fr * 6.0 + t * 2.6 * spd) + .55 * np.sin(j / fr * 11.3 - t * 3.7 * spd + 1))
    wx = np.sin(X * .013 + t * .8 * spd)[None] * .5 + np.sin(X * .031 - t * 1.3 * spd + 2)[None] * .3
    mx = X[None] + dx[:, None] * (1 + wx)
    my = (ys - 1 - j * sq)[:, None] + (A * .55 * np.sin(j / fr * 7.7 - t * 3.1 * spd))[:, None] * (1 + wx)
    my = np.abs(my)
    src = S.D[:max(1, ys), :, :3]
    if src.shape[0] < 2:
        return
    R_ = cv2.remap(src, mx.astype(np.float32), np.clip(my, 0, src.shape[0] - 1).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    a = (k[0] + (k[1] - k[0]) * u)[:, None, None]
    d = np.array(deep, np.float32) * 255
    o = R_.astype(np.float32) * (np.array(tint, np.float32) * a) + d * (1 - a * .55)
    a0, a1 = 0 if x0 is None else int(max(0, S.pt(x0, 0, p)[0])), W if x1 is None else int(min(W, S.pt(x1, 0, p)[0]))
    S.D[ys0:ye, a0:a1, :3] = np.clip(o, 0, 255).astype(np.uint8)[:, a0:a1]


def ripples(S, t, y0, y1, n=60, seed=1, col="#dff2ff", a=.35, x=(-60, W + 60), spd=26, w=1.):
    """Блики-чёрточки на воде: крупнее к зрителю."""
    r = np.random.default_rng(seed)
    u = r.random(n) ** 1.3
    yy = y0 + (y1 - y0) * u
    xx = x[0] + (r.uniform(0, x[1] - x[0], n) + spd * t * (.4 + u)) % (x[1] - x[0])
    ln = (18 + 90 * u) * r.uniform(.5, 1.2, n)
    al = a * (.35 + .65 * np.sin(t * r.uniform(.6, 1.8, n) + r.uniform(0, 6.3, n)) ** 2)

    def d(c):
        for i in range(n):
            q = float(ln[i])
            X, Y = float(xx[i]), float(yy[i])
            c.drawPath(poly(cr([(X - q, Y), (X, Y - 1.5 - 2.5 * float(u[i])), (X + q, Y)], 4), False), ink(col, float(al[i]), (1.2 + 3.2 * float(u[i])) * w))
    S.vec(d)


def rings(c, t, x, y, t0, r=150, n=3, col="#e8f6ff", a=.8, sq=.26, T=1.5):
    """Круги на воде от всплеска."""
    for i in range(n):
        u = (t - t0 - i * .22) / T
        if 0 < u < 1:
            q = r * eo(u, 2)
            c.drawOval(skia.Rect.MakeLTRB(x - q, y - q * sq, x + q, y + q * sq), ink(col, a * (1 - u) ** 1.4, 5 * (1 - u) + 1))


def splash(c, t, x, y, t0, s=1., seed=1, col="#dff2ff"):
    """Брызги: капли по дугам."""
    u = t - t0
    if not 0 < u < 1.1:
        return
    r = random.Random(seed)
    for i in range(18):
        a, v = r.uniform(-2.5, -.65), r.uniform(260, 620) * s
        X, Y = x + math.cos(a) * v * u, y + math.sin(a) * v * u + 900 * s ** .5 * u * u
        if Y < y + 8:
            q = r.uniform(3, 9) * s ** .5
            c.drawCircle(X, Y, q * (1 - u * .5), ink(col, .85 * (1 - u / 1.1)))


# ---------- камни ----------
def rock(c, P, seed=1, col="#7d7a78", lo=None, hi=None, cr_=1., n=0, lines=6):
    """Глыба: грани, трещины, блик сверху-слева."""
    lo, hi = lo or mul(col, .5), hi or mul(col, 1.35)
    r = random.Random(seed)
    A = np.array(P, float)
    x0, y0, x1, y1 = A[:, 0].min(), A[:, 1].min(), A[:, 0].max(), A[:, 1].max()
    b = poly(P)
    c.drawPath(b, ink("#000", shader=lin((x0, y0), (x1, y1), [hi, col, lo], [0, .45, 1])))
    c.save()
    c.clipPath(b, skia.ClipOp.kIntersect, True)
    m = n or int(6 + (x1 - x0) * (y1 - y0) / 26000)
    for _ in range(m):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        q = r.uniform(.10, .26) * max(x1 - x0, y1 - y0)
        z = [(x + math.cos(a) * q * r.uniform(.6, 1.2), y + math.sin(a) * q * r.uniform(.4, .9)) for a in sorted(r.uniform(0, 6.28) for _ in range(5))]
        u = clamp((y - y0) / max(1, y1 - y0))
        c.drawPath(poly(z), ink(mix(hi, lo, clamp(u * .8 + r.uniform(-.1, .3))), .38))
        c.drawPath(poly(z[:3], False), ink(hi, .35, 3))
    for _ in range(int(lines * cr_)):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        z = [(x, y)]
        a = r.uniform(.6, 2.4)
        for _ in range(4):
            a += r.uniform(-.7, .7)
            z.append((z[-1][0] + math.cos(a) * r.uniform(20, 60), z[-1][1] + math.sin(a) * r.uniform(20, 60)))
        c.drawPath(poly(z, False), ink(mul(lo, .6), .7, r.uniform(2, 5)))
        c.drawPath(poly([(u + 3, v + 2) for u, v in z], False), ink(hi, .30, 2))
    c.restore()
    c.drawPath(b, ink(mul(lo, .55), .7, 4))


def ragged(P, amp, seed=1, n=9, close=False):
    """Рваный контур по ломаной."""
    r = random.Random(seed)
    A = [np.array(p, float) for p in P] + ([np.array(P[0], float)] if close else [])
    o = []
    for a, b in zip(A, A[1:]):
        for i in range(n):
            q = a + (b - a) * i / n
            o.append((q[0] + r.uniform(-amp, amp), q[1] + r.uniform(-amp, amp)))
    if not close:
        o.append(tuple(A[-1]))
    return o


# ---------- сон ----------
def lying(c, t, k, x, y, f=1, mood="sleep", blanket=("#c9604a", "#a8402f", "#6d2519"), seed=3, fit="forest", hl=(-.02, .80), hr=(.10, .84), pillow="#efe3c8", cover=.98, br=1., stripes="#f0d9a8", tilt=0., eye=None, pil=True, thick=.30, **kw):
    """Герой лежит на спине головой влево (f=1) или вправо (f=−1). x — под головой, y — постель. Одеяло дышит."""
    b = math.sin(t * 1.55 + seed) * br
    c.save()
    c.translate(x, y)
    c.scale(f, 1)
    if pil:
        c.drawPath(blob([(-.20 * k, 0), (-.27 * k, -.08 * k), (-.20 * k, -.155 * k), (.02 * k, -.145 * k), (.17 * k, -.12 * k), (.20 * k, -.03 * k), (.12 * k, .01 * k)]), ink("#000", shader=lin((0, -.15 * k), (0, .02 * k), [mul(pillow, 1.05), pillow, mul(pillow, .66)])))
    p = pose(mood, chest=(0, 1.02 + .004 * b), head=(.0, 1.25), tilt=tilt, hl=hl, hr=hr, fl=(-.05, .02), fr=(.05, .02), pack=False, rot=-90, **kw)
    if eye is not None:
        p["eye"] = eye
    fn = lambda q: dict(p, x=1.27 * k, y=-.215 * k)
    draw(c, t, fn, k, fit=fit, scarf=False)
    x0, x1 = (1.27 - cover) * k, 1.36 * k
    h = thick * k
    top = [(x0, -h * 1.18 - .020 * k * b), (x0 + .16 * k, -h * 1.36 - .028 * k * b), (x0 + .40 * k, -h * 1.30 - .016 * k * b), (x0 + .66 * k, -h * 1.12), (x1 - .12 * k, -h * 1.22), (x1, -h * .95)]
    B = top + [(x1 + .05 * k, -.04 * k), (x1 - .02 * k, .015 * k), ((x0 + x1) / 2, .02 * k), (x0 - .02 * k, .015 * k), (x0 - .035 * k, -h * .5)]
    bp = blob(B)
    c.drawPath(bp, ink("#000", shader=lin((x0, -h * 1.3), (x0 + .2 * k, .03 * k), list(blanket), [0, .5, 1])))
    if stripes:
        c.save()
        c.clipPath(bp, skia.ClipOp.kIntersect, True)
        for i in range(12):
            X = x0 + (.04 + i * .10) * k
            c.drawPath(poly(cr([(X, -h * 1.5), (X + .02 * k, -h * .6), (X + .05 * k, .03 * k)], 6), False), ink(stripes, .50, .018 * k))
        for v in (.25, .55, .85, 1.15):
            c.drawPath(poly(cr([(x0 - .05 * k, -h * v), ((x0 + x1) / 2, -h * v * .98), (x1 + .06 * k, -h * v * .86)], 8), False), ink(stripes, .36, .014 * k))
        c.restore()
    c.drawPath(poly(cr(top, 8), False), ink(mul(blanket[0], 1.35), .75, .012 * k))
    for w_, h_ in ((hl, hl), (hr, hr)):                    # кисти поверх одеяла
        if w_[1] < 1.1:
            hx, hy = (1.27 - w_[1]) * k, -(.215 + w_[0]) * k
            if -hy > h * .9:
                cap(c, (hx - .02 * k, hy), (hx + .025 * k, hy + .008 * k), .046 * k, .04 * k, PAL.get(fit, COL).get("mitt", COL["skin"]), PAL.get(fit, COL).get("mitt2", COL["skin2"]))
    c.restore()


def zzz(c, t, x, y, t0, s=1., col="#fff3d6"):
    """Сонные «z» поднимаются и тают."""
    for i in range(4):
        u = ((t - t0) / 2.6 - i * .33)
        if u < 0:
            continue
        u %= 1.32
        if u >= 1:
            continue
        c.save()
        c.translate(x + 30 * s * math.sin(u * 5 + i) + 46 * s * u, y - 150 * s * u)
        c.rotate(-12 + 10 * math.sin(u * 4))
        text(c, "z", 0, 0, font(BB, (26 + 30 * u) * s), col, .8 * math.sin(math.pi * u))
        c.restore()


def end_fade(S, E, t, d=1.0):
    S.pp["fade"] = 1 - seg(t, E.d - d, E.d - .05)


def hot_light(t, E, key="спи", a=1., b=.45):
    """Лампа притухает на слове «Спи»."""
    t0 = E.w(key)
    return lambda x: a - (a - b) * seg(x, t0 - .3, t0 + 1.6)


# ---------- инструменты ----------
def shovel(c, h, a, k, col="#b9c3c9"):
    """Лопата: h — нижняя кисть, a — угол черенка (рад, к лезвию)."""
    h = np.array(h, float)
    d = np.array([math.cos(a), math.sin(a)])
    n = np.array([-d[1], d[0]])
    a0, b0 = h - d * .62 * k, h + d * .40 * k
    for w, cl in ((.044, "#4d2f1b"), (.028, "#b9824c")):
        c.drawLine(*map(float, a0), *map(float, b0), ink(cl, 1, w * k))
    c.drawLine(*map(float, a0 - n * .07 * k), *map(float, a0 + n * .07 * k), ink("#4d2f1b", 1, .05 * k))
    c.drawLine(*map(float, a0 - n * .07 * k), *map(float, a0 + n * .07 * k), ink("#b9824c", 1, .032 * k))
    q = [b0 - n * .095 * k, b0 + n * .095 * k, b0 + n * .10 * k + d * .16 * k, b0 + d * .27 * k, b0 - n * .10 * k + d * .16 * k]
    c.drawPath(blob([tuple(z) for z in q]), ink("#000", shader=lin(q[0], q[1], [mul(col, 1.2), col, mul(col, .6)])))
    c.drawPath(blob([tuple(z) for z in q]), ink("#3f4a52", .8, 2.4))
    return b0 + d * .22 * k


def saw(c, h, a, k, f=1):
    h = np.array(h, float)
    d = np.array([math.cos(a), math.sin(a)])
    n = np.array([-d[1], d[0]]) * f
    e = h + d * .62 * k
    P = [h - n * .035 * k, e - n * .012 * k, e + n * .022 * k]
    m = 26
    for i in range(m):
        q = e + (h - e) * (i + .5) / m
        P += [q + n * (.022 + .05 * i / m) * k, q + n * (.040 + .05 * i / m) * k]
    c.drawPath(poly(P), ink("#000", shader=lin(tuple(h - n * .04 * k), tuple(h + n * .09 * k), ["#eef3f6", "#a8b5bd"])))
    c.drawPath(blob([tuple(h + d * x * k + n * y * k) for x, y in ((-.10, -.05), (.05, -.06), (.07, .07), (-.02, .10), (-.11, .06))]), ink("#a8643a"))
    c.drawPath(blob([tuple(h + d * x * k + n * y * k) for x, y in ((-.06, -.015), (.015, -.02), (.02, .035), (-.05, .04))]), ink("#5a331d"))


def thermo(c, x, y, s, v, lo=-40, hi=60, lab=None, col=None, a=1.):
    """Градусник: v — температура."""
    h = s
    u = clamp((v - lo) / (hi - lo))
    cl = col or pal(["#5fb4ff", "#9fd8ff", "#ffd35e", "#ff7a3a", "#ff4a2a"], u)
    w = s * .10
    c.save()
    c.translate(x, y)
    if a < 1:
        c.saveLayerAlpha(None, int(255 * a))
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w, -h, w, w * .4), w, w)
    c.drawRRect(r, ink("#04101f", .4, 14, blur=6))
    c.drawCircle(0, w * .9, w * 1.75, ink("#f2f7fb"))
    c.drawRRect(r, ink("#f2f7fb"))
    c.drawCircle(0, w * .9, w * 1.25, ink(cl))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w * .5, -h * .94 * u - 2, w * .5, w * .4), w * .5, w * .5), ink(cl))
    for i in range(6):
        yy = -h * .92 * i / 5
        c.drawLine(w * .62, yy, w * .95, yy, ink("#5d6b78", .8, max(1.5, s * .010)))
    if a < 1:
        c.restore()
    c.restore()
    return cl


def degrees(v):
    return f"{'+' if v > .5 else '−' if v < -.5 else ''}{abs(int(round(v)))}°"


def glass(c, x, y, w, h, u, col="#7cc6ee", a=1., t=0.):
    """Стакан/фляга с уровнем u."""
    P = [(x - w / 2, y - h), (x - w * .40, y), (x + w * .40, y), (x + w / 2, y - h)]
    yy = y - h * .94 * u
    q = w * (.40 + .10 * u)
    if u > .01:
        c.drawPath(poly([(x - q, yy + 2 * math.sin(t * 4)), (x + q, yy - 2 * math.sin(t * 4)), (x + w * .39, y - 3), (x - w * .39, y - 3)]), ink(col, .85 * a))
        c.drawLine(x - q, yy, x + q, yy, ink("#ffffff", .8 * a, 3))
    c.drawPath(poly(P, False), ink("#eaf6ff", .95 * a, 5))


def helm_owl(c, T, s, z):
    """Стеклянный шлем на сове."""
    if z == 1:
        x, y = T(0, .70)
        r = .42 * s
        c.drawCircle(x, y, r, ink("#bfe3f5", .14))
        c.drawCircle(x, y, r, ink("#e9f4fa", .95, .022 * s))
        c.drawArc(skia.Rect.MakeLTRB(x - r * .8, y - r * .8, x + r * .8, y + r * .8), 196, 50, False, ink("#ffffff", .8, .04 * s))


def scarf_owl(col="#3fa99a", hat=None):
    def f(c, T, s, z):
        if z == 0:
            c.drawPath(blob([T(-.27, .50), T(-.26, .60), T(0, .63), T(.26, .60), T(.27, .50), T(0, .46)]), ink("#000", shader=lin(T(0, .63), T(0, .46), [mul(col, 1.2), mul(col, .7)])))
            c.drawPath(poly([T(.10, .50), T(.20, .50), T(.22, .26), T(.12, .25)]), ink(mul(col, .85)))
        elif hat:
            c.drawPath(blob([T(-.27, .86), T(-.22, 1.02), T(0, 1.10), T(.22, 1.02), T(.27, .86), T(0, .90)]), ink("#000", shader=lin(T(.1, 1.1), T(-.2, .86), [mul(hat, 1.25), hat, mul(hat, .65)])))
            c.drawPath(poly(cr([T(-.28, .87), T(0, .92), T(.28, .87)], 6), False), ink(mul(hat, 1.3), 1, .075 * s))
            c.drawCircle(*T(0, 1.12), .06 * s, ink("#fff3e0"))
    return f


def shades_owl(c, T, s, z):
    if z == 1:
        for d in (-1, 1):
            c.drawPath(blob([T(d * .03, .76), T(d * .27, .77), T(d * .26, .63), T(d * .14, .58), T(d * .05, .65)]), ink("#000", shader=lin(T(0, .78), T(0, .58), ["#4a3a6a", "#15101f"])))
            c.drawLine(*T(d * .09, .73), *T(d * .16, .73), ink("#ffffff", .7, .02 * s))
        c.drawLine(*T(-.05, .74), *T(.05, .74), ink("#15101f", 1, .035 * s))


# ---------- 3D-заготовки ----------
def pole(p, a, b, r, col="#a8764a", n=10, t="bark"):
    p.log(a, b, r, r, t=t, col=col, n=n)


def mound(p, nx=24, ny=14, F_=None, t="grass", col="#7ea24d", x=(-2, 2), y=(-2, 2)):
    p.surf(lambda u, v: F_(lerp(x[0], x[1], u), lerp(y[0], y[1], v)), nx, ny, t, col)


# ---------- север ----------
class Aurora:
    """Полярное сияние: занавеси света, медленно колышутся."""

    def __init__(s, seed=1, y=560, cols=(("#4affc0", "#1f8f9a"), ("#7affa0", "#2a7fb0"), ("#a08aff", "#5a3fa0"))):
        s.L = []
        for i, (c0, c1) in enumerate(cols):
            def d(c, i=i, c0=c0, c1=c1):
                r = random.Random(seed * 10 + i)
                p0, p1, p2 = (r.uniform(0, 6) for _ in range(3))
                for x in range(-MX - 60, W + MX + 60, 7):
                    yb = y - i * 90 + 120 * math.sin(x * .0042 + p0) + 40 * math.sin(x * .013 + p1)
                    h = 330 + 120 * math.sin(x * .009 + p2) + 50 * r.random()
                    a = .30 * (.45 + .55 * math.sin(x * .021 + p1) ** 2) * r.uniform(.7, 1.2) * (.5 + .5 * math.sin(x * .0036 + p2 + i))
                    c.drawRect(skia.Rect.MakeLTRB(x, yb - h, x + 8, yb + 26), ink("#000", shader=lin((0, yb - h), (0, yb + 26), [c1, c1, c0, c0], [0, .35, .86, 1], [0, a * .45, a, 0])))
            s.L.append(bake(d, blur=7, box=(-MX, -MY, W + MX, 1100)))

    def draw(s, S, t, k=1., p=.04):
        for i, q in enumerate(s.L):
            S.put(q, p + .01 * i, k * (.62 + .38 * math.sin(t * (.35 + .1 * i) + i * 2)), dx=30 * math.sin(t * .13 + i * 2), sway=(34, .05 + .015 * i, 1100, 900, i), mode=1)


class Arctic:
    """Снежная равнина: небо, звёзды, сияние, далёкие гряды."""

    def __init__(s, G, seed=5, sky_=(["#060d1e", "#0d2140", "#1d4468", "#4f86a6"], [0, .35, .72, 1]), ridges=(("#2f5878", "#4b7898"), ("#3f6d90", "#6c9cbc"), ("#5d8db0", "#93bcd6")), stars=140, aur=True):
        s.G = G
        s.sky = sky(*sky_)
        s.a = Aurora(seed) if aur else None
        s.L = []
        for i, (c0, c1) in enumerate(ridges):
            def d(c, i=i, c0=c0, c1=c1):
                r = random.Random(seed + i)
                x = -MX - 80
                P = [(x, G - 60)]
                while x < W + MX + 80:
                    x += r.uniform(50, 150)
                    P.append((x, G - 40 - (150 - 42 * i) * r.random() ** 1.6 - (46 - 14 * i)))
                P = ragged(P, 7, seed + i, 4)
                b = poly(P + [(W + MX + 100, G + 200), (-MX - 100, G + 200)])
                c.drawPath(b, ink("#000", shader=lin((0, G - 220), (0, G + 60), [c1, c0])))
                c.save()
                c.clipPath(b, skia.ClipOp.kIntersect, True)
                for (x0, y0), (x1, y1) in zip(P[::4], P[4::4]):
                    if y1 > y0:
                        c.drawPath(poly([(x0, y0), (x1, y1), (x1 - 20, y1 + 90), (x0 - 50, y0 + 120)]), ink(mul(c0, .74), .55, blur=2))
                c.restore()
            s.L.append(bake(d, blur=2.4 - .8 * i))
        r = np.random.default_rng(seed)
        s.st = np.stack([r.uniform(-60, W + 60, stars), r.uniform(-60, G * .8, stars), r.uniform(.8, 2.5, stars), np.full(stars, .92), np.full(stars, .96), np.ones(stars), r.uniform(.25, .95, stars)], 1) if stars else None
        s.sr = r.uniform(.3, 1.4, stars), r.uniform(0, 6.3, stars)

    def back(s, S, t, tint=(1, 1, 1), au=1., st=1.):
        S.put(s.sky, .03, tint=tint)
        if s.st is not None and st > 0:
            P = s.st.copy()
            P[:, 6] *= (.62 + .38 * np.sin(t * s.sr[0] * 2 + s.sr[1])) * st
            S.dots(P, add=True, p=.03)
        if s.a and au > 0:
            s.a.draw(S, t, au)
        for i, l in enumerate(s.L):
            S.put(l, .10 + .11 * i, tint=tint)


def snowcut(c, f, y1, seed=1, cols=("#f2f8ff", "#c3d8ee", "#8fb0d2"), clip=None, x0=-MX - 40, x1=W + MX + 40, strata=7, dots=1.):
    """Снег в разрезе: плотные слои, крупинки."""
    r = random.Random(seed)
    X = list(range(int(x0), int(x1) + 20, 14))
    top = [(x, f(x)) for x in X]
    y0 = min(p[1] for p in top)
    c.save()
    c.clipPath(poly(top + [(x1 + 20, y1), (x0, y1)]), skia.ClipOp.kIntersect, True)
    if clip is not None:
        c.clipPath(clip, skia.ClipOp.kDifference, True)
    c.drawPaint(ink("#000", shader=lin((0, y0), (0, y1), list(cols))))
    for i in range(strata):
        g = ground_f(y0 + (y1 - y0) * (i + .6) / strata, 9, seed + i, 1.6)
        P = [(x, g(x) + (f(x) - y0) * (1 - i / strata)) for x in X]
        c.drawPath(poly(P + [(x, y + r.uniform(16, 40)) for x, y in P[::-1]]), ink(mul(cols[2], .92), .30, blur=4))
        c.drawPath(poly(P, False), ink("#ffffff", .5, 3, blur=1))
    for _ in range(int((x1 - x0) * (y1 - y0) / 2600 * dots)):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        c.drawCircle(x, y, r.uniform(1, 3.4), ink(r.choice(["#ffffff", "#ffffff", mul(cols[2], .85)]), r.uniform(.3, .8)))
    c.restore()


def dome_blocks(c, cx, cy, R_, rows=7, n0=15, cols=("#f4f9ff", "#b4cde6", "#6f93bb"), seed=1, off=.5, y0=0., inside=False, tilt=.16, lj="#5f86b0"):
    """Полусфера из снежных кирпичей спереди (или изнутри): ряды идут по спирали."""
    r = random.Random(seed)
    d = math.pi / 2 / rows
    P_ = lambda th, ph: (cx + R_ * math.cos(ph) * math.sin(th), cy - R_ * math.sin(ph))
    for j in range(rows):
        n = max(4, int(round(n0 * math.cos((j + .35) * d))))
        w = math.pi / n
        for i in range(-1, n + 1):
            t0 = -math.pi / 2 + (i + (off if j % 2 else 0)) * w
            t1 = t0 + w
            a0, a1 = max(-math.pi / 2, t0), min(math.pi / 2, t1)
            if a1 - a0 < .02:
                continue
            sl = lambda th: tilt * d * (th / math.pi)      # спираль: ряд чуть поднимается
            q = []
            for s_ in np.linspace(0, 1, 5):
                th = a0 + (a1 - a0) * s_
                q.append(P_(th, clamp(j * d + sl(th), 0, math.pi / 2)))
            for s_ in np.linspace(1, 0, 5):
                th = a0 + (a1 - a0) * s_
                q.append(P_(th, clamp((j + 1) * d + sl(th), 0, math.pi / 2)))
            m, ph = (a0 + a1) / 2, (j + .5) * d
            nx, ny = math.cos(ph) * math.sin(m), math.sin(ph)
            l_ = clamp(.52 + (-.42 * nx + .50 * ny) * (1 if not inside else -.6) + r.uniform(-.06, .06))
            c.drawPath(poly(q), ink(mix(mix(cols[2], cols[1], clamp(l_ * 2)), cols[0], clamp(l_ * 2 - 1))))
            c.drawPath(poly(q), ink(lj, .75 if not inside else .55, max(1.6, R_ * .008)))
            c.drawPath(poly(q[5:], False), ink("#ffffff", .55 if not inside else .3, max(1.4, R_ * .007)))


def snow_block(c, x, y, w, h, a=0., col="#eaf3fd", sh="#9dbbd9", d=.22):
    """Снежный кирпич в лёгкой изометрии: x, y — центр низа."""
    c.save()
    c.translate(x, y)
    c.rotate(a)
    e = h * d * 1.6
    c.drawPath(poly([(-w / 2, 0), (w / 2, 0), (w / 2, -h), (-w / 2, -h)]), ink("#000", shader=lin((0, -h), (0, 0), [col, mix(col, sh, .55)])))
    c.drawPath(poly([(-w / 2, -h), (w / 2, -h), (w / 2 + e, -h - e * .8), (-w / 2 + e, -h - e * .8)]), ink("#ffffff"))
    c.drawPath(poly([(w / 2, 0), (w / 2 + e, -e * .8), (w / 2 + e, -h - e * .8), (w / 2, -h)]), ink(sh))
    r = random.Random(int(w))
    for _ in range(14):
        c.drawCircle(r.uniform(-w * .46, w * .46), -r.uniform(.08, .92) * h, r.uniform(1, 2.6), ink("#ffffff" if r.random() < .6 else sh, .7))
    c.drawPath(poly([(-w / 2, 0), (w / 2, 0), (w / 2 + e, -e * .8), (w / 2 + e, -h - e * .8), (-w / 2 + e, -h - e * .8), (-w / 2, -h)]), ink("#5f86b0", .7, 2.2))
    c.restore()


def candle(c, x, y, s, t, k=1.):
    """Свеча: x, y — низ, s — высота."""
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - s * .20, y - s * .62, x + s * .20, y), s * .05, s * .05), ink("#000", shader=lin((x - s * .2, 0), (x + s * .2, 0), ["#fff6df", "#e6cfa0"])))
    c.drawPath(blob([(x - s * .19, y - s * .60), (x - s * .20, y - s * .42), (x - s * .13, y - s * .36), (x - s * .08, y - s * .56), (x + s * .1, y - s * .52), (x + s * .19, y - s * .60)]), ink("#fffbef"))
    c.drawLine(x, y - s * .60, x, y - s * .72, ink("#3a2a1c", 1, s * .035))
    if k > .02:
        w = s * .022 * math.sin(t * 7) + s * .014 * math.sin(t * 13)
        h = s * .40 * k * (1 + .08 * math.sin(t * 11))
        for q, col in ((1, "#ff9a2e"), (.62, "#ffe08a")):
            c.drawPath(blob([(x - s * .075 * q * k ** .5, y - s * .74), (x - s * .06 * q + w * .3, y - s * .74 - h * .45 * q), (x + w, y - s * .74 - h * q), (x + s * .06 * q + w * .3, y - s * .74 - h * .45 * q), (x + s * .075 * q * k ** .5, y - s * .74), (x, y - s * .68)]), ink(col, blur=s * .01))


# ---------- море и тропики ----------
SEA = {"day": dict(sky=(["#2f9fd4", "#6cc8e6", "#bdeeee", "#e8fbf2"], [0, .22, .42, .52]), sea=["#1f8fb8", "#2fb0c4", "#5fd6cc", "#a9f0dc"], cloud=("#ffffff", "#bfe2f0"), sand=["#fbe9bb", "#efd196", "#cfa564"], foam="#ffffff"),
       "sunset": dict(sky=(["#3a3f7a", "#a85f86", "#f39a6a", "#ffd58a"], [0, .20, .38, .50]), sea=["#8a5a7a", "#a9708a", "#c98f8a", "#e8b898"], cloud=("#ffc8a0", "#a86a8a"), sand=["#f2cd9a", "#d9a878", "#a87858"], foam="#ffeede"),
       "night": dict(sky=(["#050d1f", "#0c2140", "#1c4468", "#3a7290"], [0, .20, .40, .50]), sea=["#103450", "#16465f", "#1f5e70", "#2f7a84"], cloud=("#4a6c8c", "#1c3654"), sand=["#7f8ba0", "#5f6b84", "#3c465e"], foam="#dff2ff"),
       "storm": dict(sky=(["#1c2c40", "#34495f", "#587086", "#7f98a4"], [0, .20, .40, .50]), sea=["#2a4c5c", "#34606c", "#42767e", "#5a9092"], cloud=("#7a8fa0", "#3a4f62"), sand=["#a99c84", "#857a66", "#5a5246"], foam="#e8f4f6")}


def cloud(c, x, y, s, seed=1, col="#ffffff", sh="#bfe2f0", a=1.):
    r = random.Random(seed)
    P = skia.Path()
    n = r.randint(5, 7)
    for i in range(n):
        u = (i + .5) / n * 2 - 1
        q = s * (.34 - .17 * u * u) * r.uniform(.85, 1.15)
        P.addCircle(x + u * s * .95, y - q * .62, q)
    P.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - s * 1.12, y - s * .17, x + s * 1.12, y + s * .03), s * .1, s * .1))
    P.setFillType(skia.PathFillType.kWinding)
    c.drawPath(P, ink("#000", a, shader=lin((0, y - s * .55), (0, y + s * .04), [col, col, sh], [0, .45, 1]), blur=s * .012))


class Sea:
    """Море с горизонтом YH: небо, облака, волны; берег рисует beach()."""

    def __init__(s, kind="day", YH=820, seed=3, stars=0, clouds=5, isle=True):
        P = SEA[kind]
        s.kind, s.YH, s.P = kind, YH, P
        s.sky = sky(*P["sky"])
        r = random.Random(seed)
        s.cl = [bake(lambda c, i=i, q=q: cloud(c, 540, 400, q, seed + i, *P["cloud"], a=.94), None) for i, q in enumerate([r.uniform(110, 230) for _ in range(clouds)])]
        s.cp = [(r.uniform(-100, 1180) - 540, YH - r.uniform(90, 620) - 400, r.uniform(5, 14)) for _ in range(clouds)]
        s.cp.sort(key=lambda q: q[1])

        def sea(c):
            c.drawRect(skia.Rect.MakeLTRB(-MX, YH, W + MX, H + MY), ink("#000", shader=lin((0, YH), (0, YH + 620), P["sea"], [0, .22, .62, 1])))
            for i in range(60):
                u = r.random() ** 1.6
                y, w = YH + 6 + 560 * u, 60 + 260 * u
                x = r.uniform(-MX, W + MX)
                c.drawPath(poly(cr([(x - w, y), (x, y - 3 - 8 * u), (x + w, y)], 5), False), ink(mix(P["sea"][min(3, int(u * 4))], "#ffffff", .28), .5, 2 + 6 * u))
            if isle:
                c.drawPath(poly(cr([(770, YH + 2), (800, YH - 34), (856, YH - 66), (905, YH - 40), (960, YH - 50), (1010, YH - 20), (1040, YH + 2)], 6)), ink(mix(P["sea"][0], P["sky"][0][2], .45)))
            c.drawRect(skia.Rect.MakeLTRB(-MX, YH - 3, W + MX, YH + 4), ink(mix(P["sea"][0], "#ffffff", .35), .55, blur=2))
        s.sea = bake(sea, None)
        q = np.random.default_rng(seed)
        s.st = np.stack([q.uniform(-60, W + 60, stars), q.uniform(-60, YH - 40, stars), .9 + 2.4 * q.random(stars) ** 3, q.uniform(.85, 1, stars), q.uniform(.9, 1, stars), np.ones(stars), q.uniform(.35, 1, stars)], 1) if stars else None
        s.sr = q.uniform(.3, 1.4, stars), q.uniform(0, 6.3, stars)

    def back(s, S, t, tint=(1, 1, 1), ps=.18):
        S.put(s.sky, .03, tint=tint)
        if s.st is not None:
            P = s.st.copy()
            P[:, 6] *= .6 + .4 * np.sin(t * s.sr[0] * 2 + s.sr[1])
            S.dots(P, add=True, p=.03)
        for c, (dx, dy, v) in zip(s.cl, s.cp):
            S.put(c, .06, dx=(dx + v * t + 800) % 1700 - 800, dy=dy, tint=tint)
        S.put(s.sea, ps, tint=tint)

    def waves(s, S, t, y1=1300, n=9, k=1., a=.8, ps=.4):
        """Гребни волн идут к берегу."""
        def d(c):
            for i in range(n):
                u = ((i + t * .10) / n) % 1
                q = u ** 1.55
                y = s.YH + 10 + (y1 - s.YH - 10) * q
                A, w = (3 + 15 * q) * k, 1.4 + 6.5 * q
                X = np.arange(-60, W + 80, 26)
                Y = y + A * np.sin(X * .0085 / (.35 + q) + i * 2.1 + t * .6) * .5 + A * .4 * np.sin(X * .021 / (.35 + q) - t * .9 + i)
                fa = a * min(1, u * 6) * min(1, (1 - u) * 8)
                c.drawPath(poly(np.stack([X, Y + w * 1.3], 1), False), ink(mul(s.P["sea"][1], .72), .45 * fa, w * 2.2, blur=w * .5))
                c.drawPath(poly(np.stack([X, Y], 1), False), ink(mix(s.P["sea"][3], "#ffffff", .5), .75 * fa, w))
                r = random.Random(i * 7 + int(i + t * .10) // n)
                for _ in range(5):                     # клочья пены
                    j = r.randrange(len(X) - 5)
                    m = r.randint(3, 5)
                    c.drawPath(poly(np.stack([X[j:j + m], Y[j:j + m] - w * .3], 1), False), ink(s.P["foam"], .85 * fa, w * 1.25))
        S.vec(d, ps)


def sand(c, f, cols, seed=3, y1=None, shells=True):
    """Песок под линией f: рябь, ракушки."""
    r = random.Random(seed)
    X = range(-MX - 40, W + MX + 60, 14)
    y0 = min(f(x) for x in X)
    y1 = y1 or H + MY
    b = poly([(x, f(x)) for x in X] + [(W + MX + 60, y1), (-MX - 40, y1)])
    c.drawPath(b, ink("#000", shader=lin((0, y0), (0, y1), cols)))
    c.save()
    c.clipPath(b, skia.ClipOp.kIntersect, True)
    for i in range(16):
        y = y0 + 30 + (y1 - y0) * ((i + .5) / 16) ** 1.1
        P = [(x, y + (f(x) - y0) * (1 - i / 16) + 7 * math.sin(x * .012 + i * 1.7) + 4 * math.sin(x * .031 + i)) for x in X]
        c.drawPath(poly(P, False), ink(mul(cols[2], .92), .20, 8 + i * .6, blur=5))
        c.drawPath(poly([(x, q - 7) for x, q in P], False), ink("#ffffff", .22, 5, blur=3))
    for _ in range(900):
        x, y = r.uniform(-MX, W + MX), r.uniform(y0, y1)
        c.drawCircle(x, y, r.uniform(.8, 2.4), ink(r.choice(["#ffffff", mul(cols[2], .8), mul(cols[1], .85)]), r.uniform(.25, .6)))
    if shells:
        for _ in range(7):
            x = r.uniform(-60, W + 60)
            y = max(f(x) + 60, r.uniform(y0 + 120, y1 - 120))
            q = r.uniform(12, 20)
            col = r.choice(["#ffd9c9", "#fff3e0", "#f2b8a8"])
            c.save()
            c.translate(x, y)
            c.rotate(r.uniform(-50, 50))
            c.drawPath(blob([(0, q * .7), (-q, 0), (-q * .7, -q * .7), (0, -q), (q * .7, -q * .7), (q, 0)]), ink("#000", shader=lin((0, -q), (0, q), [col, mul(col, .75)])))
            for j in range(-2, 3):
                c.drawLine(0, q * .6, j * q * .36, -q * .8, ink(mul(col, .62), .7, 1.6))
            c.restore()
    c.restore()


def seacol(kind, y, YH):
    """Цвет моря на высоте y — чтобы прибой сходился с водой."""
    c = SEA[kind]["sea"]
    u = clamp((y - YH) / 620)
    P = [0, .22, .62, 1]
    for i in range(3):
        if u <= P[i + 1]:
            return mix(c[i], c[i + 1], (u - P[i]) / (P[i + 1] - P[i]))
    return c[3]


def wash(S, t, y0, ys, col, foam="#ffffff", a=.72, A=16., deep=None, seed=0, ya=None):
    """Вода поверх песка: от y0 до рваной кромки ys (мировые y), пена по краю."""
    X = np.arange(-60, W + 80, 18)
    e = ys + A * np.sin(X * .0062 + t * .7 + seed) + A * .5 * np.sin(X * .017 - t * 1.1 + seed) + A * .22 * np.sin(X * .043 + t * 1.6)

    def d(c):
        P = np.stack([X, e], 1)
        b = poly(np.concatenate([P, [(W + 80, y0), (-60, y0)]]))
        c.drawPath(b, ink("#000", shader=lin((0, y0), (0, float(e.max())), [deep or col, col, mix(col, "#ffffff", .25)], None, [min(1, a + .22), a, a * .55])))
        for w, dy, al in ((22, -4, .35), (11, 0, .92)):
            c.drawPath(poly(P + [0, dy], False), ink(foam, al, w, blur=1.5 if w > 12 else 0))
        r = random.Random(seed + 3)
        for i in range(60):
            j = r.randrange(len(X))
            q = r.uniform(3, 10)
            c.drawCircle(float(X[j]) + r.uniform(-9, 9), float(e[j]) - r.uniform(4, 60), q, ink(foam, .55 * r.random(), 2.4))
    S.vec(d)
    return e


def frond(c, x, y, L, ang, col="#5fae3f", col2="#1f5a2c", seed=0, droop=.55, w=.27):
    """Пальмовый лист: ang — направление (рад, вверх > 0), свисает."""
    r = random.Random(seed)
    k = 1 if math.cos(ang) >= 0 else -1
    P = [np.array([x, y], float)]
    a = ang
    n = 22
    for i in range(n):
        a -= k * droop / n * (1 + 1.5 * i / n) * 1.5
        P.append(P[-1] + np.array([math.cos(a), -math.sin(a)]) * L / n)
    P = np.array(P)
    for side in (1, -1):
        for i in range(2, n):
            t = i / n
            d = P[min(n, i + 1)] - P[i - 1]
            d /= np.linalg.norm(d)
            m = np.array([-d[1], d[0]]) * side
            ln = L * w * math.sin(math.pi * (t * .88 + .10)) ** .7 * r.uniform(.88, 1.1)
            e = P[i] + m * ln * .80 + d * ln * .62 + np.array([0, ln * .22])
            q = skia.Path()
            q.moveTo(*map(float, P[i] - d * L * .014))
            q.quadTo(*map(float, (P[i] + e) / 2 + d * ln * .18), *map(float, e))
            q.quadTo(*map(float, (P[i] + e) / 2 - d * ln * .05 + m * ln * .02), *map(float, P[i] + d * L * .012))
            q.close()
            c.drawPath(q, ink(mix(col if side * k < 0 else mul(col, .82), col2, r.random() * .45)))
    c.drawPath(poly(P, False), ink(mix(col, "#e8e08a", .5), 1, max(2, L * .014)))


def palm_trunk(c, x, y, h, lean=.2, w=30, seed=1, col="#a98258"):
    """Ствол пальмы кольцами; возвращает макушку."""
    P = cr([(x, y), (x + lean * h * .16, y - h * .34), (x + lean * h * .52, y - h * .70), (x + lean * h, y - h)], 14)
    n = len(P)
    r = random.Random(seed)
    for i in range(n - 1):
        t = i / n
        q = w * (1.25 - .55 * t) * (1 + .55 * math.exp(-t * 16))
        d = P[i + 1] - P[i]
        d = d / max(1e-6, np.linalg.norm(d))
        m = np.array([-d[1], d[0]])
        z = [P[i] - m * q, P[i] + m * q, P[i + 1] + m * q * .90 + d * 5, P[i + 1] - m * q * .90 + d * 5]
        cl = mul(col, r.uniform(.92, 1.08))
        c.drawPath(poly(z), ink("#000", shader=lin(tuple(map(float, z[1])), tuple(map(float, z[0])), [mul(cl, 1.25), cl, mul(cl, .55)], [0, .5, 1])))
        c.drawPath(poly([z[0], z[1]], False), ink(mul(cl, .5), .8, max(2, w * .10)))
    return tuple(map(float, P[-1]))


def palm_crown(c, x, y, L, seed=2, n=11, cols=("#6fbf45", "#4f9f3a", "#3a8234"), dark="#17492a", nuts=3):
    r = random.Random(seed)
    A = [(i + .5) / n for i in range(n)]
    for z in (0, 1):
        for i, u in enumerate(A):
            if (i % 2) != z:
                continue
            a = lerp(-.42, math.pi + .42, u) + r.uniform(-.08, .08)
            frond(c, x, y, L * r.uniform(.86, 1.08) * (.86 if z == 0 else 1), a, mul(cols[i % 3], .72 if z == 0 else 1), dark, seed * 31 + i, r.uniform(.70, 1.0))
        if z == 0:
            for i in range(nuts):
                coconut(c, x + (i - (nuts - 1) / 2) * L * .10, y + L * .055 + (i % 2) * L * .03, L * .062)


def coconut(c, x, y, r, col="#7a5230"):
    c.drawCircle(x, y, r, ink("#000", shader=lin((x - r * .7, y - r * .7), (x + r * .7, y + r), [mul(col, 1.5), col, mul(col, .5)])))
    q = random.Random(int(x))
    for _ in range(9):
        a = q.uniform(0, 6.28)
        d = q.uniform(0, .7) * r
        X, Y = x + math.cos(a) * d, y + math.sin(a) * d
        c.drawLine(X, Y, X + r * .22, Y + r * .10, ink(mul(col, q.choice([.6, 1.6])), .6, max(1.2, r * .07)))
    for dx, dy in ((-.16, -.30), (.14, -.32), (.0, -.10)):
        c.drawCircle(x + dx * r, y + dy * r, r * .10, ink("#2a180c"))


def shell(c, x, y, r, u=0., t=0., col="#8a5e38"):
    """Половинка кокоса с водой уровня u; x, y — дно."""
    b = poly([(x + r * math.cos(a), y - r * .92 + r * .92 * math.sin(a)) for a in np.linspace(0, math.pi, 22)])
    c.drawPath(b, ink("#000", shader=lin((x - r, y - r), (x + r * .6, y), [mul(col, 1.35), col, mul(col, .5)])))
    q = random.Random(int(r))
    for _ in range(12):
        a = q.uniform(.3, 2.8)
        X, Y = x + r * .9 * math.cos(a), y - r * .92 + r * .84 * math.sin(a)
        c.drawLine(X, Y, X - r * .1, Y - r * .10, ink(mul(col, .5), .6, max(1.4, r * .03)))
    c.drawOval(skia.Rect.MakeLTRB(x - r, y - r * 1.10, x + r, y - r * .74), ink("#f6ecd9"))
    c.drawOval(skia.Rect.MakeLTRB(x - r * .88, y - r * 1.06, x + r * .88, y - r * .78), ink("#d9c6a4"))
    if u > .02:
        k = .55 + .33 * u
        yy = y - r * (.80 + .12 * u)
        c.drawOval(skia.Rect.MakeLTRB(x - r * k, yy - r * .12 * k, x + r * k, yy + r * .13 * k), ink("#000", shader=lin((x - r, 0), (x + r, 0), ["#dff8ff", "#7fd0ee", "#4fa8d0"])))
        c.drawOval(skia.Rect.MakeLTRB(x - r * k * .6, yy - r * .06 * k, x + r * k * .1, yy + r * .01), ink("#ffffff", .6))


def clip_put(S, spr, P, **k):
    """Слой внутри многоугольника (базовые координаты): через маску поверх копии кадра."""
    if eng.DRY or isinstance(spr, eng._Nul):
        return
    q = np.array([S.pt(x, y) for x, y in P])
    y0, y1 = int(max(0, math.floor(q[:, 1].min()) - 1)), int(min(H, math.ceil(q[:, 1].max()) + 2))
    if y1 <= y0:
        return
    A = S.D[..., :3].copy()
    S.put(spr, 1, **k)
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [np.round(q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    b = m < 255
    a = (m.astype(np.float32) / 255)[..., None]
    D = S.D[..., :3]
    D[b] = (A[b] * (1 - a[b]) + D[b] * a[b]).astype(np.uint8)
