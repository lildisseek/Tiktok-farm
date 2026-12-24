"""Макет: детали из брусьев, брёвен, пластин и куполов, вращение, сборка с пружиной, тени и контуры. Вид спереди = −y, вверх z."""
from eng import *
from eng import _f, _i, _p, _q, _fx

if not os.path.exists(f"{HERE}/r3.so") or os.path.getmtime(f"{HERE}/r3.so") < os.path.getmtime(f"{HERE}/r3.c"):
    subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-o", f"{HERE}/r3.so", f"{HERE}/r3.c", "-lm"], check=True)
_r3 = ctypes.CDLL(f"{HERE}/r3.so")
_r3.r3_tex.argtypes = [_i, _i, _i, _p]
_r3.r3_draw.argtypes = [_i, _i, _p, _i, _p, _p, _p, _p, _p, _p, _i, _f, _f, _p, _i, _p]
_tx, _keep = {}, []


def _new(w, h, col):
    l = Layer(w, h)
    l.c.drawRect(skia.Rect.MakeWH(w, h), ink(col))
    return l


def tex(name):
    """Текстуры рисуются один раз: почти белые, цвет даёт деталь. Волокна вдоль u."""
    if name in _tx:
        return _tx[name]
    r = random.Random(hash(name) % 1000 if False else sum(map(ord, name)))
    w, h = 1024, 512
    if name in ("wood", "wood2"):
        l = _new(w, h, "#efe6d8")
        c = l.c
        for _ in range(60):
            y = r.uniform(0, h)
            c.drawRect(skia.Rect.MakeXYWH(0, y, w, r.uniform(8, 40)), ink(r.choice(["#fff6e4", "#cdb394", "#d9c2a4"]), .22, blur=10))
        for _ in range(230):
            y, a, ph = r.uniform(-10, h + 10), r.uniform(1, 9), r.random() * 6
            f1 = r.choice([1, 2, 3])
            p = [(x, y + a * math.sin(6.283 * f1 * x / w + ph)) for x in range(0, w + 1, 32)]
            dk = r.random() < .75
            c.drawPath(poly(p, False), ink("#4a2a16" if dk else "#fffaf0", r.uniform(.10, .34) if dk else .30, r.uniform(1, 3.4)))
        for _ in range(5):
            x, y, q = r.uniform(80, w - 80), r.uniform(40, h - 40), r.uniform(9, 17)
            for z, al in ((2.0, .16), (1.4, .3), (1, .45), (.55, .6)):
                c.drawOval(skia.Rect.MakeLTRB(x - q * 1.7 * z, y - q * .8 * z, x + q * 1.7 * z, y + q * .8 * z), ink("#4a2a16", al))
    elif name == "bark":
        l = _new(w, h, "#d8c8b6")
        c = l.c
        for _ in range(240):
            x, y, n = r.uniform(0, w), r.uniform(0, h), r.uniform(60, 260)
            q = r.uniform(3, 12)
            c.drawPath(blob([(x, y), (x + n * .3, y - q), (x + n * .7, y - q * .6), (x + n, y + r.uniform(-8, 8)), (x + n * .6, y + q * .7), (x + n * .2, y + q)]), ink("#2c1a10" if r.random() < .7 else "#f3e6d2", r.uniform(.3, .7)))
    elif name == "birch":
        l = _new(w, h, "#f4f1ea")
        c = l.c
        for _ in range(150):
            x, y, n = r.uniform(0, w), r.uniform(0, h), r.uniform(8, 60)
            c.drawPath(blob([(x - 3, y), (x, y - n / 2), (x + 4, y), (x, y + n / 2)]), ink("#2f2722", r.uniform(.4, .85)))
    elif name == "ring":
        w = h = 256
        l = _new(w, h, "#e9d2ae")
        c = l.c
        for i in range(14):
            q = 128 * (1 - i / 14)
            c.drawCircle(128, 128, q, ink(["#e4c193", "#cda06c"][i % 2]))
        c.drawCircle(128, 128, 124, ink("#6b4a34", 1, 12))
    elif name == "shingle":
        w = h = 256
        l = _new(w, h, "#f0e2d6")
        c = l.c
        for _ in range(60):
            y = r.uniform(0, h)
            c.drawLine(0, y, w, y + r.uniform(-8, 8), ink("#3a1c10", r.uniform(.08, .3), r.uniform(1, 4)))
    elif name == "snow":
        w = h = 512
        l = _new(w, h, "#f6faff")
        n = noise(w, h, 90, 3, 5)
        k = np.clip(.90 + .20 * (n - .5) + .05 * (noise(w, h, 5, 4, 2) - .5), 0, 1)[..., None]
        l.a[..., :3] = (np.array([246, 250, 255]) * k).astype(np.uint8)
    elif name == "stone":
        w = h = 512
        l = _new(w, h, "#d8d6d0")
        n, m = noise(w, h, 130, 7, 5), noise(w, h, 9, 8, 2)
        k = np.clip(.82 + .62 * (n - .5) + .22 * (m - .5), .3, 1.1)[..., None]
        l.a[..., :3] = np.clip(np.array([226, 222, 214]) * k, 0, 255).astype(np.uint8)
        for _ in range(16):
            x, y = r.uniform(0, w), r.uniform(0, h)
            l.c.drawPath(poly(cr([(x, y), (x + r.uniform(-60, 60), y + r.uniform(20, 60)), (x + r.uniform(-90, 90), y + r.uniform(60, 130))], 6), False), ink("#3b3733", .35, 2))
    elif name in ("soil", "sand", "grass", "leafs", "thatch", "cloth"):
        w = h = 512
        base = dict(soil="#cbb39a", sand="#f3e2bd", grass="#b9cf8a", leafs="#cfa765", thatch="#d9cf9a", cloth="#f2ead9")[name]
        l = _new(w, h, base)
        c = l.c
        if name == "soil":
            for _ in range(900):
                c.drawCircle(r.uniform(0, w), r.uniform(0, h), r.uniform(1, 7), ink(r.choice(["#6b4a34", "#f0dcc0", "#8a6a50", "#a99078"]), r.uniform(.2, .6)))
        elif name == "sand":
            for _ in range(1500):
                c.drawCircle(r.uniform(0, w), r.uniform(0, h), r.uniform(.6, 2), ink(r.choice(["#b8935a", "#fff6dc"]), .5))
        elif name == "grass":
            for _ in range(2600):
                x, y = r.uniform(0, w), r.uniform(0, h)
                c.drawLine(x, y, x + r.uniform(-9, 9), y - r.uniform(8, 26), ink(r.choice(["#7f9f4c", "#d9ec9c", "#93b45a", "#5f8040"]), .8, 2.4))
        elif name == "leafs":
            leaves(c, [(r.uniform(0, w), r.uniform(0, h), r.uniform(40, 74), r.random() * 6.3, r.choice(["#e0a050", "#c97a35", "#e8bd63", "#a96532", "#b5a04a"]), r.randrange(4)) for _ in range(520)])
        elif name == "thatch":
            for _ in range(1500):
                x, y = r.uniform(-60, w), r.uniform(0, h)
                c.drawLine(x, y, x + r.uniform(50, 130), y + r.uniform(-7, 7), ink(r.choice(["#8f8a4c", "#f2ebb8", "#b9ae6c", "#6f6b38"]), .55, r.uniform(1.4, 4)))
        else:
            for x in range(0, w, 6):
                c.drawLine(x, 0, x, h, ink("#9c8f78", .12, 2))
                c.drawLine(0, x, w, x, ink("#9c8f78", .14, 2))
    elif name == "metal":
        w = h = 128
        l = _new(w, h, "#e6ebee")
    else:
        w = h = 16
        l = _new(w, h, "#ffffff")
    a = np.ascontiguousarray(l.a.copy())
    _keep.append(a)
    i = len(_tx)
    _r3.r3_tex(i, w, h, _q(a))
    _tx[name] = i
    return i


TSC = dict(wood=(2.0, 1.0), wood2=(2.0, 1.0), bark=(2.2, 1.1), birch=(1.6, .8), snow=(1.2, 1.2), stone=(1.3, 1.3), soil=(1.2, 1.2), sand=(1.2, 1.2), grass=(1.1, 1.1), leafs=(1.3, 1.3), thatch=(1.2, 1.2), cloth=(.9, .9), shingle=(.5, .5), metal=(1, 1), plain=(1, 1))


class Part:
    def __init__(s, name, piv=(0, 0, 0)):
        s.name, s.piv = name, np.array(piv, float)
        s.V, s.T, s.E = [], [], []
        s.off, s.rot, s.al, s.sc = np.zeros(3), np.zeros(3), 1., 1.
        s.r = random.Random(sum(map(ord, name)))
        s.id0 = sum(map(ord, name)) * 131 % 90000

    def tri(s, P, N, UV, t, col, idn, em=0., kind=0):
        """P (n,3,3), N (n,3,3), UV (n,3,2)."""
        P, N, UV = np.asarray(P, np.float32), np.asarray(N, np.float32), np.asarray(UV, np.float32)
        s.V.append(np.concatenate([P, N, UV], 2))
        c = np.array(rgb(col), np.float32) / 255
        s.T.append(np.tile(np.array([[tex(t) if t else -1, idn, *c, 1, em, kind]], np.float32), (len(P), 1)))

    def quad(s, q, t, col, idn=None, uv=None, n=None, em=0., kind=0, two=False):
        q = np.asarray(q, float)
        if n is None:
            n = np.cross(q[1] - q[0], q[3] - q[0])
            n = n / max(1e-9, np.linalg.norm(n))
        if uv is None:
            sc = TSC.get(t, (1, 1))
            u0, v0 = s.r.random() * 7, s.r.random() * 7
            a, b = np.linalg.norm(q[1] - q[0]) / sc[0], np.linalg.norm(q[3] - q[0]) / sc[1]
            uv = [(u0, v0), (u0 + a, v0), (u0 + a, v0 + b), (u0, v0 + b)]
        idn = idn if idn is not None else s.nid()
        s.tri([q[[0, 1, 2]], q[[0, 2, 3]]], np.tile(np.asarray(n, float), (2, 3, 1)), np.array([[uv[0], uv[1], uv[2]], [uv[0], uv[2], uv[3]]]), t, col, idn, em, kind)

    def nid(s):
        s.id0 += 1
        return s.id0

    def var(s, col, v=.07):
        return mul(mix(col, s.r.choice(["#f0c890", "#5a3820"]), s.r.uniform(0, v * 1.3)), 1 + s.r.uniform(-v, v))

    def obox(s, o, X, Y, Z, t="wood", col=WOOD, long=0, wire=True, v=.07):
        """Брус: угол o, векторы рёбер X, Y, Z; long — вдоль какой оси волокна."""
        o, X, Y, Z = (np.asarray(a, float) for a in (o, X, Y, Z))
        if np.cross(X, Y) @ Z < 0:
            o, X = o + X, -X
        col = s.var(col, v)
        A = [X, Y, Z]
        idn = s.nid()
        for i in range(3):
            j, k = (i + 1) % 3, (i + 2) % 3
            for d in (0, 1):
                a, b = (A[j], A[k]) if d else (A[k], A[j])
                p = o + A[i] * d
                g = long if long != i else j                   # волокна по длинной стороне грани
                if (a is A[g]) or (g == i):
                    q = [p, p + a, p + a + b, p + b]
                else:
                    q = [p + b, p, p + a, p + a + b]
                    q = [p, p + b, p + a + b, p + a]
                    n = A[i] * (1 if d else -1)
                    s.quad(q, t, col, idn, n=n / np.linalg.norm(n))
                    continue
                n = A[i] * (1 if d else -1)
                s.quad(q, t, col, idn, n=n / np.linalg.norm(n))
        if wire:
            c = [o, o + X, o + X + Y, o + Y]
            for i in range(4):
                s.E += [(c[i], c[(i + 1) % 4]), (c[i] + Z, c[(i + 1) % 4] + Z), (c[i], c[i] + Z)]

    def box(s, x, y, z, a, b, h, t="wood", col=WOOD, long=None, wire=True, v=.07):
        long = int(np.argmax([a, b, h])) if long is None else long
        s.obox((x, y, z), (a, 0, 0), (0, b, 0), (0, 0, h), t, col, long, wire, v)

    def bar(s, p, q, w, h=None, t="wood", col=BEAM, wire=True, up=(0, 0, 1)):
        """Брус квадратного сечения от p до q."""
        p, q = np.asarray(p, float), np.asarray(q, float)
        d = q - p
        L = np.linalg.norm(d)
        sd = np.cross(d / L, up)
        if np.linalg.norm(sd) < 1e-3:
            sd = np.array([1., 0, 0])
        sd /= np.linalg.norm(sd)
        u = np.cross(sd, d / L)
        h = h or w
        s.obox(p - sd * w / 2 - u * h / 2, d, sd * w, u * h, t, col, 0, wire)

    def log(s, p, q, r0, r1=None, t="bark", col="#8a6248", n=16, caps=("ring", "ring"), wire=True, capcol="#f0d8b0"):
        p, q = np.asarray(p, float), np.asarray(q, float)
        r1 = r1 or r0
        d = q - p
        L = np.linalg.norm(d)
        d = d / L
        a = np.cross(d, (0, 0, 1) if abs(d[2]) < .9 else (0, 1, 0))
        a /= np.linalg.norm(a)
        b = np.cross(d, a)
        th = np.linspace(0, 2 * np.pi, n + 1)
        R_ = np.cos(th)[:, None] * a + np.sin(th)[:, None] * b
        A, B_ = p + R_ * r0, q + R_ * r1
        sc = TSC.get(t, (1, 1))
        u0, v0 = s.r.random() * 5, s.r.random() * 5
        U = L / sc[0]
        v = v0 + th * max(r0, r1) / sc[1]
        idn = s.nid()
        col = s.var(col, .05)
        P, N, UV = [], [], []
        for i in range(n):
            P += [[A[i], B_[i], B_[i + 1]], [A[i], B_[i + 1], A[i + 1]]]
            N += [[R_[i], R_[i], R_[i + 1]], [R_[i], R_[i + 1], R_[i + 1]]]
            UV += [[(u0, v[i]), (u0 + U, v[i]), (u0 + U, v[i + 1])], [(u0, v[i]), (u0 + U, v[i + 1]), (u0, v[i + 1])]]
        s.tri(P, N, UV, t, col, idn)
        for o, ring, nn, tt in ((p, A, -d, caps[0]), (q, B_, d, caps[1])):
            if tt:
                idn = s.nid()
                uv = np.stack([.5 + .49 * np.cos(th), .5 + .49 * np.sin(th)], 1)
                s.tri([[o, ring[i], ring[i + 1]] for i in range(n)], np.tile(nn, (n, 3, 1)), [[(.5, .5), uv[i], uv[i + 1]] for i in range(n)], tt, capcol, idn)
        if wire:
            for ring in (A, B_):
                s.E += [(ring[i], ring[i + 1]) for i in range(n)]
            s.E += [(A[0], B_[0]), (A[n // 2], B_[n // 2])]

    def tube(s, path, r, t="wood", col=BEAM, n=8):
        P = [np.asarray(p, float) for p in path]
        for a, b in zip(P, P[1:]):
            s.log(a, b, r, r, t, col, n, (None, None), False)

    def surf(s, F_, nu, nv, t, col, sc=1., wire=False, close=False, em=0.):
        """Гладкая поверхность: F_(u, v) → точка, u, v ∈ [0, 1]."""
        u, v = np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1)
        G = np.array([[F_(a, b) for b in v] for a in u], float)
        du, dv = np.gradient(G, axis=0), np.gradient(G, axis=1)
        N = np.cross(du, dv)
        N /= np.maximum(1e-9, np.linalg.norm(N, axis=2))[..., None]
        ts = TSC.get(t, (1, 1))
        Lu = np.linalg.norm(np.diff(G, axis=0), axis=2).sum(0).max() / ts[0] * sc
        Lv = np.linalg.norm(np.diff(G, axis=1), axis=2).sum(1).max() / ts[1] * sc
        idn = s.nid()
        P, NN, UV = [], [], []
        for i in range(nu):
            for j in range(nv):
                I = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
                g = [G[k] for k in I]
                m = [N[k] for k in I]
                w = [(u[k[0]] * Lu, v[k[1]] * Lv) for k in I]
                P += [[g[0], g[1], g[2]], [g[0], g[2], g[3]]]
                NN += [[m[0], m[1], m[2]], [m[0], m[2], m[3]]]
                UV += [[w[0], w[1], w[2]], [w[0], w[2], w[3]]]
        s.tri(P, NN, UV, t, col, idn, em)
        if wire:
            for i in range(0, nu + 1, max(1, nu // 6)):
                s.E += [(G[i, j], G[i, j + 1]) for j in range(nv)]
            for j in range(0, nv + 1, max(1, nv // 4)):
                s.E += [(G[i, j], G[i + 1, j]) for i in range(nu)]


class Maket:
    def __init__(s):
        s.P = {}
        s.order = []

    def part(s, name, piv=(0, 0, 0)):
        if name not in s.P:
            s.P[name] = Part(name, piv)
            s.order.append(name)
        return s.P[name]

    def seal(s):
        for p in s.P.values():
            if isinstance(p.V, list) and p.V:
                p.V, p.T = np.concatenate(p.V), np.concatenate(p.T)
        return s

    def cam(s, yaw=0., pitch=0., k=150., ox=W / 2, oy=H / 2, tgt=(0, 0, 0)):
        s.yw, s.pt_, s.k, s.ox, s.oy, s.tg = math.radians(yaw), math.radians(pitch), k, ox, oy, np.array(tgt, float)

    def view(s, P):
        """Мир → (x, y экрана, глубина в px)."""
        P = np.asarray(P, float) - s.tg
        c, n = math.cos(s.yw), math.sin(s.yw)
        x, y, z = P[..., 0] * c - P[..., 1] * n, P[..., 0] * n + P[..., 1] * c, P[..., 2]
        cp, sp = math.cos(s.pt_), math.sin(s.pt_)
        return np.stack([s.ox + s.k * x, s.oy - s.k * (z * cp + y * sp), s.k * (-y * cp + z * sp)], -1)

    def rotn(s, N):
        c, n = math.cos(s.yw), math.sin(s.yw)
        return np.stack([N[..., 0] * c - N[..., 1] * n, N[..., 0] * n + N[..., 1] * c, N[..., 2]], -1)

    def move(s, p, P, N=None):
        """Перенос детали: поворот вокруг piv, масштаб, сдвиг."""
        if p.rot.any() or p.sc != 1:
            a, b, g = np.radians(p.rot)
            Rx = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
            Ry = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]])
            Rz = np.array([[math.cos(g), -math.sin(g), 0], [math.sin(g), math.cos(g), 0], [0, 0, 1]])
            R_ = Rz @ Ry @ Rx
            P = (P - p.piv) @ R_.T * p.sc + p.piv
            if N is not None:
                N = N @ R_.T
        return P + p.off, N

    def pt(s, name, xyz):
        p = s.P.get(name)
        P = np.asarray(xyz, float)[None]
        if p is not None:
            P = s.move(p, P)[0]
        v = s.view(P)[0]
        return float(v[0]), float(v[1])

    def anchor(s, name, yaw=42, pitch=25, d=-1, zq=.5):
        """Крайняя по экрану точка детали (для выноски): d=-1 слева, 1 справа. Координаты в осях детали."""
        V = s.P[name].V[..., :3].reshape(-1, 3).astype(float)
        z = V[:, 2]
        lo, hi = z.min(), z.max()
        m = np.abs(z - (lo + (hi - lo) * zq)) <= max(.12, (hi - lo) * .30)
        V = V[m] if m.any() else V
        a = math.radians(yaw)
        x = V[:, 0] * math.cos(a) - V[:, 1] * math.sin(a)
        return tuple(V[int(np.argmax(x * d))] * np.array([.97, .97, 1]))

    def draw(s, S, floor=None, light=(-.46, -.52, .72), amb=((.62, .68, .80), (.30, .28, .34)), sun=(.80, .74, .62), line=.55, lcol=(.10, .07, .06), shk=.55, al=1., lamps=(), only=None, box=None, tint=(1, 1, 1)):
        """Нарисовать макет в кадр S. floor=(z, радиус) — ловец тени."""
        V, T = [], []
        for n in s.order:
            p = s.P[n]
            if p.al <= .003 or not len(p.V) or (only and n not in only):
                continue
            P, N = s.move(p, p.V[..., :3].astype(float), p.V[..., 3:6].astype(float))
            V.append((P, N, p.V[..., 6:8]))
            t = p.T
            if p.al < 1:
                t = t.copy()
                t[:, 5] = p.al
            T.append(t)
        if floor:
            z, r = floor
            q = np.array([[-r, -r, z], [r, -r, z], [r, r, z], [-r, r, z]], float)
            V.append((q[[[0, 1, 2], [0, 2, 3]]], np.tile([0., 0, 1], (2, 3, 1)), np.zeros((2, 3, 2))))
            T.append(np.tile(np.array([[-1, 1, 1, 1, 1, 1, 0, 2]], np.float32), (2, 1)))
        if not V:
            return
        P = np.concatenate([v[0] for v in V])
        N = s.rotn(np.concatenate([v[1] for v in V]))
        UV = np.concatenate([v[2] for v in V])
        T = np.ascontiguousarray(np.concatenate(T).astype(np.float32))
        E = s.view(P)
        Q = s.rotn(P - s.tg)
        L = np.array(light, float)
        L /= np.linalg.norm(L)
        a = np.cross((0, 0, 1), L)
        a /= np.linalg.norm(a)
        b = np.cross(L, a)
        SM = 1100
        solid = T[:, 7] != 2
        if not solid.any():
            return
        lo, hi = Q[solid].reshape(-1, 3).min(0), Q[solid].reshape(-1, 3).max(0)
        ctr = (lo + hi) / 2
        rad = np.linalg.norm(hi - lo) / 2 * 1.05 + .3
        sc = SM / 2 / rad
        q = Q - ctr
        lx, ly, lz = q @ a * sc + SM / 2, q @ b * sc + SM / 2, q @ L * sc
        x0, y0, x1, y1 = box or (0, 0, W, H)
        xs, ys = E[solid][..., 0], E[solid][..., 1]
        pad = 300 if floor else 6
        i0, i1 = max(x0, int(xs.min()) - (60 if floor else 6)), min(x1, int(xs.max()) + (460 if floor else 6))
        j0, j1 = max(y0, int(ys.min()) - 6), min(y1, int(ys.max()) + pad)
        if i1 - i0 < 4 or j1 - j0 < 4:
            return
        A = np.concatenate([(E[..., 0] - i0)[..., None], (E[..., 1] - j0)[..., None], E[..., 2:3], lx[..., None], ly[..., None], lz[..., None], N, UV], 2).astype(np.float32)
        A = np.ascontiguousarray(A)
        O = np.zeros((j1 - j0, i1 - i0, 4), np.uint8)
        lp = F32(*[v for l in lamps for v in (l[0] - i0, l[1] - j0, l[2], *l[3], l[4])]) if lamps else F32(0)
        _r3.r3_draw(i1 - i0, j1 - j0, _q(O), len(A), _q(A), _q(T), _q(F32(*L)), _q(F32(*amb[0])), _q(F32(*amb[1])), _q(F32(*sun)), SM, shk, line, _q(F32(*lcol)), len(lamps), _q(lp))
        sp = np.zeros(2 * O.shape[0], np.int32)
        _fx.spans(_q(O), O.shape[1], O.shape[0], _q(sp))
        _fx.comp(_q(S.D), W, H, _q(O), O.shape[1], O.shape[0], _q(sp), _q(F32(1, 0, -i0, 0, 1, -j0)), al, 0, _q(F32(*tint)), None, 0, 0, 0, 0, H)

    def wire(s, c, al=1., col=INK, w=2.6, only=None, wobk=.8, upto=1.):
        """Каркас белыми линиями."""
        for n in s.order:
            p = s.P[n]
            if only and n not in only:
                continue
            if not p.E or al <= .01:
                continue
            E = np.asarray(p.E, float)
            Q = s.view(s.move(p, E)[0])
            m = max(1, int(len(Q) * upto))
            pa = skia.Path()
            for a, b in Q[:m, :, :2]:
                pa.moveTo(float(a[0]), float(a[1]))
                pa.lineTo(float(b[0]), float(b[1]))
            c.drawPath(pa, ink(col, al, w, wob=(30, wobk, 3) if wobk else None))


def drop(p, t, t0, off=(0, 0, 1.4), rot=(0, 0, 0), f=2.1, z=.5, fade=.12):
    """Деталь прилетает и садится с пружиной; t0 — начало. Возвращает True, если уже на месте."""
    if t < t0:
        p.al = 0.
        return False
    u = spring(t - t0, f, z)
    p.al = min(1, (t - t0) / fade)
    p.off = np.array(off, float) * (1 - u)
    p.rot = np.array(rot, float) * (1 - u)
    return t > t0 + .5 / f


def label(c, x, y, lx, ly, i, s, s2, t):
    """Номер в кружке, линия к детали, подпись."""
    if t <= 0:
        return
    a, u, v = min(1, t / .1), seg(t, 0, .28, eo), spring(t - .12, 2.6, .5)
    d = 1 if lx > x else -1
    pts = [np.array((x, y), float), np.array((lx - 46 * d, ly), float), np.array((lx - 28 * d, ly), float)]
    L1 = np.linalg.norm(pts[1] - pts[0])
    q = pts[0] + (pts[1] - pts[0]) * min(1, u)
    c.drawPath(poly([pts[0], q] + ([pts[2]] if u >= 1 else []), False), ink("#06142a", .5 * a, 6))
    c.drawPath(poly([pts[0], q] + ([pts[2]] if u >= 1 else []), False), ink(INK, .95 * a, 2.6))
    c.drawCircle(x, y, 7, ink(HOT, a))
    if v <= 0:
        return
    c.save()
    c.translate(lx, ly)
    c.scale(.5 + .5 * v, .5 + .5 * v)
    c.drawCircle(0, 0, 30, ink("#0c2a52"))
    c.drawCircle(0, 0, 30, ink(HOT, 1, 3))
    text(c, str(i), 0, 14, font("BalsamiqSans-Bold", 40), HOT)
    c.restore()
    b = seg(t, .22, .42)
    x1 = lx + 44 * d + 16 * (1 - b) * -d
    al = "l" if d > 0 else "r"
    f2 = font("BalsamiqSans-Regular", 32)
    if s2:
        f2 = font("BalsamiqSans-Regular", 32 * min(1, 268 / f2.measureText(s2)))
    text(c, s, x1, ly + (2 if s2 else 14), font("BalsamiqSans-Bold", 42), "#ffffff", b, al=al, sh=(0, 2, "#06142a", .6 * b, 5))
    if s2:
        text(c, s2, x1, ly + 38, f2, INK, .95 * b, al=al, sh=(0, 2, "#06142a", .6 * b, 5))


def spread(ys, gap=86, lo=250, hi=1420):
    """Разносит подписи по вертикали, сохраняя порядок."""
    o = sorted(range(len(ys)), key=lambda i: ys[i])
    y = [float(ys[i]) for i in o]
    for _ in range(60):
        for a in range(len(y) - 1):
            d = gap - (y[a + 1] - y[a])
            if d > 0:
                y[a] -= d / 2
                y[a + 1] += d / 2
        y[0] = max(y[0], lo)
        y[-1] = min(y[-1], hi)
    r = [0.] * len(ys)
    for i, v in zip(o, y):
        r[i] = v
    return r
