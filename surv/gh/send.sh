#!/bin/bash
# send.sh 01 02:4,5 … — отправить серии (или отдельные планы) на рендер в GitHub; ветка surv-render/… удаляется сама
set -e
S=/home/claude/surv;W=/tmp/surv_w;B=surv-render/$(date +%m%d-%H%M%S);cd /home/claude/tiktok-farm;git worktree remove --force $W 2>/dev/null||true;git fetch -q origin main;git worktree add -q --detach $W origin/main;cd $W;git checkout -q --orphan $B;git rm -rfq . ;mkdir -p .github/workflows surv/voice
cp $S/gh/render-surv.yml .github/workflows/;cp $S/*.py $S/*.c surv/;cp -r $S/fonts surv/
for n in "$@";do cp $S/voice/${n%%:*}-* surv/voice/;done
python3 - "$@" > surv/render.json <<'Q'
import json,sys
o=[]
for a in sys.argv[1:]:
    e,_,p=a.partition(":")
    for s in (p.split(",") if p else [str(i) for i in range(1,10)]):o.append(dict(ep=e,s=s,a=s))
print(json.dumps({"include":o}))
Q
git add -A;git commit -qm "Дожить до утра: рендер $*";git push -q origin $B 2>&1 | grep -v remote || true;cd /home/claude/tiktok-farm;git worktree remove --force $W;git branch -D $B >/dev/null 2>&1||true;sleep 7
curl -s "https://api.github.com/repos/lildisseek/Tiktok-farm/actions/runs?branch=$B&per_page=3" | python3 -c "import json,sys;[print(r['id'],r['name'],r['status']) for r in json.load(sys.stdin)['workflow_runs']]"
