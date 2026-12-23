from common import *
ep=mk(9,"Диспетчер",gaps={1:.45,2:.55,3:.85,4:.45,5:.50,6:.60,7:.50,8:1.15,9:.55,10:.55,11:1.270000,12:.65,13:.75},sgap={(1,0):.35,(2,0):.35,(2,1):.30,(2,2):.55,(2,3):.75,(3,0):.2,(5,0):.25,(5,1):.25,(6,0):.2,(6,1):.25,(6,2):.35,(9,0):.45,(9,1):.35,(9,3):.25,(10,0):.45,(11,0):.45,(11,1):.35,(11,2):.35,(11,3):.35,(12,0):.35,(12,1):.35,(12,2):.45,(12,3):.35,(12,4):.35,(13,0):.4},tail=2.4)
if __name__=="__main__" and len(sys.argv)>1 and sys.argv[1]=="t":cli(ep,9,None);sys.exit()
from ep09lib import *
def stirh(f,sx,sz):garm(f,(TEA[0]+.035+sx*.8,TEA[1]+.265,TEA[2]+.04+sz*.8),x=.06,z=.72,fd=(-.35,-.8,.45,0,.3,1))
def back_(f):f.set("landglow");f.prop("pane",ST.pane,T(0,0,1.35),sh=False)
T_=ep.T;Sh=ep.shot
JT=T_(1,5)-.02;OFF=T_(1,7)-.02
def cabY(T0):
    if T0<JT:return -1.22+.60*(JT-T0)
    q=T0-JT;return -1.22-.17*np.sin(13*q)*np.exp(-3.6*q)
@Sh(0)
def e1(f,t,u):
    f.set("shaft");y=cabY(f.T);q=max(0,f.T-JT);j=np.exp(-3*q) if f.T>=JT else 0;M=mT((0,y,0));cabin_(f,M);f.prop("cabframe",ST.cabframe,M)
    v=f.act("vasya",.26,y,-.72,6+10*j,mood="panic" if j else "fear",look=(.1,y+1.2,3.) if not j else (0,y+2.4,-.2),cp=16*j,cr=9*j*np.sin(13*q),hy=.10*j,al=(5,9+45*j,16+40*j),ar=(5,9+45*j,16+40*j));f.act("masha",-.26,y,-.66,-6-8*j,mood="panic" if j else "fear",look=(-.1,y+1.,3.) if not j else (0,y+2.4,-.2),cp=14*j,cr=-9*j*np.sin(13*q),hy=.08*j,al=(5,9+45*j,16+40*j),ar=(5,9+45*j,16+40*j))
    k=1.-.55*j*(np.sin(t*70)>0);f.light((0,2.02+y,-.75),"#ffc77a",4.2*k,5.2,size=.35,wrap=.25);f.light((-1.6,2.4,4.6),"#a9c4ec",3.4,11,wrap=.3);f.light((0,1.5+y,1.5),"#ffdcae",1.5*k,3.2,wrap=.3);f.light((2.4,-3.6,4.2),"#7f9fd6",1.7,11,wrap=.3);f.E(ex=1.2);f.view((.10,-.30+.45*(y+1.22),7.2-.5*u),(0,-.32+.55*(y+1.22),-.6),42,roll=-1+2.2*j*np.sin(19*q),hand=1+6*j)
@Sh(T_(1,6)-.10)
def e1b(f,t,u):
    q=f.T-OFF;k=1. if q<0 else (0. if q>.42 or np.sin(q*61)<.1 else .8);inlift(f,0.,k,red=min(1,max(0,q)*2));f.items=[i for i in f.items if i[0]!="p:liftdoor"]
    l=(0,2.35,-.6);f.act("vasya",.25,0,-.95,8,mood="panic" if q>0 else "fear",look=l);f.act("masha",-.25,0,-.88,-6,mood="panic",look=l,tl=(.10,.98,.20),wl=ease(q/.4),hl="fist");f.cam((0,1.16,-.9),az=3,el=3,dist=2.35,fov=43,push=.12,off=(0,.02),hand=1.5)
@Sh(T_(2,0)-.12)
def e2(f,t,u):
    on=t>1.35;inlift(f,0.,0,.8);f.items=[i for i in f.items if i[0]!="p:liftdoor"];l=(.0,1.3,2.) if not on else (.55,1.0,-.10);v=f.act("vasya",.18,0,-.92,8,mood="fear",look=l,tr=(-.10,1.14,.42),wr=ease((t-.9)/.4),hr="fist");f.act("masha",-.30,0,-.84,6,mood="fear",look=v["face"] if not on else l)
    if on:f.phone(v,"R",yaw=180,led=.30,off=(0,.02,.08),scale=1.15);f.light((.05,1.22,-.36),"#dcebff",1.7*(1 if t>1.47 or int(t*50)%2 else .2),3.2,wrap=.3,size=.2)
    f.cam((0,1.22,-.9),az=-8,el=5,dist=2.15,fov=43,push=.08,off=(0,-.02),roll=2)
CALL=T_(2,6)-.05
def callp(f,t,on,led=1.,pr=0.):
    """пульт кабины в темноте: жёлтая кнопка вызова и динамик"""
    f.set("panel",dark=True,lit=());f.light((-.25,.2,.9),"#cfe0ff",1.0,3,wrap=.3)
    if on>0:f.prop("callon",lambda:join([box(.205,.205,.034,"#ffcf3a",-.30,-.47,.012,em=2.2),box(.10,.03,.038,"#5a3d08",-.30,-.47,.013),box(.03,.10,.038,"#5a3d08",-.30,-.47,.013)]));f.light((-.30,-.47,.28),"#ffc24a",.9*on,1.8);f.glow.append(("spot",(-.30,-.47,.05),.34,"#ffc24a",.45*on))
    if led>0:f.prop("spled",lambda:ball(.016,.016,.010,8,5,"#ff4030",em=3.).at(.14,-.315,.012));f.glow.append(("spot",(.14,-.315,.04),.09+.02*led,"#ff4030",.7*led))
@Sh(T_(2,4)-.15)
def e2b(f,t,u):
    w=ease((f.T-CALL+.32)/.30);r=ease((f.T-CALL-.50)/.35);on=1. if f.T>=CALL else 0.;callp(f,t,on,0.);g=.012*np.exp(-((f.T-CALL-.03)/.05)**2);p=np.array([-.30+.10*(1-w)+.12*r,-.47-.42*(1-w)-.28*r,.30+.20*(1-w)+.10*r-g]);f.prop("hpoint",lambda:hand_mesh("point",1.,"#d8cfc4",-1),frame(p,(.10,-.45,1.),(0,1,.3))@S(1.55));f.E(ex=1.25);f.view((-.10,-.10,1.42-.12*u),(-.16,-.30,0),42,roll=-4)
@Sh(T_(2,8)-.12)
def e2c(f,t,u):
    b=[T_(2,8),T_(2,10)];k=max(1. if q-.05<=f.T<q+.62 else 0. for q in b);callp(f,t,1.,.25+.75*k);f.E(ex=1.25);f.view((.12,-.36,.98-.22*u),(.12,-.43,0),42,roll=3)
    for q in b:
        for j in range(3):
            s=(f.T-q-.12*j)/.75
            if 0<s<1:f.glow.append(("spot",(.14,-.46,.03),.10+.40*s,"#ff6a4a",.10*(1-s)))
@Sh(T_(3,0)-.42)
def e3(f,t,u):
    sx,sz=desk(f,t,1.);Lbooth(f);stirh(f,sx,sz);f.view((-.72+.06*u,1.28,1.10-.12*u),(.055,1.01,.12),42,roll=-3,near=.03)
@Sh(T_(4,0)-.15)
def e4(f,t,u):
    inlift(f,0.,0,0.,door=False);v=f.act("vasya",.05,0,-.98,40,mood="fear",look=(.62,1.12,-.35),face=dict(sweat=True));f.act("masha",-.45,0,-1.05,50,mood="fear",look=v["face"]);f.light((.62,1.02,-.30),"#ffb04a",1.5,2.4,wrap=.25);f.light((.50,1.45,-.20),"#ff5a3a",.5+.25*np.sin(t*9),2.);f.cam("vasya",az=16,el=-3,dist=1.36,fov=42,push=.10,off=(.0,-.08),roll=-3)
@Sh(T_(5,0)-.12)
def e5(f,t,u):
    f.set("booth");Lbooth(f,1.1);b=1. if int(f.T*3.2)%2 else .25;y=1.13+.115*5.5;f.prop("lcab%d"%(b>.5),lambda:box(.052,.075,.016,"#ff3a2a",0,0,0,em=2.6 if b>.5 else .3),T(-.44,y,-.372));f.glow.append(("spot",(-.44,y,-.34),.16,"#ff3a2a",.7*b));f.light((-.44,y,-.12),"#ff4a34",.55*b,1.3);f.prop("lever",lambda:join([cyl(.013,.013,.075,8,"#dfe5ec",spec=.8),ball(.022,col="#1a1f26",nu=9,nv=6).at(0,.080,0)]),T(.05,1.50,-.372)@Rx(90+38));f.view((-.30,1.74+.02*u,.62-.12*u),(-.42,1.72,-.38),42,roll=2)
@Sh(T_(5,3)-.10)
def e5b(f,t,u):
    f.set("booth");Lbooth(f,1.1);k=1-ease((t-.05)/.16)*0;f.prop("lever",lambda:join([cyl(.013,.013,.075,8,"#dfe5ec",spec=.8),ball(.022,col="#1a1f26",nu=9,nv=6).at(0,.080,0)]),T(.05,1.50,-.372)@Rx(90+38));g=.008*np.exp(-((t%.62-.1)/.05)**2);garm(f,(.095,1.395+g,-.185),x=.12,z=.40,hand="point",fd=(-.25,.22,1,.2,1,-.2),y=.02);f.light((.10,1.65,.25),"#ffe2b8",1.1,1.8,wrap=.3);f.view((-.16+.05*u,1.62,.66-.06*u),(.07,1.46,-.36),42,roll=-4,near=.03)
@Sh(T_(5,5)-.12)
def e5c(f,t,u):
    inlift(f,0.,0,0.,door=False);v=f.act("vasya",.16,0,-.90,30,mood="relief",look=(.62,1.2,-.2),np=-3);f.act("masha",-.30,0,-.92,20,mood="think",look=(.62,1.1,-.2));f.light((.62,1.02,-.30),"#ffb04a",1.6,2.8,wrap=.3);f.light((.2,1.4,.6),"#9fb8e8",.7,3,wrap=.3);f.cam(("vasya","masha"),az=14,el=0,dist=2.15,fov=42,push=.08,off=(.09,-.10),roll=2)
@Sh(T_(6,0)-.15)
def e6(f,t,u):
    inlift(f,0.,0,0.,door=False);o=T_(6,4)-T_(6,0)+.15;x=ease((t-o+.25)/.5)-ease((t-o-.35)/.6);v=f.act("vasya",.05,0,-.90,16,mood="relief",look=(.35,1.35,1.2),face=dict(lid=.55 if x>.3 else .85,mouth="o" if x>.5 else "smile"),np=-7*x,hy=-.012*x);f.light((.62,1.02,-.30),"#ffb04a",1.3,2.6,wrap=.3);f.light((.0,1.5,.7),"#9fb8e8",.9,3,wrap=.3)
    if t>o:
        for k in range(5):
            q=(t-o)*1.1-k*.08
            if 0<q<1:h=v["face"];f.glow.append(("spot",h+np.array([.03*k-.05,-.13-.05*q,.12+.38*q]),.05+.13*q,"#cfe0f5",.10*(1-q)))
    f.cam("vasya",az=6,el=1,dist=1.45,fov=41,push=.10,off=(0,-.08),roll=2)
@Sh(T_(6,5)-.12)
def e6b(f,t,u):
    inlift(f,0.,0,0.,door=False);p=max(0,np.sin(t*10.5))**1.5*(1 if t<1.75 else 0);v=f.act("vasya",.20,0,-.88,-4,mood="calm" if t<.8 else "think",look=(.3,1.4,1.4) if t<.55 else (-.35,.9,-.5),pr=2.5*p,cr=3*p,ar=(6,14+9*p,20));e=(v["handR"]@np.array([0,.30,0,1.]))[:3];m=f.act("masha",-.38,0,-.80,14,mood="think",look=v["face"],tl=np.array([v["W"][0,3]-.245-.035*p,1.10-.03*p,-.80]),sl="w",wl=1,hl="fist",fl_=(.9,.35,-.1,0,0,1));f.light((.62,1.02,-.30),"#ffb04a",1.1,2.6,wrap=.3);f.light((-.1,1.5,.7),"#9fb8e8",1.2,3,wrap=.3);f.cam((-.06,1.12,-.85),az=-4,el=2,dist=1.95,fov=42,push=.10,roll=-2)
@Sh(T_(7,0)-.15)
def e7(f,t,u):
    inlift(f,0.,0,0.,door=False);f.act("masha",-.10,0,-.80,14,mood="fear",look=(.42,1.42,-.55) if t<1.5 else (.10,1.18,.8));f.light((.62,1.02,-.30),"#ffb04a",1.2,2.6,wrap=.3);f.light((-.2,1.4,.7),"#9fb8e8",1.3,3,wrap=.3);f.cam("masha",az=4,el=2,dist=1.32,fov=41,push=.16,off=(0,-.05),roll=-2)
@Sh(T_(8,0)-.35)
def e8(f,t,u):
    inlift(f,0.,0,0.,door=False);k=ease(t/1.6);v=f.act("vasya",0,0,-.95,0,mood="panic",look=(0,1.36,1.),face=dict(mouth="flat" if t<1. else "o"));f.light((.0,1.3,.6),"#b9ccf0",1.5,3,wrap=.3);f.light((.6,1.0,-.4),"#ff7a3a",.9,2.4);f.cam("vasya",az=0,el=0,dist=1.95-.85*k,fov=34+22*k,off=(0,-.30+.06*k));a=T_(8,3)-T_(8,0)+.35
    def P(im):
        q=ease((t-.45)/.18);U2.label(im,"ТЫ:  «Лифт застрял…»",540,1010,56,(255,255,255),(20,34,62),q);w=ease((t-a+.05)/.18)
        if w>0:
            U2.label(im,"ОН:  «Не бойтесь, ребятки»",540,1132,56,(255,255,255),(70,14,18),w);g=ease((t-a-.45)/.30);z=im.shape[1]/1080
            if g>0:cv2.line(im,(int(662*z),int(1172*z)),(int((662+268*g)*z),int(1172*z)),(255,70,50),max(2,int(11*z)),cv2.LINE_AA)
    f.post.append(P)
CO=(-.60,2.12,-1.58)
def corner(f,cam=False):
    A=T(*CO)@Ry(42)@Rx(18)
    if cam:f.prop("lcam",ST.lcamera,A@T(0,0,.06))
    else:f.prop("wires",ST.wires,A@S(1.15))
@Sh(T_(9,0)-.12)
def e9(f,t,u):
    inlift(f,0.,0,.5);corner(f);w=ease((t-.55)/.75);g=np.array([.45,1.5,-1.7])*(1-w)+np.array(CO)*w;f.view((.30,1.22,-.12),np.array([.05,1.75,-1.7])*(1-w)+np.array([-.30,1.95,-1.6])*w,54,roll=5-3*w,hand=1.5);f.torch(5.,22,tgt=g,off=(.1,-.15))
@Sh(T_(9,4)-.10)
def e9b(f,t,u):
    inlift(f,0.,0,.3);corner(f);f.view((-.18,1.86,-1.02),(-.585,2.06,-1.50),34,roll=-6,near=.02);f.torch(1.7,30,off=(.12,-.06));s=(t*1.7)%1.
    if s<.16 or .30<s<.36:p=T(*CO)@Ry(42)@Rx(18)@np.array([-.055,-.20,.13,1.]);f.glow+=[("spot",p[:3],.10,"#9fd0ff",1.6),("spot",p[:3],.03,"#ffffff",4.)];f.light(p[:3]+np.array([.05,0,.08]),"#9fd0ff",.5,.9)
@Sh(T_(9,8)-.12)
def e9c(f,t,u):
    f.set("cabset");f.light((0,2.05,-.9),"#ffe2b8",3.0,6.5,size=.35,wrap=.25);f.light((-.3,1.7,-1.2),"#ffe2b8",.8,3,wrap=.3);f.E(ex=1.15,vg=.7);z=T_(9,12)-T_(9,8)+.12;w=ease((t-z+.35)/.35);e=np.array([-.56,2.10,-1.52]);k=np.sin(t*11)
    f.prop("steps",lambda:join([box(.52,.05,.34,"#8a5a3a",0,.34,0),box(.52,.05,.30,"#8a5a3a",0,.17,.16)]+[box(.05,.34,.05,"#6a4028",x,.17,z) for x in (-.23,.23) for z in (-.14,.14)]),T(.02,0,-.80)@Ry(39))
    d=np.array([.34,-.14,.42]);d/=np.linalg.norm(d);x_=np.cross((0,1.,0),d);x_/=np.linalg.norm(x_);tr=e+d*(.50-.36*w)+x_*(.20-.20*w)+np.array([0,-.12+.12*w,0]);p=f.act("papa",.02,.365,-.80,219,mood="think",face=dict(sweat=False,mouth="flat",lid=.8),look=e+np.array([0,-.05,0]),tr=tr,sr="w",wr=1,hr="open" if w>.2 else "fist",fr_=(.2,1,.3,0,0,1) if w>.2 else (.1,.6,1,0,1,0),tl=e+d*.52-x_*.24+np.array([0,-.16,0]),sl="w",wl=1,hl="open",fl_=(.1,.8,.6,0,0,-1),cp=4)
    if w<.2:h=p["handR"][:3,3];f.prop("driver",lambda:join([cyl(.016,.014,.10,8,"#e0a23a"),cyl(.005,.005,.13,6,"#c9d2dc").at(0,.10,0)]),frame(h,e+x_*.10-h)@Ry(300*t)@T(0,-.03,0))
    f.view(e+np.array([.02*k*(1-w),0,0]),e+d,64,roll=4+1.5*k*(1-w),hand=.6,near=.02);off=t>z+.10
    def P(im):
        U2.cctv(im,t,"КАМЕРА 1 · ЛИФТ","22.12.2026  07:10:")
        if off:im[:]=(6,8,10);U2.label(im,"НЕТ СИГНАЛА",540,900,64,(225,240,232),(20,26,30))
    f.post.append(P)
@Sh(T_(10,0)-.12)
def e10(f,t,u):
    a=T_(10,1)-T_(10,0)+.12;k=1. if t>=a-.02 else .15;callp(f,t,1.,k*(.75+.25*np.sin(t*7)));f.E(ex=1.2);f.view((.20,-.40,.92-.38*ease(u)),(.20,-.44,0),42,roll=-3-3*u)
@Sh(T_(10,2)-.12)
def e10b(f,t,u):
    st=max(0.,1-ease((t-.55)/.25));f_T=f.T;sx,sz=desk(f,t,1. if t<.6 else 0.);Lbooth(f,.9);
    stirh(f,sx,sz);f.view((-.68+.05*u,1.14,1.0-.18*u),(-.03,1.03,.12),40,roll=3,near=.03)
@Sh(T_(11,0)-.35)
def e11(f,t,u):
    K=[T_(11,4),T_(11,5),T_(11,6)];j=max(np.exp(-((f.T-q-.01)/.055)**2) for q in K);inlift(f,.012*j,0,.7);a=max([seg(f.T,q,q+.10) for q in (T_(11,2),)]);l=(0,1.3,.3)
    v=f.act("vasya",.40,0,-.78-.08*a,-10,mood="panic",look=l,cp=-4*a);f.act("masha",-.36,0,-.80-.12*a,12,mood="panic",look=l,cp=-5*a);f.light((.0,1.55,-1.05),"#dcebff",2.2,4.2,d=(0,-.2,1),cone=44,sh=True,wrap=.1);f.light((0,1.9,-1.6),"#8fa8d8",.35,3);n=np.random.RandomState(3)
    for q in K:
        s=f.T-q
        if 0<s<.9:
            for i in range(14):x=n.uniform(-.55,.55);f.glow.append(("spot",(x,2.08-.5*s-2.2*s*s*n.uniform(.3,1),-.10+n.uniform(-.05,.05)),.010+.02*s,"#e8dcc4",.35*(1-s/.9)))
    f.view((.0,1.50,-1.70),(0,1.16,.0),62,roll=2.5*j,hand=1+7*j)
@Sh(T_(11,5)-.12)
def e11b(f,t,u):
    q=T_(11,5);j=np.exp(-((f.T-q-.01)/.055)**2);inlift(f,.016*j,0,.5);f.light((.15,1.4,-.95),"#dcebff",1.8,3.,d=(-.1,-.1,1),cone=34,wrap=.1);f.view((.16,1.36,-.78),(-.02,1.24,.02),42,roll=-5+3*j,hand=1+9*j)
@Sh(T_(11,6)-.12)
def e11c(f,t,u):
    q=T_(11,6);j=np.exp(-((f.T-q-.02)/.07)**2);inlift(f,0.,0,.8);f.items=[i for i in f.items if i[0]!="p:liftdoor"];l=(0,1.25,1.5);v=f.act("vasya",.20,0,-1.22,-4,mood="panic",look=l,hy=.03*j,tr=(-.40,1.02,.34),wr=1,hr="open",fr_=(-.5,.8,.2,0,0,1));f.act("masha",-.22,0,-1.16,6,mood="panic",look=l,hy=.03*j,tl=(.03,.10,.27),sl="h",wl=1,tr=(-.03,.10,.27),sr="h",wr=1,hl="fist",hr="fist");f.light((.05,1.1,.2),"#dcebff",1.7,3.4,wrap=.3);f.cam((0,1.14,-1.2),az=0,el=1,dist=2.0,fov=43,push=.10,hand=1+6*j,roll=2*j)
G0=T_(12,0)-.12
def gap(T0):return .035*ease((T0-T_(12,1)+.25)/.45)+.10*ease((T0-T_(12,4)+.12)/.40)+.20*ease((T0-T_(12,6)+.05)/.45)
def Lslit(f,g,k=1.):f.light((0,2.45,1.5),"#dcebff",5.*k,7,cone=70,sh=True,size=.3);f.glow.append(("beam",(0,.84,.03),(0,2.10,.03),.03+g*.9,.03+g*.9,"#bcd8ff",.55*k))
@Sh(G0)
def e12(f,t,u):
    g=gap(f.T);s=.010*np.sin(f.T*17);back_(f);inlift(f,g,0,.6);Lslit(f,g);w=ease((f.T-T_(12,1)-.15)/.3);wetarm(f,(s*.5+.01,1.26+.02*np.sin(t*9),.10-.09*w),sh=(.10,1.30,.62),fd=(0,.05,1,-1,0,0),sil=0);f.view((.20-.05*u,1.45,-1.12+.12*u),(0,1.26,.05),42,roll=4,hand=1.8)
@Sh(T_(12,6)-.12)
def e12b(f,t,u):
    g=gap(f.T);back_(f);inlift(f,g,0,.6);Lslit(f,g);w=ease((t-.15)/.9);p=np.array([-.01+.02*np.sin(t*5),1.24-.04*w,.08-.46*w]);wetarm(f,p,sh=(.05,1.34,.52-.38*w),fd=(.0,-.10-.1*w,1,0,1,.12));drops(f,p+np.array([0,-.03,-.08]),6);f.light((-.5,1.5,-1.0),"#a9c4ec",.8,3.,wrap=.2);f.view((-.50,1.40,-1.42+.1*u),(.0,1.18,-.05),50,roll=-5,hand=1.6)
@Sh(T_(12,10)-.12)
def e12c(f,t,u):
    back_(f);g=.33;inlift(f,g,0,.6);Lslit(f,g);p=np.array([.0+.006*np.sin(t*6),1.20,-.38]);wetarm(f,p,sh=(.05,1.34,.14),fd=(.05,-.30+.06*np.sin(t*3),1,0,1,.25));drops(f,p+np.array([0,-.035,-.10]),8,seed=2,sz=.5);f.light((-.5,1.5,-.9),"#dcebff",1.5,2.6,wrap=.2);f.view((-.66,1.30,-.98),(.0,1.13,-.36),36,roll=3,near=.02)
@Sh(T_(12,11)-.12)
def e12d(f,t,u):
    back_(f);g=.35;inlift(f,g,0,.7,rail=0);Lslit(f,g,.9);w=ease(t/1.4);p=np.array([.0,1.12-.01*w,-.36-.16*w]);wetarm(f,p,sh=(.05,1.32,.12-.08*w),fd=(-.02,-.05,1,0,1,.2));drops(f,p+np.array([0,-.03,-.08]),6,seed=5,sz=.8);m=f.act("masha",.0,0,-1.06-.12*w,-14,mood="panic",look=p+np.array([-.25,.05,.0]),np=-6*w,cp=-7*w,tl=(.10,1.0,.16),wl=1,hl="fist");f.act("vasya",.48,0,-1.30,-40,mood="panic",look=p);f.light((-1.4,1.7,-.7),"#dcebff",2.2,4.,wrap=.3);f.view((-2.35,1.24,-.70),(0,1.10,-.72),39,roll=-3,hand=1.2)
@Sh(T_(13,0)-.15)
def e13(f,t,u):
    f.set("cabset");p=np.array([-.02+.012*np.sin(t*3),1.235,-.46-.03*u]);l=p+np.array([0,.04,-.1]) if t<1.6 else (0,1.45,.8);v=f.act("vasya",.28,0,-1.22,-8,mood="fear",look=l,tr=(-.05,1.0,.34),wr=ease((t-.5)/.5)*.8,hr="open",fr_=(0,.3,1,-1,0,0));f.act("masha",-.26,0,-1.20,8,mood="fear",look=l,tl=(.10,1.02,.18),wl=1,hl="fist");wetarm(f,p,sh=(.42,1.36,.02),fd=(-.75,-.12,.6,0,1,.2),sil=0);drops(f,p+np.array([0,-.03,-.08]),6,seed=7);f.light((0,2.2,1.4),"#dcebff",4.2,6,cone=60,sh=True,size=.4,wrap=.2);f.light((.6,1.0,-.4),"#ff8a3a",.7,2.4);f.light((-.5,1.6,-.1),"#a9c4ec",.7,3,wrap=.3);f.E(ex=1.25,fogk=.04);f.view((-.10,1.58,.72-.10*u),(.0,1.02,-1.0),52,roll=1.5,near=.03)
ep.cards=(T_(13,0),T_(13,3),"Схватиться за руку","Зажать двери")
def sound():
    from aud import Mix;import aud as Q
    a=Mix(ep);n=times(ep);t=T_;e=ep.dur
    a.bed([(0,.7),(JT,.9),(OFF,.9),(OFF+.1,.05),(n["e2"],.25),(n["e2b"],.35),(n["e3"]-.05,.35),(n["e3"],.12),(n["e4"],.35),(n["e5"],.2),(n["e5c"],.25),(n["e6"],.18),(n["e6b"],.2),(n["e7"],.05),(n["e8"],.0),(n["e8"]+1.,.9),(n["e9"],.5),(n["e9c"]-.05,.5),(n["e9c"],.04),(n["e10"]-.05,.04),(n["e10"],.6),(n["e11"],.35),(n["e12"],.7),(n["e12d"],.95),(n["e13"],.8),(e-.3,1.),(e,0)],g=-11.5,
     tense=[(0,.1),(JT,.6),(OFF,.2),(n["e2"],.2),(n["e4"],.1),(n["e5"],.35),(n["e6"],.0),(n["e7"],.2),(n["e8"]+.9,1.),(n["e9"],.4),(n["e9c"],0),(n["e10"],.7),(n["e11"],.3),(n["e12"],.8),(n["e12d"],1.),(n["e13"],.5),(e,.8)])
    hum=lambda d:Q.fade(sum(np.sin(Q.tau*f*Q.U(d))*k for f,k in ((50,1),(100,.6),(200,.18)))+Q.nz(d,90,500)*.25,.05,.05)
    a.cue(.0,hum(JT),-19,"лифт едет");a.cue(JT,Q.clang(74,1.4),-6,"рывок");a.cue(JT+.02,Q.skid(.7),-12,"скрежет");a.hit(JT,-8);a.cue(JT+.45,Q.creak(1.2),-17,"тросы")
    for q in (.02,.10,.19,.31):a.cue(OFF+q,Q.tick(False)*1.,-15,"лампа мигает")
    a.cue(OFF+.30,Q.powerdown(1.1,420,38),-10,"свет погас");a.heart(n["e2"]+.3,n["e2b"],.95,-15);a.cue(n["e2"]+1.35,Q.click(),-15,"фонарик");a.cue(CALL,Q.clack(),-11,"кнопка");a.dial(t(2,8)-.05,1,-15);a.dial(t(2,10)-.05,1,-15);a.click(t(3,0)-.30,-9);a.cue(t(3,0)-.28,Q.nz(.12,900,3000)*.5,-18,"ответили")
    for k in range(6):a.cue(n["e3"]+.10+k*.33,Q.tink(3100+90*(k%3),.22),-21,"ложка в стакане")
    a.cue(n["e4"],Q.spk(Q.nz(n["e5c"]-n["e4"]+.1,300,3000)),-40,"эфир");a.cue(n["e5"]+.1,Q.tick(False),-18);[a.cue(n["e5"]+.31*k,Q.tick(True),-23,"лампочка") for k in range(int((n["e5b"]-n["e5"])/.62))];a.cue(n["e5b"]+.10,Q.clack(),-14,"палец на рычаге");a.click(n["e6"]-.10,-14)
    a.cue(t(6,4)-.15,Q.hiss(.7,3.),-25,"выдох");[a.cue(n["e6b"]+.15+k*.6,Q.rustle(.22),-19,"дёргает") for k in range(3)];a.heart(n["e7"],n["e8"],.85,-14,3);a.rise(n["e8"]-.5,.5+t(8,3)-t(8,0)+.6,-17,60,420);a.sting(n["e8"]+t(8,3)-t(8,0)+.33,-6,2.6);a.hit(n["e8"]+t(8,3)-t(8,0)+.33,-8)
    a.click(n["e9"]+.5,-14);[a.cue(n["e9b"]+q,Q.tick(True)*.8,-14,"искра") for q in (.03,.18,.62,.77)];a.whoosh(n["e9c"]-.2,.35,-21);[a.cue(n["e9c"]+.15+k*.23,Q.scratch(.14),-24,"отвёртка") for k in range(7)];a.cue(t(9,12)+.1,Q.clack(),-14,"снял")
    a.click(t(10,1)-.05,-7);a.cue(t(10,1),Q.spk(Q.nz(n["e11"]-t(10,1),250,2600)),-33,"слушает");[a.cue(n["e10b"]+.05+k*.30,Q.tink(3150,.2),-22,"ложка") for k in range(2)];a.heart(n["e10b"]+.7,n["e11"],.8,-13)
    for k,q in enumerate((t(11,4),t(11,5),t(11,6))):a.cue(q-.02,Q.knock(),-4,"стук");a.cue(q-.01,Q.clang(88,.8),-9);a.cue(q+.05,Q.nz(.5,1500,6000)*np.exp(-7*Q.U(.5)),-26,"пыль")
    a.cue(t(12,1)-.25,Q.creak(1.0),-10,"двери");a.cue(t(12,1)-.2,Q.metal(.8,96),-12);a.cue(t(12,4)-.12,Q.creak(.9),-9);a.cue(t(12,4)-.1,Q.skid(.45),-15);a.cue(t(12,6)-.05,Q.creak(1.1),-10);a.sting(n["e12b"]+.10,-7,2.4)
    for k in range(9):a.cue(n["e12b"]+.5+k*.41,Q.drip(760+60*(k%4)),-19 if k<3 else -13,"капля",.2*(-1)**k)
    a.heart(n["e12d"],e-.3,.62,-11,4);a.rise(e-1.7,1.6,-15,60,420)
    a.master("/home/claude/svid/a09.wav")
if __name__=="__main__":cli(ep,9,sound)
