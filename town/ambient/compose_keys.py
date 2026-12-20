"""«В этом городе» · загадочная тема, клавишные варианты (своя мелодия, без кредитов).

Замеры примера (Mystery-loop.wav из TownLab и видео 7713798852301557023):
- трёхнотные арпеджио, шаг ~0,34 с, регистр G#3–G4, весь строй ниже стандарта на ~30 центов («замедленная» запись);
- тон почти чистый: основной + сильная 2-я гармоника, 3-я и 4-я почти нет, 6-я около −25 дБ;
- атака 30–60 мс (медиана 58), шума на атаке нет, высота гуляет на ~6 центов;
- гармония: мажор → минор → тревожный увеличенный аккорд в конце.
Своё: си мажор, I – vi – ii – V+ (B – G♯m – C♯m – F♯+), другие окончания групп, ноты примера не копируются.

Три тембра на одной партитуре:
  organ   — «мягкий орган»: ближе всего к примеру по замерам (те же гармоники, мягкая атака, без шума);
  epiano  — электропиано (Rhodes): колокольчатая атака, тёплый хвост, лёгкое качание по панораме;
  celesta — челеста / музыкальная шкатулка: на октаву выше, металлический звон.

python3 compose_keys.py <папка вывода>
"""
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, lfilter, sosfilt

SR = 48000
NOTE = 0.345                    # шаг арпеджио, с
DETUNE = -0.28                  # полутона: «чуть ниже строя», как у примера
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "v2")
OUT.mkdir(parents=True, exist_ok=True)
N = {n: i for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}


def midi(name):
    note, octv = name[:-1], int(name[-1])
    return 12 * (octv + 1) + N[note.replace("Bb", "A#").replace("Eb", "D#")]


def hz(m):
    return 440.0 * 2 ** ((m + DETUNE - 69) / 12)


GROUPS = [
    ["B3", "D#4", "F#4"], ["B3", "D#4", "F#4"], ["B3", "D#4", "G#4"],   # B, конец тянется к G♯
    ["G#3", "B3", "D#4"], ["G#3", "B3", "D#4"], ["G#3", "B3", "E4"],    # G♯m, конец — E
    ["C#4", "E4", "G#4"], ["C#4", "E4", "G#4"], ["C#4", "E4", "A#4"],   # C♯m, окончание поднято до A♯ (тревога)
    ["F#3", "A#3", "D4"], ["D4", "A#3", "F#3"], ["F#3", None, None],    # F♯+ вверх и вниз, пауза — «площадь»
]
LOOP = len(GROUPS) * 3 * NOTE   # 12,42 с


def env_ar(n, att, tau, rel_start, rel):
    t = np.arange(n) / SR
    a = np.where(t < att, 0.5 - 0.5 * np.cos(np.pi * np.minimum(t / att, 1)), 1.0)
    d = np.exp(-np.maximum(t - att, 0) / tau)
    r = np.clip((rel_start + rel - t) / rel, 0, 1)
    return a * d * r


def organ(freq, dur, rng):
    """Мягкий орган: гармоники 1, 2 (сильнее основной, как у примера), 6 и чуть 8; атака 45 мс; «плавание» ±5 центов; без шума."""
    n = int((dur + 0.3) * SR)
    t = np.arange(n) / SR
    wob = (0.05 * np.sin(2 * np.pi * 4.6 * t + rng.uniform(0, 6.28)) +
           0.03 * np.sin(2 * np.pi * rng.uniform(0.2, 0.4) * t + rng.uniform(0, 6.28)))
    ph = 2 * np.pi * np.cumsum(freq * 2 ** (wob / 12)) / SR
    x = sum(a * np.sin(k * ph + 0.4 * k) for k, a in ((1, 1.0), (2, 1.75), (3, 0.03), (4, 0.012), (6, 0.045), (8, 0.02)))
    return x * env_ar(n, 0.045, 0.30, dur, 0.12)


def epiano(freq, dur, rng):
    """Электропиано: FM 1:1 с угасающим индексом (колокольчик → тёплый тон) + короткий «язычок» 14f."""
    n = int((dur + 0.6) * SR)
    t = np.arange(n) / SR
    idx = 0.35 + 1.6 * np.exp(-t / 0.22)
    mod = np.sin(2 * np.pi * freq * t)
    car = np.sin(2 * np.pi * freq * t + idx * mod)
    tine = np.sin(2 * np.pi * freq * 14.0 * t) * np.exp(-t / 0.012) * 0.10
    bark = np.sin(2 * np.pi * freq * 2 * t) * 0.22 * np.exp(-t / 0.5)           # чётная гармоника звукоснимателя
    x = car + bark + tine
    return x * env_ar(n, 0.004, 0.55, dur + 0.05, 0.2)


def celesta(freq, dur, rng):
    """Челеста: пластины с неровными обертонами 1 : 2,76 : 5,4 : 8,93, резонатор держит основной тон."""
    f = freq * 2                                         # звучит октавой выше
    n = int((dur + 1.2) * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for r, a, tau in ((1.0, 1.0, 1.4), (2.0, 0.12, 0.6), (2.76, 0.22, 0.30), (5.40, 0.08, 0.10), (8.93, 0.03, 0.05)):
        x += a * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6.28)) * np.exp(-t / tau)
    thump = rng.normal(0, 1, n) * np.exp(-t / 0.003) * 0.05      # мягкий молоточек
    thump = sosfilt(butter(2, 2500, "lowpass", fs=SR, output="sos"), thump)
    return (x + thump) * env_ar(n, 0.002, 10.0, dur + 0.5, 0.3)


VOICES = {"organ": organ, "epiano": epiano, "celesta": celesta}
LEGATO = {"organ": 0.9, "epiano": 1.05, "celesta": 1.3}   # ноты отдельные, как у примера: короткая «капля», а не тянущийся пэд


def motif(kind, loops=1, seed=20261220):
    rng = np.random.default_rng(seed)
    total = int((LOOP * loops + 2.5) * SR)
    out = np.zeros(total)
    for k in range(loops):
        for g, grp in enumerate(GROUPS):
            for j, nm in enumerate(grp):
                if nm is None:
                    continue
                start = max(0.0, k * LOOP + (g * 3 + j) * NOTE + rng.normal(0, 0.005))   # живой, не по сетке
                last = g == len(GROUPS) - 1 and j == 0
                dur = NOTE * (2.8 if last else LEGATO[kind])
                vel = (0.86 if j == 0 else 0.72) * (1.07 if j == 2 and g % 3 == 2 else 1.0) * rng.uniform(0.95, 1.05)
                v = VOICES[kind](hz(midi(nm)), dur, rng) * vel
                s = int(start * SR)
                out[s:s + len(v)] += v[: total - s]
    if kind == "epiano":                              # тёмнее: срез выше 3 кГц
        out = sosfilt(butter(2, 3000, "lowpass", fs=SR, output="sos"), out)
    return out


def space(mono, kind):
    """Сухая атака по центру, два коротких отражения (23 мс влево, 41 мс вправо) и маленький хвост площади."""
    L, R = mono.copy(), mono.copy()
    for ms, g, side in ((23, 0.36, "L"), (41, 0.24, "R")):
        d = int(ms * SR / 1000)
        sh = np.concatenate([np.zeros(d), mono[:-d]]) * g
        if side == "L":
            L += sh
            R += sh * 0.35
        else:
            R += sh
            L += sh * 0.35
    tail = np.zeros_like(mono)
    for ms, g in ((67, 0.30), (89, 0.26), (113, 0.22), (151, 0.18), (197, 0.13), (263, 0.09), (331, 0.06)):
        d = int(ms * SR / 1000)
        tail[d:] += mono[:-d] * g
    a = np.exp(-2 * np.pi * 2800 / SR)
    tail = lfilter([1 - a], [1, -a], tail)
    L, R = L + tail * 0.55, R + tail * 0.5
    if kind == "epiano":                              # медленное качание по панораме, как у Rhodes
        t = np.arange(len(L)) / SR
        p = 0.22 * np.sin(2 * np.pi * 0.9 * t)
        L, R = L * (1 - p), R * (1 + p)
    return np.stack([L, R], 1)


def sub_air(total, rng):
    n = rng.normal(0, 1, total)
    spec = np.fft.rfft(n)
    fr = np.fft.rfftfreq(total, 1 / SR)
    sub = np.fft.irfft(spec * np.exp(-((fr - 35) / 9) ** 2), n=total)
    air = np.fft.irfft(spec * np.where((fr > 300) & (fr < 4000), 1 / np.sqrt(np.maximum(fr, 1)), 0), n=total)
    return sub, air


def danger_low(total):
    """Тихий нижний голос на момент опасности: F♯2 + C♯2, медленный подъём (отдельная дорожка)."""
    t = np.arange(total) / SR
    x = sum(a * np.sin(2 * np.pi * hz(midi(nm)) * t + 0.4 * np.sin(2 * np.pi * 0.07 * t)) for nm, a in (("F#2", 1.0), ("C#2", 0.55)))
    return x * (0.5 - 0.5 * np.cos(2 * np.pi * t / LOOP))


def loop_cut(x, loops=1):
    """Ровно по длине цикла, хвост последней ноты подмешан в начало — бесшовный повтор."""
    n = int(LOOP * loops * SR)
    body = x[:n].copy()
    tail = x[n:n + n]
    body[: len(tail)] += tail
    return body


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


def gain_to(x, target):
    return x * 10 ** ((target - rms_db(x)) / 20)


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    n = int(LOOP * SR)
    sub, air = sub_air(n + int(2.5 * SR), rng)
    sub2 = np.stack([loop_cut(sub)] * 2, 1)
    air2 = np.stack([loop_cut(air), loop_cut(np.roll(air, 977))], 1)
    sub2, air2 = gain_to(sub2, -34.0), gain_to(air2, -50.0)
    low = gain_to(np.stack([loop_cut(danger_low(n + int(2.5 * SR)))] * 2, 1), -32.0)
    sf.write(OUT / "stem-danger-low.wav", low.astype(np.float32), SR, subtype="PCM_24")
    for kind in VOICES:
        st = space(motif(kind), kind)
        mot = gain_to(np.stack([loop_cut(st[:, 0]), loop_cut(st[:, 1])], 1), -20.0)
        mix = mot + sub2 + air2
        pk = np.abs(mix).max()
        if pk > 0.89:
            mix *= 0.89 / pk
        sf.write(OUT / f"theme-{kind}.wav", mix.astype(np.float32), SR, subtype="PCM_24")
        sf.write(OUT / f"stem-motif-{kind}.wav", mot.astype(np.float32), SR, subtype="PCM_24")
        print(f"{kind}: петля {LOOP:.2f} с, пик {20 * np.log10(np.abs(mix).max()):.1f} dBFS, RMS {rms_db(mix):.1f} dB")
