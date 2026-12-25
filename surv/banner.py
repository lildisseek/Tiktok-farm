"""Фон профиля «Дожить до утра», 1920×1080: слева ночь, справа рассвет. Главное лежит в средней полосе, её показывает TikTok."""
import math
import cv2
import numpy as np
import skia
import kit
kit.W, kit.H = 1920, 1080
from kit import *
from eng import *
import eng
import cave
import hero
import lib
import world

eng.DRY = False
S = Stage()
S.begin(1.1, None, "#0a1c33")
c, t = S.c, 1.1
R = skia.Rect
SX, SY = 1560, 700                                   # где встаёт солнце
c.drawRect(R.MakeWH(W, H), skia.Paint(Shader=lin((0, 0), (W, 0), ["#050d24", "#0b2148", "#2b3a6e", "#a8566a", "#f0935a"], [0, .30, .56, .82, 1])))
c.drawRect(R.MakeWH(W, H), skia.Paint(Shader=lin((0, 0), (0, H), ["#040a22", "#040a22"], [0, .62], [.74, 0])))
S.glow(SX, SY, 1000, "#ff9a4a", .42, 1.8)
S.glow(SX, SY, 430, "#ffd98a", .50, 1.7)
r = np.random.default_rng(7)
n = 150
x = r.uniform(0, 1250, n)
S.dots(np.stack([x, r.uniform(0, 640, n), r.uniform(1.4, 4.2, n), np.full(n, .95), np.full(n, .97), np.ones(n), r.uniform(.35, .95, n) * np.clip(1.15 - x / 1250, .05, 1)], 1), add=True)


def ridge(base, amp, sd, col0, col1):
    q = np.random.default_rng(sd).uniform(0, 6.28, 4)
    p = skia.Path()
    p.moveTo(-10, H + 10)
    for x in range(-10, W + 20, 10):
        p.lineTo(x, base - amp * (.55 * math.sin(x / 310 + q[0]) + .3 * math.sin(x / 140 + q[1]) + .12 * math.sin(x / 52 + q[2])))
    p.lineTo(W + 10, H + 10)
    c.drawPath(p, ink("#000", shader=lin((0, 0), (W, 0), [col0, col1])))


ridge(700, 60, 3, "#12305a", "#b5626a")
ridge(752, 46, 8, "#0d2647", "#7f4560")
for sd, m, gy, h, cols, bl in ((3, 30, 850, (110, 190), ("#0b2742", "#103252"), 1.2), (8, 24, 960, (150, 270), ("#071b30", "#0a2440"), .5)):
    S.put(bake(lambda c: world.firs(c, sd, m, gy, h, cols), blur=bl), 1.)
c.drawRect(R.MakeLTRB(0, 775, W, H), skia.Paint(Shader=lin((0, 775), (0, 900), ["#0c2236", "#06121f"])))

# костёр, герой и сова под названием
FX, FY, k = 960, 792, 205
L = Light(((.80, .82, 1.0), (.58, .58, .78)), lamps=[(FX, FY - 60, 520, (1, .62, .28), .95)], rim=[(6, -5, (1, .75, .45), .7, 4)])
S.dyn(lambda c: limb(c, [(690, FY - 6), (890, FY - 2)], [23, 21], seed=4), L, (640, FY - 50, 930, FY + 50))
S.dyn(lambda c: limb(c, [(1030, FY - 2), (1215, FY - 6)], [21, 23], seed=6), L, (990, FY - 50, 1260, FY + 50))
p0 = hero.pose("smile", x=775, y=FY - 34, f=1, hip=(0, .10), chest=(.02, .54), head=(.05, .78), fl=(.40, -.14), fr=(.50, -.10), hr=(.52, .40), hl=(.50, .34), tilt=-2, lx=.8, brow=.5, pack=False)
lib.man(S, t, lambda q: p0, k, L, sh=0)
S.dyn(lambda c: hero.owl(c, 1130, FY - 24, 108, look=(-.8, .1), lid=.25, f=-1, turn=-.3, legs=True), L, (1050, FY - 170, 1210, FY + 20))
cave.fire(S, t, FX, FY, 78, 1., seed=2)

im = grade(S, vig=.14, sat=1.10, con=1.05, bloom=.30, bth=.74).copy()

# название: первая «О» — луна, вторая — восходящее солнце
su = skia.Surface(im, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)
c = su.getCanvas()
s, z, gap, by = "ДОЖИТЬ ДО УТРА", 140, 4, 492
f = font("Rubik", z, 900)
adv = [f.measureText(q) if q != " " else z * .30 for q in s]
tot = sum(adv) + gap * (len(s) - 1)
x0 = (W - tot) / 2
G = lin((x0, 0), (x0 + tot, 0), ["#dcecff", "#fdf6e4", "#ffd98c", "#ffb45c"], [0, .45, .72, 1])
cap = z * .70
for pas in (0, 1):
    x, oo = x0, 0
    for q, a in zip(s, adv):
        if q == "О":
            oo += 1
            cx, cy, rr = x + a / 2, by - cap / 2, cap * .53
            if pas == 0:
                c.drawCircle(cx, cy + 8, rr, ink("#020814", .75, blur=16))
                c.drawCircle(cx, cy, rr * 1.25, ink("#cfe4ff" if oo == 1 else "#ffb347", .55, blur=26))
            elif oo == 1:
                c.drawCircle(cx, cy, rr, ink("#000", shader=lin((cx - rr, cy - rr), (cx + rr, cy + rr), ["#ffffff", "#c3d6ea"])))
                for dx, dy, w in ((.34, -.22, .23), (-.38, .10, .17), (.16, .46, .14), (-.12, -.48, .10)):
                    c.drawCircle(cx + dx * rr, cy + dy * rr, w * rr, ink("#9db6d2", .85))
            else:
                c.drawCircle(cx, cy, rr, ink("#000", shader=lin((cx, cy - rr), (cx, cy + rr), ["#fff0b0", "#ff9a3c"])))
        elif q != " ":
            if pas == 0:
                c.drawString(q, x, by + 8, f, ink("#020814", .75, blur=16))
            else:
                c.drawString(q, x, by, f, ink("#000", shader=G))
        x += a + gap
su.flushAndSubmit() if hasattr(su, "flushAndSubmit") else None
print("название", round(x0), round(x0 + tot), "по высоте", round(by - cap), by)
o = im[..., 2::-1]
cv2.imwrite("ava/fon.png", o)
cv2.imwrite("ava/fon_view.jpg", np.vstack([cv2.resize(o, (1280, 720), interpolation=cv2.INTER_AREA), np.full((12, 1280, 3), 255, np.uint8), cv2.resize(o[197:883], (1280, 457), interpolation=cv2.INTER_AREA)]))
