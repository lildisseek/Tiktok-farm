#!/bin/bash
# try.sh папка_серии имя_3d кто t0 t1 видео выход [n] — сверка «человек / персонаж»
EP=$1; cd $EP; python3 - "$@" <<'PY'
import sys,os,pickle;sys.path.insert(0,"/home/claude/town")
import rigmap as r,dims
_,ep,n,who,t0,t1=sys.argv[:6];D={"monster":dims.D_MON,"pickle":dims.D_PICK,"moon":dims.D_MOON}.get(who,dims.D_H);H=r.load(f"{ep}/hum/{n}_3d.npz")
import numpy as np
z=np.load(f"{ep}/hum/{n}.npz");K=z["K"][:,:17];W,Hh=z["wh"];x0,x1=np.percentile(K[...,0],1),np.percentile(K[...,0],99);y0,y1=np.percentile(K[...,1],.5),np.percentile(K[...,1],99.5);cx,cy=(x0+x1)/2,(y0+y1)/2;h=max((y1-y0)*1.18,(x1-x0)*1.15*210/118);w=h*118/210;a=lambda v,m:int(min(max(v,0),m))
open("/tmp/crop","w").write(f"{a(cx-w/2,W)},{a(cy-h/2,Hh)},{a(cx+w/2,W)},{a(cy+h/2,Hh)}")
big=who in("monster","pickle","moon");pickle.dump(dict(who=who,D=D,poses=r.clip(H,D,float(t0),float(t1),**eval(os.environ.get('OPT','{}'))),dist=20 if big else 15.5,cz=3.9 if big else 3.1),open("/tmp/tc.pkl","wb"))
PY
rm -rf /tmp/tc1;bl -b --factory-startup --python-exit-code 1 -P /home/claude/town/tclip.py -- /tmp/tc.pkl wb 236 420 /tmp/tc1 >/tmp/tc.log 2>&1 || grep -v EGL /tmp/tc.log | tail -5
python3 /home/claude/town/strip.py hum/$6.mp4 hum/$2_3d.npz /tmp/tc1 $4 $5 ${8:-32} $7 $(cat /tmp/crop)
