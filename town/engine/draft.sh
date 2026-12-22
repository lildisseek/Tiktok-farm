#!/bin/bash
# draft.sh папка_серии файл.blend [ширина] — быстрый черновик всего фильма (Workbench) → /tmp/wb_<имя>.mp4 с голосом, если есть audio/mix.wav
EP=$1;BL=$2;W=${3:-270};cd $EP;N=$(python3 -c "import json;print(json.load(open('ep.json'))['frames'])");n=$(basename $EP);D=/tmp/wb_$n;rm -rf $D;mkdir -p $D;h=$((N/2))
bl -b $BL --factory-startup -P /home/claude/town/wbanim.py -- $D $W 1 $h >/tmp/wb1.log 2>&1 &
bl -b $BL --factory-startup -P /home/claude/town/wbanim.py -- $D $W $((h+1)) $N >/tmp/wb2.log 2>&1 &
wait;ls $D | wc -l;A="";[ -f audio/mix.wav ] && A="-i audio/mix.wav -c:a aac -shortest"
ffmpeg -v error -y -framerate 30 -i $D/%05d.jpg $A -c:v libx264 -crf 24 -pix_fmt yuv420p -vf "pad=ceil(iw/2)*2:ceil(ih/2)*2" /tmp/wb_$n.mp4 && ls -la /tmp/wb_$n.mp4
