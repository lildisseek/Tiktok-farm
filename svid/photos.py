"""Снимки, которые «соседи» сделали тайком: рендер теми же моделями."""
from common import *
import os
os.makedirs("/home/claude/svid/pics",exist_ok=True)
class PEp(Ep):
    def __init__(s):s.num,s.title,s.W,s.H,s.ss=0,"",768,768,4;s.L=[];s.pieces=[];s.dur=1;s.SH=[(0.,"x",lambda f,t,u:None)];s.fx=[];s.r=None;s.cards=None;s.envl={}
ep=PEp();ep.init()
DAY=dict(amb0=hx("#a9b9cc"),amb1=hx("#4c5260"),fogc=hx("#8b9aac"),fogk=.015,ex=1.05,vg=.55,bl=.3,tint=(1.0,1.02,1.0),sat=.9,gr=.03)
def shot(name,fn,T_=3.3,stamp=None):
    ep.SH=[(0.,name,fn)];f=Fr(ep,T_,0.,1.,0);fn(f,0.,0.);im=np.ascontiguousarray(f.draw()).copy()
    # как из окна: лёгкое размытие краёв и метка времени
    b=cv2.GaussianBlur(im,(0,0),7);y,x=np.mgrid[0:768,0:768]/768-.5;m=np.clip((np.hypot(x,y)-.36)*4,0,1)[...,None];im=(im*(1-m)+b*m).astype(np.uint8)
    if stamp:U2.label(im,stamp,1080-160,1040,52,(255,190,70),(20,20,24),.85)
    Image.fromarray(im).save(f"/home/claude/svid/pics/{name}.png");return im
def p_lift(f,t,u):
    f.set("lift",num="1");doors(f,0);f.E(**DAY);f.light((0,3.,2.4),"#fff4e0",5.2,8,cone=75,sh=True);p=f.act("papa",.1,0,1.0,28,mood="calm",look=(-.8,1.2,.2),tr=(-.35,1.1,.35),wr=1,hr="fist");f.cam((0,1.25,.8),az=-14,el=10,dist=2.8,fov=44)
def p_kons(f,t,u):
    f.set("landing",num="1");f.E(**DAY);f.light((0,3.,2.4),"#fff4e0",5.2,8,cone=75,sh=True);p=f.act("papa",-.40,0,1.0,62,mood="calm",look=(.5,1.5,1.0),tr=(-.30,1.15,.35),wr=1);g=f.act("grisha",.46,0,1.0,-38,mood="kind",look=(-.2,1.5,1.6));f.cam((0,1.25,.8),az=6,el=8,dist=2.7,fov=44)
def p_school(f,t,u):
    f.set("school");f.light((3,6,6),"#fff2da",85.,30,d=(-.4,-.8,-.7),cone=50,sh=True);v=f.act("vasya",.2,.06,1.2,14,mood="calm",look=(.9,1.4,3.),P=walk(DIM["vasya"],.3,1.,0));f.cam((0,1.45,.6),az=-8,el=6,dist=4.2,fov=42)
def yard_day(f):f.set("school");f.light((3,6,6),"#fff2da",85.,30,d=(-.4,-.8,-.7),cone=50,sh=True)
def p_m(k):
    def fn(f,t,u):
        yard_day(f)
        if k==0:m=f.act("masha",.0,.0,2.2,30,mood="happy",look=(1.,1.1,4.),P=walk(DIM["masha"],.4,1.,.6),o=dict(noflower=1));f.cam("masha",az=10,el=6,dist=2.3,fov=40,off=(0,-.25))
        if k==1:m=f.act("masha",.0,.0,2.2,-70,mood="calm",look=(-2.,1.0,2.4),o=dict(noflower=1));f.cam("masha",az=0,el=4,dist=1.5,fov=40,off=(0,-.1))
        if k==2:m=f.act("masha",.3,.0,2.0,-20,mood="calm",look=(-.6,.4,3.),tr=(-.05,.62,.34),wr=1,hr="fist",o=dict(noflower=1));f.cam("masha",az=-20,el=14,dist=2.0,fov=40,off=(0,-.2))
    return fn
def p_two(nf):
    def fn(f,t,u):
        yard_day(f);m=f.act("masha",.0,.0,2.2,4,mood="happy",face=dict(lid=1,px=.1,py=0),look=None,o=dict(noflower=1) if nf else {},tl=(.40,.98,.18),wl=1,hl="open",fl_=(.1,1,.1,0,0,1),P=stand(1.),seed=.5);f.cam((0,.86,2.2),az=0,el=3,dist=1.95,fov=41)
    return fn
if __name__=="__main__":
    I=[shot("lift",p_lift),shot("kons",p_kons),shot("school",p_school)]+[shot(f"m{k}",p_m(k)) for k in range(3)]+[shot("two_a",p_two(True)),shot("two_b",p_two(False))]
    W_=Image.new("RGB",(4*384,2*384));[W_.paste(Image.fromarray(i).resize((384,384)),((k%4)*384,(k//4)*384)) for k,i in enumerate(I)];W_.save("/tmp/ph.jpg",quality=90)
