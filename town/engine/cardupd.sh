#!/bin/bash
# cardupd.sh NN … — дописать готовым карточкам версию без субтитров (Town-ENN-bez-titrov.mp4) и отметку «баннера нет». В чат ничего не шлёт.
# С флагом --flags — только отметка, без файлов.
set -e
F=0;[ "$1" = "--flags" ] && F=1 && shift
B=card/upd-$(date +%H%M%S);W=/tmp/cardupd_$$;cd /home/claude/tiktok-farm;git fetch -q origin main;git worktree add -q -b $B $W origin/main;cd $W;mkdir -p card
for n in "$@";do [ $F = 1 ] || cp /home/claude/ep$n/Town-E$n-bez-titrov.mp4 card/town_e$n.mp4;done
F=$F python3 -c "
import json,os,sys;f=os.environ['F']=='1'
json.dump({'update':[dict(id=f'town_e{n}',has_banner=False,**({} if f else dict(nosub=f'town_e{n}.mp4'))) for n in sys.argv[1:]]},open('card/meta.json','w'))" "$@"
git add -f card;git commit -qm "card: версии без субтитров — серии $*";git push -q origin $B 2>&1 | grep -v remote||true
cd /home/claude/tiktok-farm;git worktree remove --force $W;git branch -D $B >/dev/null;sleep 6;curl -s "https://api.github.com/repos/lildisseek/Tiktok-farm/actions/workflows/tg-card.yml/runs?per_page=1" | python3 -c "import json,sys;r=json.load(sys.stdin)['workflow_runs'][0];print(r['id'],r['status'],r['head_branch'])"
