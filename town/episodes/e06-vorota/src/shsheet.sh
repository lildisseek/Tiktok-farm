#!/bin/bash
# shsheet.sh <out.jpg> <доля|список кадров> 
rm -rf /tmp/st; mkdir -p /tmp/st
F=$(python3 -c "
import json,sys
a='$2'
if ',' in a: print(a)
else: print(','.join(str(s['f0']+int(s['n']*float(a))) for s in json.load(open('ep.json'))['shots']))")
bl -b Town-E06.blend --factory-startup -P stills.py -- /tmp/st ${3:-270} 6 $F >/tmp/st.log 2>&1
python3 - "$1" <<'P'
import glob,sys,json
from PIL import Image,ImageDraw,ImageFont
S=json.load(open('/home/claude/ep06/ep.json'))['shots'];fs=sorted(glob.glob('/tmp/st/*.jpg'));W,H=Image.open(fs[0]).size;c=max(1,1900//W);ft=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",15)
o=Image.new('RGB',(c*W,-(-len(fs)//c)*H));d=ImageDraw.Draw(o)
for i,f in enumerate(fs):
    n=int(f[-9:-4]);nm=[s['name'] for s in S if s['f0']<=n][-1];x,y=i%c*W,i//c*H;o.paste(Image.open(f),(x,y));d.text((x+3,y+3),f"{n} {nm}",fill='yellow',font=ft,stroke_width=2,stroke_fill='black')
o.save(sys.argv[1],quality=82);print(o.size,len(fs))
P
