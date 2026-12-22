#!/bin/bash
# card.sh номер(07) "Название" видео обложка "подпись" [видео_без_субтитров] — карточка в «📝 Описание» фермы (видео, обложка, текст). Не публикует: публикация только по 👍 владельца.
set -e
[ -n "$5" ] || { echo "пустая подпись — не отправляю"; exit 1; }
N=$1;T=$2;V=$(realpath "$3");C=$(realpath "$4");CAP=$5;NS=${6:+$(realpath "$6")};W=/tmp/card_$N;cd /home/claude/tiktok-farm;git fetch -q origin main;git worktree remove --force $W 2>/dev/null||true;git branch -D card/town-e$N 2>/dev/null||true
git worktree add -q -b card/town-e$N $W origin/main;cd $W;mkdir -p card;cp "$V" card/video.mp4;cp "$C" card/cover.jpg;[ -z "$NS" ] || cp "$NS" card/video_nosub.mp4
T="$T" N="$N" CAP="$CAP" python3 -c "
import json,os;n=int(os.environ['N']);t=os.environ['T'];json.dump(dict(id=f'town_e{n:02d}',title=f'{t} — серия {n}',caption=os.environ['CAP'],lines=[f'📺 В этом городе · серия {n}'],has_banner=False),open('card/meta.json','w'),ensure_ascii=False,indent=1)"
git add -f card;git commit -qm "card: $T, серия $((10#$N)) → «Описание»";git push -q origin card/town-e$N 2>&1 | grep -v remote||true
cd /home/claude/tiktok-farm;git worktree remove --force $W;git branch -D card/town-e$N >/dev/null;sleep 5;curl -s "https://api.github.com/repos/lildisseek/Tiktok-farm/actions/workflows/tg-card.yml/runs?per_page=1" | python3 -c "import json,sys;r=json.load(sys.stdin)['workflow_runs'][0];print(r['id'],r['status'],r['head_branch'])"
