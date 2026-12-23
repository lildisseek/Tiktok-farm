"""Лестница, папа, тени на стене — функции одиннадцатой серии для остальных."""
from common import *
from ep09lib import *
from ep10lib import orl,hem,land7
import rig
def Ls(f,key=(0,1.9,3.0),k=1.6,blue=1.,dn=1.,col="#c9dcff"):
    f.light(key,col,k,7,size=.5,wrap=.25);f.light((0,2.95,1.0),"#a9c4ea",1.7*dn,9,cone=72,sh=True,size=.5);f.light((0,1.5,5.4),"#8fb4e8",3.2*blue,8,cone=85,size=.5);f.light((0,-1.0,8.4),"#7fa8e6",3.*blue,8);f.E(fogk=.05,ex=1.35)
def rope(f,p,cut=0.):
    a=(p["handL"][:3,3]+p["handR"][:3,3])/2;W=p["W"]
    def mk():return join([tube([(.095*np.cos(q),(-.022+.022*k),.055*np.sin(q)) for q in np.linspace(0,2*PI,13)],.0125,6,"#a58d5e") for k in range(3)]+[ball(.03,.026,.03,7,5,"#b89c68").at(0,.0,.062)])
    A=np.eye(4);A[:3,:3]=W[:3,:3];A[:3,3]=a+np.array([0,.012,0]);f.prop("rope",mk,A)
def dad(f,z=-.52,x=-.85,mood="weak",tied=True,face=None,**k):
    """папа на ступеньках; tied — руки связаны"""
    q=sit_seat(DIM["papa"],f.T,.34,out=.02);h=dict(tl=(.05,.46,.50),wl=1,tr=(-.05,.46,.50),wr=1,hl="fist",hr="fist") if tied else dict(tl=(.17,.52,.42),wl=1,tr=(-.17,.52,.42),wr=1,hl="open",hr="open",fl_=(0,-.3,1,0,1,0),fr_=(0,-.3,1,0,1,0));h.update(k);p=f.act("papa",x,0,z-.28,k.pop("yaw",6) if "yaw" in k else 6,P=q,mood=mood,face=face,**{a:b for a,b in h.items() if a!="yaw"})
    if tied:rope(f,p)
    return p
def climb(z):return -.16*max(0.,(z-2.6)/.28+.5) if z>2.45 else 0.
def shadow(f,kind,x,s=1.15,y=0.,P=None,z=.012,sq=1.,**k):
    """плоская тень на стене z=0 от чёрной копии персонажа"""
    key,D,sl=f.ep.getact(kind,black=1);sd=sum(map(ord,kind))%17*.37;p=dict(stand(f.T,seed=sd) if P is None else P);p.update(k);p.update(x=0,y=0,z=0);p.setdefault("yaw",0)
    A,inf=rig.solve(D,p,f.T,sd);M=np.diag([s,s*sq,.0006,1.]);M[:3,3]=(x,y,z);f.items.append((key,M@A,False));h=M@np.r_[inf["hc"],1.];return h[:3]
def Lflash(f,k=1.):f.light((-.6,2.4,6.2),"#fff3d8",46*k,14,wrap=.2);f.light((.8,3.0,3.2),"#ffe9c0",3.4*k,8,cone=80,sh=True,size=.5);f.E(ex=1.05,amb0=hx("#6a7480"),tint=(1.03,1.0,.96),vg=.62,fogk=.012)
def redglow(f,p,r=420,a=.5):
    """красное свечение поверх кадра вокруг точки p"""
    def P(im):
        h,w=im.shape[:2];x,y=project(f.ep.r.VP,p)[:2];X,Y=np.meshgrid(np.linspace(0,1080,68),np.linspace(0,1920,120));g=np.exp(-((X-x)**2+(Y-y)**2*.55)/(2*(r*.62)**2)).astype(np.float32)*a;g=cv2.resize(g,(w,h),interpolation=cv2.INTER_LINEAR)[...,None];im[:]=np.clip(im*(1-g*np.array([.0,.62,.70]))+g*np.array([120,8,0]),0,255).astype(np.uint8)
    f.post.insert(0,P)
def nums(f,L,k=1.,size=120):
    """цифры над головами: L — [(точка, текст, цвет, когда)]"""
    def P(im):
        for p,s,c,q in L:
            w=back(min(1,max(0,(f.t-q)/.22))) if f.t>q else 0
            if w>0:x,y=project(f.ep.r.VP,p)[:2];U2.big(im,s,x,y,size*w,c,1.,12)
    f.post.append(P)
