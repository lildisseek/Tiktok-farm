#!/usr/bin/env python3
"""Озвучка реплик через ElevenLabs API — только text-to-speech (картинки, музыку и видео здесь не генерируем).

Ключ берётся из переменной ELEVENLABS_API_KEY (секрет GitHub). В код и в логи ключ не попадает.

Вход — JSON-список реплик:
  [{"file": "1-dispetcher", "voice": "<voice_id>" | ["<id>", "<запасной id>"], "text": "...", "model": "eleven_v3"}]
  voice — один id или список: если голоса нет в аккаунте, берётся следующий (неудачная попытка кредитов не стоит).
  model — по умолчанию ELEVEN_MODEL или eleven_v4. Теги вроде [whispers] понимает eleven_v3.
Выход — <outdir>/<file>.mp3 и <outdir>/<file>.json (длительность и таймкоды слов для субтитров).
Уже готовые файлы не перегенерирует, чтобы не тратить кредиты дважды.

  python3 scripts/tts_eleven.py lines.json out/voice          # озвучить
  python3 scripts/tts_eleven.py lines.json out/voice --dry    # только посчитать символы и кредиты
"""
import argparse
import base64
import json
import os
import re
import sys

import requests

API = "https://api.elevenlabs.io/v1"
DEFAULT_MODEL = os.environ.get("ELEVEN_MODEL") or "eleven_v4"
TAG = re.compile(r"\[[^\]]*\]")


def log(*a):
    print("[tts]", *a, file=sys.stderr, flush=True)


def words_from(al: dict) -> list[dict]:
    """Посимвольные таймкоды ElevenLabs → слова (теги [..] выкидываются)."""
    chars, st, en = al.get("characters") or [], al.get("character_start_times_seconds") or [], al.get("character_end_times_seconds") or []
    out, cur, s0, depth = [], "", None, 0
    for c, a, b in zip(chars, st, en):
        if c == "[":
            depth += 1
        if depth or c == "]":
            depth = max(0, depth - (c == "]"))
            continue
        if c.isspace():
            if cur.strip():
                out.append({"text": cur.strip(), "startMs": round(s0 * 1000), "endMs": round(last * 1000)})
            cur, s0 = "", None
            continue
        if s0 is None:
            s0 = a
        cur += c
        last = b
    if cur.strip():
        out.append({"text": cur.strip(), "startMs": round(s0 * 1000), "endMs": round(last * 1000)})
    return out


def speak(text: str, voices, model: str, dest: str):
    key = (os.environ.get("ELEVENLABS_API_KEY") or "").strip()
    if not key:
        sys.exit("ELEVENLABS_API_KEY не задан (Settings → Secrets and variables → Actions)")
    voices = voices if isinstance(voices, list) else [voices]
    last_err = ""
    for voice in voices:
        r = requests.post(f"{API}/text-to-speech/{voice}/with-timestamps",
                          params={"output_format": "mp3_44100_128"},
                          headers={"xi-api-key": key, "content-type": "application/json"},
                          json={"text": text, "model_id": model}, timeout=240)
        if r.status_code == 200:
            j = r.json()
            tmp = dest + ".part"
            with open(tmp, "wb") as fh:
                fh.write(base64.b64decode(j["audio_base64"]))
            os.replace(tmp, dest)
            al = j.get("alignment") or {}
            ends = al.get("character_end_times_seconds") or [0]
            meta = {"voice": voice, "model": model, "dur": round(max(ends), 3), "words": words_from(al)}
            json.dump(meta, open(dest[:-4] + ".json", "w", encoding="utf-8"), ensure_ascii=False)
            return voice
        last_err = f"{r.status_code}: {r.text[:200]}"
        if r.status_code in (400, 404) and "voice" in r.text.lower():
            log(f"голос {voice} недоступен в этом аккаунте — пробую следующий")
            continue
        break
    if "quota" in last_err.lower():
        last_err = "закончились кредиты ElevenLabs"
    raise RuntimeError(f"ElevenLabs {last_err}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lines")
    ap.add_argument("outdir")
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    lines = json.load(open(a.lines, encoding="utf-8"))
    os.makedirs(a.outdir, exist_ok=True)
    todo = [x for x in lines if x.get("text") and not os.path.exists(os.path.join(a.outdir, f"{x['file']}.mp3"))]
    chars = sum(len(TAG.sub("", x["text"])) for x in todo)
    log(f"реплик: {len(lines)}, озвучить: {len(todo)}, символов: {chars} (≈{chars} кредитов, на flash ≈{chars // 2})")
    if a.dry:
        return
    failed = []
    for x in todo:
        dest = os.path.join(a.outdir, f"{x['file']}.mp3")
        try:
            v = speak(x["text"], x["voice"], x.get("model") or DEFAULT_MODEL, dest)
        except RuntimeError as e:  # одна неудачная реплика не должна останавливать остальные
            log(f"НЕ озвучено: {x['file']} — {e}")
            failed.append(x["file"])
            if "кредиты" in str(e):
                break
            continue
        log(f"готово: {x['file']}.mp3 (голос {v})")
    if failed:
        sys.exit(f"не озвучено: {', '.join(failed)}")


if __name__ == "__main__":
    main()
