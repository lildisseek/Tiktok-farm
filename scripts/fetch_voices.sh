#!/usr/bin/env bash
# Скачивает русские голоса Piper (датасеты CC0, подходят для коммерческого использования).
set -euo pipefail
DIR="${PIPER_DIR:-models/piper}"
mkdir -p "$DIR"
for v in ruslan dmitri denis irina; do
  for ext in onnx onnx.json; do
    f="$DIR/ru_RU-$v-medium.$ext"
    [ -s "$f" ] && continue
    curl -sfL --retry 3 -o "$f" \
      "https://huggingface.co/rhasspy/piper-voices/resolve/main/ru/ru_RU/$v/medium/ru_RU-$v-medium.$ext"
  done
done
ls -la "$DIR"

# Vosk TTS (Apache-2.0), мужские голоса 3 и 4
VDIR="${VOSK_DIR:-models/vosk}"
mkdir -p "$VDIR"
if [ ! -d "$VDIR/vosk-model-tts-ru-0.7-multi" ]; then
  curl -sfL --retry 3 -o /tmp/vosk.zip https://alphacephei.com/vosk/models/vosk-model-tts-ru-0.7-multi.zip
  unzip -q /tmp/vosk.zip -d "$VDIR" && rm /tmp/vosk.zip
fi
ls "$VDIR"
