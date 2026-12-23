from common import *
ep=mk(11,"Пять теней",gaps={1:.45,2:.60,3:.75,4:.55,5:.60,6:.65,7:.55,8:.60,9:.55,10:.85,11:.60,12:.75},sgap={(1,0):.35,(2,0):.3,(2,1):.35,(2,2):.3,(2,3):.3,(3,0):.35,(3,1):.35,(3,2):.35,(3,3):.3,(8,0):.3,(8,1):.3,(9,0):.4,(9,1):.35,(11,0):.35,(11,1):.35,(12,0):.4},tail=2.4)
if __name__=="__main__" and len(sys.argv)>1 and sys.argv[1]=="t":cli(ep,11,None);sys.exit()
from ep11lib import *
T_=ep.T;Sh=ep.shot
@Sh(0)
def h1(f,t,u):
    f.set("stairs");z=5.2-.36*t;D=DIM["vasya"];w=lambda k,ph:walk(DIM[k],f.T,.42,0,ph)
    f.act("vasya",-.30,climb(z),z,178,P=w("vasya",0),mood="think",look=(-.5,-.6,2.),np=6);f.act("masha",.34,climb(z+.25),z+.25,184,P=w("masha",1.4),mood="fear",look=(-.2,1.0,z-1.5));o=f.act("orlova",.05,climb(z+1.15),z+1.15,180,P=dict(w("orlova",.6),pr=-7,cr=3,cp=10,tl=(.10,.93,.27),wl=1,fl_=(-1,-.1,.1,0,0,1)),mood="weak",look=(0,.6,1.));f.light((.3,1.6,3.0),"#c9dcff",2.6,6,wrap=.3);f.light((0,2.95,1.0),"#a9c4ea",2.4,9,cone=72,sh=True,size=.5);f.light((0,1.2,7.6),"#8fb4e8",3.,8);f.E(ex=1.35,fogk=.05);f.view((-.05,1.62-.10*u,1.70),(0,climb(z)+1.12,z),44,roll=-2)
@Sh(T_(1,5)-.10)
def h1b(f,t,u):
    q=int(t*7)%3==0;nb=3 if q else 4;p=f.act("papa",0,0,0,0,P=stand(f.T),mood="calm",mute=True,o=dict(buttons=nb));c=p["chest"][:3,3];f.light((.5,c[1]+.8,1.6),"#ffd9a0",2.6,4,wrap=.2);f.light((-1.,1.2,1.2),"#6f96d8",1.2,4);f.env=dict(ST.NIGHT);f.E(ex=1.1,fogc=hx("#030408"));f.view((-.25+.2*u,c[1]+.42,1.75-.30*u),(.0,c[1]+.26,.1),42,roll=-3)
    f.post.append(lambda im:U2.big(im,"3" if q else "4",800,1040,260,(255,196,60),ease((t-.35)/.2),16));f.post.append(lambda im:U2.big(im,"?",930,1040,200,(255,255,255),ease((t-.35)/.2),14))
@Sh(T_(2,0)-.12)
def h2(f,t,u):f.set("wall8");w=ease(t/.8);f.light((0,2.8,2.5),"#8fb0e8",.5,6);f.view((.35,1.3,2.6-.3*u),(.75,1.22,0),42,roll=2);f.torch(7,20,tgt=np.array([-.6,.9,0])*(1-w)+np.array([.92,1.2,0])*w)
@Sh(T_(2,2)-.10)
def h2b(f,t,u):
    f.set("stairs");o=T_(2,7)-T_(2,2)+.05;w=ease((t-o)/.45);p=dad(f,x=-.40,mood="shut" if t<o else "relief",np=18-20*w,look=None if w<.05 else (0,1.4,2.8),lw=w,face=dict(lid=0 if t<o else .85,sweat=True));f.light((.7,1.7,1.9),"#c9dcff",2.0,5,wrap=.3);Ls(f,(.9,1.7,2.3),.8);f.cam((-.38,.86,-.6),az=6,el=5,dist=3.0-.5*w,fov=41,push=.10,off=(0,-.02))
@Sh(T_(2,8)-.12)
def h2c(f,t,u):
    f.set("stairs");cut=T_(2,10)-T_(2,8)+.25;p=dad(f,x=-.40,mood="weak",tied=t<cut,look=(.2,.6,.6));a=(p["handL"][:3,3]+p["handR"][:3,3])/2;s=.05*np.sin(t*13)*(t<cut);k=a+np.array([.05+s,.055-.05*min(1,t/cut),.05]);f.act("orlova",.16,0,.16,-132,P=dict(stand(f.T,seed=1.),hy=.36,fl=(.06,0,.20),fr=(-.06,0,-.36,50,0),pp=2,cp=6),mood="grit",look=a,tr=k+np.array([.10,.05,.03]),sr="w",wr=1,hr="fist",fr_=(-.2,-.4,1,0,0,1));f.prop("cutter",lambda:join([box(.028,.13,.022,"#d8a53a",0,.07,0),box(.020,.075,.005,"#dfe6ee",0,-.030,0,spec=1.)]),T(*(k+np.array([.03,.03,.01])))@Rz(-62)@Ry(20))
    if t>=cut:
        q=t-cut
        for i in range(3):f.prop("ropep",lambda:tube([(.05*np.cos(v),.012*np.sin(3*v),.03*np.sin(v)) for v in np.linspace(0,2.6,8)],.0125,6,"#a58d5e"),T(a[0]+.06*(i-1)*(1+2*q),max(.03,a[1]-.02*i-2.4*q*q),a[2]+.05+.12*q)@R(140*q*(i+1),90*i,60*q))
    f.light((.3,1.2,1.2),"#dcebff",1.7,3,wrap=.3);Ls(f,(.9,1.7,2.3),.6);f.view((-1.22,.92,.62-.08*u),(-.24,.60,-.26),38,roll=-3)
def btn(p,i):
    """центр i-й пуговицы папиной куртки в мире"""
    D=p["D"];return (p["chest"]@np.array([.022,D["tor"]*(.52-.125*i),D["td"]*.5*1.05,1.]))[:3]
@Sh(T_(2,11)-.10)
def h2d(f,t,u):
    f.set("stairs");p=dad(f,x=-.40,mood="weak",tied=False,look=(.2,1.5,1.6),face=dict(lid=.45 if t<.9 else .8));c=btn(p,1.2);w=ease((t-.45)/.75);g=np.array([-.95,1.35,-1.4])*(1-ease(t/.4))+p["hc"]*ease(t/.4);g=g*(1-w)+c*w;f.view((.22,1.42,1.75-.25*u),(-.32,.86,-.4),42,roll=3,hand=1.6);f.torch(7.5,15,tgt=g,off=(-.18,-.2));f.light((0,2.95,1.0),"#a9c4ea",.7,9,cone=72,size=.5);f.light((0,1.5,5.4),"#8fb4e8",1.4,8);f.E(ex=1.3,fogk=.05)
CN=[T_(3,k) for k in range(4)]
@Sh(T_(3,0)-.18)
def h3(f,t,u):
    f.set("stairs");p=dad(f,x=-.40,mood="weak",tied=False,tl=(.30,.50,.30),tr=(-.30,.50,.30));n=sum(f.T>=q-.12 for q in CN)-1;n=max(0,n);a=btn(p,max(0,n-1) if n else 0);b=btn(p,n);w=ease((f.T-CN[n]+.12)/.20);c=a*(1-w)+b*w;nr=p["chest"][:3,2]/np.linalg.norm(p["chest"][:3,2]);e=c+nr*.78+np.array([.12,.16,0]);f.view(e,c+np.array([.0,-.012,0]),32,roll=-3,hand=.7,near=.02);f.torch(1.5,17,tgt=c,off=(.05,.04));f.light((0,2.0,1.4),"#8fb0e8",.5,5);f.E(ex=1.2);q=c+nr*.02;f.glow.append(("spot",q,.05,"#ffd76a",.5*np.exp(-((f.T-CN[n]-.05)/.16)**2)))
    def P(im):
        for i in range(n+1):
            x,y=project(f.ep.r.VP,btn(p,i))[:2];s=back(min(1,max(0,(f.T-CN[i]+.02)/.2)))
            if s>.02 and -200<y<2100:U2.big(im,str(i+1),x+250,y,int((230 if i==n else 150)*s),(255,196,60) if i==n else (215,220,230),1.,14);cv2.line(im,(int((x+70)*im.shape[1]/1080),int(y*im.shape[1]/1080)),(int((x+165)*im.shape[1]/1080),int(y*im.shape[1]/1080)),(255,196,60) if i==n else (150,156,170),max(1,int(8*im.shape[1]/1080)),cv2.LINE_AA)
    f.post.append(P)
@Sh(T_(3,4)-.10)
def h3b(f,t,u):
    f.set("stairs");v=f.act("vasya",.30,0,.75,2,mood="relief",look=(-.25,.9,1.9),face=dict(mouth="smile" if t>.6 else "o"));f.act("masha",-.28,0,.95,6,mood="happy" if t>.6 else "fear",look=v["face"]);f.light((.2,1.4,2.4),"#dcebff",1.8,4,wrap=.3);Ls(f,(.9,1.7,2.3),.6);f.cam(("vasya","masha"),az=2,el=1,dist=2.1,fov=42,push=.10,off=(0,-.06),roll=-1)
@Sh(T_(4,0)-.20)
def h4(f,t,u):
    f.set("stairs");w=ease((t-.45)/.45);p=dad(f,x=-.40,mood="happy" if w>.6 else "relief",tied=False,look=(0,.9,.4) if w<.7 else (.3,1.0,1.),tl=(.16,.72,.46) if w>.6 else (.17,.52,.42),tr=(-.12,.66,.48) if w>.6 else (-.17,.52,.42),face=dict(sweat=False));z=.95-1.12*w;m=f.act("masha",-.36+.03*w,.10*np.sin(np.pi*w),z,176,P=walk(DIM["masha"],f.T,1.6*(1-w),.8) if w<.95 else dict(stand(f.T),cp=10),mood="happy",look=p["face"],tl=(.22,.92,.30),wl=w,tr=(-.22,.92,.30),wr=w,hl="open",hr="open",face=dict(sweat=False),nr=10*w);f.light((.6,1.5,1.2),"#ffe2b8",1.9,4,wrap=.3);Ls(f,(.9,1.7,2.3),1.);f.view((.95-.1*u,1.15,1.75),(-.32,.82,-.45),42,roll=2)
def palm(f,p,yaw=0.,s=1.7):
    """ладонь Маши с пуговицей: пальцы от зрителя к −X"""
    A=T(*p)@Ry(yaw)@frame((0,0,0),(1,.10,.10),(.05,1,.35));f.prop("hm_o",lambda:hand_mesh("open",.8,"#ecc0a4",1),A@S(s));f.prop("slm",lambda:loft([ring_ell(.075,.070,.02,8),ring_ell(.095,.09,.30,8),ring_ell(.10,.10,.80,8)],"#e3b021").jit(.05,2),A@T(0,.07,0)@S(1.0));q=(A@np.array([0,-.10*s,.045*s,1.]))[:3];f.prop("btn",ST.button,T(*q)@Rx(24)@Ry(12)@S(1.5));f.glow.append(("spot",q+np.array([0,.03,.02]),.16,"#ffd76a",.28+.06*np.sin(f.t*6)));return q
@Sh(T_(5,0)-.15)
def h5(f,t,u):
    f.set("stairs");w=ease(t/.4);p=dad(f,x=-.40,mood="think",tied=False,look=(-.18,.92,.35),face=dict(br=.2,mouth="flat"));palm(f,(-.02,.80+.12*w,.42));f.light((.3,1.5,1.4),"#dcebff",1.7,3.2,wrap=.3);Ls(f,(.9,1.7,2.3),.6);f.view((-.05,1.28,1.75-.2*u),(-.24,1.0,-.2),42,roll=-3)
@Sh(T_(6,0)-.15)
def h6(f,t,u):
    f.set("stairs");w=ease((t-.45)/.9);p=dad(f,x=-.40,mood="think" if w<.4 else "panic",tied=False,look=(-.2,.85,.6) if w<.5 else (.1,1.2,1.6),face=dict(mouth="flat" if w<.4 else "o",lid=1,px=0,py=0));f.light((.1,1.3,.9),"#ffd9b0",1.5*(1-w),3,wrap=.3);f.light((.1,1.3,.9),"#a9d0ff",1.9*w,3,wrap=.3);Ls(f,(.9,1.7,2.3),.5);f.cam("papa",az=4,el=0,dist=1.75-.35*w,fov=38+8*w,off=(0,-.05));f.E(sat=1.05-.75*w,tint=(.94-.04*w,1.0,1.08+.10*w))
@Sh(T_(7,0)-.15)
def h7(f,t,u):f.set("stairs");p=dad(f,x=-.40,mood="fear",tied=False,look=(.45,1.15,1.5) if t<1.8 else (-.1,.95,1.3),tl=(.10,.72,.44),hl="open",fl_=(0,.8,.7,0,1,-.6));f.light((.2,1.4,1.0),"#c9dcff",1.8,3,wrap=.3);Ls(f,(.9,1.7,2.3),.6);f.E(sat=.8);f.cam("papa",az=8,el=0,dist=1.6,fov=40,push=.12,off=(0,-.06),roll=-2)
@Sh(T_(7,6)-.12)
def h7b(f,t,u):
    f.set("landing",num="1");f.light((.9,1.9,1.4),"#ffcf90",1.7,4.5,wrap=.2);f.light((.55,2.1,.55),"#ffcf90",1.5,2.2);f.light((-1.2,2.4,2.4),"#8fb0e8",.9,6);f.glow.append(("spot",(.62,1.6,.3),1.1,"#ffc27a",.30));f.act("grisha",.44,0,.95,-62,o=dict(black=1,id="sil"),mute=True,P=stand(f.T),look=None,tr=(-.10,1.05,.40),wr=1,hr="open");p=f.act("papa",-.55,0,1.0,64,mood="calm",look=(.5,1.5,.9),tr=(-.05,1.10,.46),wr=1,hr="fist",mute=True,face=dict(sweat=False,mouth="rest"));h=p["handR"][:3,3];f.prop("keys",ST.keyring,T(h[0]+.05,h[1]-.03,h[2]+.02)@Rz(6*np.sin(t*9))@S(2.0));f.E(ex=1.05,vg=1.05,tint=(1.05,1.,.93),sat=.8);f.view((.0,1.32,3.75-.3*u),(.0,1.20,.9),42,roll=2)
    f.post.append(lambda im:U2.label(im,"КТО ОН?",540,330,62,(255,240,210),(40,24,14),ease((t-.5)/.2)))
@Sh(T_(8,0)-.12)
def h8(f,t,u):
    o=T_(8,1)-T_(8,0)+.12;d=f.set("wall8");on=t>o+.12;f.prop("sensor0",lambda:ST.sensor(False),mT(d["sensor"]));p=np.array(d["sensor"]);b=p+np.array([0,.115,.085]);f.glow.append(("spot",b,.16 if on else .06,"#ff4a2a",(1.6 if on else .3)));f.light((0,2.6,2.2),"#8fb0e8",.7,5);f.light(p+np.array([0,-.2,.6]),"#fff0d0",(1.0 if on else 0),4);f.view((-.10+.05*u,1.92,1.35-.15*u),p+np.array([0,.02,0]),36,roll=-3)
SHX=dict(masha=-1.02,papa=-.42,vasya=.22,orlova=.84)
def four(f,fifth=None,arm=0.,s=1.12):
    H={};H["masha"]=shadow(f,"masha",SHX["masha"],s);H["papa"]=shadow(f,"papa",SHX["papa"],s);H["vasya"]=shadow(f,"vasya",SHX["vasya"],s);H["orlova"]=shadow(f,"orlova",SHX["orlova"],s,pr=-5)
    if fifth is not None:H["cop"]=shadow(f,"cop",fifth,s*1.12,tr=(-.42,1.30+.55*arm,.10),wr=arm,hr="open",fr_=(-.2,1,0,0,0,1),prr=(-1,.2,0),pw=0)
    return H
def grp(f,look,mood="fear",blink=0.):
    """вчетвером спиной к лестнице"""
    fc=dict(lid=.35) if blink else {};p=f.act("papa",-.42,0,1.15,4,mood=mood,look=look,face=fc);v=f.act("vasya",.14,0,1.55,2,mood=mood,look=look,face=fc);m=f.act("masha",-.42,0,1.95,8,mood=mood,look=look,face=fc);o=f.act("orlova",.62,0,1.15,-8,mood="weak",look=look,face=fc,P=dict(stand(f.T,seed=1.),pr=-5,tl=(.10,.93,.27),wl=1,fl_=(-1,-.1,.1,0,0,1)));return p,v,m,o
@Sh(T_(8,2)-.10)
def h8b(f,t,u):
    o=T_(8,3)-T_(8,2)-.15;f.set("wall8",lit=int(t>=o));k=0. if t<o else (1. if t>o+.22 or int(t*40)%2 else .15);grp(f,(.0,1.7,4.5) if t<o+.3 else (.2,1.4,4.8),"fear",1. if o<t<o+.6 else 0.)
    if k>0:Lflash(f,.62*k)
    else:f.light((0,2.4,3.4),"#8fb0e8",1.2,6);f.E(ex=1.2)
    f.view((.05,1.40,5.0-.25*u),(.05,1.18,1.3),42,roll=1);q=max(0,1-abs(t-o-.06)/.12);f.post.append(lambda im:im.__setitem__(slice(None),np.clip(im+150*q,0,255).astype(np.uint8)) if q>0 else None)
@Sh(T_(8,4)-.12)
def h8c(f,t,u):f.set("wall8",lit=1);four(f);Lflash(f,.8);f.view((-.16+.10*u,1.45,5.1),(-.10+.06*u,1.42,0),49,roll=-1.5)
@Sh(T_(9,0)-.15)
def h9(f,t,u):f.set("wall8");f.act("masha",-.05,0,1.35,172,mood="panic",look=(.55,1.5,.1),face=dict(mouth="rest"));f.act("vasya",-.62,0,1.75,170,mood="fear",look=(-.1,1.1,1.2));f.light((.5,1.6,.25),"#fff0d8",2.0,3.4,wrap=.3);f.light((0,2.9,2.4),"#ffe9c0",2.4,7,cone=80,sh=True);f.E(ex=1.1);f.view((.30,1.16,-.10+.1*u),(-.10,1.05,1.35),42,roll=-3)
def seegrp(f,k=1.):
    """двое со спины на переднем плане"""
    f.act("masha",-.62,0,2.55,176,mood="fear",look=(.3,1.6,0));f.act("vasya",.78,0,2.75,186,mood="fear",look=(.2,1.6,0))
@Sh(T_(9,1)-.10)
def h9b(f,t,u):
    f.set("wall8",lit=1);H=four(f);Lflash(f,.8);f.view((-.12,1.50,5.1-.1*u),(-.09,1.50,0),49,roll=1);y=np.array([0,.46,0]);st=.34;nums(f,[(H[k]+y*(.95 if k!="papa" else 1.05),str(i+1),(255,255,255),.12+st*i) for i,k in enumerate(("masha","papa","vasya","orlova"))],size=170)
F5=1.60
@Sh(T_(9,3)-.12)
def h9c(f,t,u):
    f.set("wall8",lit=1);w=ease((t-.35)/.55);H=four(f,F5);Lflash(f,.8);f.view((-.12+.85*w,1.50,5.0-.2*w),(-.09+.88*w,1.52,0),49,roll=1-3*w);y=np.array([0,.46,0]);L=[(H[k]+y*(.95 if k!="papa" else 1.05),str(i+1),(255,255,255),-1.) for i,k in enumerate(("masha","papa","vasya","orlova"))]+[(H["cop"]+np.array([0,.66,0]),"5",(255,52,40),T_(9,5)-T_(9,3)+.12)];nums(f,L,size=170);redglow(f,(F5,1.45,0),430,.62*ease((t-T_(9,5)+T_(9,3))/.35))
@Sh(T_(10,0)-.12)
def h10(f,t,u):
    f.set("wall8",lit=1);a=ease((t-(T_(10,1)-T_(10,0)))/1.1);H=four(f,F5,a);Lflash(f,.62);redglow(f,(F5,1.45,0),520,.60);f.view((F5-.35+.1*u,1.35,3.9-.7*ease(u)),(F5-.10,1.62,0),42,roll=-4)
@Sh(T_(11,0)-.12)
def h11(f,t,u):
    f.set("stairs");z=5.3;c=f.act("cop",.05,step(z),z,180,mood="cold",look=(0,1.4,1.),tr=(-.20,1.34,.42),wr=1,hr="fist",hl="open");h=c["handR"][:3,3];f.light((0,-1.0,8.4),"#7fa8e6",7.,9);f.light((0,1.2,6.6),"#8fb4e8",3.,6);f.light((.4,1.4,2.4),"#8fb0e8",.9,6,wrap=.2);f.glow+=[("spot",h+np.array([0,.03,-.10]),.42,"#dcebff",1.4),("spot",h+np.array([0,.03,-.10]),.10,"#ffffff",4.),("beam",h+np.array([0,.03,-.10]),(-.3,1.4,1.2),.05,.55,"#cfe0ff",.30)];f.E(ex=1.25,fogk=.06);f.view((.10,1.72,1.35+.15*u),(.03,-.30,5.0),46,roll=3)
@Sh(T_(11,4)-.12)
def h11b(f,t,u):
    f.set("stairs",num="9");Ls(f,(0,2.2,.6),1.2,.5);f.light((0,3.2,-3.2),"#cfe0ff",3.4*ease(t/.8)+.4,5);v=f.act("vasya",.52,0,1.30,176,mood="fear",look=(0,3.,-3.));f.act("masha",-.46,0,1.25,184,mood="fear",look=(0,3.,-3.));f.view((.05,.95,3.6-.3*u),(0,1.62+.35*ease(u),-1.6),46,roll=-2)
@Sh(T_(11,7)-.12)
def h11c(f,t,u):
    f.set("stairs");Ls(f,(.6,1.9,2.6),.8);f.ep.r.screen(2,U2.files(0,"03:52",t));w=ease((t-.25)/.6);handphone(f,2,(.02,.72+.62*w,1.6),yaw=-5*w,pitch=-30*(1-w)-4,roll=6-4*w);v=f.act("vasya",.0,0,.55,0,mood="think",look=(.02,.9+.5*w,1.6),al=(4,9,14),ar=(4,9,14));f.light((0,1.5,2.2),"#a9c8ff",.9,2.4,wrap=.3);f.view((.04,1.42,3.0-.25*u),(.02,1.30,1.4),42,roll=1);f.E(bl=.4)
@Sh(T_(12,0)-.15)
def h12(f,t,u):
    f.set("stairs",num="9");l=(0,1.7,-2.) if t<1.1 else (.1,1.1,3.6);v=f.act("vasya",.30,0,1.0,6,mood="think",look=(-.4,2.2,.2) if t<1.1 else (.05,1.12,1.6),tr=(-.12,1.02,.42),wr=1,hr="fist");f.ep.r.screen(2,U2.files(0,"03:52",t));f.phone(v,"R",yaw=8,pitch=-18,layer=2,off=(0,.03,.07),scale=1.2);f.act("masha",-.34,0,1.15,6,mood="fear",look=v["face"] if t<1.2 else (0,1.1,4.));f.act("papa",-.62,0,.35,10,mood="fear",look=(.1,.6,3.8));f.act("orlova",.78,0,.40,-14,mood="weak",look=(.1,.6,3.8),P=dict(stand(f.T,seed=1.),pr=-5,tl=(.10,.93,.27),wl=1,fl_=(-1,-.1,.1,0,0,1)));Ls(f,(.1,1.8,2.9),2.2);f.view((.0,1.42,4.3-.3*u),(.02,1.12,.7),43,roll=-1.5)
ep.cards=(T_(12,0),T_(12,1),"Бежать на крышу","Включить голос")
def sound():
    from aud import Mix;import aud as Q
    a=Mix(ep);n=times(ep);t=T_;e=ep.dur
    a.bed([(0,.55),(n["h1b"]-.05,.5),(n["h1b"],.35),(n["h2"],.6),(n["h2b"],.35),(n["h2c"],.4),(n["h2d"],.55),(n["h3"],.75),(t(3,4)-.1,.75),(t(3,4),.10),(n["h4"],.02),(n["h5"],.25),(n["h6"],.8),(n["h7"],.45),(n["h7b"],.6),(n["h8"]-.05,.5),(n["h8"],.2),(n["h8b"],.35),(n["h9"],.15),(n["h9b"],.35),(n["h9c"],.9),(n["h10"],1.),(n["h11"],.9),(n["h11c"],.5),(n["h12"],.8),(e-.3,1.),(e,0)],g=-11.5,
     tense=[(0,.2),(n["h1b"],.5),(n["h2"],.3),(n["h2b"],.1),(n["h2d"],.4),(n["h3"],.7),(t(3,3),1.),(t(3,4),0),(n["h5"],.2),(n["h6"],.9),(n["h7"],.3),(n["h7b"],.6),(n["h8"],.2),(n["h9"],.3),(n["h9c"],1.),(n["h10"],1.),(n["h11"],.7),(n["h12"],.5),(e,.8)])
    a.steps(np.arange(.1,n["h1b"],.36),-15);a.steps(np.arange(.28,n["h1b"],.40),-20);a.whoosh(n["h1b"]-.2,.3,-18);[a.cue(n["h1b"]+.35+k*.43,Q.tick(k%2==0),-17,"сколько?") for k in range(4)];a.click(n["h2"]+.02,-14);a.hit(n["h2"]+.8,-15);a.heart(n["h2b"],t(2,7)-.1,.95,-14);a.cue(t(2,7)-.02,Q.gasp(.5),-19,"вдох")
    [a.cue(n["h2c"]+.1+k*.24,Q.scratch(.18),-17,"режет") for k in range(int((T_(2,10)-T_(2,8)+.15)/.24))];a.cue(t(2,10)+.12,Q.rustle(.4),-14,"верёвка упала");a.click(n["h2d"]+.1,-13);a.whoosh(n["h2d"]+.45,.5,-22)
    for k,q in enumerate(CN):a.cue(q-.05,Q.ding(880+110*k,.6) if hasattr(Q,"ding") else Q.tink(2000+200*k),-13,"пуговица");a.hit(q-.03,-15+k)
    a.rise(CN[2]+.4,CN[3]-CN[2]-.5,-17,90,700);a.cue(t(3,4)-.02,Q.chord(((392,.6),(494,.5),(587,.45)),1.4),-18,"выдох");a.cue(n["h4"]+.35,Q.rustle(.4),-13,"обняла");a.steps([n["h4"]+.08,n["h4"]+.28],-14);a.cue(n["h4"]+.3,Q.pad((262,330,392),1.7),-24,"тепло");a.cue(n["h5"]+.1,Q.tink(2600,.5),-15);a.rise(n["h6"]+.1,1.0,-14,60,320);a.sting(n["h6"]+.85,-9,2.);a.heart(n["h7"],n["h7b"],.8,-14)
    a.whoosh(n["h7b"]-.22,.3,-16);[a.cue(n["h7b"]+.2+k*.33,Q.tink(3300,.25),-20,"ключи") for k in range(5)];a.hit(n["h7b"]+.5,-13);o=n["h8"]+t(8,1)-t(8,0)+.12;a.cue(o+.02,Q.clack(),-9,"датчик");z=n["h8b"]+t(8,3)-t(8,2)-.15;[a.cue(z+q,Q.tick(False),-12,"лампа") for q in (0,.07,.15)];a.cue(z,Q.switch() if hasattr(Q,"switch") else Q.clack(),-7,"свет");a.cue(z+.1,Q.fade(sum(np.sin(Q.tau*f*Q.U(n["h11"]-z))*k for f,k in ((100,1),(200,.5),(300,.25)))*.5,.05,.05),-33,"гудит лампа")
    a.hit(n["h8c"]+.03,-13)
    for k in range(4):a.cue(n["h9b"]+.12+.34*k,Q.tick(True),-12,"счёт")
    a.rise(n["h9c"]-.1,t(9,5)-n["h9c"]+.1,-13,60,520);a.sting(t(9,5)-.02,-5,2.8);a.hit(t(9,5)-.02,-6);a.heart(n["h10"]-.3,n["h11"],.55,-11);a.rise(t(10,1)-.05,1.0,-14,50,300);a.hit(t(10,2)+.15,-7);a.cue(n["h11"]+.05,Q.click(),-12,"фонарь");a.steps(n["h11"]+np.array([.5,1.05]),-10);a.whoosh(n["h11b"]-.1,.4,-18);a.cue(n["h11c"]+.2,Q.rustle(.35),-15,"карман");a.click(n["h11c"]+.8,-13);a.cue(n["h11c"]+.85,Q.powerup(.35),-22);a.heart(n["h12"],e-.3,.7,-12,3);a.steps([n["h12"]+.6,n["h12"]+1.25,n["h12"]+1.9],-16);a.rise(e-1.7,1.6,-15,60,420)
    a.master("/home/claude/svid/a11.wav")
if __name__=="__main__":cli(ep,11,sound)
