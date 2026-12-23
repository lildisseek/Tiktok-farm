from common import *
import functools
ep=mk(5,"Зеркало",gaps={1:.35,2:.55,3:.45,4:.40,5:.55,6:.35,7:.5,8:.35,9:.40,10:.55,11:.55,12:.35,13:.65,14:.30,15:.60,16:.75},sgap={(5,0):.25,(16,0):.35,(9,1):.35},tail=2.4)
if __name__=="__main__" and len(sys.argv)>1 and sys.argv[1]=="t":cli(ep,5,None);sys.exit()
T_=ep.T;Sh=ep.shot
@functools.lru_cache(None)
def pic(p,c=None):
    i=Image.open("/home/claude/svid/ref/"+p).convert("RGB");return np.asarray(i.crop(c) if c else i)
def Lc(f,k=1.):f.light((0,2.05,-.9),"#ffc77a",3.6*k,6.5,size=.35,wrap=.25);f.light((0,3.0,2.2),"#9fb8de",2.2,8,cone=75,sh=True,size=.5);f.E(ex=1.25)
VA=dict(x=-.36,z=-.62);MA=dict(x=.36,z=-.78)
@Sh(0)
def a1(f,t,u):
    f.set("lift",num="9");cabin_(f);Lc(f);g=max(.10,.98-.46*t);doors(f,g);z=max(.55,4.4-2.7*t);D=DIM["cop"];f.act("cop",.02,0,z,180,P=walk(D,f.T,2.7,1.),mood="angry",look=(0,1.3,-.6));v=f.act("vasya",-.46,0,-.85,28,mood="panic",look=(0,1.3,1.),tr=(-.56,1.22,.42),wr=1,hr="point",sr="c");f.act("masha",.42,0,-1.0,-14,mood="panic",look=(0,1.2,1.));f.view((.05,1.42,-1.68),(0,1.18,.6),62,roll=-3,hand=2)
def fingers(f,t,out=0.,sh=1.):
    s=sh*.010*np.sin(t*21);f.act("cop",.03+s,0,.62,182,mood="angry",look=(0,1.3,-.5),tr=(s,1.16+.02*np.sin(t*13)*sh,.20+out*.5),sr="w",wr=1,hr="open",fr_=(0,.06,1,-1,0,0),cp=8);return s
@Sh(T_(1,2)-.15)
def a2(f,t,u):
    f.set("lift",num="9");cabin_(f);Lc(f,.9);s=fingers(f,t);doors(f,.095+.012*np.sin(t*17));f.view((.22,1.34,-.95),(0,1.13,.05),40,roll=5,hand=2.);f.glow.append(("spot",(0,1.4,.06),.5,"#9fc4ff",.22))
@Sh(T_(1,5)-.05)
def a3(f,t,u):
    f.set("lift",num="9");cabin_(f);Lc(f);f.act("vasya",-.22,0,-1.36,6,mood="panic",look=(0,1.1,.1),tl=(-.10,1.0,.34),wl=1,hl="open",cp=-4);f.act("masha",.24,0,-1.26,-8,mood="panic",look=(0,1.1,.1),tl=(.03,.10,.27),sl="h",wl=1,tr=(-.03,.10,.27),sr="h",wr=1,hl="fist",hr="fist");f.cam((0,1.10,-1.3),az=2,el=2,dist=2.1,fov=46,push=.12,hand=2)
@Sh(T_(1,6)-.12)
def a4(f,t,u):
    f.set("lift",num="9");cabin_(f);Lc(f,.9);o=seg(t,.45,.62);fingers(f,t,o,1.6*(1-o));doors(f,.095*(1-seg(t,.55,.70))+.010*np.sin(t*19)*(1-o));f.view((-.16,1.30,-1.05),(0,1.15,.05),42,roll=-4,hand=2+3*np.exp(-((t-.72)/.08)**2));f.glow.append(("spot",(0,1.4,.06),.5,"#9fc4ff",.22*(1-o)))
@Sh(T_(2,0)-.42)
def a5(f,t,u):
    f.set("lift",num="5");cabin_(f);Lc(f);doors(f,.98*ease((t-.25)/1.0));f.act("vasya",.20,0,-.55+.22*seg(t,.8,1.4),4,mood="fear",look=(-.8,1.2,2.2) if t<1.2 else (.9,1.2,2.2));f.act("masha",-.24,0,-.42,-6,mood="fear",look=(.7,1.0,2.4));f.cam((0,1.55,0),az=-4,el=0,dist=3.6,fov=44,push=.10)
def Ld(f,k=1.):f.light((-.1,2.7,.5),"#dff0e6",2.6*k,8,d=(0,-1,.25),cone=80,sh=True,size=.4);f.light((1.2,1.6,3.0),"#8fb0e0",1.0,6);f.glow.append(("spot",(-.1,2.86,.2),1.0,"#dff0e6",.18*k));f.E(ex=1.25)
@Sh(T_(3,0)-.15)
def a6(f,t,u):
    f.set("landing",num="24");Ld(f,1+.0*t);v=f.act("vasya",.62,0,.34,-6,P=sit_floor(DIM["vasya"],f.T),mood="think",look=(.2,.6,3.),nr=3);f.act("masha",.20,0,.36,4,P=sit_floor(DIM["masha"],f.T,1.),mood="sleepy",face=dict(lid=0),nr=-20,np=14,look=None);f.cam((.12,.92,.2),az=6,el=5,dist=3.3,fov=42,push=.10);f.E(tint=(.90,.98,1.14),sat=.85)
@Sh(T_(3,7)-.12)
def a7(f,t,u):
    f.set("home");f.light((1.2,1.35,.4),"#ffcf93",2.0,7,size=.3,wrap=.3);f.light((0,2.7,1.8),"#ffe6c4",2.6,8,cone=75,sh=True,size=.5);s=8*np.sin(t*9)*np.exp(-t*.9);p=f.act("papa",0,0,.2,-6,mood="kind",look=(.1,1.5,3.),tr=(-.10,1.22,.50),wr=1,hr="fist",fr_=(0,1,.2,0,0,1),prr=(-1,-.6,-.1));h=p["handR"][:3,3];f.prop("keys",ST.keyring,T(h[0],h[1]+.03,h[2]+.07)@Rz(s)@S(2.3));f.cam("papa",az=-4,el=1,dist=2.2,fov=41,push=.08,off=(-.02,-.16))
KY=.90 # высота замка
def keyd(f,sw,s=1.):f.prop("keys",ST.keyring,T(-.361,KY,.105)@Rz(sw)@S(s))
@Sh(T_(4,0)-.12)
def a8(f,t,u):
    f.set("landing",num="24");Ld(f);keyd(f,16*np.sin(t*7.5)*np.exp(-t*.55),1.15);f.light((-.1,1.2,1.0),"#dcebff",.55,3);f.cam((-.31,.92,.08),az=16,el=7,dist=1.12,fov=36,push=.34,roll=-4,near=.02)
@Sh(T_(4,6)-.25)
def a9(f,t,u):
    f.set("landing",num="24");Ld(f);keyd(f,5*np.sin(t*7),1.);f.act("vasya",.42,0,1.05,196,mood="fear",look=(-.36,.9,.1));f.act("masha",-1.02,0,1.0,150,mood="fear",look=(-.36,.9,.1));f.cam((-.26,1.02,.3),az=2,el=5,dist=3.5,fov=42,push=.14)
def Lh2(f,k=.35):f.light((.5,2.5,3.7),"#7f9fd6",k,6);f.E(ex=1.2,fogk=.05)
@Sh(T_(5,0)-.15)
def a10(f,t,u):
    f.set("hall24");Lh2(f,1.4);z=3.3-.55*t;v=f.act("vasya",.30,0,z,184,P=walk(DIM["vasya"],f.T,.55,0),mood="fear",look=(.1,1.2,.5),tr=(-.16,1.18,.52),wr=1,hr="fist");m=f.act("masha",-.32,0,z+.12,180,P=walk(DIM["masha"],f.T,.55,0,1.5),mood="fear",look=(-.6,1.1,.5));f.phone(v,"R",yaw=180,led=.42,off=(0,.02,.09),scale=1.2);f.light((.25,1.2,z-.7),"#dcebff",1.2,4);f.cam((0,1.12,z),az=180,el=2,dist=2.4,fov=44,push=0,off=(0,-.02),roll=2)
def torchroom(f,t,kind,a,b,eye,k=13.,c=26):
    f.set("room",kind=kind);w=ease(min(1,t/max(f.d*.8,.1)));g=np.array(a)*(1-w)+np.array(b)*w;f.view(eye,g*.42+np.array([0,.80,.4])*.58,60,roll=2*np.sin(t));f.torch(k,c,tgt=g,off=(.2,-.2));f.light((0,2.6,2.6),"#6f8cc4",.75,7);f.E(ex=1.2,fogk=.04)
@Sh(T_(5,2)-.1)
def a11(f,t,u):torchroom(f,t,"papa",(-1.3,.6,.3),(1.3,.9,-.2),(.2,1.5,3.7))
@Sh(T_(5,6)-.1)
def a12(f,t,u):torchroom(f,t,"vasya",(1.4,1.0,-.2),(-1.2,.6,.4),(-.2,1.5,3.7))
@Sh(T_(5,9)-.12)
def a13(f,t,u):torchroom(f,t,"masha",(-1.1,.5,.4),(.9,.6,.3),(.0,1.75,3.75),13.,34);f.act("masha",-.62,0,2.45,176,mood="sad",look=(.8,.6,.2)) if 0 else None
@Sh(T_(6,0)-.1)
def a14(f,t,u):torchroom(f,1.,"masha",(1.25,1.25,-.2),(1.25,1.25,-.2),(.55,1.55,2.6),9.,24);f.cam_["fov"]=42;f.cam_["tgt"]=np.array([1.2,1.05,-.2]);
@Sh(T_(6,2)-.1)
def a15(f,t,u):f.set("room",kind="masha");f.view((-.35-.15*u,.62,2.25),(.02,.10,.75),42,roll=-5);f.torch(5.,22,tgt=(.05,.1,.85));f.light((0,2.6,2.6),"#6f8cc4",.3,7);f.E(ex=1.2)
@Sh(T_(6,4)-.1)
def a16(f,t,u):f.set("room",kind="masha");f.view((.9,.95,2.75),(.68+.1*u,.05,1.1),42,roll=4);f.torch(6.,24,tgt=(.7,.05,1.2));f.light((0,2.6,2.6),"#6f8cc4",.3,7);f.E(ex=1.2)
BT=(-.12,.004,1.42)
@Sh(T_(7,0)-.12)
def a17(f,t,u):
    f.set("room",kind="masha");f.prop("button",ST.button,T(*BT)@Rx(4)@S(1.25));k=.5+.5*np.sin(t*3.2);f.view((BT[0]-.05,.42-.16*u,BT[2]+.62-.20*u),(BT[0]+.02,.0,BT[2]-.02),34,roll=-3,near=.02);f.torch(1.6,16,tgt=BT,off=(.1,.1));f.glow+=[("spot",(BT[0]+.015,.02,BT[2]+.012),.10+.05*k,"#ffe9a8",1.1*k)];f.light((0,2.6,2.6),"#6f8cc4",.3,7);f.E(ex=1.2)
@Sh(T_(8,0)-.22)
def a18(f,t,u):
    f.set("room",kind="masha");m=f.act("masha",-.1,0,1.35,2,P=dict(stand(f.T),hy=.18,fl=(.03,0,.16),fr=(-.02,0,-.12,25)),mood="calm",look=(-.05,.92,2.0),tr=(-.13,.665,.38),wr=1,hr="fist",fr_=(.2,1,.15,0,0,1));h=m["handR"][:3,3];f.prop("button",ST.button,T(h[0]+.005,h[1]+.085,h[2]+.045)@Rx(78)@S(1.15));f.glow.append(("spot",(h[0]+.01,h[1]+.095,h[2]+.06),.07,"#ffe9a8",.8+.5*np.sin(t*5)));f.cam("masha",az=-4,el=6,dist=1.85,fov=39,push=.10,off=(.0,-.13));f.torch(3.6,30);f.light((.8,1.6,2.4),"#9fb8e6",.7,5);f.E(ex=1.2)
@Sh(T_(9,0)-.1)
def a19(f,t,u):
    f.set("room",kind="masha");w=seg(t,.15,.65);m=f.act("masha",-.1,0,1.35,6,mood="calm",look=(-.1,.6,2.0) if t<1.0 else (.5,1.2,2.6),tr=np.array([-.075,.55,.34])*(1-w)+np.array([-.115,.425,.215])*w,wr=1,hr="fist",fr_=(0,.6-1.5*w,.6,0,0,1));f.cam((-.1,.66,1.4),az=-12,el=8,dist=1.95,fov=40,push=.08);f.torch(3.4,32);f.light((.8,1.6,2.4),"#9fb8e6",.7,5);f.E(ex=1.2)
@Sh(T_(9,5)-.1)
def a20(f,t,u):
    f.set("hall24");Lh2(f,.8);z=2.3-.62*t;f.act("vasya",.26,0,z,0,P=walk(DIM["vasya"],-f.T,.62,0),mood="fear");f.act("masha",-.26,0,z-.05,0,P=walk(DIM["masha"],-f.T,.62,0,1.),mood="fear");f.view((.05,.34,z-1.55),(0,.22,z),46,roll=-4);f.light((0,1.0,z+1.3),"#dcebff",1.8,4);f.light((.3,.6,z-1.2),"#9fb8e6",.7,3)
def duoM(f,t,up=0.,mk_=True,lk=None,mood="fear",hand=0.):
    """двое у зеркала спиной к нам"""
    v=f.act("vasya",.52,0,.92,184,mood=mood,look=lk if lk is not None else (.15,1.35,-.6),tr=(-.12,1.02,.40),wr=1,hr="fist");m=f.act("masha",-.46,0,.86,176,mood=mood,look=(-.38,1.10,-.9),tr=(-.34,.95+.05*np.sin(t*3)*hand,.24),wr=hand,hr="open",fr_=(0,1,0,0,0,1));return v,m
def Lm(f,t,led=1.):
    f.light((.18,1.05,.42),"#dcebff",.95*led,4,size=.2,wrap=.3);f.light((0,2.75,1.2),"#8fa8d8",.55,5,d=(0,-1,-.2),cone=60,sh=True);f.E(ex=1.25,fogk=.05)
@Sh(T_(9,9)-.12)
def a21(f,t,u):f.set("hall24");duoA(f,t);Lm(f,t,1.3);f.mirror();f.view((.95-.12*u,1.38,2.95-.25*u),(-.12,.92,-.1),43)
def duoA(f,t,hand=0.):
    """Маша перед зеркалом, Вася слева — отражение видно справа сзади"""
    m=f.act("masha",-.10,0,.80,180,mood="fear",look=(-.10,1.02,-.9),tl=(.36,.98+.05*np.sin(t*4)*hand,.16),wl=hand,hl="open",fl_=(0,1,0,0,0,1));v=f.act("vasya",-.74,0,1.25,160,mood="fear",look=m["hc"]+[0,0,-.3]);return m
@Sh(T_(10,0)-.2)
def a22(f,t,u):f.set("hall24");duoA(f,t,seg(t,1.0,1.5));Lm(f,t,1.3);f.mirror();f.view((.52,1.12,1.70-.18*u),(-.14,.97,-.75),36,roll=2)
def chatlayer(f):
    if "chat" not in f.ep.sp:f.ep.sp["chat"]=1;f.ep.r.screen(0,U2.chat(U2.photo2()))
    return 0
@Sh(T_(11,0)-.12)
def a23(f,t,u):f.set("hall24");Lh2(f,.8);chatlayer(f);f.light((.4,1.8,2.6),"#cfe0ff",1.2,4);w=back(t/.35);handphone(f,0,(0,1.32-.5*(1-w),1.6),yaw=-8+4*u,pitch=-4,roll=3);f.view((.02,1.33,3.25-.42*ease(u)),(0,1.28,1.6),40,roll=-2);f.E(bl=.35)
ZF=[0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64]
@Sh(T_(11,5)-.12)
def a24(f,t,u):
    f.set("hall24");f.view((0,1.2,3),(0,1.2,0),40);k=min(len(ZF)-1,int(ease(t/1.05)*(len(ZF)-1)+.5));p=pic(f"zm_{ZF[k]}.png",(135,0,945,1440));f.post.append(lambda im:(U2.paste(im,p,540,960,1080*(1+.03*u),1920*(1+.03*u)),))
def stripe(im,pts,col,w,al=1.,dash=0,z=1.):
    L=im.copy();P=np.array(pts,float)
    n=60;q=np.linspace(0,1,n);X=np.interp(q,np.linspace(0,1,len(P)),P[:,0]);Y=np.interp(q,np.linspace(0,1,len(P)),P[:,1])
    for i in range(n-1):
        if dash and (i//dash)%2:continue
        cv2.line(L,(int(X[i]*z),int(Y[i]*z)),(int(X[i+1]*z),int(Y[i+1]*z)),col,max(1,int(w*z)),cv2.LINE_AA)
    cv2.addWeighted(L,al,im,1-al,0,im)
@Sh(T_(11,9)-.12)
def a25(f,t,u):
    f.set("hall24");f.view((0,1.2,3),(0,1.2,0),40);p=pic("zm_64.png",(135,0,945,1440));kk=T_(11,"другую")-T_(11,9)+.1;a=ease((t-kk)/.25);al=a*(.55+.35*np.sin(t*9))
    def P(im):
        z=im.shape[1]/1080;U2.paste(im,p,540,960,1080*(1.03+.05*u),1920*(1.03+.05*u))
        if a>0:stripe(im,[(470,700),(545,860),(640,1080)],(255,255,255),30,al,3,z);cv2.arrowedLine(im,(int(560*z),int(560*z)),(int((560-190*a)*z),int(560*z)),(255,154,31),max(1,int(16*z)),cv2.LINE_AA,tipLength=.32)
    f.post.append(P)
@Sh(T_(12,0)-.12)
def a26(f,t,u):
    f.set("hall24");f.view((0,1.2,3),(0,1.2,0),40);a=pic("g_1_11.png",(200,330,860,1440));b=pic("zm_64.png",(225,340,885,1450));k2=T_(12,"у")-T_(12,0)
    def P(im):
        im[:]=(im*.10).astype(np.uint8);w1=ease(t/.25);w2=ease((t-.12)/.25);U2.paste(im,a,276-560*(1-w1),800,516,None,1,-1.5,8,(230,236,246),.7);U2.paste(im,b,804+560*(1-w2),800,516,None,1,1.5,8,(230,236,246),.7);U2.label(im,"ВО ДВОРЕ",276-560*(1-w1),1330,50,rot=-1.5);U2.label(im,"В ЗЕРКАЛЕ",804+560*(1-w2),1330,50,rot=1.5);z=im.shape[1]/1080;q=ease((t-.8)/.3)
        if q>0:U2.big(im,"=",540,800,230,(255,58,40),q,18)
    f.post.append(P)
@Sh(T_(13,0)-.2)
def a27(f,t,u):f.set("hall24");m=f.act("masha",-.1,0,1.6,4,mood="fear",look=(.5,1.45,2.9));f.light((.5,1.15,2.5),"#dcebff",1.8,4,wrap=.3);f.light((-.8,2.2,2.2),"#8fa8d8",.7,5);f.cam("masha",az=2,el=4,dist=1.55,fov=39,push=.12,off=(.02,-.08),roll=-2);f.E(ex=1.2)
@Sh(T_(14,0)-.12)
def a28(f,t,u):
    f.env=dict(ST.NIGHT);f.act("killer",-.36,0,0,6,look=(0,1.3,4.));w=ease((t-.15)/.5);f.act("lida",.36,0,.06,-6,look=(0,1.3,4.));f.light((-.5,2.9,1.2),"#dfe9ff",3.6,7,d=(0,-1,-.45),cone=34,sh=True);f.light((.5,2.9,1.2),"#dfe9ff",3.6*w,7,d=(0,-1,-.45),cone=34,sh=True);f.light((0,1.2,3.2),"#8fa8d8",.55,6);f.cam((0,1.34,0),az=0,el=-3,dist=3.35,fov=42,push=.14);f.E(ex=1.15,fogk=.10,vg=1.)
@Sh(T_(15,0)-.15)
def a29(f,t,u):
    f.set("hall24");w=seg(t,.55,1.0);v=f.act("vasya",.1,0,1.5,0,mood="fear" if t<1.05 else "panic",look=np.array([.0,.8,2.1])*(1-w)+np.array([.0,1.55,3.6])*w,tr=(-.08,.92,.42),wr=1,hr="fist");f.light((.06,.98,2.15),"#bcd8ff",1.35,3,wrap=.35);f.light((-.8,2.3,2.4),"#8fa8d8",.45,5);f.cam("vasya",az=-6,el=4-3*w,dist=1.7,fov=40,push=.12,off=(0,-.10));f.E(ex=1.2)
def second(f,t,k=1.,z=2.75,x=.0):
    """вторая маска: стоит в глубине прихожей, видна только в зеркале"""
    return f.act("lida",x,0,z,180,P=dict(stand(f.T),al=(3,7,8),ar=(3,7,8)),look=(0,1.25,.8))
@Sh(T_(15,3)-.15)
def a30(f,t,u):
    """зеркало: снизу вверх — розовые тапочки, плащ, маска"""
    f.set("hall24");duoM(f,t,mood="fear",lk=(.2,1.4,-1.));second(f,t,z=2.75);Lm(f,t,.8);k=ease((t-.05)/.5);f.light((0,2.5,1.6),"#dfe9ff",3.2*k,6,d=(0,-1,.55),cone=44,sh=True);f.mirror(only=("lida",));w=ease((t-.55)/(max(.9,f.d-1.1)));f.view((.0,1.02,2.35),(0,.16+1.22*w,-2.75),27,roll=-2+3*w,hand=1.5);f.E(vg=.95,ex=1.35)
@Sh(T_(15,10)-.1)
def a31(f,t,u):f.set("hall24");duoM(f,t,mood="panic",lk=(.2,1.4,-1.));second(f,t,z=2.6);Lm(f,t,.7);f.light((0,2.6,1.9),"#dfe9ff",3.0,5,d=(0,-1,.45),cone=36,sh=True);f.mirror(only=("lida",));f.view((.0,1.50,1.62-.10*u),(0,1.36,-2.6),30,roll=2.5)
@Sh(T_(16,0)-.2)
def a32(f,t,u):f.set("hall24");duoM(f,t,mood="fear",lk=(.3,1.3,-.9) if t<1.6 else (.0,1.4,-2.));second(f,t,z=2.62);Lm(f,t,.9);f.light((0,2.65,2.0),"#dfe9ff",2.6,5,d=(0,-1,.40),cone=38,sh=True);f.mirror(only=("lida",));f.view((.0,1.42,2.95-.24*u),(0,1.08,-.4),42,roll=0);f.E(vg=.95)
ep.cards=(T_(16,0),T_(16,1),"Обернуться","Сделать вид")
def sound():
    from aud import Mix;import aud as Q
    a=Mix(ep,fx={2:lambda x:Q.spk(x,300,3600,1.6)});n=times(ep);t=T_;e=ep.dur
    a.bed([(0,1.),(n["a5"],.5),(n["a6"],.25),(n["a7"],.12),(n["a8"]-.05,.12),(n["a8"],.8),(n["a10"],.55),(n["a11"],.4),(n["a13"],.8),(n["a17"],.35),(n["a19"],.3),(n["a21"],.45),(n["a22"],.12),(n["a24"],.5),(n["a26"],.8),(n["a27"],.10),(n["a28"],1.),(n["a29"],.0),(n["a30"],.15),(n["a30"]+1.2,1.),(e-.3,1.),(e,0)],g=-11.5,
     tense=[(0,1.),(n["a5"],.1),(n["a7"],0),(n["a8"],.6),(n["a10"],.4),(n["a13"],.6),(n["a17"],.1),(n["a21"],.3),(n["a22"],0),(n["a25"],.5),(n["a26"],.8),(n["a27"],0),(n["a28"],1),(n["a29"],0),(n["a30"]+.4,.3),(n["a31"],1.),(e,.9)])
    a.sting(0,-10,1.6);a.cue(.05,Q.servo(1.7,70,110,.5),-17,"двери лифта");a.steps(np.arange(.1,1.75,.21),-13,"run");a.hit(n["a2"]+.08,-8);[a.cue(k,Q.metal(.35,210),-19,"дёргает") for k in (n["a2"]+.3,n["a2"]+.62,n["a4"]+.18)];[a.cue(k,Q.gasp(.3),-19,"вздох") for k in (n["a3"]+.05,n["a3"]+.55)];a.cue(n["a4"]+.62,Q.clang(120,.8),-9,"захлопнулись");a.cue(n["a4"]+.8,Q.nz(1.6,50,130)*.7,-22,"гул лифта")
    a.bell(n["a5"]+.02,-14);a.cue(n["a5"]+.28,Q.servo(1.05,80,60,.5),-19,"двери")
    for k in np.arange(n["a6"]+.2,n["a7"],1.):a.cue(k,Q.tick(int(k)%2==0,.7),-27,"часы")
    for k in (0,.22,.4,.62):a.cue(n["a7"]+.05+k,Q.tink(3100+500*np.sin(k*9),.3),-23,"ключи")
    a.sting(n["a8"]+.02,-12,1.6);[a.cue(n["a8"]+.1+k*.42,Q.tink(2700+300*(k%2),.22),-22-k*1.6,"ключи качаются") for k in range(6)];a.hit(t(4,6)-.02,-10)
    a.cue(n["a10"]-.05,Q.creak(1.1),-17,"дверь скрипит");a.steps(np.arange(n["a10"]+.3,n["a11"],.5),-20);a.click(n["a11"],-22);a.click(n["a12"],-22);a.hit(n["a13"]+.05,-8);a.sting(t(5,11)-.05,-13,1.6,.6);[a.cue(n[q]+.02,Q.whoosh(.22) if hasattr(Q,"whoosh") else Q.nz(.22,600,4000),-20,"резко") for q in ("a14","a15","a16")];a.heart(n["a14"],n["a17"],.8,-14)
    a.cue(n["a17"]+.25,Q.twinkle(),-21,"блеск");a.cue(n["a18"]+.05,Q.tink(2900,.4),-22,"пуговица");a.cue(n["a19"]+.35,Q.rustle(.35),-20,"карман");a.steps(np.arange(n["a20"]+.1,n["a21"]+.2,.42),-19);a.cue(n["a20"]+.7,Q.creak(.6),-24,"половица")
    a.heart(n["a22"]+.5,n["a23"],1.,-16);a.cue(n["a23"]+.05,Q.click(),-15,"экран");a.whoosh(n["a24"]-.05,.6,-16);a.rise(n["a25"],n["a26"]-n["a25"]-.05,-17,90,600);a.hit(n["a26"]+.05,-8);a.hit(n["a26"]+.2,-9);a.sting(n["a26"]+.82,-9,1.8)
    a.hit(n["a28"]+.02,-8);a.hit(n["a28"]+.40,-6);a.heart(n["a29"],n["a30"],.85,-13,3);a.cue(n["a30"]+.1,Q.creak(1.3),-19,"шкаф скрипит");a.rise(n["a30"]+.2,n["a31"]-n["a30"]-.2,-13,60,800);a.sting(n["a31"]+.02,-6,2.6);a.heart(n["a32"],e-.3,.75,-11,4);a.rise(e-1.6,1.5,-15,60,420)
    a.master("/home/claude/svid/a05.wav")
if __name__=="__main__":cli(ep,5,sound)
