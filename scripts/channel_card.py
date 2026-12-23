"""Карточка поста (1254×1254) и вертикальная картинка для истории (1080×1920): фиолетовый комикс и билет."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent / "channel_card"
S = 3
C, CMAP = {}, {}


def sub_of(ch):
    return "cyrillic" if ("А" <= ch <= "я" or ch in "ёЁ") else "latin-ext" if ch == "₽" else "latin"


def clean(text):
    """Без символов, которых нет в шрифте (эмодзи, иероглифы): иначе на карточке будут пустые квадраты."""
    out = ""
    for ch in text:
        s = sub_of(ch)
        if s not in CMAP:
            CMAP[s] = set(TTFont(HERE / f"{s}-900-normal.ttf").getBestCmap())
        out += ch if ord(ch) in CMAP[s] else ""
    return " ".join(out.split())


def F(ch, st, size):
    k = (sub_of(ch), "normal" if ch == "₽" else st, size)
    if k not in C:
        C[k] = ImageFont.truetype(str(HERE / f"{k[0]}-900-{k[1]}.ttf"), size)
    return C[k]


def width(t, st, size):
    return sum(F(c, st, size).getlength(c) for c in t)


def line(d,x,y,t,st,size,fill,stroke=0,sf='black',drop=0):
    for pas in (0,1):
        cx=x
        for c in t:
            f=F(c,st,size)
            if pas==0 and stroke:
                for k in range(0,drop+1,3): d.text((cx+k*.5,y+k),c,font=f,fill=sf,anchor='ls',stroke_width=stroke,stroke_fill=sf)
            if pas==1: d.text((cx,y),c,font=f,fill=fill,anchor='ls')
            cx+=f.getlength(c)
def fits(t,st,size,w):
    while width(t,st,size)>w: size-=3
    return size
def big(W,H,fn,angle=0):
    """Слой в тройном размере: уменьшаем уже при вклейке, поэтому края ровные при любом масштабе."""
    l=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); fn(ImageDraw.Draw(l))
    return l.rotate(angle,resample=Image.BICUBIC) if angle else l
def put(im,layer,x,y,k=1.0):
    l=layer.resize((round(layer.width*k/S),round(layer.height*k/S)),Image.LANCZOS); im.paste(l,(round(x),round(y)),l)
def rays(d,c,n,r,start,share,fill):
    for i in range(0,n,2):
        a=start+i*2*math.pi/n; b=a+2*math.pi/n*share
        d.polygon([c,(c[0]+r*math.cos(a),c[1]+r*math.sin(a)),(c[0]+r*math.cos(b),c[1]+r*math.sin(b))],fill=fill)


def bg(W,H,c):
    g=Image.new('RGB',(W,H),(128,48,246)); d=ImageDraw.Draw(g)
    rays(d,c,24,2200,.1,12/14,(158,92,255))
    for y in range(0,H,16):
        for x in range((y//16%2)*8,W,16):
            r=3.2*min(1,math.hypot(x-c[0],y-c[1])/1000)
            if r>1: d.ellipse((x-r,y-r,x+r,y+r),fill=(112,36,226))
    return g


def framed(art,W,H):
    """Картинка игры, кейса или приза в белой рамке. W×H — размер без рамки (по 18 px с каждой стороны)."""
    a=art.convert('RGBA')
    if a.getextrema()[3][0]<250:  # стикер с прозрачностью — целиком, на своём фоне
        a=a.crop(a.getchannel('A').getbbox() or (0,0)+a.size)
        k=min((W-40)/a.width,(H-40)/a.height); a=a.resize((max(1,int(a.width*k)),max(1,int(a.height*k))),Image.LANCZOS)
        f=Image.new('RGBA',(W,H),(232,42,140,255)); rays(ImageDraw.Draw(f),(W/2,H/2),24,900,0,1,(250,84,170,255))
        f.alpha_composite(a,((W-a.width)//2,(H-a.height)//2)); a=f
    else:
        k=max(W/a.width,H/a.height); a=a.resize((math.ceil(a.width*k),math.ceil(a.height*k)),Image.LANCZOS)
        x,y=(a.width-W)//2,(a.height-H)//2; a=a.crop((x,y,x+W,y+H))
    a=a.convert('RGB').filter(ImageFilter.UnsharpMask(1.5,60,2))
    def frame(d):
        d.rounded_rectangle((0,0,(W+36)*S-1,(H+36)*S-1),46*S,fill='white'); d.rounded_rectangle((8*S,8*S,(W+28)*S,(H+28)*S),40*S,fill='black')
    fr=big(W+36,H+36,frame).resize((W+36,H+36),Image.LANCZOS)
    mk=Image.new('L',(W*S,H*S),0); ImageDraw.Draw(mk).rounded_rectangle((0,0,W*S-1,H*S-1),30*S,fill=255)
    fr.paste(a,(18,18),mk.resize((W,H),Image.LANCZOS))
    return fr


def title(l1,l2,center=False):
    def h(d):
        for t,y,color in ((l1,150,'white'),(l2,280,'#FFE500')):
            z=fits(t,'italic',150*S,560*S)
            line(d,(640*S-width(t,'italic',z))/2 if center else 34*S,y*S,t,'italic',z,color,9*S,'black',10*S)
    return big(640,330,h,4)


def chip(name):
    """Плашка с ником или названием приза."""
    def p(d):
        z=fits(name,'normal',50*S,400*S); w=width(name,'normal',z)
        d.rounded_rectangle((2*S,2*S,140*S+w,96*S),47*S,fill='#150C2C',outline='white',width=3*S)
        d.ellipse((8*S,8*S,90*S,90*S),fill='#3E6BF0',outline='white',width=3*S)
        q=[(x*S,y*S) for x,y in ((28,40),(38,28),(60,28),(70,40),(49,70))]
        d.polygon(q,fill='#19E9F5',outline='black',width=3*S); d.line([q[0],q[3]],fill='black',width=2*S)
        d.line([(40*S,40*S),q[4],(58*S,40*S)],fill='black',width=2*S)
        line(d,106*S,49*S+z*.34,name,'normal',z,'white')
    l=big(600,100,p)
    return l.crop((0,0,l.getbbox()[2],l.height))


def ticket(mult,stake,win):
    """Билет: win — крупно сверху, mult — жёлтым снизу слева, stake — в рамке справа."""
    def t(d):
        d.rounded_rectangle((0,0,1190*S,520*S),76*S,fill='black'); d.rounded_rectangle((12*S,12*S,1178*S,508*S),64*S,fill='#FDF8EF')
        for cx in (0,1190): d.ellipse(((cx-46)*S,214*S,(cx+46)*S,306*S),fill='black')
        for cx in (0,1190): d.ellipse(((cx-34)*S,226*S,(cx+34)*S,294*S),fill=(0,0,0,0))
        hat=any(c in 'ЙЁ' for c in win)  # верхушка Й и Ё не должна вылезать за край билета
        z=fits(win,'normal',(205 if hat else 250)*S,1040*S); line(d,(1190*S-width(win,'normal',z))/2,((142 if hat else 130)*S+z*.345),win,'normal',z,'black')
        d.line((90*S,268*S,1100*S,268*S),fill='black',width=6*S)
        z=fits(mult,'italic',190*S,470*S); line(d,(330*S-width(mult,'italic',z)/2),(388*S+z*.33),mult,'italic',z,'#FFE500',10*S,'black',8*S)
        for q in [[(40,340),(66,318),(80,366)],[(28,372),(62,390),(24,398)],[(612,318),(632,336),(594,364)],[(618,370),(636,380),(604,398)]]:
            q=[(x*S,y*S) for x,y in q]; d.polygon(q,fill='#19E9F5'); d.line(q+q[:2],fill='black',width=4*S,joint='curve')
        d.rounded_rectangle((668*S,334*S,1110*S,446*S),56*S,outline='black',width=6*S)
        z=fits(stake,'normal',76*S,390*S); line(d,(889*S-width(stake,'normal',z)/2),(390*S+z*.345),stake,'normal',z,'black')
    return big(1190,520,t)


def card(art,l1,l2,name,mult,stake,win,out):
    """Квадратная карточка. art — картинка PIL; name=None — без плашки."""
    im=bg(1254,1254,(900,330))
    logo=Image.open(HERE/"logo.png"); im.paste(logo,(44,44),logo)
    f=framed(art,530,558); im.paste(f,(662,28),f)
    put(im,title(l1,l2),24,158 if name else 215)
    if name: put(im,chip(name),60,510)
    put(im,ticket(mult,stake,win),32,690)
    im.save(out)


def story(art,l1,l2,name,mult,stake,win,out):
    """Та же карточка для истории. Сверху и снизу запас: там Телеграм рисует имя канала и подпись."""
    im=bg(1080,1920,(540,960))
    logo=Image.open(HERE/"logo.png"); logo=logo.resize((round(logo.width*1.15),round(logo.height*1.15)),Image.LANCZOS)
    im.paste(logo,((1080-logo.width)//2,185),logo)
    put(im,title(l1,l2,True),(1080-640*1.4)/2,312,1.4)
    f=framed(art,500,500); im.paste(f,((1080-f.width)//2,770),f)
    if name:
        c=chip(name); put(im,c,(1080-c.width*1.1/S)/2,1246,1.1)
    put(im,ticket(mult,stake,win),40,1372 if name else 1340,.84)
    im.save(out)
