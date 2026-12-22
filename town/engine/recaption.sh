#!/bin/bash
# recaption.sh префикс [dry] — переписать подписи ещё не вышедших карточек (хештег своего аккаунта)
set -e
B=card/recap-$(date +%H%M%S);W=/tmp/recap_$$;cd /home/claude/tiktok-farm;git fetch -q origin main;git worktree add -q -b $B $W origin/main;cd $W;mkdir -p card
python3 -c "import json,sys;json.dump(dict(recaption=sys.argv[1],dry=len(sys.argv)>2),open('card/meta.json','w'))" "$@"
git add -f card;git commit -qm "card: подписи $1";git push -q origin $B 2>&1 | grep -v remote||true
cd /home/claude/tiktok-farm;git worktree remove --force $W;git branch -D $B >/dev/null;sleep 8
R=$(curl -s "https://api.github.com/repos/lildisseek/Tiktok-farm/actions/workflows/tg-card.yml/runs?per_page=5" | python3 -c "import json,sys;print([r['id'] for r in json.load(sys.stdin)['workflow_runs'] if r['head_branch']=='$B'][0])")
for i in $(seq 1 40);do S=$(curl -s "https://api.github.com/repos/lildisseek/Tiktok-farm/actions/runs/$R" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['status'],d['conclusion'])");case "$S" in completed*) break;;esac;sleep 6;done;echo "$R $S";sleep 3
J=$(curl -s "https://api.github.com/repos/lildisseek/Tiktok-farm/actions/runs/$R/jobs" | python3 -c "import json,sys;print(json.load(sys.stdin)['jobs'][0]['id'])");curl -sL "https://api.github.com/repos/lildisseek/Tiktok-farm/actions/jobs/$J/logs" | cut -c29- | grep -aE "RECAPTION \[|Error" | cut -c1-400
