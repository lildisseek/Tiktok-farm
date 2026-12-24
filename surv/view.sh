#!/bin/bash
# view.sh eNN шаг планы… — лист кадров, обрезанный до непустых строк → v.jpg
rm -f /home/claude/surv/v.jpg; cd /home/claude/surv; E=$1; shift
python3 $E.py sheet "$@" 2>&1 | grep -v -E "Fontconfig|^$" | tail -${TAIL:-9}
N=${E#e}; [ -f out/sheet-$N.jpg ] && mv out/sheet-$N.jpg v.jpg
