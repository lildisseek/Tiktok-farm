"""Движок мультфильма: запечённые слои с параллаксом, свет, ветер, частицы, титры. Рисунок — kit/props/draft."""
import ctypes
import os
import subprocess

cv2_threads = 1
import cv2
cv2.setNumThreads(1)
from draft import *

HERE = os.path.dirname(os.path.abspath(__file__))
if not os.path.exists(f"{HERE}/fx.so") or os.path.getmtime(f"{HERE}/fx.so") < os.path.getmtime(f"{HERE}/fx.c"):
    subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-o", f"{HERE}/fx.so", f"{HERE}/fx.c", "-lm"], check=True)
_fx = ctypes.CDLL(f"{HERE}/fx.so")
_f, _i, _p = ctypes.c_float, ctypes.c_int, ctypes.c_void_p
_fx.spans.argtypes = [_p, _i, _i, _p]
_fx.comp.argtypes = [_p, _i, _i, _p, _i, _i, _p, _p, _f, _i, _p, _p, _i, _i, _f, _i, _i]
_fx.lit.argtypes = [_p, _i, _i, _f, _f, _f, _f, _f, _p, _p, _i, _p, _i, _p, _p, _i]
_fx.glow.argtypes = [_p, _i, _i, _f, _f, _f, _f, _p, _f, _f]
_fx.dots.argtypes = [_p, _i, _i, _i, _p, _i, _f]
_fx.streaks.argtypes = [_p, _i, _i, _i, _p, _p, _p]
_fx.post.argtypes = [_p, _i, _i, _p, _f, _f, _p, _p, _f, _f, _f, _p, _i, _p]
_fx.tone.argtypes = [_p, _i, _i, _p]
_fx.mixf.argtypes = [_p, _p, _i, _f]
_fx.mixm.argtypes = [_p, _p, _p, _i]
_fx.yuv.argtypes = [_p, _i, _i, _p]
_fx.wipe.argtypes = [_p, _p, _i, _i, _p, _f, _i]
FPS = 60
DRY = False                                          # True — собрать только события звука, без рисования


def F32(*a):
    return np.ascontiguousarray(np.array(a, np.float32).ravel())


def _q(a):
    return a.ctypes.data_as(_p)


# ---------- движение ----------
def clamp(x, a=0., b=1.):
    return a if x < a else b if x > b else x


def lerp(a, b, t):
    return a + (b - a) * t


def eo(t, p=3):
    return 1 - (1 - clamp(t)) ** p


def ei(t, p=3):
    return clamp(t) ** p


def eio(t, p=3):
    t = clamp(t)
    return .5 * (2 * t) ** p if t < .5 else 1 - .5 * (2 - 2 * t) ** p


def ss(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def back(t, s=1.5):
    t = clamp(t) - 1
    return t * t * ((s + 1) * t + s) + 1


def spring(t, f=2.6, z=.42):
    """Пружина 0→1: t в секундах, f — частота, z — затухание."""
    if t <= 0:
        return 0.
    w = 2 * math.pi * f
    wd = w * math.sqrt(1 - z * z)
    return 1 - math.exp(-z * w * t) * (math.cos(wd * t) + z * w / wd * math.sin(wd * t))


def seg(t, a, b, e=ss):
    return e(clamp((t - a) / max(1e-6, b - a)))


def pulse(t, a, b, c, d):
    """0 → 1 (a…b) → 0 (c…d)."""
    return ss((t - a) / max(1e-6, b - a)) * (1 - ss((t - c) / max(1e-6, d - c)))


def kf(t, *K):
    """Ключи (время, значение[, кривая к этому ключу]); значение — число, кортеж или массив."""
    if t <= K[0][0]:
        return np.array(K[0][1], float) if np.ndim(K[0][1]) else K[0][1]
    for a, b in zip(K, K[1:]):
        if t < b[0]:
            e = b[2] if len(b) > 2 else ss
            u = e((t - a[0]) / max(1e-6, b[0] - a[0]))
            if np.ndim(a[1]):
                return np.array(a[1], float) * (1 - u) + np.array(b[1], float) * u
            return a[1] * (1 - u) + b[1] * u
    return np.array(K[-1][1], float) if np.ndim(K[-1][1]) else K[-1][1]


def wob(t, seed=0, f=.35):
    """Плавный шум примерно −1…1."""
    s = seed * 1.618
    return .55 * math.sin(6.283 * f * t + s * 5.1) + .3 * math.sin(6.283 * f * 1.93 * t + s * 9.7 + 1) + .15 * math.sin(6.283 * f * 3.7 * t + s * 3.3 + 2)


def hsh(*a):
    x = 0x9E3779B9
    for v in a:
        x = ((x ^ (int(v * 1000) & 0xffffffff)) * 0x01000193 + 0x7F4A7C15) & 0xffffffff
        x ^= x >> 15
    return (x * 2654435761 & 0xffffffff) / 4294967296


# ---------- свет ----------
class Light:
    """amb — верх и низ кадра; sun=(dx, dy, цвет, сила); lamps=[(x, y, радиус, цвет, сила)]; rim=[(dx, dy, цвет, сила, ширина)]; fog=(цвет, доля)."""

    def __init__(s, amb=((1, 1, 1), (1, 1, 1)), sun=None, lamps=(), rim=(), fog=None):
        s.amb, s.sun, s.lamps, s.rim, s.fog = amb, sun, list(lamps), list(rim), fog
        s.pack()

    def pack(s):
        s._a = F32(*s.amb[0], *s.amb[1])
        s._s = F32(s.sun[0], s.sun[1], *s.sun[2], s.sun[3]) if s.sun else F32(0, 0, 0, 0, 0, 0)
        s._l = F32(*[v for l in s.lamps for v in (l[0], l[1], l[2], *l[3], l[4])]) if s.lamps else F32(0)
        s._r = F32(*[v for r in s.rim for v in (r[0], r[1], *r[2], r[3], r[4])]) if s.rim else F32(0)
        s._f = F32(*[v / 255 for v in rgb(s.fog[0])], s.fog[1]) if s.fog else F32(0, 0, 0, 0)

    def but(s, **k):
        d = dict(amb=s.amb, sun=s.sun, lamps=s.lamps, rim=s.rim, fog=s.fog)
        d.update(k)
        return Light(**d)

    def mul(s, k):
        m = lambda c: tuple(v * k for v in c)
        return Light((m(s.amb[0]), m(s.amb[1])), s.sun and (*s.sun[:3], s.sun[3] * k), [(*l[:4], l[4] * k) for l in s.lamps], s.rim, s.fog)


def lit(a, L, ox=0., oy=0., q=1., add=False, rimk=1.):
    h, w = a.shape[:2]
    r = L._r
    if rimk != 1 and L.rim:
        r = F32(*[v for m in L.rim for v in (m[0] * rimk, m[1] * rimk, *m[2], m[3], m[4] * rimk)])
    _fx.lit(_q(a), w, h, ox, oy, q, W, H, _q(L._a), _q(L._s), len(L.lamps), _q(L._l), 0 if add else len(L.rim), _q(r), _q(L._f), int(add))
    return a


NOL = Light()


# ---------- запечённый слой ----------
class Spr:
    def __init__(s, a, x0, y0, q):
        s.a, s.x0, s.y0, s.q = a, x0, y0, q
        s.h, s.w = a.shape[:2]
        s.sp = np.zeros(2 * s.h, np.int32)
        _fx.spans(_q(a), s.w, s.h, _q(s.sp))
        s.lamp = None


class _Nul:
    """Пустышка для сбора звука."""
    a = np.zeros((2, 2, 4), np.uint8)
    x0 = y0 = 0
    q = 1.
    w = h = 2
    lamp = None


MX, MY = 170, 190


def bake(fn, L=None, blur=0, box=None, q=1.35, lamps=(), post=None, trim=True, rimk=None):
    """Нарисовать слой один раз. fn(c) рисует в координатах кадра; box — область; lamps — мерцающие лампы отдельным слоем."""
    if DRY:
        return _Nul()
    x0, y0, x1, y1 = box or (-MX, -MY, W + MX, H + MY)
    if blur > 3:
        q = min(q, 1.0 if blur < 7 else .6)
    w, h = int((x1 - x0) * q), int((y1 - y0) * q)
    l = Layer(w, h)
    l.c.scale(q, q)
    l.c.translate(-x0, -y0)
    r = fn(l.c)
    a = l.a
    if post is not None:
        a = post(a)
    if trim:
        m = a[..., 3]
        ys = np.flatnonzero(m.any(1))
        xs = np.flatnonzero(m.any(0))
        if len(ys) == 0:
            return _Nul()
        pad = int(3 + blur * q * 3)
        j0, j1, i0, i1 = ys[0] - pad, ys[-1] + pad + 1, xs[0] - pad, xs[-1] + pad + 1
        b = np.zeros((j1 - j0, i1 - i0, 4), np.uint8)
        cj0, ci0 = max(0, j0), max(0, i0)
        t = a[cj0:min(h, j1), ci0:min(w, i1)]
        b[cj0 - j0:cj0 - j0 + t.shape[0], ci0 - i0:ci0 - i0 + t.shape[1]] = t
        a, x0, y0 = b, x0 + i0 / q, y0 + j0 / q
    a = np.ascontiguousarray(a)
    lp = None
    if lamps:
        lp = lit(a.copy(), Light(((0, 0, 0), (0, 0, 0)), None, lamps), x0, y0, 1 / q, True)
    if L is not None:
        lit(a, L, x0, y0, 1 / q, rimk=q if rimk is None else rimk)
    if blur:
        a = cv2.GaussianBlur(a, (0, 0), blur * q)
        if lp is not None:
            lp = cv2.GaussianBlur(lp, (0, 0), blur * q)
    s = Spr(a, x0, y0, q)
    s.ret = r
    if lp is not None:
        s.lamp = Spr(lp, x0, y0, q)
    return s


def bake_rgb(im, x0=-MX, y0=-MY, q=1.):
    """Готовая непрозрачная картинка (float 0..1 или uint8 RGB) как слой."""
    if DRY:
        return _Nul()
    if im.dtype != np.uint8:
        im = (np.clip(im + np.random.default_rng(1).random(im.shape[:2] + (1,)) / 255 - .5 / 255, 0, 1) * 255 + .5).astype(np.uint8)
    a = np.ascontiguousarray(np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]))
    return Spr(a, x0, y0, q)


def sky(cols, pos=None, extra=None, q=.5):
    """Небо-градиент с запасом по краям; extra(c) дорисовывает солнце, звёзды и т. п."""
    if DRY:
        return _Nul()
    w, h = int((W + 2 * MX) * q), int((H + 2 * MY) * q)
    y = (np.arange(h, dtype=np.float32) / q - MY) / H
    P = pos or list(np.linspace(0, 1, len(cols)))
    g = np.stack([np.interp(y, P, [rgb(c)[k] for c in cols]) for k in range(3)], 1) / 255
    im = np.repeat(g[:, None], w, 1).astype(np.float32)
    n = noise(w, h, 300 * q, 9, 4)[..., None] - .5
    im = np.clip(im * (1 + .10 * n), 0, 1)
    s = bake_rgb(im, -MX, -MY, q)
    if extra:
        c = skia.Surface(s.a, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType).getCanvas()
        c.scale(q, q)
        c.translate(MX, MY)
        extra(c)
    return s


# ---------- сцена ----------
class Cam2:
    """Состояние камеры кадра: сдвиг (px главного плана), наезд, поворот (°), центр наезда."""

    def __init__(s, x=0., y=0., z=1., r=0., cx=W / 2, cy=H * .47):
        s.x, s.y, s.z, s.r, s.cx, s.cy = x, y, z, r, cx, cy


class Stage:
    def __init__(s):
        s.D = np.zeros((H, W, 4), np.uint8)
        s.D[..., 3] = 255
        s.s = skia.Surface(s.D, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)
        s.c = s.s.getCanvas()
        s.t = 0.
        s.cam = Cam2()
        s.pp = {}

    def begin(s, t, cam=None, clear=None):
        s.t, s.cam, s.pp = t, cam or Cam2(), {}
        if clear:
            s.D[..., :3] = rgb(clear)

    def m(s, p=1.):
        """Преобразование базовых координат плана с параллаксом p в экранные: (a, b, c, d, e, f)."""
        k = s.cam
        z = 1 / max(.05, 1 - p * (1 - 1 / k.z))
        cs, sn = math.cos(math.radians(k.r)) * z, math.sin(math.radians(k.r)) * z
        tx, ty = -k.cx - p * k.x, -k.cy - p * k.y
        return cs, -sn, cs * tx - sn * ty + k.cx, sn, cs, sn * tx + cs * ty + k.cy

    def pt(s, x, y, p=1.):
        a, b, c, d, e, f = s.m(p)
        return a * x + b * y + c, d * x + e * y + f

    def zoom(s, p=1.):
        return 1 / max(.05, 1 - p * (1 - 1 / s.cam.z))

    def put(s, r, p=1., al=1., dx=0., dy=0., sway=None, mode=0, tint=(1, 1, 1), sc=1., scy=None, rot=0., piv=None, lamp=1.):
        """Положить слой. sway=(амплитуда px, частота, ось якоря y, высота): верх качается, у якоря неподвижно. piv — точка поворота/масштаба."""
        if al <= .002 or isinstance(r, _Nul):
            return
        a, b, c, d, e, f = s.m(p)
        # локальное преобразование: масштаб и поворот вокруг piv, потом сдвиг
        px, py = piv or (r.x0 + r.w / r.q / 2, r.y0 + r.h / r.q / 2)
        cs, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        sx, sy = sc, sc if scy is None else scy
        la, lb, ld, le = cs * sx, -sn * sy, sn * sx, cs * sy
        lc, lf = px + dx - la * px - lb * py, py + dy - ld * px - le * py
        A, B, C_ = a * la + b * ld, a * lb + b * le, a * lc + b * lf + c
        D, E, F_ = d * la + e * ld, d * lb + e * le, d * lc + e * lf + f
        # пиксель слоя → база: x = x0 + i/q
        A, B, C_ = A / r.q, B / r.q, C_ + A * r.x0 + B * r.y0
        D, E, F_ = D / r.q, E / r.q, F_ + D * r.x0 + E * r.y0
        det = A * E - B * D
        if abs(det) < 1e-9:
            return
        ia, ib, id_, ie = E / det, -B / det, -D / det, A / det
        M = F32(ia, ib, -(ia * C_ + ib * F_), id_, ie, -(id_ * C_ + ie * F_))
        G, gw, gh, gm = None, 0, 0, 0.
        if sway:
            am, fr, ya, hh = sway[:4]
            sd = sway[4] if len(sway) > 4 else 0.
            gw, gh = 9, 17
            X, Y = np.meshgrid(np.linspace(0, W, gw), np.linspace(0, H, gh))
            I, J = M[0] * X + M[1] * Y + M[2], M[3] * X + M[4] * Y + M[5]
            bx, by = r.x0 + I / r.q, r.y0 + J / r.q
            k = np.clip((ya - by) / hh, 0, 1.6) ** 1.3 if hh else np.ones_like(bx)
            w = 6.283 * fr * s.t + sd
            g1 = np.sin(w - bx * .0042 + by * .0016) * .6 + np.sin(w * 1.73 - bx * .011 + by * .006 + 1.3) * .28 + .12 * np.sin(w * 3.1 + bx * .023 + 4)
            g2 = np.sin(w * 1.31 + bx * .009 - by * .007 + 2)
            G = np.stack([-am * k * g1, -am * .35 * k * g2], 2).astype(np.float32) * r.q
            G = np.ascontiguousarray(G)
            gm = am * 1.7 * r.q
        t = F32(*tint)
        _fx.comp(_q(s.D), W, H, _q(r.a), r.w, r.h, _q(r.sp), _q(M), al, mode, _q(t), _q(G) if G is not None else None, gw, gh, gm, 0, H)
        if r.lamp is not None and lamp > .003:
            z = r.lamp
            _fx.comp(_q(s.D), W, H, _q(z.a), z.w, z.h, _q(z.sp), _q(M), al * lamp, 1, _q(t), _q(G) if G is not None else None, gw, gh, gm, 0, H)

    def dyn(s, fn, L=None, box=None, p=1., al=1., lamps=None, rimk=1.):
        """Нарисовать живой объект вектором и осветить. box — область в базовых координатах."""
        x0, y0, x1, y1 = box or (0, 0, W, H)
        a, b, c, d, e, f = s.m(p)
        P = [(a * x + b * y + c, d * x + e * y + f) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
        i0, j0 = max(-40, int(math.floor(min(q[0] for q in P)))), max(-40, int(math.floor(min(q[1] for q in P))))
        i1, j1 = min(W + 40, int(math.ceil(max(q[0] for q in P)))), min(H + 40, int(math.ceil(max(q[1] for q in P))))
        if i1 - i0 < 3 or j1 - j0 < 3:
            return
        l = Layer(i1 - i0, j1 - j0)
        l.c.translate(-i0, -j0)
        l.c.concat(skia.Matrix.MakeAll(a, b, c, d, e, f, 0, 0, 1))
        fn(l.c)
        z = s.zoom(p)
        if L is not None:
            ox, oy = (i0 - c) / z, (j0 - f) / z
            if lamps is not None:
                L = L.but(lamps=lamps)
            lit(l.a, L, ox, oy, 1 / z, rimk=z * rimk)
        sp = np.zeros(2 * l.a.shape[0], np.int32)
        _fx.spans(_q(l.a), l.a.shape[1], l.a.shape[0], _q(sp))
        _fx.comp(_q(s.D), W, H, _q(l.a), l.a.shape[1], l.a.shape[0], _q(sp), _q(F32(1, 0, -i0, 0, 1, -j0)), al, 0, _q(F32(1, 1, 1)), None, 0, 0, 0, 0, H)

    def vec(s, fn, p=1.):
        """Рисовать прямо в кадр (без света) в базовых координатах."""
        a, b, c, d, e, f = s.m(p)
        s.c.save()
        s.c.concat(skia.Matrix.MakeAll(a, b, c, d, e, f, 0, 0, 1))
        fn(s.c)
        s.c.restore()

    def glow(s, x, y, r, col, k=1., pw=1.8, p=1., ey=1.):
        X, Y = s.pt(x, y, p)
        _fx.glow(_q(s.D), W, H, X, Y, r * s.zoom(p), ey, _q(F32(*[v / 255 for v in rgb(col)])), k, pw)

    def dots(s, P, add=False, hard=0., p=1.):
        """P: (n, 7) — x, y, r, R, G, B, a в базовых координатах."""
        P = np.asarray(P, np.float32).reshape(-1, 7).copy()
        if not len(P):
            return
        a, b, c, d, e, f = s.m(p)
        x, y = P[:, 0].copy(), P[:, 1].copy()
        P[:, 0], P[:, 1] = a * x + b * y + c, d * x + e * y + f
        P[:, 2] *= s.zoom(p)
        P = np.ascontiguousarray(P)
        _fx.dots(_q(s.D), W, H, len(P), _q(P), int(add), hard)

    def streaks(s, P, col="#cfe8ff", mask=None):
        P = np.ascontiguousarray(np.asarray(P, np.float32).reshape(-1, 6))
        _fx.streaks(_q(s.D), W, H, len(P), _q(P), _q(F32(*[v / 255 for v in rgb(col)])), _q(mask) if mask is not None else None)

    def tone(s, top, bot=None):
        _fx.tone(_q(s.D), W, H, _q(F32(*top, *(bot or top))))


# ---------- погода и частицы ----------
def rain_(S, t, n, seed=1, v=1500, ln=(50, 120), a=(.10, .34), w=(1.2, 2.6), sl=-.16, mask=None, col="#cfe8ff"):
    r = np.random.default_rng(seed)
    q = r.uniform(*ln, n)
    vy = v * (.75 + .5 * (q - ln[0]) / max(1, ln[1] - ln[0]))
    sp = H + 300
    y = (r.uniform(0, sp, n) + vy * t) % sp - 200
    x = (r.uniform(0, W + 500, n) + sl * (y + 200)) % (W + 500) - 120
    S.streaks(np.stack([x, y, q * sl, q, r.uniform(*w, n), r.uniform(*a, n)], 1), col, mask)


def snow_(S, t, n, seed=1, v=(60, 190), r_=(1.2, 4.5), wind=0., a=(.35, .95), col=(1, 1, 1), sway=24, p=0.):
    r = np.random.default_rng(seed)
    z = r.random(n)
    vy = v[0] + (v[1] - v[0]) * z
    sp = H + 160
    y = (r.uniform(0, sp, n) + vy * t) % sp - 80
    vx = wind * (.5 + z)
    x = (r.uniform(0, W + 300, n) + vx * t + sway * np.sin(t * r.uniform(.5, 1.6, n) + r.uniform(0, 6.3, n))) % (W + 300) - 150
    R = r_[0] + (r_[1] - r_[0]) * z ** 2
    P = np.stack([x, y, R, *(np.full(n, c) for c in col), r.uniform(*a, n)], 1)
    S.dots(P, p=p)


def motes(S, t, n, seed=2, col=(1, .95, .75), r_=(1.5, 4), a=.5, v=14, box=(0, 0, W, H), p=1.):
    """Пылинки в луче света."""
    r = np.random.default_rng(seed)
    w, h = box[2] - box[0], box[3] - box[1]
    x = box[0] + (r.uniform(0, w, n) + v * t * r.uniform(-.6, 1, n) + 18 * np.sin(t * r.uniform(.2, .8, n) + r.uniform(0, 6, n))) % w
    y = box[1] + (r.uniform(0, h, n) - v * t * r.uniform(.1, 1, n)) % h
    f = .5 + .5 * np.sin(t * r.uniform(.5, 1.7, n) + r.uniform(0, 6, n))
    e = np.minimum(1, np.minimum(y - box[1], box[3] - y) / 80)
    S.dots(np.stack([x, y, r.uniform(*r_, n), *(np.full(n, c) for c in col), a * f * e], 1), add=True, p=p)


def flies(S, t, n, seed=12, box=(30, 860, W - 30, 1600), p=1., col="#d8f26a", s=(5, 12)):
    """Светлячки: блуждают и мигают."""
    r = random.Random(seed)
    for i in range(n):
        x0, y0, z = r.uniform(box[0], box[2]), r.uniform(box[1], box[3]), r.uniform(*s)
        ph, f1, f2 = r.random() * 6.28, r.uniform(.05, .12), r.uniform(.04, .1)
        x = x0 + 70 * math.sin(6.28 * f1 * t + ph) + 26 * math.sin(6.28 * f1 * 2.7 * t + ph * 2)
        y = y0 + 46 * math.sin(6.28 * f2 * t + ph * 1.7) + 16 * math.sin(6.28 * f2 * 3.1 * t + ph)
        b = max(0, math.sin(6.28 * r.uniform(.16, .3) * t + ph * 3)) ** 1.5
        if b < .03:
            continue
        S.glow(x, y, z * 5, col, .6 * b, 2.2, p)
        S.glow(x, y, z * 1.1, "#fbffd0", .95 * b, 1.1, p)


def embers(S, t, x, y, n=22, seed=5, h=520, w=120, p=1., k=1.):
    r = random.Random(seed)
    P = []
    for i in range(n):
        T = r.uniform(1.6, 3.4)
        u = ((t + r.random() * T) % T) / T
        xx = x + r.uniform(-.3, .3) * w + w * .55 * math.sin(u * r.uniform(3, 7) + r.random() * 6) * u
        P.append((xx, y - h * u ** .85 * r.uniform(.6, 1.1), r.uniform(1.6, 4) * (1 - .5 * u), 1, .72 - .35 * u, .3 - .2 * u, k * (1 - u) ** .8 * min(1, u * 8)))
    S.dots(P, add=True, p=p)


def smoke(S, t, x, y, n=9, seed=3, h=420, w=70, col=(.75, .8, .86), a=.22, r_=(14, 90), wind=60, p=1., rate=.16):
    P = []
    for i in range(n):
        u = (t * rate + i / n) % 1
        k = i * 1.7 + seed
        P.append((x + wind * u ** 1.4 + w * .3 * math.sin(u * 5 + k) * u, y - h * u, r_[0] + (r_[1] - r_[0]) * u ** .8, *col, a * min(1, u * 7) * (1 - u) ** 1.3))
    S.dots(P, p=p)


def puff(S, t, x, y, t0, n=10, seed=1, s=1., col=(.86, .76, .6), a=.5, p=1.):
    """Облачко пыли от удара в момент t0."""
    u = (t - t0) / .7
    if not 0 <= u < 1:
        return
    r = random.Random(seed)
    P = []
    for i in range(n):
        an = r.uniform(3.4, 6.0)
        d = 70 * s * eo(u) * r.uniform(.4, 1.1)
        P.append((x + math.cos(an) * d * 1.5, y + math.sin(an) * d * .6, s * r.uniform(8, 22) * (.5 + u), *col, a * (1 - u) ** 1.6))
    S.dots(P, p=p)


def fall(S, t, n, seed=4, cols=("#c98b36", "#a5652f", "#d9a33f", "#8a9a3f"), v=70, size=(16, 32), p=1.2, L=None, wind=30, al=1.):
    """Падающие листья: порхают и крутятся."""
    r = random.Random(seed)
    it = []
    for i in range(n):
        vy = v * r.uniform(.6, 1.3)
        x0, y0, ph = r.uniform(-100, W + 100), r.uniform(0, H + 200), r.random() * 6.28
        f = r.uniform(.25, .5)
        y = (y0 + vy * t) % (H + 200) - 100 + 14 * math.sin(6.28 * f * 2 * t + ph)
        x = (x0 + wind * t + 60 * math.sin(6.28 * f * t + ph) + 200) % (W + 300) - 150
        s = r.uniform(*size)
        it.append((x, y, s * (.45 + .55 * abs(math.cos(6.28 * f * t + ph))), 1.2 * math.sin(6.28 * f * t + ph) + ph, r.choice(cols), r.randrange(4)))
    if al < 1:
        S.c.saveLayerAlpha(None, int(255 * al))
    S.vec(lambda c: leaves(c, it), p)
    if al < 1:
        S.c.restore()


_mist = {}


def mist(S, t, y, h, col, k, seed=1, v=16, p=.6):
    """Ползущий туман: полоса шумовой картинки, бесшовная по горизонтали."""
    if DRY:
        return
    key = (seed, int(h))
    if key not in _mist:
        w_, h_ = 540, max(8, int(h * 3 / 4))
        r = np.random.default_rng(seed)
        o = np.zeros((h_, w_), np.float32)
        for q, am in ((4, 1), (8, .55), (16, .3)):
            g = r.random((max(3, h_ * q // 200 + 2), q), np.float32)
            g = np.concatenate([g, g[:, :1]], 1)
            o += am * cv2.resize(np.concatenate([g[:, -2:-1], g, g[:, 1:2]], 1), (int(w_ * (q + 3) / q), h_), interpolation=cv2.INTER_CUBIC)[:, int(w_ / q):int(w_ / q) + w_]
        o /= 1.85
        yy = np.linspace(-1, 1, h_)[:, None]
        al = np.clip(np.exp(-(yy * 1.9) ** 2) * (.22 + 1.5 * np.clip(o - .3, 0, 1)) * (1 - np.abs(yy) ** 3), 0, 1)
        a = np.repeat((al * 255)[..., None], 4, 2).astype(np.uint8)
        _mist[key] = Spr(np.ascontiguousarray(np.concatenate([a, a, a], 1)), -W, 0, w_ / (W * 1.5))
    m = _mist[key]
    per = W * 1.5
    S.put(m, p, k, dx=((v * t) % per) - per * .5, dy=y - h, tint=[v_ / 255 for v_ in rgb(col)])


def rays_(S, t, spr, k=1., f=.13, seed=0):
    """Лучи: два запечённых слоя дышат в противофазе."""
    for i, r in enumerate(spr):
        S.put(r, .25, k * (.62 + .38 * math.sin(6.28 * f * t + i * 2.4 + seed)), mode=2, dx=14 * math.sin(6.28 * f * .6 * t + i))


def rays_bake(x, y, a0, a1, n, col, k, seed=1, ln=1900):
    o = []
    for j in range(2):
        def d(c, j=j):
            r = random.Random(seed + j * 7)
            for i in range(n):
                a = math.radians(a0 + (a1 - a0) * (i + r.random()) / n)
                w = math.radians(r.uniform(.7, 2.6))
                p = poly([(x, y), (x + ln * math.cos(a - w), y + ln * math.sin(a - w)), (x + ln * math.cos(a + w), y + ln * math.sin(a + w))])
                c.drawPath(p, ink("#000", shader=radg((x, y), ln, [col, col, col], [0, .4, 1], [k, k * r.uniform(.3, .8), 0]), mode=skia.BlendMode.kPlus))
        s = bake(d, blur=16, trim=False)
        if not DRY:
            s.a[..., 3] = 0
        o.append(s)
    return o


# ---------- финальная обработка ----------
_maps = {}
_nz = None


def grade(S, out=None, vig=.42, sat=1.05, con=1.0, warm=(1, 1, 1), lift=(0, 0, 0), bloom=.5, bth=.62, fade=1., seed=0, cy=.47):
    global _nz
    k = (round(vig, 3), round(cy, 3))
    if k not in _maps:
        if len(_maps) > 6:
            _maps.clear()
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        v = ((x / W - .5) / .74) ** 2 + ((y / H - cy) / .74) ** 2
        m = (1 - vig * np.clip(v - .12, 0, 1) ** 1.15) * (1 + (noise(W, H, 5, 77, 2) - .5) * .045)
        _maps[k] = np.ascontiguousarray(m.astype(np.float32))
    if _nz is None:
        _nz = np.ascontiguousarray(np.random.default_rng(3).random((256, 256), np.float32))
    o = out if out is not None else np.empty((H, W, 4), np.uint8)
    _fx.post(_q(S.D), W, H, _q(_maps[k]), sat, con, _q(F32(*warm)), _q(F32(*lift)), bloom, bth, fade, _q(_nz), 0, _q(o))
    return o


# ---------- титры ----------
def cap_layout(words, size=64, maxw=900):
    """Слова одной фразы → строки: не больше двух, примерно равной длины."""
    f = font("Rubik", size, 800)
    sp = f.measureText(" ")
    ws = [f.measureText(w["text"]) for w in words]
    tot = sum(ws) + sp * (len(ws) - 1)
    if tot <= maxw * .86:
        L = [list(range(len(words)))]
    else:
        best = None
        for k in range(1, len(words)):
            a, b = sum(ws[:k]) + sp * (k - 1), sum(ws[k:]) + sp * (len(ws) - k - 1)
            c = max(a, b) + (60 if words[k - 1]["text"][-1] not in ",.!?:—" else 0) * .4 + (90 if len(words[k - 1]["text"].strip("«».,!?")) <= 2 else 0)
            if best is None or c < best[0]:
                best = (c, k)
        L = [list(range(best[1])), list(range(best[1], len(words)))]
    w = max(sum(ws[i] for i in l) + sp * (len(l) - 1) for l in L)
    if w > maxw:
        return cap_layout(words, size * maxw / w * .99, maxw)
    o = []
    for j, l in enumerate(L):
        x = -(sum(ws[i] for i in l) + sp * (len(l) - 1)) / 2
        for i in l:
            o.append((i, x, j * size * 1.2 - (len(L) - 1) * size * .6, ws[i]))
            x += ws[i] + sp
    return size, o


def chunks(words, maxc=42, join=30):
    """Делит слова на титры по фразам: не рвёт короткие фразы, длинные делит в удачном месте."""
    n = lambda c: sum(len(w["text"]) + 1 for w in c) - 1
    ph, cur = [], []
    for w in words:
        cur.append(w)
        if w["text"][-1] in ".!?…,:;—":
            ph.append(cur)
            cur = []
    if cur:
        ph.append(cur)
    out = []
    for p in ph:
        while n(p) > maxc:                              # слишком длинная фраза: режем ближе к середине, не после предлога
            best = min(range(1, len(p)), key=lambda k: abs(n(p[:k]) - n(p) / 2) + (14 if len(p[k - 1]["text"]) <= 3 else 0) + (99 if n(p[:k]) > maxc else 0))
            out.append(p[:best])
            p = p[best:]
        if out and out[-1][-1]["text"][-1] not in ".!?…" and n(out[-1]) + n(p) + 1 <= join and p[0]["s"] - out[-1][-1]["e"] < .55:
            out[-1] = out[-1] + p
        else:
            out.append(p)
    return out


def caption_draw(c, t, ch, end, y, hot=()):
    """ch — слова титра (startMs — абсолютные секунды в поле s/e); end — когда убрать."""
    size, L = cap_layout(ch)
    f = font("Rubik", size, 800)
    out = 1 - seg(t, end - .16, end, ei)
    for i, x, dy, w in L:
        u = t - (ch[i]["s"] - .06)
        if u < 0:
            continue
        k = back(u / .20, 1.6)
        al = min(1, u / .10) * out
        c.save()
        c.translate(W / 2 + x + w / 2, y + dy - size * .33 + 16 * (1 - eo(u / .2)))
        c.scale(.82 + .18 * k, .82 + .18 * k)
        c.translate(-w / 2, size * .33)
        s = ch[i]["text"]
        c.drawString(s, 0, 4, f, ink("#000", .5 * al, blur=9))
        c.drawString(s, 0, 0, f, ink("#0b1420", .92 * al, size * .205))
        c.drawString(s, 0, 0, f, ink("#ffc85a" if ch[i].get("hot") else "#ffffff", al))
        c.restore()


def chip(c, s, t, t0, t1, y=215, x=W / 2):
    """Плашка «ДЕНЬ 1» сверху."""
    if t < t0 or t > t1:
        return
    u, v = spring(t - t0, 2.4, .55), seg(t, t1 - .25, t1, ei)
    f = font("BalsamiqSans-Bold", 46)
    w = f.measureText(s)
    c.save()
    c.translate(x, y - 60 * (1 - u) - 40 * v)
    c.scale(.7 + .3 * u, .7 + .3 * u)
    a = min(1, (t - t0) / .15) * (1 - v)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2 - 34, -39, w + 68, 78), 39, 39)
    c.drawRRect(r, ink("#0d2b54", .88 * a))
    c.drawRRect(r, ink("#dcebff", .9 * a, 2.6))
    text(c, s, 0, 16, f, "#ffffff", a)
    c.restore()


def note(c, x, y, tx, ty, s, s2=None, al="l", t=1., col=INK, r=9):
    """Выноска: точка, линия дорисовывается, плашка всплывает. t — секунды с появления."""
    if t <= 0:
        return
    a, u, v = min(1, t / .12), seg(t, .05, .32, eo), spring(t - .22, 2.6, .55)
    c.drawCircle(x, y, (r + 7) * (1 + .25 * math.exp(-t * 4) * math.sin(t * 14)), ink("#0d2b54", .55 * a))
    c.drawCircle(x, y, r, ink(HOT, a))
    mx, my = tx - 14 if al == "l" else tx + 14, ty - 14
    ex, ey = lerp(x, mx, u), lerp(y, my, u)
    c.drawPath(poly([(x, y), (ex, ey)], False), ink("#0d2b54", .5 * a, 8))
    c.drawPath(poly([(x, y), (ex, ey)], False), ink(col, a, 3.4))
    if v <= 0:
        return
    f1, f2 = font("BalsamiqSans-Bold", 44), font("BalsamiqSans-Regular", 34)
    w = max(f1.measureText(s), f2.measureText(s2) if s2 else 0)
    x0 = tx - 18 if al == "l" else tx - w - 18
    h = 122 if s2 else 78
    c.save()
    c.translate(mx, my)
    c.scale(.6 + .4 * v, .6 + .4 * v)
    c.translate(-mx, -my)
    b = min(1, (t - .22) / .12)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, ty - 56, w + 36, h), 16, 16), ink("#0d2b54", .86 * b))
    text(c, s, tx, ty, f1, "#ffffff", b, al=al)
    if s2:
        text(c, s2, tx, ty + 44, f2, INK, b, al=al)
    c.restore()
