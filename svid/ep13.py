from common import *
ep=mk(13,"Пуговица",gaps={1:.50,2:.50,3:.60,4:.65,5:.55,6:.50,7:.65,8:.60,9:.45,10:.55,11:.60,12:.65,13:.90},sgap={(1,1):.3,(1,2):.3,(2,1):.4,(3,1):.35,(3,2):.3,(4,1):.4,(5,1):.35,(5,2):.3,(7,1):.35,(10,1):.35,(11,1):.4,(11,2):.4,(11,3):.35,(12,1):.45,(13,1):.4},tail=2.8)
if __name__=="__main__" and len(sys.argv)>1 and sys.argv[1]=="t":cli(ep,13,None);sys.exit()
from ep13lib import *
def oldvoice():
    """в строке 10 цитату говорит не рассказчик, а тот самый голос из девятой серии"""
    q=rdwav(V+"09-05.mp3");j=json.load(open(V+"09-05.json"))["words"];a,b=max(0,int((j[0]["startMs"]/1000-.04)*48000)),int((j[2]["endMs"]/1000+.09)*48000);n,p=[(n,p) for n,p in enumerate(ep.pieces) if p[3]==10][1];print("голос из 9-й:",[w["text"] for w in j[:3]],round((b-a)/48000,2),"с вместо",round(len(p[0])/48000,2));ep.pieces[n]=(q[a:b],p[1],"G",10);ep.voice()
oldvoice()
from ep12lib import RZ
T_=ep.T;Sh=ep.shot
def fam(f,x=0.,z=0.,look=None,yaw=0):
    """семья вместе"""
    f.act("papa",x-.02,0,z,yaw,mood="relief",look=look);f.act("vasya",x+.62,0,z+.12,yaw-8,mood="relief",look=look);f.act("masha",x-.56,0,z+.22,yaw+8,mood="calm",look=look,o=SHI)
@Sh(0)
def m1(f,t,u):
    yd(f);polcar(f,-1.7,-3.4,12,0,.8);polcar(f,2.7,-2.1,166,1,.9);fam(f,.35,.2,(-1.,1.2,6.),4);w=ease(u);f.view((-1.5+.9*w,4.4-2.6*w,8.6-1.6*w),(.45,.9+.15*w,-1.2),42,roll=-2+2*w)
@Sh(T_(1,1)-.12)
def m1b(f,t,u):yd(f,.8);A=(1.4,-.2,172);polcar(f,*A,0,1.1);f.view((1.65-.12*u,1.95,2.35-.35*u),(1.62,1.52,-.2),36,roll=4)
@Sh(T_(1,3)-.10)
def m1c(f,t,u):
    yd(f,.9);b=blink(f.T);f.light((-1.4,1.5,3.6),"#2f6bff",5.*b,6,wrap=.4);f.light((1.6,1.5,3.6),"#ff3a2a",4.*(1-b),6,wrap=.4);f.light((0,1.4,3.4),"#dfe6f5",1.0,4,wrap=.3);f.act("vasya",.34,0,1.15,-4,mood="relief",look=(.3,1.2,4.5));f.act("masha",-.30,0,1.32,6,mood="happy",look=(.3,1.2,4.5),o=SHI,face=dict(sweat=False,mouth="smile"));f.cam(("vasya","masha"),az=2,el=1,dist=2.55,fov=42,push=.10,off=(0,-.05))
def lead(f,z):
    """Орлова ведёт «полицейского»"""
    w=lambda k,ph:walk(DIM[k],f.T,.85,0,ph);c=f.act("cop",-.22,0,z,4,P=dict(w("cop",0),**CUF),mood="angry",look=(-.4,.7,z+3.),np=8,face=dict(br=-.5,mouth="flat"),mute=True);cuffp(f,c,1.05);o=f.act("orlova",.46,0,z-.10,2,P=dict(w("orlova",1.2),pr=-3),mood="brave",look=(-.2,1.4,z+4.),face=dict(sweat=False),tr=(-.36,.98,.12),wr=1,hr="fist");return c,o
@Sh(T_(2,0)-.12)
def m2(f,t,u):
    yd(f);polcar(f,1.9,-3.3,8,1,.9);z=-1.7+.85*t;lead(f,z);f.light((-.9,1.7,z+2.2),"#dfe6f5",1.7,4,wrap=.3);f.view((-.35+.2*u,1.32,z+3.6),(.06,1.05,z),42,roll=-1.5)
@Sh(T_(2,4)-.12)
def m2b(f,t,u):
    yd(f);polcar(f,-2.1,-3.2,16,0,.9);z=-.9+.55*t;l=f.act("lida",.0,0,z,-4,P=dict(walk(DIM["lida"],f.T,.55,0,0),**CUF),mood="angry",look=(.3,.9,z+3.),o=dict(robe=1),face=dict(br=-.4,mouth="flat",sweat=False),mute=True);cuffp(f,l,1.);f.light((.8,1.6,z+2.0),"#dfe6f5",1.8,4,wrap=.3);f.view((.35-.2*u,1.30,z+2.9),(.0,1.02,z),42,roll=2)
@Sh(T_(2,8)-.12)
def m2c(f,t,u):
    yd(f,1.1,.35);f.prop("pud2",lambda:faces([[(.95*np.cos(a)*(1+.10*np.sin(3*a)),.006,.42*np.sin(a)) for a in np.linspace(0,-2*PI,23)[:-1]]],"#3f5d7a",spec=2.4),T(.05,0,1.30),sh=False);v=.62;z=.35+v*t;D=DIM["lida"];w=walk(D,f.T,v,0,0);f.act("lida",0,0,z,4,P=w,o=dict(robe=1),mute=True,mood="cold");b=blink(f.T);f.light((-1.2,.8,2.6),"#2f6bff",4.5*b,4,wrap=.4);f.light((1.3,.8,2.6),"#ff3a2a",3.6*(1-b),4,wrap=.4);f.light((0,1.2,2.8),"#dfe6f5",1.5,3.4,wrap=.3)
    for q in ("fl","fr"):
        h=w[q][1];zz=z+w[q][2]+.07
        if h<.012 and abs(zz-1.3)<.45:
            for i in range(7):a=i*.9+(0 if q=="fl" else .4);s=(f.T*2.4+i*.13)%1.;f.prop("drop",ST.dropm,T((.10 if q=="fl" else -.10)+.20*s*np.cos(a),.02+.30*s*(1-s),zz+.18*s*np.sin(a))@S(.8),sh=False)
    f.view((.62-.15*u,.34,2.45),(.0,.12,1.12),40,roll=-3)
@Sh(T_(3,0)-.12)
def m3(f,t,u):
    yd(f);polcar(f,-2.3,-3.4,16,0,.7);f.light((.9,1.6,2.8),"#ffe2b8",2.2,4,wrap=.3);w=ease(t/.6);f.act("papa",0,0,.55,0,P=dict(stand(f.T),hy=.30*w,fl=(.10,0,.22*w),fr=(-.06,0,-.30*w,46*w,0)),mood="happy",look=None,np=8,face=dict(lid=.05,sweat=False,mouth="smile"),tl=(.40,.92,.34),wl=w,tr=(-.40,.80,.36),wr=w,hl="open",hr="open",fl_=(-.7,-.4,.5,0,0,1),fr_=(.7,-.4,.5,0,0,1));f.act("vasya",.42,0,.92,-28,mood="relief",look=(0,1.3,2.8),nr=10,face=dict(sweat=False,mouth="smile",lid=.6));f.act("masha",-.40,0,.98,28,mood="happy",look=(0,1.0,3.),nr=-10,o=SHI,face=dict(sweat=False,mouth="smile",lid=.05));f.cam((0,1.05,.8),az=-4+6*u,el=3,dist=2.75,fov=41,push=.10)
def umbp(f,k,A):f.prop("umbk%d"%int(round(k*12)),lambda k=round(k*12)/12:ST.umbk(k),A)
@Sh(T_(3,4)-.12)
def m3b(f,t,u):
    yd(f);polcar(f,2.4,-3.4,170,1,.8);w=ease((t-.55)/.7);o=orl(f,.0,.55,8,mood="kind",look=np.array([-.35,.2,1.1])*(1-w)+np.array([-.6,1.0,2.4])*w,side=0,hy=.34*(1-w),cp=26*(1-w)+4,fl=(.06,0,.20*(1-w)),fr=(-.06,0,-.30*(1-w),44*(1-w),0),tr=np.array([-.30,.30,1.02])*(1-w)+np.array([-.26,1.12,.92])*w,sr="w",wr=1,hr="fist",face=dict(sweat=False));h=o["handR"][:3,3];umbp(f,0.,T(h[0],h[1],h[2])@Rz(78*(1-w)+6)@Rx(8)@T(0,.40,0)@S(1.08));f.light((-.8,1.5,2.6),"#dfe6f5",1.9,4,wrap=.3);f.view((-.55+.1*u,1.20,3.25-.2*u),(-.10,.86,.7),42,roll=2)
@Sh(T_(3,8)-.14)
def m3c(f,t,u):
    yd(f,1.,.32);k=back(min(1,max(0,(t-.16)/.30)),2.2);m=f.act("masha",-.05,0,.95,4,mood="happy",look=(.05,1.75,1.25) if t<1.0 else (.12,1.1,3.2),o=SHI,face=dict(sweat=False,mouth="smile" if t>.4 else "o",lid=1.));o=orl(f,.52,.40,-16,mood="kind",look=m["face"],side=0,tr=np.array([.24,1.30,.86]),sr="w",wr=1,hr="fist",face=dict(sweat=False));h=o["handR"][:3,3];umbp(f,max(0,min(1.08,k)),T(h[0],h[1],h[2])@Rz(9)@T(0,.40,0)@S(1.25));f.light((-.7,1.2,2.8),"#ffe2b8",1.7,4,wrap=.3);f.light((0,1.9,1.1),"#ff4a3a",.9*min(1,k),2.2,wrap=.5);b=blink(f.T);f.light((-2.,1.4,1.5),"#2f6bff",3.*b,5,wrap=.4);f.view((-.25,.95,3.35-.3*u),(.10,1.28,.8),43,roll=-2)
@Sh(T_(4,0)-.12)
def m4(f,t,u):
    yd(f,.8);w=ease((t-.5)/.5);v=f.act("vasya",.18,0,1.1,0,mood="think",look=np.array([-.6,1.2,3.])*(1-w)+np.array([1.8,1.9,2.6])*w);f.act("masha",-.50,0,1.18,10,mood="calm",look=(-.2,1.4,3.),o=SHI);b=blink(f.T);f.light((-1.6,1.4,3.4),"#2f6bff",4.*b,6,wrap=.4);f.light((.4,1.4,3.2),"#dfe6f5",1.2,4,wrap=.3);f.cam("vasya",az=6,el=1,dist=1.75,fov=42,push=.10,off=(-.10,-.06),roll=2)
@Sh(T_(4,2)-.12)
def m4b(f,t,u):
    yd(f,.9,.35);polcar(f,2.2,-3.0,170,0,.5);polcar(f,-3.6,-3.9,10,1,.4);k=1. if int(t*9)%5 else .35;f.light((5.2,2.3,-3.4),"#ffcf90",2.6*k,5);f.light((4.4,1.2,-1.),"#8fb0e8",1.6,5);f.view((3.3-.2*u,1.5,3.0-.6*u),(4.9,1.35,-4.4),42,roll=-3)
@Sh(T_(5,0)-.12)
def m5(f,t,u):
    yd(f,1.,.28);a=ease((t-.25)/.5);f.items=[i for i in f.items];f.prop("ddark",lambda:box(1.28,2.28,.02,"#ffce8a",5.2,1.15,-4.29,em=.55),sh=False);f.prop("dleaf",lambda:join([box(1.28,2.28,.06,"#6a4a36",.64,0,0,tex=f.ep.tx("wood")),box(.05,.22,.08,"#c9a24a",1.14,0,.05)]),T(4.56,1.15,-4.24)@Ry(-104*a));f.light((5.2,1.7,-3.7),"#ffcf90",4.2*a+.8,6,wrap=.2);f.light((4.4,1.8,1.0),"#a9c4ec",2.2,6,wrap=.3);f.light((4.7,1.6,-.6),"#ffe2b8",3.4,5,wrap=.3);z0=-4.1;z=z0+1.9*ease((t-.75)/2.0);w=.75<t<2.7
    if t>.45:g=gri(f,5.18,z,-4,mood="sleepy",look=(5.0,1.3,1.),y=.16 if z<-2.9 else .16*max(0,1-(z+2.9)/.25),P=walk(DIM["grisha"],f.T,.8 if w else 0.,0),tl=(.16,.98,.36),wl=1,hl="fist",tr=(-.16,.98,.36),wr=1,hr="fist",fl_=(-.3,-.3,1,0,1,0),fr_=(.3,-.3,1,0,1,0));hl,hr=g["handL"][:3,3],g["handR"][:3,3];mug(f,hl+np.array([0,-.02,.06]),1.2);mug(f,hr+np.array([0,-.02,.06]),1.2)
    f.view((4.7+.1*u,1.45,.65-.5*u),(5.15,1.12,-3.6),42,roll=2)
GX,GZ=.42,.10
def gsc(f,k=1.,cars=1):
    yd(f,1.,.22)
    if cars:polcar(f,-2.6,-3.6,14,0,.35)
    f.light((-.5,1.7,2.4),"#ffe2b8",1.6*k,4.5,wrap=.3);f.light((1.8,1.8,1.8),"#a9c4ec",1.3*k,5,wrap=.3)
@Sh(T_(5,6)-.12)
def m5b(f,t,u):
    gsc(f);y=seg(t,.55,.95)*(1-seg(t,1.75,2.15));gri(f,GX,GZ,-6,mood="sleepy",look=(.2,1.35,3.),nr=5*np.sin(t*.9),np=-9*y,face=dict(lid=.40-.34*y,mouth="A" if y>.35 else "rest",bh=.3+.6*y),mute=True,tr=(-.05,1.22,.36),wr=y,hr="open",fr_=(.4,1,.2,0,0,1));f.cam("grisha",az=-4,el=1,dist=1.55,fov=41,push=.10,off=(0,-.06),roll=1.5)
@Sh(T_(6,0)-.15)
def m6(f,t,u):
    gsc(f);l=(-.45,1.12,1.0);g=gri(f,.40,.05,-34,mood="kind",look=l,cp=10,hy=.02,tl=(.14,.92,.42),wl=1,hl="fist",tr=(-.18,.92,.42),wr=1,hr="fist",fl_=(-.3,-.3,1,0,1,0),fr_=(.3,-.3,1,0,1,0));mug(f,g["handL"][:3,3]+np.array([0,-.02,.05]),1.15);mug(f,g["handR"][:3,3]+np.array([0,-.02,.05]),1.15);f.act("masha",-.52,0,.95,118,mood="calm",look=g["face"],o=SHI);f.act("vasya",-1.02,0,.55,96,mood="calm",look=g["face"]);f.light((.9,1.5,2.4),"#ffe2b8",1.2,4,wrap=.3);f.view((.55-.1*u,1.42,3.55-.2*u),(-.20,1.12,.4),42,roll=-2)
@Sh(T_(6,2)-.12)
def m6b(f,t,u):gsc(f);gri(f,GX,GZ,-14,mood="kind",look=(-.25,1.15,1.6),nr=4*np.sin(t*1.2),np=4,face=dict(lid=.78));f.cam("grisha",az=-14,el=-4,dist=1.42,fov=41,push=.14,off=(0,-.05),roll=-2)
@Sh(T_(6,7)-.12)
def m6c(f,t,u):
    gsc(f);w=ease(t/.55);p=np.array([.12-.20*w,1.0,.60+.16*w]);g=gri(f,.44,.05,-34,mood="kind",look=(-.55,1.05,1.0),cp=12,tl=p,sl="w",wl=1,hl="fist",fl_=(-.4,-.2,1,0,1,0));h=g["handL"][:3,3];mug(f,h+np.array([-.02,-.03,.07]),1.35);f.act("masha",-.66,0,1.02,112,mood="calm",look=h,o=SHI,tl=(-.02,.86,.34),wl=w,hl="open",fl_=(.3,.2,1,0,1,0));f.light((.7,1.5,2.2),"#ffe2b8",1.2,4,wrap=.3);f.view((.40,1.36,2.95-.15*u),(-.02,1.14,.6),41,roll=2)
@Sh(T_(7,0)-.15)
def m7(f,t,u):
    gsc(f);fz=T_(7,3)-T_(7,0)+.10;w=ease(t/.5);m=f.act("masha",0,0,1.1,4,mood="calm" if t<fz else "panic",look=(0,.80,1.7) if t<fz else (.25,1.05,3.),o=SHI,face=dict(sweat=False,mouth="rest" if t<fz else "flat",px=None) if 0 else dict(mouth="rest" if t<fz else "flat"),tl=(.075,.70+.10*w,.30),wl=1,hl="open",fl_=(-.5,.5,.7,-1,0,0),tr=(-.075,.70+.10*w,.30),wr=1,hr="open",fr_=(.5,.5,.7,1,0,0),br=1. if t<fz else 0.);h=(m["handL"][:3,3]+m["handR"][:3,3])/2;mug(f,h+np.array([0,-.05,.05]),1.25);k=ease((t-fz)/.5);f.cam("masha",az=2,el=3,dist=1.85-.45*k,fov=41+4*k,off=(0,-.14+.08*k),roll=-2*k)
    if t>fz:f.E(sat=1.05-.5*k)
@Sh(T_(8,0)-.15)
def m8(f,t,u):
    yd(f,.9,.2);v=f.act("vasya",.36,0,1.05,-26,mood="calm" if t<1.1 else "think",look=(-.2,1.2,1.4));m=f.act("masha",-.26,0,1.22,24,mood="fear",look=v["face"] if t>.35 else (.8,1.4,.2),o=SHI,tl=(.09,.72,.27),wl=1,hl="open",fl_=(-.5,.5,.7,-1,0,0),tr=(-.09,.72,.27),wr=1,hr="open",fr_=(.5,.5,.7,1,0,0));h=(m["handL"][:3,3]+m["handR"][:3,3])/2;mug(f,h+np.array([0,-.05,.05]),1.15);f.light((-.3,1.4,3.2),"#cfdcf5",1.7,4,wrap=.3);gri(f,1.05,-.9,-10,mood="kind",look=(.2,1.2,2.)) if 0 else None;f.cam(("vasya","masha"),az=20,el=1,dist=2.15,fov=42,push=.14,off=(-.02,-.08),roll=1)
@Sh(T_(9,0)-.12)
def m9(f,t,u):
    yd(f,.8,.2);k=ease(t/1.2);f.act("vasya",0,0,1.0,0,mood="panic",look=(0,1.36,3.),face=dict(mouth="flat" if t<.9 else "o"),eyes=(0,0));b=blink(f.T);f.light((-1.4,1.4,2.6),"#2f6bff",3.4*b,4,wrap=.4);f.light((1.4,1.4,2.6),"#ff3a2a",2.6*(1-b),4,wrap=.4);f.light((0,1.4,2.9),"#dfe6f5",1.2,4,wrap=.3);f.cam("vasya",az=0,el=0,dist=1.95-.82*k,fov=34+22*k,off=(0,-.05))
@Sh(T_(10,0)-.12)
def m10(f,t,u):
    from ep09 import callp
    k=.5+.5*np.sin(t*9);callp(f,t,1.,.6+.4*k);f.E(ex=1.2,sat=.75);f.view((.16,-.38,1.0-.25*u),(.14,-.42,0),42,roll=3)
    for j in range(3):
        s=((t+.25*j)*.9)%1.;f.glow.append(("spot",(.14,-.46,.03),.10+.40*s,"#ff6a4a",.09*(1-s)))
    q=max(0,1-t/.18);f.post.append(lambda im:im.__setitem__(slice(None),np.clip(im+200*q,0,255).astype(np.uint8)) if q>0 else None)
@Sh(T_(10,5)-.14)
def m10b(f,t,u):
    w=ease((t-.15)/.9);f.set("booth");f.prop("mic",ST.mic,T(-.29,.79,.04)@Ry(24)@S(1.05));f.prop("tea",ST.tea,T(-.02,.79,.20)@S(1.25));steam(f,-.02,.95,.20,1.,1.1);Lbooth(f,1.-.55*w);f.light((-.6,1.0,.55),"#ffb870",.42*w,2.2,wrap=.2);g=gri(f,.30,.72,212,mood="kind",look=(-.42,1.30,.25),face=dict(lid=.75,mouth="smile"),y=-.02,cp=8,tr=(.04,1.03,.24),sr="w",wr=1,hr="fist",tl=(-.20,.93,.16),sl="w",wl=1,hl="fist",mute=False);e=np.array([-.72,1.27,1.06])*(1-w)+np.array([-.92,1.42,.22])*w;f.view(e,np.array([.055,1.01,.12])*(1-w)+np.array([.20,1.32,.62])*w,42+6*w,roll=-3+5*w,near=.03);f.E(ex=1.1);q=max(0,1-t/.14);f.post.append(lambda im:im.__setitem__(slice(None),np.clip(im+120*q,0,255).astype(np.uint8)) if q>0 else None)
@Sh(T_(11,0)-.15)
def m11(f,t,u):
    gsc(f,.9);o=T_(11,1)-T_(11,0)+.45;op=t>o;A=frame((.02,1.10+.008*np.sin(t*2),1.62),(1,.12,.10),(.05,1,.35));f.prop("hm_o" if op else "hm_f",lambda k="open" if op else "fist":hand_mesh(k,.8,"#ecc0a4",1),A@S(2.15));f.prop("slw",lambda:join([loft([ring_ell(.070,.066,.02,8),ring_ell(.085,.08,.30,8),ring_ell(.10,.10,.80,8)],"#dfe3ee").jit(.05,2),cyl(.076,.073,.05,8,"#d8574a").at(0,.02,0)]),A@T(0,.07,0)@S(1.25))
    if op:f.prop("btn",ST.button,T(-.17,1.160+.03*np.exp(-(t-o)*9),1.655)@Rx(24)@Ry(12)@S(2.0));f.glow.append(("spot",(-.17,1.19,1.67),.24+.03*np.sin(t*6),"#ffd76a",.34*ease((t-o)/.2)))
    f.light((.1,1.75,2.3),"#e6efff",1.5,3,wrap=.3);f.view((-.12,1.66,2.36-.18*ease((t-o)/1.4)),(-.14,1.12,1.62),40,roll=-4)
def gsleeve(f,t):
    """его левый рукав крупно: две пуговицы и нитка"""
    D=DIM["grisha"];g=f.act("grisha",0,0,0,0,mute=True,mood="cold",o=dict(cuffL=2),hide=("head","neck","tor","pel","skirt","th","sh","ft","br","xH","xT","uaR","faR","haR"),tl=(.10,.98,.50),wl=1,hl="fist",fl_=(-.4,-.25,1,0,1,0),pl=(1,-.5,-.2),br=0);h=g["handL"][:3,3];return g,h
def btnL(g,i):
    """место i-й пуговицы на левом рукаве и нормаль наружу"""
    D=g["D"];A=g["foreL"];ar=.082*D["sc"];p=(A@np.array([ar*.93,-D["fa"]*(.60+.13*i),0,1.]))[:3];n=A[:3,0]/np.linalg.norm(A[:3,0]);return p,n
def slv(f,g,i,d,up=.10,side=.0):
    p,n=btnL(g,i);y=g["foreL"][:3,1];return p+n*d+np.array([0,up,0])+y*side,p,n
@Sh(T_(11,5)-.12)
def m11b(f,t,u):
    gsc(f,.8,0);g,h=gsleeve(f,t);mug(f,h+np.array([-.02,-.03,.07]),1.35);e,p,n=slv(f,g,1.2,1.02-.16*u,.24,.06);f.light(p+n*.7+np.array([0,.5,.1]),"#ffe2b8",.95,2.4,wrap=.3);f.view(e,p+np.array([0,.02,0]),36,roll=-3,near=.02);w=[0,0]
    def P(im):
        for i in range(2):
            x,y=project(f.ep.r.VP,btnL(g,i)[0])[:2];k=back(min(1,max(0,(f.T-T_(11,10)+.05-.18*i)/.2)))
            if k>.02:U2.big(im,str(i+1),x+175,y-10,int(170*k),(255,196,60),1.,13)
    f.post.append(P)
@Sh(T_(11,11)-.12)
def m11c(f,t,u):
    gsc(f,.8,0);g,h=gsleeve(f,t);mug(f,h+np.array([-.02,-.03,.07]),1.35);e,p,n=slv(f,g,2,.62-.10*ease(u),.12,.03);f.light(p+n*.6+np.array([0,.4,.1]),"#ffe2b8",.85,2.4,wrap=.3);f.view(e,p,34,roll=-3,near=.02)
    def P(im):
        z=im.shape[1]/1080;x,y=project(f.ep.r.VP,p)[:2];k=ease((t-.25)/.35)
        for i in range(18):
            if i/18<k and i%2==0:cv2.ellipse(im,(int(x*z),int(y*z)),(int(170*z),int(170*z)),0,i*20-90+t*20,i*20-72+t*20,(255,70,50),max(2,int(12*z)),cv2.LINE_AA)
    f.post.append(P)
@Sh(T_(12,0)-.15)
def m12(f,t,u):
    gsc(f);w=ease((t-.45)/.4);a=T_(12,6)-T_(12,0)+.10;k=ease((t-a)/.55);b=blink(f.T);p=np.array([-.35,.85,1.15]);g=gri(f,GX,GZ,-12,mood="kind",look=np.array([-.2,1.35,2.6])*(1-w)+p*w if t<a+.9 else (-.15,1.35,2.3),np=5*w*(1-.8*ease((t-a-.8)/.4)),face=dict(blink=0,mouth="smile" if k<.35 else "flat",lid=.86-.28*k,br=.35-.95*k,bh=.35-.7*k),mute=True);f.L[1].c=f.L[1].c*(1-.75*k);f.light((-1.,1.5,2.),"#2f6bff",4.4*k*b,4,wrap=.4);f.cam("grisha",az=-10,el=-1,dist=1.75-.55*ease(t/f.d),fov=41,off=(0,-.05),roll=-2+3*k);f.E(sat=1.05-.35*k,vg=.62+.4*k)
@Sh(T_(13,0)-.15)
def m13(f,t,u):
    yd(f,1.,.22);polcar(f,2.1,-3.3,168,1,.5);b=blink(f.T);l=(-.2,1.35,1.);g=gri(f,.10,.10,2,mood="cold",look=(-.1,1.15,3.4),face=dict(mouth="smile",lid=.62,br=-.2),tl=(.36,1.02,.52),wl=1,hl="open",fl_=(0,-.6,.8,0,1,.5),tr=(-.44,.92,.55),wr=1,hr="open",fr_=(0,-.6,.8,0,1,.5));c=(0,1.2,4.4);v=f.act("vasya",.50,0,1.0,-6,mood="fear",look=c if t>1.3 else (-.3,1.1,1.6));f.act("masha",-.42,0,1.08,6,mood="fear",look=c if t>1.3 else (.6,1.4,1.4),o=SHI,tl=(.03,.80,.22),wl=1,hl="fist",tr=(-.03,.78,.22),wr=1,hr="fist");f.act("orlova",-1.75,0,-1.9,40,P=stand(f.T,seed=1.),mood="calm",look=(2.,1.2,-3.));f.light((0,1.5,3.6),"#cfdcf5",1.7,5,wrap=.3);f.light((-1.8,1.5,1.4),"#2f6bff",3.*b,5,wrap=.4);f.view((.0,1.42,4.35-.35*u),(.02,1.12,.6),43,roll=-1.5)
ep.cards=(T_(13,0),T_(13,3),"Отдать пуговицу","Сделать вид")
def sound():
    from aud import Mix,spk;import aud as Q
    rec=lambda x:x;a=Mix(ep,fx={6:rec});n=times(ep);t=T_;e=ep.dur
    a.bed([(0,.15),(n["m2"],.25),(n["m3"]-.05,.2),(n["m3"],.0),(n["m4"]-.05,.0),(n["m4"],.55),(n["m5"],.35),(n["m5b"],.12),(n["m6"],.06),(n["m6b"],.10),(n["m7"],.05),(n["m8"],.3),(n["m9"],.6),(n["m10"],.55),(n["m10b"],.75),(n["m11"],.6),(n["m11b"],.8),(n["m12"],.85),(n["m13"],.9),(e-.3,1.),(e,0)],g=-11.5,
     tense=[(0,0),(n["m4"],.4),(n["m5"],.15),(n["m5b"],0),(n["m6b"],.08),(n["m7"],0),(t(7,3),.5),(n["m8"],.3),(n["m9"],.8),(n["m10"],.5),(n["m10b"],1.),(n["m11"],.3),(n["m11b"],.7),(n["m11c"],1.),(n["m12"],.4),(t(12,6),1.),(n["m13"],.6),(e,.9)])
    def siren(d,g0,g1):u=Q.U(d);f=620+330*(.5+.5*np.sin(Q.tau*.42*u-1.2));x=np.sin(Q.tau*np.cumsum(f)/48000)+.35*np.sin(2*Q.tau*np.cumsum(f)/48000);return Q.lpf(Q.fade(x,.05,.6)*Q.db(np.linspace(g0,g1,len(u))),2300)
    a.cue(0,siren(n["m2"]+.8,0,-26),-20,"сирена стихает",du=3);a.rain(0,n["m10"],-15,False,.05,.06);a.rain(n["m11"],e,-15,False,.05,.1);[a.cue(q,spk(Q.nz(.35,300,3000)*np.exp(-2*Q.U(.35))),-25,"рация") for q in (n["m1b"]+.3,n["m2b"]+.2,n["m4b"]+.3)]
    a.steps(np.arange(n["m2"]+.1,n["m2b"],.52),-14);a.steps(np.arange(n["m2"]+.3,n["m2b"],.52),-17);[a.cue(n["m2"]+.3+k*.5,Q.tink(3600,.16),-19,"наручники") for k in range(4)];a.steps(np.arange(n["m2b"]+.1,n["m3"],.50),-13,"slip");[a.cue(n["m2c"]+.15+k*.48,Q.splash(.4,.5),-12,"лужа") for k in range(4)]
    a.cue(n["m3"]+.05,Q.pad((262,330,392,494),n["m4"]-n["m3"]-.1),-19,"тепло");a.cue(n["m3"]+.3,Q.rustle(.4),-19);a.cue(n["m3b"]+.7,Q.rustle(.35),-17,"зонт");a.cue(n["m3c"]+.14,Q.thumpw() if hasattr(Q,"thumpw") else Q.knock(),-9,"зонт раскрылся");a.cue(n["m3c"]+.15,Q.nz(.4,400,3800)*np.exp(-9*Q.U(.4)),-13);a.cue(n["m3c"]+.35,Q.chord(((523,.5),(659,.45),(784,.4),(988,.3)),1.8),-19,"красный зонт")
    [a.cue(n["m3c"]+.3+k*.11,Q.drip(500+60*(k%5)),-27,"по зонту",.2*(-1)**k) for k in range(12)];a.hit(n["m4"]+.05,-11);a.cue(n["m4b"]+.1,Q.tick(False),-20,"лампа мигает");a.cue(n["m4b"]+.5,Q.tick(False),-20);a.cue(n["m5"]+.22,Q.creak(1.2),-9,"дверь подъезда");a.steps(np.arange(n["m5"]+.85,n["m5"]+2.7,.46),-14);[a.cue(n["m5"]+1.+k*.46,Q.tink(3150,.16),-23,"подстаканник") for k in range(4)];a.cue(n["m5b"]+.55,Q.yawn(1.1,96),-13,"зевает",du=2)
    a.cue(n["m6"]+.1,Q.pad((196,247,294),n["m7"]-n["m6"]),-28,"уют");a.cue(n["m6c"]+.5,Q.tink(2900,.3),-16,"чай");a.cue(t(7,1),Q.tink(2700,.35),-15,"кружка");a.cue(t(7,3)+.05,Q.powerdown(.6,300,60),-16,"замирает");a.heart(t(7,3)+.4,n["m9"],.85,-12);a.rise(n["m9"],1.3,-14,60,420);a.sting(t(9,4)-.02,-7,2.);a.whoosh(n["m10"]-.2,.25,-14);a.cue(n["m10"],spk(Q.nz(n["m10b"]-n["m10"],300,3000)),-29,"динамик")
    [a.cue(n["m10b"]+.1+.33*i,Q.tink(3100,.2),-23,"ложка") for i in range(5)];a.sting(n["m10b"]+.85,-8,2.6);a.hit(n["m10b"]+.85,-7);o=n["m11"]+t(11,1)-t(11,0)+.45;a.cue(o+.05,Q.tink(2600,.5),-12,"пуговица")
    for i in range(2):a.cue(t(11,10)-.05+.18*i,Q.tick(True),-11,"раз, две")
    a.cue(n["m11c"]+.3,Q.scratch(.35),-15,"обвёл");a.hit(n["m11c"]+.55,-8);a.heart(n["m12"],t(12,6),.8,-13,3);z=t(12,6)+.12;a.cue(z,Q.powerdown(.9,240,44),-13,"улыбка гаснет");a.sting(z+.2,-5,3.);a.hit(z+.2,-6);a.thunder(z+.25,-10);a.heart(n["m13"]+.2,e-.3,.72,-11,4);a.rise(e-2.2,2.1,-14,50,420)
    a.master("/home/claude/svid/a13.wav")
if __name__=="__main__":cli(ep,13,sound)
