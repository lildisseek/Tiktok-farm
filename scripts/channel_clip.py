"""Карточка «видео → деньги»: телефон с роликом, из которого летят монеты. Картинка и 3-секундная петля без звука.

Рисуется кодом: SVG (rsvg-convert) + слои текста из channel_card, видео собирает ffmpeg.
Всё движение периодическое, поэтому последний кадр переходит в первый без стыка. Телеграм сам зацикливает mp4 без звука.

texts — как у channel_card.card: (белая строка, жёлтая строка, плашка, жёлтым снизу, в рамке, крупно на билете); sym — знак на монетах.
"""
import io, math, os, random, subprocess, tempfile
from multiprocessing import Pool
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
import channel_card as cc

T, FPS = 3.0, 30
STILL = 28 / 30                      # момент для картинки: монеты в воздухе, все надписи на месте
S, TAU, BOX = cc.S, 2 * math.pi, 1254
C, B0, BT = (935, 350), .15, 1.5     # центр сцены; первый удар и период ударов
JIT = (.10, -.06, .04, .12, -.04, .08, -.08, .06, .0, .11, -.05, .03, .09, -.07)
HEART = "M0,26 C-46,-6 -34,-40 -12,-36 C-4,-35 0,-28 0,-24 C0,-28 4,-35 12,-36 C34,-40 46,-6 0,26Z"
BUBBLE = "M-34,-6 C-34,-42 34,-42 34,-6 C34,16 14,24 -6,24 L-26,38 L-22,18 C-30,12 -34,4 -34,-6Z"
ICON = 'stroke="#000" stroke-width="13" stroke-linejoin="round" paint-order="stroke"'
LIKES = (.30, 1.05, 1.80, 2.55)
TRI = [([(40, 340), (66, 318), (80, 366)], (-1, -.6)), ([(28, 372), (62, 390), (24, 398)], (-1, .3)),
       ([(612, 318), (632, 336), (594, 364)], (1, -.6)), ([(618, 370), (636, 380), (604, 398)], (1, .3))]


# ── Время
def sin(t, n=1, p=0.):
    return math.sin(TAU * (n * t / T + p))


def pulse(t, at=B0, per=BT):
    """Удар: короткий замах, быстрый рост, затухающее покачивание."""
    x = (t - at) % per
    if x < .1:
        return math.sin(math.pi / 2 * x / .1)
    if x > per - .14:
        return -.3 * math.sin(math.pi * (x - per + .14) / .14)
    return math.exp(-6 * (x - .1)) * math.cos(13 * (x - .1))


def blink(t, at, dur=.55):
    x = ((t - at) % T) / dur
    return math.sin(math.pi * x) ** 1.5 if 0 < x < 1 else 0


# ── Деньги
SIGN = {}


def sign(h, fill, stroke=0, sx=1.0, sym="₽"):
    if sym not in SIGN:
        f = TTFont(cc.HERE / f"{cc.sub_of(sym)}-900-normal.ttf"); gs = f.getGlyphSet(); g = f.getBestCmap()[ord(sym)]
        pen = SVGPathPen(gs); gs[g].draw(pen); SIGN[sym] = pen.getCommands(), gs[g].width, f["OS/2"].sCapHeight
    d, adv, cap = SIGN[sym]
    k = h / cap
    s = f'stroke="#000" stroke-width="{stroke / k:.0f}" stroke-linejoin="round" paint-order="stroke"' if stroke else ""
    return f'<g transform="scale({k * sx:.4f},{-k:.4f}) translate({-adv / 2:.0f},{-cap / 2:.0f})"><path d="{d}" fill="{fill}" {s}/></g>'


def coin(x, y, r, th, rot, sym, thick=0.):
    """Монета, повёрнутая вокруг своей оси на th; thick — минимальная толщина ребра (для неподвижных)."""
    c, s = math.cos(th), math.sin(th)
    rx, d, o = max(.6, r * abs(c)), r * (.30 * abs(s) + thick) / 2, max(3.5, r * .085)
    fx = d if thick or c * s > 0 else -d
    hull = f'M{d:.1f},{-r} L{-d:.1f},{-r} A{rx:.1f},{r} 0 0 0 {-d:.1f},{r} L{d:.1f},{r} A{rx:.1f},{r} 0 0 0 {d:.1f},{-r} Z'
    face = "" if abs(c) < .1 else (
        f'<g transform="translate({fx:.1f},0)"><ellipse rx="{rx:.1f}" ry="{r}" fill="#FFD91A" stroke="#000" stroke-width="{o * 1.2:.1f}"/>'
        f'<ellipse rx="{rx * .74:.1f}" ry="{r * .74:.1f}" fill="#FFB800" stroke="#B86100" stroke-width="{o * .7:.1f}"/>{sign(r * .86, "#fff", o * 1.7, abs(c), sym)}'
        f'<path d="M{-rx * .84:.1f},{-r * .22:.1f} A{rx * .87:.1f},{r * .87:.1f} 0 0 1 {-rx * .22:.1f},{-r * .84:.1f}" fill="none" stroke="#fff" stroke-width="{o * 1.25:.1f}" stroke-linecap="round"/></g>')
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f})"><path d="{hull}" fill="#fff" stroke="#fff" stroke-width="{o * 4.4:.1f}" stroke-linejoin="round"/>'
            f'<path d="{hull}" fill="#F08300" stroke="#000" stroke-width="{o * 2:.1f}" stroke-linejoin="round"/>{face}</g>')


def note(t, x, y, w, rot, wave, f, sym):
    """Купюра на ветру; f — сдвиг по времени, чтобы купюры качались вразнобой."""
    h, k, o = w * .54, w * .10 * wave * math.cos(TAU * (t / T + f * .5)), max(4, w * .028)

    def sheet(m=0):
        a, b = w / 2 - m, h / 2 - m
        return (f'M{-a:.1f},{-b:.1f} C{-a / 3:.1f},{-b - k:.1f} {a / 3:.1f},{-b + k:.1f} {a:.1f},{-b:.1f} L{a:.1f},{b:.1f} '
                f'C{a / 3:.1f},{b + k:.1f} {-a / 3:.1f},{b - k:.1f} {-a:.1f},{b:.1f} Z')
    dot = "".join(f'<circle cx="{q * w * .34:.1f}" r="{w * .035:.1f}" fill="#0B8F43"/>' for q in (-1, 1))
    return (f'<g transform="translate({x + 5 * sin(t, 1, f + .2):.2f},{y + 9 * sin(t, 1, f):.2f}) rotate({rot + 5 * sin(t, 1, f + .35):.2f})">'
            f'<path d="{sheet()}" fill="#fff" stroke="#fff" stroke-width="{o * 4.4:.1f}" stroke-linejoin="round"/>'
            f'<path d="{sheet()}" fill="#25D366" stroke="#000" stroke-width="{o * 2:.1f}" stroke-linejoin="round"/>'
            f'<path d="{sheet(w * .065)}" fill="none" stroke="#0B8F43" stroke-width="{o:.1f}" stroke-linejoin="round"/>'
            f'<circle r="{h * .30:.1f}" fill="#D6FFE4" stroke="#0B8F43" stroke-width="{o:.1f}"/>{sign(h * .36, "#067A38", sym=sym)}{dot}</g>')


def spark(x, y, r, k):
    if k < .03:
        return ""
    q = r * .13
    d = "".join(f"{'M' if i == 0 else 'Q'}{'' if i == 0 else f'{q * a:.1f},{q * b:.1f} '}{r * c:.1f},{r * e:.1f}" for i, (a, b, c, e) in
                enumerate(((0, 0, 0, -1), (1, -1, 1, 0), (1, 1, 0, 1), (-1, 1, -1, 0), (-1, -1, 0, -1)))) + "Z"
    return f'<g transform="translate({x},{y}) scale({k:.3f}) rotate({k * 45:.0f})"><path d="{d}" fill="#fff" stroke="#000" stroke-width="{max(5, r * .2):.1f}" stroke-linejoin="round" paint-order="stroke"/></g>'


# Фонтан: монеты вылетают из-под кнопки «play» и падают за кучу. Начало и конец полёта скрыты, поэтому стыка нет
def throws(g=1850):
    rnd, out = random.Random(11), []
    for b in (0, 1):
        for i, dt in enumerate((0, .04, .09, .13, .19, .24, .45, .62, .80, 1.0)):
            side = 1 if (i + b) % 2 else -1
            land = rnd.uniform(40, 225) if side > 0 else -rnd.uniform(40, 255)
            vy = -rnd.uniform(560, 860)
            life = (-vy + math.sqrt(vy * vy + 2 * g * 416)) / g
            out.append(dict(at=B0 + b * BT + dt, life=life, vx=land / life, vy=vy, g=g, r=rnd.choice((32, 36, 40, 44)),
                            th=rnd.uniform(0, 3), w=rnd.uniform(6, 11) * side, rot=rnd.uniform(-30, 30), wr=rnd.uniform(40, 110) * side))
    return sorted(out, key=lambda c: c["r"])


THROWS = throws()


def fountain(t, sym):
    for c in THROWS:
        x = (t - c["at"]) % T
        if x < c["life"]:
            k = min(1, .2 + .8 * math.sin(min(1, x / .2) * math.pi / 2))
            yield coin(948 + c["vx"] * x, 340 + c["vy"] * x + c["g"] * x * x / 2, c["r"] * k, c["th"] + c["w"] * x, c["rot"] + c["wr"] * x, sym)


# ── Телефон: корпус с экраном и то, что поверх монет (кнопка, лайки, комментарии)
def phone(t, w=330, h=640):
    a, b, p = w / 2, h / 2, pulse(t)
    tf = f'translate(945,{372 + 7 * sin(t):.2f}) rotate({9 + 1.5 * sin(t, 1, .13):.2f}) scale({1 + .016 * p:.4f})'
    sun = "".join(f'<path d="M0,-20 L{900 * math.cos(q):.1f},{-20 + 900 * math.sin(q):.1f} L{900 * math.cos(q + .16):.1f},{-20 + 900 * math.sin(q + .16):.1f}Z" fill="#46E6FF"/>'
                  for q in [math.radians(i * 20 - 40 * t / T) for i in range(18)])
    body = f'''<g transform="{tf}"><rect x="{-a}" y="{-b}" width="{w}" height="{h}" rx="58" fill="#fff" stroke="#fff" stroke-width="46"/>
<rect x="{-a}" y="{-b}" width="{w}" height="{h}" rx="58" fill="#1B1033" stroke="#000" stroke-width="22"/>
<rect x="{-a + 4}" y="{-b + 4}" width="{w - 8}" height="{h - 8}" rx="54" fill="none" stroke="#5B4A8F" stroke-width="6"/><rect x="{a + 6}" y="-150" width="12" height="90" rx="6"/>
<clipPath id="scr"><rect x="{-a + 20}" y="{-b + 20}" width="{w - 40}" height="{h - 40}" rx="40"/></clipPath>
<g clip-path="url(#scr)"><rect x="{-a}" y="{-b}" width="{w}" height="{h}" fill="#0FB4F2"/>{sun}<rect x="{-a}" y="{b - 230}" width="{w}" height="230" fill="url(#shade)"/></g>
<rect x="{-a + 20}" y="{-b + 20}" width="{w - 40}" height="{h - 40}" rx="40" fill="none" stroke="#000" stroke-width="7"/><rect x="-46" y="{-b + 34}" width="92" height="24" rx="12"/></g>'''
    dots = "".join(f'<circle cx="{x}" cy="{-6 - 7 * max(0, math.sin(TAU * (3 * t / T - i * .16))):.1f}" r="4.8"/>' for i, x in enumerate((-14, 1, 16)))
    likes = ""
    for i, q in enumerate(LIKES):  # лайки всплывают от сердечка вдоль края экрана
        x = ((t - q) % T) / 1.3
        if x < 1:
            k = min(1, x / .15) * (1 if x < .7 else 1 - (x - .7) / .3)
            likes += (f'<g transform="translate({a - 56 + (12 + 5 * i) * math.sin(TAU * (x * 1.1 + i * .25)):.1f},{66 - 300 * (1 - (1 - x) ** 1.6):.1f}) '
                      f'rotate({14 * math.sin(TAU * x + i):.1f}) scale({(.5 + .08 * (i % 2)) * k:.3f})"><path d="{HEART}" fill="#FF2F6E" {ICON}/></g>')
    pop = min(1, sum(math.exp(-((t - q + T / 2) % T - T / 2) ** 2 / .006) for q in LIKES))
    top = f'''<g transform="{tf}"><g transform="translate(-6,-32) scale({1 + .11 * p:.4f})"><path d="M-62,-92 L98,0 L-62,92Z" stroke="#000" stroke-width="58" stroke-linejoin="round" transform="translate(5,9)"/>
<path d="M-62,-92 L98,0 L-62,92Z" fill="#fff" stroke="#fff" stroke-width="28" stroke-linejoin="round"/></g>
<g transform="translate({a - 56},138) scale(.88)"><path d="{BUBBLE}" fill="#fff" {ICON}/>{dots}</g>{likes}
<g transform="translate({a - 56},66) scale({.88 * (1 + .28 * pop):.3f})"><path d="{HEART}" fill="#FF2F6E" {ICON}/></g></g>'''
    return body, top


def star(r1, r2, n, rot):
    p = []
    for i in range(2 * n):
        a, r = math.radians(rot) + math.pi * i / n, r2 if i % 2 else r1 * (1 + JIT[i // 2 % len(JIT)])
        p.append(f"{r * math.cos(a):.1f},{r * math.sin(a):.1f}")
    return " ".join(p)


def back(t, sym):
    """Фон, взрыв, телефон, деньги в воздухе и задний ряд кучи."""
    p, x, y = pulse(t), *C
    sun = "".join(f'<path d="M{x},{y} L{x + 2200 * math.cos(q):.1f},{y + 2200 * math.sin(q):.1f} L{x + 2200 * math.cos(q + .15):.1f},{y + 2200 * math.sin(q + .15):.1f}Z" fill="#9E5CFF"/>'
                  for q in [.1 + math.radians(i * 15 - 30 * t / T) for i in range(24)])
    st, st2 = star(390, 285, 16, 5), star(318, 232, 16, 5)
    boom = (f'<g transform="translate({x},{y}) rotate({3 * sin(t):.2f}) scale({1 + .05 * p + .012 * sin(t, 2):.4f})"><polygon points="{st}" fill="#5B12CF" transform="translate(8,12)"/>'
            f'<polygon points="{st}" fill="#F01F86"/><polygon points="{st}" fill="url(#pd)" opacity=".6"/><polygon points="{st2}" fill="#FF66B3" transform="scale({1 + .04 * p:.4f})"/></g>')
    spin = TAU * t / T
    body, top = phone(t)
    return "".join([
        '<rect width="1254" height="1254" fill="#8030F6"/>', sun, '<rect width="1254" height="1254" fill="url(#dots)" mask="url(#m)"/><rect width="1254" height="1254" fill="url(#glow)"/>', boom,
        note(t, 752, 92, 168, -28, 1, .1, sym), note(t, 1158, 116, 176, 26, -1, .55, sym),
        coin(1206, 262 + 8 * sin(t, 1, .3), 42, 2 * spin + .9, 18, sym), coin(708, 246 + 8 * sin(t, 1, .8), 40, -2 * spin - 1, -24, sym), body,
        coin(1166, 404 + 9 * sin(t, 1, .6), 54, spin + .6, 22, sym), coin(742, 424 + 9 * sin(t, 1, .05), 56, -spin - .55, -18, sym), *fountain(t, sym), top,
        note(t, 1160, 566, 184, -20, 1, .3, sym), note(t, 748, 574, 170, 16, -1, .75, sym),
        *(pile(t, sym, ((838, 604, 46, .7, -26, 1), (1062, 596, 44, .62, 30, 2), (950, 632, 58, .94, 6, 0)))),
        spark(1090, 40, 24, blink(t, .5)), spark(668, 350, 20, blink(t, 2.1))])


def pile(t, sym, coins):
    """Куча подпрыгивает, когда на неё падают монеты."""
    for x, y, r, sq, rot, i in coins:
        yield coin(x, y - 6 * max(0, pulse(t, B0 + 1.12 + .035 * i)), r, math.acos(sq), rot, sym, .10)


def front(t, sym):
    """Передний ряд кучи — поверх билета."""
    return "".join([*pile(t, sym, ((1010, 676, 46, .72, 24, 3), (764, 676, 50, .8, -22, 4), (868, 684, 44, .9, 12, 0), (1104, 660, 60, .86, -12, 2), (1178, 706, 66, .95, 16, 5))),
                    spark(1206, 672, 22, blink(t, 1.55)), spark(786, 650, 16, blink(t, 2.6)), spark(508, 78, 30, blink(t, .12))])


def raster(body, size):
    x, y = C
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 1254 1254"><defs>
<pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="2.6" fill="#7024E2"/><circle cx="12" cy="12" r="2.6" fill="#7024E2"/></pattern>
<pattern id="pd" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="4.5" cy="4.5" r="3.6" fill="#D4146E"/><circle cx="13.5" cy="13.5" r="3.6" fill="#D4146E"/></pattern>
<radialGradient id="glow" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="760"><stop offset="0" stop-color="#D9A6FF" stop-opacity=".95"/><stop offset="1" stop-color="#8030F6" stop-opacity="0"/></radialGradient>
<radialGradient id="mask" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="1150"><stop offset=".35" stop-color="#000"/><stop offset="1" stop-color="#fff"/></radialGradient>
<mask id="m"><rect width="1254" height="1254" fill="url(#mask)"/></mask>
<linearGradient id="shade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#062A6B" stop-opacity="0"/><stop offset="1" stop-color="#062A6B" stop-opacity=".75"/></linearGradient>
</defs>{body}</svg>'''
    return Image.open(io.BytesIO(subprocess.run(["rsvg-convert"], input=svg.encode(), capture_output=True, check=True).stdout)).convert("RGBA")


# ── Надписи: рисуются один раз в тройном размере, в кадре только сдвигаются и чуть растягиваются
class Card:
    def __init__(self, texts, sym="₽", size=1080):
        l1, l2, name, mult, stake, win = (cc.clean(x) if x else None for x in texts)
        self.sym, self.size, self.k = sym, size, size / BOX

        def centered(d, t, st, z, cx, cy, up, *style):
            cc.line(d, cx * S - cc.width(t, st, z) / 2, cy * S + z * up, t, st, z, *style)

        def paper(d):
            d.rounded_rectangle((0, 0, 1190 * S, 520 * S), 76 * S, fill="black"); d.rounded_rectangle((12 * S, 12 * S, 1178 * S, 508 * S), 64 * S, fill="#FDF8EF")
            for r, dy, fill in ((46, 46, "black"), (34, 34, (0, 0, 0, 0))):
                for cx in (0, 1190):
                    d.ellipse(((cx - r) * S, (260 - dy) * S, (cx + r) * S, (260 + dy) * S), fill=fill)
            d.line((90 * S, 268 * S, 1100 * S, 268 * S), fill="black", width=6 * S)
            d.rounded_rectangle((668 * S, 334 * S, 1110 * S, 446 * S), 56 * S, outline="black", width=6 * S)
            centered(d, stake, "normal", cc.fits(stake, "normal", 76 * S, 390 * S), 889, 390, .345, "black")
        self.paper = cc.big(1190, 520, paper)
        self.win = cc.big(1190, 260, lambda d: centered(d, win, "normal", cc.fits(win, "normal", (205 if set("ЙЁ$") & set(win) else 250) * S, 930 * S), 595, 130, .345, "black"))  # шире и выше нельзя: там куча монет
        self.mult = cc.big(1190, 520, lambda d: centered(d, mult, "italic", cc.fits(mult, "italic", 190 * S, 470 * S), 330, 388, .33, "#FFE500", 10 * S, "black", 8 * S))
        self.title, self.chip = cc.title(l1, l2), cc.chip(name) if name else None
        self.logo = Image.open(cc.HERE / "logo.png").convert("RGBA")

    def put(self, im, layer, cx, cy, k=1.0, src=S, rot=0.0):
        """Слой с центром в (cx, cy). Сдвиг на доли пикселя, чтобы покачивание не дёргалось."""
        if rot:
            layer = layer.rotate(rot, resample=Image.BICUBIC)
        f = k * self.k / src
        x, y = cx * self.k - layer.width * f / 2, cy * self.k - layer.height * f / 2
        X, Y = math.floor(x), math.floor(y); size = math.ceil(layer.width * f) + 2, math.ceil(layer.height * f) + 2
        layer, n = layer.convert("RGBa"), 1
        if f < .6:
            layer, n = layer.reduce(2), 2
        layer = layer.transform(size, Image.AFFINE, (1 / f / n, 0, (X - x) / f / n, 0, 1 / f / n, (Y - y) / f / n), Image.BICUBIC).convert("RGBA")
        im.paste(layer, (X, Y), layer)

    def shine(self, x):
        """Золотой блик проходит по сумме."""
        l = self.win; band = Image.new("L", l.size, 0); d = ImageDraw.Draw(band); h = l.height
        for off, w in ((0, 330), (445, 92)):
            d.polygon([(x + off + h * .45, 0), (x + off + w + h * .45, 0), (x + off + w, h), (x + off, h)], fill=255)
        o = l.copy(); o.paste("#FFC400", (0, 0), ImageChops.multiply(band, l.getchannel("A"))); return o

    def frame(self, t):
        im = raster(back(t, self.sym), self.size).convert("RGB")
        self.put(im, self.paper, 627, 950)
        x = (t - 1.55) / .62
        win = self.shine(-700 + (self.win.width + 700) * x * x * (3 - 2 * x)) if 0 <= x <= 1 else self.win
        self.put(im, win, 627, 820, 1 + .035 * pulse(t, B0 + 1.15))
        v = pulse(t, B0 + 1.30)
        self.put(im, self.mult, 627, 950, 1 + .02 * v)

        def rays(d):
            for q, (dx, dy) in TRI:
                q = [((a + 60 + dx * 9 * max(0, v)) * S, (b + dy * 9 * max(0, v)) * S) for a, b in q]
                d.polygon(q, fill="#19E9F5"); d.line(q + q[:2], fill="black", width=4 * S, joint="curve")
        self.put(im, cc.big(800, 520, rays), 372, 950)
        lg = self.logo; self.put(im, lg, 44 + lg.width / 2, 44 + lg.height / 2, src=1)
        self.put(im, self.title, 24 + self.title.width / S / 2, 158 + self.title.height / S / 2, 1 + .018 * pulse(t, B0 + .05), rot=.5 * sin(t, 1, .1))
        if self.chip:
            self.put(im, self.chip, 60 + self.chip.width / S / 2, 510 + self.chip.height / S / 2)
        over = raster(front(t, self.sym), self.size); im.paste(over, (0, 0), over)
        return im


CARD = None


def _init(*a):
    global CARD
    CARD = Card(*a)


def _save(job):
    i, folder = job
    CARD.frame(i / FPS).save(Path(folder) / f"{i:03d}.jpg", quality=97, subsampling=0)


def still(texts, sym="₽"):
    b = io.BytesIO(); Card(texts, sym, BOX).frame(STILL).save(b, "PNG"); return b.getvalue()


def clip(texts, sym="₽", size=1080):
    """mp4 без звука, 3 секунды, замкнутая петля."""
    with tempfile.TemporaryDirectory() as t:
        with Pool(os.cpu_count() or 2, _init, (texts, sym, size)) as p:
            for _ in p.imap_unordered(_save, [(i, t) for i in range(round(T * FPS))], chunksize=3):
                pass
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", f"{t}/%03d.jpg", "-an",
                        "-vf", "scale=in_range=pc:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p",
                        "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-profile:v", "high", "-colorspace", "bt709", "-color_primaries", "bt709",
                        "-color_trc", "bt709", "-color_range", "tv", "-movflags", "+faststart", f"{t}/out.mp4"], check=True)
        return Path(f"{t}/out.mp4").read_bytes()


def hero(sym="₽"):
    """Сцена без надписей — картинка в рамке для сторис."""
    im = raster(back(STILL, sym) + front(STILL, sym), BOX)
    return im.crop((632, 76, 1254, 698)).convert("RGB")
