#!/usr/bin/env python3
"""Музыка и звуковые эффекты через ElevenLabs API (Music и Sound Effects).

Ключ — переменная ELEVENLABS_API_KEY (секрет GitHub), в код и логи не попадает.

Вход — JSON-список:
  [{"file": "b1-music", "kind": "music", "prompt": "...", "duration": 8},
   {"file": "slap", "kind": "sfx", "prompt": "...", "duration": 1.0, "influence": 0.4}]
  kind: music | sfx. duration — секунды (sfx 0.5–30, music от 3 с). Музыка всегда инструментальная.
Выход — <outdir>/<file>.mp3. Готовые файлы не перегенерируются (кредиты не тратятся дважды).

  python3 scripts/eleven_audio.py audio.json out/audio
"""
import argparse
import json
import os
import sys

import requests

API = "https://api.elevenlabs.io/v1"
SFX_MODELS = ["eleven_text_to_sound_v3", "eleven_text_to_sound_v2", None]
MUSIC_MODELS = ["music_v2", "music_v1", None]


def log(*a):
    print("[audio]", *a, file=sys.stderr, flush=True)


def call(url, body, models):
    key = (os.environ.get("ELEVENLABS_API_KEY") or "").strip()
    if not key:
        sys.exit("ELEVENLABS_API_KEY не задан")
    last = ""
    for m in models:
        b = dict(body)
        if m:
            b["model_id"] = m
        r = requests.post(url, params={"output_format": "mp3_44100_128"},
                          headers={"xi-api-key": key, "content-type": "application/json"}, json=b, timeout=600)
        if r.status_code == 200 and r.content[:3] in (b"ID3", b"\xff\xfb", b"\xff\xf3", b"\xff\xf2") or (r.status_code == 200 and "audio" in r.headers.get("content-type", "")):
            return r.content, m
        last = f"{r.status_code}: {r.text[:300]}"
        if r.status_code in (400, 404, 422) and "model" in r.text.lower():
            log(f"модель {m} не подошла — пробую следующую ({last[:120]})")
            continue
        break
    raise RuntimeError(f"ElevenLabs {last}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("items")
    ap.add_argument("outdir")
    a = ap.parse_args()
    items = json.load(open(a.items, encoding="utf-8"))
    os.makedirs(a.outdir, exist_ok=True)
    fails = 0
    for x in items:
        dest = os.path.join(a.outdir, f"{x['file']}.mp3")
        if os.path.exists(dest):
            continue
        try:
            if x["kind"] == "music":
                body = {"prompt": x["prompt"], "music_length_ms": int(float(x.get("duration", 8)) * 1000), "force_instrumental": True}
                data, m = call(f"{API}/music", body, MUSIC_MODELS)
            else:
                body = {"text": x["prompt"], "duration_seconds": float(x.get("duration", 1.0)), "prompt_influence": float(x.get("influence", 0.4))}
                data, m = call(f"{API}/sound-generation", body, SFX_MODELS)
        except Exception as e:  # одна неудача не должна терять остальные файлы
            fails += 1
            log(f"ошибка {x['file']}: {e}")
            continue
        with open(dest + ".part", "wb") as fh:
            fh.write(data)
        os.replace(dest + ".part", dest)
        log(f"готово: {x['file']}.mp3 ({x['kind']}, модель {m or 'по умолчанию'}, {len(data) // 1024} КБ)")
    if fails:
        sys.exit(f"не получилось: {fails}")


if __name__ == "__main__":
    main()
