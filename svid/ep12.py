from common import *
ep=mk(12,"Крыша",gaps={1:.40,2:.50,3:.55,4:.55,5:.40,6:.45,7:.65,8:.55,9:.55,10:.50,11:.60,12:.45,13:.60,14:.55,15:.80,16:.85},sgap={(2,0):.25,(2,1):.3,(3,0):.2,(3,1):.2,(3,2):.35,(4,0):.35,(6,0):.3,(8,0):.3,(8,1):.4,(8,2):.3,(9,0):.35,(9,1):.35,(13,0):.4,(13,1):.45,(16,0):.4},tail=2.4)
if __name__=="__main__" and len(sys.argv)>1 and sys.argv[1]=="t":cli(ep,12,None);sys.exit()
from ep12lib import *
from ep11lib import Ls
T_=ep.T;Sh=ep.shot
SHI=dict(shirt=1)
@Sh(0)
def k1(f,t,u):
    f.set("chutewall");Lmach(f,.8);q=T_(1,2)-.05;p=ease((t-q+.25)/.18)-ease((t-q-.12)/.2)*.6;f.ep.r.screen(2,U2.files(0,"03:52",max(0,t-q) if t>q else .001));handphone(f,2,(0,1.32,1.6),yaw=-3,pitch=-4,roll=2,thumb=1.25*p);f.light((0,1.5,2.4),"#a9c8ff",.9,2.4,wrap=.3);f.view((.03,1.36,2.92-.35*u),(0,1.34,1.6),42,roll=-2);f.E(bl=.4)
    if t>q:
        w=(t-q)/.5
        if w<1:f.post.append(lambda im:cv2.circle(im,(int(330*im.shape[1]/1080),int(790*im.shape[1]/1080)),int((60+190*w)*im.shape[1]/1080),(255,110,90),max(1,int(14*(1-w)*im.shape[1]/1080)),cv2.LINE_AA))
@Sh(T_(1,3)-.10)
def k1b(f,t,u):
    f.set("chutewall");Lmach(f);d=t-1.05;a=46*ease(t/.25)-46*ease((t-1.65)/.10);f.prop("hop",ST.hopper,T(0,.93,.52)@Rx(a));v=f.act("vasya",.52,0,1.35,214,mood="grit",look=(0,1.1,.5),tr=np.array([.02,1.52,.66]) if t<1.2 else np.array([.10,1.42,.72]),sr="w",wr=ease(t/.35),hr="fist" if d<0 else "open",fr_=(-.1,-.5,1,0,-1,-.4));f.act("masha",-.72,0,1.45,160,mood="fear",look=(0,1.1,.5));h=v["handR"][:3,3]
    if d<.42:y=0 if d<0 else 4.6*d*d;f.prop("phone",phone_mesh,T(h[0]+.0,h[1]-.10-y,h[2]-.06-.05*min(1,max(0,d)/.2))@R(20+260*max(0,d),30,10)@S(1.25));f.glow.append(("spot",(h[0],h[1]-.10-y,h[2]-.02),.22,"#9fc4ff",.5))
    f.view((-.40,1.78,3.55-.2*u),(.20,1.16,.6),42,roll=2,hand=1+5*np.exp(-((t-1.74)/.06)**2))
@Sh(T_(2,0)-.12)
def k2(f,t,u):
    f.set("chute");y=-2.6-4.6*t-1.1*t*t;p=np.array([.10*np.sin(t*5),y-1.25,.08*np.cos(t*6)]);A=T(*p)@R(70+240*t,130*t,90*t);f.prop("phone",phone_mesh,A@S(2.1));f.ep.r.screen(2,U2.files(0,"03:52",t));f.prop("scr2f",lambda:plane(.098,.206,em=1.6,layer=202),A@S(2.1)@T(0,0,.0085),sh=False);f.light(p+np.array([0,.25,0]),"#cfe0ff",1.5,4.2);f.light((0,y+.3,0),"#ffd9a0",.7,3.4)
    for i in range(3):s=(t*1.6+i/3)%1.;f.glow.append(("spot",p,.18+.55*s,"#ff5a48",.22*(1-s)))
    f.view((.02,y,.14),(0,y-3.,-.06),64,roll=60*t,hand=1.5)
def fac(f,lit,FH=ST.FH):
    f.set("facade");f.light((0,FH*6,9),"#7d9bd0",3.0,30)
    for i,v in lit.items():
        if v>.02:A=np.eye(4);A[1,3]=FH*(i-1);f.prop(f"fl{i}",lambda i=i:ST.facade_lit(f.ep.tx,i),A,sh=False);f.glow.append(("spot",(0,FH*(i-1)+1.5,.25),2.4,"#ffb24a",.32*v))
@Sh(T_(2,4)-.12)
def k2b(f,t,u):
    per=f.d/6.9;q=min(t/per,6.95);i=8-int(q);r=q-int(q);L={i:1.}
    if i<8:L[i+1]=max(0,1-r*1.6)
    fac(f,L);F_=ST.FH;d=1 if i%2 else -1;x=(-1.25+2.5*r)*d;f.act("cop",x,F_*(i-1)+.62-.35*r,-.75,90*d,o=dict(black=1),mute=True,P=walk(DIM["cop"],f.T,3.2,1.));yy=F_*(7.5-q)+1.3;f.view((-.6,yy+.8,9.6-.5*u),(0,yy,0),38,roll=-2);f.E(rain=.55)
@Sh(T_(3,0)-.12)
def k3(f,t,u):
    f.set("attic");z=.9-2.6*t;w=lambda k,ph:walk(DIM[k],f.T,2.6,1.,ph);f.act("vasya",.30,0,z-.7,182,P=w("vasya",0));f.act("masha",-.38,0,z,180,P=w("masha",1.));f.act("papa",.62,0,z+.75,182,P=w("papa",2.));f.view((-.1,1.45,3.7-1.0*t),(0,1.05,-3),52,roll=3*np.sin(t*8),hand=3);f.torch(17,25);f.light((0,1.6,-3.6),"#cfe0ff",1.8,4)
@Sh(T_(3,1)-.12)
def k3b(f,t,u):
    f.set("roof");fl=bolt(f.T,(T_(3,2)-.02,));Lr12(f,1.,fl);rdoor(f,108*ease(t/.2));g=lambda k,x,z0,z1,ph,**o:f.act(k,x,0,z0+(z1-z0)*ease(t/1.5),0,P=walk(DIM[k],f.T,1.7,.6,ph) if t<1.3 else dict(stand(f.T)),mood="fear",look=(x*.3,1.4,6.),**o);g("masha",-.10,-2.4,.55,0);g("vasya",.42,-3.0,-.05,1.);g("papa",-.72,-3.5,-.55,2.);g("orlova",.98,-4.2,-.95,.5);f.light((-.3,2.2,4.8),"#b9ccf0",3.4,7.5,wrap=.3);f.view((-1.1+.3*u,1.75,6.7-.5*u),(0,1.15,-.9),44,roll=2)
@Sh(T_(3,3)-.10)
def k3c(f,t,u):
    f.set("roof");fl=bolt(f.T,(T_(3,6)-.05,));Lr12(f,1.,fl);w=ease((t-.35)/1.5);f.act("vasya",.50,0,2.75,178,mood="fear",look=(0,1.2+2*w,9.));f.act("masha",-.12,0,2.95,182,mood="fear",look=(0,.6+2*w,9.));f.act("papa",-.80,0,2.7,178,mood="fear",look=(0,1.2+2*w,9.));f.view((.1,1.95,-.75+.2*u),(0,1.15+1.5*w,3.6),50,roll=-1)
@Sh(T_(4,0)-.15)
def k4(f,t,u):
    f.set("roof");a=ease((t-.16)/.12);Lr12(f,1.,bolt(f.T,(T_(4,1)+.05,)));rdoor(f,112*a+5*np.sin(t*24)*np.exp(-t*3.5)*(t>.3));f.light((0,1.6,-3.6),"#ffcf90",3.2*a,5);z=lambda q0:ease((t-q0)/.9);b=T_(4,2)-T_(4,0)+.05
    if t>.35:f.act("cop",-.32,0,-3.3+1.7*z(.35),2,P=walk(DIM["cop"],f.T,1.7,.3) if t<1.2 else dict(stand(f.T)),mood="angry",look=(0,1.2,5.),hl="fist",hr="fist")
    if t>b:f.act("lida",.52,0,-3.5+1.75*z(b),-4,P=walk(DIM["lida"],f.T,1.7,.3) if t<b+.9 else dict(stand(f.T)),mood="cold",look=(0,1.2,5.),o=dict(robe=1))
    f.view((.0,1.25,4.2-.4*u),(.06,1.30,-2.2),42,roll=-2,hand=1+4*np.exp(-((t-.28)/.08)**2))
@Sh(T_(5,0)-.18)
def k5(f,t,u):f.set("roof");Lr12(f,1.,bolt(f.T,(T_(5,0)+.12,)));f.light((.4,1.5,1.0),"#dcebff",1.6,3.4,wrap=.3);f.act("cop",0,0,-1.0,4,mood="angry",look=(.1,1.3,2.),tr=(-.18,1.30,.62),wr=back(t/.25),hr="open",fr_=(.1,.3,1,-.2,1,0));f.cam("cop",az=8,el=-4,dist=1.75,fov=42,push=.16,off=(.02,-.10),roll=-4)
def mjack(f,x,z,yaw,jp,P=None,swing=0.,look=None,mood="brave",**k):
    """Маша в тельняшке, куртка в руке"""
    m=f.act("masha",x,0,z,yaw,P=P,mood=mood,look=look,o=SHI,tr=jp,wr=1,sr="w",hr="fist",fr_=(0,-.7,.7,0,0,1),**k);h=m["handR"][:3,3];f.prop("jkt",lambda:ST.jacket(True),T(h[0],h[1]-.05,h[2])@Ry(yaw)@Rz(swing)@T(0,-.27,.03)@S(.95));return m
@Sh(T_(6,0)-.15)
def k6(f,t,u):
    f.set("roof");Lr12(f);f.light((.4,1.3,2.9),"#cfe0ff",1.5,3.6,wrap=.3);o=T_(6,1)-T_(6,0)+.40;l=(-.3,1.5,-2.)
    if t<o:w=ease((t-.2)/.5);f.act("masha",0,0,1.2,14,mood="brave",look=(.4,1.2,3.) if t>.25 else (.9,1.4,.0),tl=(.10,.74,.22),tr=(-.10,.74,.22),wl=w,wr=w,hl="fist",hr="fist",cr=5*np.sin(t*9)*w)
    else:w=ease((t-o)/.35);mjack(f,0,1.2,14,np.array([-.40-.12*w,.80+.20*(1-w),1.36]),swing=30*(1-w)+6*np.sin(t*5),look=(.4,1.2,3.))
    f.act("vasya",-.72,0,.35,20,mood="panic",look=(0,1.1,1.2));f.cam((-.10,.98,1.1),az=6,el=3,dist=2.5,fov=42,push=.10,roll=-1)
@Sh(T_(6,3)-.12)
def k6b(f,t,u):
    f.set("roof");Lr12(f);z=1.5+1.05*min(t,1.5);mjack(f,.0,z,2,np.array([-.34,.80,z+.10]),P=walk(DIM["masha"],f.T,1.05,0) if t<1.5 else None,swing=7*np.sin(t*6),look=(0,.9,9.));f.act("cop",.95,0,.2,-24,mood="think",face=dict(sweat=True),look=(0,1.,z));f.view((-1.7,1.35,-.6+.3*u),(.15,.92,2.6),46,roll=2)
@Sh(T_(7,0)-.35)
def k7(f,t,u):
    f.set("roof");Lr12(f,1.1);f.light((.6,1.4,5.2),"#cfe0ff",1.9,3.6,wrap=.3);rl=T_(7,0,end=True)-T_(7,0)+.45;s=5*np.sin(t*4);b=t>rl
    if not b:mjack(f,0,3.02,0,np.array([-.12,1.16,3.70]),swing=s,look=(.35,1.35,5.6) if t>.2 else (.2,.6,4.6),mood="calm",face=dict(mouth="smile",lid=.75,br=-.2,sweat=False))
    else:q=t-rl;f.act("masha",0,0,3.02,0,mood="calm",o=SHI,look=(.35,1.35,5.6),face=dict(mouth="grin",sweat=False),tr=(-.12,1.16,.68),wr=1,hr="open",fr_=(0,.2,1,0,-1,0));f.prop("jkt",lambda:ST.jacket(True),T(-.12,.85-4.2*q*q,3.72)@Rz(s+90*q)@S(.95))
    f.act("cop",.95,0,.9,-14,mood="panic",look=(-.1,1.1,3.7),face=dict(px=-.2));f.act("lida",-1.0,0,.7,12,mood="panic",look=(-.1,1.1,3.7),o=dict(robe=1),mute=True);f.view((.55,1.82,5.35-.15*u),(-.02,.96,3.0),44,roll=-2)
def jfall(f,y,x,z,T0,s=1.,fl=1.):A=T(x,y,z)@R(40+30*np.sin(T0*2.3),T0*70,30*np.sin(T0*3.1))@S(s);f.prop("jkt",lambda:ST.jacket(True),A);return A
@Sh(T_(8,0)-.10)
def k8(f,t,u):
    yardtop(f);y=-.6-4.0*t-.35*t*t;jfall(f,y,.25*np.sin(t*2.2),RZ+1.5+1.6*min(1,t*.5),t,1.25);f.light((.5,3,RZ+3.),"#cfe0ff",4.6,14,wrap=.4);f.light((.3,y+2.,RZ+2.5),"#cfe0ff",2.2,5,wrap=.4);f.light((-.85,-21,RZ+6.3),"#ffe2b0",34,12,d=(.1,-1,.1),cone=52);f.view((.0,1.1,RZ+.1),(.1,-9.-2*u,RZ+3.0),50,roll=4*u);f.E(ex=1.25)
@Sh(T_(8,5)-.12)
def k8b(f,t,u):
    f.set("facade");F_=ST.FH;y=F_*7.3-7.2*t-.6*t*t;f.light((0,y+3,8),"#a9c4ec",3.4,16,wrap=.2);f.light((.8,y+.8,4.2),"#dfe9ff",7.,7,wrap=.4);jfall(f,y,.30*np.sin(t*4),1.4,t*1.6,1.35)
    for i in range(1,9):f.prop(f"fl{i}",lambda i=i:ST.facade_lit(f.ep.tx,i),mT((0,F_*(i-1),0)),sh=False)
    f.view((.5,y+.9,8.2),(0,y-.1,0),40,roll=-5);f.E(rain=.55)
@Sh(T_(8,7)-.12)
def k8c(f,t,u):
    f.set("roof");Lr12(f);f.light((0,1.5,2.6),"#cfe0ff",1.7,4.,wrap=.3);w=ease((t-.55)/.25);b=ease((t-1.35)/.2);d=np.array([0,.2,4.]);c=f.act("cop",-.42,0,.8,10,mood="think",face=dict(mouth="o" if t<.5 else "flat",br=.6,lid=1.),look=d*(1-w)+np.array([.55,1.42,1.05])*w);f.act("lida",.42,0,.8,-10,mood="think",face=dict(mouth="flat",br=.4,lid=1.),look=d*(1-w)+np.array([-.55,1.55,1.05])*w,o=dict(robe=1),mute=True);f.view((0,1.38,3.05-.2*u),(0,1.30,.8),42,roll=0,hand=.5)
@Sh(T_(8,12)-.12)
def k8d(f,t,u):
    f.set("lift",num="9");cabin_(f);g=.98-.98*ease((t-1.05)/.5);doors(f,max(0,g));f.light((0,2.05,-.9),"#ffc77a",3.4,6.5,size=.35,wrap=.25);f.light((0,3.0,2.4),"#9fb8de",2.6,8,cone=75,sh=True,size=.5);f.E(ex=1.25);z=lambda d:max(-.55,3.1+d-4.3*t);D=DIM
    f.act("cop",-.24,0,z(0),180,P=walk(D["cop"],f.T,3.4,1.) if z(0)>-.5 else dict(stand(f.T)),mood="angry",look=(0,1.3,-2.) if z(0)>-.5 else None,**({} if z(0)>-.5 else dict()));f.act("lida",.30,0,max(-.75,3.8-4.3*t),180,P=walk(D["lida"],f.T,3.4,1.,1.5) if 3.8-4.3*t>-.7 else dict(stand(f.T)),mood="angry",look=None,o=dict(robe=1));f.view((.2,1.35,4.6-.4*u),(0,1.12,0),43,roll=-3,hand=2)
LV=T_(9,4)-T_(9,0)+.10
@Sh(T_(9,0)-.10)
def k9(f,t,u):
    f.set("machroom");Lmach(f);w=ease((t-LV+.05)/.12);a=40+100*w;lever12(f,a);e=T(.42,1.42,-.19)@Rx(a)@np.array([0,.21,0,1.]);l=(1.7,1.55,2.1) if .55<t<LV-.45 or t>LV+.35 else e[:3];p=f.act("papa",.14,0,.36,112,mood="kind",look=l,face=dict(sweat=False,mouth="smile" if t<LV+.2 else "grin",br=-.1),tr=e[:3]+np.array([.0,.03,.09]),sr="w",wr=ease(t/.4),hr="fist",fr_=(0,.2,1,0,1,0));f.light((1.3,1.7,1.7),"#ffe2b8",1.9,3.6,wrap=.3);f.view((2.05-.1*u,1.62,1.75-.15*u),(.22,1.42,.22),41,roll=2,hand=1+3*np.exp(-((t-LV-.05)/.07)**2))
    if 0<t-LV-.02<.4:q=1-(t-LV-.02)/.4;f.glow+=[("spot",(.42,1.30,-.10),.5*q+.1,"#9fd0ff",2.2*q),("spot",(.42,1.30,-.10),.12,"#ffffff",5*q)]
J2=T_(9,6)-.05
@Sh(T_(9,5)-.12)
def k9b(f,t,u):
    f.set("shaft",a="5",b="4");q=f.T-J2;y=-1.22+(.9*-q if q<0 else -.17*np.sin(13*q)*np.exp(-3.4*q));j=np.exp(-2.6*q) if q>=0 else 0;M=mT((0,y,0));cabin_(f,M);f.prop("cabframe",ST.cabframe,M);l=(0,y+2.4,-.2)
    f.act("cop",.28,y,-.72,8+10*j,mood="panic" if q>0 else "angry",look=(.1,y+1.2,3.) if q<0 else l,cp=18*j,cr=10*j*np.sin(13*q),hy=.10*j,al=(5,9+55*j,16+40*j),ar=(5,9+55*j,16+40*j));f.act("lida",-.28,y,-.66,-8,mood="panic" if q>0 else "angry",look=(-.1,y+1.,3.) if q<0 else l,cp=16*j,cr=-10*j*np.sin(13*q),hy=.10*j,al=(5,9+55*j,16+40*j),ar=(5,9+55*j,16+40*j),o=dict(robe=1),mute=True)
    k=1.-.6*j*(np.sin(t*70)>0);f.light((0,2.02+y,-.75),"#ffc77a",4.2*k,5.2,size=.35,wrap=.25);f.light((-1.6,2.4,4.6),"#a9c4ec",3.4,11,wrap=.3);f.light((0,1.5+y,1.5),"#ffdcae",1.5*k,3.2,wrap=.3);f.light((2.4,-3.6,4.2),"#7f9fd6",1.7,11,wrap=.3);f.E(ex=1.2);f.view((.10,-.40,6.9-.4*u),(0,-.40,-.6),42,roll=1+2.4*j*np.sin(19*q),hand=1+7*j)
def mshirt(f,x,z,yaw,mood,look,**k):return f.act("masha",x,0,z,yaw,mood=mood,look=look,o=SHI,**k)
@Sh(T_(10,0)-.18)
def k10(f,t,u):
    f.set("roof");Lr12(f);f.light((-.3,1.3,3.4),"#cfe0ff",1.7,3.4,wrap=.3);w=ease((t-T_(10,2)+T_(10,0)-.0)/.3);m=mshirt(f,0,1.8,-8,"happy",(.05,1.2,4.),face=dict(sweat=False,mouth="grin",lid=.8),nr=6*w,tl=(.33,.92,.14),wl=w,hl="point",fl_=(-.3,1,0,0,0,1));b=(m["head"]@np.array([.27,.29,.045,1.]))[:3];f.prop("sd",ST.sdcard,T(b[0],b[1]+.05,b[2]+.01)@Rz(-18)@S(.62));f.glow.append(("spot",b+np.array([0,.06,.05]),.15,"#ffe9a8",.30*w));f.cam("masha",az=0,el=2,dist=1.5,fov=41,push=.10,off=(.09,-.04),roll=-2)
def Lpol(f,k=1.):
    """мигалки снизу: красный и синий"""
    b=np.sin(f.T*2*np.pi*2.2);f.light((-1.2,.3,6.),"#2f6bff",7*k*max(0,b),8,wrap=.4);f.light((1.4,.3,6.),"#ff3a2a",5*k*max(0,-b),8,wrap=.4)
@Sh(T_(11,0)-.12)
def k11(f,t,u):yardtop(f,.46+.26*ease(t/2.4),f.T);f.light((0,3,6),"#a9c4ec",3,30);f.light((-.85,-21,RZ+6.3),"#ffe2b0",30,12,d=(.1,-1,.1),cone=50);f.view((.3,.9,RZ-.1),(0,-25,RZ+6.8-1.0*u),46,roll=-3);f.E(ex=1.2)
@Sh(T_(11,3)-.12)
def k11b(f,t,u):f.set("roof");Lr12(f);f.light((-.3,1.3,3.4),"#cfe0ff",1.6,3.4,wrap=.3);Lpol(f,.25);mshirt(f,0,1.8,-6,"calm",(-.3,1.0,4.),face=dict(lid=0,sweat=False,mouth="flat",br=.3),nr=-7,np=3,tl=(.25,1.10,.06),wl=1,hl="open",fl_=(-.3,1,0,-1,0,0));f.act("vasya",-.66,0,1.35,18,mood="think",look=(0,1.15,1.9));f.cam((-.10,1.12,1.8),az=2,el=2,dist=1.85,fov=42,push=.10,off=(0,-.02),roll=2)
@Sh(T_(12,0)-.10)
def k12(f,t,u):f.set("roof");Lr12(f,.9);f.light((-.3,1.3,3.4),"#cfe0ff",1.3,3.4,wrap=.3);Lpol(f,.9);mshirt(f,0,1.8,-2,"happy",(0,.9,5.),face=dict(sweat=False,mouth="smile"));f.act("vasya",-.66,0,1.35,10,mood="relief",look=(0,1.15,1.9) if t<.8 else (0,.6,5.));f.cam("masha",az=2,el=2,dist=1.5,fov=41,push=.12,off=(-.04,-.05),roll=-2)
@Sh(T_(12,1)-.12)
def k12b(f,t,u):yardtop(f,.72+.28*ease(t/1.6),f.T);f.light((0,3,6),"#a9c4ec",3,30);f.light((-.85,-21,RZ+6.3),"#ffe2b0",30,12,d=(.1,-1,.1),cone=50);f.view((-.2,-6.-3*u,RZ+3.),(0,-25,RZ+9.5),50,roll=3);f.E(ex=1.25)
@Sh(T_(13,0)-.15)
def k13(f,t,u):
    f.set("roof");Lr12(f);Lpol(f,.6);f.light((0,1.4,4.2),"#ffe2b8",1.4,4,wrap=.3);p=f.act("papa",0,0,1.1,0,mood="happy",look=(0,1.0,3.),face=dict(sweat=False,mouth="smile",lid=.3),tl=(.42,1.05,.30),wl=1,tr=(-.42,.95,.34),wr=1,hl="open",hr="open",fl_=(-.6,-.5,.6,0,0,1),fr_=(.6,-.5,.6,0,0,1));f.act("vasya",.40,0,1.42,-24,mood="relief",look=(0,1.4,2.6),nr=9);mshirt(f,-.42,1.50,22,"happy",(0,1.2,2.8),nr=-9,face=dict(sweat=False,mouth="smile",lid=.2));f.cam((0,1.22,1.3),az=0,el=2,dist=2.5,fov=42,push=.08)
SPK=np.array([1.70,1.62,-.38])
def spkled(f,k):f.prop("mled",lambda:ball(.018,.018,.010,8,5,"#ff4030",em=3.),T(1.83,1.80,-.385)) if k>.1 else None;f.glow.append(("spot",(1.83,1.80,-.36),.10,"#ff4030",1.1*k))
@Sh(T_(13,1)-.12)
def k13b(f,t,u):
    f.set("machroom");o=T_(13,5)-T_(13,1)+.10;k=(1. if t>o else 0.)*(.75+.25*np.sin(t*9));Lmach(f,.30);lever12(f,140);spkled(f,k);f.light(SPK+np.array([.1,.2,.5]),"#ff5a48",.5*k,1.6);w=ease(t/f.d);f.view(np.array([-.6,1.5,3.6])*(1-w)+np.array([1.62,1.62,.62])*w,np.array([.4,1.4,-.4])*(1-w)+SPK*w,44,roll=-3+3*w)
@Sh(T_(14,0)-.20)
def k14(f,t,u):
    f.set("cabset",lamp=0.);f.light((.5,1.1,.1),"#ff6a3a",.95+.4*(np.sin(t*13)>0),3.2,wrap=.3);f.light((0,1.6,1.),"#8fb0e8",.8,3,wrap=.3);f.E(ex=1.25,faceglow=.75);f.act("cop",.02,0,-.75,20,mood="panic",look=(.55,1.3,.3),face=dict(sweat=True),tr=(-.05,1.30,.42) if 0 else (.30,1.22,.44),wr=1,hr="fist",cp=8);f.act("lida",-.50,0,-1.12,14,mood="panic",look=(.4,1.4,.2),o=dict(robe=1),mute=True);f.cam("cop",az=-6,el=0,dist=1.75,fov=42,push=.14,off=(-.06,-.08),roll=4*np.sin(t*3),hand=2)
@Sh(T_(15,0)-.55)
def k15(f,t,u):
    f.set("booth");w=ease((t-.15)/.25);f.prop("mic",ST.mic,T(-.24,.79,.10)@Ry(24)@S(1.05));f.prop("tea",ST.tea,T(.16,.79,.06)@S(1.25));steam(f,.16,.95,.06,1.,1.1);f.glow.append(("spot",(-.19,.86,.17),.055,"#ff3a2a",.9*w));Lbooth(f,.95);D=DIM["grisha"];f.act("grisha",.36,-.12,.86,196,mute=True,mood="cold",o=dict(cuffL=2),hide=("head","neck","tor","pel","skirt","th","sh","ft","br","xH","xT","uaR","faR","haR"),tl=np.array([-.17,.90+.07*(1-w),.20]),sl="w",wl=1,hl="point",fl_=(-.25,-.8,.6,-.5,.3,.8),pl=(.7,.5,-.3),br=0);f.view((-.66+.05*u,1.30,1.02-.12*u),(.06,.95,.18),42,roll=-3,near=.03)
@Sh(T_(15,1)-.12)
def k15b(f,t,u):
    f.set("machroom");Lmach(f,.75);lever12(f,140);spkled(f,.8+.2*np.sin(t*11));l=SPK;p=f.act("papa",.55,0,.95,132,mood="panic",look=l,face=dict(mouth="flat"));f.act("vasya",1.05,0,1.05,164,mood="panic",look=l) if 0 else f.act("vasya",.98,0,1.35,150,mood="panic",look=l,face=dict(mouth="rest"));mshirt(f,1.42,.62,172,"panic",l,face=dict(mouth="rest"));f.light((2.3,1.6,-.1),"#ffd9b0",1.7,3.4,wrap=.3);f.view((2.42,1.52,-.30),(1.02,1.18,.98),50,roll=2) if u<2 else None
@Sh(T_(16,0)-.15)
def k16(f,t,u):
    f.set("machroom");Lmach(f);lever12(f,140);spkled(f,.7+.3*np.sin(t*5));l=(1.7,1.6,-.4) if t<.9 else (0,1.2,4.6);v=f.act("vasya",.38,0,1.0,4,mood="think",look=l);mshirt(f,-.28,1.15,6,"brave",v["face"] if t<1.5 else (0,1.1,4.4));f.act("papa",-.80,0,.55,14,mood="fear",look=l);f.light((0,1.5,3.4),"#a9c4ec",1.5,5,wrap=.3);f.view((.10,1.38,4.0-.3*u),(.05,1.05,.8),43,roll=-1.5)
ep.cards=(T_(16,0),T_(16,3),"К полиции","Ждать шефа")
def sound():
    from aud import Mix,spk;import aud as Q
    a=Mix(ep);n=times(ep);t=T_;e=ep.dur
    a.bed([(0,.6),(n["k1b"],.7),(n["k2"],.75),(n["k3"],.9),(n["k3b"],.7),(n["k4"],.95),(n["k6"],.35),(n["k7"],.05),(n["k8"],.15),(n["k8c"]-.05,.15),(n["k8c"],.0),(n["k8d"],.5),(n["k9"]-.05,.4),(n["k9"],.04),(n["k9b"],.3),(n["k10"],.03),(n["k11"],.25),(n["k12"],.15),(n["k13"],.04),(n["k13b"],.7),(n["k14"],.8),(n["k15"]-.05,.7),(n["k15"],.10),(n["k15b"],.9),(n["k16"],.8),(e-.3,1.),(e,0)],g=-11.5,
     tense=[(0,.4),(n["k2"],.5),(n["k3"],.7),(n["k4"],1.),(n["k6"],.3),(n["k7"],0),(n["k8d"],.3),(n["k9"],0),(n["k10"],0),(n["k11"],.1),(n["k13"],0),(n["k13b"],.7),(n["k14"],.6),(n["k15"],.2),(n["k15b"],1.),(n["k16"],.5),(e,.8)])
    pv=np.concatenate([Q.rdv("07-04")]) if hasattr(Q,"rdv") else rdwav(V+"07-04.mp3").astype(float);loop=lambda k:spk(np.concatenate([np.r_[pv,np.zeros(int(.35*48000))]]*k),380,2900,2.2)
    a.cue(t(1,2)-.05,Q.click(),-9,"плей");a.cue(t(1,2)+.05,Q.fade(loop(1)[:int(1.5*48000)],.01,.2),-20,"папин голос",du=4);a.cue(n["k1b"]+.03,Q.creak(.7),-11,"ковш");a.cue(n["k1b"]+1.25,Q.knock(),-12,"упал");a.cue(n["k1b"]+1.73,Q.clang(96,1.),-5,"ковш хлопнул")
    x=loop(3);d=n["k3"]-n["k2"]+.2;x=x[:int(d*48000)];u=np.arange(len(x))/48000;x=Q.room(Q.fade(x,.02,.6),1.6,.55)[:len(x)] if True else x;x=np.asarray(x);x=x*(np.linspace(1,.18,len(x))[:,None] if x.ndim==2 else np.linspace(1,.18,len(x)));a.cue(n["k2"],x,-12,"голос летит вниз",du=3)
    for k,q in enumerate(np.cumsum(np.linspace(.42,.20,9))):
        if n["k2"]+q<n["k3"]:a.cue(n["k2"]+q,Q.knock(),-13-.7*k,"стукает о трубу",.3*(-1)**k)
    a.cue(n["k2"],Q.nz(n["k2b"]-n["k2"],200,1400)*.6,-24,"свист трубы");a.steps(np.arange(n["k2b"]+.05,n["k3"],.215),-12,"run");[a.cue(n["k2b"]+(n["k3"]-n["k2b"])/6.9*k,Q.tick(False),-16,"свет на этаже") for k in range(1,7)]
    a.steps(np.arange(n["k3"]+.05,n["k3b"],.25),-10,"run");a.steps(np.arange(n["k3"]+.17,n["k3b"],.27),-14,"run");a.cue(n["k3b"]+.02,Q.clang(120,.8),-10,"дверь");a.rain(n["k3b"],n["k8d"],-9,False,.04,.08);a.thunder(t(3,2)-.02,-8);a.thunder(t(3,6)-.05,-9);a.steps(np.arange(n["k3b"]+.1,n["k3b"]+1.4,.27),-14,"run")
    a.cue(n["k4"]+.16,Q.clang(74,1.4),-4,"дверь настежь");a.hit(n["k4"]+.17,-5);a.steps([n["k4"]+.6,n["k4"]+.9,n["k4"]+1.2],-9);b=t(4,2)-t(4,0)+.05;a.steps(n["k4"]+b+np.array([.15,.42,.70]),-11,"slip");a.hit(n["k4"]+b+.1,-10);a.thunder(t(4,1)+.05,-10);a.sting(n["k5"]+.05,-9,1.5);a.thunder(t(5,0)+.12,-10)
    a.cue(t(6,1)-.05,Q.rustle(.5),-12,"снимает");a.steps(n["k6b"]+np.array([.1,.55,1.0,1.45]),-13);rl=n["k7"]+t(7,0,end=True)-t(7,0)+.45;a.cue(rl,Q.whooshx(.7) if hasattr(Q,"whooshx") else Q.rustle(.4),-14,"отпустила");a.whoosh(rl,.8,-11);a.cue(n["k8"],Q.fade(Q.nz(n["k8c"]-n["k8"],250,1700)*(.6+.4*np.sin(Q.tau*2.6*Q.U(n["k8c"]-n["k8"]))),.05,.05),-19,"летит");a.cue(n["k8"]+.1,Q.pad((196,247,294,370),n["k8c"]-n["k8"]-.2),-24,"медленно")
    [a.cue(n["k8b"]+.12+.24*k,Q.tick(True),-18,"этаж") for k in range(6)];a.cue(n["k8c"]+.62,Q.boing(.5,190),-19,"переглянулись");a.cue(n["k8c"]+1.38,Q.tick(True),-17);a.cue(n["k8c"]+1.62,Q.tick(True),-17);a.steps(np.arange(n["k8d"]+.02,n["k8d"]+.95,.16),-9,"run");a.steps(np.arange(n["k8d"]+.10,n["k8d"]+1.05,.17),-10,"slip");a.cue(n["k8d"]+1.05,Q.metal(.7,96),-13,"двери");a.bell(n["k8d"]+1.5,-17)
    a.cue(n["k9"]+.05,Q.pad((262,330,392),1.7),-25,"папа");L=n["k9"]+LV;a.cue(L,Q.switch(),-4,"щёлк");a.cue(L+.02,Q.nz(.35,2500,9000)*np.exp(-9*Q.U(.35)),-15,"искры");a.cue(J2,Q.clang(74,1.4),-7,"встал");a.cue(J2+.02,Q.skid(.6),-13);a.hit(J2,-9);a.cue(J2+.45,Q.creak(1.),-18);a.cue(n["k10"]+.35,Q.twinkle(),-13,"карта в банте")
    def siren(d,g0,g1,f0=1.):u=Q.U(d);f=(620+330*(.5+.5*np.sin(Q.tau*.42*u-1.2)))*f0;x=np.sin(Q.tau*np.cumsum(f)/48000)+.35*np.sin(2*Q.tau*np.cumsum(f)/48000);return Q.lpf(Q.fade(x,.3,.3)*Q.db(np.linspace(g0,g1,len(u))),2300)
    d=n["k13b"]-n["k11"];a.cue(n["k11"],siren(d,-17,0),-17,"сирена приближается",du=3);a.rain(n["k10"],n["k13b"],-12,False,.05,.06);a.cue(n["k11b"],Q.gasp(.4),-26);a.cue(n["k12"]+.05,Q.chord(((392,.5),(494,.45),(587,.4)),1.6),-21,"настоящая");a.cue(n["k13"]+.1,Q.pad((262,330,392,494),1.5),-22,"всё?")
    a.hit(n["k13b"]+.02,-6);a.cue(t(13,5)+.10,Q.click(),-6,"динамик ожил");a.cue(t(13,5)+.12,spk(Q.nz(n["k14"]-t(13,5)-.1,300,3000)),-25,"шипит");a.cue(n["k14"]+.02,Q.tick(False),-16);[a.cue(q,Q.knock(),-10,"бьёт в дверь") for q in (t(14,2)+.05,t(14,2)+.35,t(14,3)+.2)];a.click(n["k15"]+.38,-9);a.cue(n["k15"]+.1,Q.tink(3150,.3),-20,"ложка");a.sting(t(15,2)-.02,-6,2.6);a.heart(n["k15b"],e-.3,.72,-12,4);a.rise(e-1.7,1.6,-15,60,420)
    a.master("/home/claude/svid/a12.wav")
if __name__=="__main__":cli(ep,12,sound)
