#!/bin/bash
# get.sh RUN 05 … — забрать готовые планы и собрать серии со звуком локально
R=$1;shift;S=/home/claude/svid
for n in "$@";do D=$S/out/SVID-${n}_seg;rm -rf $D;mkdir -p $D
curl -s "https://api.github.com/repos/lildisseek/Tiktok-farm/actions/runs/$R/artifacts?per_page=100" | python3 -c "import json,sys;[print(a['name'],a['archive_download_url']) for a in json.load(sys.stdin)['artifacts'] if a['name'].startswith('seg-$n-') and not a['expired']]" | while read -r m u;do curl -sfL -o /tmp/$m.zip "$u" && unzip -o -q /tmp/$m.zip -d $D && rm /tmp/$m.zip;done
echo "$n: планов $(ls $D | wc -l)";(cd $S && python3 ep$n.py final 1 2>&1 | tail -3);done
