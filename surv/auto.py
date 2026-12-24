"""Белая машина в метели: снаружи, в разрезе, сверху, в 3D; зимнее поле."""
from desert import *

BODY = [(-1.80, .30), (-1.93, .42), (-1.96, .78), (-1.91, 1.00), (-1.81, 1.09), (-1.63, 1.52), (-1.46, 1.64), (-.62, 1.69), (.18, 1.65), (.38, 1.56), (.92, 1.09), (1.10, 1.04), (1.62, .96), (1.88, .83), (1.96, .62), (1.94, .40), (1.84, .30)]
CUT = [(-1.62, .46), (-1.66, .98), (-1.49, 1.44), (-1.38, 1.53), (-.60, 1.57), (.12, 1.55), (.28, 1.48), (.80, 1.06), (.88, .92), (.91, .46)]
WR = [(-1.52, 1.07), (-1.38, 1.44), (-1.30, 1.49), (-1.02, 1.52), (-1.02, 1.07)]
WF = [(-.91, 1.07), (-.91, 1.53), (.10, 1.52), (.24, 1.46), (.71, 1.07)]
WX = (-1.18, 1.22)
FLD = {"night": dict(sky=(["#081020", "#14243c", "#2b4460", "#4b6884"], [0, .22, .42, .52]), snow=("#a9c2de", "#6f8fb6", "#3f5c86"), hill=("#3f5a78", "#33506e"), tree=("#22384f", "#2b445e")),
       "white": dict(sky=(["#bccbd9", "#cddae5", "#dfe8ef", "#ecf2f6"], [0, .22, .42, .52]), snow=("#f4f8fb", "#dde8f1", "#b9cbdd"), hill=("#d3dfe9", "#c6d5e1"), tree=("#a9bccb", "#b5c6d3")),
       "dawn": dict(sky=(["#2f4378", "#8474a2", "#f0a088", "#ffd6a0"], [0, .22, .42, .52]), snow=("#f3dde0", "#b9abd0", "#7678ac"), hill=("#a98aa8", "#8f7aa4"), tree=("#5a557e", "#6b6289"))}
NL = Light(((.54, .66, .90), (.34, .44, .66)), sun=(.5, -.8, (.7, .86, 1), .18), rim=[(4, 5, (.75, .90, 1), .6, 2)])
SEAT = ("#4f8a94", "#38666f", "#24464e")


class Field:
    """Зимнее поле: небо, холмы, полоса леса, столбы с проводами, снег."""

    def __init__(s, kind, G, seed=3, stars=0, YH=None, poles=True, L=None):
        P = FLD[kind]
        s.G, s.YH = G, YH or G - 170
        YH = s.YH
        s.sky = sky(P["sky"][0], [p * YH / 1000 for p in P["sky"][1]])
        q = np.random.default_rng(seed)
        s.st = np.stack([q.uniform(-60, W + 60, stars), q.uniform(-60, YH - 40, stars), .9 + 2.2 * q.random(stars) ** 3, q.uniform(.85, 1, stars), q.uniform(.9, 1, stars), np.ones(stars), q.uniform(.35, 1, stars)], 1) if stars else None
        s.sr = q.uniform(.3, 1.4, stars), q.uniform(0, 6.3, stars)

        def far(c):
            for i, (y, a) in enumerate(((-34, 26), (-8, 18))):
                f = ground_f(YH + y, a, seed + i, 1.6 + i)
                ground2(c, f, YH + y, a, [P["hill"][i], mix(P["hill"][i], P["snow"][0], .5), P["snow"][1]], YH + 260)
            firs(c, seed + 3, 46, YH + 16, (46, 128), P["tree"], mix(P["snow"][0], P["tree"][0], .25))
        s.far = bake(far, None)

        def pl(c):
            tops = []
            for i in range(5):
                u = i / 4
                x, h = lerp(1010, 420, u ** .7), lerp(560, 120, u ** .55)
                y = lerp(s.YH + 120, s.YH + 14, u ** .6)
                w = lerp(13, 4, u ** .6)
                c.drawLine(x, y, x, y - h, ink(mul(P["tree"][0], .8), 1, w))
                for k_ in (.90, .97):
                    c.drawLine(x - h * .12, y - h * k_, x + h * .12, y - h * k_, ink(mul(P["tree"][0], .8), 1, w * .7))
                tops.append((x, y, h))
            tops = [(1420, tops[0][1] + 90, 700)] + tops
            for a, b in zip(tops[:-1], tops[1:]):
                for d in (-.11, .11):
                    for k_ in (.90, .97):
                        p, q_ = (a[0] + a[2] * d, a[1] - a[2] * k_), (b[0] + b[2] * d, b[1] - b[2] * k_)
                        c.drawPath(poly(cr([p, ((p[0] + q_[0]) / 2, (p[1] + q_[1]) / 2 + abs(p[0] - q_[0]) * .09), q_], 8), False), ink(mul(P["tree"][0], .8), .8, 2.4))
        s.pl = bake(pl, None) if poles else None
        s.sn = Snow(G, L, seed + 5, 18, cols=P["snow"], front=False)
        s.f = s.sn.f

    def back(s, S, t, al=1., tint=(1, 1, 1)):
        S.put(s.sky, .03, al, tint=tint)
        if s.st is not None:
            P = s.st.copy()
            P[:, 6] *= al * (.6 + .4 * np.sin(t * s.sr[0] * 2 + s.sr[1]))
            S.dots(P, add=True, p=.03)
        S.put(s.far, .18, al, tint=tint)
        if s.pl is not None:
            S.put(s.pl, .30, al, tint=tint)
        S.put(s.sn.base, 1, al, tint=tint)


def path_(cam, P, n=6, close=True):
    return blob([cam(*p) for p in P], n) if close else poly(cr([cam(*p) for p in P], n), False)


def rpoly(cam, P, r=.05):
    """Многоугольник со скруглёнными углами, метры."""
    A = [np.array(cam(*p)) for p in P]
    k = cam.k
    q = skia.Path()
    n = len(A)
    for i in range(n):
        a, b, c = A[i - 1], A[i], A[(i + 1) % n]
        d0, d1 = a - b, c - b
        l0, l1 = np.linalg.norm(d0), np.linalg.norm(d1)
        m = min(r * k, l0 * .45, l1 * .45)
        p, e = b + d0 / l0 * m, b + d1 / l1 * m
        (q.moveTo if i == 0 else q.lineTo)(*map(float, p))
        q.quadTo(*map(float, b), *map(float, e))
    q.close()
    return q


class Auto:
    """Машина сбоку, носом вправо. cut — ближний борт снят, иначе видны окна."""

    def __init__(s, cam, L=NL, Li=None, lamps=(), cut=True, snow=1., col="#eff3f6", sh="#aebfd0", glow="#ffd9a0"):
        s.cam, s.k, s.cut = cam, cam.k, cut
        k = cam.k
        Li = Li or Light(((.62, .60, .66), (.50, .46, .52)))
        s.Li, s.lamps = Li, lamps
        bx = (cam(-2.3, 0)[0], cam(0, 2.05)[1], cam(2.3, 0)[0], cam(0, -.12)[1])

        def inn(c):                                    # салон: дальняя дверь, окна насквозь
            P = rpoly(cam, CUT, .06)
            win = skia.Path()
            for Q in ([(-1.50, 1.05), (-1.36, 1.42), (-1.27, 1.46), (-1.02, 1.48), (-1.02, 1.05)], [(-.90, 1.05), (-.90, 1.49), (.08, 1.48), (.22, 1.42), (.66, 1.05)]):
                win.addPath(rpoly(cam, Q, .05))
            hole = skia.Op(P, win, skia.PathOp.kDifference_PathOp)
            c.drawPath(hole, ink("#000", shader=lin(cam(0, 1.5), cam(0, .45), ["#d8c3a2", "#c3a882", "#8a7058", "#54443a"], [0, .42, .70, 1])))
            c.save()
            c.clipPath(hole, skia.ClipOp.kIntersect, True)
            c.drawRect(skia.Rect.MakeLTRB(*cam(-1.7, .99), *cam(.95, .955)), ink("#6b5646", .8))
            for x0, x1 in ((-1.46, -1.02), (-.86, .56)):    # обивка двери
                c.drawPath(rpoly(cam, [(x0, .60), (x0, .90), (x1, .90), (x1, .60)], .06), ink("#a98d6c", .9))
                c.drawPath(rpoly(cam, [(x0, .60), (x0, .90), (x1, .90), (x1, .60)], .06), ink("#7a614c", .8, .012 * k))
                m = (x0 + x1) / 2
                c.drawPath(rpoly(cam, [(m - .18, .80), (m - .18, .845), (m + .14, .845), (m + .14, .80)], .02), ink("#5a4638"))
            c.drawRect(skia.Rect.MakeLTRB(*cam(-1.7, .54), *cam(.95, .44)), ink("#3a302c"))
            c.restore()
            c.drawPath(win, ink("#4a3c34", 1, .030 * k))
            c.drawPath(win, ink("#cfe2f2", .20))
            r = random.Random(4)
            c.save()
            c.clipPath(win, skia.ClipOp.kIntersect, True)  # иней по углам
            for Q in ((-1.50, 1.05), (-1.02, 1.05), (-1.02, 1.48), (-.90, 1.05), (-.90, 1.49), (.66, 1.05), (.1, 1.48)):
                for _ in range(9):
                    x, y = cam(Q[0] + r.uniform(-.12, .12), Q[1] + r.uniform(-.10, .10))
                    c.drawCircle(x, y, r.uniform(.03, .10) * k, ink("#eaf5ff", .42, blur=.02 * k))
            c.restore()
        s.inn = bake(inn, Li, box=bx, lamps=lamps)

        def rs(c):                                     # задний диван
            c.drawPath(blob([cam(*p) for p in [(-1.62, .48), (-1.62, .66), (-1.40, .70), (-.92, .69), (-.86, .60), (-.88, .48)]]), ink("#000", shader=lin(cam(0, .7), cam(0, .48), SEAT)))
            c.drawPath(blob([cam(*p) for p in [(-1.62, .60), (-1.72, 1.02), (-1.62, 1.12), (-1.48, 1.08), (-1.36, .70), (-1.42, .60)]]), ink("#000", shader=lin(cam(-1.36, .8), cam(-1.7, .8), SEAT)))
            for x in (-1.24, -1.06):
                c.drawLine(*cam(x, .69), *cam(x + .01, .52), ink(SEAT[2], .7, .010 * k))
        s.rs = bake(rs, Li, box=bx, lamps=lamps)

        def ds(c):                                     # торпедо и руль
            c.drawLine(*cam(.80, .80), *cam(.52, .97), ink("#22282e", 1, .055 * k))
            c.drawPath(blob([cam(*p) for p in [(.68, .94), (.76, 1.05), (.90, 1.02), (.95, .80), (.95, .46), (.84, .46), (.80, .66), (.70, .72)]]), ink("#000", shader=lin(cam(.6, 1.05), cam(.9, .5), ["#5a656e", "#3a444c", "#20272d"])))
            c.drawPath(rpoly(cam, [(.71, .82), (.725, .92), (.79, .90), (.775, .80)], .02), ink("#ffb454"))
            c.drawPath(rpoly(cam, [(.70, .74), (.71, .79), (.77, .78), (.76, .73)], .01), ink("#161b20"))
            a, b = np.array(cam(.42, 1.12)), np.array(cam(.60, .84))
            c.drawLine(*map(float, a), *map(float, b), ink("#161b20", 1, .062 * k))
            c.drawLine(*map(float, a), *map(float, b), ink("#4a545c", 1, .030 * k))
            c.drawPath(rpoly(cam, [(.27, 1.40), (.27, 1.45), (.40, 1.42), (.40, 1.37)], .02), ink("#2a3036"))
            c.drawPath(rpoly(cam, [(-.44, 1.525), (-.44, 1.555), (-.26, 1.555), (-.26, 1.525)], .012), ink("#fff4d6"))
        s.ds = bake(ds, Li, box=bx, lamps=lamps)

        def fg(c):
            B = rpoly(cam, BODY, .13)
            if cut:
                h_ = rpoly(cam, CUT, .06)
            else:
                h_ = skia.Path()
                h_.addPath(rpoly(cam, WR, .05))
                h_.addPath(rpoly(cam, WF, .06))
            for x in WX:
                a = skia.Path()
                a.addCircle(*cam(x, .33), .42 * k)
                B = skia.Op(B, a, skia.PathOp.kDifference_PathOp)
            F_ = skia.Op(B, h_, skia.PathOp.kDifference_PathOp)
            for x in WX:                               # арки и колёса
                c.save()
                c.clipPath(rpoly(cam, BODY, .13), skia.ClipOp.kIntersect, True)
                c.drawCircle(*cam(x, .33), .425 * k, ink("#12171c"))
                c.restore()
                c.drawCircle(*cam(x, .32), .325 * k, ink("#000", shader=lin(cam(x - .3, .6), cam(x + .3, .05), ["#474f57", "#262c32", "#14181c"])))
                c.drawCircle(*cam(x, .32), .195 * k, ink("#000", shader=lin(cam(x - .2, .5), cam(x + .2, .15), ["#f1f5f8", "#b4bfc9", "#77838e"])))
                c.drawCircle(*cam(x, .32), .06 * k, ink("#5d6873"))
                for i in range(5):
                    a = i * 1.2566 + .3
                    c.drawCircle(*cam(x + .125 * math.cos(a), .32 + .125 * math.sin(a)), .024 * k, ink("#4a545e"))
            c.drawPath(F_, ink("#000", shader=lin(cam(0, 1.7), cam(0, .28), [mul(col, 1.03), col, mix(col, sh, .55), sh], [0, .38, .70, 1])))
            c.save()
            c.clipPath(F_, skia.ClipOp.kIntersect, True)
            c.drawRect(skia.Rect.MakeLTRB(*cam(-2, .86), *cam(2, .79)), ink("#3f9a94"))
            c.drawRect(skia.Rect.MakeLTRB(*cam(-2, .77), *cam(2, .755)), ink("#3f9a94"))
            c.drawRect(skia.Rect.MakeLTRB(*cam(-2, .42), *cam(2, .2)), ink("#6d7c8b", .75))
            if not cut:
                for x in (-.965, .74):
                    c.drawPath(poly(cr([cam(x, 1.05), cam(x + .01, .7), cam(x - .04, .44)], 6), False), ink(mul(sh, .72), .9, .012 * k))
                c.drawLine(*cam(-1.0, .44), *cam(.7, .44), ink(mul(sh, .72), .9, .012 * k))
                for x in (-.84, -1.12):
                    c.drawPath(rpoly(cam, [(x, .92), (x, .96), (x + .16, .96), (x + .16, .92)], .015), ink("#6d7883"))
            c.drawPath(poly(cr([cam(.92, 1.06), cam(1.3, .99), cam(1.80, .86)], 6), False), ink("#ffffff", .8, .018 * k))
            c.restore()
            c.drawPath(h_, ink("#39434c", 1, (.050 if cut else .034) * k))
            c.drawPath(h_, ink("#8fa0ae", .9, (.016 if cut else .010) * k))
            if not cut:
                c.drawPath(h_, ink("#bcd6ea", .16))
                r = random.Random(4)
                c.save()
                c.clipPath(h_, skia.ClipOp.kIntersect, True)
                for Q in ((-1.52, 1.07), (-1.02, 1.05), (-.90, 1.07), (-.90, 1.52), (.68, 1.07), (.2, 1.48), (-.3, 1.07)):
                    for _ in range(9):
                        c.drawCircle(*cam(Q[0] + r.uniform(-.14, .14), Q[1] + r.uniform(-.07, .07)), r.uniform(.03, .09) * k, ink("#f0f8ff", .5, blur=.02 * k))
                c.restore()
            c.drawPath(rpoly(cam, [(-1.99, .40), (-1.99, .52), (-1.86, .54), (-1.86, .38)], .03), ink("#8592a0"))
            c.drawPath(rpoly(cam, [(1.86, .38), (1.86, .54), (2.00, .52), (2.00, .40)], .03), ink("#8592a0"))
            c.drawPath(rpoly(cam, [(1.82, .66), (1.80, .82), (1.89, .80), (1.96, .66)], .03), ink("#fff2c4"))
            c.drawPath(rpoly(cam, [(-1.965, .72), (-1.95, .94), (-1.885, .94), (-1.90, .72)], .025), ink("#e2473a"))
            c.drawPath(rpoly(cam, [(.66, 1.08), (.62, 1.17), (.74, 1.19), (.79, 1.09)], .03), ink(mix(col, sh, .5)))
            c.drawLine(*cam(-2.06, .285), *cam(-1.70, .30), ink("#59636d", 1, .055 * k))
            c.drawLine(*cam(-2.06, .292), *cam(-1.70, .307), ink("#aab4bd", 1, .020 * k))
            if snow > 0:
                snowcap(c, [cam(-1.60, 1.56), cam(-1.2, 1.66), cam(-.5, 1.69), cam(.1, 1.66), cam(.36, 1.57)], .13 * k * snow, 5)
                snowcap(c, [cam(.98, 1.07), cam(1.3, 1.01), cam(1.62, .96), cam(1.86, .84)], .10 * k * snow, 6)
        s.fg = bake(fg, L, box=bx, lamps=[(*q[:4], q[4] * .30) for q in lamps])

        def an(c):
            c.drawLine(*cam(.98, 1.04), *cam(.90, 2.02), ink("#2a323a", 1, .016 * k))
            c.drawCircle(*cam(.90, 2.02), .017 * k, ink("#2a323a"))
        s.an = bake(an, L, box=(cam(.7, 0)[0], cam(0, 2.1)[1], cam(1.2, 0)[0], cam(0, 1.0)[1]))

    def seat(s, c, a=12., x=0.):
        """Переднее кресло; a — наклон спинки назад, градусы."""
        cam, k = s.cam, s.k
        c.save()
        c.translate(*cam(-.20 + x, .60))
        c.rotate(-a)
        q = lambda P: blob([(u * k, -v * k) for u, v in P])
        c.drawPath(q([(-.07, .60), (-.08, .80), (.0, .84), (.07, .80), (.06, .60)]), ink("#000", shader=lin((.07 * k, 0), (-.1 * k, 0), SEAT)))
        c.drawPath(q([(-.10, -.02), (-.13, .30), (-.10, .62), (.0, .67), (.075, .62), (.085, .30), (.10, -.02)]), ink("#000", shader=lin((.1 * k, 0), (-.13 * k, 0), SEAT)))
        for v in (.18, .34, .50):
            c.drawPath(poly(cr([(-.11 * k, -v * k), (-.01 * k, -(v - .02) * k), (.08 * k, -v * k)], 5), False), ink(SEAT[2], .6, .010 * k))
        c.restore()
        c.drawPath(blob([cam(p + x, q_) for p, q_ in [(-.30, .47), (-.32, .60), (-.10, .67), (.24, .69), (.32, .62), (.30, .48)]]), ink("#000", shader=lin(cam(0, .69), cam(0, .47), SEAT)))

    def draw(s, S, t, people=None, Lp=None, fl=1., rec=12., tint=(1, 1, 1), sx=0., pre=None, seat=True):
        k, cam = s.k, s.cam
        S.put(s.inn, 1, lamp=fl, tint=tint, dx=sx)
        S.put(s.rs, 1, lamp=fl, tint=tint, dx=sx)
        Lp = Lp or s.Li.but(lamps=[(*q[:4], q[4] * fl) for q in s.lamps])
        bx = (cam(-1.75, 0)[0], cam(0, 1.62)[1], cam(1.05, 0)[0], cam(0, .42)[1])
        if pre:
            pre()

        def d(c):
            c.save()
            c.clipPath(rpoly(cam, CUT, .06), skia.ClipOp.kIntersect, True)
            c.translate(sx, 0)
            if seat:
                s.seat(c, rec)
            if people:
                people(c)
            c.restore()
        S.dyn(d, Lp, bx)
        S.put(s.ds, 1, lamp=fl, tint=tint, dx=sx)
        S.put(s.an, 1, tint=tint, dx=sx, sway=(5, 1.3, cam(0, 1.04)[1], .98 * k))
        S.put(s.fg, 1, lamp=fl, tint=tint, dx=sx)


def drift(c, cam, h=.40, seed=1, cols=("#eef6ff", "#b9d2ec"), x0=-2.6, x1=2.6, y1=None):
    """Сугроб у колёс перед машиной."""
    k = cam.k
    r = random.Random(seed)
    P = [(x0, -.05), (-2.35, h * .75), (-1.95, h * 1.25), (-1.45, h * .82), (-.9, h * .60), (-.2, h * .50), (.5, h * .56), (1.1, h * .80), (1.7, h * 1.15), (2.1, h * .95), (2.45, h * .35), (x1, -.05)]
    Q = [tuple(map(float, z)) for z in cr([cam(*p) for p in P], 8)]
    yb = y1 or cam(0, -.62)[1]
    c.drawPath(poly(Q + [(cam(x1 + .2, 0)[0], yb), (cam(x0 - .2, 0)[0], yb)]), ink("#000", shader=lin((0, cam(0, h * 1.2)[1]), (0, yb), [cols[0], mix(*cols, .55), mix(*cols, .55)], [0, .45, 1], [1, 1, 0])))
    c.drawPath(poly([(x, y + 4) for x, y in Q], False), ink("#ffffff", .85, 7, blur=1.5))
    for _ in range(90):
        x = r.uniform(x0, x1)
        c.drawCircle(*cam(x, r.uniform(-.2, h * .5)), r.uniform(1, 2.4), ink("#ffffff", .7))


def keep(S, cam, fn, P=CUT):
    """Выполнить fn, но внутрь салона не рисовать."""
    if eng.DRY:
        return fn()
    A = S.D[..., :3].copy()
    fn()
    q = np.array([S.pt(*cam(*p)) for p in P])
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [np.round(q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    a = (m.astype(np.float32) / 255)[..., None]
    b = m > 0
    D = S.D[..., :3]
    D[b] = (A[b] * a[b] + D[b] * (1 - a[b])).astype(np.uint8)


def rag(c, x, y, s, t, col="#e8382c", u=1.):
    """Красная тряпка на антенне: бьётся на ветру влево."""
    n = 16
    X = np.linspace(0, 1, n)
    A = np.stack([x - X * s * u, y + X * s * .10 + s * .11 * X ** .8 * np.sin(X * 7 - t * 15) - .03 * s], 1)
    B = np.stack([x - X * s * u * .96, y + s * .34 + X * s * .06 + s * .12 * X ** .8 * np.sin(X * 6.4 - t * 15 + .5)], 1)
    c.drawPath(poly(np.concatenate([A, B[::-1]])), ink("#000", shader=lin((x, y - s * .1), (x - s * .1, y + s * .45), [mul(col, 1.2), col, mul(col, .62)])))
    for i in (4, 8, 12):
        c.drawLine(*map(float, A[i]), *map(float, B[i]), ink(mul(col, .55), .35, s * .03))
    c.drawPath(blob([(x - s * .06, y - s * .02), (x + s * .07, y + s * .02), (x + s * .07, y + s * .30), (x - s * .06, y + s * .34)]), ink(mul(col, .75)))


def note(c, x, y, s, col, a=1., b=False):
    q = ink(col, a)
    c.drawOval(skia.Rect.MakeLTRB(x - s * .22, y - s * .15, x + s * .22, y + s * .15), q)
    c.drawLine(x + s * .19, y, x + s * .19, y - s * .85, ink(col, a, s * .09))
    if b:
        c.drawOval(skia.Rect.MakeLTRB(x + s * .38, y - s * .22, x + s * .82, y + s * .08), q)
        c.drawLine(x + s * .79, y - s * .07, x + s * .79, y - s * .92, ink(col, a, s * .09))
        c.drawPath(poly([(x + s * .15, y - s * .90), (x + s * .83, y - s * .98), (x + s * .83, y - s * .78), (x + s * .15, y - s * .70)]), q)
    else:
        c.drawPath(poly(cr([(x + s * .19, y - s * .85), (x + s * .42, y - s * .66), (x + s * .40, y - s * .36)], 5), False), ink(col, a, s * .10))


def car3(M):
    """Машина для макета: x — вдоль, нос к +x."""
    P = np.array(BODY)
    w = .76
    b = M.part("body")
    ctr = np.array([-.3, .8])
    A = np.array([(p.x(), p.y()) for p in []]) if False else cr([tuple(p) for p in P], 4, close=True)
    n = len(A)
    for s in (-1, 1):
        T = []
        for i in range(n):
            a, c_ = A[i], A[(i + 1) % n]
            T.append([(ctr[0], s * w, ctr[1]), (a[0], s * w, a[1]), (c_[0], s * w, c_[1])] if s > 0 else [(ctr[0], s * w, ctr[1]), (c_[0], s * w, c_[1]), (a[0], s * w, a[1])])
        T = np.array(T)
        b.tri(T, np.tile([0., s, 0], (n, 3, 1)), np.zeros((n, 3, 2)), None, "#e9eef2", 501 + s)
    ids = b.nid()
    for i in range(n):
        a, c_ = A[i], A[(i + 1) % n]
        d = c_ - a
        nn = np.array([-d[1], 0, d[0]]) / max(1e-9, np.linalg.norm(d))
        if nn @ np.array([(a[0] - ctr[0]), 0, a[1] - ctr[1]]) < 0:
            nn = -nn
        b.quad([(a[0], -w, a[1]), (c_[0], -w, c_[1]), (c_[0], w, c_[1]), (a[0], w, a[1])], None, "#f4f7f9", idn=ids, n=nn, two=True)
    for i, a in enumerate(P):
        for s in (-1, 1):
            q = P[(i + 1) % len(P)]
            b.E.append(((a[0], s * w, a[1]), (q[0], s * w, q[1])))
    g = M.part("glass")
    for s in (-1, 1):
        for Q in (WR, WF):
            q = np.array(Q)
            m = q.mean(0)
            T = []
            for i in range(len(q)):
                a, c_ = q[i], q[(i + 1) % len(q)]
                t = [(m[0], s * (w + .006), m[1]), (a[0], s * (w + .006), a[1]), (c_[0], s * (w + .006), c_[1])]
                nz = np.cross(np.array(t[1]) - t[0], np.array(t[2]) - t[0])[1]
                T.append(t if nz * s > 0 else [t[0], t[2], t[1]])
            g.tri(np.array(T), np.tile([0., s, 0], (len(T), 3, 1)), np.zeros((len(T), 3, 2)), None, "#34526b", 511 + s + int(q[0][0] * 10))
        for y0, y1, col in ((.79, .86, "#3f9a94"),):
            g.quad([(-1.95, s * (w + .004), y0), (1.94, s * (w + .004), y0), (1.86, s * (w + .004), y1), (-1.95, s * (w + .004), y1)], None, col, n=(0, s, 0), two=True)
    for a, c_ in (((.42, 1.52), (.88, 1.12)), ((-1.66, 1.46), (-1.80, 1.13))):
        d = np.array([c_[0] - a[0], 0, c_[1] - a[1]])
        nn = np.array([-d[2], 0, d[0]])
        nn = nn / np.linalg.norm(nn)
        nn = nn if nn[2] > 0 else -nn
        o = nn * .012
        g.quad([(a[0] + o[0], -.64, a[1] + o[2]), (c_[0] + o[0], -.70, c_[1] + o[2]), (c_[0] + o[0], .70, c_[1] + o[2]), (a[0] + o[0], .64, a[1] + o[2])], None, "#34526b", n=nn, two=True)
    h = M.part("wheels")
    for x in WX:
        for s in (-1, 1):
            h.log((x, s * .58, .32), (x, s * .80, .32), .325, .325, t=None, col="#2a3036", n=22, caps=(None, None))
            for r_, y, col in ((.325, .801, "#2a3036"), (.20, .812, "#c9d2da"), (.06, .82, "#5d6873")):
                m = 22
                c0 = np.array([x, s * y, .32])
                T = [[c0, c0 + [r_ * math.cos(2 * math.pi * i / m), 0, r_ * math.sin(2 * math.pi * i / m)], c0 + [r_ * math.cos(2 * math.pi * (i + 1) / m), 0, r_ * math.sin(2 * math.pi * (i + 1) / m)]] for i in range(m)]
                h.tri(np.array(T), np.tile([0., s, 0], (m, 3, 1)), np.zeros((m, 3, 2)), None, col, 600 + int(r_ * 100))
    for s in (-1, 1):
        g.box(1.90, s * .56 - .13, .64, .06, .26, .16, None, "#fff2c4")
        g.box(-1.99, s * .60 - .08, .72, .05, .16, .22, None, "#e2473a")
    p = M.part("pipe")
    p.log((-1.6, -.46, .27), (-2.14, -.46, .26), .055, .055, t=None, col="#98a4ae", n=14, caps=(None, None))
    p.log((-2.10, -.46, .26), (-2.16, -.46, .26), .066, .066, t=None, col="#6f7b86", n=14, caps=(None, None))
