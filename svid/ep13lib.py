"""Двор с настоящей полицией, дядя Гриша — функции тринадцатой серии."""
from common import *
from ep09lib import *
from ep10lib import orl,drops
def blink(T,o=0.):return .5+.5*np.sin(2*np.pi*2.1*T+o)
def polcar(f,x,z,yaw,i=0,L=1.):
    """машина с мигалкой: свет ходит синим и красным"""
    b=int(f.T*4.2+i)%2;A=T(x,0,z)@Ry(yaw);f.prop(f"pcar{1+b}",lambda n=1+b:ST.pcar(f.ep.tx,n),A);p=(A@np.array([-.2,1.62,0,1]))[:3];c="#2f6bff" if b else "#ff3a2a";f.glow+=[("spot",p+np.array([0,.12,.1]),1.5,c,.50),("spot",p+np.array([0,.10,.1]),.34,"#dfe9ff",1.0)]
    if L>0:f.light(p+np.array([0,.9,.4]),c,3.2*L,7,wrap=.3)
def yd(f,k=1.,rain=.28,lamp=1.):
    f.set("yard",steps=False,umb=False);f.light((-.85,4.2,-.5),"#ffe2b0",15*lamp,9,d=(.12,-1,.2),cone=48,sh=True);f.light((2.,4.,7.),"#8fb0e8",3.4*k,14,wrap=.3);f.glow.append(("beam",(-.85,4.3,-.6),(-.55,.2,.1),.12,1.3,"#ffe2b0",.14*lamp));f.E(ex=1.25,rain=rain,fogk=.025)
SHI=dict(shirt=1)
def cuffp(f,a,s=1.):
    h=(a["handL"][:3,3]+a["handR"][:3,3])/2;A=np.eye(4);W=a["W"][:3,:3];A[:3,:3]=W/np.cbrt(np.linalg.det(W));A[:3,3]=h+np.array([0,.045,0]);f.prop("cuffs",ST.cuffs,A@S(s))
CUF=dict(tl=(.062,.70,.30),wl=1,tr=(-.062,.70,.30),wr=1,hl="fist",hr="fist",fl_=(-.1,-.6,.8,0,1,.5),fr_=(.1,-.6,.8,0,1,.5))
def gri(f,x,z,yaw,mood="kind",look=None,y=0,P=None,**k):return f.act("grisha",x,y,z,yaw,P=P,mood=mood,look=look,o=dict(cuffL=2),**k)
def mug(f,p,s=1.25,yaw=0,st=1.):f.prop("tea",ST.tea,T(*p)@Ry(yaw)@S(s));steam(f,p[0],p[1]+.15*s,p[2],.9*st,1.)
