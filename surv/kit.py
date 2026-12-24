"""Рисовальный набор: слои, дерево, листва, трава, доски, свет. Всё кодом, без картинок ИИ."""
import math
import random

import cv2
import numpy as np
import skia

W, H = 1080, 1920
R = "/home/claude/surv"


def rgb(h):
    if not isinstance(h, str):
        return h
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(x * 2 for x in h)
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def C(h, a=1.0):
    r, g, b = rgb(h)
    return skia.Color(int(max(0, min(255, r))), int(max(0, min(255, g))), int(max(0, min(255, b))), int(round(255 * max(0, min(1, a)))))


def mix(a, b, t):
    a, b = rgb(a), rgb(b)
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def mul(a, k):
    a = rgb(a)
    return tuple(max(0, min(255, x * k)) for x in a)


def pal(cols, t):
    t = max(0, min(.9999, t)) * (len(cols) - 1)
    i = int(t)
    return mix(cols[i], cols[i + 1], t - i)


def ink(col="#000000", a=1.0, sw=None, blur=0, cap="r", shader=None, mode=None, dash=None, wob=None):
    p = skia.Paint(AntiAlias=True, Color=C(col, a))
    if sw is not None:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(sw)
        p.setStrokeCap({"r": skia.Paint.kRound_Cap, "b": skia.Paint.kButt_Cap, "s": skia.Paint.kSquare_Cap}[cap])
        p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if shader is not None:
        p.setShader(shader)
    if mode is not None:
        p.setBlendMode(mode)
    e = None
    if dash:
        e = skia.DashPathEffect.Make(list(dash), 0)
    if wob:
        w = skia.DiscretePathEffect.Make(wob[0], wob[1], wob[2] if len(wob) > 2 else 0)
        e = skia.PathEffect.MakeCompose(e, w) if e else w
    if e:
        p.setPathEffect(e)
    return p


def lin(p0, p1, cols, pos=None, al=None):
    al = al or [1] * len(cols)
    return skia.GradientShader.MakeLinear(points=[skia.Point(*p0), skia.Point(*p1)], colors=[C(c, a) for c, a in zip(cols, al)], positions=pos)


def radg(c, r, cols, pos=None, al=None):
    al = al or [1] * len(cols)
    return skia.GradientShader.MakeRadial(center=skia.Point(*c), radius=r, colors=[C(k, a) for k, a in zip(cols, al)], positions=pos)


def poly(pts, close=True):
    p = skia.Path()
    p.moveTo(*map(float, pts[0]))
    for q in pts[1:]:
        p.lineTo(float(q[0]), float(q[1]))
    if close:
        p.close()
    return p


def cr(pts, n=12, close=False):
    """Сглаженная ломаная (Catmull–Rom) через точки."""
    P = [np.array(p, float) for p in pts]
    if close:
        P = [P[-1]] + P + [P[0], P[1]]
    else:
        P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]
    o = []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i - 1:i + 3]
        for k in range(n):
            t = k / n
            o.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    if not close:
        o.append(P[-2])
    return np.array(o)


def blob(pts, n=10):
    return poly(cr(pts, n, True))


class Layer:
    """Прозрачный слой: a — пиксели RGBA (premul), c — холст Skia."""

    def __init__(s, w=W, h=H):
        s.a = np.zeros((h, w, 4), np.uint8)
        s.s = skia.Surface(s.a, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)
        s.c = s.s.getCanvas()


_n = {}


def noise(w, h, cell, seed=0, oct=3):
    k = (w, h, cell, seed, oct)
    if k not in _n:
        r = np.random.default_rng(seed)
        o = np.zeros((h, w), np.float32)
        amp, tot = 1., 0.
        for i in range(oct):
            c = max(2, cell / 2 ** i)
            g = r.random((int(h / c) + 3, int(w / c) + 3), np.float32)
            o += amp * cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)
            tot += amp
            amp *= .5
        _n[k] = o / tot
    return _n[k]


# ---------- кора и ветки ----------
def limb(c, pts, rad, seed=1, base="#6f4d37", lo="#3a271e", hi="#a57c58", lit=-.55, crack=1.0, n=26, rough=.045, moss=0.0):
    """Ствол или ветка вдоль оси pts с полуширинами rad: объём полосами, трещины коры, блики."""
    r = random.Random(seed)
    P = cr(pts, 14)
    t = np.linspace(0, 1, len(P))
    Rr = np.interp(t, np.linspace(0, 1, len(rad)), rad)
    T = np.gradient(P, axis=0)
    T /= np.maximum(1e-6, np.linalg.norm(T, axis=1))[:, None]
    N = np.stack([-T[:, 1], T[:, 0]], 1)
    if N[len(N) // 2, 0] < 0:
        N = -N
    ph = [r.random() * 9 for _ in range(6)]
    wl = 1 + rough * (np.sin(t * 23 + ph[0]) + .6 * np.sin(t * 51 + ph[1]))
    wr = 1 + rough * (np.sin(t * 19 + ph[2]) + .6 * np.sin(t * 47 + ph[3]))
    LL, RR = P - N * (Rr * wl)[:, None], P + N * (Rr * wr)[:, None]
    out = poly(np.concatenate([LL, RR[::-1]]))
    c.save()
    c.clipPath(out, skia.ClipOp.kIntersect, True)
    c.drawPath(out, ink(base))

    def at(u):
        k = np.where(u < 0, -u * 0 + 1, 1)
        w = wl if u < 0 else wr
        return P + N * (u * Rr * w)[:, None] * k[:, None] if np.ndim(k) else P + N * (u * Rr * w)[:, None]
    for i in range(n):
        u0, u1 = -1 + 2 * i / n, -1 + 2 * (i + 1) / n + .035
        th = math.asin(max(-1, min(1, (u0 + u1) / 2)))
        b = max(0, math.cos(th - math.asin(lit)))
        b = .12 + .88 * b ** 1.25
        c.drawPath(poly(np.concatenate([at(u0), at(min(1, u1))[::-1]])), ink(pal([lo, base, hi], b * .86 + r.uniform(-.05, .05))))
    L = np.linalg.norm(P[-1] - P[0])
    m = max(6, int(crack * 34 * (np.mean(Rr) / 60) ** .5 * max(.4, L / 700)))
    for _ in range(m):
        u, s0 = r.uniform(-.93, .93), r.random()
        ln = r.uniform(.04, .2)
        k = np.arange(int(s0 * (len(P) - 1)), min(len(P), int((s0 + ln) * len(P)) + 3))
        if len(k) < 4:
            continue
        q = np.linspace(0, 1, len(k))
        uu = u + .05 * np.sin(q * r.uniform(4, 11) + r.random() * 6)
        ax = P[k] + N[k] * (uu * Rr[k])[:, None]
        w = (Rr[k] * r.uniform(.018, .06) * np.sin(np.pi * (q * .94 + .03)))[:, None] * math.sqrt(max(.1, 1 - u * u))
        c.drawPath(poly(np.concatenate([ax - N[k] * w, (ax + N[k] * w)[::-1]])), ink(mul(lo, .72), r.uniform(.45, .9)))
        c.drawPath(poly(np.concatenate([ax + N[k] * w, (ax + N[k] * w * 2.1)[::-1]])), ink(hi, r.uniform(.12, .34)))
    if moss:
        for _ in range(int(moss * 16)):
            s0, u0 = r.random() ** 1.5 * .9, -.95 + .9 * r.random() ** 1.8
            for _ in range(r.randint(30, 80)):
                i = int(max(0, min(1, s0 + r.gauss(0, .022))) * (len(P) - 1))
                u = max(-1, min(1, u0 + r.gauss(0, .13)))
                x, y = P[i] + N[i] * u * Rr[i]
                c.drawCircle(float(x), float(y + r.gauss(0, 5)), r.uniform(1.6, 5.2), ink(pal(["#3f5a26", "#64832f", "#93ad48"], r.random()), .8))
    c.restore()
    return P, Rr, N, out


# ---------- листва ----------
_atlas = None


def leaf_atlas():
    global _atlas
    if _atlas is None:
        S = 64
        l = Layer(S * 4, S)
        for i in range(4):
            c = l.c
            c.save()
            c.translate(S * i + S / 2, S / 2)
            if i < 2:                                  # дубовый лист с лопастями
                k = 1 if i == 0 else .82
                pts = [(0, -29), (7 * k, -23), (6 * k, -17), (13 * k, -12), (9 * k, -5), (15 * k, 2), (9 * k, 8), (11 * k, 15), (4, 20), (0, 28)]
            else:                                      # простой лист
                k = 1 if i == 2 else .72
                pts = [(0, -30), (8 * k, -18), (13 * k, -4), (11 * k, 10), (5 * k, 20), (0, 29)]
            full = pts + [(-x, y) for x, y in pts[-2:0:-1]]
            p = blob(full, 6)
            c.drawPath(p, ink("#ffffff"))
            c.save()
            c.clipPath(p, skia.ClipOp.kIntersect, True)
            c.drawRect(skia.Rect.MakeLTRB(0, -32, 32, 32), ink("#000000", .20))
            c.restore()
            c.drawLine(0, -26, 0, 29, ink("#000000", .26, 1.6))
            for y in (-14, -4, 6):
                c.drawLine(0, y + 5, 9, y - 2, ink("#000000", .16, 1.1))
                c.drawLine(0, y + 5, -9, y - 2, ink("#000000", .16, 1.1))
            c.restore()
        _atlas = l.s.makeImageSnapshot()
    return _atlas


def leaves(c, items):
    """items: (x, y, размер, угол, цвет, вид). Рисует одним вызовом."""
    if not items:
        return
    S = 64
    xf, tx, cl = [], [], []
    for x, y, s, a, col, k in items:
        q = s / S
        xf.append(skia.RSXform.MakeFromRadians(q, a, x, y, S / 2, S / 2))
        tx.append(skia.Rect.MakeXYWH(S * k, 0, S, S))
        cl.append(C(col))
    c.drawAtlas(leaf_atlas(), xf, tx, cl, skia.BlendMode.kModulate, skia.SamplingOptions(skia.FilterMode.kLinear), None, skia.Paint(AntiAlias=True))


LEAF = ["#17351f", "#24542c", "#3a7436", "#5f9a42", "#93bd50", "#c9d873"]


def crown(c, cl, seed=3, size=30, cols=LEAF, light=(-.5, -.86), dens=1.0, hole=.0):
    """Крона из шапок листвы cl: (x, y, rx, ry, z) — z 0 сзади … 1 спереди."""
    r = random.Random(seed)
    for x, y, rx, ry, z in sorted(cl, key=lambda q: q[4]):
        # тёмная подложка шапки, чтобы сквозь неё не просвечивало насквозь
        c.drawOval(skia.Rect.MakeLTRB(x - rx * .8, y - ry * .78, x + rx * .8, y + ry * .78), ink(pal(cols, .02 + .10 * z)))
        n = int(dens * rx * ry * 3.14 / (size * size) * 5.2)
        it = []
        for i in range(n):
            a = r.random() * 6.283
            q = r.random() ** .5 * (1.06 if r.random() < .9 else 1.2)
            dx, dy = math.cos(a) * q, math.sin(a) * q
            b = max(0., .5 + .5 * (dx * light[0] + dy * light[1]))
            if r.random() < hole:
                continue
            v = .03 + .80 * b ** 1.5 * (.5 + .5 * z) + r.uniform(-.10, .14) + (.12 if q > .8 and b > .72 else 0)
            it.append((v, x + dx * rx, y + dy * ry, size * r.uniform(.7, 1.25), a + 1.57 + r.uniform(-1, 1), pal(cols, v), r.randrange(4)))
        it.sort(key=lambda k: k[0] + r.uniform(-.16, .16))
        leaves(c, [k[1:] for k in it])


# ---------- трава, папоротник, грибы ----------
def grass(c, yf, x0, x1, n, h, cols, seed=1, lean=.0, w=5):
    r = random.Random(seed)
    for x in sorted(r.uniform(x0, x1) for _ in range(n)):
        y, hh = yf(x) + 6, h * r.uniform(.45, 1.15)
        d = hh * (lean + r.uniform(-.5, .5))
        p = skia.Path()
        ww = w * r.uniform(.6, 1.2)
        p.moveTo(x - ww, y)
        p.quadTo(x - ww * .4 + d * .25, y - hh * .6, x + d, y - hh)
        p.quadTo(x + ww * .6 + d * .25, y - hh * .5, x + ww, y)
        p.close()
        c.drawPath(p, ink(pal(cols, r.random())))


def fern(c, x, y, s, a, col, col2, seed=0):
    r = random.Random(seed)
    k = 1 if a > 0 else -1
    P = cr([(x, y), (x + k * s * .22, y - s * .55), (x + k * s * .62, y - s * .78), (x + k * s * 1.0, y - s * .62)], 10)
    c.drawPath(poly(P, False), ink(col2, 1, max(1.5, s * .016)))
    for i in range(3, len(P) - 1):
        t = i / len(P)
        d = P[i + 1] - P[i]
        d = d / np.linalg.norm(d)
        n = np.array([-d[1], d[0]])
        ln = s * .27 * math.sin(math.pi * (t * .86 + .12)) * r.uniform(.9, 1.1)
        for sd in (-1, 1):
            e = P[i] + n * sd * ln + d * ln * .55
            m = (P[i] + e) / 2 + d * ln * .16
            q = skia.Path()
            q.moveTo(*map(float, P[i] - d * s * .014))
            q.quadTo(*map(float, m - d * ln * .1), *map(float, e))
            q.quadTo(*map(float, m + d * ln * .14), *map(float, P[i] + d * s * .02))
            q.close()
            c.drawPath(q, ink(mix(col, col2, r.random() * .6)))


def mushroom(c, x, y, s, col="#c8553a"):
    c.drawPath(blob([(x - s * .16, y), (x - s * .12, y - s * .5), (x + s * .12, y - s * .5), (x + s * .18, y)]), ink("#e9dcc0"))
    p = blob([(x - s * .5, y - s * .42), (x - s * .3, y - s * .82), (x + s * .05, y - s * .95), (x + s * .38, y - s * .78), (x + s * .52, y - s * .42), (x, y - s * .36)])
    c.drawPath(p, ink(col))
    for dx, dy, q in ((-.2, -.66, .07), (.1, -.8, .06), (.26, -.6, .08)):
        c.drawCircle(x + dx * s, y + dy * s, q * s, ink("#f6ead0"))


# ---------- доски ----------
def plank(c, q, col, seed=0, along=0, grain=1.0, nails=0, edge=1.0, var=.09, knot=.18):
    """Доска по четырём углам q (по кругу). along=0 — волокна вдоль стороны 0–1, 1 — вдоль 1–2."""
    r = random.Random(seed * 7919 + 13)
    q = [np.array(p, float) for p in q]
    if along:
        q = q[1:] + q[:1]
    a, b, d, e = q[0], q[1], q[2], q[3]               # a→b вдоль волокон, a→e поперёк
    f = lambda s, t: (a + (b - a) * s) * (1 - t) + (e + (d - e) * s) * t
    col = mul(mix(col, "#e8c190" if r.random() < .5 else "#6b4327", r.uniform(0, var * 1.9)), 1 + r.uniform(-var, var))
    p = poly([a, b, d, e])
    th = np.linalg.norm(e - a)
    c.drawPath(p, ink(col))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    m = f(.5, 0), f(.5, 1)
    c.drawPath(p, ink("#000", 1, shader=lin(m[0], m[1], ["#fff0d0", "#fff0d0", "#2a150a", "#2a150a"], [0, .25, .6, 1], [.16, 0, 0, .26])))
    ln = np.linalg.norm(b - a)
    kn = [(r.random(), r.uniform(.25, .75), r.uniform(.12, .22) * th) for _ in range(1 if r.random() < knot * ln / max(60, th * 4) else 0)]
    for i in range(int(grain * max(3, th / 5.5))):
        t0 = r.random()
        ph, am = r.random() * 6, r.uniform(.01, .05)
        pts = []
        for s in np.linspace(-.02, 1.02, 14):
            tt = t0 + am * math.sin(s * r.uniform(2.6, 3.4) + ph)
            for ks, kt, kr in kn:                      # волокна огибают сучок
                ds = (s - ks) * ln
                w = math.exp(-(ds / (kr * 2.2)) ** 2)
                tt += (1 if tt > kt else -1) * w * kr / th * .8
            pts.append(f(s, tt))
        dk = r.random() < .72
        c.drawPath(poly(cr(pts, 3), False), ink("#3b1f10" if dk else "#ffe2b0", r.uniform(.10, .30) if dk else r.uniform(.06, .18), max(.8, th * r.uniform(.008, .03))))
    for ks, kt, kr in kn:
        o = f(ks, kt)
        ang = math.degrees(math.atan2(*(b - a)[::-1]))
        c.save()
        c.translate(*map(float, o))
        c.rotate(ang)
        for z, al in ((1, .45), (.62, .5), (.3, .7)):
            c.drawOval(skia.Rect.MakeLTRB(-kr * 1.25 * z, -kr * .8 * z, kr * 1.25 * z, kr * .8 * z), ink("#40200f", al))
        c.restore()
    c.restore()
    if edge:
        c.drawLine(*map(float, a), *map(float, b), ink("#ffe9c4", .34 * edge, max(1, th * .035)))
        c.drawPath(poly([b, d, e, a], False), ink("#1d0d06", .55 * edge, max(1.1, th * .035)))
    for i in range(nails):
        for s in ((.03 + .02 * (i % 2)), 1 - (.03 + .02 * (i % 2))):
            o = f(s, (i + .5) / nails)
            z = max(1.6, th * .055)
            c.drawCircle(float(o[0]), float(o[1]), z, ink("#2b1a12", .85))
            c.drawCircle(float(o[0] - z * .3), float(o[1] - z * .3), z * .4, ink("#e9d7bd", .7))


def rope(c, pts, w, col="#c9a56a", seed=1):
    P = cr(pts, 14)
    c.drawPath(poly(P, False), ink("#4b3218", 1, w * 1.35))
    c.drawPath(poly(P, False), ink(col, 1, w))
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    for s in np.arange(0, d[-1], w * 1.1):
        i = min(len(P) - 2, int(np.searchsorted(d, s)))
        t = P[i + 1] - P[i]
        t = t / max(1e-6, np.linalg.norm(t))
        n = np.array([-t[1], t[0]])
        a, b = P[i] - n * w * .5 - t * w * .3, P[i] + n * w * .5 + t * w * .3
        c.drawLine(float(a[0]), float(a[1]), float(b[0]), float(b[1]), ink("#7a5427", .75, max(.8, w * .2)))


# ---------- свет и сборка ----------
def lightmap(amb, lamps=(), sun=None, q=4):
    """amb — фон (r, g, b) или (верх, низ); lamps: (x, y, радиус, цвет 0..1, сила); sun: (dx, dy, цвет, сила)."""
    w, h = W // q, H // q
    y, x = np.mgrid[0:h, 0:w].astype(np.float32) * q
    if np.ndim(amb[0]):
        t = (y / H)[..., None]
        L = np.array(amb[0], np.float32) * (1 - t) + np.array(amb[1], np.float32) * t
    else:
        L = np.zeros((h, w, 3), np.float32) + np.array(amb, np.float32)
    if sun:
        dx, dy, col, k = sun
        g = np.clip(.5 + ((x / W - .5) * dx + (y / H - .5) * dy), 0, 1)
        L += g[..., None] * np.array(col, np.float32) * k
    for lx, ly, rr, col, k in lamps:
        f = 1 / (1 + ((x - lx) ** 2 + (y - ly) ** 2) / rr ** 2) ** 1.6
        L += f[..., None] * np.array(col, np.float32) * k
    return cv2.resize(L, (W, H), interpolation=cv2.INTER_LINEAR)


class Frame:
    def __init__(s, top="#0a1a28", bot="#1c4a58", pos=None):
        l = Layer()
        cols = [top, bot] if pos is None else pos[0]
        l.c.drawRect(skia.Rect.MakeWH(W, H), ink("#000", shader=lin((0, 0), (0, H), cols, None if pos is None else pos[1])))
        s.o = l.a[..., :3].astype(np.float32) / 255

    def put(s, l, L=None, fog=None, rim=None, blur=0, al=1.0):
        """Кладёт слой: L — карта света, fog=(цвет, доля), rim=[(dx, dy, цвет 0..1, сила, ширина)]."""
        a = l.a if isinstance(l, Layer) else l
        f = a.astype(np.float32) / 255
        if blur:
            f = cv2.GaussianBlur(f, (0, 0), blur)
        al_ = f[..., 3:] * al
        col = f[..., :3] * al
        if L is not None:
            col = col * L
            col = np.where(col > .7, .7 + .3 * (1 - np.exp(-(col - .7) / .3)), col)      # мягкий пересвет
            col = np.minimum(col, al_)
        if rim:
            A = f[..., 3]
            for dx, dy, rc, k, w in rim:
                M = np.float32([[1, 0, dx], [0, 1, dy]])
                e = np.clip(A - cv2.warpAffine(A, M, (W, H), borderMode=cv2.BORDER_REPLICATE), 0, 1)
                e = cv2.GaussianBlur(e, (0, 0), w) * A
                lum = .35 + .9 * f[..., :3].mean(2) / np.maximum(.05, A)
                col = col + (e * k * al * lum)[..., None] * np.array(rc, np.float32)
        if fog:
            fc = np.array(rgb(fog[0]), np.float32) / 255
            col = col * (1 - fog[1]) + fc * al_ * fog[1]
        s.o = s.o * (1 - al_) + col

    def add(s, l, k=1.0, blur=0):
        a = (l.a if isinstance(l, Layer) else l)[..., :3].astype(np.float32) / 255
        if blur > 6:
            q = 4
            b = cv2.GaussianBlur(cv2.resize(a, (W // q, H // q), interpolation=cv2.INTER_AREA), (0, 0), blur / q)
            a = cv2.resize(b, (W, H), interpolation=cv2.INTER_LINEAR)
        elif blur:
            a = cv2.GaussianBlur(a, (0, 0), blur)
        s.o = 1 - (1 - np.clip(s.o, 0, 1)) * (1 - np.clip(a * k, 0, 1))

    def glow(s, x, y, r, col, k=1.0, p=1.7):
        q = 4
        yy, xx = np.mgrid[0:H // q, 0:W // q].astype(np.float32) * q
        f = np.clip(1 - np.sqrt((xx - x) ** 2 + (yy - y) ** 2) / r, 0, 1) ** p
        g = cv2.resize(f, (W, H), interpolation=cv2.INTER_LINEAR)[..., None] * (np.array(rgb(col), np.float32) / 255) * k
        s.o = 1 - (1 - np.clip(s.o, 0, 1)) * (1 - np.clip(g, 0, 1))

    def mist(s, y, h, col, k, seed=1, cell=420):
        yy = np.arange(H, dtype=np.float32)[:, None]
        b = np.exp(-((yy - y) / h) ** 2)
        n = noise(W, H, cell, seed, 4)
        m = np.clip(b * (.25 + 1.5 * np.clip(n - .28, 0, 1)) * k, 0, 1)[..., None]
        s.o = s.o * (1 - m) + np.array(rgb(col), np.float32) / 255 * m

    def done(s, vig=.42, grain=.022, warm=None, seed=5, sat=1.0, con=1.0):
        o = np.clip(s.o, 0, 1)
        if sat != 1:
            g = o.mean(2, keepdims=True)
            o = np.clip(g + (o - g) * sat, 0, 1)
        if con != 1:
            o = np.clip((o - .5) * con + .5, 0, 1)
        if warm is not None:
            o = o * np.array(warm, np.float32)
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        v = ((x / W - .5) / .74) ** 2 + ((y / H - .47) / .74) ** 2
        o = o * (1 - vig * np.clip(v - .12, 0, 1) ** 1.15)[..., None]
        n = noise(W, H, 5, 77, 2)[..., None] - .5
        o = o * (1 + n * .05)
        o = o + np.random.default_rng(seed).normal(0, grain, (H, W, 1)).astype(np.float32) * (.35 + .65 * (1 - np.abs(o.mean(2, keepdims=True) * 2 - 1)))
        return (np.clip(o, 0, 1) * 255 + .5).astype(np.uint8)


# ---------- текст ----------
_f = {}


def font(name, size, wght=None):
    k = (name, wght)
    if k not in _f:
        path = f"{R}/fonts/{name}.ttf"
        if wght:
            import os
            q = f"{R}/fonts/{name}-{wght}.ttf"
            if not os.path.exists(q):
                from fontTools.ttLib import TTFont
                from fontTools.varLib.instancer import instantiateVariableFont
                instantiateVariableFont(TTFont(path), {"wght": wght}).save(q)
            path = q
        _f[k] = skia.Typeface.MakeFromFile(path)
    f = skia.Font(_f[k], size)
    f.setSubpixel(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


def text(c, s, x, y, f, col="#ffffff", a=1.0, al="c", stroke=None, sh=None):
    w = f.measureText(s)
    x = x - (w / 2 if al == "c" else w if al == "r" else 0)
    if sh:
        c.drawString(s, x + sh[0], y + sh[1], f, ink(sh[2], sh[3], blur=sh[4]))
    if stroke:
        c.drawString(s, x, y, f, ink(stroke[0], 1, stroke[1]))
    c.drawString(s, x, y, f, ink(col, a))
    return w


class Cam:
    """Камера: метры → пиксели. (cx, cy) в метрах попадает в точку (ox, oy) кадра."""

    def __init__(s, cx, cy, ppm, ox=W / 2, oy=H / 2):
        s.cx, s.cy, s.k, s.ox, s.oy = cx, cy, ppm, ox, oy

    def __call__(s, x, y):
        return s.ox + (x - s.cx) * s.k, s.oy - (y - s.cy) * s.k
