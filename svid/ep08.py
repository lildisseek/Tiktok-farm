from common import *
ep=mk(8,"Под кроватью",gaps={1:.45,2:.50,3:.45,4:.50,5:.45,6:.45,7:.95,8:.45,9:.85,10:.75,11:0.910000,12:.55,13:.45,14:.50,15:.50,16:.70},sgap={(3,0):.22,(3,1):.22,(5,0):.25,(8,0):.15,(8,1):.3,(9,0):.45,(9,1):.45,(10,0):.6,(11,0):.2,(11,1):.2,(12,0):.35,(14,0):.25,(14,1):.25,(14,2):.45,(15,0):.35},tail=2.4)
if __name__=="__main__" and len(sys.argv)>1 and sys.argv[1]=="t":cli(ep,8,None);sys.exit()
from ep05lib import *
from ep06lib import *
from catlib import *
T_=ep.T;Sh=ep.shot
def Lu(f,k=1.,room=1.):f.light((.15,.40,2.1),"#a9c4ec",1.1*k,3,wrap=.3);f.light((.45,2.0,4.6),"#ffcf90",1.6*room,5);f.E(ex=1.25)
def two(f,mv="fear",mm="fear",lv=(0,.35,4.),lm=(0,.35,4.),vz=.45,fv=None,fm=None,**k):
    v=f.act("vasya",.37,0,vz,-5,P=lie(DIM["vasya"],f.T),mood=mv,look=lv,face=fv);m=f.act("masha",-.37,0,vz+.08,5,P=lie(DIM["masha"],f.T,1.),mood=mm,look=lm,face=fm);return v,m
@Sh(0)
def d1(f,t,u):f.set("under");two(f);Lu(f,.9);k=ease((t-1.45)/.25);eyes(f,.015,.50,-.55,1.15,k*(0. if 2.15<t<2.27 else 1.));f.view((0,.38,2.95-.25*u),(0,.38,.4),44,roll=1)
@Sh(T_(2,0)-.15)
def d2(f,t,u):f.set("under");f.env.update(ex=.9);b=0. if (1.25<t<1.36 or 2.3<t<2.40) else 1.;f.light((0,.5,.9),"#8fb0e8",.14,2);eyes(f,.02*np.sin(t*.9),.30+.02*np.sin(t*1.3),-.10,1.5,b*ease(t/.3));f.view((.0,.32,1.30-.35*ease(u)),(0,.30,-.1),40,roll=-3)
@Sh(T_(3,0)-.12)
def d3(f,t,u):
    f.set("under");n=sum(f.T>=T_(3,k)-.05 for k in range(3));z=[1.55,1.55,1.28,1.05][n];sc=1.15;cat(f,0,0,.0,6*np.sin(t*.8),sc=sc,hy=5*np.sin(t*1.3));f.light((.25,.65,1.35),"#e6efff",1.7,3,wrap=.3);f.view((.02,.36,z),(0,.26,0),40,roll=[0,-4,4,0][n]);f.torch(1.1,30);f.E(ex=1.15)
@Sh(T_(3,3)-.10)
def d3b(f,t,u):
    f.set("under");v=f.act("vasya",.10,0,.35,-4,P=lie(DIM["vasya"],f.T),mood="think",look=(-.1,.35,4.),nr=-5*np.sin(t*4),eyes=(-.7,.1));q=.035*np.sin(t*4);cat(f,-.36+q,0,.30,42,lid=0,hr=16+10*np.sin(t*4),hy=8,sc=1.12);Lu(f,1.3);f.view((-.06,.38,1.95-.1*u),(-.10,.35,.4),42,roll=2)
def boots(f,x,z,yaw=180,P=None,**k):return f.act("cop",x,0,z,yaw,P=P,mood="cold",mute=True,**k)
def Lr(f,k=1.):f.light((.45,1.7,7.6),"#ffcf90",15*k,14,wrap=.1);f.light((0,2.5,2.2),"#8fb0e8",1.5,6,cone=70,sh=True);f.E(ex=1.3)
@Sh(T_(4,0)-.12)
def d4(f,t,u):f.set("under");z=4.9-.80*t;boots(f,.42,z,180,P=walk(DIM["cop"],f.T,.80,0));Lr(f);f.view((.02,.26,-.45),(.12,.30,2.4),52,roll=-1.5)
@Sh(T_(4,5)-.10)
def d5(f,t,u):
    f.set("under");f.view((0,.3,2),(0,.3,0),40);p=pic("dv_25.0.png")
    def P(im):
        q=ease(t/.12);k_=1.04+.10*ease(u);U2.paste(im,p,540,960+60*(k_-1),1080*k_,1920*k_);z=im.shape[1]/1080;k=ease((t-.40)/.30)
        if k>0:
            for x in (200,818):cv2.ellipse(im,(int((540+(x-540)*k_)*z),int((960+(955-960)*k_)*z)),(int(118*z),int(170*z)),0,-90,-90+int(360*k),(232,32,36),max(1,int(13*z)),cv2.LINE_AA)
        im[:]=(im*q).astype(np.uint8)
    f.post.append(P)
@Sh(T_(5,0)-.12)
def d6(f,t,u):f.set("under");cat(f,-.02,0,.12,0,lid=0 if t>.5 else 1,sc=1.05,purr=1.8);two(f,"panic","panic",(-.02,.4,.6),(-.02,.4,.6),.42,dict(mouth="s"),dict(mouth="s"));Lu(f,1.);f.view((.0,.38,2.55-.15*u),(0,.34,.4),43,roll=-1,hand=1.4)
@Sh(T_(5,3)-.10)
def d7(f,t,u):
    f.set("under");w=ease((t-.15)/.35);v=.004*np.sin(t*95);cat(f,.12,0,.25,-10,lid=0,sc=1.2,purr=4.,hp=4);m=f.act("masha",-.42,0,.38,26,P=lie(DIM["masha"],f.T,1.),mood="panic",look=(.15,.4,.6),face=dict(mouth="s"),tl=np.array([.12,.34,.62]),sl="w",wl=w,fl_=(.4,.6,.5,0,0,-1),hl="point");Lu(f,1.2);f.view((-.02,.38+v*.6,1.75),(-.08,.34+v,.3),43,roll=2+40*v)
@Sh(T_(6,0)-.15)
def d8(f,t,u):
    f.set("under");a=ease((t-.25)/1.1);w=ease((t-1.6)/1.0);boots(f,.30-.12*w,2.75-.95*w,-90-90*a if 0 else 90+90*a,P=walk(DIM["cop"],f.T,.0 if t<1.6 or t>2.6 else .9,0,1.2,.6) if 1.6<t<2.6 else dict(stand(f.T)));Lr(f);f.view((.02,.26,-.40+.05*u),(.12,.28,2.2),50,roll=1.5,hand=1.3)
RG=T_(7,0)-.85
@Sh(RG-.02)
def d8b(f,t,u):f.set("under");two(f,"panic","panic",(.1,.5,3.),(.1,.5,3.),.42,dict(mouth="s",lid=1),dict(mouth="s",lid=1));cat(f,-.02,0,-.1,0,lid=1,sc=1.0,purr=0);Lu(f,1.1,1.6);f.view((.0,.37,2.15),(0,.36,.4),43,roll=2+2*np.sin(t*60)*np.exp(-t*4))
def copr(f,t,mood,look,yaw=8,side="R",**k):
    f.set("room47");c=f.act("cop",.75,0,1.1,yaw,mood=mood,look=look,tr=(-.235,.17,.06),sr="h",wr=1,hr="fist",fr_=(.2,1,0,0,0,1),**k);f.phone(c,"R",yaw=-70,roll=-10,off=(.02,.07,.03),scale=1.1);f.light((1.5,1.7,2.6),"#a9c4ec",1.9,5,wrap=.25);f.light((2.1,2.0,1.3),"#8fb0e8",1.0,6);f.light((-.4,1.6,2.8),"#ffcf90",.9,5);f.E(ex=1.2);return c
@Sh(T_(7,0)-.15)
def d9(f,t,u):copr(f,t,"angry",(.3,1.5,3.2));f.cam("cop",az=-8,el=-6,dist=1.85,fov=41,push=.12,off=(0,-.09),roll=-2)
@Sh(T_(7,3)-.10)
def d9b(f,t,u):f.set("under");two(f,"fear","fear",(-.3,.4,1.2),(.3,.4,1.2));Lu(f,1.1,1.6);f.view((0,.37,2.35-.15*u),(0,.36,.4),43,roll=-2)
@Sh(T_(8,0)-.35)
def d10(f,t,u):f.set("room47");f.light((.4,1.8,2.8),"#cfe0ff",1.2,4);f.ep.r.screen(1,U2.incoming("ШЕФ","входящий вызов","03:28",t,"Ш"));s=.012*np.sin(t*70)*(int(t*1.8)%2==0);handphone(f,1,(s,1.32,1.6),yaw=-4,pitch=-3,roll=2+s*120,skin="#c9a68e");f.view((.02,1.33,3.0-.3*u),(0,1.31,1.6),40,roll=-1);f.E(bl=.35)
@Sh(T_(8,5)-.12)
def d11(f,t,u):
    f.set("under");w=ease((t-.45)/.12);st=stand(f.T);boots(f,.18,1.95,0,P=dict(st,fl=(.10*(1-w),0,.03*(1-w),0,12*(1-w)),fr=(-.10*(1-w),0,-.05*(1-w),0,-14*(1-w))));Lr(f);f.view((.05,.24,-.05),(.18,.24,1.9),46,roll=0,hand=1+3*np.exp(-((t-.55)/.10)**2))
@Sh(T_(8,8)-.12)
def d11b(f,t,u):copr(f,t,"kind",(.3,1.75,3.0),yaw=0,cp=-3,br=.4) and f.cam("cop",az=4,el=-2,dist=1.7,fov=40,push=.08,off=(0,-.10))
@Sh(T_(9,0)-.15)
def d12(f,t,u):
    n=[T_(9,1),T_(9,3),T_(9,5)];b=max(np.exp(-((f.T-q)/.16)**2) for q in n);copr(f,t,"sad",(.3,1.70,3.0),yaw=0,face=dict(br=1.,bh=.4,mouth="smile",sweat=True,lid=.95),np=9*b,cp=6*b);f.cam("cop",az=3,el=0,dist=1.5,fov=40,push=.10,off=(0,-.06),roll=1)
@Sh(T_(9,4)-.12)
def d12b(f,t,u):f.set("under");two(f,"panic","think",(-.4,.4,1.2),(.4,.42,1.2),fv=dict(mouth="rest"));Lu(f,1.1,1.6);f.view((0,.37,2.25-.2*u),(0,.36,.4),42,roll=2)
@Sh(T_(10,0)-.45)
def d13(f,t,u):
    f.set("under");z=2.2+1.35*t;hit=.52;zz=min(z,5.0)
    if z<4.9:boots(f,.42,z,0,P=walk(DIM["cop"],f.T,1.35,0))
    k=1-ease((t-1.75)/.12);Lr(f,.15+.85*k);
    if k<.9:f.prop("shut",lambda:box(1.56,2.32,.03,"#2a1c14",.45,1.16,5.49),None)
    f.view((.02,.26,-.45),(.12,.30,2.4),50,roll=1,hand=1+4*np.exp(-((t-1.83)/.10)**2))
@Sh(T_(11,0)-.2)
def d14(f,t,u):f.set("under");m=f.act("masha",-.10,0,.45,8,P=lie(DIM["masha"],f.T,1.),mood="think",look=(.5,.40,1.7));v=f.act("vasya",.62,0,.35,-22,P=lie(DIM["vasya"],f.T),mood="fear",look=m["face"]);cat(f,-.55,0,.25,30,lid=1 if t>2. else 0,sc=.95,hy=-10);Lu(f,1.2,.4);f.view((.02,.36,1.85-.2*u),(.02,.34,.45),41,roll=-2)
@Sh(T_(12,0)-.15)
def d15(f,t,u):
    f.env=dict(ST.NIGHT);w=ease((f.T-T_(12,3)+.10)/.35);f.act("killer",-.52,0,.15,8,look=(0,1.3,4.));f.act("lida",.52,0,.15,-8,look=(0,1.3,4.));f.light((-.7,2.9,1.4),"#dfe9ff",3.4,7,d=(0,-1,-.45),cone=30,sh=True);f.light((.7,2.9,1.4),"#dfe9ff",3.4,7,d=(0,-1,-.45),cone=30,sh=True)
    if w>0:
        g=f.act("grisha",0,0,-.75,0,mood="cold",look=(0,1.4,4.),scale=1.24,o=dict(black=1));f.light((0,1.6,-2.6),"#ff3a2a",5.*w,5,wrap=.1);f.glow.append(("spot",(0,1.75,-1.5),1.35,"#ff3524",.75*w));f.E(faceglow=0.)
    f.cam((0,1.30,0),az=0,el=-3,dist=4.3,fov=43,push=.10);f.E(ex=1.1,fogk=.05,vg=1.)
    f.post.append(lambda im:U2.big(im,"?",540,505,250,(255,255,255),w*.95,16) if w>.05 else None)
@Sh(T_(13,0)-.15)
def d16(f,t,u):
    f.set("room47");w=ease((t-.35)/.6);m=f.act("masha",.6,0,1.4,-28,mood="brave",look=(1.0,.9,3.),tl=(.262,.268,-.005),sl="h",wl=w,hl="fist",fl_=(-.5,.7,.2,0,0,1),pl=(1,-.2,.2));h=m["handL"][:3,3];f.prop("sd",ST.sdcard,T(h[0]+.0,h[1]+.055,h[2]+.05)@Ry(20)@S(.55)) if t<1.45 else None;f.light((1.5,1.6,2.9),"#cfe0ff",1.7,4,wrap=.3);f.cam("masha",az=26,el=3,dist=1.5,fov=40,push=.12,off=(.08,-.04));f.E(ex=1.2)
@Sh(T_(13,5)-.12)
def d17(f,t,u):f.set("rainwin");f.E(rain=0.);rain3(f,(-2.2,2.2),(-.5,4.5),(-5.,-.35),170,.42,w=.008);w=ease(t/.6);v=f.act("vasya",.42,1.05-DIM["vasya"]["hip"]-.24,-.45,180+0,mood="fear",look=(.0,.6,-6.)) if 0 else f.act("vasya",.30-.12*(1-w),.36,.62,180,mood="fear",look=(.0,-1.,-7.));f.light((.6,2.0,1.9),"#8fb0e0",1.0,4);f.view((-.25,2.18,2.9-.25*u),(.06,1.80,-.6),42,roll=-2)
def Ly(f,k=1.):f.light((-.85,4.3,-.66),"#ffe9c4",34*k,12,d=(.22,-1,.28),cone=38,soft=.5,sh=True,size=1.);f.light((5.2,2.45,-3.8),"#ffd08a",5,6);f.light((0,9,8),"#7d9bd0",9,30);f.glow+=[("spot",(-.85,4.34,-.66),1.1,"#ffe9c4",.55),("beam",(-.85,4.30,-.66),(-.20,.1,.1),.12,2.1,"#ffe9c4",.10),("spot",(5.2,2.6,-4.1),.8,"#ffd08a",.35)]
@Sh(T_(14,0)-.15)
def d18a(f,t,u):f.set("yard");Ly(f);f.view((-3.2,7.2,8.2-.5*u),(-.7,2.2,-.9),42,roll=2)
@Sh(T_(14,1)-.10)
def d18b(f,t,u):f.set("yard");Ly(f);f.view((-1.6+.2*u,2.4,2.6),(-.25,.55,-1.7),42,roll=-3)
@Sh(T_(14,2)-.10)
def d18c(f,t,u):f.set("yard");Ly(f);f.view((-1.0,1.9-.15*u,3.4-.25*u),(.10,.35,.50),40,roll=3)
@Sh(T_(14,4)-.12)
def d18d(f,t,u):f.set("yard");Ly(f);f.view((-.95+.55*u,.95-.10*u,-1.25+.25*u),(.12,.26,.42),42,roll=-2)
@Sh(T_(15,0)-.12)
def d19(f,t,u):f.set("yard");Ly(f);w=ease(u*1.15);p=np.array([.45,0,.35])*(1-w)+np.array([4.9,0,-2.9])*w;f.view((p[0]-1.4+1.0*w,1.95+.5*w,p[2]+2.9),(p[0]+.25,.10+.9*w,p[2]-.3),42,roll=2-2*w)
@Sh(T_(16,0)-.2)
def d20(f,t,u):f.set("lift",num="9");doors(f,0);f.light((0,3.1,1.9),"#cfe0ff",3.0,8,cone=75,sh=True,size=.5);f.light((.2,1.6,3.4),"#a9c0ea",1.5,5,wrap=.3);l=(-1.2,1.3,3.0) if t<1.1 else (1.9,1.2,3.0);v=f.act("vasya",.28,0,1.35,-4,mood="think",look=l);m=f.act("masha",-.27,0,1.45,6,mood="fear",look=l);f.cam((0,1.12,1.4),az=0,el=2,dist=3.4,fov=42,push=.07,off=(0,-.16));f.E(ex=1.2)
ep.cards=(T_(16,0),T_(16,3),"На лифте","По лестнице")
def sound():
    from aud import Mix;import aud as Q
    a=Mix(ep);n=times(ep);t=T_;e=ep.dur
    a.bed([(0,.8),(n["d2"],.7),(n["d3"]-.05,.6),(n["d3"],.0),(n["d4"]-.05,.0),(n["d4"],.9),(n["d6"]-.05,.7),(n["d6"],.12),(n["d8"],.8),(n["d8b"],.3),(n["d9"],.4),(n["d10"],.6),(n["d12"],.55),(n["d13"]+1.8,.4),(n["d14"],.12),(n["d15"],1.),(n["d16"],.35),(n["d18a"],.3),(n["d18d"],.7),(n["d20"],.8),(e-.3,1.),(e,0)],g=-11.5,
     tense=[(0,.5),(n["d2"],.8),(n["d3"],0),(n["d4"],.7),(n["d6"],0),(n["d8"],.9),(n["d8b"],.2),(n["d10"],.4),(n["d13"],.1),(n["d14"],0),(n["d15"],1.),(n["d16"],0),(n["d18d"],.6),(n["d20"],.5),(e,.8)])
    a.cue(1.45,Q.shing(.5)*.6,-20,"глаза");a.sting(1.48,-11,1.4,.5);a.heart(.2,n["d3"]-.2,.9,-14,2);a.cue(n["d3"]+.02,Q.bonk(),-14,"кот");a.cue(t(3,1)-.05,Q.boing(.5,210),-23);a.cue(t(3,2)-.05,Q.boing(.5,160),-22)
    def purr(d):u=Q.U(d);return Q.lpf(Q.nz(d,40,420)*(.5+.5*np.sign(np.sin(Q.tau*26*u)))*(.62+.38*np.sin(Q.tau*.75*u)),700)
    a.cue(n["d3b"]+.1,purr(n["d4"]-n["d3b"]+1.2),-19,"мурчит",du=2);a.cue(n["d4"]+.02,Q.creak(1.),-16,"дверь");a.steps(np.arange(n["d4"]+.35,n["d5"]-.05,.52),-8,"shoe");a.hit(n["d5"]+.02,-9);a.cue(n["d5"]+.45,Q.scratch(.35),-19)
    a.cue(n["d6"]+.1,purr(n["d8"]-n["d6"]+.2),-11,"мурчит громко",du=2);a.cue(n["d7"],purr(n["d8"]-n["d7"]),-7,"трактор",du=2);a.cue(n["d8"]+.1,purr(2.3),-17,"мурчит")
    a.cue(n["d8"]+.35,Q.creak(.7),-15,"разворот");a.steps([n["d8"]+1.75,n["d8"]+2.35],-8);a.heart(n["d8"],RG,.6,-11,4);a.ring(RG,1,-9,2.);a.ring(RG,1,-15,2.,True);a.click(n["d9"]+.02,-15);a.click(n["d10"]-.1,-15);a.ring(n["d10"]+.02,1,-13,2.);a.ring(n["d10"]+.02,1,-15,2.,True);a.cue(n["d11"]+.52,Q.clack(),-8,"каблуки");a.hit(t(9,1)-.05,-12);a.hit(t(9,5)-.05,-9)
    a.steps(np.arange(n["d13"]+.1,n["d13"]+1.7,.33),-11);a.cue(n["d13"]+1.78,Q.clang(98,1.),-6,"дверь");a.cue(n["d13"]+1.78,Q.thumpw(),-6)
    a.hit(n["d15"]+.03,-9);a.sting(t(12,3)-.08,-6,2.6);a.cue(n["d16"]+.9,Q.rustle(.3),-18,"бант");a.rain(n["d17"],n["d18a"],-17,True,.1,.05);a.rain(n["d18a"],n["d20"],-10,False,.05,.1);a.thunder(n["d18a"]+.02,-11);a.sting(t(14,7)-.10,-9,2.);a.heart(n["d19"],e-.3,.85,-13,3);[a.cue(n["d19"]+.4+k*.5,Q.splash(.35,.4),-24,"след") for k in range(5)];a.hit(n["d20"]+.02,-13);a.rise(e-1.7,1.6,-15,60,420)
    a.master("/home/claude/svid/a08.wav")
if __name__=="__main__":cli(ep,8,sound)
