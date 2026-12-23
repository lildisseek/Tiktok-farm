"""Рисованные текстуры 512×512 (sRGB)."""
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
N=512;AR="/home/claude/svid/fonts/"
def rs(s):return np.random.RandomState(s)
def noise(seed,k=8,oc=4):
    r=rs(seed);o=np.zeros((N,N));a=1.
    for i in range(oc):
        g=r.rand(k*2**i,k*2**i);g=np.r_[g,g[:1]];g=np.c_[g,g[:,:1]];im=Image.fromarray((g*255).astype(np.uint8)).resize((N+N//(k*2**i),)*2,Image.BICUBIC);o+=a*np.asarray(im,float)[:N,:N]/255;a*=.5
    return (o-o.min())/(o.max()-o.min())
def c3(h):h=h.lstrip("#");return np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
def fin(A):return np.clip(A,0,255).astype(np.uint8)
def tiles(col,n=4,seed=1,grout="#05070a",var=.12,g=(2,7),speck=60,spc=.45):
    """плитка n×n с чёрными швами разной толщины, как в первых сериях"""
    r=rs(seed);A=np.zeros((N,N,3))+c3(col);s=N//n
    for i in range(n):
        for j in range(n):A[i*s:(i+1)*s,j*s:(j+1)*s]*=1+var*(r.rand()-.5)*2
    A*=(.93+.14*noise(seed+5,4))[...,None]
    for k in range(speck):x,y=r.randint(0,N-4,2);w=r.randint(2,4);A[y:y+w,x:x+w]*=spc
    G=c3(grout)
    for i in range(n+1):
        w=r.randint(*g);a=max(0,i*s-w);A[a:a+w*2 if i<n else N]=G if i<n or 1 else G;w=r.randint(*g);a=max(0,i*s-w);A[:,a:a+w*2]=G
    return fin(A)
def plaster(col,seed=2,a=.10,speck=20):
    r=rs(seed);A=np.zeros((N,N,3))+c3(col);A*=(1-a+2*a*noise(seed,3,5))[...,None]
    for k in range(speck):x,y=r.randint(0,N-4,2);A[y:y+2,x:x+3]*=.75
    return fin(A)
def wood(col,seed=3,rows=0,a=.22,dark=.55,vert=True):
    y,x=np.mgrid[0:N,0:N]/N;n=noise(seed,3,4);g=.5+.5*np.sin((x*9+n*3.2+.5*np.sin(y*3))*2*np.pi);A=np.zeros((N,N,3))+c3(col);A*=(1-a+a*1.6*g*n+a*.3)[...,None]
    if not vert:A=A.transpose(1,0,2).copy()
    if rows:
        s=N//rows
        for i in range(rows):A[i*s:i*s+5]*=dark
    return fin(A)
def boards(col,n=6,seed=4,a=.14):
    r=rs(seed);A=np.zeros((N,N,3))+c3(col);s=N//n;nz=noise(seed,4,5)
    for i in range(n):
        A[:,i*s:(i+1)*s]*=1+a*(r.rand()-.5)*2;A[:,i*s:i*s+4]*=.45;k=r.randint(0,N);A[k:k+4,i*s:(i+1)*s]*=.45
    A*=(.86+.26*nz)[...,None];return fin(A)
def rug(c1,c2,n=26,seed=5):
    y,x=np.mgrid[0:N,0:N]/N;w=.5+.5*np.sin((x*n+.06*np.sin(y*40*np.pi)*2)*2*np.pi);A=c3(c1)*(w[...,None])+c3(c2)*(1-w[...,None]);A*=(.88+.2*noise(seed,6))[...,None];return fin(A)
def stripes(c1,c2,n=12,seed=6):
    x=np.arange(N)/N;w=(np.floor(x*n*2)%2)[None,:,None];A=np.zeros((N,N,3))+c3(c1)*(1-w)+c3(c2)*w;A*=(.94+.10*noise(seed,4))[...,None];return fin(A)
def corrug(col,n=10,seed=7):
    x=np.arange(N)/N;w=(.62+.38*np.abs(np.sin(x*n*np.pi)))[None,:,None];A=np.zeros((N,N,3))+c3(col)*w;A*=(.92+.14*noise(seed,3))[...,None];return fin(A)
def asphalt(col="#2c3a45",seed=8):
    r=rs(seed);A=np.zeros((N,N,3))+c3(col);A*=(.82+.34*noise(seed,3,5))[...,None];s=N//2
    for i in range(2):w=r.randint(4,9);A[i*s:i*s+w]=c3("#05070a");w=r.randint(4,9);A[:,i*s:i*s+w]=c3("#05070a")
    for k in range(150):x,y=r.randint(0,N-4,2);A[y:y+2,x:x+3]*=r.choice([.6,1.4])
    return fin(A)
def windows(seed=9,lit=.10,n=8):
    """ночной фасад: ряды окон, часть горит"""
    r=rs(seed);A=np.zeros((N,N,3))+c3("#111a26");A*=(.9+.2*noise(seed,3))[...,None];s=N//n
    for i in range(n):
        A[i*s:i*s+3]*=.55
        for j in range(n):
            x,y=j*s+s//4,i*s+s//5;w,h=s//2,int(s*.55);on=r.rand()<lit;c=c3("#e9a24a") if on else c3("#0a1018");A[y:y+h,x:x+w]=c*(1 if not on else r.uniform(.7,1.1));A[y:y+h,x+w//2-1:x+w//2+1]=c3("#1c2838") if not on else c3("#5a3a18")
    return fin(A)
def font(n,s):return ImageFont.truetype(AR+n,s)
SEG={"0":"abcdef","1":"bc","2":"abged","3":"abgcd","4":"fgbc","5":"afgcd","6":"afgedc","7":"abc","8":"abcdefg","9":"abfgcd","П":"abcef","-":"g"}
def seg7(txt,w=512,h=512,col="#ff4a33",bg="#0a0a0d",th=.10,sc=.62):
    """цифры из палочек, как на табличках и табло"""
    im=Image.new("RGB",(w,h),bg);d=ImageDraw.Draw(im);n=len(txt);H=h*sc;W=min(H*.56,w*.84/max(n,1)*.72);g=W*.42;tot=n*W+(n-1)*g;x0=(w-tot)/2;y0=(h-H)/2;t=max(2,H*th*.5)
    for i,c in enumerate(txt):
        x=x0+i*(W+g)
        for s in SEG.get(c,""):
            a=dict(a=(x,y0,x+W,y0),g=(x,y0+H/2,x+W,y0+H/2),d=(x,y0+H,x+W,y0+H),f=(x,y0,x,y0+H/2),b=(x+W,y0,x+W,y0+H/2),e=(x,y0+H/2,x,y0+H),c=(x+W,y0+H/2,x+W,y0+H))[s];d.rectangle([min(a[0],a[2])-t,min(a[1],a[3])-t,max(a[0],a[2])+t,max(a[1],a[3])+t],fill=col)
    return np.asarray(im)
def text(lines,w=512,h=512,bg="#e8e2cf",fg="#22262e",f="ArialBlack.ttf",size=60,gap=1.2):
    im=Image.new("RGB",(w,h),bg);d=ImageDraw.Draw(im);L=lines if isinstance(lines,list) else [lines];ft=[font(f,size if not isinstance(l,tuple) else l[1]) for l in L];tx=[l if not isinstance(l,tuple) else l[0] for l in L];H=sum(x.size*gap for x in ft);y=(h-H)/2
    for t,x in zip(tx,ft):b=d.textbbox((0,0),t,font=x);d.text(((w-b[2]+b[0])/2-b[0],y),t,font=x,fill=fg);y+=x.size*gap
    return np.asarray(im)
