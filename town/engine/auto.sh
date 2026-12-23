#!/bin/bash
# auto.sh NN RUN — серия «В этом городе» от рендера до готового файла без ручных шагов:
# куски с GitHub → место титров (autotop.py) → один файл с вшитыми субтитрами → проверка. Обложка и отправка отдельно.
set -e
N=$1;RUN=$2;EP=/home/claude/ep$N;cd $EP;mkdir -p r
[ -n "$RUN" ] && bash /home/claude/town/fetch_chunks.sh $EP/r $RUN
WANT=$(python3 -c "import json;print(json.load(open('ep.json'))['frames'])");GOT=$(ffprobe -v error -count_packets -select_streams v:0 -show_entries stream=nb_read_packets -of csv=p=0 r/video.mp4)
[ "$WANT" = "$GOT" ] || { echo "НЕ ВСЕ КАДРЫ: $GOT из $WANT";exit 1; }
bl -b Town-E$N.blend --factory-startup -P /home/claude/town/autotop.py 2>/dev/null | grep "TOP:"
python3 /home/claude/town/finish.py r/video.mp4 audio/mix.wav Town-E$N.mp4 --top "$(cat top.txt)"
bash /home/claude/town/deliver.sh $EP $N 2>&1 | head -6
