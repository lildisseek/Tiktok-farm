#!/bin/bash
# clean_all.sh NN … — версии серий без субтитров: Town-ENN-bez-titrov.mp4 в папке серии
for n in "$@"; do cd /home/claude/ep$n; v=r/video.mp4; p=""; [ $n = 06 ] && v=gh/video.mp4 && p="--patch patch"; [ $n = 17 ] && p="--patch p"
[ -s Town-E$n-bez-titrov.mp4 ] && continue; python3 -W ignore /home/claude/town/finish.py $v audio/mix.wav - --clean Town-E$n-bez-titrov.mp4 $p; done; echo ГОТОВО
