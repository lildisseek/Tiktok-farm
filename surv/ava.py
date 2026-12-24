"""Аватар канала «Дожить до утра»: герой в красной шапке, сова на плече, луна. python3 ava.py [вариант]"""
import math
import sys
import cv2
import numpy as np
import skia
from kit import *
from eng import *
import eng
import hero
import lib
import world
import props

N = 1080
Y0 = (H - N) // 2                                   # квадрат из середины кадра 1080×1920


def scene(v):
    eng.DRY = False
    S = Stage()
    S.begin(1.1, None, "#0a1c33")
    t = 1.1
    c = S.c
    # небо
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=lin((0, Y0), (0, Y0 + N), ["#061129", "#0c2750", "#17507c", "#2b7f95"], [0, .42, .78, 1])))
    r = np.random.default_rng(11)
    st = np.stack([r.uniform(0, W, 60), r.uniform(Y0, Y0 + N * .6, 60), r.uniform(2.2, 5.6, 60), r.uniform(.9, 1, 60), r.uniform(.92, 1, 60), np.ones(60), r.uniform(.4, .95, 60)], 1)
    S.dots(st, add=True)
    mx, my, mr = 742, Y0 + 330, 262
    S.glow(mx, my, mr * 3.0, "#9cc8ff", .34, 1.8)
    S.glow(mx, my, mr * 1.7, "#cfe4ff", .30, 1.6)

    def moon_(c):
        c.drawCircle(mx, my, mr, ink("#000", shader=lin((mx - mr, my - mr), (mx + mr, my + mr), ["#fdfcf1", "#e6eef6", "#b3c8df"], [0, .5, 1])))
        for a_, d_, q in ((.9, .62, .15), (-.35, .58, .20), (-1.25, .66, .11), (.25, .86, .07), (-.8, .25, .08)):
            x_, y_ = mx + math.cos(a_) * d_ * mr, my + math.sin(a_) * d_ * mr
            c.drawCircle(x_, y_, q * mr, ink("#a9bfd8", .75))
            c.drawCircle(x_ + q * mr * .10, y_ + q * mr * .12, q * mr * .86, ink("#c3d4e6", .9))
    S.vec(moon_)
    for sd, n, gy, h, cols, bl in ((3, 9, Y0 + 1000, (330, 520), ("#174a68", "#1f5a79"), 2.), (8, 7, Y0 + 1130, (400, 620), ("#0a2a42", "#103a58"), .6)):
        S.put(bake(lambda c: world.firs(c, sd, n, gy, h, cols), blur=bl), 1.)
    k = 1500
    gx, gy = 424, Y0 + 588 + 1.243 * k
    warm = (1, .66, .30)
    L = Light(((1.0, .97, .98), (.74, .72, .86)), sun=(.6, -.75, (.86, .93, 1), .20), lamps=[(60, Y0 + 1080, 900, warm, .55)], rim=[(10, -8, (.80, .92, 1), .95, 6)])
    S.glow(60, Y0 + 1100, 760, "#ff8f33", .46, 1.6)
    # ветка и сова
    ox, oy, os_ = 868, Y0 + 838, 418

    def owl_(c):                                    # ниже ветки хвост не виден
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(0, 0, W, oy + 46))
        hero.owl(c, ox, oy, os_, look=(-.8, .05), lid=.24, f=1, turn=-.30, tilt=-6, legs=False)
        c.restore()
    S.dyn(owl_, L, (ox - os_ * .6, oy - os_ * 1.2, ox + os_ * .6, oy + os_ * .15))
    S.dyn(lambda c: limb(c, [(1200, oy + 74), (1010, oy + 34), (860, oy + 26), (700, oy + 58), (610, oy + 44)], [46, 38, 31, 21, 9], seed=5), L, (560, oy - 90, 1240, oy + 190))

    def toes(c):                                    # хвост остаётся за веткой, пальцы — поверх неё
        for d in (-.1, .1):
            for q in (-.036, 0, .036):
                c.drawLine(ox + (d + q * .35) * os_, oy - 8, ox + (d + q) * os_, oy + 20, ink("#e0953a", 1, os_ * .030))
    S.dyn(toes, L, (ox - 100, oy - 40, ox + 100, oy + 50))
    p0 = hero.pose("smile", x=gx, y=gy, f=1, smile=.9, brow=.35, tilt=-4., lx=.6, ly=.05, eye=1.05, hl=(-.10, .66), hr=(-.10, .62), pack=False)
    lib.man(S, t, lambda q: p0, k, L, sh=0, wind=.0, pad=(1.2, 1.9, 1.2, .1))
    S.glow(40, Y0 + 1120, 520, "#ffb45a", .30, 1.6)
    im = grade(S, vig=.10, sat=1.12, con=1.05, bloom=.26, bth=.78)
    return im[Y0:Y0 + N, :, :3].copy()


im = scene(sys.argv[1] if len(sys.argv) > 1 else "a")
cv2.imwrite("ava/ava.png", im[..., ::-1])
# как видно в приложении: круг и мелкий размер
m = np.zeros((N, N), np.float32)
cv2.circle(m, (N // 2, N // 2), N // 2, 1., -1, cv2.LINE_AA)
circ = (im * m[..., None] + 255 * (1 - m[..., None])).astype(np.uint8)
sh = np.full((N, N + 420, 3), 255, np.uint8)
sh[:, :N] = circ
y = 60
for s in (300, 150, 84, 48):
    q = cv2.resize(circ, (s, s), interpolation=cv2.INTER_AREA)
    sh[y:y + s, N + 60:N + 60 + s] = q
    y += s + 50
cv2.imwrite("ava/view.jpg", cv2.resize(sh, None, fx=.62, fy=.62, interpolation=cv2.INTER_AREA)[..., ::-1])
