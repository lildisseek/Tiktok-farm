#!/bin/bash
# amb.sh — скачать записи природы в amb/ (в репозиторий их не кладём: лицензия Pixabay не разрешает раздавать файлы отдельно)
cd "$(dirname "$0")"
U=https://raw.githubusercontent.com/remvze/moodist/main/public/sounds
python3 - <<'Q' | while read f; do [ -f "amb/$f.mp3" ] || { mkdir -p "amb/$(dirname "$f")"; curl -sf -o "amb/$f.mp3" "$U/$f.mp3" || echo "нет $f"; }; done
import re
s = open("snd.py", encoding="utf-8").read()
print("\n".join(sorted(set(re.findall(r'"((?:animals|nature|places|rain|things|transport)/[\w-]+)"', s)))))
Q
