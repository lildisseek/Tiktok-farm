#!/usr/bin/env python3
"""Озвучка реплик через ElevenLabs API — только text-to-speech (картинки, музыку и видео здесь не генерируем).

Ключ берётся из переменной ELEVENLABS_API_KEY (секрет GitHub). В код и в логи ключ не попадает.

Вход — JSON-список реплик:
  [{"file": "1-dispetcher", "voice": "<voice_id>", "text": "Девять-один-один, что случилось?"}, ...]
  необязательно в каждой реплике: "model" (по умолчанию ELEVEN_MODEL или eleven_v4)
Выход — <outdir>/<file>.mp3. Уже готовые файлы не перегенерирует, чтобы не тратить кредиты дважды.

  python3 scripts/tts_eleven.py lines.json out/voice          # озвучить
  python3 scripts/tts_eleven.py lines.json out/voice --dry    # только посчитать символы и кредиты
"""
import argparse
import json
import os
import sys

import requests

API = "https://api.elevenlabs.io/v1"
DEFAULT_MODEL = os.environ.get("ELEVEN_MODEL") or "eleven_v4"


def log(*a):
    print("[tts]", *a, file=sys.stderr, flush=True)


def speak(text: str, voice: str, model: str, dest: str):
    key = (os.environ.get("ELEVENLABS_API_KEY") or "").strip()
    if not key:
        sys.exit("ELEVENLABS_API_KEY не задан (Settings → Secrets and variables → Actions)")
    r = requests.post(f"{API}/text-to-speech/{voice}", params={"output_format": "mp3_44100_128"},
                      headers={"xi-api-key": key, "content-type": "application/json"},
                      json={"text": text, "model_id": model}, timeout=180)
    if r.status_code != 200:
        msg = r.text[:300]
        if r.status_code == 401 and "quota" in msg.lower():
            msg = "закончились кредиты ElevenLabs"
        raise RuntimeError(f"ElevenLabs {r.status_code}: {msg}")
    tmp = dest + ".part"
    with open(tmp, "wb") as fh:
        fh.write(r.content)
    os.replace(tmp, dest)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lines")
    ap.add_argument("outdir")
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    lines = json.load(open(a.lines, encoding="utf-8"))
    os.makedirs(a.outdir, exist_ok=True)
    todo = [x for x in lines if not os.path.exists(os.path.join(a.outdir, f"{x['file']}.mp3"))]
    chars = sum(len(x["text"]) for x in todo)
    log(f"реплик: {len(lines)}, озвучить: {len(todo)}, символов: {chars} (≈{chars} кредитов на eleven_v4/v3/multilingual, ≈{chars // 2} на flash)")
    if a.dry:
        return
    for x in todo:
        dest = os.path.join(a.outdir, f"{x['file']}.mp3")
        speak(x["text"], x["voice"], x.get("model") or DEFAULT_MODEL, dest)
        log(f"готово: {x['file']}.mp3")


if __name__ == "__main__":
    main()
