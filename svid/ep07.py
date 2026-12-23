from common import *
ep=mk(7,"Найди отличие",gaps={1:.45,2:.55,3:.55,4:.55,5:.60,6:.60,7:.50,8:.45,9:.55,10:.35,11:3.15,12:.45,13:.55,14:.60,15:.70},sgap={(2,0):.35,(2,1):.35,(3,0):.30,(5,0):.25,(5,1):.25,(6,0):.25,(6,1):.35,(8,0):.25,(8,1):.30,(9,0):.25,(11,1):.25,(12,0):.2,(12,1):.25,(13,0):.45},tail=2.4)
if __name__=="__main__" and len(sys.argv)>1 and sys.argv[1]=="t":cli(ep,7,None);sys.exit()

from ep05lib import *
from ep06lib import land,dl
import ep05lib
T_=ep.T;Sh=ep.shot
def ph(n):return np.asarray(Image.open(f"/home/claude/svid/pics/{n}.png").convert("RGB"))
def L47(f,k=1.):f.light((2.1,2.0,1.3),"#8fb0e8",1.5*k,6,wrap=.2);f.light((0,2.7,2.6),"#6f8cc4",.55*k,6);f.E(ex=1.25)
def wall(f):
    tx=f.ep.tx;I=lambda n:tx("ph_"+n,np.asarray(Image.open(f"/home/claude/svid/pics/{n}.png").convert("RGB").resize((512,512),Image.LANCZOS)))
    P=(("lift",.62,2.44,.47,.47,3),("kons",1.20,2.47,.48,.48,-2),("school",1.78,2.42,.47,.47,2),("m0",.63,1.90,.47,.47,-3),("m1",1.21,1.92,.46,.46,2),("m2",1.79,1.89,.47,.47,-2),("two_a",.90,1.32,.53,.53,-1.5),("two_b",1.52,1.33,.53,.53,1.5),("m2",.62,.78,.40,.40,4),("m0",1.20,.80,.40,.40,-3),("lift",1.76,.78,.40,.40,3),("m2",-.35,2.02,.40,.40,5),("m0",-.86,2.18,.42,.42,-4),("lift",-1.38,2.05,.40,.40,3),("m1",-1.92,2.16,.42,.42,-2))
    if "room47w" not in f.ep.sets:
        d=ST.room47(tx,[(I(n),x,y,w,h,a) for n,x,y,w,h,a in P]);d["m"]=join([d["m"],ST.string([(-1.92,2.38),(-1.38,2.26),(-.86,2.40),(-.35,2.23),(.62,2.69)]),ST.string([(.62,2.69),(1.20,2.72),(1.78,2.67)]),ST.string([(1.20,2.72),(.63,2.14)]),ST.string([(1.78,2.67),(1.79,2.13),(1.21,2.16),(.63,2.14)]),ST.string([(.63,2.14),(.90,1.60)]),ST.string([(1.79,2.13),(1.52,1.61)]),ST.string([(.90,1.60),(1.52,1.61)])]);d["key"]="set:room47w";f.ep.r.mesh(d["key"],d["m"]);f.ep.sets["room47w"]=d
    d=f.ep.sets["room47w"];f.items.append((d["key"],np.eye(4)[None]));f.env=dict(d["env"]);return d
# ---- карманы
IT=[T_(1,"фантик")-.05,T_(1,"билет")-.05,T_(1,"пуговица")-.05]
@Sh(0)
def c1(f,t,u):
    f.set("landing",num="24");Ld(f)
    def drop(k,x,z,fn,r,s):
        q=(f.T-IT[k]+.10)/.22
        if q>0:y=.9*(1-min(1,q))**1*(1-min(1,q))+.012+.05*abs(np.sin(min(1,(q-1)/1.2)*PI))*(1<q<2.2);f.prop(fn[0],fn[1],T(x,y,z)@Ry(r+40*(1-min(1,q)))@S(s))
    drop(0,-.080,1.615,("candy",ST.candy),25,1.35);drop(1,.070,1.735,("ticket",lambda:ST.ticket(f.ep.tx)),-14,1.30);drop(2,-.080,1.815,("button",ST.button),0,1.7)
    f.light((.2,.9,2.3),"#e6efff",1.0,3,wrap=.3);f.view((.02,.90-.08*u,2.12),(0,.0,1.70),38,roll=-3)
@Sh(T_(1,9)-.12)
def c2(f,t,u):land(f,0,keys=0);m=f.act("masha",-.05,0,1.35,2,mood="think",look=(.3,1.35,2.7),tl=(.30,.62,.24),wl=1,tr=(-.30,.62,.24),wr=1,hl="open",hr="open",fl_=(.9,.15,.4,0,1,0),fr_=(-.9,.15,.4,0,1,0),nr=6*np.sin(t*3));f.light((.4,1.4,2.7),"#bcd0f4",1.4,4,wrap=.3);f.cam((-.05,.92,1.4),az=-3,el=4,dist=2.3,fov=40,push=.08)
@Sh(T_(2,0)-.12)
def c3(f,t,u):land(f,0,keys=0);m=f.act("masha",0,0,1.4,0,mood="think",look=(.05,.7,2.3));f.light((.4,1.3,2.8),"#bcd0f4",1.6,4,wrap=.3);w=ease(u);f.view((.10,1.0-.18*w,3.25-.95*w),(.03,.95-.26*w,1.4),38,roll=2)
@Sh(T_(2,4)-.12)
def c4(f,t,u):land(f,0,keys=0);w=seg(t,.45,.95);l=np.array([.1,1.2,3.])*(1-w)+np.array([.3,2.7,2.6])*w;v=f.act("vasya",.27,0,1.15,-4,mood="think",look=l);f.act("masha",-.28,0,1.2,6,mood="think",look=l);f.light((.3,1.6,2.9),"#bcd0f4",1.6,4,wrap=.3);f.cam(("vasya","masha"),az=0,el=8,dist=2.5,fov=41,push=.08,off=(0,-.10))
@Sh(T_(2,11)-.12)
def c5(f,t,u):
    j=max([np.exp(-(t-q)*6)*(t>=q) for q in (.45,.80,1.15)]);land(f,0,handle=5*round(20*j/5),shake=.8*j*np.sin(f.T*70),keys=12*j*np.sin(f.T*38));f.cam((-.12,1.12,.08),az=8,el=2,dist=2.3,fov=40,push=.12,roll=-2,hand=1+2*j)
# ---- сорок седьмая
@Sh(T_(3,0)-.15)
def c6(f,t,u):
    f.set("landing",num="47",opn=1,low="#3a2f28",up="#4a4038");Ld(f,.9);f.prop("leaf47",lambda:ST.door(f.ep.tx,num="47",fr=0),ST.hinge(-102 if 0 else 104+3*np.sin(t*1.2)));f.act("vasya",.20,0,2.0-.3*ease(u),182,P=walk(DIM["vasya"],f.T,.25,0,0,.4),mood="fear",look=(0,1.1,-1.));f.act("masha",-.34,0,2.1-.3*ease(u),176,P=walk(DIM["masha"],f.T,.25,0,1.,.4),mood="fear",look=(0,1.,-1.));f.cam((.02,1.22,.4),az=2,el=3,dist=4.3,fov=42,push=.14)
def Lcor(f,k=1.,dark=1.):
    for z in (-2.6,0,2.6):f.light((0,2.5,z),"#ffcf90",(1.9 if z else 1.7)*k,4.5,size=.4,wrap=.2)
    f.glow+=[("spot",(0,2.6,z),.8,"#ffcf90",.22*k) for z in (-2.6,0,2.6)]
@Sh(T_(3,2)-.12)
def c7(f,t,u):f.set("corr47");Lcor(f);z=-3.2+.55*t;f.act("vasya",.26,0,z,0,P=walk(DIM["vasya"],f.T,.55,0),mood="fear",look=(.3,.6,z+2.4));f.act("masha",-.28,0,z-.08,0,P=walk(DIM["masha"],f.T,.55,0,1.),mood="fear",look=(.2,.4,z+2.4));f.cam((0,1.10,z),az=0,el=3,dist=3.3,fov=43,push=.06)
PF=(.25,.022,.9)
def floorphone(f,t,on=True,lift=None):
    f.ep.r.screen(2,U2.recorder(f.T if on else 0.,paused=not on));A=(T(*PF) if lift is None else lift)@Ry(-14)@Rx(-90)@Rz(-90)@S(.62);f.prop("hp_body",None or (lambda:join([loft([ring_rect(.46,.045,.02,-.46),ring_rect(.46,.045,.02,.46)],"#0b0e15",spec=.4),box(.012,.10,.03,"#2a3140",.232,.12,0),box(.012,.16,.03,"#2a3140",.232,-.06,0)])),A);f.prop("hp_scr2",lambda:plane(.425,.85,em=1.12,layer=202),A@T(0,0,.0235),sh=False);f.light((PF[0],.35,PF[2]+.1),"#c9d6ff",.22,1.4);return A
@Sh(T_(3,4)-.12)
def c8(f,t,u):f.set("corr47");Lcor(f,.8);floorphone(f,t);f.view((.05,.95-.18*u,2.25-.2*u),(PF[0]+.0,.0,PF[2]-.25),42,roll=-3)
@Sh(T_(4,0)-.25)
def c9(f,t,u):f.set("corr47");Lcor(f,.8);floorphone(f,t);f.view((.20,.42-.05*u,1.62-.12*u),(PF[0],.0,PF[2]+.02),38,roll=3,near=.02)
@Sh(T_(5,0)-.12)
def c10(f,t,u):
    f.set("corr47");Lcor(f,.9);k=seg(t,.15,.6);on=t<.75;l=seg(t,1.0,1.5);h=np.array([PF[0]+.02,.10+.9*(1-k)+.7*l,PF[2]+.12]);v=f.act("vasya",.55,0,.35,-14,P=dict(stand(f.T),hy=.40,cp=38,hz=-.12,fl=(.05,0,.28),fr=(-.02,0,-.20,30)),mood="think",look=(PF[0],0,PF[2]),tr=h,sr="w",wr=1,hr="open",fr_=(0,-1,.25,0,0,1));A=floorphone(f,t,on,None if l<=0 else T(PF[0]+.02,.022+.7*l,PF[2]+.10)@Rx(20*l));f.view((-.35,.95,2.35),(.34,.55,.7),42,roll=-2)
@Sh(T_(5,3)-.12)
def c11(f,t,u):
    f.set("corr47");Lcor(f);w=seg(t,.1,.7);v=f.act("vasya",.05,0,.6,-4,mood="brave" if t<1.2 else "relief",look=(-.1,.8,2.2) if t<1.1 else (-.3,1.4,3.),tr=np.array([-.16,.98,.42])*(1-w)+np.array([-.235,.60,.10])*w,wr=1,hr="fist",fr_=(0,.5-1.5*w,.8,0,0,1));f.phone(v,"R",yaw=160,off=(0,.02,.07),scale=1.1) if w<.72 else None;f.light((.2,1.5,2.2),"#ffdcae",1.0,3.5,wrap=.3);f.cam((.02,1.12,.6),az=-3,el=2,dist=2.5,fov=40,push=.08)
@Sh(T_(6,0)-.15)
def c12(f,t,u):f.set("corr47");Lcor(f,.55);f.act("vasya",.30,0,.2-.45*t,180,P=walk(DIM["vasya"],f.T,.45,0),mood="fear");f.act("masha",-.30,0,.3-.45*t,180,P=walk(DIM["masha"],f.T,.45,0,1.),mood="fear");f.view((0,1.45,3.0-.45*t),(0,1.12,-3.),43,roll=2)
@Sh(T_(6,2)-.12)
def c13(f,t,u):
    a=70*ease((t-.35)/1.1);f.set("landing",num="24",opn=1,low="#5e4a3c",up="#5e4a3c");f.light((.6,1.9,2.6),"#ffcf90",2.8,5);f.light((-.6,1.4,2.2),"#ffd9a8",1.2,4);f.prop("leafn",lambda:ST.door(f.ep.tx,fr=0,peep=0),ST.hinge(-a));f.act("masha",.42,0,1.0,196,mood="fear",look=(0,1.,-1.));f.act("vasya",-.52,0,.85,160,mood="fear",look=(0,1.1,-1.),tl=(.30,1.12,.44),wl=1,hl="open",fl_=(0,.3,1,0,1,0));f.cam((-.02,1.18,.2),az=0,el=3,dist=3.3,fov=42,push=.22)
@Sh(T_(6,7)-.12)
def c14(f,t,u):wall(f);L47(f,.35);w=ease(u);g=np.array([-1.7+2.2*w,1.95+.12*np.sin(t*2),-.5]);f.view((.4+.3*w,1.5,2.9),(-.9+1.6*w,1.75,-.5),44,roll=-2);f.torch(15,13,tgt=g)
@Sh(T_(7,0)-.15)
def c15(f,t,u):wall(f);L47(f,.45);f.view((1.22,1.60,3.75-.55*ease(u)),(1.20,1.60,-.5),44,roll=1.5);f.torch(30,22+6*ease(t/.7),tgt=(1.20,1.75,-.5),off=(.1,-.3))
@Sh(T_(7,5)-.10)
def c16(f,t,u):f.set("room47");v=f.act("vasya",1.05,0,1.2,176,mood="panic",look=(1.4,1.9,-.5));f.act("masha",.52,0,1.15,172,mood="panic",look=(1.6,1.6,-.5));f.light((.9,1.5,.1),"#dcebff",1.9,4,wrap=.3);f.light((2.1,2.0,1.3),"#8fb0e8",.8,5);f.cam(("vasya","masha"),az=178,el=1,dist=2.35,fov=41,push=.14,off=(0,-.05));f.E(ex=1.2)
def close(x,y,z=1.35):
    def fn(f,t,u):wall(f);L47(f,.5);f.view((x+.10,y+.02,z-.5-.18*u),(x,y,-.49),40,roll=2-3*u);f.torch(3.4,22,tgt=(x,y,-.5),off=(.05,-.08))
    return fn
Sh(T_(8,0)-.12,"c17a")(close(.62,2.40));Sh(T_(8,3)-.12,"c17b")(close(1.20,2.43));Sh(T_(8,6)-.12,"c17c")(close(1.78,2.38));Sh(T_(8,9)-.10,"c17d")(close(.63,1.86,1.32));Sh(T_(8,10)-.10,"c17e")(close(1.21,1.88,1.25));Sh(T_(8,11)-.10,"c17f")(close(1.79,1.85,1.18))
@Sh(T_(9,0)-.2)
def c18(f,t,u):f.set("room47");m=f.act("masha",1.75,0,.55,196,mood="think",look=(1.96,1.52,-.5) if t<1.6 else (1.2,1.5,.2),tr=(-.30,.98,.40),wr=seg(t,.5,.9),hr="point",fr_=(-.2,.5,1,0,1,0));f.light((1.5,1.3,-.25),"#dcebff",1.5,3.5,wrap=.3);f.light((2.3,2.0,1.6),"#8fb0e8",.8,5);f.cam("masha",az=162,el=2,dist=1.6,fov=40,push=.08,off=(-.02,-.08));f.E(ex=1.2)
XA,XB,YP,WP=272,808,820,516
def pair(im,k=1.,z_=1.):
    a,b=ph("two_a")[:,180:700],ph("two_b")[:,180:700];im[:]=(im*.12).astype(np.uint8);U2.paste(im,a,XA-600*(1-k),YP,WP,None,1,-.0,7,(236,234,226),.6);U2.paste(im,b,XB+600*(1-k),YP,WP,None,1,0,7,(236,234,226),.6)
HP=WP*768/520;FXY=lambda x:(x-WP/2+.5*WP,YP-HP/2+.60*HP)
@Sh(T_(9,4)-.12)
def c19(f,t,u):wall(f);f.view((1.35,1.6,2.6),(1.35,1.6,-.5),44);f.post.append(lambda im:pair(im,ease(t/.3)))
@Sh(T_(10,0)-.05)
def c20(f,t,u):
    wall(f);f.view((1.35,1.6,2.6),(1.35,1.6,-.5),44);t0=T_(10,2,0,end=True)+.05;q=(T_(11,0)-.12-t0)/3.;n=int((f.T-t0)/q) if f.T>t0 else -1
    def P(im):
        pair(im)
        if 0<=n<3:x=((f.T-t0)/q)%1;U2.big(im,str(3-n),540,300,int(300*(1.25-.25*ease(x/.2))),(255,154,31),1-.6*max(0,x-.7)/.3,16)
    f.post.append(P)
def ringc(im,x,y,r,k,col=(232,32,36),dash=False,w=13):
    z=im.shape[1]/1080
    if dash:[cv2.ellipse(im,(int(x*z),int(y*z)),(int(r*z),int(r*z)),0,a,a+16,col,max(1,int(w*z)),cv2.LINE_AA) for a in range(0,int(360*k),30)]
    else:cv2.ellipse(im,(int(x*z),int(y*z)),(int(r*z),int(r*1.06*z)),-90,0,int(360*k),col,max(1,int(w*z)),cv2.LINE_AA)
@Sh(T_(11,0)-.12)
def c21(f,t,u):
    wall(f);f.view((1.35,1.6,2.6),(1.35,1.6,-.5),44);k=ease(t/.35)
    def P(im):pair(im);x,y=FXY(XB);ringc(im,x,y,78+5*np.sin(t*8),k)
    f.post.append(P)
@Sh(T_(11,1)-.10)
def c22(f,t,u):f.set("room47");m=f.act("masha",1.6,0,.9,184,mood="panic",look=(1.55,.75,.2),tl=(.02,.60,.27),wl=ease(t/.35),hl="point",fl_=(.6,.1,-.5,0,1,0));f.light((1.4,1.3,-.1),"#dcebff",1.7,3.5,wrap=.3);f.cam((1.56,.90,.8),az=182,el=4,dist=1.75,fov=40,push=.18);f.E(ex=1.2)
@Sh(T_(11,3)-.12)
def c23(f,t,u):
    wall(f);f.view((1.35,1.6,2.6),(1.35,1.6,-.5),44)
    def P(im):pair(im);x,y=FXY(XB);ringc(im,x,y,78,1);x,y=FXY(XA);ringc(im,x,y,78+4*np.sin(t*7),ease(t/.4),(255,255,255),True,10)
    f.post.append(P)
# ---- папа шьёт
def Lhm(f):f.light((1.2,1.35,-.2),"#ffcf93",2.2,7,size=.3,wrap=.3);f.light((.2,1.9,2.4),"#ffe6c4",1.7,6,wrap=.3);f.light((0,2.7,1.8),"#ffe6c4",1.4,8,cone=75,sh=True,size=.5)
@Sh(T_(12,0)-.15)
def c24(f,t,u):
    f.set("home");Lhm(f);k=np.sin(t*4.6);w=ease((t-(T_(12,5)-T_(12,0)+.15))/.15);p=f.act("papa",0,0,.2,-4,P=sit_seat(DIM["papa"],f.T,.46),mood="think" if w<.1 else "grit",face=dict(mouth="flat",sweat=False) if w<.1 else dict(mouth="o",br=1.),look=(-.02,.72,.75),tl=(.12,.74,.44),wl=1,hl="fist",tr=np.array([-.10,.80+.10*max(0,k),.47+.06*k])*(1-w)+np.array([-.30,1.10,.40])*w,wr=1,hr="fist",np=6);f.prop("jacket",lambda:ST.jacket(True),T(.0,.66,.66)@Rx(-38)@Rz(-6)@S(1.05));h=p["handR"][:3,3];f.prop("needle",lambda:join([box(.004,.10,.004,"#dfe6ee",em=.4),box(.002,.30,.002,"#2a3352",0,-.18,0)]),T(h[0]+.02,h[1]-.06,h[2]+.06)@Rz(20+20*k));f.prop("stool",lambda:cyl(.22,.24,.44,10,"#7a4a2c"),T(0,0,.18));f.cam((0,1.02,.4),az=-6,el=6,dist=2.7,fov=41,push=.10)
@Sh(T_(12,4)-.10)
def c24b(f,t,u):f.set("stitch");f.prop("flower",ST.flower,T(0,0,.03)@Rz(-13)@S(5.6));f.light((.5,.8,1.6),"#ffe2b8",3.4,5,wrap=.3,size=.6);f.view((.05-.1*u,.0,1.55-.22*u),(0,0,0),40,roll=-4);f.E(ex=1.1,tint=(1.05,1.,.93))
@Sh(T_(13,0)-.15)
def c25(f,t,u):
    f.set("stitch");o=ease((t-1.05)/.55);p=ease((t-.25)/.8);f.prop("sd",ST.sdcard,T(0,-.01,.018)@Rz(8)@S(1.7));f.prop("flower",ST.flower,T(0,.20,.045)@Rx(-150*o)@T(0,-.20,0)@Rz(-13)@S(5.6));e=np.array([.22+.55*p,-.10-.35*p,.05+.30*p]);f.prop("thr",lambda:cyl(.0045,.0045,1.,5,"#2a3352"),frame((.16,-.16,.03),e-np.array([.16,-.16,.03]))@S(1,np.linalg.norm(e-np.array([.16,-.16,.03])),1));f.prop("hfist",lambda:hand_mesh("fist",1.,"#d8cfc4",-1),T(*(e+np.array([.13,-.16,.02])))@Rz(150)@Ry(20)@S(2.4));f.light((.4,.7,1.5),"#dfe9ff",3.2,5,wrap=.3,size=.6);f.view((.0,.02,1.75-.35*ease(u)),(.0,-.02,0),40,roll=3);f.E(ex=1.15)
@Sh(T_(13,8)-.12)
def c26(f,t,u):wall(f);L47(f,.4);A=frame((1.50,1.20+.010*np.sin(t*2),1.30),(1,.10,.12),(.05,1,.25));f.prop("hopen",lambda:hand_mesh("open",1.,"#c9a68e",1),A@S(1.9));f.prop("sd",ST.sdcard,A@T(0,-.115,.062)@Rz(98)@S(.95));f.light((1.5,1.9,2.0),"#e6efff",1.0,3,wrap=.3);f.glow.append(("spot",(1.38,1.28,1.33),.26,"#ffe9a8",.22+.1*np.sin(t*5)));f.view((1.36,1.66,1.92-.10*u),(1.36,1.21,1.33),38,roll=-3);f.E(ex=1.15)
@Sh(T_(14,0)-.15)
def c27(f,t,u):wall(f);w=seg(t,.25,.45);l=np.array([1.3,1.0,.4])*(1-w)+np.array([.4,1.2,4.5])*w;v=f.act("vasya",1.55,0,1.2,0+186*(1-w) if 0 else 6,mood="panic" if w>.5 else "think",look=np.array([1.3,1.0,2.2])*(1-w)+np.array([.2,1.2,4.5])*w);f.act("masha",1.0,0,1.25,4,mood="panic" if w>.5 else "calm",look=np.array([1.3,.9,2.2])*(1-w)+np.array([.1,1.2,4.5])*w);f.light((1.1,1.4,2.5),"#cfe0ff",1.7,4,wrap=.3);f.cam(("vasya","masha"),az=-4,el=2,dist=2.3,fov=41,push=.12,off=(0,-.08));f.E(ex=1.2)
def feet(f,t,x=0.,v=.35,sp=.10):
    for k,dx in enumerate((-.10,.10)):
        a=x+v*t+dx+(.10*np.sin(t*5+k*PI) if v else 0);f.prop("fsh",lambda:box(.10,.062,.03,"#05060a",0,.046,-.248),T(a,0,0));f.prop("fshl",lambda:faces([[(-.05,.0021,-.24),(.05,.0021,-.24),(.13,.0021,.75),(-.13,.0021,.75)]],"#0a0b10"),T(a,0,0))
@Sh(T_(14,3)-.10)
def c28(f,t,u):f.set("underdoor");feet(f,t,-.62,.42) if t<1.35 else feet(f,1.35,-.62,.42);f.light((0,.22,.05),"#ffc978",.85,2.4,d=(0,-.25,1),cone=70,soft=.8);f.light((1.2,1.8,1.8),"#8fb0e8",.35,5);f.view((.18,.50,1.65-.2*u),(0,.10,-.25),42,roll=-2);f.E(ex=1.2)
@Sh(T_(15,0)-.2)
def c29(f,t,u):wall(f);L47(f,1.);l=(-.75,.35,2.7) if t<1.25 else (2.2,1.15,2.9);v=f.act("vasya",.80,0,1.55,-6,mood="fear",look=l);f.act("masha",.28,0,1.65,4,mood="fear",look=l);f.light((.5,1.5,3.4),"#a9c4ec",1.7,5,wrap=.3);f.view((.45,1.35,5.1-.35*u),(.50,.95,1.0),44,roll=-1)
ep.cards=(T_(15,0),T_(15,2),"Под кровать","На балкон")
def sound():
    from aud import Mix;import aud as Q
    rec=lambda x:Q.spk(x,330,3000,2.0);a=Mix(ep,fx={4:rec});n=times(ep);t=T_;e=ep.dur
    a.bed([(0,.5),(n["c3"],.6),(n["c5"],.8),(n["c6"],.6),(n["c8"],.4),(n["c10"],.35),(n["c12"],.6),(n["c14"],.35),(n["c15"]-.05,.3),(n["c15"],1.),(n["c17a"],.7),(n["c18"],.25),(n["c19"],.15),(n["c21"],.4),(n["c24"]-.05,.4),(n["c24"],.03),(n["c25"]-.05,.03),(n["c25"],.4),(n["c26"],.55),(n["c27"],.0),(n["c28"],.7),(n["c29"],.9),(e-.3,1.),(e,0)],g=-11.5,
     tense=[(0,.1),(n["c5"],.4),(n["c6"],.3),(n["c8"],.5),(n["c10"],.1),(n["c12"],.5),(n["c14"],.4),(n["c15"],1.),(n["c18"],.1),(n["c21"],.2),(n["c24"],0),(n["c26"],.3),(n["c28"],.8),(n["c29"],.5),(e,.8)])
    a.cue(.02,Q.rustle(.35),-15,"карманы");[a.cue(q+.12,s,g,"упало") for q,s,g in zip(IT,(Q.paper(.25),Q.paper(.3),Q.tink(2600,.4)),(-15,-17,-13))];a.cue(n["c2"]+.05,Q.rustle(.3),-20);a.hit(n["c3"],-14)
    [a.cue(n["c5"]+q,Q.metal(.35,190),-13,"ручка") for q in (.45,.80,1.15)];[a.cue(n["c5"]+q+.04,Q.knock(),-15,"стук") for q in (.45,.80,1.15)]
    a.cue(n["c6"]+.1,Q.creak(1.3),-18,"дверь");a.steps(np.arange(n["c6"]+.4,n["c8"]-.1,.5),-21);a.cue(n["c8"],Q.nz(n["c10"]-n["c8"]+.8,2800,5200)*.4,-37,"шипит")
    x=np.concatenate([p[0] for p in ep.pieces if p[3]==4]).astype(float);a.cue(n["c8"]+.25,rec(x),-19,"папин голос из телефона",du=4);a.bell(n["c9"]-.55,-25)
    a.click(n["c10"]+.72,-11);a.cue(n["c11"]+.35,Q.rustle(.3),-20,"в карман");a.steps(np.arange(n["c12"]+.2,n["c13"],.55),-20);a.cue(n["c13"]+.35,Q.creak(1.2),-15,"дверь");a.click(n["c14"]+.02,-15);a.rise(n["c14"]+.2,n["c15"]-n["c14"]-.2,-17,60,500);a.sting(n["c15"]+.03,-8,2.4);a.hit(t(7,5)-.03,-9)
    for q in ("c17a","c17b","c17c","c17d","c17e","c17f"):a.cue(n[q],Q.shutter() if hasattr(Q,"shutter") else Q.clack(),-13,"щелчок камеры")
    a.heart(n["c18"],n["c19"],.9,-15);a.whoosh(n["c19"]-.05,.35,-16)
    t0=t(10,2,0,end=True)+.05;q=(t(11,0)-.12-t0)/3
    for k in range(3):a.cue(t0+k*q,Q.tick(True),-9,"тик");a.cue(t0+(k+.5)*q,Q.tick(False),-13,"так")
    a.rise(t0,3*q,-20,120,900);a.cue(n["c21"]+.08,Q.shing(.8),-13,"нашёл");a.cue(n["c23"]+.05,Q.scratch(.4),-20,"обвёл");a.whoosh(n["c24"]-.25,.45,-20);a.cue(n["c24"],Q.pad((220,277,330),n["c25"]-n["c24"]-.1),-25,"уют");a.cue(t(12,5)+.12,Q.bub(700,.14),-17,"ой")
    a.whoosh(n["c25"]-.25,.4,-20,False);[a.cue(n["c25"]+.3+k*.16,Q.tick(True,.2)*.6,-24,"нитка") for k in range(5)];a.cue(n["c25"]+1.1,Q.rustle(.3),-17);a.cue(n["c26"]+.02,Q.twinkle(),-17,"карта");a.cue(t(14,4)-.10,Q.creak(1.1),-9,"половица");a.steps(n["c28"]+np.array([.15,.75,1.30]),-13);a.heart(n["c28"],e-.3,.75,-12,4);a.rise(e-1.7,1.6,-15,60,420)
    a.master("/home/claude/svid/a07.wav")
if __name__=="__main__":cli(ep,7,sound)
