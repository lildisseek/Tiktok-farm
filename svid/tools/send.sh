#!/bin/bash
# send.sh K 05 07 … — отправить серии на рендер в GitHub (K частей на серию); ветка svid-render/… удаляется сама
set -e
K=$1;shift;S=/home/claude/svid;W=/tmp/svr_w;B=svid-render/$(date +%m%d-%H%M%S);cd /home/claude/tiktok-farm;git worktree remove --force $W 2>/dev/null||true;git fetch -q origin main;git worktree add -q --detach $W origin/main;cd $W;git checkout -q --orphan $B;git rm -rfq . ;mkdir -p .github/workflows svid/ref
cp /home/claude/svr/render-svid.yml .github/workflows/;cp -r $S/eng $S/txt $S/fonts $S/pics svid/;rm -rf svid/eng/__pycache__ svid/txt/__pycache__;mkdir -p svid/voice;cp $S/*.py svid/
for r in fl_2.3 fl_2.9 g_2_52.5 dv_25.0 g_1_11;do cp $S/ref/$r.png svid/ref/;done;cp $S/ref/zm_*.png svid/ref/
for n in "$@";do cp $S/voice/$n-* svid/voice/;done
python3 - "$K" "$@" > svid/render.json <<'Q'
import json,sys;k=int(sys.argv[1]);print(json.dumps({"include":[dict(ep=e,i=i,k=k) for e in sys.argv[2:] for i in range(k)]}))
Q
git add -A;git commit -qm "Свидетель: рендер серий $*";git push -q origin $B 2>&1 | grep -v remote || true;cd /home/claude/tiktok-farm;git worktree remove --force $W;git branch -D $B >/dev/null 2>&1||true;sleep 7
curl -s "https://api.github.com/repos/lildisseek/Tiktok-farm/actions/runs?branch=$B&per_page=3" | python3 -c "import json,sys;[print(r['id'],r['name'],r['status']) for r in json.load(sys.stdin)['workflow_runs']]"
