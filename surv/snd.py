"""Звук серии: записи природы, стуки и скрипы из кода, колыбельная из сэмплов, сведение под голос."""
import functools
import glob
import json
import math
import os
import random
import subprocess
import urllib.request

import numpy as np
import scipy.signal as sg

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
tau = 2 * math.pi
db = lambda x: 10 ** (x / 20)


def read(p, af=None):
    c = ["ffmpeg", "-v", "error", "-i", p] + (["-af", af] if af else []) + ["-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def U(d):
    return np.arange(int(d * SR)) / SR


def fil(x, kind, f, o=2):
    s = sg.butter(o, f / (SR / 2) if kind != "band" else np.array(f, float) / (SR / 2), {"lp": "low", "hp": "high", "band": "band"}[kind], output="sos")
    return sg.sosfilt(s, x, axis=0)


def nz(d, lo, hi, r):
    x = r.standard_normal(int(d * SR) + 400)
    x = fil(fil(x, "hp", lo), "lp", min(hi, SR * .47))[400:]
    return x / (np.std(x) + 1e-9) * .3


def env(d, a=.002, k=None, rel=.01):
    u = U(d)
    e = np.minimum(1, u / max(1e-4, a)) * np.minimum(1, (d - u) / rel)
    return e * (np.exp(-k * u) if k else 1)


def modes(d, L):
    u = U(d)
    return sum(a * np.sin(tau * f * u + i) * np.exp(-u / q) for i, (f, a, q) in enumerate(L))


_ir = {}


def room(x, d=.5, wet=.2, lp=6000, pre=.008, seed=1):
    """Комната: свёртка с затухающим шумом, стерео."""
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    k = (d, lp, seed)
    if k not in _ir:
        r = np.random.default_rng(seed)
        n = int(d * SR)
        h = r.standard_normal((n, 2)) * np.exp(-np.arange(n) / SR / d * 6.9)[:, None]
        h = fil(fil(h, "lp", lp), "hp", 160)
        _ir[k] = np.concatenate([np.zeros((int(pre * SR), 2)), h]) / np.sqrt((h ** 2).sum(0).mean())
    h = _ir[k]
    y = np.zeros((len(x) + len(h), 2))
    y[:len(x)] = x
    w = np.stack([sg.fftconvolve(x[:, c], h[:, c]) for c in (0, 1)], 1)
    y[:len(w)] += wet * w
    return y


# ---------- разовые звуки ----------
def wood(f, q, br, r, click=.5):
    d = q * 7 + .05
    L = [(f * m * r.uniform(.985, 1.015), a, q * z) for m, a, z in ((1, 1, 1), (2.61, .5 * br, .55), (4.35, .32 * br, .36), (6.9, .2 * br, .25), (9.7, .1 * br, .2))]
    x = modes(d, L)
    n = nz(d, 900, 7000, r) * np.exp(-U(d) * 330) * click * 2.4
    return (x + n) * env(d, .0006)


def g_wood_clack(r):
    a = wood(r.uniform(330, 400), .035, 1, r)
    b = wood(r.uniform(520, 600), .026, 1, r, .3) * .6
    y = np.zeros(max(len(a), len(b) + 900))
    y[:len(a)] += a
    y[620:620 + len(b)] += b
    y += np.pad(wood(130, .05, .3, r, .1) * .8, (0, 99999))[:len(y)]
    return room(y, .35, .16)


def g_wood_thud(r):
    d = .7
    x = modes(d, [(74, 1.2, .13), (112, .9, .10), (205, .6, .07), (390, .35, .04), (720, .2, .025)]) + nz(d, 200, 3500, r) * np.exp(-U(d) * 42) * .9
    return room(x * env(d, .0008), .6, .22)


def g_wood_tick(r):
    return room(wood(r.uniform(820, 960), .014, .8, r, .4), .2, .12)


def g_hammer(r):
    d = .4
    x = modes(d, [(r.uniform(1750, 1900), .5, .016), (3150, .4, .012), (4900, .22, .008), (235, 1, .042), (410, .6, .03), (118, .7, .05)]) + nz(d, 1500, 9000, r) * np.exp(-U(d) * 420) * 2.4
    return room(x * env(d, .0004), .45, .18)


def slip(d, r, rate, res, jit=.25, amp=None):
    """Скрип: рывки трения возбуждают резонансы."""
    n = int(d * SR)
    x = np.zeros(n + SR)
    t = .01
    while t < d - .02:
        u = t / d
        a = (amp(u) if amp else math.sin(math.pi * u) ** .7) * r.uniform(.5, 1)
        i = int(t * SR)
        x[i:i + 60] += a * r.standard_normal(60) * np.hanning(60)
        t += r.uniform(1 - jit, 1 + jit) / (rate(u) if callable(rate) else rate)
    y = 0
    for f, q, g in res:
        b, a = sg.iirpeak(f / (SR / 2), q)
        y = y + g * sg.lfilter(b, a, x)
    return y[:n + 4000]


def g_rope_creak(r):
    return room(slip(.55, r, lambda u: 26 + 40 * u, [(480, 9, 1), (870, 11, .9), (1500, 13, .6), (2600, 14, .3)]), .3, .12)


def g_tree_creak(r):
    return room(slip(1.15, r, lambda u: 15 + 26 * math.sin(math.pi * u), [(170, 9, 1), (310, 12, 1), (560, 13, .7), (980, 15, .4)], .35), .9, .25)


def g_lamp_creak(r):
    return room(slip(.5, r, 60, [(1350, 40, 1), (2050, 45, .7), (3300, 40, .3)], .1), .4, .2)


def g_door_creak(r):
    return room(slip(1.0, r, lambda u: 34 + 50 * u, [(420, 16, 1), (760, 20, 1), (1240, 22, .7), (2100, 20, .3)], .15), .6, .2)


def sweep(d, f0, f1, r, bw=.7, e=None):
    """Шум, у которого полоса едет от f0 к f1."""
    n = 1024
    x = r.standard_normal(int(d * SR) + 2 * n)
    f, t, Z = sg.stft(x, SR, nperseg=n, noverlap=n * 3 // 4)
    u = np.clip(t / d, 0, 1)
    c = f0 * (f1 / f0) ** u
    G = np.exp(-(np.log2(np.maximum(f, 20)[:, None] / c[None]) / bw) ** 2)
    _, y = sg.istft(Z * G, SR, nperseg=n, noverlap=n * 3 // 4)
    y = y[:int(d * SR)]
    v = np.arange(len(y)) / len(y)
    y = y * (e(v) if e else np.sin(np.pi * v) ** 1.5)
    return y / (np.abs(y).max() + 1e-9)


def g_whoosh_s(r):
    return room(sweep(.34, 700, 2600, r), .3, .15)


def g_whoosh_l(r):
    return room(sweep(.95, 260, 1500, r, .9), .8, .25)


def g_whoosh_leaf(r):
    x = sweep(.95, 1400, 3400, r, 1.0) * .7
    u = U(.95)[:len(x)]
    c = np.zeros(len(x))
    for t in r.uniform(.05, .85, 46):
        i = int(t * SR)
        m = min(700, len(c) - i)
        c[i:i + m] += (nz(.02, 2500, 9000, r)[:m] * np.exp(-np.arange(m) / 130)) * r.uniform(.4, 1.4) * math.sin(math.pi * t / .95)
    return room(x + c * 1.2, .4, .15)


def g_rope_throw(r):
    return room(sweep(.26, 500, 1900, r, .8), .2, .1)


def g_paper(r):
    d = .62
    x = nz(d, 900, 7500, r) * np.interp(U(d), [0, .08, .3, .45, d], [0, .5, .22, .5, 0]) * .8
    for t in np.sort(r.uniform(.01, .5, 26)):
        i = int(t * SR)
        m = min(1300, len(x) - i)
        x[i:i + m] += nz(.03, 1800, 9500, r)[:m] * np.exp(-np.arange(m) / r.uniform(60, 260)) * r.uniform(.5, 2.2)
    return room(x, .25, .1)


def loop_pencil(d, r):
    """Карандаш по бумаге: штрихи разной длины."""
    x = np.zeros(int(d * SR) + SR)
    t = 0.
    while t < d:
        q = r.uniform(.07, .34)
        u = np.linspace(0, 1, int(q * SR))
        s = nz(q, 1900, 7800, r)[:len(u)] * np.sin(np.pi * u) ** .5 * (1 + .35 * np.sin(tau * r.uniform(24, 60) * u * q)) + .5 * nz(q, 300, 900, r)[:len(u)] * np.sin(np.pi * u)
        i = int(t * SR)
        x[i:i + len(s)] += s[:len(u)] * r.uniform(.5, 1)
        t += q + r.uniform(.015, .09)
    return room(x[:int(d * SR)], .15, .08)


def g_pop(r):
    d = .16
    u = U(d)
    f = 420 + 620 * np.minimum(1, u / .05)
    return room(np.sin(tau * np.cumsum(f) / SR) * np.exp(-u * 34) * env(d, .002), .25, .15)


def g_tick(r):
    return room(wood(1150, .02, .5, r, .25) * .8 + 0, .25, .16)


def g_snip(r):
    d = .2
    x = nz(d, 2500, 9500, r) * (np.exp(-U(d) * 260) + .8 * np.where(U(d) > .055, np.exp(-np.maximum(0, U(d) - .055) * 300), 0)) * 2 + modes(d, [(3300, .3, .02), (5200, .2, .015)])
    return room(x * env(d, .0005), .2, .1)


def g_nail_ping(r):
    d = .7
    u = U(d)
    w = 1 + .05 * np.exp(-u * 9) * np.sin(tau * 26 * u)
    x = sum(a * np.sin(tau * f * np.cumsum(w) / SR + i) * np.exp(-u / q) for i, (f, a, q) in enumerate(((2650, .8, .16), (4180, .6, .11), (6350, .35, .07), (1480, .4, .09))))
    return room((x + nz(d, 2000, 9000, r) * np.exp(-u * 200)) * env(d, .0005), .5, .22)


def g_ratchet(r):
    x = np.zeros(int(.5 * SR))
    for i in range(6):
        c = (modes(.05, [(2900 + 80 * i, .5, .006), (1250, .5, .008), (5200, .3, .004)]) + nz(.05, 1500, 8000, r) * np.exp(-U(.05) * 500)) * env(.05, .0004)
        k = int((.02 + i * .062) * SR)
        x[k:k + len(c)] += c * (.6 + .07 * i)
    return room(x, .25, .12)


def loop_bolt_turn(d, r):
    u = U(d)
    x = slip(d, r, 34, [(620, 10, 1), (1100, 12, .8), (1900, 14, .4)], .2, lambda q: .8)[:len(u)]
    return room(x / (np.abs(x).max() + 1e-9) * (.55 + .45 * np.sin(tau * 2.6 * u) ** 2), .25, .1)


def grunt(f, d, r):
    n = int(d * SR)
    x = np.zeros(n + 2000)
    t = 0.
    while t < d:
        u = t / d
        i = int(t * SR)
        x[i:i + 90] += np.hanning(90) * r.uniform(.6, 1) * math.sin(math.pi * min(1, u * 1.15 + .04)) ** .6
        t += r.uniform(.82, 1.18) / (f * (1.25 - .5 * u))
    x = x + .10 * r.standard_normal(len(x)) * np.interp(np.arange(len(x)), [0, n * .2, n], [0, 1, 0])
    y = 0
    for ff, q, g in ((310, 3.5, 1), (820, 5, .7), (1650, 6, .35), (2600, 6, .15)):
        b, a = sg.iirpeak(ff / (SR / 2), q)
        y = y + g * sg.lfilter(b, a, x)
    return y[:n]


def g_boar_grunt(r):
    a, b = grunt(64, .30, r), grunt(72, .20, r)
    x = np.concatenate([a, np.zeros(int(.09 * SR)), b * .8])
    return room(np.tanh(x / (np.abs(x).max() + 1e-9) * 1.6), .6, .22)


def g_twig(r):
    d = .4
    x = np.zeros(int(d * SR))
    for t, a in ((0, 1), (.021, .55), (.05, .7), (.095, .3)):
        i = int(t * SR)
        c = (nz(.09, 1100, 9500, r) * np.exp(-U(.09) * 240) * 2.2 + modes(.09, [(760, .5, .012), (1650, .4, .008)])) * env(.09, .0004)
        x[i:i + len(c)] += c * a
    return room(x, .7, .2)


def g_splash(r):
    d = 1.0
    u = U(d)
    x = nz(d, 180, 1600, r) * np.exp(-u * 5.5) + nz(d, 1500, 8500, r) * np.exp(-u * 6.5) * .7
    for i in range(16):
        t = r.uniform(.08, .75)
        k = int(t * SR)
        q = U(.07)
        f = r.uniform(500, 1500)
        b = np.sin(tau * np.cumsum(f * (1 + 6 * q)) / SR) * np.exp(-q * 55)
        x[k:k + len(b)] += b[:len(x) - k] * r.uniform(.05, .28)
    return room(x * env(d, .004, rel=.2), .6, .2)


def g_drip(r):
    q = U(.16)
    f = r.uniform(620, 1100)
    return room(np.sin(tau * np.cumsum(f * (1 + 5 * q)) / SR) * np.exp(-q * 30) * env(.16, .001), .7, .4)


def g_saw(r):
    x = np.zeros(int(.62 * SR))
    for t0, d, a in ((0, .27, 1), (.31, .25, .75)):
        u = U(d)
        c = nz(d, 900, 6200, r) * np.sin(np.pi * u / d) ** .6 * (.55 + .45 * np.sign(np.sin(tau * 78 * u))) + .5 * nz(d, 200, 700, r) * np.sin(np.pi * u / d)
        i = int(t0 * SR)
        x[i:i + len(c)] += a * c
    return room(x, .3, .12)


def g_dig(r):
    d = .55
    u = U(d)
    x = nz(d, 300, 5200, r) * np.interp(u, [0, .03, .16, .24, .3, d], [0, 1, .6, .1, .55, 0]) + modes(d, [(140, .6, .04), (900, .25, .02), (2300, .2, .02)]) * 1
    return room(x, .3, .1)


def g_stone(r):
    d = .4
    x = modes(d, [(r.uniform(640, 760), .8, .018), (1430, .7, .014), (2650, .5, .010), (170, .7, .035)]) + nz(d, 700, 7500, r) * np.exp(-U(d) * 170) * 1.3
    return room(x * env(d, .0005), .6, .2)


def g_snowblock(r):
    d = .42
    u = U(d)
    x = nz(d, 250, 2600, r) * np.exp(-u * 17) * 1.2 + modes(d, [(98, .9, .05), (180, .5, .03)])
    for t in r.uniform(.0, .22, 22):
        i = int(t * SR)
        m = min(500, len(x) - i)
        x[i:i + m] += nz(.02, 2500, 9000, r)[:m] * np.exp(-np.arange(m) / 90) * r.uniform(.3, 1.2)
    return room(x * env(d, .001), .3, .1)


def g_thump(r):
    d = .5
    return room(modes(d, [(58, 1.2, .10), (93, .7, .07)]) * env(d, .002) + nz(d, 150, 1200, r) * np.exp(-U(d) * 40) * .5, .5, .15)


def g_match(r):
    d = .9
    u = U(d)
    return room(nz(d, 1500, 9000, r) * np.interp(u, [0, .02, .16, .22, .5, d], [0, .7, .5, 1, .35, 0]) + nz(d, 120, 700, r) * np.interp(u, [0, .2, .3, d], [0, 0, .8, 0]), .3, .1)


def g_beep(r):
    d = .22
    return room(np.sin(tau * 880 * U(d)) * env(d, .01, rel=.05) * .8, .3, .1)


def g_yawn(r):
    d = 1.15
    u = U(d)
    f0 = np.interp(u, [0, .35, .8, d], [165, 235, 190, 130])
    ph = np.cumsum(f0) / SR
    x = sum(np.sin(tau * ph * k + k) * math.exp(-((k * 200 - 520) / 420) ** 2) for k in range(1, 9)) * .35
    b = nz(d, 350, 2600, r) * .8
    return room((x + b) * np.interp(u, [0, .18, .7, d], [0, 1, .7, 0]) ** 1.3, .5, .15)


def g_airlock(r):
    d = 1.2
    u = U(d)
    return room(nz(d, 600, 7000, r) * np.interp(u, [0, .04, .5, d], [0, 1, .5, 0]) + modes(d, [(82, .8, .10)]) * 1, .8, .25)


def g_servo(r):
    d = .7
    u = U(d)
    f = np.interp(u, [0, .12, .5, d], [240, 430, 410, 220])
    return room((np.sin(tau * np.cumsum(f) / SR) * .5 + np.sin(tau * np.cumsum(f * 2.01) / SR) * .3 + nz(d, 1500, 5000, r) * .25) * np.interp(u, [0, .05, d - .08, d], [0, 1, 1, 0]), .4, .15)


def g_engine(r):
    d = 1.3
    u = U(d)
    f = np.interp(u, [0, .5, .62, .9, d], [11, 12, 34, 28, 27])
    ph = np.cumsum(f) / SR
    x = sum(np.sin(tau * ph * k + k) / k ** .8 for k in range(1, 9))
    return room(np.tanh(x * .7) * np.interp(u, [0, .05, d - .2, d], [0, 1, .8, 0]) + nz(d, 200, 2200, r) * .3, .4, .1)


def g_honk(r):
    d = .5
    u = U(d)
    return room(np.tanh(sum(np.sin(tau * f * u * k) / k for f in (392, 494) for k in range(1, 7))) * env(d, .01, rel=.05), .8, .2)


def _slice(f, pick, d, r, hp=None, a=.004, rel=.08):
    """Кусок записи: pick-й по громкости удар."""
    x = _file(f)
    m = np.abs(x).mean(1)
    k = int(.02 * SR)
    e = np.convolve(m, np.ones(k) / k, "same")
    on = []
    e2 = e.copy()
    for _ in range(14):
        i = int(np.argmax(e2))
        on.append(i)
        e2[max(0, i - int(.35 * SR)):i + int(.35 * SR)] = 0
    i = max(0, on[pick % len(on)] - int(.05 * SR))
    y = x[i:i + int(d * SR)].astype(float)
    if hp:
        y = fil(y, "hp", hp)
    n = len(y)
    w = np.minimum(1, np.arange(n) / (a * SR)) * np.minimum(1, (n - np.arange(n)) / (rel * SR))
    return y * w[:, None]


@functools.lru_cache(64)
def _file(f):
    return read(f"{HERE}/amb/{f}.mp3")


FILES = {"step_leaves": ("nature/walk-on-leaves", .36, 120), "step_grass": ("nature/walk-on-leaves", .26, 500), "step_snow": ("nature/walk-in-snow", .42, 100), "step_gravel": ("nature/walk-on-gravel", .36, 120), "step_sand": ("nature/walk-on-gravel", .26, 900),
         "leaves_rustle": ("nature/walk-on-leaves", .8, 900), "drops1": ("nature/droplets", .6, 200)}
AMB = {"amb_crickets": ("animals/crickets", None), "amb_birds": ("animals/birds", None), "amb_windtrees": ("nature/wind-in-trees", None), "amb_wind": ("nature/wind", None), "amb_howl": ("nature/howling-wind", None),
       "amb_fire": ("nature/campfire", None), "amb_river": ("nature/river", None), "amb_waves": ("nature/waves", None), "amb_jungle": ("nature/jungle", None), "amb_gulls": ("animals/seagulls", None), "amb_frogs": ("animals/frog", None),
       "amb_rain": ("rain/light-rain", None), "amb_rain_heavy": ("rain/heavy-rain", None), "amb_rain_roof": ("rain/rain-on-tent", None), "amb_rain_leaves": ("rain/rain-on-leaves", None), "amb_rain_car": ("rain/rain-on-car-roof", None),
       "amb_drops": ("nature/droplets", None), "amb_fall": ("nature/waterfall", None), "amb_under": ("places/underwater", None), "amb_row": ("transport/rowing-boat", None), "amb_boil": ("things/boiling-water", None), "amb_sail": ("transport/sailboat", None),
       "amb_night": ("nature/wind", ("lp", 700)), "amb_room": ("nature/wind", ("lp", 260)), "amb_snowwalk": ("nature/walk-in-snow", None), "drops": ("nature/droplets", None)}


@functools.lru_cache(400)
def shot(name, var):
    r = np.random.default_rng(var * 97 + sum(map(ord, name)))
    if name in FILES:
        f, d, hp = FILES[name]
        y = _slice(f, var, d, r, hp)
    elif name == "owl_hoot":
        x = _file("animals/owl").astype(float)
        y = _hoot(x, var)
    elif name == "wolf":
        x = _file("animals/wolf").astype(float)
        y = x[:int(5 * SR)] * np.minimum(1, (np.arange(int(5 * SR))[::-1]) / SR)[:, None][:len(x[:int(5 * SR)])]
    elif name in ("thunder_far", "thunder"):
        x = _file("rain/thunder").astype(float)
        m = np.convolve(np.abs(x).mean(1), np.ones(4800) / 4800, "same")
        i = max(0, int(np.argmax(m)) - int(.35 * SR))
        y = x[i:i + int(6.5 * SR)]
        y = fil(y, "lp", 420 if name == "thunder_far" else 2600)
        y *= np.minimum(1, np.arange(len(y)) / (.05 * SR))[:, None] * np.minimum(1, np.arange(len(y))[::-1] / (2.5 * SR))[:, None]
    elif name == "steps_heavy":
        y = np.zeros((int(2.6 * SR), 2))
        for i in range(7):
            k = int((.05 + i * .30 + r.uniform(-.03, .03)) * SR)
            a = g_thump(r) * .8
            b = _slice("nature/walk-on-leaves", var + i, .3, r, 200) * 1.2
            y[k:k + len(a)] += a[:len(y) - k]
            y[k:k + len(b)] += b[:len(y) - k]
    elif name == "blip_eye":
        y = note("vibraphone", 76 + [0, 3, 7, 10, 2][var % 5], 1.2, .5)
    elif name == "shine":
        y = np.zeros((int(3 * SR), 2))
        for i, m in enumerate((81, 85, 88, 93)):
            n = note("celesta", m, 1.6, .7)
            k = int(i * .07 * SR)
            y[k:k + len(n)] += n[:len(y) - k]
    elif name == "sip":
        y = room(sweep(.32, 900, 2600, r, .6, lambda v: np.sin(np.pi * v) * (.5 + .5 * np.sin(150 * v))), .2, .1)
    else:
        y = globals()["g_" + name](r)
    if y.ndim == 1:
        y = np.stack([y, y], 1)
    return y / (np.abs(y).max() + 1e-9)


def _hoot(x, var):
    m = np.convolve(np.abs(x).mean(1), np.ones(2400) / 2400, "same")
    th = m.max() * .16
    on = m > th
    ed = np.flatnonzero(np.diff(on.astype(int)))
    segs = []
    if on[0]:
        ed = np.r_[0, ed]
    for a, b in zip(ed[::2], ed[1::2]):
        if segs and a - segs[-1][1] < .7 * SR:
            segs[-1][1] = b
        else:
            segs.append([a, b])
    segs = [s for s in segs if s[1] - s[0] > .15 * SR] or [[0, len(x)]]
    a, b = segs[var % len(segs)]
    a, b = max(0, a - 2000), min(len(x), b + 6000, a + int(3.2 * SR))
    y = x[a:b].copy()
    y *= np.minimum(1, np.arange(len(y)) / 900)[:, None] * np.minimum(1, np.arange(len(y))[::-1] / 9000)[:, None]
    return y


def loop(name, d, r):
    """Длинный звук: петля записи со сшивкой."""
    if name in AMB:
        f, flt = AMB[name]
        x = _file(f).astype(float)
        if flt:
            x = fil(x, *flt)
        n, m = int(d * SR), int(1.2 * SR)
        o = int(r.uniform(0, max(1, len(x) - min(len(x), n) - m)))
        y = np.zeros((n + m, 2))
        i = 0
        src = o
        while i < n:
            c = x[src:src + n + m - i]
            if len(c) < min(2 * m, n + m - i):
                src = 0
                continue
            c = c.copy()
            if i:
                w = np.linspace(0, 1, m)[:, None]
                c[:m] *= np.sqrt(w)
                y[i:i + m] *= np.sqrt(1 - w)
            L_ = min(len(c), len(y) - i)
            y[i:i + L_] += c[:L_]
            i += L_ - m if L_ == len(c) else L_
            src = 0
        y = y[:n]
        rms = np.sqrt((fil(y, "hp", 90) ** 2).mean()) + 1e-9
        return y / rms * db(-20)
    y = globals()["loop_" + name](d, r)
    return y / (np.abs(y).max() + 1e-9)


# ---------- инструменты ----------
SF = "https://raw.githubusercontent.com/gleitz/midi-js-soundfonts/gh-pages/FluidR3_GM"
NN = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]


@functools.lru_cache(2000)
def _smp(ins, m):
    p = f"{HERE}/sf/{ins}/{m}.mp3"
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        urllib.request.urlretrieve(f"{SF}/{ins}-mp3/{NN[m % 12]}{m // 12 - 1}.mp3", p + ".part")
        os.replace(p + ".part", p)
    x = read(p).astype(float)
    i = int(np.argmax(np.abs(x).max(1) > .004 * np.abs(x).max()))
    return x[max(0, i - 60):]


@functools.lru_cache(99)
def _lev(ins):
    """Громкость инструмента: выравниваем по трём нотам середины."""
    e = []
    for m in (60, 72, 84):
        x = _smp(ins, m)[int(.02 * SR):int(.5 * SR)]
        e.append(np.sqrt((x ** 2).mean()))
    return .10 / (np.mean(e) + 1e-9)


def note(ins, m, d, v=.7, rel=.35):
    """Нота инструмента: сэмпл каждые 3 полутона, остальное сдвигом."""
    v = v * _lev(ins)
    b = int(round(m / 3) * 3)
    b = min(max(b, 24), 105)
    x = _smp(ins, b)
    q = 2 ** ((m - b) / 12)
    if abs(q - 1) > 1e-4:
        n = int(len(x) / q)
        t = np.arange(n) * q
        x = np.stack([np.interp(t, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
    n = min(len(x), int((d + rel) * SR))
    y = x[:n].copy()
    k = int(d * SR)
    if n > k:
        y[k:] *= np.exp(-np.arange(n - k) / (rel * SR) * 4.5)[:, None]
    y[-200:] *= np.linspace(1, 0, min(200, n))[:, None]
    return y * v


def put(M, y, t, g=1., pan=0.):
    i = int(t * SR)
    if i < 0:
        y = y[-i:]
        i = 0
    n = min(len(y), len(M) - i)
    if n <= 0:
        return
    l, r = math.cos((pan + 1) * math.pi / 4) * 1.414, math.sin((pan + 1) * math.pi / 4) * 1.414
    M[i:i + n, 0] += y[:n, 0] * g * l
    M[i:i + n, 1] += y[:n, 1] * g * r


# ---------- колыбельная ----------
CH = {"C": (0, 4, 7), "Am": (9, 0, 4), "Am7": (9, 0, 4, 7), "F": (5, 9, 0), "Fmaj": (5, 9, 0, 4), "G": (7, 11, 2), "Gsus": (7, 0, 2), "Dm": (2, 5, 9), "Dm7": (2, 5, 9, 0), "Em": (4, 7, 11), "E": (4, 8, 11), "C/E": (4, 7, 0), "D/F#": (6, 9, 2)}
TA = [("C", [(76, 2), (74, 1)]), ("Am7", [(72, 2), (67, 1)]), ("Fmaj", [(69, 1), (72, 1), (77, 1)]), ("Gsus", [(74, 3)]),
      ("C/E", [(76, 2), (79, 1)]), ("Am", [(81, 2), (76, 1)]), ("Dm7", [(77, 1), (74, 1), (71, 1)]), ("C", [(72, 3)])]
TB = [("F", [(69, 1), (72, 1), (77, 1)]), ("C/E", [(76, 2), (72, 1)]), ("Dm", [(74, 1), (77, 1), (81, 1)]), ("Am", [(79, 2), (76, 1)]),
      ("Fmaj", [(77, 1), (76, 1), (74, 1)]), ("C/E", [(76, 1), (67, 1), (72, 1)]), ("D/F#", [(74, 2), (76, 1)]), ("Gsus", [(74, 3)])]
TI = [("Am", [(76, 3)]), ("Fmaj", [(72, 2), (71, 1)]), ("Am", [(69, 3)]), ("E", [(71, 2), (68, 1)])]                # тревожное вступление
TC = [("Am", [(76, 1), (72, 1), (76, 1)]), ("Em", [(74, 2), (71, 1)]), ("F", [(72, 1), (69, 1), (72, 1)]), ("C", [(67, 3)]),
      ("Dm", [(69, 1), (74, 1), (77, 1)]), ("Am", [(76, 2), (72, 1)]), ("F", [(69, 1), (72, 1), (76, 1)]), ("Gsus", [(74, 2), (71, 1)])]


def near(pc, lo):
    return lo + (pc - lo) % 12


def music(film, key=0, bpm=86, lead="kalimba", arp="acoustic_guitar_nylon", pad="string_ensemble_1", form="ABCA", seed=1, end_pad=1.0, box="music_box"):
    """Весь трек серии: вступление под первый план, куплеты под стройку, музыкальная шкатулка под сон."""
    r = np.random.default_rng(seed)
    q1, qz = film.shots[0], film.shots[-1]
    T = film.dur
    tend = qz.T + qz.words[-1]["e"] + .55                  # последний аккорд ложится сразу после «Спи»
    tend = min(tend, T - 1.2)
    B = max(8, int(round(tend * bpm / 180)))               # тактов до последнего аккорда
    n_in = max(2, int(round(film.shots[1].T / (tend / B))))
    n_in = min(n_in, 4)
    body = {"A": TA, "B": TB, "C": TC}
    n_out = 8 if B - n_in > 20 else 4
    mid = []
    i = 0
    while len(mid) < B - n_in - n_out:
        mid += body[form[i % len(form)]]
        i += 1
    m0 = mid[:B - n_in - n_out]
    outro = (TA if n_out == 8 else TA[4:])
    bars = [("in", *x) for x in TI[:n_in]] + [("mid", *x) for x in m0] + [("out", *x) for x in outro]
    w = np.ones(len(bars))
    w[-4:] = [1.02, 1.05, 1.10, 1.18]                      # замедление к концу
    w *= tend / w.sum()
    t0 = np.r_[0, np.cumsum(w)]
    M = np.zeros((int((T + 6) * SR), 2))
    L_ = np.zeros_like(M)
    hum = lambda s=.009: float(r.normal(0, s))
    for i, (kind, ch, mel) in enumerate(bars):
        t, d = t0[i], w[i]
        b = d / 3
        C_ = CH[ch]
        ck = [near(p + key, 55) for p in C_]
        bass = near(C_[0] + key, 38)
        # подклад
        pv = {"in": .20, "mid": .13, "out": .16}[kind]
        for j, p in enumerate(sorted(ck)[:3]):
            y = note(pad, p, d * 1.12, pv, .7)
            n = len(y)
            y = y * np.minimum(1, np.arange(n) / (.45 * SR))[:, None]
            put(M, y, max(0, t - .08), 1, (-.5, 0, .5)[j])
        # перебор
        if kind != "in":
            pat = [bass + 0, ck[0] + 0, ck[1], ck[2], ck[1], ck[0]] if kind == "mid" else [bass, ck[1], ck[2]]
            st = d / len(pat)
            for j, p in enumerate(pat):
                v = (.42 if j == 0 else .24 + .06 * (j % 2 == 0)) * (1 if kind == "mid" else .8)
                put(M, note(arp, p, st * (3.2 if j == 0 else 1.9), v * r.uniform(.9, 1.06), .5), max(0, t + j * st + hum()), 1, -.18 + .06 * j)
        else:
            put(M, note(arp, bass, d * .98, .30, .6), max(0, t + hum()), 1, -.1)
        # мелодия
        ins = {"in": box, "mid": lead, "out": box}[kind]
        x = t
        for p, k in mel:
            pp = p + key
            v = {"in": .34, "mid": .52, "out": .46}[kind] * r.uniform(.9, 1.05)
            put(L_, note(ins, pp, k * b * 1.6, v, .7), max(0, x + hum()), 1, .16)
            if kind == "out" and k >= 2:
                put(L_, note(ins, pp + 12, k * b, v * .30, .7), max(0, x + b * .5 + hum()), 1, -.25)
            x += k * b
    # последний аккорд
    for j, p in enumerate((36, 48, 55, 60, 64, 67, 72, 76)):
        put(M, note(arp if p < 60 else box, p + key, 3.4, (.32 if p < 50 else .26) * (.8 if p > 64 else 1), 1.4), tend + .055 * j, 1, -.3 + .08 * j)
    for j, p in enumerate((48, 55, 64)):
        y = note(pad, p + key, 2.6, .15, 1.6)
        put(M, y * np.minimum(1, np.arange(len(y)) / (.5 * SR))[:, None], tend - .1, 1, (-.4, 0, .4)[j])
    X = room(M, 1.7, .16, 5200, .015, 3)[:len(M)] + room(L_, 2.2, .24, 6500, .02, 4)[:len(M)]
    return X[:int(T * SR)]


# ---------- сведение ----------
def lufs(x):
    p = subprocess.run(["ffmpeg", "-v", "info", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128=peak=true", "-f", "null", "-"], input=x.astype(np.float32).tobytes(), capture_output=True).stderr.decode()
    p = p[p.rindex("Summary"):]
    g = lambda k: float(p[p.index(k) + len(k):].split()[0])
    return g("I:"), g("Peak:")


def af(x, flt):
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", flt, "-f", "f32le", "-ar", str(SR), "-ac", "2", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
    y = np.frombuffer(p, np.float32).reshape(-1, 2)
    return y[:len(x)].astype(float) if len(y) >= len(x) else np.pad(y, ((0, len(x) - len(y)), (0, 0))).astype(float)


def follow(x, att=.02, rel=.35):
    """Огибающая голоса 0…1 (100 раз в секунду)."""
    h = SR // 100
    n = len(x) // h
    e = np.sqrt((x[:n * h].mean(1).reshape(n, h) ** 2).mean(1))
    e = np.clip(e / (np.percentile(e[e > 1e-4], 75) if (e > 1e-4).any() else 1), 0, 1)
    o = np.zeros(n)
    v = 0.
    ka, kr = 1 - math.exp(-.01 / att), 1 - math.exp(-.01 / rel)
    for i in range(n):
        v += (e[i] - v) * (ka if e[i] > v else kr)
        o[i] = v
    return np.interp(np.arange(len(x)) / h, np.arange(n), o)


def mix_film(film, out, target=-15., stems=None):
    import eng
    eng.DRY = True
    film.load()
    T = film.dur
    n = int(T * SR)
    V, A, F_ = (np.zeros((n, 2)) for _ in range(3))
    rr = np.random.default_rng(film.num * 7)
    miss = set()
    cnt = {}
    for q in film.shots:
        film.build(q.i)
        if q.file and os.path.exists(q.file):
            x = read(q.file, "highpass=f=70,lowpass=f=15500,equalizer=f=220:t=q:w=1:g=1.2,equalizer=f=3400:t=q:w=1.2:g=1.4")
            for a, b, dst in q.cuts:
                a0 = max(0, a)
                y = x[int(a0 * SR):int(b * SR)].copy()
                k = int(.012 * SR)
                y[:k] *= np.linspace(0, 1, k)[:, None]
                y[-k:] *= np.linspace(1, 0, k)[:, None]
                put(V, y, q.T + dst + (a0 - a))
        for e in q.ev:
            t = q.T + e["t"]
            nm = e["name"]
            try:
                if e["dur"] and (nm in AMB or "loop_" + nm in globals()):
                    d = min(e["dur"], T - t + 1) + (0 if t >= 0 else -t)
                    if d < .1:
                        continue
                    y = loop(nm, d, rr)
                    fi, fo = e["fade"] or (.05, .1)
                    m = len(y)
                    y = y * np.minimum(1, np.arange(m) / max(1, fi * SR))[:, None] * np.minimum(1, np.arange(m)[::-1] / max(1, fo * SR))[:, None]
                    put(A if nm in AMB else F_, y, t, db(e["gain"]), e["pan"])
                else:
                    cnt[nm] = cnt.get(nm, -1) + 1
                    y = shot(nm, cnt[nm] % 5)
                    if e["rate"] != 1:
                        m = int(len(y) / e["rate"])
                        y = np.stack([np.interp(np.arange(m) * e["rate"], np.arange(len(y)), y[:, c]) for c in (0, 1)], 1)
                    if e["dur"]:
                        m = min(len(y), int(e["dur"] * SR))
                        y = y[:m] * np.minimum(1, np.arange(m)[::-1] / (.2 * SR))[:, None]
                    put(F_, y, t, db(e["gain"]), e["pan"])
            except (KeyError, FileNotFoundError, AttributeError) as x_:
                miss.add((nm, type(x_).__name__))
    if miss:
        print("НЕТ ЗВУКОВ:", sorted(miss))
    V = af(V, "acompressor=threshold=-20dB:ratio=2.4:attack=8:release=140:makeup=2dB")
    g = follow(V)
    iv, _ = lufs(V)
    V *= db(-17 - iv)
    mus = music(film, **film.music)
    im, _ = lufs(mus)
    mus *= db(-28.5 - im) * (1 - .34 * g)[:, None]
    A *= db(-3.0) * (1 - .30 * g)[:, None]
    F_ *= db(-2.0) * (1 - .22 * g)[:, None]
    X = V + A + F_ + mus
    k = int(.5 * SR)
    X[-k:] *= np.linspace(1, 0, k)[:, None] ** .8
    k = int(.06 * SR)
    X[:k] *= np.linspace(0, 1, k)[:, None]
    i0, p0 = lufs(X)
    X = af(X * db(target - i0), "alimiter=limit=0.80:attack=3:release=80:level=false")
    i1, p1 = lufs(X)
    X *= db(target - i1) if p1 + target - i1 < -1. else 1
    i2, p2 = lufs(X)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s16le", out], input=X.astype(np.float32).tobytes(), check=True)
    if stems:
        for nm, s_ in (("v", V), ("a", A), ("f", F_), ("m", mus)):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s16le", f"{stems}-{nm}.wav"], input=s_.astype(np.float32).tobytes(), check=True)
    act = g > .25
    rms = lambda s_, m: 20 * math.log10(np.sqrt((s_[m] ** 2).mean()) + 1e-9)
    print(f"{film.id}: {T:.1f} c, {i2:.1f} LUFS, пик {p2:.1f} · под голосом: голос {rms(V, act):.0f}, природа {rms(A, act):.0f}, звуки {rms(F_, act):.0f}, музыка {rms(mus, act):.0f} дБ")
    return X


if __name__ == "__main__":
    import importlib
    import sys
    import eng
    eng.DRY = True
    m = importlib.import_module(sys.argv[1])
    f = next(v for k, v in vars(m).items() if type(v).__name__ == "Film")
    mix_film(f, sys.argv[2], stems=sys.argv[3] if len(sys.argv) > 3 else None)
