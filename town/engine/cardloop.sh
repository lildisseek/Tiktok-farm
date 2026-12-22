#!/bin/bash
# ждёт версии без субтитров, проверяет против финала и дописывает карточки (по две серии)
P=()
for n in "$@";do
  while [ ! -s /home/claude/ep$n/Town-E$n-bez-titrov.mp4 ];do sleep 10;done
  R=$(nice -n 5 python3 /home/claude/town/chkclean.py /home/claude/ep$n/Town-E$n.mp4 /home/claude/ep$n/Town-E$n-bez-titrov.mp4 2>/dev/null);echo "$R"
  case "$R" in *"| ОК") P+=($n);; *) echo "E$n НЕ ОТПРАВЛЕНА";; esac
  [ ${#P[@]} -ge 2 ] && /home/claude/town/cardupd.sh "${P[@]}" 2>&1 | tail -1 && P=()
done
[ ${#P[@]} -gt 0 ] && /home/claude/town/cardupd.sh "${P[@]}" 2>&1 | tail -1
echo КОНЕЦ
