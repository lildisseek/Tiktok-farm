"""Текст обложки: cover.py кадр.png выход.jpg "СТРОКА 1" "СТРОКА 2" "СЕРИЯ N" """
import sys
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
F="/home/claude/yoshi/demo/RubikBlack.ttf";im=Image.open(sys.argv[1]).convert("RGB").resize((1080,1920));im=ImageEnhance.Color(im).enhance(1.08);d=ImageDraw.Draw(im)
def put(t,y,size,fill,st,maxw=1000):
    f=ImageFont.truetype(F,size)
    while f.getlength(t)>maxw:size-=2;f=ImageFont.truetype(F,size)
    for dy,c in((st*.45,"#16121c"),(0,fill)):d.text((540,y+dy),t,font=f,anchor="mm",fill=c,stroke_width=st,stroke_fill="#16121c")
put(sys.argv[3],1412,112,"#fffefa",19);put(sys.argv[4],1552,168,"#ffd84a",23);put(sys.argv[5],1684,66,"#fffefa",13)
im.save(sys.argv[2],quality=93)
