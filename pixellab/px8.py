"""PIXEL LAB («8 BIT НАУКА»): ролик 270×480 ×4, 24 к/с, 32 с, четыре шага. Оформление снято с роликов 01–05 (шрифт, сетка, цвета, отбивки 5/13/23 с).
Ролик = словарь V (num, title, acc, steps, scene, music, sfx, cover) в файле eNN.py; запуск: python3 px8.py NN [sheet|video|cover]"""
import math,random,subprocess,sys,os,importlib
import numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,FPS,DUR=270,480,24,32.;N=768;CUT=(0.,5.,13.,23.,32.);HERE=os.path.dirname(os.path.abspath(__file__))
FB="/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf";_F={}
def font(s):
    if s not in _F:_F[s]=ImageFont.truetype(FB,s)
    return _F[s]
WHITE,YEL,GREY,RED,DARK=(228,244,244),(250,226,140),(150,172,182),(217,125,120),(6,16,26)
sin,cos,pi=math.sin,math.cos,math.pi
def rgb(c):
    if isinstance(c,str):c=c.lstrip("#");return tuple(int(c[i:i+2],16) for i in(0,2,4))
    return tuple(int(v) for v in c)
def mx(a,b,k):a,b=rgb(a),rgb(b);k=min(1,max(0,k));return tuple(int(round(x+(y-x)*k)) for x,y in zip(a,b))
def lit(c,k):return mx(c,(255,255,255),k) if k>0 else mx(c,(6,14,24),-k)
def cl(x,a=0.,b=1.):return min(b,max(a,x))
def ss(x,a=0.,b=1.):x=cl((x-a)/(b-a));return x*x*(3-2*x)
def lerp(a,b,k):return a+(b-a)*k
def bounce(x):x=cl(x);return 1-(1-x)**3*cos(x*9)
class G:
    def __init__(s,im):s.im=im;s.d=ImageDraw.Draw(im)
    def rect(s,x0,y0,x1,y1,f=None,o=None,w=1):
        x0,x1=sorted((round(x0),round(x1)));y0,y1=sorted((round(y0),round(y1)));s.d.rectangle((x0,y0,x1,y1),fill=rgb(f) if f else None,outline=rgb(o) if o else None,width=w)
    def poly(s,P,f=None,o=None):
        P=[(round(x),round(y)) for x,y in P]
        if f:s.d.polygon(P,fill=rgb(f))
        if o:s.d.line(P+[P[0]],fill=rgb(o),width=1)
    def ell(s,x,y,rx,ry,f=None,o=None,w=1):
        if rx<.5 or ry<.5:return
        s.d.ellipse((round(x-rx),round(y-ry),round(x+rx),round(y+ry)),fill=rgb(f) if f else None,outline=rgb(o) if o else None,width=w)
    def circ(s,x,y,r,f=None,o=None,w=1):s.ell(x,y,r,r,f,o,w)
    def line(s,P,c,w=1):s.d.line([(round(x),round(y)) for x,y in P],fill=rgb(c),width=w)
    def dash(s,p,q,c,on=3,off=3,ph=0.,w=1):
        L=math.hypot(q[0]-p[0],q[1]-p[1])
        if L<1:return
        ux,uy=(q[0]-p[0])/L,(q[1]-p[1])/L;a=-(ph%(on+off))
        while a<L:
            b=min(L,a+on);a0=max(0,a)
            if b>a0:s.line([(p[0]+ux*a0,p[1]+uy*a0),(p[0]+ux*b,p[1]+uy*b)],c,w)
            a+=on+off
    def arc(s,x,y,r,a0,a1,c,w=1,ry=None):
        ry=ry or r
        if r<1:return
        s.d.arc((round(x-r),round(y-ry),round(x+r),round(y+ry)),a0,a1,fill=rgb(c),width=w)
    def px(s,x,y,c,k=1):x,y=round(x),round(y);s.d.rectangle((x,y,x+k-1,y+k-1),fill=rgb(c))
    def text(s,x,y,t,c=WHITE,z=10,a="mm"):s.d.text((x,y),t,font=font(z),fill=rgb(c),anchor=a)
    def lab(s,t,lx,ly,px,py,c=YEL,z=10,up=None):
        """подпись с тонкой выноской, как в роликах 01–05"""
        up=(ly<py) if up is None else up;y0=ly+(8 if up else -8);y1=y0+(6 if up else -6);s.line([(lx,y0),(lx,y1),(px,py)],(150,170,180));s.d.rectangle((round(px)-1,round(py)-1,round(px)+1,round(py)+1),fill=rgb(c));s.text(lx,ly,t,c,z)
    def ball(s,x,y,r,c,hi=True):
        s.circ(x,y,r,lit(c,-.35));s.circ(x-.5,y-.5,max(.5,r-1),c)
        if hi and r>=2.5:s.px(x-r*.45,y-r*.5,lit(c,.65),1 if r<5 else 2)
    def arrow(s,x0,y0,x1,y1,c,w=1,h=4):
        L=math.hypot(x1-x0,y1-y0)
        if L<2:return
        ux,uy=(x1-x0)/L,(y1-y0)/L;bx,by=x1-ux*h,y1-uy*h;s.line([(x0,y0),(bx,by)],c,w);k=h*.62+w*.3;s.poly([(x1,y1),(bx-uy*k,by+ux*k),(bx+uy*k,by-ux*k)],c)
    def grad(s,x0,y0,x1,y1,ca,cb,horiz=False,steps=0):
        """градиент с пиксельным дизерингом"""
        x0,y0,x1,y1=[int(round(v)) for v in(x0,y0,x1,y1)];w,h=x1-x0+1,y1-y0+1
        if w<1 or h<1:return
        k=np.tile(np.linspace(0,1,w),(h,1)) if horiz else np.tile(np.linspace(0,1,h)[:,None],(1,w));n=steps or 6
        yy,xx=np.mgrid[y0:y1+1,x0:x1+1];k=np.floor(k*n+BAY[yy%4,xx%4])/n;k=np.clip(k,0,1)[...,None];a,b=np.array(rgb(ca),float),np.array(rgb(cb),float);s.im.paste(Image.fromarray((a+(b-a)*k).round().astype(np.uint8)),(x0,y0));s.d=ImageDraw.Draw(s.im)
    def add(s,arr,x0=0,y0=0):
        """прибавить свет (массив h×w×3)"""
        h,w=arr.shape[:2];x1,y1=min(W,x0+w),min(H,y0+h);X0,Y0=max(0,x0),max(0,y0)
        if x1<=X0 or y1<=Y0:return
        B=np.asarray(s.im.crop((X0,Y0,x1,y1)),np.int16)+arr[Y0-y0:y1-y0,X0-x0:x1-x0].astype(np.int16);s.im.paste(Image.fromarray(np.clip(B,0,255).astype(np.uint8)),(X0,Y0));s.d=ImageDraw.Draw(s.im)
    def glow(s,x,y,r,c,k=.5,lev=5):
        """пиксельное свечение ступенями"""
        r=int(r);key=(r,rgb(c),round(k,2),lev)
        if key not in _GL:
            yy,xx=np.mgrid[-r:r+1,-r:r+1];d=np.clip(1-np.hypot(xx,yy)/max(r,1),0,1)**1.5;d=np.floor(d*lev+BAY[yy%4,xx%4]*.9)/lev;_GL[key]=(np.clip(d,0,1)[...,None]*np.array(rgb(c))*k).astype(np.int16)
            if len(_GL)>400:_GL.pop(next(iter(_GL)))
        s.add(_GL[key],round(x)-r,round(y)-r)
    def spr(s,x,y,rows,pal,k=1,flip=False,a="c"):
        h=len(rows);w=max(len(r) for r in rows);x0=round(x-w*k/2) if a=="c" else round(x);y0=round(y-h*k/2) if a=="c" else round(y)
        for j,r in enumerate(rows):
            r=r.ljust(w);r=r[::-1] if flip else r
            for i,ch in enumerate(r):
                if ch in pal and ch!=" ":s.d.rectangle((x0+i*k,y0+j*k,x0+i*k+k-1,y0+j*k+k-1),fill=rgb(pal[ch]))
    def fade(s,back,k):
        """k=1 — рисунок, 0 — подложка"""
        if k<1:s.im.paste(Image.blend(back.im,s.im,cl(k)));s.d=ImageDraw.Draw(s.im)
_GL={};BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.
def backdrop(seed):
    a,b=np.array((15,30,42.)),np.array((4,13,22.));k=np.linspace(0,1,H)[:,None];A=np.tile((a+(b-a)*k)[:,None,:],(1,W,1)).round().astype(np.uint8)
    for y in range(104,360,12):
        for x in range(12,W,12):A[y,x]=(44,61,72)
    return Image.fromarray(A)
def chrome(V,s):
    """верх, заголовок, панель и полоски шага s; прозрачное окно посередине"""
    im=backdrop(0);g=G(im);acc=V["acc"];g.rect(13,22,257,42,(23,40,55),(80,103,119));g.rect(16,25,22,39,acc);g.text(28,32,"PIXEL LAB // %02d"%V["num"],WHITE,10,"lm");g.text(248,32,"REC",RED,10,"rm")
    T=V["title"];z=V.get("tz",17);dy=0 if len(T)==2 else 10
    for i,l in enumerate(T):g.text(135,61+20*i+dy,l,WHITE,z)
    hd=V["steps"][s][0];g.rect(16,380,254,449,(15,31,46),(78,94,109));g.rect(16,380,254,394,(39,67,82));g.text(135,388,hd,acc,10)
    for i in range(4):g.rect(17+60*i,458,71+60*i,460,acc if i<=s else (46,69,82))
    return im
def body(g,V,s,u,full=False):
    L=V["steps"][s][1];n=sum(map(len,L));k=n if full or s==0 else int(u/.42*n);y=412 if len(L)==2 else 419
    for i,l in enumerate(L):
        if k<=0:break
        x0=135-font(12).getlength(l)/2;g.d.text((x0,y+15*i),l[:k],font=font(12),fill=rgb(WHITE),anchor="lm");k-=len(l)
def brackets(g,c):
    for x,sx in((10,1),(261,-1)):
        g.rect(x,96,x+9*sx,97,c);g.rect(x,96,x+sx,105,c);g.rect(x-(1 if sx>0 else 1),373-1,x-1+9*sx,373,c);g.rect(x-1,364,x-1+sx,373,c)
class Film:
    def __init__(s,V):s.V=V;s.bg=backdrop(V["num"]);s.ch=[chrome(V,i) for i in range(4)];r=random.Random(V["num"]);s.sp=[(r.uniform(12,258),r.uniform(0,280),r.uniform(1.,4.)) for _ in range(30)]
    def frame(s,i):
        t=i/FPS;k=max(j for j in range(4) if t>=CUT[j]-1e-6);u=t-CUT[k];im=s.bg.copy();g=G(im)
        for x,y,v in s.sp:g.rect(x,98+(y-v*t)%264,x+1,99+(y-v*t)%264,(27,46,55))
        s.V["scene"](g,t,k,u);im=g.im
        c=s.ch[k];[im.paste(s.bg.crop(b),b[:2]) for b in((0,95,12,375),(259,95,W,375))];im.paste(c.crop((0,0,W,95)),(0,0));im.paste(c.crop((0,375,W,H)),(0,375));g=G(im);brackets(g,s.V["acc"]);body(g,s.V,k,u);g.text(20,471,"00:%02d"%int(t),(145,166,173),9,"lm");return im
def sheet(V,out,ts=None,cols=6,k=2):
    f=Film(V);ts=ts or [.0,1.2,2.6,4.6,5.3,7,9,11,12.7,13.4,15.5,18,20.5,22.6,23.4,25.5,28,31.5];rows=-(-len(ts)//cols);o=Image.new("RGB",(W*cols,(H-94-104)*rows if False else H*rows))
    for i,t in enumerate(ts):o.paste(f.frame(int(t*FPS)),(i%cols*W,i//cols*H))
    if k!=1:o=o.resize((int(o.width*k),int(o.height*k)),Image.NEAREST)
    o.save(out,quality=90);print(out,o.size)
def video(V,out,wav=None):
    f=Film(V);p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pixel_format","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","pipe:0"]+(["-i",wav] if wav else [])+["-map","0:v"]+(["-map","1:a"] if wav else [])+["-vf","scale=1080:1920:flags=neighbor,format=yuv420p","-c:v","libx264","-preset","medium","-tune","animation","-crf","14","-profile:v","high","-level","4.2","-r",str(FPS),"-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709"]+(["-c:a","aac","-b:a","192k","-ar","48000"] if wav else [])+["-t","32","-movflags","+faststart",out+".part.mp4"],stdin=subprocess.PIPE)
    for i in range(N):p.stdin.write(f.frame(i).tobytes())
    p.stdin.close();assert p.wait()==0;os.replace(out+".part.mp4",out);print(out,os.path.getsize(out))
def load(n):sys.path.insert(0,HERE);return importlib.import_module("e%02d"%int(n)).V
if __name__=="__main__":
    V=load(sys.argv[1]);m=sys.argv[2] if len(sys.argv)>2 else "sheet";d=f"{HERE}/out";os.makedirs(d,exist_ok=True);n="%02d"%V["num"]
    if m=="sheet":sheet(V,f"/tmp/px{n}.jpg",[float(x) for x in sys.argv[3].split(",")] if len(sys.argv)>3 else None,int(sys.argv[4]) if len(sys.argv)>4 else 6,float(sys.argv[5]) if len(sys.argv)>5 else 1.)
    if m=="video":video(V,f"{d}/PX-{n}.mp4",f"{d}/PX-{n}.wav" if os.path.exists(f"{d}/PX-{n}.wav") else None)
