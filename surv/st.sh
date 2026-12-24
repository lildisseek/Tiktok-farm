#!/bin/bash
# st.sh eNN ширина план:t план:t … — кадры рядом → v.jpg (старый лист удаляется)
cd /home/claude/surv; rm -f v.jpg; E=$1; WD=$2; shift 2; N=${E#e}; F=()
for a in "$@"; do s=${a%%:*}; t=${a##*:}; python3 $E.py still $s $t 2>&1 | grep -vE "Fontconfig|^$|still-" | tail -12; f=out/still-$N-$s-$(printf %.1f $t).png; [ -f $f ] && F+=($f); done
[ ${#F[@]} -gt 0 ] && python3 mont.py v.jpg $WD "${F[@]}" && rm -f "${F[@]}"
