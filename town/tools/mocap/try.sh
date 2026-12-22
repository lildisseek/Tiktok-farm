#!/bin/bash
# try.sh имя_3d кто t0 t1 видео crop выход — перенос + лист сравнения
cd /home/claude/ep06; python3 - "$@" <<'PY'
import sys,pickle;sys.path.insert(0,"/home/claude/mocap")
import rigmap as r,dances as d
n,who,t0,t1=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]);D={"monster":d.D_MON,"dog":d.D_DOG,"body":d.D_BIG}.get(who,d.D_H);H=r.load(f"hum/{n}_3d.npz")
pickle.dump(dict(who=who,D=D,poses=r.clip(H,D,t0,t1),dist=20 if who=="monster" else 15.5,cz=4.2 if who=="monster" else 3.1),open("/tmp/tc.pkl","wb"))
PY
rm -rf /tmp/tc1;bl -b --factory-startup --python-exit-code 1 -P tclip.py -- /tmp/tc.pkl wb 270 480 /tmp/tc1 >/tmp/tc.log 2>&1 || tail -5 /tmp/tc.log
python3 strip.py hum/$5.mp4 hum/$1_3d.npz /tmp/tc1 $3 $4 ${8:-48} $7 $6
