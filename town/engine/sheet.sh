#!/bin/bash
# sheet.sh папка_серии файл.blend out.jpg <доля|список кадров|имена планов через ;[@доля]> [ширина] [сэмплы] — лист кадров с подписями
EP=$1;BL=$2;OUT=$3;cd $EP;T=$(mktemp -d /tmp/stXXXX)
F=$(python3 - "$4" <<'P'
import json,sys
a=sys.argv[1];S=json.load(open('ep.json'))['shots']
if ';' in a or not a.replace(',','').replace('.','').isdigit():
    L=[]
    for q in a.split(';'):
        if not q:continue
        nm,*k=q.split('@');s=[s for s in S if s['name']==nm][0]
        for u in(k[0].split('/') if k else ['.5']):L.append(s['f0']+min(s['n']-1,int(s['n']*float(u))))
    print(','.join(map(str,L)))
elif ',' in a or float(a)>1:print(a)
else:print(','.join(str(s['f0']+int(s['n']*float(a))) for s in S))
P
)
bl -b $BL --factory-startup -P /home/claude/town/stills.py -- $T ${5:-270} ${6:-6} $F >$T/log1 2>&1
python3 - "$OUT" $T <<'P'
import glob,sys,json
from PIL import Image,ImageDraw,ImageFont
S=json.load(open('ep.json'))['shots'];fs=sorted(glob.glob(sys.argv[2]+'/*.jpg'));W,H=Image.open(fs[0]).size;c=max(1,1900//W);ft=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",15)
o=Image.new('RGB',(c*W,-(-len(fs)//c)*H));d=ImageDraw.Draw(o)
for i,f in enumerate(fs):
    n=int(f[-9:-4]);nm=[s['name'] for s in S if s['f0']<=n][-1];x,y=i%c*W,i//c*H;o.paste(Image.open(f),(x,y));d.text((x+3,y+3),f"{n} {nm}",fill='yellow',font=ft,stroke_width=2,stroke_fill='black')
o.save(sys.argv[1],quality=84);print(o.size,len(fs))
P
rm -rf $T
