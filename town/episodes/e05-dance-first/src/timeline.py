"""Хронометраж: озвучка → планы → клипы актёров и камеры. Пишет ep.pkl для Blender и ep.json для звука и титров."""
import json,pickle,subprocess,os,numpy as np
import dances as d
VO="/home/claude/tiktok-farm/creatives/town-e05-dance-first/voice/";SP=1.15;FPS=30
W={f:json.load(open(VO+f"{f}.json"))["words"] for f in("01","02","03","04","05","06","07","08","09")}
voice=[];shots=[];T=0.
def add(name,vo=None,pre=.05,post=.10,dur=None,clip=None,**k):
    """vo: список (файл, слово_с, слово_по, пауза перед)"""
    global T
    t=T+pre
    for f,a,b,gap in vo or []:
        w=W[f][a:b+1];s=w[0]["startMs"]/1000;e=w[-1]["endMs"]/1000;t+=gap
        voice.append(dict(at=t,file=f,s=max(0,s-.04),e=e+.05,words=[dict(t=x["text"],a=t+(x["startMs"]/1000-s)/SP,b=t+(x["endMs"]/1000-s)/SP) for x in w]));t+=(e-s)/SP
    D=(t+post-T) if dur is None else dur
    if clip: D=d.SPAN[clip][1]-d.SPAN[clip][0]
    n=max(4,round(D*FPS));a=round(T*FPS);k.update(name=name,f0=a+1,n=n,t=a/FPS,dur=n/FPS,clip=clip,voend=t-T);shots.append(k);T=(a+n)/FPS
def seq(*k): return track_(k)
def track_(k): return d.track(list(k))
HU=dict(Rx=-1.75,Ry=-.3,Rz=6.3,Lx=1.75,Ly=-.3,Lz=6.3)          # руки вверх
DN=dict(Rx=-1.45,Ry=-.1,Rz=2.57,Lx=1.45,Ly=-.1,Lz=2.57)
def breath(base,hz=.035,f=1.1,**w):
    b=dict(base)
    def g(t):
        o=dict(d.BASE);o.update(b);o["hyaw"]=.55*o["yaw"];o["hpit"]=.35*o["pit"];o["hrol"]=-.25*o["rol"];q=np.sin(t*2*np.pi*f);o["hz"]+=hz*q-hz
        for h in("Rz","Lz"):o[h]+=hz*2*np.sin(t*2*np.pi*f-.7)
        o["hx"]+=.05*np.sin(t*1.9);o["nr"]+=3.2*np.sin(t*1.5+.6);o["rol"]+=1.6*np.sin(t*1.9-.5)
        return o
    return g
shake=lambda base:breath(base,.05,5)
# монстр в позе: нависает
def fx(*K,d_=.16):
    """мимика по ключам: (время, {форма: сила}); переход с лёгким перелётом"""
    def g(t):
        cur={}
        for i,(a,e) in enumerate(K):
            if i==0:cur=dict(e);continue
            if t<a:break
            u=min(1,(t-a)/d_);w=1 if u>=1 else 1+2.2*(u-1)**3+1.2*(u-1)**2
            cur={k:cur.get(k,0)*(1-w)+e.get(k,0)*w for k in {*cur,*e}}
        return cur
    return g
GULP=fx((0,dict(wide=.5,pup=1)),(.75,dict(squint=1,smile=.6)),(1.25,dict(blink=1,up=.4)),(1.6,dict(squint=.4,pup=.3)))
LO=dict(pit=16,np=22,Rx=-2.4,Ry=-.6,Rz=2.6,Lx=2.4,Ly=-.6,Lz=2.6,rx=-.9,lx=.9,ko=.5,hz=-.12)
mon_idle=breath(LO,.05,.45)
mon_up=seq((0,dict(LO,Rz=3)),(.35,dict(Rx=-3.3,Ry=-.3,Rz=6.6,Lx=3.3,Ly=-.3,Lz=6.6,pit=4,np=16,hz=0)),(1.2,dict(Rx=-3.5,Rz=6.9,Lx=3.5,Lz=6.9,rol=4)),(2.2,dict(rol=-4)))
# сцена: танцор в (0,0); арка y=9, ратуша y=20, монстр y=36 масштаб 8
MZ=7.3;MP=(0,36,0);HEAD=(0,36-1.6*MZ*.9,6.80*MZ)   # монстр выше на 11% и уже на 9%: длиннее, а не просто крупнее
def mon(p=mon_idle,loc=MP,rz=0,jaw=None,look=None,**k): return dict(who="monster",loc=loc,rz=rz,sc=MZ,pose=p,jaw=jaw or(lambda t:.12+.06*np.sin(t*4)),**k)
def A(who,p,loc=(0,0,.12),rz=0,sc=1,face=None,**k): return dict(who=who,pose=p,loc=loc,rz=rz,sc=sc,face=face or {},**k)
def dance(who,slow=1): a=d.SPAN[who][0];return lambda t:d.CLIPS[who](a+t)
def claw(tip,frm,t0=0,t1=.35,hold=.06): return dict(tip=tip,frm=frm,t0=t0,t1=t1,hold=hold)
C=lambda p0,l0,p1,l1,f0=35,f1=None,**k:dict(p0=p0,l0=l0,p1=p1,l1=l1,f0=f0,f1=f1 or f0,**k)
bg=mon()
# 1. хук: город сверху, монстр танцует
def m1(t): return d.CLIPS["monster"](t*.66/1.18 if t<1.18 else .66+(t-1.18))
D1=1.18+3.19
add("Хук",[("01",0,2,0)],pre=.02,dur=D1,aerial=1,actors=[dict(mon(m1,(0,6,0)),jaw=lambda t:.25+.2*abs(np.sin(t*5.6)))],cam=C((0,-118,58),(0,6,25),(0,-88,46),(0,6,23),30,30,ease=1.18/D1),drop=("monster",1.18))
add("Монстр первым",[("02",0,2,0)],post=.05,actors=[mon(mon_up)],crowd=1,cam=C((1.5,-31,1.6),(0,20,21),(0.5,-27,1.9),(0,22,24),21))
P=dict(DN,Rx=-1.0,Ry=-1.0,Rz=4.4,Lx=1.0,Ly=-1.0,Lz=4.4,pit=-8,np=-22)
add("Коготь",[("02",3,9,0)],actors=[bg,A("local",shake(dict(DN,np=-24,Rx=-1.9,Rz=3.6,Lx=1.9,Lz=3.6)),(0.2,-12.6,0),rz=180,face=dict(wide=1,op=.5,sad=.6))],crowd=3,claw=claw((0.4,-10.6,7.7),(5,8,28),.1,.75),cam=C((-2.6,-22,2.2),(.6,0,10.5),(-1.6,-20.4,2.4),(.5,0,9),24))
bad=seq(*[(i*.22,dict(Rx=-2.4,Rz=5.6 if i%2 else 3.0,Ry=-.4,Lx=2.4,Ly=-.4,Lz=3.0 if i%2 else 5.6,rol=9*(-1)**i,hz=-.28*(i%2),yaw=10*(-1)**i,ko=.6)) for i in range(12)])
add("Не перетанцуешь",[("02",10,12,0)],post=.02,actors=[bg,A("local",bad,face=fx((0,dict(wide=.7,sad=.8,grin=.9)),(.45,dict(wide=1,sad=1,o=1)),(.85,dict(sad=1,grin=1,squint=.3))))],cam=C((0,-12,3.2),(0,4,4.6),(0,-10.6,3.2),(0,4,4.5),28))
fly=lambda who,rz=0:A(who,shake(dict(HU,rol=25,ko=.7,rz=.4,lz=.9)),lambda t,D:(2.4*(1-min(1,t/(D*.62))),HEAD[1]-7+9.0*min(1,t/(D*.62))**2,HEAD[2]-15*(1-min(1,t/(D*.62)))**1.5-7.0),face=dict(wide=1,op=1),hide_at=.66,sc=1.15,spin=1)
gulp=lambda t,D:(.70 if t<D*.60 else max(0,.70-(t-D*.60)*9))+(0.25*max(0,np.sin((t-D*.72)*22)) if t>D*.72 else 0)
face_cam=lambda dx=0,z=0,y=-25:C((dx*1.0,HEAD[1]+y,HEAD[2]-6+z),(0,HEAD[1],HEAD[2]-.6),(dx*.7,HEAD[1]+y+3.5,HEAD[2]-5+z),(0,HEAD[1],HEAD[2]-.2),34)
face_pose=lambda **k:breath(dict(LO,pit=10,np=12,**k),.04,.8)
add("Ужин",[("02",14,15,0)],post=.28,actors=[dict(mon(lambda t:dict(face_pose()(t),np=-8+18*min(1,max(0,t-.62)*6)),face=GULP),jawD=gulp),fly("local")],cam=face_cam(3),sfx="gulp",flakes=0)
def call(who,vo,pose,faceo,x=0,y=-1.5,cam=None,post=.10,extra=(),**k):
    add("Коготь: "+who,vo,post=post,actors=[bg,A(who,pose,(x,y,.12),face=faceo)]+list(extra),claw=claw((x+.7,y-1.6,8.1),(6,14,24),0,.32),cam=cam or C((-1.8,-13.3,1.3),(.3,3,8.5),(-1.5,-12.0,1.4),(.3,3,8.4),21.5),**k)
def orb(phi,d0,z0,tz0,d1,z1,tz1,f,dx=0):
    a,b=np.radians(phi),np.radians(phi*.90);q=lambda a,d,z:(d*np.sin(a)+dx*np.cos(a),-d*np.cos(a)+dx*np.sin(a),z)
    return C(q(a,d0,z0),(0,0,tz0),q(b,d1,z1),(0,0,tz1),f)
def dn(who,name,cam,faceo,drop=True,rz=0,**k): add("Танец: "+name,clip=who,actors=[bg,A(who,dance(who),rz=rz,face=faceo)],cam=cam,drop=(who,0),**k)
call("surgeon",[("03",0,2,0)],shake(dict(HU,np=-10)),fx((0,dict(sad=.6,lookx=-.7)),(.32,dict(wide=1,o=1,up=1)),(.8,dict(wide=.8,sad=1,grin=.8))),extra=[A("gran",shake(dict(DN,np=-15)),(4.6,2,.12),face=fx((0,dict(o=.6)),(.35,dict(wide=.8,op=.8,up=1))))])
dn("surgeon","хирург",orb(4,13.2,2.6,3.3,12.4,2.4,2.9,33),fx((0,dict(angry=.8,squint=.5,smile=-.2)),(.95,dict(angry=.5,grin=1)),(1.9,dict(smile=1,brR=1,op=.4)),(2.7,dict(winkL=1,smile=1.1,brR=1)),(3.15,dict(grin=1,angry=.6))))
nod=lambda t:dict(face_pose()(t),np=12+13*max(0,np.sin(t*9))) 
add("Зачёт",[("04",0,0,0)],actors=[dict(mon(nod,face=fx((0,dict(squint=.6)),(.25,dict(up=1,pup=.7,wide=.3)))),jaw=lambda t:.35)],cam=face_cam(-4,1))
slip=seq((0,dict(DN,Rx=-2.3,Rz=4.4,Lx=2.3,Lz=4.4)),(.22,dict(hz=-.25,rol=8,ko=.6,Rz=5.4)),(.44,dict(rol=-8,Rz=3.6,Lz=5.4)),(.66,dict(rol=8,hz=-.1,Rz=5.4,Lz=3.6)),(.95,dict(rol=-4,Rx=-2.5,Lx=2.5,Rz=5,Lz=5,hz=0)),
 (1.15,dict(pit=-35,hpit=-25,rz=1.2,ry=-1.6,lz=.9,ly=-1.4,hz=.25,Rx=-2.6,Rz=6,Lx=2.6,Lz=6,Ry=0,Ly=0,np=10)),(1.38,dict(pit=-84,hpit=-80,hz=-1.6,hy=.6,rz=2.4,ry=-2.0,lz=2.2,ly=-2.1,Rx=-2.7,Ry=2.2,Rz=1.4,Lx=2.7,Ly=2.2,Lz=1.4)),(1.52,dict(pit=-90,hpit=-90,hz=-2.2,rz=1.8,ry=-2.2,lz=1.2,ly=-2.5,Rz=.45,Lz=.45)),(1.66,dict(hz=-2.0,rz=1.3)),(1.85,dict(hz=-2.22,rz=.3,ry=-2.6,lz=.25,ly=-2.7)),(4,dict()))
add("Петрович",[("04",1,3,0)],post=.12,actors=[bg,A("cop",slip,face=fx((0,dict(grin=.9,angry=.5)),(.45,dict(smile=1,squint=.5)),(1.08,dict(wide=1,op=1,sad=.9,up=1),),(1.50,dict(blink=1,grin=1,sad=.6)),(1.95,dict(o=.7,sad=1,wide=.6))))],cam=C((1.5,-13.5,2.6),(0,2,3.2),(1.0,-11.8,2.6),(0,2,2.5),27),sfx="slip",sfxt=1.42)
add("Минус Петрович",[("04",4,5,0)],post=.12,actors=[bg],cap=("cop",.0),claw=claw((.9,.2,2.2),(3,3,16),.25,.65),cam=C((-3,-9,2.6),(0,2,1.2),(-2.4,-7.6,2.2),(0,1.2,.9),32))
flex=dict(Rx=-2.0,Ry=-.3,Rz=5.9,Lx=2.0,Ly=-.3,Lz=5.9,Rex=-2.6,Rey=-.2,Rez=4.6,Lex=2.6,Ley=-.2,Lez=4.6,ew=1,np=-6)
call("body",[("04",6,8,0)],breath(flex,.05,2.2),fx((0,dict(grin=.8,angry=.5)),(.35,dict(grin=1,brL=1,squint=.4)),(.7,dict(grin=1,brR=1,squint=.4))))
dn("body","качок",orb(-20,11.4,1.5,3.7,10.6,1.7,3.6,32),fx((0,dict(grin=1,angry=.6)),(.7,dict(o=1,brL=1,squint=.5)),(1.25,dict(o=1,brR=1,squint=.5)),(1.8,dict(grin=1.1,up=.6)),(2.6,dict(winkR=1,grin=1.1,brL=1)),(3.05,dict(op=.8,smile=1,angry=.3))),rz=-6)
tilt=lambda t:dict(face_pose()(t),nr=14*np.sin(min(1,t/.7)*np.pi*.5),np=10+14*max(0,np.sin((t-1.1)*8))*(t>1.1))
add("Десять из десяти",[("05",0,5,0)],actors=[dict(mon(tilt,face=fx((0,dict(squint=.8,angry=.4)),(.55,dict(brL=1.2,squint=.3)),(1.05,dict(pup=1.1,up=1,wide=.7)))),jaw=lambda t:.15+.5*(t>1.05))],cam=face_cam(4,0,-27))
call("dog",[("05",6,8,0)],breath(dict(DN,Rz=1.7,Lz=1.7,np=-14),.04,2.6),fx((0,dict(tongue=.6,smile=.6)),(.35,dict(up=1,wide=1,sad=.4))),cam=C((-1.7,-11.6,1.0),(.3,3,8.1),(-1.4,-10.4,1.1),(.3,3,7.9),21.5))
dn("dog","пёс",orb(14,11.6,2.2,2.75,10.6,2.1,2.6,34),fx((0,dict(smile=1,tongue=.7)),(1.1,dict(squint=.8,smile=1,grin=.6)),(2.0,dict(brL=1,winkR=1,tongue=1)),(2.7,dict(wide=.8,op=.9,up=1)),(3.6,dict(squint=.7,angry=.5,smile=1)),(4.2,dict(smile=1,tongue=1.2,up=.6))),rz=10)
call("gran",[("06",0,2,0)],shake(dict(DN,np=-12)),fx((0,dict(squint=.7)),(.3,dict(wide=1,o=1.1,up=1))))
dn("gran","бабуля",orb(-62,12.6,2.4,3.35,11.6,2.3,3.2,33),fx((0,dict(o=.9,up=1)),(.8,dict(smile=1.1,squint=.5)),(1.7,dict(tongue=1,smile=.9,brL=1)),(2.6,dict(angry=.9,grin=1)),(3.5,dict(op=.9,smile=1,up=1)),(4.3,dict(winkL=1,smile=1.2))),rz=-58)
wob=seq((0,dict(DN,Rx=-2.3,Rz=4.6,Lx=2.3,Lz=4.6)),(.25,dict(rol=12,hx=.25,Rz=5.6,Lz=3.6)),(.5,dict(rol=-14,hx=-.3,hz=-.3,Rz=3.5,Lz=5.8,ko=.7)),(.72,dict(rol=16,hx=.35,hz=-.6,Rz=5.8,Lz=3.4)),(1.0,dict(rol=24,hx=.5,hz=-1.2,Rz=6,Lz=2.6,ko=1.3)),(3,dict()))
add("Колено",[("07",0,1,0)],actors=[bg,A("gran",wob,face=fx((0,dict(smile=1,op=.4)),(.40,dict(wide=1.1,o=1.2,up=1)),(.75,dict(wide=.8,op=1,sad=1.2))))],cam=C((1.8,-11,2.4),(0,2,3.2),(1.4,-9.4,2.5),(.2,2,2.9),29),sfx="crack",sfxt=.42)
add("Ням",[("07",2,2,.12)],pre=.25,post=.30,actors=[dict(mon(lambda t:dict(face_pose()(t),np=-8+18*min(1,max(0,t-.62)*6)),face=GULP),jawD=gulp),fly("gran")],cam=face_cam(-3),sfx="gulp")
hold=dict(DN,Rx=-.45,Ry=-1.15,Rz=3.25,Lx=.45,Ly=-1.15,Lz=3.25,np=24)
add("Бабуля",[("07",3,3,0)],post=.25,actors=[bg,A("hero",breath(hold,.03,.7),(0,-2,.12),face=fx((0,dict(sad=.7,lookz=-.9)),(.3,dict(sad=1.3,lookz=-1,squint=.35))))],visor=1,cam=C((0,-9.8,4.4),(0,0,3.7),(0,-9.0,4.6),(0,0,3.8),33))
think=seq((0,dict(DN,np=14)),(.55,dict(np=14)),(.75,dict(np=-4,yaw=-6,Rx=-.35,Ry=-1.05,Rz=4.35)),(3,dict(yaw=-9)))
add("Дошло",[("07",4,8,0)],actors=[bg,A("hero",think,(0,-2,.12),face=fx((0,dict(sad=.9,lookz=-.8)),(.6,dict(wide=.6,up=1,lookx=-.7,o=.4)),(1.25,dict(angry=1,squint=.4,lookx=.2))))],cam=C((1.3,-7.8,5.2),(-.45,0,5.1),(.9,-6.7,5.3),(-.35,0,5.3),35))
scan=lambda t:dict(face_pose()(t),ny=26*np.sin(t*3.1),nr=8*np.sin(t*3.1+.5))
add("Не наугад",[("07",9,12,0)],actors=[mon(scan,jaw=lambda t:.1,face=lambda t:dict(squint=.7,angry=.6,lookx=.9*np.sin(t*3.1+.5)))],cam=face_cam(0,2,-23))
film=dict(DN,Rx=-1.15,Ry=-1.75,Rz=4.75,Lx=1.9,Lz=5.0,Ly=-.3,np=-6)
add("Снимает",[("07",13,20,0)],post=.02,actors=[bg,A("courier",breath(film,.05,2.4),(0,-1.5,.12),face=fx((0,dict(smile=1,op=.6,up=.6)),(.6,dict(grin=1,winkL=1)),(.95,dict(wide=1.1,o=1,up=1)))),A("body",shake(dict(DN,np=-10)),(-4.6,1.5,.12),face=fx((0,dict(sad=.8,grin=.5)),(.8,dict(wide=1,op=.9,up=1))))],phone="courier",claw=claw((.8,-3.2,8.0),(6,14,24),.75,1.25),cam=C((-1.9,-12.8,1.3),(.2,3,8.3),(-1.2,-10.8,1.6),(.1,2,7.6),22))
dn("courier","курьер",orb(-8,12.0,2.6,3.4,11.4,2.6,3.3,33),fx((0,dict(wide=.6,op=1,smile=1,up=1)),(.4,dict(grin=1.1,squint=.7))))
add("Кепка курьера",dur=.55,actors=[bg],cap=("courier",.0),cam=C((-3,-8.4,2.4),(0,1.4,1.0),(-2.6,-7.6,2.2),(0,1.2,.8),32),sfx="gulp2")
shout=lambda t:dict(breath(dict(HU,Rx=-2.6,Lx=2.6,Rz=5.9,Lz=5.9,pit=-6,np=-8),.10,3.2)(t))
add("Заорал",[("08",0,4,0)],post=.03,actors=[bg,A("hero",shout,(0,-1,.12),face=lambda t:dict(op=.9+.35*np.sin(t*15),angry=.9,wide=.4))],cam=C((2.6,-15,1.0),(0,6,9.5),(1.7,-13.2,1.1),(0,6,8.6),23))
shout2=seq((0,dict(HU,Rx=-1.3,Ry=-1.0,Rz=4.9,Lx=1.3,Ly=-1.0,Lz=4.9,pit=12,np=-14)),(.25,dict(Rx=-2.5,Lx=2.5,Rz=5.7,Lz=5.7,Ry=-.5,Ly=-.5,pit=16)),(.55,dict(Rz=4.8,Lz=4.8,pit=6)),(.8,dict(Rz=5.9,Lz=5.9,pit=17)),(1.3,dict(Rz=5.1,Lz=5.1,pit=10)),(2.5,dict()))
add("Уберите",[("08",5,6,0)],actors=[bg,A("hero",shout2,(0,-1,.12),face=lambda t:dict(op=.95+.4*np.sin(t*17),angry=1.1,squint=.25*(np.sin(t*8)>0)))],cam=C((0,-8.4,3.9),(0,0,4.7),(0,-6.6,4.3),(0,0,5.0),31))
add("Все убрали",[("08",7,8,.05)],post=.06,actors=[],crowd=2,cam=C((0,3,8.5),(0,-22,2.4),(0,0,7.8),(0,-22,2.2),27))
oops=seq((0,dict(DN,Rx=-1.15,Ry=-1.7,Rz=4.5,Lx=1.45)),(.5,dict()),(.68,dict(np=14,hz=-.12,Rz=4.2)),(2,dict(Rz=4.1)))
add("Кроме меня",[("08",9,10,.05)],post=.22,actors=[bg,A("hero",oops,(0,-1,.12),face=fx((0,dict(lookx=-.9,lookz=-.4,smile=-.3)),(.45,dict(lookx=.1,lookz=-1,wide=.8,o=.7)),(.8,dict(grin=1,sad=1.2,wide=.5))))],phone="hero",cam=C((-.6,-9.4,3.9),(0,0,4.1),(-.4,-7.8,4.4),(0,0,4.7),33))
call("hero",[("08",11,14,0)],shake(dict(DN,Rx=-1.3,Rz=2.9,np=-24)),fx((0,dict(sad=1,lookz=.6,smile=-.5)),(.32,dict(wide=1.2,op=.8,sad=1.1,up=.8)),(.95,dict(sad=1.3,grin=1,wide=.7))))
def nightp(t): o=dict(d.CLIPS["hero"](49.40+(t*1.0)%2.6));return o
add("Ночь",[("08",15,20,0)],night=1,actors=[A("hero",nightp,face=fx((0,dict(angry=.8,squint=.4)),(1.0,dict(grin=.9,angry=.6)),(2.0,dict(smile=1,brR=.8))))],cam=C((-4.2,-15,1.6),(0,4,6.6),(-3.0,-13.6,1.8),(0,4,6.0),24))
dn("hero","я",orb(64,12.4,2.1,3.4,11.0,2.3,3.2,33),fx((0,dict(angry=.9,squint=.3)),(.7,dict(grin=1.1,angry=.7)),(1.6,dict(smile=1.2,op=.6,up=.7)),(2.4,dict(winkL=1,grin=1,brR=1)),(2.95,dict(op=.9,smile=1,angry=.6))),rz=60)
grin=lambda t:dict(face_pose()(t),np=8-6*min(1,t),nr=-8*min(1,t*1.4))
add("Улыбнулся",[("09",0,1,0)],post=.15,actors=[dict(mon(grin,face=fx((0,dict(squint=.2)),(.3,dict(squint=.9,up=.7,pup=.5)))),jaw=lambda t:.1+.55*min(1,t/.6))],cam=face_cam(2,-1,-26))
turn=lambda t:dict(mon_idle(t),pit=14,ny=-30*min(1,max(0,t-.1)/.8))
add("Повернулся",[("09",2,3,0)],actors=[mon(turn,rzf=lambda t,D:-95*(lambda q:q*q*(3-2*q))(min(1,max(0,t-.05)/(D*.8))))],crowd=1,cam=C((2,-33,2.0),(0,22,20),(1.4,-31,2.2),(0,22,21),22))
HX=90.
sis=dict(DN,Rx=-1.9,Rz=5.0,Lx=1.9,Lz=5.0)
sisd=seq(*[(i*.26,dict(Rx=-1.7,Ry=-.5,Rz=5.5 if i%2 else 3.6,Lx=1.7,Ly=-.5,Lz=3.6 if i%2 else 5.5,rol=8*(-1)**i,hx=.22*(-1)**i,hz=-.2*(i%2),yaw=8*(-1)**i,ko=.4)) for i in range(16)])
SL=(HX,1.2,13.05)
hm=mon(mon_idle,(HX+17,20,0),rz=-28)
S_=lambda p,f,**k:A("sister",p,SL,face=f,sc=.80,**k)
add("К дому",[("09",4,6,0)],actors=[S_(sisd,dict(smile=1,op=.6))],home=1,cam=C((HX-3,-36,8),(HX,0,11),(HX-1.6,-27,10),(HX,0,12.5),30))
add("Предупредил",[("09",7,10,0)],actors=[bg,A("hero",seq((0,dict(DN,Rx=-1.2,Ry=-.9,Rz=3.4,Lx=1.2,Ly=-.9,Lz=3.4)),(.5,dict(Rx=-1.9,Lx=1.9,Rz=3.9,Lz=3.9)),(1.1,dict(Rx=-1.4,Rz=2.9,Lx=1.4,Lz=2.9)),(2,dict())),(0,-1,.12),face=lambda t:dict(sad=1.1,op=.45+.35*np.sin(t*14),wide=.2,lookx=.5))],cam=C((-.8,-9.6,3.8),(0,0,4.1),(-.4,-8.4,4.2),(0,0,4.5),33))
add("Забыл",[("09",11,14,0)],post=.12,actors=[bg,A("hero",seq((0,dict(DN,np=6)),(.36,dict(np=8,hz=-.10)),(.58,dict(Rx=-1.75,Ry=-.95,Rz=4.1,Lx=1.75,Ly=-.95,Lz=4.1,np=2,hz=.05)),(.80,dict(Rx=-1.0,Ry=-.35,Rz=5.45,Lx=1.0,Ly=-.35,Lz=5.45,np=-6,hz=-.14)),(1.0,dict(Rz=5.3,Lz=5.3,hz=-.06)),(2,dict())),(0,-1,.12),face=fx((0,dict(up=.6,lookx=-.8,smile=-.2)),(.55,dict(wide=1.3,o=.8,up=1)),(.8,dict(wide=1.1,op=1.1,sad=1.2))))],cam=C((0,-7.6,4.8),(0,0,5.1),(0,-5.9,5.1),(0,0,5.4),32))
add("Стрим",[("09",15,19,0)],actors=[S_(sisd,fx((0,dict(smile=1,op=.8)),(.5,dict(winkR=1,tongue=1,smile=1)),(.95,dict(smile=1.1,op=.7,up=1)),(1.4,dict(o=1,squint=.4))))],home=1,stream=1,cam=C((HX+2.4,-8.6,17.0),(HX,2,16.0),(HX+1.4,-7.0,16.8),(HX,2,16.2),33))
add("Крыша",[("09",20,25,0)],actors=[dict(hm,pose=breath(dict(LO,pit=24,np=26,Rx=-3.2,Ry=-1.4,Rz=5.0),.05,.6)),S_(sisd,dict(smile=1))],home=1,cam=C((HX-9,-22,3.0),(HX+4,6,22),(HX-7.5,-19,3.2),(HX+4,6,24),24))
add("Вторая",[("09",26,29,0)],post=.10,actors=[S_(shake(dict(DN,Rx=-1.2,Rz=3.2,Lx=1.2,Lz=3.2,np=-14)),fx((0,dict(smile=.9,op=.4)),(.35,dict(wide=1.3,o=1.2,up=1)),(.75,dict(wide=1.1,op=1.1,sad=1.2))))],home=1,stream=1,claw=claw((HX+.5,-1.6,18.6),(HX+9,-4,30),0,.45),cam=C((HX+2.4,-10,15.2),(HX+.1,2,16.7),(HX+1.7,-8.8,15.4),(HX+.1,2,16.8),31))
stare=lambda t:dict(face_pose()(t),np=12+4*min(1,t/2),nr=10*np.sin(min(1,max(0,t-.2)/.5)*np.pi/2),ny=-35*(1-min(1,t/.45)))
add("Третий",[("09",30,31,0),("09",32,35,.05)],post=1.0,actors=[mon(stare,jaw=lambda t:.08+.5*max(0,min(1,(t-1.7)/.8)),face=fx((0,dict(lookx=-.9)),(.4,dict(squint=.5,angry=.5)),(1.1,dict(pup=1.1,wide=.6,up=.7)),(1.9,dict(squint=.8,angry=.8,pup=.2)),d_=.25))],lens=1,claw=claw((.38,HEAD[1]-19.2,HEAD[2]-4.35),(6,HEAD[1]-8,HEAD[2]-13),1.0,1.45,.03),cam=C((0,HEAD[1]-28,HEAD[2]-5),(0,HEAD[1],HEAD[2]-.8),(0,HEAD[1]-23,HEAD[2]-4.2),(0,HEAD[1],HEAD[2]-.6),33))
END=T
KEYS=["blink","winkR","winkL","angry","sad","up","brR","brL","op","smile","grin","o","tongue","wide","squint","lookx","lookz","pup"]
def face_anim(a,po,t,s):
    """выражение плана + жизнь: моргание, взгляд, брови и рот подпрыгивают вместе с телом"""
    f=a.get("face") or {};E=[f(x) if callable(f) else f for x in t];n=len(t);F={k:np.array([float(e.get(k,0)) for e in E]) for k in KEYS}
    rg=np.random.default_rng(s["f0"]*7+sum(map(ord,a["who"])));mo=a["who"]=="monster"
    hz=np.array([p["head"][0][2] for p in po]);v=np.gradient(hz)*FPS if n>2 else hz*0;b=np.clip(d.spring(v[:,None],hz=5,z=.5)[:,0]*(.14 if not mo else .25),-.5,.5)
    F["up"]+=np.clip(b,-.25,.5);F["op"]+=np.clip(-b,0,.35)*(F["op"]+F["smile"]+F["grin"]*.4>.3);F["squint"]+=np.clip(-b,0,.25)
    i=int(rg.integers(10,40))
    while i<n:                                   # моргание 5 кадров
        for j,k in enumerate((.55,1,1,.6,.2) if not mo else (.3,.7,1,1,1,.7,.3)):
            if i+j<n and F["winkL"][i+j]+F["winkR"][i+j]<.3:F["blink"][i+j]=max(F["blink"][i+j],k)
        i+=int(rg.integers(38,85))
    lx=np.zeros(n);lz=np.zeros(n);i=0
    while i<n:                                   # быстрые переводы взгляда
        k=int(rg.integers(14,30));lx[i:i+k]=rg.uniform(-.45,.45);lz[i:i+k]=rg.uniform(-.25,.3);i+=k
    F["lookx"]+=np.convolve(np.pad(lx,2,mode="edge"),[.1,.25,.3,.25,.1],"valid");F["lookz"]+=np.convolve(np.pad(lz,2,mode="edge"),[.1,.25,.3,.25,.1],"valid")
    F["pup"]+=.0
    return {k:np.clip(x,-1 if k in("smile","lookx","lookz") else 0,1.1 if k in("lookx","lookz","blink","winkL","winkR") else 1.5) for k,x in F.items() if mo or k!="pup"}
if __name__=="__main__":
    DM=dict(dog=d.D_DOG,body=d.D_BIG,monster=d.D_MON);out=[]
    for s in shots:
        o={k:v for k,v in s.items() if k not in("actors",)};o["actors"]=[]
        for a in s["actors"]:
            D=DM.get(a["who"],d.D_H);t=np.arange(s["n"])/FPS;po=d.solve_seq(a["pose"],D,t)
            for b in po[0]:          # сглаживаем одиночные перевороты кости
                R=[p[b][1] for p in po]
                for _ in range(2):
                    v=[np.degrees(np.arccos(np.clip((np.trace(R[i+1].T@R[i])-1)/2,-1,1))) for i in range(len(R)-1)]
                    hot={j for i in range(1,len(v)-1) if v[i]>45 and v[i]>2*max(v[i-1],v[i+1]) for j in(i,i+1)};N=list(R)
                    for j in hot:
                        M=.5*R[j]+.25*(R[max(0,j-1)]+R[min(len(R)-1,j+1)]);U,_s,Vt=np.linalg.svd(M);Q=U@Vt
                        if np.linalg.det(Q)<0:U[:,-1]*=-1;Q=U@Vt
                        N[j]=Q
                    R=N
                for p,q in zip(po,R):p[b]=(p[b][0],q,p[b][2])
            loc=[tuple(a["loc"](x,s["dur"])) if callable(a["loc"]) else tuple(a["loc"]) for x in t]
            rzv=[a["rzf"](x,s["dur"]) if "rzf" in a else a["rz"]+(200*x if a.get("spin") else 0) for x in t]
            jaw=[a["jawD"](x,s["dur"]) for x in t] if "jawD" in a else ([a["jaw"](x) for x in t] if "jaw" in a else None)
            o["actors"].append(dict(who=a["who"],poses=po,loc=loc,rz=rzv,sc=a["sc"],jaw=jaw,face=face_anim(a,po,t,s),hide_at=a.get("hide_at")))
        out.append(o)
    pickle.dump(dict(shots=out,DIM=dict(DM,human=d.D_H),end=round(END*FPS),HX=HX),open("ep.pkl","wb"))
    json.dump(dict(fps=FPS,end=END,frames=round(END*FPS),sp=SP,voice=voice,shots=[{k:s.get(k) for k in("name","f0","n","t","dur","clip","sfx","sfxt","drop","voend")}|dict(claw=(s["claw"]["t1"] if s.get("claw") else None)) for s in shots],spans=d.SPAN),open("ep.json","w"),ensure_ascii=False,indent=1)
    print("END",round(END,2),round(END*FPS));[print(f'{s["t"]:6.2f} {s["dur"]:5.2f} {s["name"]}') for s in shots]
