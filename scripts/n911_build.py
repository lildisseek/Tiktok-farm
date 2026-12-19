#!/usr/bin/env python3
"""Сборка серии «911»: раскладка реплик по времени, события сцены (удары, силуэт, вспышка), таймер звонка
и полное сведение звука (голоса + звуки, синтезированные здесь же, без ElevenLabs).

  python3 scripts/n911_build.py episodes/911/ep01   → <папка>/build/tl.json, mix.wav, banner_at.txt
Картинка рендерится Remotion'ом (композиция N911) с props из tl.json, звук подкладывается ffmpeg'ом.
"""
import json
import os
import subprocess
import sys

import numpy as np

SR = 48000
EP = sys.argv[1].rstrip("/")
V = f"{EP}/voice"
OUT = f"{EP}/build"
os.makedirs(OUT, exist_ok=True)
cfg = json.load(open(f"{EP}/episode.json", encoding="utf-8"))
rng = np.random.default_rng(911)


def meta(name):
    j = json.load(open(f"{V}/{name}.json", encoding="utf-8"))
    j["words"] = [w for w in j["words"] if any(ch.isalnum() for ch in w["text"])]
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                              f"{V}/{name}.mp3"], capture_output=True, text=True).stdout)
    j["dur"] = d
    return j


def role_of(name):
    return name.split("-", 1)[1]


# ───────── раскладка ─────────
segs, t = [], cfg.get("lead", 0.4)
marks = {}
for step in cfg["plan"]:
    if isinstance(step, (int, float)):
        t += step
        continue
    if step.startswith("@"):
        marks[step[1:]] = t
        continue
    name, _, tag = step.partition("#")
    m = meta(name)
    segs.append({"file": name, "role": role_of(name), "start": round(t, 3), "dur": round(m["dur"], 3), "words": m["words"]})
    if tag:
        marks[tag] = t
    marks[f"end:{tag or name}"] = t + m["dur"]
    t += m["dur"]
total = t + cfg.get("tail", 1.5)


def seg(name):
    return next(s for s in segs if s["file"] == name and s["start"] >= marks.get("hookEnd", 0))


def word_t(name, startswith):
    s = seg(name)
    w = next(w for w in s["words"] if w["text"].lower().startswith(startswith))
    return s["start"] + w["startMs"] / 1000


ev = cfg["events"]
def resolve(x):
    """Время события: число, метка плана, «реплика+сек», «метка+сек» или «реплика^начало слова»."""
    if isinstance(x, (int, float)):
        return float(x)
    if "^" in x:
        return word_t(*x.split("^"))
    base, _, off = x.partition("+")
    t0 = marks[base] if base in marks else seg(base)["start"]
    return t0 + float(off or 0)
bangs = [round(resolve(x), 3) for x in ev["bangs"]]
rattles = [round(resolve(x), 3) for x in ev["rattles"]]
passes = [round(resolve(x), 3) for x in ev["passes"]]
finale, shot, endCard = resolve(ev["finale"]), resolve(ev["shot"]), resolve(ev["endCard"])
banner_at = resolve(ev["banner"])
clock = [[round(resolve(a), 3), b] for a, b in cfg["clock"]]

tl = {"id": cfg["id"], "title": cfg["title"], "place": cfg["place"], "total": round(total, 3),
      "hookEnd": round(marks["hookEnd"], 3), "finale": round(finale, 3), "shot": round(shot, 3), "endCard": round(endCard, 3),
      "bangs": bangs, "rattles": rattles, "passes": passes, "clock": clock, "segs": segs, "outro": cfg["outro"]}
json.dump(tl, open(f"{OUT}/tl.json", "w", encoding="utf-8"), ensure_ascii=False)
open(f"{OUT}/banner_at.txt", "w").write(f"{banner_at:.2f}\n")

# ───────── звук ─────────
N = int(total * SR) + SR
mix = np.zeros(N)
sfx = np.zeros(N)
tt = np.arange(N) / SR


def load(name, flt):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{V}/{name}.mp3", "-af", flt, "-f", "f32le", "-ac", "1",
                          "-ar", str(SR), "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


FILTERS = {
    "caller": "highpass=f=280,lowpass=f=3600,acompressor=threshold=-22dB:ratio=3,volume=2.2",
    "dispatcher": "highpass=f=180,lowpass=f=6500,volume=1.1",
    "narrator": "volume=1.0",
}
for s in segs:
    a = load(s["file"], FILTERS[s["role"]])
    i = int(s["start"] * SR)
    mix[i:i + len(a)] += a[: N - i]


def lp(x, a):  # однополюсный ФНЧ
    from scipy.signal import lfilter
    return lfilter([a], [1, -(1 - a)], x)


def place(buf, t0, sig, gain=1.0):
    i = int(t0 * SR)
    if i >= N:
        return
    n = min(len(sig), N - i)
    buf[i:i + n] += sig[:n] * gain


def env(n, dec):
    return np.exp(-np.arange(n) / (dec * SR))


def thud(power=1.0):
    n = int(0.6 * SR)
    k = np.arange(n) / SR
    body = np.sin(2 * np.pi * (70 - 30 * k) * k) * env(n, 0.12)
    noise = lp(rng.standard_normal(n), 0.06) * env(n, 0.05) * 3
    return (body * 0.9 + noise) * power


def click():
    n = int(0.05 * SR)
    x = rng.standard_normal(n) - lp(rng.standard_normal(n), 0.2)
    return x * env(n, 0.008) * 0.5


def crash():
    n = int(1.6 * SR)
    x = lp(rng.standard_normal(n), 0.12) * env(n, 0.35) * 2.2
    x[: int(0.3 * SR)] += thud(1.6)[: int(0.3 * SR)]
    crack = (rng.standard_normal(int(0.12 * SR))) * env(int(0.12 * SR), 0.03) * 0.9
    x[: len(crack)] += crack
    return x


def gunshot():
    n = int(1.2 * SR)
    x = lp(rng.standard_normal(n), 0.08) * env(n, 0.18) * 4.0
    x += np.sin(2 * np.pi * 45 * np.arange(n) / SR) * env(n, 0.25) * 1.2
    return x


# фон: гул + «линия» + сердцебиение
drone = (np.sin(2 * np.pi * 55 * tt) * 0.5 + np.sin(2 * np.pi * 82.4 * tt + np.sin(tt * 0.3)) * 0.3) * (0.6 + 0.4 * np.sin(tt * 0.21))
drone *= 0.025 + 0.05 * np.clip((tt - clock[0][0]) / max(1.0, finale - clock[0][0]), 0, 1)
drone[tt >= endCard] *= np.exp(-(tt[tt >= endCard] - endCard) * 1.5)
sfx += drone
line = lp(rng.standard_normal(N), 0.25) - lp(rng.standard_normal(N), 0.02)
line_gain = np.where((tt > marks["hookEnd"]) & (tt < endCard), 0.006, 0.0)
sfx += line * line_gain

hb_from, hb_to = resolve(ev["heartbeat"][0]), resolve(ev["heartbeat"][1])
k = hb_from
while k < hb_to:
    place(sfx, k, thud(0.35))
    place(sfx, k + 0.22, thud(0.25))
    k += 0.82

for b in bangs:
    place(sfx, b, thud(0.9))
for r in rattles:
    for j in range(7):
        place(sfx, r + j * 0.08 + rng.uniform(0, 0.03), click())
place(sfx, finale, crash(), 0.9)
place(sfx, shot, gunshot(), 0.9)
# звон в ушах после выстрела и приглушение всего остального
ring_n = int(2.8 * SR)
place(sfx, shot + 0.05, np.sin(2 * np.pi * 3800 * np.arange(ring_n) / SR) * env(ring_n, 0.9) * 0.05)
duck = np.ones(N)
m = (tt > shot + 0.05) & (tt < shot + 1.6)
duck[m] = 0.35 + 0.65 * (tt[m] - shot) / 1.6
place(sfx, endCard, thud(1.2), 0.8)

full = (mix + sfx * 0.9) * duck
peak = np.max(np.abs(full)) or 1
full = full / peak * 0.89
st = np.stack([full, full], 1).astype(np.float32)
import wave
pcm = (st * 32767).astype(np.int16)
with wave.open(f"{OUT}/mix_raw.wav", "wb") as wv:
    wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes(pcm.tobytes())
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/mix_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.89:level=false", "-c:a", "pcm_s16le",
                "-ar", str(SR), f"{OUT}/mix.wav"], check=True)
os.remove(f"{OUT}/mix_raw.wav")
print(json.dumps({"total": tl["total"], "hookEnd": tl["hookEnd"], "banner_at": round(banner_at, 2), "finale": tl["finale"],
                  "shot": tl["shot"], "endCard": tl["endCard"], "bangs": bangs, "rattles": rattles, "passes": passes}, ensure_ascii=False))
