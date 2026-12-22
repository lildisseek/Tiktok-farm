#!/bin/bash
# draftr.sh папка файл.blend "a-b c-d …" [ширина] — черновик кусков (Workbench, стекло спрятано) → /tmp/wb_<серия>/
EP=$1;BL=$2;cd $EP;D=/tmp/wb_$(basename $EP);mkdir -p $D
for r in $3;do bl -b $BL --factory-startup -P /home/claude/town/wbanim.py -- $D ${4:-270} ${r%-*} ${r#*-} >/tmp/wbr.log 2>&1;done;echo готово $3
