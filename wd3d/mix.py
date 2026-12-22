"""Quiet sound effects under the unchanged jingle. python3 mix.py -> /home/claude/b3d/final/mix.wav"""
import subprocess, numpy as np, re, math
SR = 48000; N = 326400; S1 = '/home/claude/b3/sfx/'; S2 = '/home/claude/tiktok-farm/public/sfx/'; J = '/home/claude/jingle/jingle-U-zahodi.wav'; OUT = '/home/claude/b3d/final/'
def load(p, af='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', af, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
def pitch(x, k): n = int(len(x) / k); i = np.arange(n) * k; return np.stack([np.interp(i, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
fx = np.zeros((N + SR * 6, 2))
def put(x, peak_s, frame, db, pan=0.0, pre=None, post=None, fade=.01):
    """x: sound, its peak lands on the frame; pre/post: how much to keep around the peak, seconds"""
    a = int(peak_s * SR); i0 = max(0, a - int(pre * SR)) if pre is not None else 0; i1 = min(len(x), a + int(post * SR)) if post is not None else len(x); y = x[i0:i1].copy(); m = max(1, int(fade * SR)); y[:m] *= np.linspace(0, 1, m)[:, None]; e = min(len(y), int(.12 * SR)); y[-e:] *= np.linspace(1, 0, e)[:, None]
    y *= 10 ** (db / 20) * np.array([1 - max(0, pan), 1 + min(0, pan)]); t = int(frame / 60 * SR) - (a - i0)
    if t < 0: y = y[-t:]; t = 0
    fx[t:t + len(y)] += y[:len(fx) - t]
norm = lambda x: x / np.abs(x).max()
hp = 'highpass=f=140'; pop = norm(load(S1 + 'pop.wav')); rise = norm(load(S1 + 'whoosh_rise.wav', hp)); rise2 = norm(load(S1 + 'whoosh_rise2.wav', hp)); boom = norm(load(S1 + 'boom.wav', 'lowpass=f=900')); boom2 = norm(load(S1 + 'boom2.wav', 'lowpass=f=900')); spark = norm(load(S1 + 'sparkle.wav', 'highpass=f=2500')); coin = norm(load(S1 + 'coin.wav')); coins = norm(load(S1 + 'coins.wav')); w1 = norm(load(S2 + 'whoosh_1.mp3', hp)); w4 = norm(load(S2 + 'whoosh_4.mp3', hp))
# out of thin air: drops gather, then the splash
for f, k, d in ((5, 1.5, -21), (9, 1.8, -20), (13, 1.35, -19), (16, 1.6, -18), (20, 1.2, -17)): put(pitch(pop, k), .01 / k, f, d, pan=(-1) ** f * .35)
put(rise2, 1.91, 26, -15, pre=.45, post=.35); put(boom, .75, 26, -13, post=.8); put(w4, .03, 28, -17)
# the wheel: a click each time a prize passes the arrow
import json, os
W = [float(v) for v in open(OUT + 'wheel.txt').read().split()] if os.path.exists(OUT + 'wheel.txt') else []
clicks = []; 
for i in range(1, len(W)):
    a, b = (W[i - 1] + 18) / 36, (W[i] + 18) / 36
    if math.floor(a) != math.floor(b): clicks.append(56 + i / 10)
tk = pitch(pop, 2.6); last = -9
for c in clicks:
    if c - last < 1.6: continue
    v = min(1, (c - last) / 7); put(tk, .004, c, -27 + 9 * v, pan=.1, post=.04); last = c
put(w1, .07, 62, -20); put(spark, .66, 130, -19, pre=.12, post=.7); put(coin, .07, 127, -21)
# cap flies past the lens
put(rise, 1.14, 178, -14, pre=.42, post=.45); put(pitch(pop, .75), .013, 195, -15)
put(coins, 1.38, 233, -17, pre=.06, post=.7); put(spark, .66, 236, -20, pre=.1, post=.6); put(w4, .03, 241, -19)
# time runs again, slam, flick, glint
put(rise2, 1.91, 325, -13, pre=.36, post=.2); put(boom2, .43, 325, -10, post=.6); put(w1, .07, 327, -20); put(w4, .03, 350, -20); put(pitch(pop, 1.1), .01, 350, -16); put(spark, .66, 370, -17, pre=.1, post=.55)
fx = fx[:N]; fx[-2400:] *= np.linspace(1, 0, 2400)[:, None]; mus = load(J); assert len(mus) == N, len(mus)
def wav(p, x): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-c:a', 'pcm_s24le', p], input=x.astype(np.float32).tobytes(), check=True)
mix = mus + fx; pk = np.abs(mix).max(); ceil = 10 ** (-1.6 / 20)
if pk > ceil:                                             # short, smooth gain dips only where peaks pile up; the music is untouched elsewhere
    from scipy.ndimage import minimum_filter1d, uniform_filter1d
    g = np.minimum(1, ceil / np.maximum(np.abs(mix).max(1), 1e-9)); g = uniform_filter1d(minimum_filter1d(g, 481), 241); mix = mix * g[:, None]; print('limiter max', round(20 * math.log10(g.min()), 2), 'dB, active', round((g < .999).mean() * 100, 1), '%')
wav(OUT + 'mix.wav', mix); wav(OUT + 'fx.wav', fx)
for n in (J, OUT + 'mix.wav', OUT + 'fx.wav'):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', n, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr[-900:]; print(n.split('/')[-1], re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1], 'LUFS peak', re.findall(r'Peak:\s+(-?[\d.]+)', r)[-1])
