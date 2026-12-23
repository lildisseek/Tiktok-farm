"""Прихожая, зеркало, площадка — функции пятой серии для остальных."""
from common import *
import functools
KY=.90
@functools.lru_cache(None)
def pic(p,c=None):
    i=Image.open("/home/claude/svid/ref/"+p).convert("RGB");return np.asarray(i.crop(c) if c else i)
def Lc(f,k=1.):f.light((0,2.05,-.9),"#ffc77a",3.6*k,6.5,size=.35,wrap=.25);f.light((0,3.0,2.2),"#9fb8de",2.2,8,cone=75,sh=True,size=.5);f.E(ex=1.25)
def Ld(f,k=1.):f.light((-.1,2.7,.5),"#dff0e6",2.6*k,8,d=(0,-1,.25),cone=80,sh=True,size=.4);f.light((1.2,1.6,3.0),"#8fb0e0",1.0,6);f.glow.append(("spot",(-.1,2.86,.2),1.0,"#dff0e6",.18*k));f.E(ex=1.25)
def keyd(f,sw,s=1.):f.prop("keys",ST.keyring,T(-.361,KY,.105)@Rz(sw)@S(s))
def Lh2(f,k=.35):f.light((.5,2.5,3.7),"#7f9fd6",k,6);f.E(ex=1.2,fogk=.05)
def torchroom(f,t,kind,a,b,eye,k=13.,c=26):
    f.set("room",kind=kind);w=ease(min(1,t/max(f.d*.8,.1)));g=np.array(a)*(1-w)+np.array(b)*w;f.view(eye,g*.42+np.array([0,.80,.4])*.58,60,roll=2*np.sin(t));f.torch(k,c,tgt=g,off=(.2,-.2));f.light((0,2.6,2.6),"#6f8cc4",.75,7);f.E(ex=1.2,fogk=.04)
def duoM(f,t,up=0.,mk_=True,lk=None,mood="fear",hand=0.):
    """двое у зеркала спиной к нам"""
    v=f.act("vasya",.52,0,.92,184,mood=mood,look=lk if lk is not None else (.15,1.35,-.6),tr=(-.12,1.02,.40),wr=1,hr="fist");m=f.act("masha",-.46,0,.86,176,mood=mood,look=(-.38,1.10,-.9),tr=(-.34,.95+.05*np.sin(t*3)*hand,.24),wr=hand,hr="open",fr_=(0,1,0,0,0,1));return v,m
def Lm(f,t,led=1.):
    f.light((.18,1.05,.42),"#dcebff",.95*led,4,size=.2,wrap=.3);f.light((0,2.75,1.2),"#8fa8d8",.55,5,d=(0,-1,-.2),cone=60,sh=True);f.E(ex=1.25,fogk=.05)
def second(f,t,k=1.,z=2.75,x=.0):
    """вторая маска: стоит в глубине прихожей, видна только в зеркале"""
    return f.act("lida",x,0,z,180,P=dict(stand(f.T),al=(3,7,8),ar=(3,7,8)),look=(0,1.25,.8))
def stripe(im,pts,col,w,al=1.,dash=0,z=1.):
    L=im.copy();P=np.array(pts,float)
    n=60;q=np.linspace(0,1,n);X=np.interp(q,np.linspace(0,1,len(P)),P[:,0]);Y=np.interp(q,np.linspace(0,1,len(P)),P[:,1])
    for i in range(n-1):
        if dash and (i//dash)%2:continue
        cv2.line(L,(int(X[i]*z),int(Y[i]*z)),(int(X[i+1]*z),int(Y[i+1]*z)),col,max(1,int(w*z)),cv2.LINE_AA)
    cv2.addWeighted(L,al,im,1-al,0,im)
def chatlayer(f):
    if "chat" not in f.ep.sp:f.ep.sp["chat"]=1;f.ep.r.screen(0,U2.chat(U2.photo2()))
    return 0
