#!/bin/bash
# cardgpt.sh номер(07) "Название" видео обложка "подпись" id_видео_на_Диске[,id2] — карточка серии, которую положил на Диск ChatGPT. Не публикует: публикация только по 👍 владельца.
# id нужен, чтобы реакция 👎 убрала с Диска именно этот файл (без id бот ищет его по названию и номеру серии).
set -e
[ -n "$5" ] || { echo "пустая подпись — не отправляю"; exit 1; }
N=$1;T=$2;V=$(realpath "$3");C=$(realpath "$4");CAP=$5;W=/tmp/cardg_$N;cd /home/claude/tiktok-farm;git fetch -q origin main;git worktree remove --force $W 2>/dev/null||true;git branch -D card/town-ep$N 2>/dev/null||true
git worktree add -q -b card/town-ep$N $W origin/main;cd $W;mkdir -p card;cp "$V" card/video.mp4;cp "$C" card/cover.jpg
T="$T" N="$N" CAP="$CAP" IDS="$6" python3 -c "
import json,os;n=int(os.environ['N']);t=os.environ['T'];json.dump(dict(id=f'town_ep{n:02d}',title=f'{t} — серия {n}',caption=os.environ['CAP'],lines=[f'📺 В этом городе · серия {n} (баннер уже внутри)'],drive_ids=[x for x in os.environ['IDS'].split(',') if x]),open('card/meta.json','w'),ensure_ascii=False,indent=1)"
git add -f card;git commit -qm "card: $T, серия $((10#$N)) → «Описание»";git push -q origin card/town-ep$N 2>&1 | grep -v remote||true
cd /home/claude/tiktok-farm;git worktree remove --force $W;git branch -D card/town-ep$N >/dev/null;sleep 5;curl -s "https://api.github.com/repos/lildisseek/Tiktok-farm/actions/workflows/tg-card.yml/runs?per_page=1" | python3 -c "import json,sys;r=json.load(sys.stdin)['workflow_runs'][0];print(r['id'],r['status'],r['head_branch'])"
