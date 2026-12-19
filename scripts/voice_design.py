#!/usr/bin/env python3
"""Пробы нового голоса через ElevenLabs Voice Design (только голос, без картинок).

Вход — <dir>/design.json: [{"name": "boy-a", "description": "...", "text": "русский текст 100–1000 символов"}]
Выход — <dir>/design/<name>-<n>.mp3 и <dir>/design/previews.json (generated_voice_id каждой пробы).
Голос в аккаунт НЕ сохраняется: это делается отдельно, когда выбрана проба (--save <generated_voice_id> <имя>).
Ключ — ELEVENLABS_API_KEY (секрет GitHub), в логи не попадает.
"""
import base64, json, os, sys
import requests

API = "https://api.elevenlabs.io/v1"
KEY = (os.environ.get("ELEVENLABS_API_KEY") or "").strip()
H = {"xi-api-key": KEY, "content-type": "application/json"}


def log(*a):
    print("[voice]", *a, file=sys.stderr, flush=True)


def design(desc, text):
    last = ""
    for url, body in (
        (f"{API}/text-to-voice/design", {"voice_description": desc, "text": text, "model_id": "eleven_ttv_v3"}),
        (f"{API}/text-to-voice/design", {"voice_description": desc, "text": text, "model_id": "eleven_multilingual_ttv_v2"}),
        (f"{API}/text-to-voice/create-previews", {"voice_description": desc, "text": text}),
    ):
        r = requests.post(url, headers=H, json=body, timeout=300)
        if r.status_code == 200:
            return r.json().get("previews") or [], body.get("model_id", "create-previews")
        last = f"{r.status_code}: {r.text[:300]}"
        log("не вышло:", url.rsplit("/", 1)[-1], body.get("model_id", ""), last[:160])
        if r.status_code == 401:
            break
    raise RuntimeError(last)


def main():
    if not KEY:
        sys.exit("ELEVENLABS_API_KEY не задан")
    if sys.argv[1] == "--save":
        gid, name = sys.argv[2], sys.argv[3]
        r = requests.post(f"{API}/text-to-voice", headers=H, json={"voice_name": name, "voice_description": name, "generated_voice_id": gid}, timeout=120)
        r.raise_for_status()
        print("voice_id", r.json().get("voice_id"))
        return
    d = sys.argv[1]
    out = os.path.join(d, "design")
    os.makedirs(out, exist_ok=True)
    meta_p = os.path.join(out, "previews.json")
    meta = json.load(open(meta_p, encoding="utf-8")) if os.path.exists(meta_p) else []
    done = {m["name"] for m in meta}
    failed = 0
    for x in json.load(open(os.path.join(d, "design.json"), encoding="utf-8")):
        if x["name"] in done:
            continue
        try:
            previews, model = design(x["description"], x["text"])
        except RuntimeError as e:
            log(f"{x['name']}: {e}")
            failed += 1
            continue
        for i, p in enumerate(previews, 1):
            f = f"{x['name']}-{i}.mp3"
            open(os.path.join(out, f), "wb").write(base64.b64decode(p["audio_base_64"]))
            meta.append({"name": x["name"], "file": f, "generated_voice_id": p.get("generated_voice_id"), "model": model,
                         "duration": p.get("duration_secs"), "description": x["description"]})
            log("готово:", f)
        json.dump(meta, open(meta_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if failed:
        sys.exit(f"не получилось: {failed}")


if __name__ == "__main__":
    main()
