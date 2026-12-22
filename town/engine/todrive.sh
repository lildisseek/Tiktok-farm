#!/bin/bash
# todrive.sh номер(07) "Название" видео обложка — временная ветка drop/… → папка «TikTok/В этом городе» на Диске; ничего не публикует
set -e
N=$1;T=$2;V=$(realpath "$3");C=$(realpath "$4");D=$(date +%F);W=/tmp/drop_$N;cd /home/claude/tiktok-farm;git fetch -q origin main;git worktree remove --force $W 2>/dev/null||true;git branch -D drop/town-e$N 2>/dev/null||true
git worktree add -q -b drop/town-e$N $W origin/main;cd $W;mkdir -p drop;cp "$V" "drop/$D town_e$N $T.mp4";cp "$C" "drop/$D town_e$N $T обложка.jpg";git add -f drop;git commit -qm "На Диск: $T";git push -q origin drop/town-e$N 2>&1 | grep -v remote||true
cd /home/claude/tiktok-farm;git worktree remove --force $W;git branch -D drop/town-e$N >/dev/null;sleep 6;curl -s "https://api.github.com/repos/lildisseek/Tiktok-farm/actions/workflows/drive-drop.yml/runs?per_page=1" | python3 -c "import json,sys;r=json.load(sys.stdin)['workflow_runs'][0];print(r['id'],r['status'],r['head_branch'],r['created_at'])"
