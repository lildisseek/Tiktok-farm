"""Квадратная карточка заноса: фиолетовый комикс, билет с суммой, иксом и ставкой."""
import math
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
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
def text_layer(W,H,fn,angle=0):
    l=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); fn(ImageDraw.Draw(l))
    if angle: l=l.rotate(angle,resample=Image.BICUBIC)
    return l.resize((W,H),Image.LANCZOS)
def bg():
    N=1254; g=Image.new('RGB',(N,N),(128,48,246)); d=ImageDraw.Draw(g)
    c=(900,330)
    for i in range(0,24,2):
        a=i*math.pi/12+.1; b=a+math.pi/14
        d.polygon([c,(c[0]+1900*math.cos(a),c[1]+1900*math.sin(a)),(c[0]+1900*math.cos(b),c[1]+1900*math.sin(b))],fill=(158,92,255))
    for y in range(0,N,16):
        for x in range((y//16%2)*8,N,16):
            r=3.2*min(1,math.hypot(x-c[0],y-c[1])/1000)
            if r>1: d.ellipse((x-r,y-r,x+r,y+r),fill=(112,36,226))
    return g

def card(art, l1, l2, name, mult, stake, win, out):
    """art — PIL-картинка игры или кейса; name=None — без плашки игрока."""
    im=bg()
    logo=Image.open(HERE/"logo.png"); im.paste(logo,(44,44),logo)
    W,H=530,558; a=art.convert('RGBA')
    if a.getextrema()[3][0]<250:  # стикер с прозрачностью — целиком, на своём фоне
        a=a.crop(a.getchannel('A').getbbox() or (0,0)+a.size)
        k=min(490/a.width,518/a.height); a=a.resize((int(a.width*k),int(a.height*k)),Image.LANCZOS)
        f=Image.new('RGBA',(W,H),(232,42,140,255)); d=ImageDraw.Draw(f)
        for i in range(0,24,2):
            x=i*math.pi/12; y=x+math.pi/12
            d.polygon([(265,279),(265+800*math.cos(x),279+800*math.sin(x)),(265+800*math.cos(y),279+800*math.sin(y))],fill=(250,84,170,255))
        f.alpha_composite(a,((W-a.width)//2,(H-a.height)//2)); a=f
    else:
        k=max(W/a.width,H/a.height); a=a.resize((math.ceil(a.width*k),math.ceil(a.height*k)),Image.LANCZOS)
        x,y=(a.width-W)//2,(a.height-H)//2; a=a.crop((x,y,x+W,y+H))
    a=a.convert('RGB').filter(ImageFilter.UnsharpMask(1.5,60,2))
    fr=Image.new('RGBA',(566*S,594*S),(0,0,0,0)); d=ImageDraw.Draw(fr)
    d.rounded_rectangle((0,0,566*S-1,594*S-1),46*S,fill='white'); d.rounded_rectangle((8*S,8*S,558*S,586*S),40*S,fill='black')
    fr=fr.resize((566,594),Image.LANCZOS); im.paste(fr,(662,28),fr)
    mk=Image.new('L',(W*S,H*S),0); ImageDraw.Draw(mk).rounded_rectangle((0,0,W*S-1,H*S-1),30*S,fill=255)
    im.paste(a,(680,46),mk.resize((W,H),Image.LANCZOS))
    # заголовок
    def h(d):
        z=fits(l1,'italic',150*S,560*S); line(d,34*S,150*S,l1,'italic',z,'white',9*S,'black',10*S)
        z=fits(l2,'italic',150*S,560*S); line(d,34*S,280*S,l2,'italic',z,'#FFE500',9*S,'black',10*S)
    L=text_layer(640,330,h,4); im.paste(L,(24,158 if name else 215),L)
    # игрок (у демо-постов плашки нет)
    def p(d):
        z=fits(name,'normal',50*S,400*S); w=width(name,'normal',z)
        d.rounded_rectangle((2*S,2*S,140*S+w,96*S),47*S,fill='#150C2C',outline='white',width=3*S)
        d.ellipse((8*S,8*S,90*S,90*S),fill='#3E6BF0',outline='white',width=3*S)
        q=[(28,40),(38,28),(60,28),(70,40),(49,70)]; q=[(x*S,y*S) for x,y in q]
        d.polygon(q,fill='#19E9F5',outline='black',width=3*S); d.line([q[0],q[3]],fill='black',width=2*S)
        d.line([(40*S,40*S),q[4],(58*S,40*S)],fill='black',width=2*S)
        line(d,106*S,49*S+z*.34,name,'normal',z,'white')
    if name:
        L=text_layer(600,100,p); im.paste(L,(60,510),L)
    # билет
    def t(d):
        d.rounded_rectangle((0,0,1190*S,520*S),76*S,fill='black'); d.rounded_rectangle((12*S,12*S,1178*S,508*S),64*S,fill='#FDF8EF')
    T=text_layer(1190,520,t)
    td=Image.new('L',(1190*S,520*S),255); dd=ImageDraw.Draw(td)
    ring=Image.new('RGBA',(1190*S,520*S),(0,0,0,0)); rd=ImageDraw.Draw(ring)
    for cx in (0,1190): 
        rd.ellipse(((cx-46)*S,214*S,(cx+46)*S,306*S),fill='black'); dd.ellipse(((cx-34)*S,226*S,(cx+34)*S,294*S),fill=0)
    T.alpha_composite(ring.resize((1190,520),Image.LANCZOS)); 
    T.putalpha(ImageChops.multiply(T.getchannel('A'),td.resize((1190,520),Image.LANCZOS)))
    im.paste(T,(32,690),T)
    def w(d):
        z=fits(win,'normal',250*S,1040*S); line(d,(1190*S-width(win,'normal',z))/2,(130*S+z*.345),win,'normal',z,'black')
        d.line((90*S,268*S,1100*S,268*S),fill='black',width=6*S)
        z=fits(mult,'italic',190*S,470*S); line(d,(330*S-width(mult,'italic',z)/2),(388*S+z*.33),mult,'italic',z,'#FFE500',10*S,'black',8*S)
        for q in [[(40,340),(66,318),(80,366)],[(28,372),(62,390),(24,398)],[(612,318),(632,336),(594,364)],[(618,370),(636,380),(604,398)]]:
            q=[(x*S,y*S) for x,y in q]; d.polygon(q,fill='#19E9F5'); d.line(q+q[:2],fill='black',width=4*S,joint='curve')
        d.rounded_rectangle((668*S,334*S,1110*S,446*S),56*S,outline='black',width=6*S)
        z=fits(stake,'normal',76*S,390*S); line(d,(889*S-width(stake,'normal',z)/2),(390*S+z*.345),stake,'normal',z,'black')
    L=text_layer(1190,520,w); im.paste(L,(32,690),L)
    im.save(out)
