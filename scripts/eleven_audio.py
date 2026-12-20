#!/usr/bin/env python3
"""Музыка и звуковые эффекты через ElevenLabs API (Music и Sound Effects).

Ключ — переменная ELEVENLABS_API_KEY (секрет GitHub), в код и логи не попадает.

Вход — JSON-список:
  [{"file": "b1-music", "kind": "music", "prompt": "...", "duration": 8},
   {"file": "slap", "kind": "sfx", "prompt": "...", "duration": 1.0, "influence": 0.4}]
  kind: music | sfx | song. duration — секунды (sfx 0.5–30, music от 3 с). kind=music — всегда инструментал.
  kind=song — песня с вокалом по плану композиции (Eleven Music v2.5): {"file", "kind": "song", "plan": {"chunks": [...]},
  "seed"?: int, "model"?: "music_v2_5"}; рядом сохраняется <file>.json — метаданные и тайминги слов.
  kind=stems — разделить готовый файл из <outdir> на дорожки: {"file", "kind": "stems", "src": "song.mp3",
  "variation"?: "two_stems_v1"|"six_stems_v1"}; выход — <outdir>/<file>-<дорожка>.mp3.
  kind=stt — распознать файл из <outdir> с таймингами букв: {"file", "kind": "stt", "src": "x.mp3", "lang"?: "ru"}; выход — <outdir>/<file>.json.
Выход — <outdir>/<file>.mp3. Готовые файлы не перегенерируются (кредиты не тратятся дважды).

  python3 scripts/eleven_audio.py audio.json out/audio
"""
import argparse
import email.parser
import email.policy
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
    k = key()
    last = ""
    for m in models:
        b = dict(body)
        if m:
            b["model_id"] = m
        r = requests.post(url, params={"output_format": "mp3_44100_128"},
                          headers={"xi-api-key": k, "content-type": "application/json"}, json=b, timeout=600)
        if r.status_code == 200 and r.content[:3] in (b"ID3", b"\xff\xfb", b"\xff\xf3", b"\xff\xf2") or (r.status_code == 200 and "audio" in r.headers.get("content-type", "")):
            return r.content, m
        last = f"{r.status_code}: {r.text[:300]}"
        if r.status_code in (400, 404, 422) and "model" in r.text.lower():
            log(f"модель {m} не подошла — пробую следующую ({last[:120]})")
            continue
        break
    raise RuntimeError(f"ElevenLabs {last}")


def key():
    k = (os.environ.get("ELEVENLABS_API_KEY") or "").strip()
    if not k:
        sys.exit("ELEVENLABS_API_KEY не задан")
    return k


def credits(tag):
    """остаток кредитов (если ключу разрешено читать подписку) — только числа, без ключа"""
    try:
        r = requests.get(f"{API}/user/subscription", headers={"xi-api-key": key()}, timeout=30)
        if r.status_code == 200:
            j = r.json()
            log(f"кредиты {tag}: использовано {j.get('character_count')} из {j.get('character_limit')}")
        else:
            log(f"кредиты {tag}: нет доступа ({r.status_code})")
    except Exception as e:
        log(f"кредиты {tag}: {e}")


def song(x):
    """песня с вокалом: /v1/music/detailed отдаёт multipart (JSON-метаданные + аудио)"""
    body = {"composition_plan": x["plan"], "model_id": x.get("model", "music_v2_5"), "with_timestamps": True}
    if "seed" in x:
        body["seed"] = int(x["seed"])
    r = requests.post(f"{API}/music/detailed", params={"output_format": "mp3_48000_192"},
                      headers={"xi-api-key": key(), "content-type": "application/json"}, json=body, timeout=900)
    if r.status_code != 200:
        raise RuntimeError(f"ElevenLabs {r.status_code}: {r.text[:400]}")
    ctype = r.headers.get("content-type", "")
    audio, meta = None, {}
    if "multipart" in ctype:
        msg = email.parser.BytesParser(policy=email.policy.default).parsebytes(
            b"Content-Type: " + ctype.encode() + b"\r\n\r\n" + r.content)
        for part in msg.iter_parts():
            pt = part.get_content_type()
            data = part.get_payload(decode=True) or b""
            if "json" in pt:
                try:
                    meta.update(json.loads(data.decode("utf-8")))
                except Exception:
                    meta.setdefault("_raw", []).append(data.decode("utf-8", "replace")[:20000])
            elif "audio" in pt or data[:3] in (b"ID3", b"\xff\xfb", b"\xff\xf3"):
                audio = data
    elif "json" in ctype:
        import base64
        j = r.json()
        audio = base64.b64decode(j.pop("audio_base64", j.pop("audio", "")) or b"")
        meta = j
    else:
        audio = r.content
    if not audio:
        raise RuntimeError(f"в ответе нет аудио (content-type {ctype})")
    meta["_song_id"] = r.headers.get("song-id") or r.headers.get("x-song-id")
    log(f"песня: ключи метаданных {sorted(meta.keys())}")
    return audio, meta


def stems(x, outdir):
    """разделение на дорожки (вокал / инструментал): ответ — zip"""
    import io
    import zipfile
    src = os.path.join(outdir, x["src"])
    last = ""
    for fmt in ("mp3_44100_192", "mp3_44100_128"):
        with open(src, "rb") as fh:
            r = requests.post(f"{API}/music/stem-separation", params={"output_format": fmt}, headers={"xi-api-key": key()},
                              files={"file": (os.path.basename(src), fh, "audio/mpeg")},
                              data={"stem_variation_id": x.get("variation", "two_stems_v1")}, timeout=900)
        if r.status_code == 200:
            z = zipfile.ZipFile(io.BytesIO(r.content))
            names = []
            for n in z.namelist():
                if n.endswith("/"):
                    continue
                stem = os.path.splitext(os.path.basename(n))[0].lower().replace(" ", "_")
                dest = os.path.join(outdir, f"{x['file']}-{stem}{os.path.splitext(n)[1] or '.mp3'}")
                with open(dest, "wb") as fh:
                    fh.write(z.read(n))
                names.append(os.path.basename(dest))
            return names, fmt
        last = f"{r.status_code}: {r.text[:300]}"
        if r.status_code not in (400, 403, 422):
            break
    raise RuntimeError(f"ElevenLabs stems {last}")


def stt(x, outdir):
    src = os.path.join(outdir, x["src"])
    last = ""
    for model in ("scribe_v2", "scribe_v1"):
        with open(src, "rb") as fh:
            r = requests.post(f"{API}/speech-to-text", headers={"xi-api-key": key()},
                              files={"file": (os.path.basename(src), fh, "audio/mpeg")},
                              data={"model_id": model, "language_code": x.get("lang", "ru"), "timestamps_granularity": "character",
                                    "tag_audio_events": "false"}, timeout=600)
        if r.status_code == 200:
            return r.json(), model
        last = f"{r.status_code}: {r.text[:300]}"
        if r.status_code not in (400, 404, 422):
            break
    raise RuntimeError(f"ElevenLabs stt {last}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("items")
    ap.add_argument("outdir")
    a = ap.parse_args()
    items = json.load(open(a.items, encoding="utf-8"))
    os.makedirs(a.outdir, exist_ok=True)
    fails = 0
    credits("до")
    for x in items:
        dest = os.path.join(a.outdir, f"{x['file']}.mp3")
        if x["kind"] == "stt":
            out = os.path.join(a.outdir, f"{x['file']}.json")
            if os.path.exists(out):
                continue
            try:
                j, model = stt(x, a.outdir)
                with open(out, "w", encoding="utf-8") as fh:
                    json.dump(j, fh, ensure_ascii=False, indent=1)
                log(f"готово: распознавание {x['src']} ({model}): {j.get('text', '')[:120]}")
            except Exception as e:
                fails += 1
                log(f"ошибка {x['file']}: {e}")
            continue
        if x["kind"] == "stems":
            if any(f.startswith(x["file"] + "-") for f in os.listdir(a.outdir)):
                continue
            try:
                names, fmt = stems(x, a.outdir)
                log(f"готово: дорожки {x['src']} -> {names} ({fmt})")
            except Exception as e:
                fails += 1
                log(f"ошибка {x['file']}: {e}")
            continue
        if os.path.exists(dest):
            continue
        try:
            meta = None
            m = None
            if x["kind"] == "song":
                data, meta = song(x)
                m = x.get("model", "music_v2_5")
            elif x["kind"] == "music":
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
        if meta is not None:
            with open(os.path.join(a.outdir, f"{x['file']}.json"), "w", encoding="utf-8") as fh:
                json.dump(meta, fh, ensure_ascii=False, indent=1)
        log(f"готово: {x['file']}.mp3 ({x['kind']}, модель {m or 'по умолчанию'}, {len(data) // 1024} КБ)")
    credits("после")
    if fails:
        sys.exit(f"не получилось: {fails}")


if __name__ == "__main__":
    main()
