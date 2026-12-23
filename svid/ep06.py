from common import *
ep=mk(6,"Тапочки",gaps={1:.35,2:.55,3:.55,4:.45,5:.35,6:.55,7:.45,8:1.25,9:.25,10:.25,11:.45,12:.55,13:.45,14:.40,15:.75,16:.75,17:.75,18:.65},sgap={(2,0):.30,(5,0):.12,(5,1):.12,(7,0):.35,(8,0):.40,(8,1):.30,(10,0):.20,(10,1):.30,(10,2):.45,(14,1):.35,(14,2):.35,(17,0):.35},tail=2.4)
if __name__=="__main__" and len(sys.argv)>1 and sys.argv[1]=="t":cli(ep,6,None);sys.exit()

T_=ep.T;Sh=ep.shot
import ep05lib as E5
from ep05lib import *
def steps_on(f,t,ts,k=0):
    """какой по счёту шаг и фаза в нём"""
    i=sum(1 for q in ts if q<=f.T);return i
def lidawalk(f,x,z0,sp,yaw=0,o=None,**k):
    z=z0+sp*f.t;return f.act("lida",x,0,z,yaw,P=walk(DIM["lida"],f.T,abs(sp),0,0,.35),look=(x,1.3,z+3.) if yaw==0 else None,o=o,**k)
@Sh(0)
def b1(f,t,u):f.set("hall24");duoM(f,t,mood="panic",lk=(.2,1.4,-1.));second(f,t,z=2.6-.35*ease(u));Lm(f,t,.8);f.light((0,2.6,1.7),"#dfe9ff",3.0,5,d=(0,-1,.45),cone=36,sh=True);f.mirror(only=("lida",));f.view((.0,1.50,1.72-.16*u),(0,1.33,-2.4),31,roll=-2.5+2*u)
@Sh(T_(2,0)-.25)
def b2(f,t,u):
    f.set("hall24");duoM(f,t,mood="fear",lk=(.2,1.4,-1.));f.act("lida",-.42,0,2.75-.12*u,176,P=stand(f.T),look=(0,1.1,.6));Lm(f,t,1.9);f.light((.9,2.5,3.6),"#a9bdea",2.6,5.5,wrap=.3);f.light((.0,2.7,1.9),"#aebfe6",1.4,4);f.mirror();f.view((.30,1.88,4.35-.22*u),(.02,1.02,.6),43,roll=2)
@Sh(T_(2,6)-.12)
def b3(f,t,u):
    f.set("hall24");lk=(.0,1.3,-.8);v=f.act("vasya",.24,0,.95,176,mood="think",face=dict(mouth="smile",br=.9),look=lk);m=f.act("masha",-.26,0,.90,184,mood="think",face=dict(mouth="smile",br=1.),look=lk);f.act("lida",.0,0,2.6,180,P=stand(f.T),look=(0,1.2,.6));f.light((.1,1.1,-.35),"#dcebff",1.5,4,wrap=.3);f.light((0,2.6,1.7),"#aebfe6",1.1,4.5,d=(0,-1,.5),cone=40,sh=True);f.view((.0,1.22,-1.35+.12*u),(0,1.10,.9),41,roll=0);f.E(ex=1.2,fogk=.06)
@Sh(T_(3,0)-.12)
def b4(f,t,u):
    f.set("hall24");v=f.act("vasya",.02,0,.95,172,mood="calm",face=dict(br=1.,bh=.5,sweat=True,mouth="smile"),look=(.1,1.35,-1.2) if t<1.15 else (-.6,1.0,-.4),nr=3*np.sin(t*5));f.act("lida",.38,0,2.7,180,P=stand(f.T),look=(0,1.3,.6));f.light((.1,1.1,-.35),"#dcebff",1.4,4,wrap=.3);f.light((.3,2.6,1.8),"#aebfe6",.9,4.5,d=(0,-1,.5),cone=40,sh=True);f.cam("vasya",az=176,el=-1,dist=1.6,fov=41,push=.10,off=(0,-.10));f.E(ex=1.2,fogk=.06)
@Sh(T_(4,0)-.12)
def b5(f,t,u):
    f.set("hall24");sh=.010*np.sin(t*43)+.006*np.sin(t*67);v=f.act("vasya",.1,0,1.0,176,mood="fear",look=(.1,1.35,-1.2),tr=(-.12+sh,.98+sh*.8,.40),wr=1,hr="fist");f.phone(v,"R",yaw=180,led=.30,off=(0,.02,.08),scale=1.2,roll=9*np.sin(t*41));h=v["handR"][:3,3];f.light((.1,1.1,-.3),"#dcebff",1.3,4,wrap=.3);f.cam((h[0],h[1]+.04,h[2]),az=172,el=6,dist=1.05,fov=38,push=.14,near=.02);f.E(ex=1.2)
def hallwalk(f,t,sp=.42,z0=2.05,lz=1.55,led=.34,mm="fear",vm="fear",lk=None,back=False):
    """идут к двери (к нам), она — следом"""
    z=z0-sp*t;v=f.act("vasya",.27,0,z,180,P=walk(DIM["vasya"],f.T,sp,0,.6,.5),mood=vm,look=(.2,1.35,z-3.) if lk is None else lk,tr=(-.16,1.10,.48),wr=1,hr="fist");m=f.act("masha",-.27,0,z+.04,180,P=walk(DIM["masha"],f.T,sp,0,2.,.5),mood=mm,look=(-.2,1.1,z-3.));f.phone(v,"R",yaw=180,led=led,off=(0,.02,.09),scale=1.2);f.light((.15,1.15,z-.75),"#dcebff",1.3,4,wrap=.25)
    l=f.act("lida",.02,0,z+lz,180,P=walk(DIM["lida"],f.T,sp,0,0,.4),look=(0,1.1,z));f.light((0,2.65,z+lz-1.0),"#aebfe6",1.5,5,d=(0,-1,.55),cone=42,sh=True);f.E(ex=1.2,fogk=.05);return z
@Sh(T_(4,4)-.12)
def b6(f,t,u):f.set("hall24");z=hallwalk(f,t);f.cam((0,1.12,z+.5),az=180,el=5,dist=3.3,fov=43,off=(0,-.02))
@Sh(T_(4,9)-.12)
def b6b(f,t,u):f.set("hall24");z=hallwalk(f,t,z0=1.55,lz=1.3);f.cam(("vasya","masha"),az=176,el=2,dist=1.95,fov=42,push=.05,off=(0,-.08))
SL=[T_(5,k)+.10 for k in range(3)]
@Sh(T_(5,0)-.20)
def b7(f,t,u):
    f.set("hall24");n=[ease((f.T-(q-.30))/.32) for q in SL];z=2.6-.34*sum(n);D=DIM["lida"];st=.34
    def foot(i):
        k=[j for j in range(3) if j%2==i];zz=0.;y=0.;p=0.
        for j in k:w=np.clip((f.T-(SL[j]-.30))/.32,0,1);y+=.11*np.sin(PI*w);p+=26*np.sin(PI*w)*(1 if w<.6 else .3)
        # ступня переставляется на два шага вперёд относительно пола
        fl=sum((.68 if j else .34) if i==0 else .68 for j in k for _ in [0] if f.T>SL[j]) ;return y,p
    yl,pl=foot(0);yr,pr=foot(1);a=st*(n[0]-n[1]+n[2])-st*.5
    f.act("lida",0,0,z,180,P=dict(stand(f.T),fl=(0,yl,a*.5,pl,0),fr=(0,yr,-a*.5,pr,0)),look=(0,1.2,0))
    f.light((.5,.75,z-1.5),"#dcebff",1.5,4,wrap=.25);f.light((0,2.3,z-.6),"#aebfe6",1.2,5,cone=60,sh=True);f.view((.42,.30,z-1.45),(0,.22,z-.1),40,roll=-4,hand=1.5);f.E(ex=1.25)
@Sh(T_(6,0)-.2)
def b8(f,t,u):
    f.set("hall24");z=hallwalk(f,t,.30,1.6,1.15) if 0 else 0;sp=.30;z=1.75-sp*t;m=f.act("masha",-.12,0,z,176,P=walk(DIM["masha"],f.T,sp,0,2.,.4),mood="fear",look=(.35,1.35,z-1.2),eyes=(.85,.05) if t<.9 else (-.8,.25));v=f.act("vasya",.52,0,z+.12,180,P=walk(DIM["vasya"],f.T,sp,0,.6,.4),mood="fear");l=f.act("lida",-.42,0,z+1.5,180,P=walk(DIM["lida"],f.T,sp,0,0,.4),look=(0,1.,z));f.light((-.3,1.2,z-1.),"#dcebff",1.6,4,wrap=.3);f.light((0,2.65,z+.6),"#aebfe6",1.5,5,d=(0,-1,.5),cone=44,sh=True);f.cam("masha",az=172,el=4,dist=1.55,fov=40,push=.06,off=(-.04,-.07));f.E(ex=1.2,fogk=.05)
@Sh(T_(7,0)-.15)
def b9(f,t,u):
    f.set("hall24");w=ease((t-1.55)/.95);f.act("lida",0,0,2.3,180,P=dict(stand(f.T),fl=(0,0,0,0,-6),fr=(0,0,0,-9*max(0,np.sin(t*7))*(t<1.5),6)),look=(0,1.1,0));f.light((.4,1.1,.9),"#ffe9f2",2.0,4,wrap=.3);f.light((0,2.65,1.3),"#aebfe6",2.0*w,5,d=(0,-1,.6),cone=42,sh=True);f.view((0,.40+.85*w,1.05-.35*w),(0,.12+1.28*w,2.35),38,roll=0,hand=.6);f.E(ex=1.2)
@Sh(T_(8,0)-.18)
def b10(f,t,u):f.set("hall24");lk=(-.0,1.3,-1.);v=f.act("vasya",.24,0,1.3,178,mood="think",look=lk,eyes=(-.85,.0));m=f.act("masha",-.26,0,1.28,182,mood="fear",look=lk,eyes=(.85,.0));f.light((.1,1.1,.1),"#dcebff",1.5,4,wrap=.3);f.cam(("vasya","masha"),az=180,el=2,dist=2.0,fov=41,push=.10,off=(0,-.07));f.E(ex=1.2,fogk=.10)
def slip_(f):
    for q,x,z,a in (("L",.10,2.25,-14),("R",-.09,2.12,9)):f.prop("slip",lambda:slipper(DIM["lida"]),T(x,DIM["lida"]["ank"],z)@Ry(180+a))
@Sh(T_(8,4)-.12)
def b11(f,t,u):
    f.set("hall24");slip_(f);w=t*.55;f.act("lida",.02,0,1.75-.0*t,180,P=dict(walk(DIM["lida"],f.T,.42,0,0,.3)),o=dict(barefoot=1)) if 0 else f.act("lida",.0,0,2.0-.42*t,180,P=walk(DIM["lida"],f.T,.42,0,0,.3),o=dict(barefoot=1),look=(0,1.2,0));f.light((.5,.8,.9),"#dcebff",1.7,4,wrap=.25);f.light((0,2.3,1.6),"#aebfe6",1.1,5,cone=60,sh=True);f.view((.48,.26,.85),(0,.17,2.0),40,roll=3);f.E(ex=1.25)
@Sh(T_(8,7)-.12)
def b12(f,t,u):
    f.set("hall24");v=f.act("vasya",.30,0,1.15,180,mood="fear",look=(0,1.3,-1.),eyes=(-.8,.1));m=f.act("masha",-.26,0,1.13,180,mood="fear",look=(0,1.2,-1.),eyes=(.8,.1));z=2.35-.75*ease(u);l=f.act("lida",.02,0,z,180,P=dict(stand(f.T),cp=12),look=(0,1.0,1.1),tl=np.array([.32,1.42,1.62+.2*(1-u)]),sl="w",wl=ease((t-.3)/.8),tr=np.array([-.30,1.30,1.60+.2*(1-u)]),sr="w",wr=ease((t-.3)/.8),fl_=(0,-.35,1,0,1,0),fr_=(0,-.35,1,0,1,0),o=dict(barefoot=1));f.light((.05,1.0,-.1),"#dcebff",1.4,3.4,wrap=.3);f.light((0,2.65,.95),"#c9d6f4",2.4,5,d=(0,-1,.6),cone=44,sh=True);f.cam((0,1.22,1.1),az=180,el=0,dist=2.3,fov=42,push=.16,off=(0,-.02));f.E(ex=1.2,fogk=.06)
@Sh(T_(9,0)-.15)
def b13(f,t,u):
    f.set("hall24");sp=2.4;z=2.0-sp*t;f.act("vasya",.25,0,z,180,P=walk(DIM["vasya"],f.T,sp,1.),mood="panic",look=(0,1.2,z-2));f.act("masha",-.27,0,z+.12,180,P=walk(DIM["masha"],f.T,sp*.85,1.,1.2),mood="panic",look=(0,1.,z-2));f.act("lida",0,0,3.0-1.4*t,180,P=dict(walk(DIM["lida"],f.T,1.6,1.)),tl=(.22,1.25,.55),wl=1,tr=(-.22,1.25,.55),wr=1,o=dict(barefoot=1));f.light((0,1.2,z-1.1),"#dcebff",2.0,5,wrap=.25);f.light((0,2.65,1.6),"#c9d6f4",2.0,5,cone=60,sh=True);f.cam((0,1.02,z),az=180,el=4,dist=2.35,fov=46,roll=4*np.sin(t*9),hand=4);f.E(ex=1.2)
def dl(f,a,handle=0.,shake=0.):f.prop("leaf%d"%int(round(handle)),lambda h=handle:ST.door(f.ep.tx,num="24",fr=0,handle=h),ST.hinge(a+shake))
def land(f,a=0.,handle=0.,shake=0.,keys=0.,ks=1.):
    f.set("landing",num="24",opn=1);Ld(f);dl(f,a,handle,shake)
    if keys is not None and abs(a)<1:f.prop("keys",ST.keyring,T(-.361,KY,.105)@Rz(keys)@S(ks))
@Sh(T_(10,0)-.2)
def b14(f,t,u):
    a=80*(1-ease((t-.35)/.30));hit=np.exp(-max(0,t-.62)*9)*(t>.62);land(f,a,keys=0);v=f.act("vasya",-.52,0,.95,150,mood="panic",look=(0,1.2,0),tr=np.array([-.25-.1*(a/80),1.12,.32+.42*(a/80)]),sr="w",wr=1,tl=np.array([-.05,1.0,.30+.45*(a/80)]),sl="w",wl=1,cp=14,hl="open",hr="open");f.act("masha",.55,0,1.35,205,mood="panic",look=(0,1.0,0));f.cam((-.02,1.08,.3),az=8,el=4,dist=3.5,fov=43,push=.10,roll=5*hit*np.sin(t*60),hand=1+5*hit)
@Sh(T_(10,4)-.15)
def b15(f,t,u):
    k=ease((t-.15)/.35)*180;land(f,0,keys=k*0);h=np.array([-.361,KY-.01,.150]);v=f.act("vasya",-.80,0,.16,78,mood="grit",look=h,tr=h+[-.075,.015,.045],sr="w",wr=1,hr="fist",fr_=(0,-.1,1,0,1,0));f.light((-.2,1.1,.9),"#dcebff",.7,3);f.cam((-.43,.95,.14),az=22,el=9,dist=1.35,fov=38,push=.10,roll=-3+2*np.sin(k/57),near=.02)
JK=[T_(10,9)-.05,T_(10,10)-.05]
@Sh(T_(10,7)-.12)
def b16(f,t,u):
    j=max([np.exp(-(f.T-q)*5)*(f.T>=q) for q in JK]+[np.exp(-((t-.25)/.12)**2)*.6]);land(f,0,handle=5*round(28*j/5),shake=.9*j*np.sin(f.T*70),keys=14*j*np.sin(f.T*38)+5*np.sin(f.T*6));f.light((-.2,1.1,1.0),"#dcebff",.5,3);f.cam((-.27,.96,.08),az=12,el=5,dist=1.15,fov=37,push=.12,roll=-3,near=.02,hand=1+3*j)
@Sh(T_(10,11)-.12)
def b17(f,t,u):
    land(f,0,keys=4*np.sin(f.T*5));z=1.15+.35*ease(t/1.8);f.act("vasya",.30,0,z,186,P=walk(DIM["vasya"],-f.T,.25,0),mood="fear",look=(0,1.4,.05));f.act("masha",-.40,0,z+.08,172,P=walk(DIM["masha"],-f.T,.25,0),mood="fear",look=(0,1.4,.05));f.cam((0,1.12,.2),az=-2,el=3,dist=3.9,fov=42,push=.10)
def hallin(f,t,rob):
    """изнутри: она у двери"""
    f.set("hall24");o=dict(robe=1) if rob else dict(barefoot=1);return o
@Sh(T_(11,0)-.2)
def b18(f,t,u):
    """маска вниз: под ней соседка"""
    f.set("hall24");w=ease((t-.75)/.5);
    if w<.02:l=f.act("lida",.35,0,3.35,0,P=dict(stand(f.T),cp=6),look=(.35,1.42,5.),o=dict(barefoot=1),tl=(.12,.30,.36),sl="h",wl=ease(t/.6),tr=(-.12,.30,.36),sr="h",wr=ease(t/.6),fl_=(0,1,.2,0,0,-1),fr_=(0,1,.2,0,0,-1))
    else:
        l=f.act("lida",.35,0,3.35,0,P=dict(stand(f.T),cp=6),look=(.35,1.44,5.),o=dict(robe=1),mood="kind",face=dict(lid=.95,mouth="smile",br=.2),tl=np.array([.10,.98,.40]),wl=1,tr=np.array([-.10,.98,.40]),wr=1,hl="fist",hr="fist",nr=6*np.sin(t*1.6));y=1.38-.42*w;f.prop("maskB",lambda:mask_mesh(DIM["lida"],SLOT["lida"]).at(0,-.24,-.12),T(.35,y+.0,3.35+.42+.10*w)@Rx(-30*w)@S(.95))
    f.light((.75,1.7,4.6),"#ffd9c0",1.5,4,wrap=.3);f.light((-.3,2.4,4.2),"#8fa8d8",.9,5);f.cam((.35,1.36,3.4),az=4,el=0,dist=1.95,fov=40,push=.14,off=(0,-.06));f.E(ex=1.15,vg=.95)
def Lk(f):f.light((.2,1.75,2.3),"#ffd9ad",1.9,5,size=.4,wrap=.3);f.light((1.0,2.1,.4),"#ffce94",2.6,7,size=.3,wrap=.3);f.light((-.4,2.6,2.2),"#ffe6c4",1.6,7,cone=75,sh=True,size=.5);f.light((-.75,1.7,-.4),"#7fa0dc",.7,4)
@Sh(T_(12,0)-.12)
def b19(f,t,u):
    f.set("flat47");Lk(f);l=f.act("lida",.05,0,-.05,0,P=dict(stand(f.T),cp=10),o=dict(robe=1),mood="kind",look=(-.4,.95,1.4),tr=(-.20,1.02,.42),wr=1,hr="fist",tl=(.24,1.0,.36),wl=1,hl="open");v=f.act("vasya",.72,0,1.05,212,P=sit_seat(DIM["vasya"],f.T,.45),mood="calm",look=l["face"],mute=True);m=f.act("masha",-.72,0,1.05,148,P=sit_seat(DIM["masha"],f.T,.50),mood="calm",look=l["face"],mute=True);f.cam((0,1.05,.4),az=-3,el=8,dist=3.7,fov=42,push=.12);f.E(tint=(1.08,.98,.90))
@Sh(T_(12,2)-.1)
def b19b(f,t,u):f.set("flat47");Lk(f);l=f.act("lida",0,0,-.05,0,P=dict(stand(f.T),cp=4),o=dict(robe=1),mood="kind",face=dict(mouth="smile",lid=.95),look=(.1,1.3,3.),nr=5*np.sin(t*1.7));f.cam((0,1.40,0),az=3,el=1,dist=1.75,fov=40,push=.12,off=(0,-.06));f.E(tint=(1.08,.98,.90))
@Sh(T_(12,6)-.12)
def b20(f,t,u):
    f.set("flat47");Lk(f);l=f.act("lida",0,0,-.05,14,P=stand(f.T),o=dict(robe=1),mood="kind",face=dict(mouth="smile",lid=.8),look=(.7,1.4,2.2),tr=(-.25,.17,.10),sr="h",wr=1,hr="fist",fr_=(.25,1,.0,0,0,1));f.phone(l,"R",yaw=-64,pitch=0,roll=-12,off=(.02,.07,.02),scale=1.1);f.cam((0,1.38,0),az=-22,el=1,dist=1.9,fov=40,push=.10,off=(0,-.07));f.E(tint=(1.08,.98,.90))
@Sh(T_(13,0)-.2)
def b21(f,t,u):land(f,0,keys=0);m=f.act("masha",-.1,0,1.4,2,mood="think",look=(.6,1.45,2.4));f.act("vasya",.52,0,1.25,-8,mood="fear",look=m["face"]);f.light((.4,1.4,2.7),"#bcd0f4",1.3,4,wrap=.3);f.cam("masha",az=-4,el=4,dist=1.6,fov=40,push=.10,off=(.04,-.08))
@Sh(T_(14,0)-.12)
def b22(f,t,u):
    f.set("landing",num="24");f.light((.4,1.8,2.6),"#cfe0ff",1.2,4);s=0 if f.T<T_(14,3) else 1;f.ep.r.screen(1,U2.files(1 if t>.75 else 0,"03:21",t));handphone(f,1,(0,1.32,1.6),yaw=6-5*u,pitch=-3,roll=-3);f.view((.02,1.33,3.15-.35*ease(u)),(0,1.29,1.6),40,roll=2);f.E(bl=.35)
@Sh(T_(14,7)-.12)
def b23(f,t,u):land(f,0,keys=3*np.sin(f.T*4));f.act("vasya",.26,0,1.2,6,mood="sad",look=(.0,1.0,4.));f.act("masha",-.28,0,1.2,-4,mood="sad",look=(.1,1.0,4.));f.cam((0,1.15,1.1),az=0,el=9,dist=2.9+1.5*ease(u),fov=43,roll=-2);f.E(vg=1.0)
@Sh(T_(14,12)-.12)
def b24(f,t,u):f.set("landing",num="24");f.light((.4,1.8,2.6),"#cfe0ff",1.2,4);f.ep.r.screen(1,U2.dialing(num="112"[:min(3,1+int(t/.28))],t=t));handphone(f,1,(0,1.32,1.6),yaw=-6,pitch=-3,roll=3,thumb=.6*abs(np.sin(t*11))*(t<.9));f.view((.02,1.33,3.1-.2*u),(0,1.29,1.6),40,roll=-2);f.E(bl=.35)
@Sh(T_(15,0)-.55)
def b25(f,t,u):f.set("landing",num="24");f.light((.4,1.8,2.6),"#cfe0ff",1.2,4);f.ep.r.screen(1,U2.dialing(t=t,on=True));handphone(f,1,(0,1.32,1.6),yaw=4,pitch=-3,roll=-2);f.view((.02,1.33,3.0-.3*u),(0,1.31,1.6),40,roll=1);f.E(bl=.35)
@Sh(T_(15,2)-.1)
def b25b(f,t,u):
    land(f,0,keys=0);v=f.act("vasya",.12,0,1.3,-4,mood="relief" if t<1.2 else "think",look=(-.5,1.25,3.),tr=(-.245,.15,.08),sr="h",wr=1,hr="fist",fr_=(.2,1,0,0,0,1));f.phone(v,"R",yaw=-70,roll=-10,off=(.02,.07,.03),scale=1.1);f.light((-.6,1.5,2.7),"#bcd0f4",1.3,4,wrap=.3);f.cam("vasya",az=-12,el=2,dist=1.75,fov=40,push=.08,off=(-.02,-.09))
    def P(im):
        q=ease((f.T-T_(15,5)+.1)/.25)
        if q>0:U2.big(im,"20:00",540,560-30*(1-q),250,(255,154,31),q,16)
    f.post.append(P)
@Sh(T_(16,0)-.45)
def b26(f,t,u):f.set("landing",num="24");f.light((.4,1.8,2.6),"#cfe0ff",1.2,4);f.ep.r.screen(1,U2.incoming(t=t,clock="03:21"));s=.012*np.sin(t*70)*(int(t*1.6)%2==0);handphone(f,1,(s,1.32,1.6),yaw=-4,pitch=-3,roll=2+s*120);f.view((.02,1.33,3.1-.3*u),(0,1.30,1.6),40,roll=-1);f.E(bl=.35)
@Sh(T_(16,4)-.12)
def b27(f,t,u):land(f,0,keys=0);v=f.act("vasya",.05,0,1.3,2,mood="fear" if t<.7 else "panic",face=dict(mouth="rest"),look=(-.3,1.25,3.) if t<.7 else (.2,1.35,3.4),tr=(-.245,.15,.08),sr="h",wr=1,hr="fist",fr_=(.2,1,0,0,0,1));f.phone(v,"R",yaw=-70,roll=-10,off=(.02,.07,.03),scale=1.1);f.light((-.6,1.5,2.7),"#bcd0f4",1.3,4,wrap=.3);f.cam("vasya",az=6,el=1,dist=1.5-.25*ease(u),fov=40,off=(-.01,-.06),roll=-2)
@Sh(T_(17,0)-.2)
def b28(f,t,u):
    f.set("stairs");c=f.act("cop",.0,step(3.4),3.4,184,mood="cold",look=(.35,1.2,.6),tr=(-.235,.17,.06),sr="h",wr=1,hr="fist",fr_=(.2,1,0,0,0,1));f.phone(c,"R",yaw=-70,roll=-10,off=(.02,.07,.03),scale=1.1);f.light((.7,1.3,2.0),"#a9c4ea",1.0,4,wrap=.2);f.light((0,1.5,5.4),"#8fb4e8",3.4,8,cone=85,size=.5);f.cam("cop",az=176,el=-8,dist=1.75,fov=41,push=.16,off=(0,-.10),roll=-2);f.E(ex=1.2,vg=1.)
@Sh(T_(17,4)-.12)
def b29(f,t,u):land(f,0,keys=0);m=f.act("masha",0,0,1.4,0,mood="fear",look=(.05,.75,2.4),tl=(.03,.50,.28),wl=ease((t-.5)/.5)*0,tr=(-.02,.56,.24),wr=ease((t-.4)/.5),hr="fist",fr_=(.8,.5,.1,0,0,1));f.light((.4,1.3,2.8),"#bcd0f4",1.5,4,wrap=.3);w=ease(u);f.view((.05,1.05-.10*w,3.35-.75*w),(.02,.98-.28*w,1.4),38,roll=2)
@Sh(T_(18,0)-.2)
def b30(f,t,u):land(f,0,keys=3*np.sin(f.T*4));v=f.act("vasya",.29,0,1.15,-8,mood="think",look=(-.28,.85,1.6) if t<1.6 else (0,1.2,4.));m=f.act("masha",-.28,0,1.2,8,mood="fear",look=(.35,1.45,1.6) if t<1.6 else (0,1.1,4.),tl=(.06,.52,.27),wl=1,tr=(-.06,.52,.27),wr=1,hl="fist",hr="fist");f.light((.1,1.6,3.0),"#bcd0f4",1.6,5,wrap=.3);f.cam((0,1.08,1.15),az=0,el=3,dist=3.35,fov=42,push=.08,off=(0,-.14))
ep.cards=(T_(18,0),T_(18,2),"Отдать куртку","Проверить куртку")
def sound():
    from aud import Mix,behind;import aud as Q
    a=Mix(ep,fx={11:lambda x:behind(x,1500),17:lambda x:Q.spk(x,330,3000,2.0),15:lambda x:Q.spk(x)});n=times(ep);t=T_;e=ep.dur
    a.bed([(0,.9),(n["b4"],.35),(n["b5"],.6),(n["b7"],.55),(n["b8"],.30),(n["b9"],.0),(n["b10"],.0),(n["b10"]+.8,.35),(n["b12"],.7),(n["b13"],1.),(n["b14"]+.6,.55),(n["b16"],.6),(n["b18"],.25),(n["b19"]-.05,.25),(n["b19"],.05),(n["b21"]-.05,.05),(n["b21"],.4),(n["b23"],.75),(n["b24"],.3),(n["b25"],.15),(n["b26"],.3),(n["b27"],.7),(n["b28"],.8),(n["b30"],.9),(e-.3,1.),(e,0)],g=-11.5,
     tense=[(0,.9),(n["b4"],.3),(n["b6"],.5),(n["b8"],.2),(n["b9"],0),(n["b10"]+.8,.1),(n["b11"],.6),(n["b12"],.9),(n["b13"],1),(n["b14"]+.6,.3),(n["b18"],.4),(n["b19"],0),(n["b21"],.1),(n["b23"],.5),(n["b24"],0),(n["b27"],.6),(n["b28"],.8),(n["b30"],.5),(e,.8)])
    a.sting(0,-11,1.6,.5);a.heart(.3,n["b4"],.95,-12,3);a.rise(n["b2"],n["b3"]-n["b2"],-20,60,260);a.heart(n["b5"],n["b7"],.8,-13)
    a.steps(np.arange(n["b6"]+.2,n["b7"]-.1,.52),-20)
    for k,q in enumerate(SL):a.steps([q-.02],-8,"slip");a.cue(q+.02,Q.squelch(.10) if 0 else Q.nz(.08,700,3500)*np.exp(-60*Q.U(.08)),-15,"шлёп")
    a.steps(np.arange(n["b8"]+.1,n["b9"]-.1,.62),-17,"slip");a.steps([n["b9"]+.45,n["b9"]+1.0],-15,"slip");a.cue(n["b9"]+1.55,Q.bonk() if 0 else Q.creak(.7),-23,"тишина")
    a.steps([n["b10"]+.15,n["b10"]+.75],-14,"slip");a.cue(n["b11"]+.05,Q.rustle(.25),-20,"снял");a.steps(np.arange(n["b11"]+.3,n["b13"]-.1,.55),-21,"bare");a.rise(n["b12"],n["b13"]-n["b12"],-13,70,900);a.heart(n["b11"],n["b13"],.6,-12,4)
    a.hit(n["b13"]+.02,-7);a.steps(np.arange(n["b13"]+.05,n["b14"]+.3,.17),-11,"run");a.steps(np.arange(n["b13"]+.1,n["b14"]+.2,.19),-14,"bare");a.cue(n["b14"]+.63,Q.clang(98,1.1),-6,"дверь!");a.cue(n["b14"]+.63,Q.thumpw(),-6,"дверь!")
    for k in (.18,.34):a.cue(n["b15"]+k,Q.clack(),-11,"ключ")
    for q in JK+[n["b16"]+.22]:a.cue(q,Q.metal(.35,190),-11,"ручка");a.cue(q+.06,Q.knock(),-15,"дверь")
    a.sting(t(11,0)-.55,-15,1.6,.4);a.cue(n["b18"]+.8,Q.rustle(.4),-22,"маска");a.whoosh(n["b19"]-.25,.45,-20);a.cue(n["b19"]+.1,Q.slurp(.5) if 0 else Q.bub(520,.2),-26,"чай");a.cue(n["b19"],Q.pad((220,262,330),n["b21"]-n["b19"]-.1),-26,"уют")
    a.whoosh(n["b21"]-.25,.4,-20,False);a.click(n["b22"],-17);a.cue(t(14,3)-.05,Q.click(),-17,"запись");u=Q.U(1.6);a.cue(t(14,3)+.15,Q.fade(np.sin(Q.tau*np.cumsum(660+240*np.sin(Q.tau*.62*u))/48000),.05,.2),-25,"сирена из телефона");a.hit(t(14,7)-.05,-9)
    for k in range(3):a.cue(n["b24"]+.06+k*.28,Q.ding(941+k*130,.14),-19,"цифра")
    a.dial(n["b24"]+1.0,1,-21);a.click(n["b25"]+.05,-18);a.cue(t(15,5)-.05,Q.tick(True),-13,"таймер");a.hit(t(15,5),-12)
    a.ring(n["b26"]+.02,2,-15,1.4);a.ring(n["b26"]+.02,2,-20,1.4,True);a.click(n["b27"]+.02,-16);a.sting(t(16,8)-.05,-9,2.);a.heart(n["b28"],n["b30"],.9,-13,2);a.hit(t(17,7),-10);a.rise(e-1.7,1.6,-15,60,420);a.heart(n["b30"]+.2,e-.3,.85,-13,3)
    a.master("/home/claude/svid/a06.wav")
if __name__=="__main__":cli(ep,6,sound)
