#!/bin/bash
# get.sh RUN 01 … — забрать планы в out/seg-NN (старые планы с тем же номером заменяются)
R=$1;shift;S=/home/claude/surv
for n in "$@";do D=$S/out/seg-$n;mkdir -p $D
curl -s "https://api.github.com/repos/lildisseek/Tiktok-farm/actions/runs/$R/artifacts?per_page=100" | python3 -c "import json,sys;[print(a['name'],a['archive_download_url']) for a in json.load(sys.stdin)['artifacts'] if a['name'].startswith('seg-$n-') and not a['expired']]" | while read -r m u;do s=$(printf %02d ${m##*-});rm -f $D/$s-*.mp4;curl -sfL -o /tmp/$m.zip "$u" && unzip -o -q /tmp/$m.zip -d $D && rm /tmp/$m.zip;done
echo "$n: частей $(ls $D/*.mp4 | wc -l), $(du -sm $D | cut -f1) МБ";done
