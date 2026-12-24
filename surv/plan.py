"""Чертёж, который рисуется на глазах: запись линий, карандаш, размеры, бумага."""
from world import *


def _mc(m):
    r = skia.Matrix()
    r.preConcat(m)
    return r


class Rec:
    """Подставной холст: запоминает линии, чтобы потом проявлять их по порядку."""

    def __init__(s):
        s.ops, s.m = [], [skia.Matrix()]

    def _add(s, kind, a, paint, ln):
        s.ops.append((kind, a, skia.Paint(paint) if paint is not None else None, ln, _mc(s.m[-1])))

    def drawPath(s, p, paint):
        p = skia.Path(p)
        st = paint.getStyle() == skia.Paint.kStroke_Style
        s._add("path" if st else "fill", p, paint, skia.PathMeasure(p, False, 1).getLength() if st else 0)

    def drawLine(s, x0, y0, x1, y1, paint):
        s.drawPath(poly([(x0, y0), (x1, y1)], False), paint)

    def drawCircle(s, x, y, r, paint):
        p = skia.Path()
        p.addCircle(x, y, r)
        s.drawPath(p, paint)

    def drawOval(s, r, paint):
        p = skia.Path()
        p.addOval(r)
        s.drawPath(p, paint)

    def drawRect(s, r, paint):
        p = skia.Path()
        p.addRect(r)
        s.drawPath(p, paint)

    def drawArc(s, r, a, b, c_, paint):
        p = skia.Path()
        p.addArc(r, a, b)
        s.drawPath(p, paint)

    def drawString(s, t, x, y, f, paint):
        s._add("text", (t, x, y, f), paint, 60)

    def save(s):
        s.m.append(_mc(s.m[-1]))

    def restore(s):
        s.m.pop()

    def translate(s, x, y):
        s.m[-1].preTranslate(x, y)

    def rotate(s, a):
        s.m[-1].preRotate(a)

    def scale(s, x, y):
        s.m[-1].preScale(x, y)


class Draw:
    """Проявление записанного рисунка. order — функция сортировки (op, индекс) → ключ."""

    def __init__(s, fn, pw=.62, c0=6):
        r = Rec()
        fn(r)
        s.ops = r.ops
        w = np.array([(o[3] ** pw + c0) if o[3] else .5 for o in s.ops])
        s.c = np.r_[0, np.cumsum(w)] / w.sum()

    def show(s, c, u, al=1.):
        """Нарисовать первые u (0…1) чертежа; вернуть кончик карандаша."""
        tip = None
        for i, (k, a, p, ln, m) in enumerate(s.ops):
            if s.c[i] >= u:
                break
            v = clamp((u - s.c[i]) / max(1e-9, s.c[i + 1] - s.c[i]))
            c.save()
            c.concat(m)
            q = p
            if al < 1:
                q = skia.Paint(p)
                q.setAlphaf(p.getAlphaf() * al)
            if k == "path":
                if v < 1:
                    if q is p:
                        q = skia.Paint(p)
                    e = skia.TrimPathEffect.Make(0, min(.9995, max(.002, v)))
                    o = p.getPathEffect()
                    q.setPathEffect(skia.PathEffect.MakeCompose(e, o) if o else e)
                c.drawPath(a, q)
            elif k == "fill":
                c.drawPath(a, q)
            else:
                if v < 1:
                    q = skia.Paint(q)
                    q.setAlphaf(q.getAlphaf() * v)
                c.drawString(*a, q)
            c.restore()
        return s.tip(u)

    def tip(s, u):
        u = clamp(u, 0, .99999)
        i = int(np.searchsorted(s.c, u, side="right")) - 1
        while i > 0 and s.ops[i][0] == "fill":
            i -= 1
        k, a, p, ln, m = s.ops[i]
        v = clamp((u - s.c[i]) / max(1e-9, s.c[i + 1] - s.c[i]))
        if k == "path" and ln > 0:
            q = skia.PathMeasure(a, False, 1).getPosTan(ln * v)
            pt = q[0] if isinstance(q, (tuple, list)) else q
            pt = m.mapXY(pt.x(), pt.y()) if hasattr(m, "mapXY") else m.mapPoints([pt])[0]
        elif k == "text":
            pt = m.mapXY(a[1] + a[3].measureText(a[0]) * v, a[2])
        else:
            b = a.getBounds()
            pt = m.mapXY(b.centerX(), b.centerY())
        return np.array([pt.x(), pt.y()])


def paper_bake(seed=2, cols=("#1c4f8c", "#123a6e", "#0c2a52"), grid=True, ctr=(.42, .36)):
    """Синяя бумага с сеткой и сгибами, с запасом под движение камеры."""
    if DRY or eng.DRY:
        return eng._Nul()
    w, h = W + 2 * MX, H + 2 * MY
    l = Layer(w, h)
    c = l.c
    c.translate(MX, MY)
    c.drawRect(skia.Rect.MakeLTRB(-MX, -MY, W + MX, H + MY), ink("#000", shader=radg((W * ctr[0], H * ctr[1]), 1500, list(cols), [0, .55, 1])))
    if grid:
        for s_, a, q in ((40, .07, 1), (200, .15, 1.4)):
            for x in range(20 - 200, W + MX, s_):
                c.drawLine(x, -MY, x, H + MY, ink(INK, a, q))
            for y in range(20 - 200, H + MY, s_):
                c.drawLine(-MX, y, W + MX, y, ink(INK, a, q))
    o = l.a[..., :3].astype(np.float32) / 255
    n = noise(w, h, 260, seed, 5) - .5
    m = noise(w, h, 9, seed + 1, 2) - .5
    o *= (1 + .20 * n + .10 * m)[..., None]
    for x, y, v in ((W / 2 + MX, None, .05), (None, H / 3 + MY, .05), (None, 2 * H / 3 + MY, .05)):
        d = (np.arange(w) - x) if x else (np.arange(h) - y)
        g = np.exp(-(d / 9) ** 2) - .8 * np.exp(-((d - 12) / 12) ** 2)
        o = o + (g[None, :, None] if x else g[:, None, None]) * v
    return bake_rgb(np.clip(o, 0, 1), -MX, -MY, 1.)


def tr_paper(A, B, u, t, b):
    """Лист чертежа ложится снизу поверх кадра."""
    y = int(H * (1 - back(u, .55)) + .5)
    y = max(0, y)
    if y >= H:
        return
    B2 = B.D[:H - y]
    if y > 0:
        sh = np.linspace(1, .45, min(y, 90))[:, None, None]
        r = A.D[max(0, y - 90):y, :, :3]
        r[:] = (r * sh[-r.shape[0]:]).astype(np.uint8)
    A.D[y:] = B2
    if y > 0:
        A.D[y:min(H, y + 5), :, :3] = np.minimum(255, A.D[y:min(H, y + 5), :, :3].astype(int) + 60).astype(np.uint8)


TR["paper"] = tr_paper


def dim_t(c, a, b, s, u, off=0, col=INK, size=40, ta=None, side=0, hot=0.):
    """Размер: стрелки разъезжаются, число всплывает. u — 0…1 появление; hot — подсветка."""
    if u <= 0:
        return
    a, b = np.array(a, float), np.array(b, float)
    d = (b - a) / np.linalg.norm(b - a)
    n = np.array([-d[1], d[0]])
    v = eo(min(1, u * 1.6))
    if off:
        for p in (a, b):
            q = p + n * off * 1.12 * v
            c.drawLine(*map(float, p + n * np.sign(off) * 6), *map(float, q), ink(col, .5, 1.6))
        a, b = a + n * off, b + n * off
    m = (a + b) / 2
    a1, b1 = m + (a - m) * v, m + (b - m) * v
    lw = 2.6 + 1.6 * hot
    if hot > 0:
        c.drawPath(poly([a1, b1], False), ink(col, .35 * hot, 14, blur=6))
    c.drawPath(poly([a1, b1], False), ink(col, .95, lw))
    tk = 16 + 4 * hot
    for p, s_ in ((a1, 1), (b1, -1)):
        c.drawPath(poly([p, p + d * s_ * tk + n * tk * .32, p + d * s_ * tk - n * tk * .32]), ink(col))
    k = spring((u - .35) * .8, 2.6, .5) if u > .35 else 0
    if k <= 0:
        return
    f = font("BalsamiqSans-Bold", size)
    c.save()
    if ta is not None:
        c.translate(m[0] + ta[0], m[1] + ta[1])
    else:
        c.translate(*map(float, m))
        ang = math.degrees(math.atan2(d[1], d[0]))
        ang += -180 if ang > 89 else 180 if ang < -91 else 0
        c.rotate(ang)
        c.translate(0, -14 if side >= 0 else 14 + size * .72)
    q = (.5 + .5 * k) * (1 + .14 * hot)
    c.scale(q, q)
    text(c, s, 0, 0, f, col, al=ta[2] if ta is not None and len(ta) > 2 else "c")
    c.restore()


def sheet_frame(c, title, sheet="лист 1", view="вид спереди"):
    """Рамка листа, заголовок, штамп."""
    for o, w in ((44, 4), (58, 1.6)):
        c.drawRect(skia.Rect.MakeLTRB(o, o + 90, W - o, H - o - 60), ink(INK, .85, w))
    text(c, title, 90, 232, font("BalsamiqSans-Bold", 62), "#ffffff", al="l")
    fr = font("BalsamiqSans-Regular", 34)
    x, y = 560, 1622
    for r in ((x, y, W - 58, H - 118), (x, y, W - 58, y + 84), (x, y + 84, x + 236, H - 118)):
        c.drawRect(skia.Rect.MakeLTRB(*r), ink(INK, .85, 2.4))
    text(c, "ДОЖИТЬ ДО УТРА", (x + W - 58) / 2, y + 58, font("BalsamiqSans-Bold", 42), "#ffffff")
    text(c, sheet, x + 118, y + 146, fr, INK)
    text(c, view, (x + 236 + W - 58) / 2, y + 146, fr, INK)


def pencil_at(c, x, y, a=-38, s=300, lift=0.):
    """Карандаш остриём в точке x, y."""
    c.save()
    c.translate(x + lift * 30, y - lift * 60)
    c.rotate(a)
    c.save()
    c.translate(10 + lift * 26, 14 + lift * 40)
    c.drawRect(skia.Rect.MakeLTRB(18, -14, s + 60, 20), ink("#04101f", .42, blur=10 + 8 * lift))
    c.restore()
    for y0, y1, col in ((-17, -6, "#f7c64b"), (-6, 7, "#eda92f"), (7, 17, "#c9821d")):
        c.drawRect(skia.Rect.MakeLTRB(60, y0, s, y1), ink(col))
    c.drawPath(poly([(60, -17), (60, 17), (0, 0)]), ink("#f0cfa0"))
    c.drawPath(poly([(20, -5.7), (20, 5.7), (0, 0)]), ink("#26303a"))
    c.drawRect(skia.Rect.MakeLTRB(s, -17, s + 34, 17), ink("#000", shader=lin((0, -17), (0, 17), ["#e6ebee", "#8a969e"])))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(s + 34, -16, s + 74, 16), 12, 12), ink("#d8685a"))
    c.restore()


def pencil_track(dr, uf, t, k=5, h=.035):
    """Сглаженный кончик карандаша: среднее по соседним моментам."""
    return np.mean([dr.tip(uf(t + (i - k // 2) * h)) for i in range(k)], 0)
