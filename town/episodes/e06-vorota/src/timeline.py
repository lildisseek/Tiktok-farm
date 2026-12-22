"""«В этом городе» 06 «Ворота» — хронометраж: озвучка → планы → игра, танцы с живых людей, камеры. Пишет ep.pkl и ep.json."""
import json,pickle,sys,numpy as np
sys.path.insert(0,"/home/claude/mocap")
import dances as d,rigmap as R
from facelife import fx,face_anim
from world import *
VO="/home/claude/tiktok-farm/creatives/town-e06-vorota/voice/";SP=1.2;FPS=30
W={f"{i:02d}":json.load(open(VO+f"{i:02d}.json"))["words"] for i in range(1,17)}
voice=[];shots=[];T=0.;rad=np.radians;sin=np.sin
def add(name,vo=None,pre=.03,post=.07,dur=None,**k):
    """vo: [(файл, слово_с, слово_по, пауза перед)]"""
    global T
    t=T+pre
    for f,a,b,*g in vo or []:
        w=W[f][a:b+1];s=w[0]["startMs"]/1000;e=w[-1]["endMs"]/1000;t+=g[0] if g else 0
        voice.append(dict(at=t,file=f,s=max(0,s-.04),e=e+.05,words=[dict(t=x["text"],a=t+(x["startMs"]/1000-s)/SP,b=t+(x["endMs"]/1000-s)/SP) for x in w]));t+=(e-s)/SP
    D=(t+post-T) if dur is None else dur
    n=max(4,round(D*FPS));a=round(T*FPS);k.update(name=name,f0=a+1,n=n,t=a/FPS,dur=n/FPS,voend=t-T);shots.append(k);T=(a+n)/FPS
seq=lambda *k:d.track(list(k))
DN=dict(Rx=-1.45,Ry=-.1,Rz=2.57,Lx=1.45,Ly=-.1,Lz=2.57);HU=dict(Rx=-1.75,Ry=-.3,Rz=6.3,Lx=1.75,Ly=-.3,Lz=6.3)
def full(b):
    o=dict(d.BASE);o.update(b)
    for a,s,m in(("hyaw","yaw",.55),("hpit","pit",.35),("hrol","rol",-.25)):
        if o[a] is None:o[a]=m*o[s]
    return o
def breath(base,hz=.035,f=1.1):
    b=full(base)
    def g(t):
        o=dict(b);q=sin(t*2*np.pi*f);o["hz"]+=hz*q-hz
        for h in("Rz","Lz"):o[h]+=hz*2*sin(t*2*np.pi*f-.7)
        o["hx"]+=.05*sin(t*1.9);o["nr"]+=3.2*sin(t*1.5+.6);o["rol"]+=1.6*sin(t*1.9-.5);return o
    return g
shake=lambda b:breath(b,.05,5)
def walk(per=.62,amp=.75,sneak=0.,base=None,sw=1.):
    """шаг: per — секунд на два шага"""
    b=full(base or DN)
    def g(t):
        o=dict(b);p=2*np.pi*t/per
        for s,ph in(("r",0),("l",np.pi)):
            q=p+ph;o[s+"y"]=-amp*np.cos(q)*(1 if True else 0);o[s+"z"]=max(0,sin(q))*(.42+.5*sneak)
        o["ry"],o["ly"]=-amp*np.cos(p),amp*np.cos(p);o["hz"]=b["hz"]-.10-.35*sneak+.07*np.cos(2*p);o["hx"]=b["hx"]+.07*sin(p);o["rol"]=b["rol"]+3.5*sin(p);o["yaw"]=b["yaw"]+7*np.cos(p)*sw;o["hyaw"]=-6*np.cos(p);o["nr"]=b["nr"]-2.5*sin(p)
        if sw:
            o["Ry"]=b["Ry"]+.75*amp*np.cos(p)*sw;o["Ly"]=b["Ly"]-.75*amp*np.cos(p)*sw;o["Rz"]=b["Rz"]+.12*abs(np.cos(p));o["Lz"]=b["Lz"]+.12*abs(np.cos(p))
        o["ko"]=.2+.5*sneak;return o
    return g
mix=lambda a,b,t0,t1:(lambda t:(lambda w:{k:(full(a(t))[k] or 0)*(1-w)+(full(b(t))[k] or 0)*w for k in d.CH})((lambda u:u*u*(3-2*u))(min(1,max(0,(t-t0)/(t1-t0))))))
# ------------------------------------------------ монстр-ключник
LO=dict(pit=14,np=10,Rx=-2.4,Ry=-.6,Rz=2.6,Lx=2.4,Ly=-.6,Lz=2.6,rx=-.9,lx=.9,ko=.5,hz=-.12)
SIT=dict(hz=-2.02,hpit=6,pit=27,np=20,Rx=-.80,Ry=-1.95,Rz=.62,Lx=.72,Ly=-1.80,Lz=.60,rx=-1.25,ry=-2.5,lx=1.25,ly=-2.5,ko=1.15)
sit=lambda **k:breath(dict(SIT,**k),.05,.33)
def mon(p=None,loc=MP,rz=0,jaw=None,face=None,**k):return dict(who="monster",loc=loc,rz=rz,sc=MZ,pose=p,jaw=jaw or(lambda t:.10+.05*sin(t*4)),face=face,**k)
def A(who,p=None,loc=STAGE,rz=0,sc=1.,face=None,**k):return dict(who=who,pose=p,loc=loc,rz=rz,sc=sc,face=face or {},**k)
SAD=dict(sad=1.15,squint=.35,lookz=-.5);SADM=dict(sad=1.3,squint=.22,lookz=-.75,pup=.45)
C=lambda p0,l0,p1,l1,f0=35,f1=None,**k:dict(p0=p0,l0=l0,p1=p1,l1=l1,f0=f0,f1=f1 or f0,**k)
# ------------------------------------------------ танцы: съёмка с людей
MCF={n:R.load(f"hum/{f}_3d.npz") for n,f in(("dougie","d_vincent"),("dougie2","d_v2"),("huss","u_red"),("jingle","j_yj1"),("evan","e_walk"))}
def mc(clip,t0,**o):return dict(clip=clip,t0=t0,opt=o)
MD=lambda D_:D_
def mdance(name,clip,t0,dur,who,cam,face,loc=STAGE,rz=0,song=None,extra=(),opt=None,**k):
    add("Танец: "+name,dur=dur,actors=[A(who,mc=mc(clip,t0,**(opt or {})),loc=loc,rz=rz,sc=dict(monster=MZ,timka=1.06).get(who,1.),face=face)]+list(extra),cam=cam,drop=(song or clip,t0,0.),dance=(clip,t0),**k)
def orb(c,phi,d0,z0,tz0,d1,z1,tz1,f,f1=None,dphi=.88):
    a,b=rad(phi),rad(phi*dphi);q=lambda a,r,z:(c[0]+r*sin(a),c[1]-r*np.cos(a),z);return C(q(a,d0,z0),(c[0],c[1],tz0),q(b,d1,z1),(c[0],c[1],tz1),f,f1)
def bw(name,dy=11.5,z=0,lens=36,dx=1.5,push=1.8,cx=None,cz=None):
    """камера на кирпич"""
    x,y=bp(*SLOT[name]) if isinstance(name,str) else bp(*name);x=cx or x;y=cz or y
    return C((x+dx,-dy,y+z),(x,0,y),(x+dx*.6,-dy+push,y+z*.6),(x,0,y),lens)
WX=bp(4,9)[0]
# ================================================================ 1. Ворота
D1=W["01"][-1]["endMs"]/1000/SP-W["01"][0]["startMs"]/1000/SP
HOOK=1.22
def m1(t):return dict(breath(dict(LO,pit=4,np=2),.06,1.0)(t))
add("Хук",[("01",0,2)],pre=.02,dur=HOOK,set="gate",crowd=1,actors=[mon(m1,face=fx((0,dict(squint=.5,angry=.5)),(.7,dict(up=.8,wide=.4))),blend=("huss",3.15-.0,.42))],cam=C((0,-61,18.2),(0,-6,13.6),(0,-58,17.6),(0,-6,13.2),36))
mdance("монстр","huss",3.15,3.95,"monster",C((0,-58,17.6),(0,-6,13.2),(0,-46.5,14.6),(0,-6,11.4),36),fx((0,dict(up=.8,wide=.4)),(.7,dict(angry=.8,squint=.4)),(1.6,dict(brL=1.2,squint=.3)),(2.4,dict(up=1,wide=.6)),(3.2,dict(angry=.9,squint=.6))),loc=MP,set="gate",crowd=1,jaw=1)
add("Выйти",[("02",0,1)],post=.03,set="gate",crowd=1,air=1,song=("huss",7.10,-13),actors=[mon(None,mc=mc("huss",7.10),jaw=lambda t:.35)],cam=C((-13,-98,55),(0,8,17),(-10,-90,51),(0,8,18),31))
lean=seq((0,dict(LO,pit=6,np=0)),(.55,dict(pit=30,np=-2,Rx=-2.9,Ry=-1.6,Rz=2.4,Lx=2.9,Ly=-1.6,Lz=2.4,hz=-.35)),(1.3,dict(pit=33,nr=-7)),(3,dict(nr=8)))
add("Перетанцуешь",[("02",2,7)],set="gate",crowd=2,actors=[mon(lean,jaw=lambda t:.2+.35*max(0,min(1,(t-.35)*3)),face=fx((0,dict(squint=.3)),(.4,dict(angry=.9,wide=.3)),(1.2,dict(brR=1.2,squint=.5))))],cam=C((3.4,-30,1.3),(0,-7,16.5),(2.6,-27.5,1.6),(0,-8,16.8),23))
toss=lambda t,D:(8+15*(t/D),-15.5+3*(t/D),3.2+13*(t/D)-13.5*(t/D)**2)
add("Сто лет",[("02",8,13)],set="gate",crowd=2,actors=[A("local",shake(dict(HU,rol=20,ko=.8,rz=.5,lz=1.0)),toss,spin=300,face=dict(wide=1.1,op=1.1,sad=.8))],cam=C((13.5,-27,4.2),(17,-9,6.4),(14.2,-25.6,4.4),(17,-9,6.5),33))
add("Кирпич в стене",[("02",14,19)],set="gate",actors=[],slot=("local",.62),cam=bw("local",12.5,1.0,36,2.4,2.4))
# Дед Мороз
hype=seq((0,dict(DN,Rx=-2.2,Rz=4.2,Lx=2.2,Lz=4.2)),(.28,dict(HU,hz=.0,rol=6)),(.52,dict(Rz=5.0,Lz=5.0,hz=-.28,ko=.5,rol=-6)),(.76,dict(HU,hz=.05,rol=6)),(1.0,dict(Rz=5.0,Lz=5.0,hz=-.26,rol=-4)),(1.3,dict(HU,hz=0)),(3,dict()))
add("Дед Мороз",[("03",0,3)],set="gate",crowd=2,actors=[mon(breath(LO,.05,.5),face=dict(brR=1.1,squint=.5,angry=.3)),A("moroz",hype,face=fx((0,dict(smile=1,op=.5,up=.5)),(.7,dict(winkR=1,smile=1.1)),(1.2,dict(op=.9,smile=1,up=1))))],cam=C((-3.0,-32,1.5),(.2,-14,7.6),(-2.2,-30.4,1.7),(.2,-14,7.0),25))
mdance("Дед Мороз","jingle",JT:=4.25,2.35,"moroz",orb(STAGE,-5,13.6,2.3,3.4,12.6,2.4,3.2,33),fx((0,dict(op=.8,smile=1,up=.6)),(.6,dict(grin=1.1,squint=.5)),(1.2,dict(op=.7,smile=1,brL=1)),(1.8,dict(winkL=1,grin=1))),set="gate",crowd=2,extra=[mon(breath(LO,.05,.5),face=dict(squint=.8,angry=.4))])
add("Кирпич Мороз",[("04",0,0)],pre=.30,post=.30,set="gate",actors=[],slot=("moroz",.02),cam=bw("moroz",9.5,.5,38,-1.2,.7))
pose_m=dict(DN,Rx=-1.15,Ry=-1.05,Rz=3.75,Lx=1.35,Ly=-.35,Lz=2.75,np=-6)
two=lambda t,D:(-1.55+3.5*(lambda u:1-(1-u)**3)(min(1,max(0,t-1.18)/.34)),STAGE[1]+1.5-1.2*min(1,max(0,t-1.18)/.34),STAGE[2])
add("Мэр",[("04",1,5)],set="gate",crowd=2,actors=[mon(breath(LO,.05,.5),face=dict(brL=1.1,squint=.4)),A("mayor",breath(pose_m,.05,1.6),lambda t,D:(-1.55*min(1,max(0,t-1.0)/.3),STAGE[1],STAGE[2]),face=fx((0,dict(squint=.6,smile=.6)),(.8,dict(winkR=1,smile=1)),(1.3,dict(grin=1,up=.7)))),A("mayor2",breath(pose_m,.05,1.6),lambda t,D:(lambda u:(.0+1.95*u,STAGE[1]+1.6-1.6*u,STAGE[2]))((lambda q:1-(1-q)**3)(min(1,max(0,t-1.22)/.36))),face=fx((0,dict(wide=.6)),(1.35,dict(grin=1,wide=.7,up=1))))],cam=C((1.4,-31,2.2),(.2,-15,4.6),(.8,-29.4,2.3),(.2,-15,4.4),31),sfx="pop")
EV=.90
mdance("мэр с двойником","evan",EV,2.05,"mayor",orb((.1,STAGE[1],0),4,14.4,2.3,3.4,13.4,2.3,3.2,31),fx((0,dict(squint=.5,smile=.7)),(.8,dict(brL=1,grin=1)),(1.4,dict(angry=.5,grin=1))),loc=(-1.9,STAGE[1],STAGE[2]),set="gate",crowd=2,extra=[mon(breath(LO,.05,.5),face=dict(squint=.9,angry=.6)),A("mayor2",mc=mc("evan",EV-.03),loc=(2.2,STAGE[1]+.2,STAGE[2]),face=fx((0,dict(wide=.8,grin=1)),(1.0,dict(wide=1,op=.5,smile=1))))])
add("Два кирпича",[("05",0,1)],pre=.28,post=.32,set="gate",actors=[],slot=("mayor",.02),slot2=("mayor2",.34),cam=bw("mayor",11.5,.5,38,1.0,.8,cx=(bp(2,8)[0]+bp(2,9)[0])/2))
# ================================================================ 2. Побег Тимки (ночь)
HW=(HX,-1.0,12.2)
climb=lambda t:full(dict(DN,Rx=-.35,Ry=-1.25,Rz=5.6+.55*sin(t*9),Lx=.35,Ly=-1.25,Lz=5.6-.55*sin(t*9),rz=.75+.45*sin(t*9+.6),lz=.75-.45*sin(t*9+.6),ry=-.75,ly=-.75,ko=.9,hz=-.15,rol=5*sin(t*4.5),np=-12,ny=24*sin(t*2.2)))
add("Побег",[("05",2,7)],pre=.12,set="house",night=1,actors=[A("timka",climb,lambda t,D:(HX+.25*sin(t*4),-2.6,7.2-3.4*t/D),rz=180,face=dict(wide=.5))],cam=C((HX-8.5,-17,4.2),(HX,-1,8.6),(HX-7.2,-15.6,3.6),(HX,-1,7.2),30))
tss=seq((0,dict(DN,pit=8,np=-2)),(.24,dict(Rx=-.20,Ry=-1.35,Rz=4.62,yaw=-8,nr=6)),(.9,dict(Rx=-.16,nr=8)),(1.2,dict(nr=4)),(2,dict()))
add("Брат Тимка",[("05",8,10)],set="house",night=1,actors=[A("timka",tss,(HX-1.0,-7.5,.05),rz=10,face=fx((0,dict(wide=.6,lookx=-.8)),(.25,dict(o=.7,squint=.3,lookx=0)),(.62,dict(winkL=1.0,smile=1,brR=1))))],cam=C((HX-1.6,-16.2,4.4),(HX-1.0,-7.5,4.3),(HX-1.4,-14.8,4.5),(HX-1.0,-7.5,4.5),38))
add("Один",[("05",11,11)],pre=.05,post=.42,set="gate",night=1,actors=[mon(breath(LO,.05,.5),face=dict(squint=.5,angry=.7)),A("timka",walk(.52,.8),lambda t,D:(0,-62+5.4*t,.1),rz=180)],cam=C((0,-92,15),(0,-20,8.5),(0,-88,13.5),(0,-20,9),34))
# ================================================================ 3. Пустая кровать и стена
BED=(RX-3.6,3.6)
lift=seq((0,dict(DN,Rx=-1.0,Ry=-1.5,Rz=2.5,Lx=.9,Ly=-1.5,Lz=2.5,pit=20,np=10)),(.16,dict()),(.42,dict(Rx=-1.4,Ry=-.9,Rz=5.6,Lx=1.2,Ly=-.9,Lz=5.6,pit=-4,np=16)),(.75,dict(Rx=-1.5,Ry=-.5,Rz=4.6,Lx=1.3,Ly=-.5,Lz=4.6,np=20)),(1.1,dict(Rx=-1.0,Ry=-.4,Rz=5.2,Lx=1.0,Ly=-.4,Lz=5.2,np=14)),(3,dict()))
add("Кровать пустая",[("06",0,1)],pre=.10,post=.12,set="room",actors=[A("hero",lift,(RX+.9,4.4,0),rz=68,face=fx((0,dict(lookz=-.8)),(.45,dict(wide=1.2,op=.7,up=1,lookz=-.9)),(.9,dict(wide=1,sad=1.1,o=.8,lookz=-.7))))],quilt=.16,cam=C((RX+2.6,-8.4,8.6),(RX-1.6,4.0,2.4),(RX+2.0,-7.2,8.2),(RX-1.6,4.0,2.4),29))
LAD=(WX+1.2,-3.0)
hold=lambda t:full(dict(DN,Rx=-1.35,Ry=-.35,Rz=4.7+.10*sin(t*3),Lx=.55,Ly=-1.15,Lz=5.0,ry=-.7,ly=-.7,rz=.05,lz=.95,ko=.7,yaw=-26+8*sin(t*2),ny=-22+14*sin(t*2.2),np=-4,rol=3*sin(t*2)))
add("В стене нет",[("06",2,7)],set="gate",night=1,ladder=1,lamp=1,actors=[A("hero",hold,(LAD[0],LAD[1]+.2,6.4),rz=180,face=dict(sad=.6,lookx=.4))],cam=C((LAD[0]-7.2,-11.6,9.6),(LAD[0]-1.0,-.6,10.2),(LAD[0]-6.2,-10.4,9.8),(LAD[0]-1.0,-.6,10.4),31))
add("Каждый кирпич",[("06",8,11)],set="gate",night=1,ladder=1,lamp=1,actors=[A("hero",hold,lambda t,D:(LAD[0],LAD[1]+.2,10.6+1.6*t/D),rz=180)],cam=C((WX-5,-34,8.5),(WX+.5,0,12),(WX-3.6,-39,9.5),(WX+.5,0,12.4),30))
# ================================================================ 4. Комната: танец Тимки
RUG=(RX+2.2,1.2,.10);KID=(RX-3.0,5.0,1.75)
hug=lambda t:full(dict(DN,hz=-1.62,hpit=-8,pit=24,np=18,Rx=-.55,Ry=-1.75,Rz=1.95,Lx=.55,Ly=-1.75,Lz=1.95,rx=-.45,ry=-1.55,lx=.45,ly=-1.55,ko=.35,nr=4*sin(t*2)))
sob=lambda t:dict(hug(t),pit=24+2.2*sin(t*9),hz=-1.62+.05*sin(t*9))
edge=lambda t:full(dict(DN,hz=-1.2,pit=6,Rx=-1.1,Ry=-.7,Rz=1.75,Lx=1.1,Ly=-.7,Lz=1.75,rx=-.5,ry=-1.5,rz=.05,lx=.5,ly=-1.5,lz=.05,ko=.2))
KS=T
add("Знает один танец",[("07",0,5)],pre=.14,set="room",actors=[A("timka",mc=mc("dougie2",.2),loc=RUG,rz=-6,sc=1.06,face=fx((0,dict(smile=1,squint=.4)),(.9,dict(grin=1,brL=1)),(1.7,dict(op=.7,smile=1,up=.6)),(2.4,dict(winkL=1,smile=1.1)))),A("hero",hug,(RX-3.4,4.2,1.72),rz=22,sc=.9,face=dict(sad=1,lookx=.7))],cam=C((RX+.6,-13.6,4.0),(RX+.7,3,3.9),(RX+1.0,-12.2,3.8),(RX+1.0,3,3.8),30),song=("dougie2",.2,-10))
add("Кошмарный",[("07",6,6)],post=.14,set="room",tears=1,actors=[A("hero",sob,(RX-3.4,4.2,1.72),rz=0,sc=.9,face=fx((0,dict(sad=1.4,squint=.35,lookx=.6)),(.45,dict(sad=1.3,wide=.4,lookx=.8,o=.4))))],cam=C((RX-3.1,-3.6,5.3),(RX-3.35,3.2,4.75),(RX-3.15,-2.9,5.2),(RX-3.35,3.2,4.75),42),song=("dougie2",.2+T-KS,-13))
add("Когда я плакал",[("07",7,12)],set="room",shadow=1,actors=[A("timka",mc=mc("dougie2",.2+T-KS),loc=(RX+1.2,-10.5,.10),rz=180,face={}),A("hero",hug,(RX-3.4,4.2,1.72),rz=-30,sc=.9,face=fx((0,dict(sad=1.1,lookx=.7)),(.8,dict(sad=.5,up=.6,lookx=.8)),(1.5,dict(smile=.6,up=.7,lookx=.8))))],tears=1,cam=C((RX-.4,-7.0,5.2),(RX+.6,8,5.4),(RX-.2,-6.4,5.2),(RX+.7,8,5.5),26),song=("dougie2",.2+T-KS,-10))
laugh=lambda ph:(lambda t:full(dict(DN,hz=-1.2+.06*abs(sin(t*11+ph)),pit=4+7*sin(t*11+ph),np=-10+8*sin(t*11+ph),nr=7*sin(t*3+ph),Rx=-.6,Ry=-1.15,Rz=3.0+.10*sin(t*11),Lx=.7,Ly=-1.1,Lz=2.9,rx=-.5,ry=-1.45,lx=.5,ly=-1.45,ko=.2,rol=5*sin(t*3.3+ph))))
LF=lambda t:dict(blink=.92,smile=1.3,op=.75+.35*sin(t*22),up=.5)
add("Ржать",[("07",13,17)],set="room",tears=1,actors=[A("timka",laugh(0),(RX-1.25,2.6,1.35),rz=16,sc=1.06,face=LF),A("hero",laugh(1.6),(RX-4.35,2.7,1.35),rz=-10,sc=.95,face=LF)],cam=C((RX-2.4,-10.6,5.0),(RX-2.75,2.6,4.35),(RX-2.6,-9.4,5.0),(RX-2.75,2.6,4.45),30),song=("dougie2",.2+T-KS,-15))
# ================================================================ 5. За стеной топают (ночь)
GX=WX-3.5
hear=mix(walk(.6,.7),lambda t:full(dict(DN,Rx=-1.2,Ry=-.8,Rz=3.3,yaw=10,ny=28,np=-6)),.72,.95)
KW=T
add("Топал",[("08",0,5)],pre=.14,set="gate",night=1,thump=(.56,.913,1.266,1.619),song=("dougie",.92,-15,170),actors=[A("hero",hear,lambda t,D:(GX-3.0+3.0*min(1,t/.8),-7.4,.06),rz=78,face=fx((0,dict(sad=.5)),(.60,dict(wide=1,o=.8,up=1,lookx=-.8))))],cam=C((GX+2.0,-17.5,3.4),(GX+.4,-5,4.6),(GX+1.4,-16,3.5),(GX+.4,-5,4.7),30))
listen=lambda t:full(dict(DN,Rx=-1.80,Ry=-.55,Rz=4.95,Lx=-.20,Ly=-1.35,Lz=4.05,rol=-8,nr=-15+2*sin(t*2),ny=10,np=5,hx=-.08+.05*sin(t*3)))
add("Узнал",[("08",6,9)],set="gate",night=1,thump=tuple(round(.56+.353*k-(T-KW),3) for k in range(4,8) if 0<=.56+.353*k-(T-KW)<1.1),song=("dougie",.92+T-KW,-14,190),actors=[A("hero",listen,(GX,-3.05,.06),rz=-84,face=fx((0,dict(squint=.6,lookx=.3)),(.45,dict(wide=1,up=1,o=.6)),(.85,dict(wide=.6,smile=1.1,op=.4,up=1))))],cam=C((GX-7.6,-9.6,4.9),(GX-.2,-2.6,4.7),(GX-6.6,-8.6,4.9),(GX-.2,-2.5,4.85),40))
def joy(t,P=.86):
    p=(t/P+.30)%1;sm_=lambda x:(lambda q:q*q*(3-2*q))(min(1,max(0,x)));c=np.sin(np.pi*p/.40)**1.3 if p<.40 else 0.;x=(p-.40)/.60;u=4*x*(1-x) if p>=.40 else 0.;v=sm_((p-.24)/.32)*sm_((1.04-p)/.30);w=min(1,u*3)      # присед → прыжок звездой, руки ведут
    return full(dict(HU,hz=1.8*u-.60*c,rz=1.8*u+.16*v*w,lz=1.8*u+.16*v*w,rx=-.55-.75*v*w,lx=.55+.75*v*w,ry=.45*v*w,ly=.45*v*w,Rx=-1.6-.75*v,Lx=1.6+.75*v,Ry=-.5+.2*v,Ly=-.5+.2*v,Rz=3.2+3.0*v+1.4*u-.5*c,Lz=3.2+3.0*v+1.4*u-.5*c,np=-10*v+8*c,pit=14*c-4*v,ko=.25+.9*c,rol=5*sin(t*7)))
add("Выиграл",[("08",10,12)],set="gate",night=1,mood="happy",actors=[A("hero",joy,(GX,-7.6,.06),face=fx((0,dict(op=1.1,smile=1.1,up=1)),(.6,dict(blink=.9,smile=1.2,op=1.0))))],cam=C((GX+.6,-20.5,2.3),(GX,-5,5.6),(GX+.3,-18.6,2.3),(GX,-5,5.6),30))
star=lambda t:full(dict(HU,pit=-16,hpit=-16,Rx=-2.3,Ry=-.5,Rz=6.0+.35*sin(t*13),Lx=2.3,Ly=-.5,Lz=6.0+.35*sin(t*13+1),rx=-1.5,lx=1.5,ry=-.7,ly=-.7,rz=1.15+.35*sin(t*11),lz=1.15+.35*sin(t*11+2),np=2,ko=.5,rol=9*sin(t*5)))
add("Третий день",[("08",13,16)],pre=.10,set="party",actors=[A("timka",star,lambda t,D:(PX+.5*sin(t*3),1.2,5.2+3.0*abs(sin(t*2*np.pi/1.9))),rz=0,sc=1.06,face=LF)],cam=C((PX+.8,-18.6,4.2),(PX,2,10.4),(PX+.3,-16.9,4.3),(PX,2,10.4),26))
add("Без меня",[("08",17,18)],pre=.10,post=.30,set="gate",night=1,actors=[A("hero",breath(dict(DN,np=12,pit=5),.03,.7),(GX,-6.0,.06),face=fx((0,dict(up=.5,smile=.2)),(.30,dict(sad=1.4,lookz=-.7,squint=.2))))],cam=C((GX+.3,-14.6,4.7),(GX,-6,4.55),(GX+.2,-13.2,4.8),(GX,-6,4.7),40))
# ================================================================ 6. Монстр сидит
SITA=dict(Rx=-2.0,Ry=-2.0,Rz=2.3)
add("Сам пошёл",[("09",0,5)],pre=.14,set="gate",night=1,bag=1,actors=[mon(sit(),face=SADM,jaw=lambda t:.02),A("hero",walk(.62,.75),lambda t,D:(1.2,-47+4.4*t,.1),rz=180)],cam=C((3.6,-58,3.6),(0,-10,10.5),(3.2,-54.5,3.5),(0,-10,10.2),30))
add("Просто сидел",[("09",6,8)],set="gate",night=1,bag=1,actors=[mon(sit(),face=SADM,jaw=lambda t:.02),A("hero",breath(dict(DN,np=-14),.03,.7),(-4.2,-27,.1),rz=162)],cam=C((-1.0,-44,4.6),(0,-8,9.2),(-.8,-41.5,4.6),(0,-8,9.0),33))
HS=(0,-13.6,12.4)     # морда сидящего
sigh=lambda t:dict(sit()(t),np=16+5*max(0,sin(t*2.2)),nr=5*sin(t*.9),Rx=-.95+.42*np.cos(t*3.1),Ry=-2.25+.30*sin(t*3.1),Rz=.50)
add("Не танцевал",[("09",9,15)],set="gate",night=1,leaf=1,actors=[mon(sigh,face=fx((0,dict(SADM)),(1.0,dict(sad=1.4,blink=.75,lookz=-.8)),(1.7,dict(sad=1.4,squint=.15,lookz=.2,lookx=.4)),d_=.35),jaw=lambda t:.03+.05*max(0,sin(t*2.2)))],cam=C((4.4,-34,8.6),HS,(3.4,-31.5,9.0),HS,37))
pas=lambda ph:walk(.56,.75)
add("Никто не спросил",[("09",16,20)],set="gate",night=1,actors=[mon(sit(),face=SADM,jaw=lambda t:.02),A("local",pas(0),lambda t,D:(-9+7.0*t,-31,.1),rz=90,face=dict(lookx=-.9,squint=.4)),A("cop",pas(1),lambda t,D:(8.5-6.2*t,-33.4,.1),rz=-90,face=dict(squint=.5,smile=.4)),A("gran",walk(.7,.5),lambda t,D:(-13+5.4*t,-28.6,.1),rz=90,face=dict(lookx=.3))],cam=C((0,-47,3.0),(0,-10,8.0),(0,-46,3.0),(0,-10,8.0),33))
ask=seq((0,dict(DN,np=-20)),(.25,dict(Rx=-1.2,Ry=-1.2,Rz=3.6,Lx=1.2,Ly=-1.2,Lz=3.6)),(.6,dict(Rx=-1.6,Rz=3.9,Lx=1.6,Lz=3.9)),(1.0,dict(Rx=-1.1,Rz=3.5,Lx=1.1,Lz=3.5)),(3,dict()))
add("Попросил",[("10",0,2)],pre=.12,set="gate",night=1,bag=1,actors=[mon(lambda t:dict(sit()(t),np=20-8*min(1,t*1.2)),face=fx((0,SADM),(.7,dict(sad=1.1,lookz=-1,lookx=-.2,wide=.2))),jaw=lambda t:.02),A("hero",ask,(1.3,-21,.2),rz=188)],cam=C((4.8,-31.5,5.4),(0,-11,8.8),(4.2,-30,5.4),(0,-11,8.8),32))
add("Он молча",[("10",3,4)],set="gate",night=1,actors=[mon(lambda t:dict(sit()(t),np=24,nr=-10*min(1,t*2)),face=dict(sad=1.1,lookz=-1,lookx=-.3,squint=.3),jaw=lambda t:.02)],cam=C((2.4,-29,6.8),HS,(2.0,-27.4,7.2),HS,37))
# берёт за шкирку: правая лапа (экран слева) держит героя у шеи
GX_,GY_,GLO,GHI=-1.75,-2.85,2.42,3.95      # где держит: x, y, рука у земли, рука вверху
def grab(t0,t1,up,x=GX_,y=GY_):
    def g(t):
        u=(lambda q:q*q*(3-2*q))(min(1,max(0,(t-t0)/(t1-t0))));return dict(sit()(t),Rx=x,Ry=y+.10*sin(t*5),Rz=GLO+(up-GLO)*u+.05*sin(t*6),np=16-12*u,ny=-14*u,nr=-8*u)
    return g
HANG=dict(Rx=-1.6,Ry=-.2,Rz=2.4,Lx=1.6,Ly=-.2,Lz=2.4,hz=0,rz=.35,lz=.55,ko=.25,np=6)
hang=lambda t:full(dict(HANG,rz=.35+.3*sin(t*9),lz=.45+.3*sin(t*9+2.4),ry=-.3*sin(t*9),ly=.3*sin(t*9),rol=6*sin(t*5),Rz=2.5+.2*sin(t*8)))
add("За шкирку",[("10",5,8)],set="gate",night=1,bag=1,actors=[mon(grab(.02,.72,GHI),face=fx((0,dict(sad=.9,lookz=-.9,lookx=-.5)),(.6,dict(sad=.9,squint=.2,lookz=-.1,lookx=-.9))),jaw=lambda t:.03,grip=lambda t:1.),A("hero",lambda t:dict(hang(t),ny=-58*min(1,max(0,(t-.12)/.6))),rzf=lambda t,D:195-85*(lambda q:q*q*(3-2*q))(min(1,max(0,(t-.12)/.75)))+7*sin(t*5),face=fx((0,dict(wide=1,o=1,up=1)),(.7,dict(wide=1.1,sad=.8,grin=.9))),hang=1)],cam=C((-4.6,-39,6.6),(-2.2,-12,7.4),(-4.0,-37,7.4),(-2.2,-12,9.0),31))
PUT=(-1.6,-21.5,.2)
def putd(t0,t1):
    def g(t):
        u=(lambda q:q*q*(3-2*q))(min(1,max(0,(t-t0)/(t1-t0))));o=dict(sit()(t),Rx=GX_,Ry=GY_,Rz=GHI+(GLO-GHI)*u,np=4+14*u,ny=-14+4*u,nr=-6);b=(lambda q:q*q*(3-2*q))(min(1,max(0,(t-t1-.14)/.40)));o["Rz"]+=1.35*b;o["Ry"]+=1.1*b;o["Rx"]-=.35*b;return o
    return g
add("Развернул",[("10",9,12)],set="gate",night=1,bag=1,actors=[mon(putd(.10,.78),face=dict(sad=.8,lookz=-.9,lookx=-.8),jaw=lambda t:.03,grip=lambda t:1-min(1,max(0,(t-.98)/.3))),A("hero",mix(lambda t:dict(hang(t),ny=-50*max(0,1-t/.5)),lambda t:full(dict(DN,np=-2)),.70,.92),rzf=lambda t,D:124*(1-(lambda q:1-(1-q)**3*(1-2.2*q*0))(min(1,max(0,(t-.12)/.55))))-6,face=fx((0,dict(wide=1,sad=.6,o=.6)),(.95,dict(squint=.7,angry=.5,lookx=.7))),hang=.86)],cam=C((-1.0,-39,4.8),(-2.6,-14,7.4),(-1.4,-36.5,4.6),(-2.9,-14,6.6),31))
def twice(t):
    p=.52;q=t%p;u=(lambda v:v*v*(3-2*v))(min(1,q/(p*.42)) if q<p*.42 else 1-min(1,(q-p*.42)/(p*.42)));return dict(sit()(t),Rx=GX_,Ry=GY_,Rz=GLO+1.15*u,np=16-6*u,ny=-10,nr=-6)
add("Два раза",[("10",13,14)],post=.20,set="gate",night=1,bag=1,actors=[mon(twice,face=dict(sad=.7,squint=.3,lookz=-.8,lookx=-.8),jaw=lambda t:.03,grip=lambda t:1.),A("hero",shake(dict(HANG,rz=.2,lz=.3)),rzf=lambda t,D:360*min(2,(t/.52))+0,face=dict(wide=1.1,o=1,up=1),hang=1)],cam=C((-.6,-36,4.4),(-2.7,-14,6.8),(-.9,-34.6,4.4),(-2.8,-14,6.6),31))
# ================================================================ 7. Дуги героя
SHY=dict(DN,Rx=-.55,Ry=-1.15,Rz=2.9,Lx=.55,Ly=-1.15,Lz=2.9,np=14,pit=5)
add("Не умею",[("11",0,3)],pre=.10,set="gate",night=1,bag=1,actors=[A("hero",breath(SHY,.03,.8),(0,-18,.22),rz=180,face=fx((0,dict(sad=1.2,lookz=-.6,lookx=-.3)),(.9,dict(sad=1.3,lookz=.3,lookx=.2))))],street=1,cam=C((.5,-8.8,4.9),(0,-18,4.7),(.4,-10.0,4.9),(0,-18,4.75),38))
DG=.15
add("Тимкин",[("11",4,6)],post=.18,set="gate",night=1,spot=1,actors=[A("hero",seq((0,dict(DN,np=8)),(.5,dict(hz=-.1,np=6)),(.8,dict(Rx=-1.7,Lx=1.7,Rz=3.1,Lz=3.1,hz=.0,np=-8,pit=-4)),(1.1,dict(np=0,pit=0)),(3,dict())),(0,-18,.22),rz=180,face=fx((0,dict(sad=.7,blink=.3)),(.5,dict(blink=1)),(.85,dict(angry=.7,squint=.3))),blend=("dougie",DG,.25))],street=1,cam=C((-1.6,-4.4,2.6),(0,-18,3.8),(-1.4,-4.8,2.5),(0,-18,3.6),33))
FG=fx((0,dict(angry=.6,squint=.4)),(.7,dict(grin=.9,squint=.3)),(1.5,dict(smile=1.1,op=.5,up=.6)),(2.3,dict(squint=.7,smile=1,brL=.8)),(3.1,dict(winkL=1,grin=1,brR=1)),(3.7,dict(op=.7,smile=1.1)))
mdance("я","dougie",DG,4.45,"hero",orb((0,-18,0),173,13.4,2.4,3.5,11.8,2.5,3.3,33,dphi=1.055),FG,rz=180,set="gate",night=1,spot=1,street=1)
# ================================================================ 8. Монстр узнал танец
add("Замер",[("12",0,1)],pre=.12,post=.20,noblink=1,set="gate",night=1,actors=[mon(lambda t:dict(sit()(t),np=8,pit=20),face=fx((0,dict(sad=.8,lookz=-.3)),(.35,dict(wide=1.1,up=1.2,pup=.15,lookz=-.35))),jaw=lambda t:.03+.22*min(1,max(0,t-.35)*4))],cam=C((1.2,-29,10.4),(0,-13.2,13.2),(.9,-26.6,10.8),(0,-13.2,13.4),38))
CT=orb((0,-18,0),173,12.6,2.4,3.6,11.6,2.5,3.5,33,dphi=1.03)
MT=1.30
add("Уже видел: я",dur=.42,set="gate",night=1,spot=1,street=1,song=("dougie",MT,-7),actors=[A("hero",mc=mc("dougie",MT),rz=180,face=dict(smile=1,squint=.3))],cam=CT)
add("Уже видел: Тимка",[("12",2,6,-.40)],pre=0,post=.05,set="gate",night=1,spot=1,street=1,actors=[A("timka",mc=mc("dougie",MT+13/30),rz=180,sc=1.06,face=fx((0,dict(grin=1,squint=.4)),(.7,dict(op=.8,smile=1.1,up=.8))))],cam=CT,song=("dougie",MT+13/30,-7),flash=1)
add("Один раз",[("12",7,8)],pre=.06,post=.18,noblink=1,set="gate",night=1,actors=[mon(lambda t:dict(sit()(t),np=8,pit=20,hz=-2.02),face=dict(wide=.7,up=.7,pup=1.0,lookz=-.1),jaw=lambda t:.06),A("timka",mc=mc("dougie",MT+43/30),rz=0,sc=.115,face=dict(smile=1),eyepos=1)],eyecam=1,song=("dougie",MT+43/30,-13,700),cam=C((0,-24,13),(0,-14,13),(0,-24,13),(0,-14,13),50))
OG=(-11.8,-9.5,0)
push=seq((0,dict(LO,yaw=-20,Lx=2.0,Ly=-1.6,Lz=4.2)),(.35,dict(yaw=-26,Lx=1.9,Ly=-2.0,Lz=4.4,pit=8)),(1.2,dict(yaw=-4,Lx=2.6,Ly=-2.9,Lz=4.6,pit=18)),(3,dict()))
OW=T
add("Открыл ворота",[("12",9,12)],pre=.10,post=.42,set="gate",night=1,dawnlight=1,bag=1,door=(0,104,.35,1.85),actors=[mon(push,OG,rz=168,face=dict(sad=.6,lookz=-.4),jaw=lambda t:.04),A("hero",breath(dict(DN,np=-10),.03,.8),(1.6,-20.5,.2),rz=180)],cam=C((3.6,-37,4.4),(0,0,9.4),(3.0,-33.5,4.2),(0,2,9.0),29),song=("dougie",1.17,-15,420))
# ================================================================ 9. Луг: Тимка танцует для горы
TM=(MUD[0],MUD[1],.22)
WAIT=fx((0,dict(wide=.9,sad=1.2,grin=.7)),(.7,dict(sad=1.3,o=.6,wide=.6)),(1.5,dict(sad=1.2,squint=.6,grin=.9)),(2.2,dict(wide=1,sad=1.2,lookz=.9)))
run=walk(.42,1.05,0,dict(DN,pit=10,np=-6))
MW=T;SM=2.80      # музыка в начале луга
add("Прямо там",[("13",0,3)],pre=.08,set="out",dawn=1,bag=1,actors=[A("hero",run,lambda t,D:(1.9,7.0+5.6*t,.05),rz=180),A("timka",mc=mc("dougie",SM),loc=TM,rz=180,sc=1.06)],lid=[(0,0)],cam=C((-2.4,-2.6,4.8),(0,38,10.5),(-1.6,1.6,4.6),(0,38,10.8),29),song=("dougie",SM,-13))
add("Ноги",[("13",4,6)],set="out",dawn=1,dust=1,actors=[A("timka",mc=mc("dougie",SM+T-MW),loc=TM,rz=180,sc=1.06)],cam=C((3.3,32.4,1.9),(0,38,.50),(2.7,32.9,1.7),(0,38,.55),33),song=("dougie",SM+T-MW,-10))
add("Не праздновал",[("13",7,10)],post=.10,set="out",dawn=1,sweat=1,actors=[A("timka",mc=mc("dougie2",max(0,SM+T-MW-5.5)),loc=TM,rz=180,sc=1.06,face=WAIT)],cam=C((.5,46.0,5.0),(0,38,4.9),(.3,45.0,5.1),(0,38,5.05),36),song=("dougie2",max(0,SM+T-MW-5.5),-10))
mdance("Тимка на лугу","dougie2",SM+T-MW-5.5,3.0,"timka",orb((0,38,0),186,13.6,2.3,3.6,12.6,2.4,3.5,33,dphi=.985),WAIT,loc=TM,rz=180,set="out",dawn=1,sweat=1,dust=1)
add("Не гора",[("14",0,5)],pre=.16,post=.35,set="out",dawn=1,actors=[A("timka",mc=mc("dougie2",SM+T-MW-5.5),loc=TM,rz=180,sc=1.06)],lid=[(0,0),(1.02,0),(1.30,34),(1.55,29)],eyek=[(0,0,-14,1),(1.4,0,-14,1.0),(1.6,0,-20,.8)],rocks=1.02,cam=C((-5.4,24,2.2),(0,92,31),(-4.6,26,2.4),(0,92,33),27))
add("Она спит",[("14",6,12)],set="out",dawn=1,actors=[A("timka",mc=mc("dougie",.9),loc=TM,rz=180,sc=1.06)],lid=[(0,29),(.4,30),(1.9,9),(3,7)],eyek=[(0,0,-20,.8),(2,0,-22,1.15)],cam=C((3.2,29.5,3.2),(0,60,11.5),(2.6,31,3.3),(0,60,11.8),25))
add("Делал монстр",[("14",13,17)],set="gate",crowd=0,air=1,actors=[mon(None,mc=mc("huss",7.9),jaw=lambda t:.3,face=dict(squint=.4,smile=1))],lid=[(0,12),(3,8)],eyek=[(0,0,-20,1.1)],cam=C((12,-76,51),(0,30,20.5),(8,-70,50),(0,32,21.5),30))
fall=seq((0,dict(LO,np=6)),(.3,dict(Rx=-1.4,Ry=-2.4,Rz=4.6,Lx=1.4,Ly=-2.4,Lz=4.6,pit=24,np=24)),(.75,dict(SIT)),(3,dict()))
add("Победил",[("14",18,20)],set="gate",night=1,spot=1,actors=[mon(fall,face=fx((0,dict(wide=1,up=1)),(.4,dict(sad=1.3,wide=.4)),(1.0,dict(SADM))),jaw=lambda t:.35*max(0,1-t)),A("timka",mc=mc("dougie",3.05),sc=1.06,face=dict(grin=1.1,squint=.3))],cam=C((2.4,-33,2.0),(0,-13,7.2),(1.9,-31.4,2.1),(0,-13,6.8),27))
add("Его работа",[("14",21,24)],post=.12,set="out",dawn=1,dust=1,actors=[A("timka",mc=mc("dougie",.3),loc=TM,rz=180,sc=1.06)],lid=[(0,7)],eyek=[(0,0,-24,1.1)],cam=C((1.5,27,30),(0,38.2,0),(3.0,24,37),(0,38.2,0),34))
# ================================================================ 10. Финал
yell=seq((0,dict(DN,Rx=-.75,Ry=-1.35,Rz=4.35,Lx=.75,Ly=-1.35,Lz=4.35,pit=4,np=-4)),(.10,dict(pit=16,np=-12,hz=-.1)),(.5,dict(pit=12)),(3,dict()))
HY=(1.9,19,.05)
add("Тимка!",[("15",0,0)],pre=.05,post=.30,set="out",dawn=1,bag=1,back=1,actors=[A("hero",yell,HY,rz=180,face=fx((0,dict(op=1.2,up=.8,wide=.3)),(.55,dict(op=.9,wide=.6,sad=.5))))],cam=C((2.6,28.6,4.7),(1.9,19,4.6),(2.4,27.2,4.7),(1.9,19,4.7),36))
add("Обернулся",[("15",1,2)],set="out",dawn=1,sweat=1,actors=[A("timka",breath(dict(DN,Rx=-1.7,Rz=3.2,Lx=1.7,Lz=3.2,hz=-.10,ko=.4),.09,1.7),TM,sc=1.06,rzf=lambda t,D:180-158*(lambda q:q*q*(3-2*q))(min(1,max(0,(t-.18)/.55))),face=fx((0,dict(sad=1,wide=.5)),(.45,dict(wide=1,up=1,o=.5)),(.8,dict(smile=1.2,op=.6,up=1,sad=.4))),blend=("dougie",2.2,-.55))],cam=C((1.4,28.4,4.4),(0,38,4.5),(1.1,29.6,4.5),(0,38,4.6),37))
stop=seq((0,dict(DN,Rx=-1.7,Rz=3.2,Lx=1.7,Lz=3.2,hz=-.10)),(.35,dict(Rx=-1.45,Rz=2.6,Lx=1.45,Lz=2.6,hz=0)),(.5,dict(hz=-.03)),(3,dict()))
add("Остановился",[("15",3,4)],pre=.10,post=.62,set="out",dawn=1,actors=[A("timka",stop,TM,rz=16,sc=1.06,face=fx((0,dict(smile=1.1,op=.3,up=.6)),(1.1,dict(smile=.9)),(1.35,dict(wide=1,lookx=-.6,o=.5))))],lid=[(0,6),(1.42,6),(1.56,46),(1.75,42)],eyek=[(0,0,-20,1.1),(1.45,0,-20,1.1),(1.6,0,-24,.55)],cam=C((0,24.5,2.6),(0,60,14.8),(0,25.6,2.6),(0,60,15.0),25),sfx="silence")
add("Глаз",dur=.95,set="out",dawn=1,actors=[],lid=[(0,40),(.12,52),(3,50)],eyek=[(0,9,6,1.0),(.28,9,6,1.0),(.42,0,-17,.42),(3,0,-17,.36)],quake=1,cam=C((0,61,20),(0,95,34.6),(0,65.5,22),(0,95,34.8),30),sfx="eye")
add("Танцуйте",[("16",0,1)],pre=.18,post=.55,set="out",dawn=1,back=1,quake=.6,shade=1,actors=[A("hero",breath(dict(DN,Rx=-1.0,Ry=-1.0,Rz=3.4,Lx=1.0,Ly=-1.0,Lz=3.4,np=4),.03,3.2),HY,rz=180,face=fx((0,dict(wide=1.3,sad=1.0,lookz=.9,o=.4)),(.85,dict(wide=1.2,sad=1.1,lookz=.05,op=.35)),(1.35,dict(wide=1.2,sad=1.1,op=.7)),(1.9,dict(wide=1.3,sad=1.2,grin=.7))))],cam=C((2.2,27.4,4.6),(1.9,19,4.65),(2.05,25.0,4.75),(1.9,19,4.8),38))
END=T
# ================================================================ сборка
_MC={}
def mc_seq(clip,D,key,t0,n,opt):
    k=(clip,key,tuple(sorted(opt.items())))
    if k not in _MC:
        H=MCF[clip];L=float(H["T"][-1]);_MC[k]=R.clip(H,D,0,L,**opt)
    P=_MC[k];i0=int(round(t0*FPS));return [P[min(len(P)-1,max(0,i0+i))] for i in range(n)]
def blendp(a,b,w):
    o={}
    for k in a:
        M=(1-w)*a[k][1]+w*b[k][1];U,_,Vt=np.linalg.svd(M);Q=U@Vt
        if np.linalg.det(Q)<0:U[:,-1]*=-1;Q=U@Vt
        o[k]=((1-w)*a[k][0]+w*b[k][0],Q,(1-w)*a[k][2]+w*b[k][2])
    return o
if __name__=="__main__":
    DM=dict(monster=d.D_MON);out=[]
    for s in shots:
        o={k:v for k,v in s.items() if k!="actors"};o["actors"]=[];n=s["n"];t=np.arange(n)/FPS;mpose=None
        for a in s["actors"]:
            who=a["who"];D=DM.get(who,d.D_H);key="m" if who=="monster" else "h"
            if a.get("mc"):po=mc_seq(a["mc"]["clip"],D,key,a["mc"]["t0"],n,a["mc"]["opt"])
            else:
                po=d.solve_seq(a["pose"],D,t)
                for b in po[0]:
                    Rm=[p[b][1] for p in po]
                    for _ in range(2):
                        v=[np.degrees(np.arccos(np.clip((np.trace(Rm[i+1].T@Rm[i])-1)/2,-1,1))) for i in range(len(Rm)-1)];hot={j for i in range(1,len(v)-1) if v[i]>45 and v[i]>2*max(v[i-1],v[i+1]) for j in(i,i+1)};N=list(Rm)
                        for j in hot:
                            M=.5*Rm[j]+.25*(Rm[max(0,j-1)]+Rm[min(len(Rm)-1,j+1)]);U,_s,Vt=np.linalg.svd(M);Q=U@Vt
                            if np.linalg.det(Q)<0:U[:,-1]*=-1;Q=U@Vt
                            N[j]=Q
                        Rm=N
                    for p,q in zip(po,Rm):p[b]=(p[b][0],q,p[b][2])
            if a.get("blend"):
                clip,t1,w=a["blend"]
                if w>0:      # в конце плана перетекает в танец
                    m=int(w*FPS);B=mc_seq(clip,D,key,t1,1,{})[0];po=[blendp(p,B,(lambda u:u*u*(3-2*u))(max(0,(i-(n-m))/m))) for i,p in enumerate(po)]
                else:        # начинает танцем и выходит из него
                    m=int(-w*FPS);B=mc_seq(clip,D,key,t1,n,{});po=[blendp(B[i],p,(lambda u:u*u*(3-2*u))(min(1,i/m))) for i,p in enumerate(po)]
            loc=[tuple(a["loc"](x,s["dur"])) if callable(a["loc"]) else tuple(a["loc"]) for x in t];rzv=[a["rzf"](x,s["dur"]) if "rzf" in a else a["rz"]+(a.get("spin",0)*x) for x in t]
            if a.get("grip"):          # кисть согнута: когти вниз
                for i,x in enumerate(t):
                    w=a["grip"](x)
                    if w>0:
                        P_,R_,k_=po[i]["hdR"];U,_s,Vt=np.linalg.svd((1-w)*R_+w*np.eye(3));Q=U@Vt
                        if np.linalg.det(Q)<0:U[:,-1]*=-1;Q=U@Vt
                        po[i]["hdR"]=(P_,Q,k_)
            if who=="monster":mpose=(po,loc,a["rz"])
            if a.get("hang"):          # висит в лапе монстра
                hp=[np.array(q["hdR"][0])*MZ+np.array(l) for q,l in zip(mpose[0],mpose[1])];h_=a["hang"];L2=[]
                for i,x in enumerate(t):
                    p=hp[i]+np.array([0,-1.0,-3.55]);z=max(.22,p[2]-4.95*a["sc"]);r_=rad(rzv[i]);L2.append((float(p[0]+.52*sin(r_)),float(p[1]-.52*np.cos(r_)),float(z)))
                if h_!=1:
                    k=int(h_*FPS);L2=[L2[i] if i<=k else (L2[k][0],L2[k][1],.22+(L2[k][2]-.22)*max(0,1-(i-k)/3)) for i in range(n)]
                loc=L2
            jaw=a.get("jaw");jaw=[float(jaw(x)) for x in t] if callable(jaw) else None
            if who=="monster" and jaw is None:jaw=[.25+.25*abs(sin(x*2*np.pi/.88)) for x in t]
            FA=face_anim(a.get("face"),po,t,s["f0"]*7+sum(map(ord,who)),who=="monster")
            if s.get("noblink"):FA["blink"]=FA["blink"]*0
            o["actors"].append(dict(who=who,poses=po,loc=loc,rz=rzv,sc=a["sc"],jaw=jaw,face=FA,eyepos=a.get("eyepos")))
        out.append(o)
    pickle.dump(dict(shots=out,DIM=dict(DM,human=d.D_H),end=round(END*FPS)),open("ep.pkl","wb"))
    json.dump(dict(fps=FPS,end=END,frames=round(END*FPS),sp=SP,voice=voice,shots=[{k:s.get(k) for k in("name","f0","n","t","dur","sfx","drop","dance","song","voend","slot","slot2","thump","door","quake","lid","set","night","rocks")} for s in shots]),open("ep.json","w"),ensure_ascii=False,indent=1,default=float)
    print("END",round(END,2),round(END*FPS),"планов",len(shots));"-v" in sys.argv and [print(f'{s["t"]:6.2f} {s["dur"]:5.2f} {s["name"]}') for s in shots]
