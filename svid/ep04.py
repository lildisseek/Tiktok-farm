import sys;sys.path.insert(0,"/home/claude/svid/eng")
from show import *
SC=float(sys.argv[2]) if len(sys.argv)>2 else 1.
ep=Ep(4,"Пароль",W=int(1080*SC),H=int(1920*SC),gaps={1:.25,2:.35,4:.45,5:.55,6:.5,7:.45,8:.55,9:1.3,10:.45,11:.55,12:.25,13:.4,14:.7,15:.55},tail=2.4)
T=ep.T;S=ep.shot
def Ls(f,key=(0,1.9,3.0),k=1.6,blue=1.,dn=1.,col="#c9dcff"):
    """холодный свет лестницы: ключ у лиц, плафоны внизу, площадка тёмная"""
    f.light(key,col,k,7,size=.5,wrap=.25);f.light((0,2.95,1.0),"#a9c4ea",1.7*dn,9,cone=72,sh=True,size=.5);f.light((0,1.5,5.4),"#8fb4e8",3.2*blue,8,cone=85,size=.5);f.light((0,-1.0,8.4),"#7fa8e6",3.*blue,8);f.E(fogk=.05,ex=1.35)
CX,CZ=.26,3.44;CY=step(CZ)
def duo(f,mm="fear",cm="cold",reach=1.,ml=None,cw=196,my=8,**k):
    m=f.act("masha",-.40,0,2.32,my,mood=mm,look=(CX,CY+1.45,CZ) if ml is None else ml,tl=(.14,.60,.34),wl=.6,**k)
    c=f.act("cop",CX-.08,CY,CZ,cw,mood=cm,look=m["face"],tr=(-.33,.60,2.70),sr="w",wr=reach,hr="open",cp=14*reach,hy=.03);return m,c
@S(0)
def s1(f,t,u):f.set("stairs");duo(f);Ls(f,(-1.4,1.7,3.1),2.2);f.cam(("masha","cop"),az=-66,el=4,dist=3.85,fov=43,push=.14,off=(-.02,-.26),roll=-3)
@S(T(1,1)-.25)
def s2(f,t,u):f.set("stairs");v=f.act("vasya",-.2,0,.6,4,mood="panic",look=(0,1.0,3.2),tr=(-.30,1.12,.50),wr=1,hr="open");Ls(f,(.7,1.9,2.2),2.4);f.cam("vasya",az=8,el=-4,dist=1.75,fov=40,push=.14,off=(0,-.10),roll=3)
@S(T(2,0)-.1)
def s3(f,t,u):
    f.set("stairs");w=seg(t,.3,1.0);duo(f,"panic",ml=np.array([.2,1.2,3.4])*(1-w)+np.array([-.9,1.2,.2])*w);Ls(f,(-.9,1.5,3.3),2.2);f.cam("masha",az=-20,el=3,dist=1.75,fov=40,push=.08,off=(-.02,-.09))
@S(T(2,"Рука")-.1)
def s4(f,t,u):
    f.set("stairs");m=f.act("masha",-.40,0,2.32,14,mood="panic",look=(CX,CY+1.45,CZ),al=(6,14,20));sh=.012*np.sin(t*7);c=f.act("cop",CX-.08,step(3.12),3.12,200,mood="smile",look=m["face"],tr=(-.262,.80+sh,2.60-.03*u),sr="w",wr=1,hr="open",cp=12,fr_=(.12,-.12,1,-1,0,0));Ls(f,(-1.2,1.3,3.2),2.4);f.cam((-.27,.76,2.47),az=-62,el=6,dist=1.45,fov=36,push=.18,roll=-4);f.E(vg=.95)
@S(T(3,0)-.12)
def s5(f,t,u):f.set("stairs");duo(f,"fear","smile");Ls(f,(-.5,1.7,2.2),2.6);f.cam("cop",az=190,el=-9,dist=1.55,fov=40,push=.10,off=(0,-.12),roll=-2)
@S(T(3,"отведу")-.1)
def s6(f,t,u):f.set("stairs");v=f.act("vasya",-.2,0,.6,6,mood="think",look=(.2,.9,3.3),eyes=(.2,.1) if t<.8 else (-.8,.15),tr=(-.20,.92,.40),wr=1,hr="fist");Ls(f,(.8,1.8,2.1),2.);f.cam("vasya",az=-14,el=2,dist=1.6,fov=40,push=.06,off=(0,-.13))
def dad(f,z=-.52,x=-.85,mood="fear",sh=0.,tape=False,**k):
    q=sit_seat(DIM["papa"],f.T,.34,out=.02);p=f.act("papa",x,0,z-.28,6,P=q,mood=mood,face=dict(tape=tape),tl=(.05,.46,.50),wl=1,tr=(-.05,.46,.50),wr=1,hl="fist",hr="fist",nw=sh,**k);rope(f,p);return p
def rope(f,p):
    a=(p["handL"][:3,3]+p["handR"][:3,3])/2;W=p["W"]
    def mk():
        P=[]
        for k in range(3):P.append(tube([(.095*np.cos(q),(-.022+.022*k),.055*np.sin(q)) for q in np.linspace(0,2*PI,13)],.0125,6,"#a58d5e"))
        return join(P+[ball(.03,.026,.03,7,5,"#b89c68").at(0,.0,.062)])
    A=np.eye(4);A[:3,:3]=W[:3,:3];A[:3,3]=a+np.array([0,.012,0]);f.prop("rope",mk,A)
@S(T(4,0)-.12)
def s7(f,t,u):
    f.set("stairs");dad(f,x=-.50,sh=14*np.sin(t*9)*seg(t,.4,.8));v=f.act("vasya",.27,0,1.0,10,mood="fear",look=(.5,1.2,3.4),tr=(-.20,.92,.40),wr=1,hr="fist");Ls(f,(.9,1.7,2.3),1.9);f.light((-.9,1.5,1.0),"#b8cff2",1.0,3.5);f.cam((-.06,.98,.4),az=-2,el=6,dist=3.3,fov=42,push=.14,off=(0,-.05))
@S(T(4,"Связанный")-.1)
def s8(f,t,u):
    d=f.set("wall8");p=f.act("papa",0,0,.36,0,P=sit_seat(DIM["papa"],f.T,.42),mood="panic",tl=(.05,.53,.47),wl=1,tr=(-.05,.53,.47),wr=1,hl="fist",hr="fist",nw=16*np.sin(t*8.5)*(1-seg(t,1.2,1.7)));rope(f,p);f.prop("sensor",lambda:sensor(1),mesh_T(d["sensor"]));f.cam((0,1.0,.5),az=0,el=2,dist=2.75,fov=40,push=.12);f.torch(9,24)
def mesh_T(p):from_=np.eye(4);from_[:3,3]=p;return from_
def Lh(f):f.light((1.2,1.35,-.2),"#ffcf93",2.4,7,size=.3,wrap=.3);f.light((0,2.7,1.8),"#ffe6c4",2.6,8,cone=75,sh=True,size=.5);f.light((-1.4,1.8,-.4),"#6f96d8",.8,4)
@S(T(5,0)-.15)
def s9(f,t,u):
    f.set("home");Lh(f);p=f.act("papa",.18,0,.0,-14,P=dict(stand(f.T),hy=.44,hz=-.05,fl=(.02,0,.34,0,0),fr=(0,.0,-.30,35,0),cp=8),mood="kind",look=(-.55,.95,.75),tr=(-.40,.80,.30),wr=1,hr="point",prr=(-1,-.7,-.2),fr_=(0,1,.05,0,0,-1));m=f.act("masha",-.48,0,.92,158,mood="calm",look=p["face"]);v=f.act("vasya",.62,0,1.02,205,mood="calm",look=p["face"]);f.cam((0,1.0,.4),az=-6,el=6,dist=3.3,fov=42,push=.08,off=(0,-.08))
@S(T(5,"Папа")-.1)
def s10(f,t,u):
    f.set("home");Lh(f);p=f.act("papa",.18,0,.0,-10,P=dict(stand(f.T),hy=.44,hz=-.05,fl=(.02,0,.34,0,0),fr=(0,.0,-.30,35,0),cp=10),mood="kind",look=(-.42,.95,.9),tr=(.0,-.045,.335),sr="h",wr=seg(t,.1,.5),hr="point",prr=(-.9,-.8,.1),fr_=(0,1,-.10,0,0,-1));f.act("masha",-.50,0,.95,165,mood="calm",look=p["face"]);f.cam("papa",az=-10,el=3,dist=1.75,fov=41,push=.08,off=(-.10,-.14))
@S(T(5,"На",0)-.1)
def s11(f,t,u):
    f.set("home");Lh(f);m=f.act("masha",0,0,.9,0,mood="calm",look=(.35,1.35,2.2),nr=6*np.sin(t*2),np=7*max(0,np.sin(t*7))*(t<1.0));f.light((.6,1.6,2.0),"#ffc98a",1.6,4);f.cam("masha",az=6,el=5,dist=1.7,fov=40,push=.10,off=(0,-.10));f.E(ex=1.05)
@S(T(6,0)-.35)
def s12(f,t,u):f.set("stairs");duo(f,"brave","smile");Ls(f,(-.5,1.5,3.5),2.5);f.cam("masha",az=-4,el=9,dist=1.6,fov=40,push=.10,off=(.03,-.10),roll=2)
@S(T(7,0)-.15)
def s13(f,t,u):f.set("stairs");duo(f,"fear","smile",reach=1-.4*seg(t,.3,1.2));Ls(f,(-.45,1.75,2.3),2.6);f.cam("cop",az=186,el=-6,dist=1.7,fov=40,push=.08,off=(0,-.12))
@S(T(7,"Улыбается")-.1)
def s14(f,t,u):
    f.set("stairs");m,c=duo(f,"fear","smile",reach=.6);Ls(f,(-.45,1.75,2.3),2.6);k=T(7,"и")-T(7,"Улыбается")+.1
    f.cam("cop",az=184,el=-3,dist=1.42,fov=38,push=.22,off=(0,-.03),roll=2);f.E(vg=1.05)
@S(T(8,0)-.25)
def s15(f,t,u):
    f.set("stairs");w=seg(t,0,.5);duo(f,"fear","smile",reach=.6,ml=np.array([.3,1.3,3.4])*(1-w)+np.array([-1.2,1.35,2.1])*w,my=-6);Ls(f,(-1.1,1.5,3.1),2.4);f.cam("masha",az=-34,el=3,dist=1.35,fov=39,push=.12,off=(-.03,-.06),roll=-3)
@S(T(8,"сухой",end=True)+.25)
def s16(f,t,u):
    f.set("stairs");c=f.act("cop",CX-.08,CY,CZ,186,mood="smile",look=(-.2,1.4,1.0),nr=2);y=CY+.10+1.75*ease(u);f.L=[];f.light((0,1.5,5.4),"#8fb4e8",1.6,8,cone=85,size=.5);f.cam((CX-.08,CY+1.02,CZ),az=182,el=3,dist=3.1,fov=41,push=.06);f.torch(30,10,tgt=(CX-.08,y,CZ));f.E(ex=1.2)
@S(T(9,0)-.12)
def s17(f,t,u):f.set("rainwin");f.light((0,2.4,2.2),"#8fb0e0",1.4,6);f.light((0,3.,-2),"#7fa0d8",1.2,8);f.cam((0,1.95,0),az=-9,el=2,dist=2.7,fov=44,push=.14,roll=1.5)
@S(T(9,6)-.15)
def s18(f,t,u):
    f.set("stairs");c=f.act("cop",CX-.08,CY,CZ,184,mood="smile",look=(-.2,1.4,1.0));f.light((0,1.5,5.4),"#8fb4e8",1.6,8,cone=85,size=.5);x=CX-.08+.34*np.cos(u*2.6+.3);f.cam((x,CY+1.45+.26*np.sin(u*2.6+.3),CZ),az=184,el=8,dist=1.15,fov=36);f.torch(3.2,17);f.E(ex=1.15)
@S(T(10,0)-.12)
def s19(f,t,u):f.set("stairs");duo(f,"fear","smile" if t<.55 else "cold",reach=.5);Ls(f,(-.45,1.6,2.3),2.3);f.cam("cop",az=180,el=-12,dist=1.35,fov=40,push=.14,off=(0,-.05),roll=-3)
@S(T(10,"всё")-.15)
def s20(f,t,u):
    fac(f,{8:1.});c=f.act("cop",-.05,FH*7+.42,-.75,8,mood="cold",look=(0,FH*7+1.2,6));f.cam((0,FH*7+1.35,0),az=-3,el=-7,dist=10.5,fov=38,push=.36);f.E(rain=.55)
def fac(f,lit):
    f.set("facade");f.light((0,FH*8,9),"#7d9bd0",3.0,30)
    for i,v in lit.items():
        if v>.02:A=np.eye(4);A[1,3]=FH*(i-1);f.prop(f"fl{i}",lambda i=i:facade_lit(f.ep.tx,i),A,sh=False);f.glow.append(("spot",(0,FH*(i-1)+1.5,.25),2.4,"#ffb24a",.32*v))
@S(T(11,0)-.12)
def s21(f,t,u):
    f.set("stairs");w=back(t/.22);p=np.array([-.235,.66,2.60]);sh=3*np.sin(t*30)*seg(t,.2,.3)*(1-u)
    m=f.act("masha",-.40+.10*w,0,2.32+.06*w,20,mood="panic",look=(CX,CY+1.4,CZ),tl=p,sl="w",wl=1,cr=-8*w,pr=-4*w,tr=(-.25,.85,.05),wr=.8*w,nr=sh);c=f.act("cop",CX-.08,step(3.3),3.42-.10*w,200,mood="angry",look=m["face"],tr=p+[.02,.01,.10],sr="w",wr=1,hr="fist",cp=13,hy=.04);Ls(f,(-1.3,1.6,3.1),2.5);f.cam(("masha","cop"),az=-64,el=5,dist=3.35-.25*w,fov=43,off=(-.02,-.26),roll=4+sh*.4)
@S(T(11,"Ты")-.1)
def s22(f,t,u):
    f.set("stairs");w=back(t/.25);g=seg(t,.30,.42)*(1+.12*np.sin(t*50));v=f.act("vasya",-.2,0,.7,4,mood="grit",look=(.2,1.2,3.4),tr=(-.12,1.05+.22*w,.58),wr=1,hr="fist",ar=(30,12,60));Ls(f,(.9,1.7,2.3),1.4);f.phone(v,"R",yaw=180,pitch=0,led=g*.62,off=(.0,.02,.105),scale=1.35);f.light((-.25,1.35,1.5),"#dcebff",1.1*g,3);f.cam("vasya",az=4,el=-3,dist=1.85,fov=42,push=.10,off=(0,-.14));f.E(bl=.55+.35*g)
@S(T(11,"прямо")-.05)
def s23(f,t,u):
    f.set("stairs");w=seg(t,.02,.22);c=f.act("cop",CX-.08,CY,CZ+.06*w,190,mood="shut",tl=(-.08,.27,.34),sl="h",wl=w,tr=(.10,.30,.36),sr="h",wr=w,cp=-12*w,np=-8*w,hl="open",hr="open");f.light((0,1.5,5.4),"#8fb4e8",1.6,8,cone=85,size=.5);f.cam("cop",az=184,el=-4,dist=1.9,fov=41,off=(0,-.12),roll=3*np.sin(t*9)*(1-u));f.torch(9,24);f.E(bl=.7,ex=1.2+.6*np.exp(-t*7))
@S(T(12,0)-.12)
def s24(f,t,u):
    d=f.set("wall8");p=f.act("papa",0,0,.36,0,P=sit_seat(DIM["papa"],f.T,.42),mood="panic",look=(.2,1.4,3.),cp=14+3*np.sin(t*9),tl=(.05,.53,.47),wl=1,tr=(-.05,.53,.47),wr=1,hl="fist",hr="fist",br=2);rope(f,p);f.cam("papa",az=-8,el=-2,dist=1.5,fov=42,push=.16,off=(0,-.10),roll=-3);f.torch(3.4,32)
@S(T(12,"Ему",0)-.05)
def s25(f,t,u):f.set("stairs");m=f.act("masha",.0,0,1.6,0,mood="panic",look=(-.5,1.0,-1.) if t<.5 else "cam_",cr=2,tl=(.03,.62,.24),wl=0) if 0 else f.act("masha",.0,0,1.6,0,mood="panic",look=(.05,1.15,4.),br=2);Ls(f,(.7,1.5,3.0),2.4);f.cam((0,.98,1.6),az=2,el=2,dist=2.0,fov=39,push=.22,off=(.02,-.06));f.L.append(Light((.35,.95,2.6),"#ffffff",.9,2.2,d=(-.25,-.12,-1),cone=17,soft=.8))
@S(T(13,0)-.15)
def s26(f,t,u):
    f.set("stairs");sp=2.6;z=1.6-sp*t*.72
    for k,(x,dz,kd) in enumerate(((.38,.55,"vasya"),(-.40,0,"masha"))):zz=z+dz;D=DIM[kd];y=step(zz) if zz<-.4 else 0;y=max(0,(-.4-zz)/.30*.17) if zz<-.4 else 0;f.act(kd,x,min(y+.02,1.53),zz,180,P=walk(D,f.T,sp*(1. if kd=="vasya" else .8),1.,k*2.),mood="panic")
    Ls(f,(0,2.6,-2.4),2.6);f.cam((0,1.35,z-.1),az=176,el=20,dist=2.7,fov=46,push=.0,off=(0,.05),roll=3*np.sin(t*7),hand=3)
@S(T(13,"Девятый")-.1)
def s27(f,t,u):
    f.set("stairs",num="9");Ls(f,(0,2.6,-3.0),2.6);f.view((.2-.5*u,2.45,-2.2),(.55,2.30,-4.7),40,roll=-6+3*u,hand=2.5)
def Ll(f,k=1.):f.light((0,2.05,-.9),"#ffc77a",4.6*k,6.5,size=.35,wrap=.2);f.light((0,3.1,1.9),"#9fb8de",1.5,7,cone=70,sh=True,size=.5);f.light((0,1.5,3.6),"#8fb0e4",.7,5)
@S(T(13,"Лифт")-.12)
def s28(f,t,u):
    d=f.set("lift");f.items.append((f.ep.getset("cabset")["key"],np.eye(4)[None]));Ll(f);z=2.0-.35*ease(t/1.6);f.act("vasya",.27,0,z,180,P=stand(f.T),mood="fear",hy=.02);f.act("masha",-.30,0,z-.12,182,P=stand(f.T,seed=2.),mood="fear");f.cam((0,1.38,.6),az=0,el=3,dist=4.5,fov=43,push=.16,off=(0,-.02))
@S(T(14,0)-.15)
def s29(f,t,u):f.set("panel");f.light((.3,.9,1.4),"#ffd9a0",2.0,5,size=.4);f.light((.02,.16,.30),"#ff4a2a",.55+.12*np.sin(t*5),1.2);f.cam((0,.12,0),az=-10,el=4,dist=1.75,fov=40,push=.28,roll=-3);f.glow.append(("spot",(0,.18,.05),.34,"#ff3a20",.5))
@S(T(14,"Это")-.15)
def s30(f,t,u):
    f.set("lift");m=f.act("masha",-.25,0,1.1,14,mood="fear",look=(.35,1.45,1.6));v=f.act("vasya",.27,0,1.0,-12,mood="fear",look=m["face"] if t<.9 else (0,1.3,-1.));f.light((0,1.7,2.0),"#ffc77a",2.6,5,size=.4,wrap=.3);f.light((0,3.1,1.9),"#9fb8de",1.2,7,cone=70,sh=True,size=.5);f.cam(("vasya","masha"),az=4,el=2,dist=2.75,fov=41,push=.08,off=(0,-.16))
@S(T(15,0)-.2)
def s31(f,t,u):
    f.set("lift");f.items.append((f.ep.getset("cabset")["key"],np.eye(4)[None]));Ll(f,.8);m=f.act("masha",-.27,0,1.45,10,mood="fear",look=(.1,1.2,4.));v=f.act("vasya",.28,0,1.35,-6,mood="think",look=(-.1,1.35,4.) if t<2.4 else (1.6,1.3,3.2));f.light((.2,1.6,3.0),"#a9c0ea",1.7,5,wrap=.3);f.cam((0,1.12,1.4),az=0,el=2,dist=3.35,fov=42,push=.07,off=(0,-.16))
ep.cards=(T(15,0),T(15,"Или"),"Поехать на лифте","Спрятаться на балконе")
def sound():
    from aud import Mix,behind,spk
    import aud as Q
    T_=ep.T;a=Mix(ep);t=[x[0] for x in sorted(ep.SH,key=lambda q:q[0])]+[ep.dur];n={fn:tt for tt,fn,_ in ep.SH}
    a.bed([(0,.9),(n["s3"],.7),(n["s5"],.55),(n["s9"]-.1,.6),(n["s9"]+.2,.10),(n["s12"]-.1,.10),(n["s12"]+.1,.0),(n["s13"],.05),(n["s13"]+.6,.6),(n["s14"],.8),(n["s15"],.35),(n["s16"],.5),(n["s17"],.5),(n["s19"],.9),(n["s21"],1.),(n["s26"],1.),(n["s28"],.7),(n["s31"],.9),(ep.dur-.4,1.),(ep.dur,0)],
     g=-11.5,tense=[(0,.5),(n["s3"],.3),(n["s4"],.7),(n["s5"],.2),(n["s8"],.4),(n["s9"],0),(n["s13"],0),(n["s14"],.7),(n["s15"],.1),(n["s16"],.5),(n["s17"],.1),(n["s19"],.5),(n["s21"],1),(n["s24"],.7),(n["s26"],.8),(n["s28"],.2),(n["s29"],.7),(n["s31"],.6),(ep.dur,.9)])
    a.sting(.0,-9);a.heart(1.6,n["s5"],1.0,-13,3);a.rise(n["s4"]-.2,2.6,-19,70,300);a.hit(n["s7"]+.05,-10);a.sting(T_(4,"Связанный")-.05,-13,1.6,.5)
    a.whoosh(n["s9"]-.25,.5,-19);a.cue(n["s9"],Q.pad((196,247,294,392),n["s12"]-n["s9"]-.3),-24,"тёплый аккорд",du=1.)
    for k in np.arange(n["s9"]+.3,n["s12"]-.3,.5):a.cue(k,Q.tick(int(k*2)%2==0,.6),-31,"часы")
    a.rain(n["s9"],n["s12"],-22,True,.2,.2);a.whoosh(n["s12"]-.3,.4,-19,False)
    a.heart(n["s13"]+.4,n["s15"],.9,-14,4);a.rise(n["s14"],n["s15"]-n["s14"]-.05,-18,80,700)
    a.click(n["s16"]+.02,-13);a.cue(n["s16"]+.1,Q.nz(1.2,100,240)*.5,-30,"гул фонаря");a.hit(n["s16"]+.75,-11)
    a.thunder(n["s17"]-.05,-9);a.rain(n["s17"],n["s18"],-9,False,.02,.05);a.rain(n["s18"],n["s20"],-21,True);a.sting(T_(9,"капли")-.02,-13,1.4,.6)
    a.hit(n["s19"]+.5,-9);a.rain(n["s20"],n["s21"],-11,False,.02,.05);a.thunder(n["s20"]+.35,-12);a.heart(n["s20"],n["s21"],.8,-13,3)
    a.cue(n["s21"]+.02,Q.rustle(.35),-11,"ткань");a.hit(n["s21"]+.06,-7);a.click(n["s22"]+.28,-10);a.cue(n["s22"]+.30,Q.shing(.8),-19,"вспышка");a.cue(n["s23"],Q.gasp(.4),-15,"вздох");u=Q.U(2.);a.cue(n["s22"]+.32,Q.fade(np.sin(Q.tau*3150*u)*np.exp(-1.8*u),.01,.5),-33,"звон")
    a.sting(n["s25"]+.95,-9,1.8);a.heart(n["s25"]+.3,n["s26"],.6,-12,2)
    a.steps(np.arange(n["s26"]+.02,n["s28"]-.1,.19),-13,"run");a.steps(np.arange(n["s26"]+.10,n["s28"]-.1,.23),-17,"run",.3);[a.cue(k,Q.gasp(.26),-22,"дыхание") for k in np.arange(n["s26"]+.3,n["s28"]+1.2,.55)]
    a.bell(T_(13,"Лифт")-.25,-15);a.cue(n["s28"]+.05,Q.nz(3.,50,130)*.6,-24,"гул лифта");a.click(T_(14,"пять")-.12,-12);a.sting(T_(14,"пять")-.02,-10,2.2);a.cue(n["s29"],Q.nz(n["s31"]-n["s29"],98,104),-30,"гудение")
    a.steps(T_(15,0)+np.array([.55,1.35,2.10,2.80,3.45,4.05]),-19,"shoe",-.3);a.rise(ep.dur-1.7,1.6,-15,60,420);a.heart(T_(15,0)+.2,ep.dur-.3,.85,-13,4)
    a.master("/home/claude/svid/a04.wav")
if __name__=="__main__":
    from common import cli
    cli(ep,4,sound)
