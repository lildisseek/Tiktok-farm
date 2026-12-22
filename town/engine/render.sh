#!/bin/bash
# render.sh папка_серии файл.blend слаг(e07-ne-tancuj) имя(town-e07) [первый последний] — залить сцену и исходники, запустить рендер на GitHub, напечатать номер запуска
set -e
EP=$1;BL=$2;SL=$3;NM=$4;cd /home/claude/tiktok-farm;git pull -q --rebase;D=town/episodes/$SL;mkdir -p $D/src;cp $EP/$BL $D/$BL;cp $EP/*.py $D/src/ 2>/dev/null;cp $EP/*.json $EP/*.txt $D/src/ 2>/dev/null||true;rm -f $D/src/ep.json
mkdir -p town/engine;cp /home/claude/town/*.py /home/claude/town/*.sh town/engine/
L=${6:-$(python3 -c "import json;print(json.load(open('$EP/ep.json'))['frames'])")};F=${5:-1}
git add -A town/episodes/$SL town/engine;git commit -qm "Серия «В этом городе» $NM: сцена для рендера" ||true;git push -q 2>&1 | grep -v remote ||true
curl -s -o /dev/null -w "запуск %{http_code}\n" -X POST -H "Content-Type: application/json" https://api.github.com/repos/lildisseek/Tiktok-farm/actions/workflows/render-blend.yml/dispatches -d "{\"ref\":\"main\",\"inputs\":{\"blend\":\"$D/$BL\",\"first\":\"$F\",\"frames\":\"$L\",\"chunks\":\"20\",\"fps\":\"30\",\"name\":\"$NM\"}}"
sleep 8;curl -s "https://api.github.com/repos/lildisseek/Tiktok-farm/actions/workflows/render-blend.yml/runs?per_page=1" | python3 -c "import json,sys;r=json.load(sys.stdin)['workflow_runs'][0];print(r['id'],r['status'],r['created_at'])" | tee $EP/run.txt
