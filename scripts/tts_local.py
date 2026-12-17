#!/usr/bin/env python3
"""
Локальная озвучка без платных сервисов.
  Piper (офлайн-синтез, русские голоса) -> FFmpeg (высота голоса, громкость, mp3) ->
  Whisper (faster-whisper) -> время каждого слова для субтитров и рта персонажа.

Вход: путь к JSON-файлу со списком заданий
  [{"name": "ep_001_00_cat", "text": "...", "model": "ru_RU-ruslan-medium",
    "pitch": 1.18, "speed": 1.0}]
Выход на каждое задание: public/audio/<name>.mp3 и public/audio/<name>.json
  {"text", "voice", "dur", "words": [{"text", "start", "end"}]}
"""
import json
import os
import re
import subprocess
import sys
import tempfile

import numpy as np

MODELS = os.environ.get("PIPER_DIR", "models/piper")
VOSK_DIR = os.environ.get("VOSK_DIR", "models/vosk")
_vosk = {}


_U = ["ноль", "один", "два", "три", "четыре", "пять", "шесть", "семь", "восемь", "девять", "десять",
      "одиннадцать", "двенадцать", "тринадцать", "четырнадцать", "пятнадцать", "шестнадцать",
      "семнадцать", "восемнадцать", "девятнадцать"]
_T = ["", "", "двадцать", "тридцать", "сорок", "пятьдесят", "шестьдесят", "семьдесят", "восемьдесят", "девяносто"]
_H = ["", "сто", "двести", "триста", "четыреста", "пятьсот", "шестьсот", "семьсот", "восемьсот", "девятьсот"]


def num_ru(n: int) -> str:
    """Число словами (Vosk не читает цифры: в его словаре фонем их нет)."""
    if n < 20:
        return _U[n]
    if n < 100:
        return _T[n // 10] + ("" if n % 10 == 0 else " " + _U[n % 10])
    if n < 1000:
        return _H[n // 100] + ("" if n % 100 == 0 else " " + num_ru(n % 100))
    if n < 10000:
        th, rest = divmod(n, 1000)
        w = {1: "одна тысяча", 2: "две тысячи", 3: "три тысячи", 4: "четыре тысячи"}.get(th, num_ru(th) + " тысяч")
        return w + ("" if rest == 0 else " " + num_ru(rest))
    return " ".join(_U[int(c)] for c in str(n))  # длинные числа — по цифрам


def _time_ru(m) -> str:
    h, mm = int(m.group(1)), m.group(2)
    tail = "ноль ноль" if mm == "00" else ("ноль " + _U[int(mm)] if mm[0] == "0" else num_ru(int(mm)))
    return f"{num_ru(h)} {tail}"


def clean_for_tts(text):
    """Символы, которых нет в словаре фонем Vosk: цифры, многоточие, кавычки, длинные тире."""
    t = re.sub(r"\b(\d{1,2}):(\d{2})\b", _time_ru, text)
    t = re.sub(r"\d+", lambda m: num_ru(int(m.group())), t)
    t = t.replace("…", "...").replace("—", ",").replace("–", ",")
    t = re.sub(r"[«»\"„“”()]", "", t)
    return re.sub(r"\s+", " ", t).strip()


def synth_vosk(job, wav):
    """Vosk TTS (Apache-2.0): мужские голоса speaker 3 и 4, ударения из словаря модели."""
    from vosk_tts import Model, Synth
    path = os.path.join(VOSK_DIR, job["model"])
    if not os.path.isdir(path):
        sys.exit(f"Нет модели {path}. Запусти scripts/fetch_voices.sh")
    if path not in _vosk:
        _vosk[path] = Synth(Model(model_path=path))
    _vosk[path].synth(clean_for_tts(job["text"]), wav, speaker_id=int(job.get("speaker", 4)),
                      speech_rate=float(job.get("speed", 1.0)))
OUT = "public/audio"
WHISPER = os.environ.get("WHISPER_MODEL", "base")


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, **kw)


def duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], text=True)
    return float(out.stdout.strip())


def synth(job, wav):
    if job.get("engine") == "vosk":
        return synth_vosk(job, wav)
    model = os.path.join(MODELS, job["model"] + ".onnx")
    if not os.path.exists(model):
        sys.exit(f"Нет модели голоса {model}. Запусти scripts/fetch_voices.sh")
    # length_scale > 1 — медленнее. speed 1.1 = на 10% быстрее.
    run(["piper", "-m", model, "-f", wav, "--length-scale", str(1 / float(job.get("speed", 1.0))),
         "--sentence-silence", "0.15"], input=job["text"].encode("utf-8"))


def post(job, wav, mp3):
    p = float(job.get("pitch", 1.0))
    sr = 22050  # частота Piper medium и Vosk
    chain = []
    if abs(p - 1.0) > 1e-3:
        # выше/ниже тон без изменения темпа
        chain += [f"asetrate={int(sr * p)}", f"aresample={sr}", f"atempo={1 / p:.5f}"]
    chain += ["silenceremove=start_periods=1:start_threshold=-50dB",  # срезать тишину в начале
              "areverse", "silenceremove=start_periods=1:start_threshold=-50dB", "areverse",
              "loudnorm=I=-16:TP=-1.5:LRA=11", "aresample=44100"]
    run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-af", ",".join(chain),
         "-ac", "2", "-c:a", "libmp3lame", "-b:a", "160k", mp3])


def load_16k(path):
    raw = run(["ffmpeg", "-v", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"]).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0


def align(text, wwords, dur):
    """Время слов из Whisper переносим на наш текст (Whisper может ошибиться в написании, но не во времени)."""
    ours = [w for w in text.split() if re.search(r"\w", w)]  # «—» и прочие знаки не слова
    if wwords and len(wwords) == len(ours):
        return [{"text": t, "start": round(w[0], 3), "end": round(w[1], 3)} for t, w in zip(ours, wwords)]
    # Количество слов не совпало — делим отрезок речи пропорционально числу гласных.
    start = wwords[0][0] if wwords else 0.0
    end = wwords[-1][1] if wwords else dur
    weights = [max(1, len(re.findall(r"[аеёиоуыэюяaeiouy]", t.lower()))) for t in ours]
    total = sum(weights)
    res, cur = [], start
    for t, wgt in zip(ours, weights):
        d = (end - start) * wgt / total
        res.append({"text": t, "start": round(cur, 3), "end": round(cur + d * 0.92, 3)})
        cur += d
    return res


def main():
    jobs = json.load(open(sys.argv[1], encoding="utf-8"))
    if not jobs:
        return
    os.makedirs(OUT, exist_ok=True)
    from faster_whisper import WhisperModel
    wm = WhisperModel(WHISPER, device="cpu", compute_type="int8")

    with tempfile.TemporaryDirectory() as tmp:
        for job in jobs:
            wav = os.path.join(tmp, job["name"] + ".wav")
            mp3 = os.path.join(OUT, job["name"] + ".mp3")
            synth(job, wav)
            post(job, wav, mp3)
            segs, _ = wm.transcribe(load_16k(mp3), language="ru", word_timestamps=True,
                                    initial_prompt=job["text"])
            wwords = [(w.start, w.end) for s in segs for w in (s.words or [])]
            dur = duration(mp3)
            data = {
                "text": job["text"],
                "voice": job["voiceKey"],
                "dur": dur,
                "words": align(job["text"], wwords, dur),
            }
            json.dump(data, open(os.path.join(OUT, job["name"] + ".json"), "w", encoding="utf-8"),
                      ensure_ascii=False, indent=2)
            print(f'tts {job["name"]}: {dur:.2f}s, слов {len(data["words"])}', flush=True)


if __name__ == "__main__":
    main()
