from common import *
ep=mk(10,"Красный зонт",gaps={1:.45,2:.55,3:.55,4:.75,5:.55,6:.55,7:.65,8:.55,9:.55,10:.60,11:.55,12:.70,13:.65,14:.80},sgap={(1,0):.4,(1,1):.3},tail=2.4)
if __name__=="__main__" and len(sys.argv)>1 and sys.argv[1]=="t":cli(ep,10,None);sys.exit()
from ep10lib import *
import badge as BG
T_=ep.T;Sh=ep.shot
def back_(f):f.set("landglow");f.prop("pane",ST.pane,T(0,0,1.35),sh=False)
@Sh(0)
def g1(f,t,u):
    back_(f);inlift(f,.40,0,.5,rail=0);Lslit(f,.35,.8);s=.006*np.sin(t*19);p=np.array([s,1.20+.01*np.sin(t*3),-.42]);wetarm(f,p,sh=(.05,1.38,.10),hand="fist",fd=(0,-.18,1,0,1,.2),sil=0);drops(f,p+np.array([0,-.05,-.02]),7,seed=2,sz=.6);m=f.act("masha",-.02,.02,-.90,0,mood="panic",look=(0,1.45,.3),tr=(p[0]+.015,1.20,.455),sr="c",wr=1,hr="open",fr_=(0,.35,1,1,0,0),prr=(-1,-.6,0));f.light((-1.2,1.7,-.7),"#dcebff",1.8,3.6,wrap=.3);f.glow.append(("spot",p,.30,"#9fd0ff",.10+.04*np.sin(t*4)));f.view((-1.75,1.30,-.62),(0,1.17,-.52),34,roll=-4+2*u,hand=1.6)
def pull(f,t,who,w,x0=0.):
    """вытягивает снизу на площадку"""
    y=-.82*(1-ease(min(1,w*1.15)));z=-.42+.75*ease(max(0,(w-.35)/.65));return y,z
@Sh(T_(1,2)-.12)
def g1b(f,t,u):
    w=min(1.,t/1.75);land7(f);y,z=pull(f,t,"masha",w);m=f.act("masha",-.05,y,z,8,mood="panic" if w<.8 else "fear",look=(.5,1.1,.9),tl=(.36,1.16,.20),wl=1,hl="open",fl_=(.8,.8,.2,0,0,1),pl=(1,-.5,-.2),fl=(.03,.10*np.sin(t*7)*(1-w)+.06,-.05*(1-w)),fr=(-.03,-.10*np.sin(t*7)*(1-w)+.06,-.05*(1-w)));h=m["handL"][:3,3];o=f.act("orlova",.84,0,.52+.10*w,-112,P=dict(stand(f.T,seed=1.),hy=.34-.10*w,pp=16-12*w,cp=26-18*w,fl=(.06,0,.20),fr=(-.06,0,-.38,52,0)),mood="grit",look=h+np.array([0,.15,0]),tr=h+np.array([.02,.03,.03]),sr="w",wr=1,hr="fist",tl=h+np.array([.06,.12,.05]),sl="w",wl=1,hl="fist");hem(f,.84,.66);f.view((-.75+.1*u,1.50,3.35),(.22,.72,.15),43,roll=-3,hand=1.8)
@Sh(T_(1,5)-.12)
def g1c(f,t,u):
    w=min(1.,t/1.35);land7(f);y,z=pull(f,t,"vasya",w);v=f.act("vasya",.02,y,z,-4,mood="grit" if w<.8 else "fear",look=(.4,1.3,1.),tl=(.46,1.30,.22),wl=1,hl="open",fl_=(.8,.7,.2,0,0,1),pl=(1,-.5,-.2),fl=(.03,.12*(1-w),-.05*(1-w)),fr=(-.03,.02,-.05*(1-w)));h=v["handL"][:3,3];f.act("orlova",.98,0,.66+.10*w,-112,P=dict(stand(f.T,seed=1.),hy=.22-.06*w,cp=20-12*w,fl=(.06,0,.18),fr=(-.06,0,-.30,40,0)),mood="grit",look=v["face"],tr=h+np.array([.02,.0,.03]),sr="w",wr=1,hr="fist",side=0);f.act("masha",-.62,0,.85,60,mood="fear",look=v["face"]);f.view((-.30+.1*u,1.45,3.75),(.30,.92,.2),43,roll=2,hand=1.6)
@Sh(T_(2,0)-.15)
def g2(f,t,u):
    land7(f);w=ease(t/2.2);orl(f,.0,.95,6,mood="weak",look=(-.2,1.0,3.));hem(f,.0,1.02,n=6);e=np.array([-.28+.28*w,.42+.85*w,2.55-.05*w]);f.view(e,(.0,.32+.98*w,.95),40,roll=-3+3*w)
@Sh(T_(2,2)-.10)
def g2b(f,t,u):
    land7(f);o=orl(f,.0,.95,12,mood="weak",look=(-.5,1.1,2.6),np=8);h=o["hc"];drops(f,h+np.array([.17,-.16,.10]),5,h=.6,seed=8,sz=.6);drops(f,h+np.array([-.19,-.14,.06]),5,h=.6,seed=11,sz=.6);f.light((-.9,1.9,1.8),"#cfe0ff",1.1,3,wrap=.2);f.cam("orlova",az=-24,el=3,dist=1.32,fov=40,push=.10,off=(0,-.05),roll=3)
def flash(f,t,p,k0=1.02,k1=.10,u=0.,cx=540,cy=960,fl=.22):
    """кадр из первой серии: вспышка, холодный цвет"""
    f.set("rainwin");f.view((0,2,3),(0,2,0),40);q=pic(p)
    def P(im):
        k=k0+k1*ease(u);U2.paste(im,q,540+(540-cx)*(k-1),960+(960-cy)*(k-1),1080*k,1920*k);g=cv2.cvtColor(im,cv2.COLOR_RGB2GRAY)[...,None];red=(im[...,0:1].astype(int)>im[...,1:2].astype(int)*1.9)&(im[...,0:1]>90);c=im*.45+g*.62*np.array([.86,.98,1.18]);im[:]=np.clip(np.where(red,im*1.15,c),0,255).astype(np.uint8);w=max(0,1-t/fl);im[:]=np.clip(im+255*w,0,255).astype(np.uint8)
    f.post.append(P)
@Sh(T_(2,4)-.10)
def g2c(f,t,u):flash(f,t,"fl_2.9.png",1.04,.22,u,760,900)
@Sh(T_(2,8)-.10)
def g2d(f,t,u):
    f.set("yard",steps=False,umb=False);o=f.act("orlova",.15,0,.9,14,P=stand(f.T),mood="calm",look=(-1.6,5.,6.),tr=(-.17,1.12,.26),wr=1,hr="fist");h=o["handR"][:3,3];f.prop("umb",ST.umbrella,T(h[0]+.03,h[1]+.46,h[2]+.02)@R(6,0,-6)@S(1.15));f.light((-.85,4.2,-.5),"#ffe2b0",16,9,d=(.12,-1,.2),cone=44,sh=True);f.light((2.,3.,5.),"#8fb0e8",2.6,10,wrap=.3);f.glow.append(("beam",(-.85,4.3,-.6),(-.55,.2,.1),.12,1.3,"#ffe2b0",.16));f.view((-1.1+.2*u,1.05,4.9-.3*u),(.05,1.35,.6),42,roll=-2)
@Sh(T_(3,0)-.12)
def g3(f,t,u):
    land7(f,k=.8);k=ease(t/.9);v=f.act("vasya",-.05,0,1.0,0,mood="panic",look=(0,1.55,3.),face=dict(mouth="o",px=0,py=0),eyes=(0,0));f.light((0,1.5,2.7),"#b9ccf0",1.5,4,wrap=.3);f.cam("vasya",az=0,el=0,dist=1.95-.8*k,fov=34+22*k,off=(0,-.06));a=T_(3,1)-T_(3,0)+.05
    if a<t<a+.42:f.items=[];f.L=[];flash(f,t-a,"fl_2.3.png",1.5,.10,(t-a)/.42,300,760,.10)
@Sh(T_(4,0)-.50)
def g4(f,t,u):
    land7(f);v=f.act("vasya",.40,0,.62,-6,mood="fear",look=(.3,1.6,3.));f.act("masha",-.08,0,1.05,2,mood="brave",look=(.15,1.62,2.9),al=(3,16,22),ar=(3,16,22),hl="fist",hr="fist",cp=-2);f.light((-.4,1.1,2.6),"#cfe0ff",1.6,4,wrap=.3);f.cam("masha",az=8,el=-6,dist=1.95,fov=42,push=.14,off=(.15,-.04),roll=-2)
WX=1.30
@Sh(T_(5,0)-.15)
def g5(f,t,u):
    land7(f);s=ease((t-.55)/.8);orl(f,WX-.55*(1-ease(t/.9))*.6,.34,-24,mood="weak",look=(-.6,.9,2.1),lean=-10-5*s,hy=.05+.07*s);hem(f,WX-.05,.45);f.act("masha",-.02,0,1.25,118,mood="brave",look=(1.2,1.4,.4),hl="fist",hr="fist");f.act("vasya",-.52,0,.95,96,mood="fear",look=(1.2,1.4,.4));f.view((.42,1.28,4.75-.35*u),(.50,.98,.5),44,roll=2)
@Sh(T_(5,4)-.12)
def g5b(f,t,u):land7(f);orl(f,WX,.34,-24,mood="weak",look=(-.6,.9,2.1),lean=-14,hy=.12,face=dict(mouth="rest"));f.light((.3,1.2,1.6),"#cfe0ff",1.0,3,wrap=.3);f.cam("orlova",az=-30,el=-2,dist=1.6,fov=40,push=.16,off=(0,-.10),roll=4)
@Sh(T_(6,0)-.20)
def g6(f,t,u):land7(f);orl(f,WX,.34,-24,mood="weak",look=(-.35,1.05,2.0),lean=-14,hy=.12,face=dict(lid=.7,br=.5));f.light((.3,1.2,1.6),"#cfe0ff",1.1,3,wrap=.3);f.light((.2,.8,1.3),"#ff4a3a",.55*ease(t/.6),2.6,wrap=.4);f.cam("orlova",az=-26,el=-6,dist=1.18,fov=40,push=.12,off=(0,-.03),roll=5)
def Lhm(f):f.light((1.2,1.35,-.2),"#ffcf93",2.2,7,size=.3,wrap=.3);f.light((.2,1.9,2.4),"#ffe6c4",1.7,6,wrap=.3);f.light((0,2.7,1.8),"#ffe6c4",1.4,8,cone=75,sh=True,size=.5)
@Sh(T_(7,0)-.12)
def g7(f,t,u):
    f.set("home");Lhm(f);m=f.act("masha",.40,0,.50,-66,mood="calm",look=(-.3,1.2,.4),face=dict(sweat=False));p=f.act("papa",-.44,0,.42,72,P=dict(stand(f.T),hy=.34,fl=(.05,0,.26),fr=(-.05,0,-.34,50,0),cp=8),mood="kind",look=m["face"],tr=(-.02,1.02,.40),wr=1,hr="point",fr_=(.1,1,.1,0,0,1));f.cam((.0,1.06,.45),az=2,el=2,dist=2.75,fov=41,push=.08);f.post.append(lambda im:U2.label(im,"ПАРОЛЬ ВЕРНЫЙ",540,1240,66,(255,255,255),(38,128,74),ease((t-.35)/.15)))
@Sh(T_(7,3)-.12)
def g7b(f,t,u):
    f.set("yard",steps=False,umb=False);o=f.act("orlova",.05,0,.9,168,P=stand(f.T),mood="calm",look=(0,9.,-9.),tr=(-.17,1.12,.26),wr=1,hr="fist");h=o["handR"][:3,3];f.prop("umb",ST.umbrella,T(h[0]-.03,h[1]+.46,h[2]-.02)@R(-6,0,6)@S(1.15));f.light((-.85,4.2,-.5),"#ffe2b0",16,9,d=(.12,-1,.2),cone=44,sh=True);f.light((2.,3.,5.),"#8fb0e8",3.0,10,wrap=.3);f.glow.append(("beam",(-.85,4.3,-.6),(-.55,.2,.1),.12,1.3,"#ffe2b0",.16));f.view((.5,.55,4.2-.3*u),(.0,2.3+.3*u,.0),50,roll=2)
@Sh(T_(8,0)-.15)
def g8(f,t,u):
    land7(f);w=back(min(1,t/.38));o=orl(f,WX-.1,.34,-12,mood="weak",look=(.2,1.2,2.6),lean=-8,hy=.10);p=np.array([.80,1.04+.10*(w-1),1.10]);f.prop("badge",lambda:ST.badge(f.ep.tx,BG.tex512()),T(*p)@Ry(-4)@Rx(-6-30*(1-w))@Rz(-3)@S(1.20));f.prop("hb",lambda:hand_mesh("fist",1.,"#e5bfa6",-1),T(p[0]+.24,p[1]-.27,p[2]-.03)@Rz(168)@Rx(8)@S(1.3));f.light((.7,1.5,2.0),"#dcebff",1.25,2.4,wrap=.3);f.view((.72+.04*u,1.22,2.62-.12*u),(.95,1.18,.8),40,roll=-2)
@Sh(T_(8,2)-.12)
def g8b(f,t,u):
    land7(f);w=ease((t-.15)/.4);o=orl(f,WX-.1,.34,-10,mood="weak",look=(.4,1.1,2.4),lean=-6,hy=.10,vest=1 if w>.35 else 0,side=0,tr=(-.24-.10*w,1.02,.24),wr=1,hr="fist",tl=(.24+.10*w,1.02,.24),wl=1,hl="fist");c=o["chest"][:3,3];f.light((.7,1.35,1.8),"#dcebff",1.5,2.6,wrap=.3);f.view((c[0]-.10,c[1]+.34,1.62-.20*u),(c[0]+.0,c[1]+.27,.4),40,roll=3)
@Sh(T_(8,5)-.12)
def g8c(f,t,u):land7(f);orl(f,WX-.1,.34,-14,mood="weak",look=(-.1,1.15,1.9),lean=-7,hy=.10,face=dict(br=.9,lid=.85));f.light((.4,1.4,1.7),"#dcebff",1.1,2.8,wrap=.3);f.cam("orlova",az=-14,el=0,dist=1.28,fov=40,push=.14,off=(0,-.04),roll=-3)
@Sh(T_(9,0)-.15)
def g9(f,t,u):
    land7(f,k=.95);w=ease((t-.15)/.45);q=ease((t-.95)/.55);m=f.act("masha",.0,0,1.2,-22,mood="calm",look=(.7,1.45,2.0),nr=5*w);b=m["head"]@np.array([.255,.24,.0,1.]);a=b[:3]*(1-q)+np.array([.22,1.12,1.72])*q;m=f.act("masha",.0,0,1.2,-22,mood="calm",look=(.7,1.45,2.0),nr=5*w,tl=a,sl="w",wl=w,hl="fist",fl_=(0,1,.1,0,0,1));f.items=f.items[:-2]+f.items[-1:]
    h=m["handL"][:3,3]
    if t>.55:f.prop("sd",ST.sdcard,T(h[0],h[1]+.13,h[2]+.03)@Ry(-14)@Rz(8+6*np.sin(t*5))@S(.80));f.glow.append(("spot",(h[0],h[1]+.13,h[2]+.06),.14,"#ffe9a8",.25))
    f.light((.2,1.3,2.6),"#cfe0ff",1.2,3.4,wrap=.3);f.cam((.10,1.12,1.3),az=4,el=2,dist=1.55,fov=41,push=.10,roll=-2)
CC="/home/claude/svid/pics/cctv0.png"
@Sh(T_(9,5)-.12)
def g9b(f,t,u):
    f.set("lift",num="7");doors(f,0);f.light((.4,2.4,2.8),"#cfe0ff",1.6,5);f.light((0,1.4,2.2),"#a9c8ff",.6,2.);f.ep.r.screen(1,U2.video(Image.open(CC) if os.path.exists(CC) else Image.new("RGB",(768,1024),(30,40,40)),t*.8));handphone(f,1,(0,1.32,1.6),yaw=4,pitch=-4,roll=-2,skin="#e5bfa6");f.view((.0,1.34,2.95-.55*ease(u)),(0,1.32,1.6),40,roll=1);f.E(bl=.35)
# ---- запись: 21 декабря, 23:47
HB=T_(10,3)-.05
def pair(f,T0,mask=1.,xk=.34,xl=-.30,zk=-.80,zl=-.72,lift=0.,off=(0,0),look=(-.55,2.0,-2.4),bagh=True,bs="L",a0=(194,186)):
    """двое в кабине; mask 1 — в масках, lift — руки тянутся к маскам"""
    um=dict(unmask=1) if mask<.5 else {};wl=ease(lift);st=stand(f.T)
    k=f.act("killer",xk,0,zk,a0[0]+off[0],P=dict(st,cp=3),look=look if mask>.5 else np.array(look)+[0,.1,0],mood="cold",face=dict(blink=0),o=um,tr=(-.05,.28,.30) if mask>.5 else (-.20,.98,.26),sr="h" if mask>.5 else "c",wr=wl,hr="fist",fr_=(.3,1,0,0,0,1));l=f.act("lida",xl,0,zl,a0[1]+off[1],P=dict(st),look=look,mood="cold",face=dict(mouth="smile",blink=0),o=um,tr=(-.05,.28,.30) if mask>.5 else (-.18,.92,.26),sr="h" if mask>.5 else "c",wr=wl,hr="fist",fr_=(.3,1,0,0,0,1),mute=True)
    if mask<.5:
        for a,s in ((k,4),(l,5)):h=a["handR"];A=np.eye(4);A[:3,:3]=a["W"][:3,:3];A[:3,3]=h[:3,3]+np.array([0,-.12,0]);f.prop(f"mk{s}",lambda s=s:mask_mesh(DIM["killer" if s==4 else "lida"],s),A@R(-20,0,14)@T(0,-.22,-.05)@S(.92))
    if bagh:h=k["hand"+bs][:3,3];f.prop("bag",ST.bag,T(h[0],h[1]-.07,h[2])@Ry(186+80))
    return k,l
EYE=lambda f,fov=34,tg=(.03,.98,-.50):f.view(CO,tg,fov,roll=0,hand=0,near=.05)
@Sh(T_(10,0)-.10)
def g10(f,t,u):
    zz=lambda z,z0,v:max(z,z0-v*t);w=lambda z,z0,v:1. if z0-v*t>z else 0.;zk=zz(-.80,.65,.85);zl=zz(-.72,1.45,.95);camset(f,1.02-.98*ease((t-2.15)/.5));um={}
    k=f.act("killer",.34,0,zk,186,P=walk(DIM["killer"],f.T,.85,0) if zk>-.80 else dict(stand(f.T),cp=3),look=(0,1.4,-3.));f.act("lida",-.30,0,zl,180,P=walk(DIM["lida"],f.T,.95,0,1.) if zl>-.72 else dict(stand(f.T)),look=(0,1.3,-3.));h=k["handL"][:3,3];f.prop("bag",ST.bag,T(h[0],h[1]-.07,h[2])@Ry(266));EYE(f);cctvpost(f,t)
@Sh(HB)
def g10b(f,t,u):
    camset(f,.02);m=T_(10,5)-HB-.02;q=t<m+.05;pair(f,f.T,1. if q else 0.,lift=(t-.15)/max(m-.15,.1) if q else 1-ease((t-m-.10)/.4)*.0);EYE(f);cctvpost(f,t,sec0=2.4)
@Sh(T_(10,6)-.10)
def g10c(f,t,u):
    camset(f,.02);k,l=pair(f,f.T,0.,lift=1.);EYE(f);z=1+1.5*ease(t/.35);cctvpost(f,t,zoom=(k["hc"]+np.array([0,-.12,0]),z),sec0=4.);f.post.append(lambda im:ringl(im,540,810,300,350,t-.30,"«ПОЛИЦЕЙСКИЙ»",1270))
@Sh(T_(10,9)-.10)
def g10d(f,t,u):
    camset(f,.02);k,l=pair(f,f.T,0.,lift=1.);EYE(f);w=ease(t/.30);cctvpost(f,t,zoom=(k["hc"]*(1-w)+l["hc"]*w+np.array([0,-.12,0]),2.5),sec0=5.);f.post.append(lambda im:ringl(im,540,810,300,350,t-.25,"СОСЕДКА ИЗ 47-й",1270))
ONLYL=("head","neck","tor","pel","skirt","th","sh","ft","br","xH","xT","uaR","faR","haR")
def third(f,t,w,sil=1):
    """третий: чёрная фигура снаружи, на свету только левый рукав — все три пуговицы ещё на месте"""
    D=DIM["grisha"];sx,sz=.30,.62-.22*w
    if sil:f.act("grisha",sx-.06,0,sz+.14,186,o=dict(black=1,id="sil"),mute=True,P=dict(stand(f.T)),look=None)
    p=np.array([.02,.98,.34-.62*w]);return f.act("grisha",sx,0,sz,186,mute=True,mood="cold",hide=ONLYL,tl=p,sl="w",wl=1,hl="fist",fl_=(.05,-.75,.65,0,.6,1),pl=(.9,-.4,-.2),br=0)
TB=T_(11,4)-T_(11,0)+.12
def bagat(f,h,a=266):f.prop("bag",ST.bag,T(h[0],h[1]-.07,h[2])@Ry(a))
def hall(f):f.prop("hall",lambda:join([plane(4.4,3.4,"#51657c",em=.42).rot(y=180).at(0,1.6,2.7),box(1.1,.06,.05,"#dcebff",.2,2.7,2.6,em=1.2)]),sh=False);f.light((.2,2.4,2.0),"#b9ccf0",1.2,3.)
P11=dict(xk=.46,zk=-.66,xl=.16,zl=-1.36,lift=0.,bs="R",a0=(24,-14))
@Sh(T_(11,0)-.12)
def g11(f,t,u):
    camset(f,.02+1.0*ease((t-.25)/.55));hall(f);w=ease((t-TB+.75)/.55);give=t>TB;r=ease((t-TB-.25)/.6);pair(f,f.T,0.,look=(.0,1.45,.9),bagh=not give,**P11)
    if t>.35:
        h=third(f,t,w*(1-.75*r))["handL"][:3,3]
        if give:bagat(f,h)
    EYE(f);cctvpost(f,t,"21.12.2026  23:48:",sec0=7.)
@Sh(T_(11,6)-.12)
def g11b(f,t,u):
    camset(f,1.02);hall(f);pair(f,f.T,0.,look=(.0,1.45,.9),bagh=False,**P11);a=third(f,t,.30);bagat(f,a["handL"][:3,3]);EYE(f);q=1+1.3*ease(t/.35);cctvpost(f,t,"21.12.2026  23:48:",zoom=(np.array([.24,1.50,.72]),q),sec0=9.5);f.post.append(lambda im:U2.big(im,"?",*project(f.ep.r.VP,(.24,1.55,.72))[:2],230,(255,255,255),0) if 0 else U2.big(im,"?",540,890,270,(255,255,255),ease((t-.4)/.2),16))
@Sh(T_(11,9)-.12)
def g11c(f,t,u):
    camset(f,1.02);a=third(f,t,.95,0);h=a["handL"][:3,3];bagat(f,h);f.light((-.9,1.7,-.9),"#fff0d8",1.3,2.6,wrap=.2);n=int(t/.36);fv=[34,24,16][min(2,n)]-1.2*u;c=h+np.array([-.02,.055,.11]);f.view((-1.15,1.75,-1.05),c,fv,hand=.12,near=.05);b=ease((t-.9)/.35)
    def P(im):
        h_,w_=im.shape[:2];s=cv2.resize(im,(180,320),interpolation=cv2.INTER_AREA);y=((s[...,0].astype(int)-s[...,2]>58)&(s[...,1].astype(int)-s[...,2]>38)&(s[...,0]>s[...,1])).astype(np.uint8);y=cv2.resize(y,(w_,h_),interpolation=cv2.INTER_NEAREST)[...,None];q=cv2.resize(s,(w_,h_),interpolation=cv2.INTER_NEAREST);im[:]=q;U2.cctv(im,t+11.,"КАМЕРА 1 · ЛИФТ","21.12.2026  23:48:");im[:]=np.where(y>0,np.clip(im*(1-b)+(q*1.25)*b,0,255),im).astype(np.uint8)
    f.post.append(P)
@Sh(T_(12,0)-.15)
def g12(f,t,u):
    land7(f,k=.9);o=T_(12,1)-T_(12,0)+.45;op=t>o;A=frame((.02,1.10+.008*np.sin(t*2),1.62),(1,.12,.10),(.05,1,.35));f.prop("hm_o" if op else "hm_f",lambda k="open" if op else "fist":hand_mesh(k,.8,"#ecc0a4",1),A@S(2.15));f.prop("slm",lambda:loft([ring_ell(.075,.070,.02,8),ring_ell(.095,.09,.30,8),ring_ell(.10,.10,.80,8)],"#e3b021").jit(.05,2),A@T(0,.07,0)@S(1.25))
    if op:f.prop("btn",ST.button,T(-.17,1.160+.03*np.exp(-(t-o)*9),1.655)@Rx(24)@Ry(12)@S(2.0));f.glow.append(("spot",(-.17,1.19,1.67),.22+.03*np.sin(t*6),"#ffd76a",.32*ease((t-o)/.2)))
    f.light((.1,1.75,2.3),"#e6efff",1.6,3,wrap=.3);f.view((-.12,1.66,2.36-.18*ease((t-o)/1.4)),(-.14,1.12,1.62),40,roll=-4)
@Sh(T_(13,0)-.20)
def g13(f,t,u):land7(f);f.act("masha",.0,0,1.15,6,mood="sad",look=(.45,1.45,2.2),face=dict(br=1.3,lid=.9));f.light((-.3,1.2,2.4),"#cfe0ff",1.5,3.4,wrap=.3);f.cam("masha",az=2,el=3,dist=1.36,fov=41,push=.14,off=(0,-.05),roll=-2)
@Sh(T_(13,2)-.10)
def g13b(f,t,u):
    f.set("home");Lhm(f);p=f.act("papa",0,0,.35,0,mood="kind",look=(.0,1.2,3.));c=p["chest"][:3,3];w=ease(u);f.view((-.12+.1*w,c[1]+.44-.16*w,1.72-.35*w),(.02,c[1]+.36-.16*w,.35),42,roll=2);f.E(ex=1.1);q=max(0,1-t/.18);f.post.append(lambda im:im.__setitem__(slice(None),np.clip(im+255*q,0,255).astype(np.uint8)) if q>0 else None)
@Sh(T_(14,0)-.15)
def g14(f,t,u):
    land7(f);o=orl(f,.86,.62,-26,mood="think",look=(.35,.9,1.35),lean=-5,hy=.06,side=1);l=(.8,1.5,.7) if t<1.35 else (0,1.4,4.4);v=f.act("vasya",-.46,0,.95,20,mood="think",look=l);f.act("masha",-.02,0,1.22,14,mood="sad",look=v["face"] if t<1.35 else (0,1.2,4.4),tl=(.02,.86,.20),wl=1,hl="fist",tr=(-.02,.84,.20),wr=1,hr="fist");f.light((.0,1.5,3.4),"#a9c4ec",1.5,5,wrap=.3);f.view((.10,1.38,4.1-.3*u),(.12,1.02,.8),43,roll=-1.5)
ep.cards=(T_(14,0),T_(14,2),"Сказать Орловой","Промолчать")
def sound():
    from aud import Mix;import aud as Q
    a=Mix(ep);n=times(ep);t=T_;e=ep.dur
    a.bed([(0,.9),(n["g1b"],.8),(n["g2"],.55),(n["g2c"],.7),(n["g3"],.9),(n["g4"]-.05,.6),(n["g4"],.08),(n["g5"],.35),(n["g6"],.12),(n["g7"]-.05,.1),(n["g7"],.03),(n["g7b"],.25),(n["g8"],.3),(n["g9"],.2),(n["g10"],.55),(n["g10c"],.7),(n["g11"],.6),(n["g11b"],.8),(n["g11c"],.9),(n["g12"],.35),(n["g13"],.05),(n["g13b"],.04),(n["g14"],.6),(e-.3,1.),(e,0)],g=-11.5,
     tense=[(0,.9),(n["g1b"],.5),(n["g2"],.2),(n["g2c"],.7),(n["g3"],1.),(n["g4"],.1),(n["g5"],.3),(n["g6"],.1),(n["g7"],0),(n["g8"],.05),(n["g10"],.4),(n["g10c"],.7),(n["g11"],.5),(n["g11c"],1.),(n["g12"],.4),(n["g13"],.2),(n["g14"],.5),(e,.8)])
    a.hit(.02,-9);a.cue(.05,Q.squelch(),-13,"мокрая рука");[a.cue(.3+k*.37,Q.drip(780+70*(k%3)),-15,"капля",.2*(-1)**k) for k in range(5)];a.heart(.2,n["g1b"],.7,-13);a.cue(n["g1b"]+.05,Q.rustle(.6),-15,"тянет");a.cue(n["g1b"]+.7,Q.metal(.4,120),-18);a.steps([n["g1b"]+1.45,n["g1b"]+1.62],-12);a.cue(n["g1c"]+.03,Q.rustle(.5),-15);a.steps([n["g1c"]+1.05,n["g1c"]+1.2],-11)
    [a.cue(n["g2"]+.2+k*.42,Q.drip(700+90*(k%3)),-16,"капает",.2*(-1)**k) for k in range(5)];a.whoosh(n["g2c"]-.28,.3,-13);a.cue(n["g2c"],Q.shutter() if hasattr(Q,"shutter") else Q.clack(),-13,"вспышка");a.rain(n["g2c"],n["g3"],-13,False,.03,.06);a.thunder(n["g2d"]+.1,-13);a.whoosh(n["g3"]+t(3,1)-t(3,0)-.12,.25,-14);a.sting(t(3,1)-.03,-7,2.);a.hit(t(3,1)-.03,-9);a.heart(n["g3"]+.9,n["g4"]+.4,.6,-12)
    a.cue(n["g4"]+.02,Q.tick(False),-20);a.cue(n["g5"]+.35,Q.thumpw() if hasattr(Q,"thumpw") else Q.knock(),-15,"привалилась к стене");a.cue(n["g5"]+.4,Q.rustle(.5),-19);[a.cue(n["g5b"]+.2+k*.5,Q.drip(720),-19) for k in range(4)];a.heart(n["g5b"],n["g6"]+.2,.95,-15)
    a.cue(n["g7"]+.10,Q.twinkle(),-15,"верный");a.cue(n["g7"],Q.pad((220,277,330),n["g7b"]-n["g7"]),-26,"уют");a.rain(n["g7b"],n["g8"],-13,False,.06,.06);a.cue(n["g8"]+.12,Q.clack(),-14,"удостоверение");a.cue(n["g8b"]+.22,Q.rustle(.35),-14,"пальто");a.hit(n["g8b"]+.35,-15);a.cue(n["g9"]+.55,Q.rustle(.25),-17,"бант");a.cue(n["g9"]+.75,Q.twinkle(),-20,"карта");a.click(n["g9b"]+.12,-12);a.cue(n["g9b"]+.35,Q.powerup(.4),-22,"запись")
    vhs=lambda d:Q.fade(Q.nz(d,1500,6500)*.3+sum(np.sin(Q.tau*f*Q.U(d))*.25 for f in (100,200)),.02,.05);a.cue(n["g10"],vhs(n["g12"]-n["g10"]),-29,"шум записи");a.cue(n["g10"]+.03,Q.scratchdisc(.25),-20);a.bell(n["g10"]+.05,-24);a.steps(n["g10"]+np.array([.25,.65,1.05,1.45,1.85]),-17);a.cue(n["g10"]+2.15,Q.metal(.6,96),-19,"двери");a.cue(n["g10b"]+t(10,5)-HB,Q.rustle(.35),-12,"маски");a.sting(t(10,5)+.03,-11,1.6,.6)
    for q in ("g10c","g10d"):a.cue(n[q]+.02,Q.servo(.35),-18,"зум");a.cue(n[q]+.32,Q.scratch(.3),-17,"обвёл");a.hit(n[q]+.36,-14)
    a.bell(n["g11"]+.02,-20);a.cue(n["g11"]+.25,Q.metal(.6,96),-17,"двери");a.cue(n["g11"]+TB,Q.rustle(.35),-13,"сумка");a.cue(n["g11b"]+.02,Q.servo(.35),-18);a.hit(n["g11b"]+.42,-10)
    for k in range(3):a.cue(n["g11c"]+.36*k,Q.clack(),-13,"приближение")
    a.cue(n["g11c"]+1.,Q.shing(.8),-13,"пуговицы");a.sting(n["g11c"]+1.02,-8,2.4);o=n["g12"]+t(12,1)-t(12,0)+.45;a.cue(o-.05,Q.rustle(.2),-20,"кулак");a.cue(o+.05,Q.tink(2600,.5),-13,"пуговица");a.heart(n["g12"]+.9,n["g13"],.8,-14);a.whoosh(n["g13b"]-.2,.25,-17);a.cue(n["g13b"],Q.pad((196,233,294),1.6),-23,"папа");a.hit(n["g14"]+.02,-12);a.heart(n["g14"]+.4,e-.3,.8,-13,3);a.rise(e-1.7,1.6,-15,60,420)
    a.master("/home/claude/svid/a10.wav")
if __name__=="__main__":cli(ep,10,sound)
