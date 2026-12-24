"""Звери серий: лось, песец, ёж, краб, медведь, летучие мыши, чайка, рыба."""
from hero import *


def gait(u, A, lf, sup=.6):
    """Шаг ноги: u — фаза, A — полшага, lf — подъём. Путь за цикл = 2A/sup."""
    u %= 1
    if u < sup:
        return A * (1 - 2 * u / sup), 0.
    v = (u - sup) / (1 - sup)
    return A * (-1 + 2 * ss(v)), lf * math.sin(math.pi * v)


def leg2(c, T, hip, foot, l1, l2, side, r, col, col2=None, hoof="#241a14", hs=.05, s=1.):
    kn, ft = ik(np.array(hip), np.array(foot), l1, l2, side)
    noodle(c, [T(*hip), T(*kn), T(*ft)], [r[0] * s, r[1] * s, r[2] * s], col, col2 or mul(col, .6), bend=.2)
    if hoof:
        c.drawPath(poly([T(ft[0] - hs * .72, ft[1] + hs * .62), T(ft[0] + hs * .82, ft[1] + hs * .62), T(ft[0] + hs * 1.2, ft[1] - r[2] * 1.05), T(ft[0] - hs * .85, ft[1] - r[2] * 1.05)]), ink(hoof))


def moose(c, x, y, s, f=1, ph=None, nod=0., look=0., bl=0., col="#6a4b38", snow=0.):
    """Лось: x, y — под брюхом, s — рост в холке; ph — фаза шага; путь за цикл 0,93·s."""
    T = lambda a, b: (x + f * a * s, y - b * s)
    p = ph if ph is not None else 0.
    A = .28 if ph is not None else 0
    bob = .012 * math.sin(12.566 * p + .5) if ph is not None else 0
    lg, dk = "#a8937c", mul(col, .55)
    ft = [gait(p + o, A, .13) for o in (0., .5, .25, .75)]
    leg2(c, T, (-.46, .60 + bob), (-.44 + ft[0][0], ft[0][1] + .05), .33, .33, 1, (.085, .046, .032), mul(lg, .62), s=s)
    leg2(c, T, (.30, .60 + bob), (.30 + ft[2][0], ft[2][1] + .05), .32, .32, -1, (.075, .044, .030), mul(lg, .62), s=s)
    B = lambda a, b: T(a, b + bob)
    q = lambda P: blob([B(*z) for z in P])
    c.drawPath(q([(-.60, .80), (-.67, .74), (-.65, .66), (-.58, .70)]), ink(dk))
    body = q([(-.62, .70), (-.56, .87), (-.32, .92), (.02, .94), (.24, 1.05), (.42, 1.00), (.52, .80), (.44, .58), (.12, .50), (-.32, .50), (-.57, .56)])
    c.drawPath(body, ink("#000", shader=lin(B(-.1, 1.05), B(0, .48), [mul(col, 1.28), col, dk], [0, .45, 1])))
    c.save()
    c.clipPath(body, skia.ClipOp.kIntersect, True)
    r = random.Random(4)
    for i in range(60):
        a, b = r.uniform(-.6, .48), r.uniform(.5, 1.0)
        c.drawLine(*B(a, b), *B(a - .03, b - .045), ink(mul(col, r.choice([.7, 1.35])), .35, .008 * s))
    c.restore()
    leg2(c, T, (-.50, .64 + bob), (-.50 + ft[1][0], ft[1][1] + .035), .345, .335, 1, (.105, .052, .035), lg, s=s)
    leg2(c, T, (.36, .62 + bob), (.36 + ft[3][0], ft[3][1] + .035), .33, .32, -1, (.09, .050, .033), lg, s=s)
    c.drawPath(q([(-.62, .72), (-.55, .82), (-.42, .80), (-.38, .62), (-.46, .52), (-.58, .56)]), ink(col))
    c.drawPath(q([(.24, .86), (.38, .92), (.48, .78), (.44, .60), (.32, .54), (.24, .66)]), ink(col))
    # шея и голова
    a = nod - .06
    R = lambda u, v: B(.40 + u * math.cos(a) - v * math.sin(a), .86 + u * math.sin(a) + v * math.cos(a))
    h = lambda P: blob([R(*z) for z in P])

    def antler(k_, d):
        P = [(.0, .0), (-.06, .10), (-.24, .15), (-.38, .30), (-.25, .27), (-.24, .42), (-.12, .31), (-.04, .46), (.03, .31), (.13, .40), (.12, .22), (.22, .22), (.12, .08), (.05, .02)]
        c.drawPath(poly(cr([R(.29 + d + u, .23 + v) for u, v in P], 4, True)), ink("#000", shader=lin(R(.3, .65), R(.3, .2), [mul("#d9bd8e", k_), mul("#9c7850", k_)])))
        if snow:
            c.drawPath(poly(cr([R(.29 + d + u, .235 + v) for u, v in ((-.24, .16), (-.12, .13), (.0, .10))], 4), False), ink("#f4faff", .9, .03 * s * snow))
    antler(.62, .07)
    c.drawPath(h([(-.12, .10), (.06, .20), (.22, .27), (.34, .22), (.30, .04), (.14, -.12), (-.02, -.24), (-.14, -.12)]), ink("#000", shader=lin(R(0, .25), R(.1, -.2), [mul(col, 1.2), col, dk])))
    c.drawPath(h([(.18, .02), (.20, -.10), (.23, -.18), (.26, -.09), (.28, .04)]), ink(dk))
    c.drawPath(h([(.24, .26), (.36, .24), (.50, .14), (.60, .07), (.655, .0), (.64, -.075), (.56, -.10), (.44, -.05), (.32, .0), (.22, .07)]), ink("#000", shader=lin(R(.4, .24), R(.45, -.1), [mul(col, 1.22), col, mul(col, .7)], [0, .5, 1])))
    c.drawPath(h([(.55, .09), (.64, .03), (.665, -.035), (.62, -.09), (.555, -.06), (.53, .01)]), ink(mul(col, 1.18)))
    c.drawOval(skia.Rect.MakeLTRB(*[float(v) for v in (R(.615, .015)[0] - .014 * s, R(.615, .015)[1] - .010 * s, R(.615, .015)[0] + .014 * s, R(.615, .015)[1] + .012 * s)]), ink("#1b110c"))
    c.drawPath(poly(cr([R(.645, -.055), R(.57, -.052), R(.50, -.038)], 4), False), ink("#2a1a12", .9, .010 * s))
    c.drawPath(h([(.20, .24), (.10, .33), (.07, .30), (.15, .19)]), ink(mul(col, .82)))
    antler(1., 0)
    if bl < .6:
        c.drawCircle(*R(.40, .135), .019 * s, ink("#140c09"))
        c.drawCircle(*R(.405 + look * .004, .142), .0065 * s, ink("#ffffff"))
    else:
        c.drawPath(poly(cr([R(.382, .135), R(.40, .128), R(.418, .135)], 4), False), ink("#140c09", 1, .008 * s))
    if snow:
        c.drawPath(poly(cr([B(-.5, .895), B(-.2, .935), B(.1, .97), B(.3, 1.045)], 6), False), ink("#f4faff", .85, .035 * s * snow))


def fox(c, x, y, s, f=1, ph=None, sit=0., curl=0., sniff=0., t=0., look=0., bl=0., col="#f4f7fb", sh="#b4c6da", tail=0., ears=0.):
    """Песец (ears>0 — фенек с большими ушами): s — длина тела; sit — сидит, curl — свернулся клубком."""
    T = lambda a, b: (x + f * a * s, y - b * s)
    q = lambda P: blob([T(*z) for z in P])
    g = lambda a, b: ink("#000", shader=lin(T(*a), T(*b), [col, col, sh], [0, .45, 1]))
    if curl > .5:
        br = .012 * math.sin(t * 1.6)
        c.drawPath(q([(-.42, .02), (-.46, .20), (-.28, .38 + br), (.04, .42 + br), (.32, .32 + br), (.44, .14), (.38, .0), (0, -.02)]), g((-.1, .42), (.1, 0)))
        r = random.Random(2)
        for i in range(26):
            a = r.uniform(.3, 2.8)
            u, v = .40 * math.cos(a), .12 + .27 * math.sin(a)
            c.drawLine(*T(u, v), *T(u * 1.08, v + .035), ink(col, .9, .014 * s))
        c.drawPath(q([(.44, .16), (.46, .02), (.26, -.03), (-.02, -.02), (-.22, .03), (-.24, .10), (-.06, .14), (.18, .15), (.34, .24)]), g((.2, .2), (.1, -.03)))
        c.drawPath(q([(-.30, .24), (-.36, .13), (-.30, .05), (-.16, .045), (-.05, .10), (-.05, .22), (-.16, .28)]), g((-.2, .28), (-.2, .05)))
        for d in (-.27, -.13):
            tw = .03 * ears * max(0, math.sin(t * 1.1 + d * 9)) ** 24
            h_ = .10 + .15 * ears
            w_ = .045 + .022 * ears
            dx = (-.05 if d < -.2 else .06) * ears + tw
            c.drawPath(q([(d - w_, .24), (d - .02 + dx - .03 * ears, .25 + h_ * .7), (d - .01 + dx, .25 + h_), (d + .02 + dx, .25 + h_ * .7), (d + w_, .24)]), ink(mul(sh, 1.08) if not ears else col))
            if ears:
                c.drawPath(q([(d - w_ * .5, .26), (d - .012 + dx, .25 + h_ * .82), (d + w_ * .5, .26)]), ink("#e8a890", .85))
        for d in (-.27, -.17):
            c.drawPath(poly(cr([T(d - .028, .155), T(d, .140), T(d + .028, .155)], 4), False), ink("#3a4654", 1, .013 * s))
        c.drawCircle(*T(-.25, .078), .019 * s, ink("#2a323c"))
        return
    p = ph if ph is not None else 0.
    A = .15 if ph is not None else 0.
    bob = .014 * math.sin(12.566 * p) if ph is not None else 0.
    ft = [gait(p + o, A, .07) for o in (0., .5, .25, .75)]
    if sit < .5:
        leg2(c, T, (-.26, .28 + bob), (-.24 + ft[0][0], ft[0][1] + .015), .15, .15, 1, (.06, .036, .028), sh, hoof=None, s=s)
        leg2(c, T, (.20, .27 + bob), (.21 + ft[2][0], ft[2][1] + .015), .14, .14, -1, (.05, .034, .026), sh, hoof=None, s=s)
    wv = .05 * math.sin(t * 2.6) + tail
    c.drawPath(q([(-.30, .34 + bob), (-.44, .36), (-.66, .30 + wv), (-.84, .20 + wv * 1.6), (-.80, .10 + wv * 1.6), (-.60, .12 + wv), (-.38, .20)]), g((-.5, .38), (-.5, .1)))
    B = lambda a, b: T(a, b + bob)
    q2 = lambda P: blob([B(*z) for z in P])
    c.drawPath(q2([(-.37, .30), (-.30, .42), (-.08, .445), (.14, .44), (.27, .38), (.28, .24), (.10, .17), (-.18, .17), (-.34, .20)]), g((-.1, .45), (0, .16)))
    if sit < .5:
        leg2(c, T, (-.28, .29 + bob), (-.29 + ft[1][0], ft[1][1]), .155, .155, 1, (.072, .040, .030), col, sh, hoof=None, s=s)
        leg2(c, T, (.21, .28 + bob), (.22 + ft[3][0], ft[3][1]), .145, .145, -1, (.056, .037, .028), col, sh, hoof=None, s=s)
    a = -.55 * sniff + look
    R = lambda u, v: B(.24 + u * math.cos(a) - v * math.sin(a), .40 + u * math.sin(a) + v * math.cos(a) - .10 * sniff)
    h = lambda P: blob([R(*z) for z in P])
    c.drawPath(h([(-.10, .02), (-.02, .16), (.02, -.14), (-.10, -.14)]), ink(col))
    c.drawPath(h([(-.07, .06), (-.02, .17), (.09, .18), (.17, .10), (.29, .03), (.315, -.015), (.27, -.045), (.14, -.07), (.0, -.10), (-.08, -.04)]), ink("#000", shader=lin(R(.05, .2), R(.08, -.1), [col, col, sh], [0, .5, 1])))
    for u, w in ((.005, .9), (.075, 1.)):
        e_ = .15 * ears
        c.drawPath(h([(u - .035 - .02 * ears, .145), (u - .035 * (1 + ears) - .02 * ears, .21 + e_ * .6), (u - .012 - .06 * ears, .255 * w + .02 + e_), (u + .025, .21 + e_ * .5), (u + .045 + .012 * ears, .150)] if ears else [(u - .035, .145), (u - .012, .255 * w + .02), (u + .045, .150)]), ink(sh if w < 1 else col))
        c.drawPath(h([(u - .015 - .012 * ears, .155), (u - .004 - .045 * ears, .215 + e_ * .95), (u + .025, .155)]), ink("#c9a9a6" if not ears else "#e8a890", .7))
    c.drawCircle(*R(.302, .004), .021 * s, ink("#28303a"))
    c.drawPath(poly(cr([R(.27, -.035), R(.22, -.040), R(.18, -.03)], 4), False), ink("#5a6876", .9, .010 * s))
    if bl < .6:
        c.drawCircle(*R(.135, .065), .021 * s, ink("#28303a"))
        c.drawCircle(*R(.142, .073), .007 * s, ink("#ffffff"))
    else:
        c.drawPath(poly(cr([R(.112, .065), R(.135, .056), R(.158, .065)], 4), False), ink("#28303a", 1, .011 * s))


def hedgehog(c, x, y, s, f=1, ph=None, curl=0., t=0., leaf=True, bl=0., nod=0.):
    """Ёж: s — длина; curl 0…1 — свернулся."""
    T = lambda a, b: (x + f * a * s, y - b * s)
    q = lambda P: blob([T(*z) for z in P])
    r = random.Random(7)
    p = ph if ph is not None else 0.
    bob = .010 * math.sin(12.566 * p) if ph is not None else .006 * math.sin(t * 1.8)
    if curl < .7:
        for i, a in enumerate((-.24, -.10, .16, .28)):
            dx, lf = gait(p + (0, .5, .25, .75)[i], .06 if ph is not None else 0, .03)
            c.drawPath(q([(a + dx - .035, .10), (a + dx - .04, lf + .01), (a + dx + .06, lf), (a + dx + .035, .10)]), ink("#8a6046"))
        hd = -.14 * nod
        c.drawPath(q([(.20, .10), (.20, .33 + hd), (.33, .34 + hd), (.46, .20 + hd), (.555, .135 + hd), (.56, .10 + hd), (.44, .06 + hd), (.28, .06)]), ink("#000", shader=lin(T(.3, .34), T(.35, .05), ["#f0cfa4", "#d9ae7e", "#a97f58"])))
        c.drawCircle(*T(.560, .122 + hd), .026 * s, ink("#241712"))
        c.drawPath(q([(.255, .30 + hd), (.265, .385 + hd), (.335, .36 + hd), (.325, .285 + hd)]), ink("#c0916a"))
        if bl < .6:
            c.drawCircle(*T(.405, .215 + hd), .022 * s, ink("#1c110c"))
            c.drawCircle(*T(.411, .223 + hd), .008 * s, ink("#ffffff"))
        else:
            c.drawPath(poly(cr([T(.385, .215 + hd), T(.405, .205 + hd), T(.425, .215 + hd)], 4), False), ink("#1c110c", 1, .011 * s))
    C0 = (-.02, .20) if curl < .7 else (0., .24)
    a0, a1 = (.12, 3.35) if curl < .7 else (-1.0, 4.14)
    for lay in range(5):
        k = 1 - lay * .17
        n = int(46 * k)
        for i in range(n):
            a = lerp(a0, a1, (i + r.random()) / n)
            rx, ry = .36 * k, .24 * k
            u, v = C0[0] + rx * math.cos(a), C0[1] + ry * math.sin(a) + bob
            d = np.array([math.cos(a) - .55, math.sin(a) * .9 + .25])
            d /= np.linalg.norm(d)
            ln = r.uniform(.09, .14)
            c.drawLine(*T(u - d[0] * .05, v - d[1] * .05), *T(u + d[0] * ln, v + d[1] * ln), ink(["#3b2a20", "#5c4433", "#7d6048", "#9a7c5e", "#c4a582"][min(4, lay + r.randrange(2))], 1, .020 * s))
        if lay == 0:
            c.drawPath(blob([T(C0[0] + .37 * math.cos(a), max(.03, C0[1] + .25 * math.sin(a) + bob)) for a in np.linspace(0, 6.28, 14)[:-1]]), ink("#4a3628"))
    if leaf:
        leaves(c, [(*T(-.16, .47 + bob), .10 * s, 2.2, "#d9822b", 1), (*T(.05, .49 + bob), .085 * s, .7, "#c0452a", 2), (*T(-.30, .37 + bob), .07 * s, 1.2, "#e0b04a", 0)])


def crab(c, x, y, s, f=1, ph=0., t=0., up=0., look=0., col="#d8573a", bl=0.):
    """Краб: s — ширина панциря; ходит боком, ph — фаза; up — поднятые клешни."""
    T = lambda a, b: (x + f * a * s, y - b * s)
    q = lambda P: blob([T(*z) for z in P])
    bob = .03 * abs(math.sin(ph * 12.566))
    dk = mul(col, .62)
    for sd in (-1, 1):
        for i in range(3):
            dx, lf = gait(ph + i * .33 + (sd > 0) * .5, .09, .10)
            h = (sd * (.30 + i * .08), .20 + bob)
            ft = (sd * (.52 + i * .17) + dx, lf)
            kn = ((h[0] + ft[0]) / 2 + sd * .06, .36 - .05 * i + bob + lf * .5)
            for w, cl in ((.085, dk), (.055, col)):
                c.drawPath(poly([T(*h), T(*kn), T(*ft)], False), ink(cl, 1, w * s))
        a = up * 1.2 + .10 * math.sin(t * 2.2 + sd)
        o = (sd * .42, .30 + bob)
        e = (o[0] + sd * .20 * math.cos(a), o[1] + .05 + .26 * math.sin(a))
        c.drawPath(poly([T(*o), T(*e)], False), ink(dk, 1, .12 * s))
        c.drawPath(poly([T(*o), T(*e)], False), ink(col, 1, .085 * s))
        op = .06 + .05 * math.sin(t * 5 + sd * 2) * (up > .2)
        R = lambda u, v: T(e[0] + sd * (u * math.cos(a) - v * math.sin(a)), e[1] + u * math.sin(a) + v * math.cos(a))
        c.drawPath(blob([R(-.05, -.08), R(-.06, .08), R(.08, .15), (R(.28, .06 + op)), R(.15, .03), R(.04, .0), R(.10, -.08)]), ink("#000", shader=lin(R(0, .16), R(0, -.1), [mul(col, 1.3), col, dk])))
        c.drawPath(blob([R(-.03, -.09), R(.05, .01), R(.15, -.0), R(.27, .01 - op), R(.12, -.10)]), ink(mul(col, .88)))
        c.drawLine(*T(sd * .11, .42 + bob), *T(sd * .13, .56 + bob), ink(dk, 1, .035 * s))
        if bl < .6:
            c.drawCircle(*T(sd * .13, .60 + bob), .062 * s, ink("#fff7ec"))
            c.drawCircle(*T(sd * .13 + look * .02, .60 + bob), .036 * s, ink("#1b110d"))
        else:
            c.drawCircle(*T(sd * .13, .60 + bob), .062 * s, ink(col))
    c.drawPath(q([(-.46, .26 + bob), (-.40, .42 + bob), (0, .50 + bob), (.40, .42 + bob), (.46, .26 + bob), (.30, .11 + bob), (0, .07 + bob), (-.30, .11 + bob)]), ink("#000", shader=lin(T(0, .5), T(0, .06), [mul(col, 1.35), col, dk], [0, .5, 1])))
    for u, v in ((-.2, .38), (0, .43), (.2, .38), (-.1, .32), (.12, .31)):
        c.drawCircle(*T(u, v + bob), .022 * s, ink(mul(col, 1.45), .8))
    c.drawPath(poly(cr([T(-.09, .20 + bob), T(0, .165 + bob), T(.09, .20 + bob)], 5), False), ink(mul(dk, .7), 1, .018 * s))


def bat(c, x, y, s, ph, rot=0., col="#3a3140", hang=0., t=0., eye=0.):
    """Летучая мышь: ph — взмах; hang=1 — висит вниз головой."""
    c.save()
    c.translate(x, y)
    c.rotate(rot + 180 * hang)
    T = lambda a, b: (a * s, -b * s)
    up = math.sin(6.283 * ph)
    if hang < .5:
        for d in (-1, 1):
            w = [(d * .10, .10), (d * .38, .30 + .25 * up), (d * .72, .18 + .50 * up), (d * 1.0, -.10 + .45 * up), (d * .78, -.06 + .28 * up), (d * .62, -.20 + .20 * up), (d * .44, -.08 + .12 * up), (d * .28, -.20 + .05 * up), (d * .08, -.12)]
            c.drawPath(poly([T(*z) for z in w]), ink("#000", shader=lin(T(0, .3), T(d, -.2), [mul(col, 1.25), mul(col, .7)])))
            for j in (2, 3, 5):
                c.drawLine(*T(d * .10, .08), *T(*w[j]), ink(mul(col, .55), .9, .02 * s))
    else:
        for d in (-1, 1):
            c.drawPath(blob([T(*z) for z in ((d * .02, .16), (d * .20, .18), (d * .22, -.05), (d * .10, -.30), (0, -.34), (d * -.03, 0))]), ink("#000", shader=lin(T(0, .2), T(0, -.3), [mul(col, 1.3), mul(col, .75)])))
        c.drawLine(*T(-.05, -.32), *T(-.05, -.42), ink(mul(col, .7), 1, .03 * s))
        c.drawLine(*T(.05, -.32), *T(.05, -.42), ink(mul(col, .7), 1, .03 * s))
    if hang < .5:
        c.drawPath(blob([T(*z) for z in ((-.13, .12), (0, .20), (.13, .12), (.10, -.14), (0, -.22), (-.10, -.14))]), ink(mul(col, 1.15)))
    c.drawCircle(*T(0, .24), .135 * s, ink(mul(col, 1.3)))
    for d in (-1, 1):
        c.drawPath(poly([T(d * .03, .33), T(d * .13, .50), T(d * .135, .28)]), ink(mul(col, 1.1)))
        if eye > .1:
            c.drawCircle(*T(d * .055, .255), .028 * s * eye, ink("#ffd35e"))
        else:
            c.drawPath(poly(cr([T(d * .03, .25), T(d * .055, .24), T(d * .08, .25)], 4), False), ink("#17101a", 1, .016 * s))
    c.restore()


def gull(c, x, y, s, ph, f=1, col="#f7fafc"):
    """Чайка в полёте."""
    up = math.sin(6.283 * ph)
    T = lambda a, b: (x + f * a * s, y - b * s)
    for d, k in ((1, .8), (-1, 1.)):
        c.drawPath(blob([T(*z) for z in ((.06, .03), (.02 - .10 * d, .22 + .22 * up), (-.10 - .22 * d, .40 * up + .16), (-.30 - .12 * d, .52 * up + .05), (-.14, .06 + .1 * up), (-.10, -.02))]), ink(mul(col, k)))
    c.drawPath(blob([T(*z) for z in ((-.36, .02), (-.10, .07), (.16, .09), (.27, .05), (.26, -.01), (.05, -.06), (-.18, -.04))]), ink("#000", shader=lin(T(0, .1), T(0, -.06), [col, "#b9c6d2"])))
    c.drawPath(poly([T(.265, .045), T(.36, .01), T(.262, .0)]), ink("#f0a63a"))
    c.drawCircle(*T(.215, .045), .014 * s, ink("#1b2228"))
    c.drawPath(poly([T(-.33, .03), T(-.46, .05), T(-.45, -.02), T(-.33, -.01)]), ink("#dfe7ee"))


def fish(c, x, y, s, f=1, t=0., col="#7fb0c0"):
    w = .05 * math.sin(t * 7)
    T = lambda a, b: (x + f * a * s, y - (b + w * max(0, -a) * 2) * s)
    c.drawPath(blob([T(*z) for z in ((-.30, .0), (-.46, .15), (-.43, 0), (-.46, -.15))]), ink(mul(col, .8)))
    c.drawPath(blob([T(*z) for z in ((-.34, 0), (-.10, .15), (.18, .13), (.36, .01), (.18, -.12), (-.10, -.13))]), ink("#000", shader=lin(T(0, .15), T(0, -.13), [mul(col, .75), col, "#e6f0ee"])))
    c.drawCircle(*T(.23, .035), .022 * s, ink("#141c22"))
    c.drawPath(poly(cr([T(.12, .10), T(.09, 0), T(.12, -.09)], 4), False), ink(mul(col, .6), .7, .014 * s))


def lizard(c, x, y, s, f=1, t=0., col="#dba566", sh="#99623a", spd=4.6, look=0.):
    """Ящерица на горячем песке: по очереди поднимает лапы; s — длина."""
    T = lambda a, b: (x + f * a * s, y - b * s)
    q = lambda P: blob([T(*z) for z in P])
    u = clamp(.5 + 1.5 * math.sin(t * spd))
    bob = .012 * math.sin(t * spd * 2)
    g = lambda a, b: ink("#000", shader=lin(T(*a), T(*b), [mul(col, 1.15), col, sh], [0, .5, 1]))

    def leg(px, lf, d, cl):
        fx = px + .055 * d
        kn = (px - .045 * d, .10 + .05 * lf + bob)
        c.drawPath(poly(cr([T(px, .125 + bob), T(*kn), T(fx, .012 + .10 * lf)], 6), False), ink(cl, 1, .034 * s))
        for i in (-1, 0, 1):
            c.drawLine(*T(fx, .012 + .10 * lf), *T(fx + .045 + .008 * i, .006 + .10 * lf + .022 * i), ink(cl, 1, .012 * s))
    leg(-.12, u, 1, sh)
    leg(.21, 1 - u, 1, sh)
    tl = cr([T(-.22, .135 + bob), T(-.42, .10), T(-.60, .05 + .03 * math.sin(t * 2.3)), T(-.86, .10 + .05 * math.sin(t * 2.3 + .8))], 10)
    for i in range(len(tl) - 1):
        c.drawLine(*map(float, tl[i]), *map(float, tl[i + 1]), ink(mix(col, sh, .3 + .4 * (i % 4 < 2)), 1, .085 * s * (1 - i / len(tl)) + .012 * s))
    c.drawPath(q([(-.27, .12 + bob), (-.14, .185 + bob), (.10, .195 + bob), (.27, .175 + bob), (.29, .11 + bob), (.10, .075 + bob), (-.16, .08 + bob)]), g((0, .2), (0, .07)))
    for i in range(6):
        c.drawOval(skia.Rect.MakeLTRB(*sum(([min(T(-.19 + i * .075, 0)[0], T(-.16 + i * .075, 0)[0])], [T(0, .182 + bob)[1]], [max(T(-.19 + i * .075, 0)[0], T(-.155 + i * .075, 0)[0]) + 2], [T(0, .135 + bob)[1]]), [])), ink(sh, .75))
    a = .10 + look
    R = lambda p, v: T(.27 + p * math.cos(a) - v * math.sin(a), .150 + bob + p * math.sin(a) + v * math.cos(a))
    h = lambda P: blob([R(*z) for z in P])
    c.drawPath(h([(-.05, .04), (.05, .072), (.14, .055), (.215, .012), (.20, -.018), (.08, -.042), (-.04, -.045)]), g((.3, .22), (.3, .10)))
    c.drawPath(poly(cr([R(.20, -.006), R(.13, -.012), R(.07, -.004)], 4), False), ink(mul(sh, .6), 1, .009 * s))
    c.drawCircle(*R(.085, .035), .021 * s, ink("#fff3c9"))
    c.drawCircle(*R(.09, .035), .012 * s, ink("#221510"))
    v = max(0, math.sin(t * 1.9 + 1)) ** 30
    if v > .05:
        p, w = R(.21, -.002), R(.21 + .09 * v, -.005)
        c.drawLine(*p, *w, ink("#d8506a", 1, .010 * s))
    leg(-.18, 1 - u, 1, col)
    leg(.15, u, 1, col)


def tumble(c, x, y, r, rot, t=0., pant=0., look=(0, 0), tilt=0.):
    """Жажда: перекати-поле с усталым лицом."""
    q = random.Random(7)
    c.save()
    c.translate(x, y)
    c.save()
    c.rotate(rot)
    c.drawCircle(0, 0, r * .86, ink("#7a4f2c", .55))
    for i in range(46):
        a, d = q.uniform(0, 6.28), q.uniform(.75, 1.05)
        P = [(math.cos(a) * r * d, math.sin(a) * r * d)]
        for _ in range(3):
            a += q.uniform(.5, 1.3) * q.choice((-1, 1))
            d = q.uniform(.45, 1.04)
            P.append((math.cos(a) * r * d, math.sin(a) * r * d))
        c.drawPath(poly(cr(P, 7), False), ink(q.choice(["#c98f52", "#a56a38", "#e0b070", "#7d4d28", "#b97c45"]), 1, r * q.uniform(.025, .055)))
    c.restore()
    c.rotate(tilt)
    e = r * .24
    for d in (-1, 1):
        X = d * r * .30
        c.drawOval(skia.Rect.MakeLTRB(X - e, -r * .16 - e, X + e, -r * .16 + e), ink("#fff8e6"))
        c.drawCircle(X + look[0] * e * .4, -r * .12 + look[1] * e * .4, e * .42, ink("#2a1a10"))
        c.drawPath(poly([(X - e * 1.1, -r * .16 - e * 1.1), (X + e * 1.1, -r * .16 - e * 1.1), (X + e * 1.08, -r * .16 - e * .16 * (1 - d * .5)), (X - e * 1.08, -r * .16 - e * .16 * (1 + d * .5))]), ink("#a56a38"))
    m = r * (.12 + .10 * pant * (.6 + .4 * math.sin(t * 13)))
    c.drawOval(skia.Rect.MakeLTRB(-r * .20, r * .24, r * .20, r * .24 + m * 2), ink("#4a1f18"))
    if pant > .2:
        c.drawPath(blob([(-r * .11, r * .24 + m * 1.2), (r * .11, r * .24 + m * 1.2), (r * .13, r * .24 + m * 3.0), (0, r * .24 + m * 3.6), (-r * .10, r * .24 + m * 3.0)]), ink("#e8808a"))
    c.restore()


def scarab(c, x, y, s, f=1, t=0., ang=0.):
    """Жук катит шарик (вид сверху)."""
    q = random.Random(3)
    bx = x + f * s * 1.25
    c.drawCircle(bx + s * .12, y + s * .16, s * .78, ink("#5a3418", .35, blur=s * .12))
    c.drawCircle(bx, y, s * .74, ink("#000", shader=lin((bx - s * .6, y - s * .6), (bx + s * .6, y + s * .7), ["#b98a58", "#8a5f38", "#54371e"])))
    for i in range(12):
        a, d = q.uniform(0, 6.28) + ang * (1 if i % 2 else .7), q.uniform(.1, .6) * s
        c.drawCircle(bx + math.cos(a) * d, y + math.sin(a) * d, s * .07, ink("#54371e", .6))
    for i in range(3):
        for d in (-1, 1):
            w = .16 * math.sin(t * 16 + i * 2 + d)
            c.drawLine(x + f * s * (.25 - i * .28), y + d * s * .24, x + f * s * (.40 - i * .30 + w), y + d * s * .58, ink("#20242e", 1, s * .08))
    c.drawOval(skia.Rect.MakeLTRB(x - s * .62, y - s * .36, x + s * .40, y + s * .36), ink("#000", shader=lin((x, y - s * .36), (x, y + s * .36), ["#5a7a8c", "#26323e", "#12181f"])))
    c.drawLine(x - s * .6, y, x + s * .25, y, ink("#12181f", 1, s * .04))
    c.drawCircle(x + f * s * .46, y, s * .22, ink("#1c242d"))
