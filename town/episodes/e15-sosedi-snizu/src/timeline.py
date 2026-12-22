"""«В этом городе» 15 «Соседи снизу» — хронометраж. Сюжет, текст и персонажи свои."""
import sys
sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep15")
from act import *
from dims import *
from world import *
start("/home/claude/ep15","/home/claude/ep15/voice",1.28,dict(shuf="shuf",love="love",stomp="stomp",cwalk="cwalk",beat="beat"),dict(krot=D_KROT,dog=D_DOG),dict(krot=GK,sister=.70,timka=.86,dog=.92))
exec(open("/home/claude/ep15/cuts.py").read())
N_=dict(set="up",night=1);K_=dict(set="cut",night=1);R_=dict(set="room",light="room",sky="night")
JW=lambda a=.06,b=.05,f=5.:(lambda t:a+b*abs(sin(t*f)));KJ=lambda t:.10+.30*abs(sin(t*6.6))
P_=lambda who,p,x,y=DY,rz=0,face=None,z=0.,**k:A(who,p,(x,y,z),rz,None,face or {},**k)
kr=lambda p=None,loc=(KX,KY,ZF),rz=0,face=None,jaw=None,**k:A("krot",p,loc,rz,GK,face or {},jaw=jaw or JW(),**k)
exp_=lambda x:0. if x<0 else 2.718281828**(-9*x)
hop=lambda ts,h=1.2,d=.32:(lambda t:sum(4*h*x*(1-x) for ti in ts for x in[(t-ti)/d] if 0<x<1))
def HP(base,ts,k=1.):
    """подбросило ударом снизу"""
    b=full(base)
    def g(t):
        u=max([0.]+[sin(pi*min(1.,max(0.,(t-ti)/.36))) for ti in ts]);o=dict(b);o["Rz"]+=2.3*u*k;o["Lz"]+=2.3*u*k;o["Rx"]-=.5*u;o["Lx"]+=.5*u;o["np"]+=-8*u;o["ko"]=(o["ko"] or 0)+.6*u;return o
    return g
ZH=.32
HL=lambda x,y,ts,h=1.2,z0=0.:(lambda t,D:(x,y,z0+hop(ts,h)(t)))
def stroke(ts):
    def f(t):
        v=0.
        for ti in ts:x=t-ti;v=max(v,sm(1+x/.15) if x<0 else 1-sm(x/.22))
        return v
    return f
def KN(ts,k=1.,**o):
    """стучит шваброй в потолок"""
    s=stroke(ts);return lambda t:(lambda u:full(dict(DN,np=-26+4*u,pit=-4,Rx=-.62,Ry=-1.25,Rz=5.05+1.15*u*k,Lx=.42,Ly=-1.45,Lz=3.6+1.15*u*k,hz=-.16+.22*u*k,rx=-.75,lx=.75,ko=.3,**o)))(s(t))
KI=breath(dict(DN,Rx=-1.75,Ry=-.95,Rz=2.95,Lx=1.75,Ly=-.95,Lz=2.95,rx=-.75,lx=.75),.03,.8)
TIP=lambda p=.8,s=0:(lambda t:(lambda o:full(dict(o,Rx=-.22,Ry=-1.35,Rz=4.35,Lx=1.25,Ly=-.6,Lz=3.0)))(walk(p,.55,1.,dict(DN,pit=10,np=-4),0)(t+s)))           # на цыпочках, палец у губ
FRZ=dict(DN,Rx=-1.9,Ry=-.5,Rz=5.6,Lx=1.7,Ly=-.7,Lz=4.4,rz=.55,ry=-.35,rol=8,nr=-6,ko=.3);FRL=dict(DN,Rx=-1.7,Ry=-.7,Rz=4.2,Lx=1.9,Ly=-.5,Lz=5.7,lz=.55,ly=-.35,rol=-8,nr=6,ko=.3)
UPL=dict(DN,np=-20,pit=-3)
LIE=lambda s=0:(lambda t:full(dict(DN,Rx=-1.2,Ry=.15,Rz=5.9,Lx=1.2,Ly=.15,Lz=5.9,np=-6+2*sin(t*2+s))))
lie=lambda who,x,y,rz,face=None,s=0,fn=None:A(who,fn or LIE(s),lambda t,D:(x,y,.55),rz,None,face or {},rxf=lambda t:88.)
# ================================================================ 1. Нельзя после десяти
T0=(.62,.95)
add("Хук",[("01",0,2)],pre=.02,dur=1.27,crowd=1,mop=1,knock=(.96,),bump=(.96,),clk=(21,59),music=1,actors=[A(w,mc=mc("shuf",SH0+.4*i,hi=.2),loc=lambda t,D,x=x,y=y:(x,y,hop((.98,),2.2)(t)),rz=r_,face=dict(op=.6,smile=1.2,up=.6)) for i,(w,x,y,r_) in enumerate((("hero",0,DY,0),("gran",-4.6,DY+2,8),("mama",4.8,DY+2,-8),("mayor",9.6,DY+4,-10),("timka",-9.4,DY+4,10)))]+[kr(KN((.96,)),face=dict(squint=.35),jaw=lambda t:.1+.3*(t>.8))],cam=C((-1.5,-58,9),(0,-24,5),(-3,-128,2),(-2,-24,-27),30,ease="in"),**K_)
add("Нельзя танцевать",[("02",0,3)],post=.06,crowd="fr",clk=(22,0),actors=[P_("hero",seq((0,dict(HU)),(.18,dict(FRZ)),(9,dict())),0,-10,0,fx((0,dict(op=.6,smile=1.)),(.2,dict(wide=.9,up=1.,o=.6)),(.8,dict(lookx=.6,lookz=.7,o=.5,wide=.7)))),P_("gran",seq((0,dict(HU)),(.24,dict(FRL)),(9,dict())),-4.4,-8,8,fx((0,dict(smile=1.)),(.26,dict(wide=.9,up=1.)),(.9,dict(lookx=-.6,wide=.7)))),P_("mayor",seq((0,dict(HU)),(.30,dict(FRZ)),(9,dict())),4.5,-8,-8,fx((0,dict(op=.6)),(.32,dict(wide=1.,up=1.,grin=.6)))) ],cam=C((-2.6,-30,4.0),(0,4,12.5),(-1.4,-27.5,3.8),(0,4,13.5),29),**N_)
K1=(.24,.50,.76)
add("Снизу постучат",[("02",4,5)],post=.18,crowd="fr",thump=K1,thumpk=5,bump=K1,clk=(22,0),actors=[P_("hero",HP(dict(DN,np=14),K1),0,-10,0,fx((0,dict(up=.8,lookz=-.8)),(.3,dict(wide=1.2,up=1.2,o=.9,lookz=-.8))))|dict(loc=HL(0,-10,K1,1.6)),P_("gran",HP(dict(DN,np=14),K1),0,0,0,dict(wide=1.,up=1.,lookz=-.8))|dict(loc=HL(-4.4,-8,K1,1.5)),P_("mayor",HP(dict(DN,np=14),K1),0,0,0,dict(wide=1.,up=1.,o=.7,lookz=-.8))|dict(loc=HL(4.5,-8,K1,1.4))],cam=C((2.6,-29,2.6),(0,-9,5.2),(2.0,-27,2.4),(0,-9,5.2),30),**N_)
add("Из-под земли",[("03",0,4)],post=.04,crowd="fr",mop=1,clk=(22,0),actors=[P_("hero",breath(dict(DN,np=22,pit=6),.02,1.),0,DY,0,dict(up=.8,lookz=-1.)),P_("gran",breath(dict(DN,np=22,pit=6),.02,1.2),-4.6,DY+2,6,dict(up=.8,lookz=-1.)),P_("mayor",breath(dict(DN,np=22,pit=6),.02,1.1),4.8,DY+2,-6,dict(up=.8,lookz=-1.)),kr(KN(()),face=dict(squint=.4,lookz=.6))],cam=C((-1,-66,5),(0,-20,2),(-3,-104,-34),(KX+1,-14,-37),30),**K_)
add("Шваброй",[("03",5,5)],pre=.02,post=.20,mop=1,knock=(.30,),dust=(.30,),thump=(.30,),thumpk=6,actors=[kr(KN((.30,)),face=dict(squint=.45,angry=.4,brR=.4),jaw=lambda t:.08+.35*sm((t-.2)/.1))],cam=C((KX+12,-60,-26),(KX,-10,-22),(KX+9,-54,-25),(KX,-10,-20),30),**R_)
# ================================================================ 2. Гараж дяди Гены
GN=(GX+2.6,GY-10.5)
add("Новый гараж",[("04",0,9)],post=.05,gar=0,crowd="gar",clk=(22,30),actors=[P_("gena",seq((0,dict(DN,Rx=-1.55,Ry=-1.0,Rz=2.95,Lx=1.55,Ly=-1.0,Lz=2.95,np=-6,pit=-4)),(1.35,dict()),(1.65,dict(HU,Rx=-2.4,Lx=2.4,Rz=5.6,Lz=5.6,np=-8)),(2.4,dict(Rz=5.4,Lz=5.4)),(9,dict())),GN[0],GN[1],0,fx((0,dict(smile=1.,squint=.3)),(1.6,dict(op=.8,smile=1.3,up=.9))))],cam=C((GX+13,GY-36,7),(GX,GY-2,7.5),(GX+7,GY-29,5.5),(GX+.6,GY-2,6.6),30),**N_)
GF=fx((0,dict(op=.6,smile=1.3,up=.6)),(1.1,dict(squint=.35,smile=1.2)),(2.2,dict(op=.8,smile=1.3,up=.9)))
mdance("гараж","shuf",SH0,3.15,"gena",C((GN[0]-3.0,GN[1]-17.5,3.4),(GN[0],GN[1]+4,5.6),(GN[0]+2.6,GN[1]-15.8,3.3),(GN[0],GN[1]+4,5.4),29),GF,loc=(GN[0],GN[1],0),opt=dict(hi=.25),gar=0,crowd="gar",jumps=1,clk=(22,31),**N_)
add("Гараж подпрыгнул",[("04",10,11)],pre=.10,post=.10,gar=.18,crowd="gar",thump=(.18,),thumpk=9,bump=(.18,),clk=(22,31),actors=[P_("gena",HP(dict(DN),(.20,),1.2),0,0,0,fx((0,dict(op=.6,smile=1.)),(.22,dict(wide=1.3,up=1.2,o=1.)),(.7,dict(lookz=1.,wide=1.,up=1.))))|dict(loc=HL(GN[0]-7.2,GN[1]-1,(.20,),2.4))],cam=C((GX+6,GY-36,3.4),(GX-1,GY,8),(GX+5,GY-36,3.2),(GX-1,GY,27),24,ease="in"),**N_)
add("Обратно не вернулся",[("04",12,15)],post=.24,gar=-1,crowd="gar",actors=[P_("gena",seq((0,dict(UPL,np=-26)),(.9,dict(np=-28,Rx=-1.0,Ry=-1.1,Rz=5.2)),(9,dict())),GX+.5,GN[1]+1,190,dict(up=1.,wide=.6))],cam=C((GX+.8,GN[1]-9.5,2.0),(GX,GY+16,18),(GX+.5,GN[1]-8.6,1.8),(GX,GY+20,26),26),**N_)
# ================================================================ 3. Город шёпотом
add("Мы шёпотом",[("05",0,4)],post=.06,crowd=None,sign=1,clk=(22,5),slp=1,actors=[A(w,TIP(.84,.2*i),lambda t,D,x=x,y=y:(x+3.0*t,y,0),64,None,dict(squint=.2,o=.35,lookx=.6)) for i,(w,x,y) in enumerate((("hero",-1.2,-10),("mama",-5.8,-8.6),("courier",-10.2,-10.4)))],cam=C((3.6,-28,5.0),(1.0,-8,5.2),(5.4,-26.6,4.9),(3.0,-8,5.2),30),**N_)
PIL=lambda s=0:(lambda t:full(dict(DN,pit=8+3*sin(t*17+s),np=4,Rx=-.36,Ry=-1.55,Rz=4.62,Lx=.36,Ly=-1.55,Lz=4.62,hz=.05*sin(t*34+s))))
add("Горько в подушку",[("05",5,10)],post=.10,wed=1,pil=1,crowd="wed",slp=1,actors=[P_("mama",seq((0,dict(DN,ny=30,Lx=1.2,Ly=-.7,Lz=3.6)),(1.0,dict(ny=44,rol=6)),(9,dict())),WX-1.35,WY,0,fx((0,dict(smile=.8,squint=.2)),(1.0,dict(blink=1,smile=.9)))),P_("courier",seq((0,dict(DN,ny=-30,Rx=-1.2,Ry=-.7,Rz=3.4)),(1.0,dict(ny=-44,rol=-6)),(9,dict())),WX+1.35,WY,0,fx((0,dict(smile=.8)),(1.0,dict(blink=1,smile=.9)))),P_("gran",PIL(0),WX-4.3,WY-6.0,10,dict(blink=1)),P_("mayor",PIL(2),WX+4.3,WY-6.0,-10,dict(blink=1))],cam=C((WX-1.6,WY-25,5.4),(WX,WY-2,5.4),(WX-.6,WY-23,5.3),(WX,WY-2,5.4),29),**N_)
SHF=lambda s=0:(lambda t:full(dict(DN,rz=.20*max(0,sin(t*7+s)),lz=.20*max(0,-sin(t*7+s)),hz=.03*sin(t*14+s))))
add("Все в тапочках",[("06",0,2)],post=.10,slp=1,actors=[P_(w,SHF(i*1.3),x,-10,0) for i,(w,x) in enumerate((("cop",-6.0),("gran",-3.0),("hero",0),("mayor",3.0),("gena",6.0)))],cam=C((-6.8,-17.4,1.25),(-5.4,-10,.85),(5.2,-17.4,1.25),(5.2,-10,.85),40),**N_)
add("Собакам две пары",[("06",3,7)],post=.16,slp=1,actors=[A("dog",seq((0,dict(DN,Rx=-1.6,Ry=-.3,Rz=1.9,Lx=1.6,Ly=-.3,Lz=1.9,np=10)),(.45,dict(Rx=-1.95,Ry=-.7,Rz=2.5,Lx=1.95,Ly=-.7,Lz=2.5,nr=10,np=4)),(.80,dict(Rz=2.1,Lz=2.9,nr=-8)),(1.15,dict(Rz=2.9,Lz=2.1,nr=8)),(9,dict())),(0,-10,0),12,None,fx((0,dict(smile=.6)),(.5,dict(smile=1.,tongue=.8)),(1.1,dict(lookz=-.7,up=.5)))),P_("cop",seq((0,dict(DN,np=10)),(.4,dict(DN,np=14,Rx=-.9,Ry=-1.3,Rz=3.4)),(9,dict())),-4.2,-8.6,24,dict(squint=.2,smile=.4))],cam=C((1.8,-23,5.6),(-.6,-10,2.7),(1.2,-21.4,5.4),(-.4,-10,2.7),31),**N_)
# ================================================================ 4. Дискотека в наушниках
DISCO=lambda t0,sc_=1:[A(w,mc=mc("love",t0,hi=.25),loc=(x,y,0),rz=r_,face=LFF(.06*i)) for i,(w,x,y,r_) in enumerate((("gran",-4.4,-8.4,6),("mama",4.4,-8.4,-6),("cop",-8.4,-5,8),("timka",8.0,-5.4,-8)))]
LFF=lambda s=0.:fx((0,dict(blink=1,smile=.9)),(.9+s,dict(blink=0,smile=1.1,squint=.3)),(2.2,dict(op=.5,smile=1.2,up=.6)))
add("Дискотека в наушниках",[("07",0,3)],post=.10,crowd="hp",hph=1,disco=1,slp=1,song=("love",LV0-1.85,-13,380),actors=[A("hero",mc=mc("love",LV0-1.85,hi=.25),loc=(0,-10,0),rz=0,face=LFF())]+DISCO(LV0-1.85),cam=C((7,-42,9),(0,-6,5),(3,-34,6.5),(0,-8,5),29),**N_)
mdance("в наушниках","love",LV0,3.28,"hero",C((-2.4,-27.6,3.6),(0,-6,5.4),(1.6,-25.8,3.5),(0,-6,5.2),28),LFF(),loc=(0,-10,0),opt=dict(hi=.25),crowd="hp",hph=1,disco=1,slp=1,extra=DISCO(LV0),**N_)
# ================================================================ 5. Туфли
add("Сестре пять",[("08",0,4)],post=.06,cake=1,actors=[P_("sister",seq((0,dict(DN,np=8)),(.7,dict(DN,pit=12,np=6,hz=.03)),(1.0,dict(DN,Rx=-1.3,Ry=-.9,Rz=4.8,Lx=1.3,Ly=-.9,Lz=4.8)),(9,dict())),0,-8.6,0,fx((0,dict(smile=.8,lookz=-.5)),(.7,dict(o=1.1,squint=.3)),(1.05,dict(op=.7,smile=1.3,up=.8)))),P_("hero",breath(dict(DN,Lx=1.2,Ly=-.8,Lz=3.6,np=6),.02,1.),-3.7,-7.4,14,dict(smile=1.,squint=.1,lookz=-.3)),P_("mama",breath(dict(DN,Rx=-1.0,Ry=-1.3,Rz=3.9,Lx=1.0,Ly=-1.3,Lz=3.9,np=6),.02,1.1),3.8,-7.4,-14,dict(smile=1.,squint=.2,lookz=-.3))],slp=1,cam=C((-1.8,-24,5.6),(0,-9,4.2),(-1.0,-22,5.4),(0,-9,4.2),30),**N_)
add("Подарили туфли",[("08",5,7)],post=.08,box=.42,actors=[P_("sister",seq((0,dict(DN,pit=16,np=14,Rx=-.8,Ry=-1.35,Rz=2.8,Lx=.8,Ly=-1.35,Lz=2.8)),(.42,dict(pit=6,np=16,Rx=-1.4,Ry=-1.1,Rz=4.2,Lx=1.4,Ly=-1.1,Lz=4.2)),(9,dict())),0,-8.6,0,fx((0,dict(lookz=-1.,up=.5)),(.45,dict(wide=1.1,up=1.1,o=.9,lookz=-.8)),(.9,dict(smile=1.3,op=.6,wide=.6,lookz=-.7))))],cam=C((1.4,-19.4,5.0),(0,-10,2.9),(.9,-18,4.8),(0,-10,2.8),31),**N_)
TAP=lambda ts:(lambda t:(lambda u:full(dict(DN,rz=.42*u,ry=-.16*u,ko=.3*u)))(max([0.]+[sin(pi*min(1.,max(0.,(t-ti+.26)/.27)))**1.4 for ti in ts])))
add("С каблуками",[("08",8,9)],post=.20,heel=1,actors=[P_("sister",TAP((.52,.92)),0,-10,50,z=ZH)],cam=C((-1.2,-16.4,1.5),(.0,-10,.95),(-.8,-15.2,1.3),(.0,-10,.90),32),**N_)
add("Десять ноль одна",[("09",0,3)],post=.12,clk=(22,0,22,1.0),actors=[],cam=C((5,-14,21),(TX,TY,29),(2.4,4,25.5),(TX,TY,30.6),29,ease="out"),**N_)
SCR=lambda s=0:fx((0,dict(wide=1.2,up=1.2,o=.8)),(1.2+s,dict(wide=1.,sad=.8,grin=.8)),(2.4,dict(wide=1.2,up=1.2,o=1.)))
SHK=lambda s=0:(lambda t:full(dict(FEAR,Rz=4.4+.12*sin(t*23+s),Lz=4.4+.12*sin(t*23+s+1),Rx=-.7,Lx=.7,hz=.03*sin(t*31+s))))
mdance("сестра","stomp",ST0,3.80,"sister",C((-1.8,-23,2.7),(0,-6,4.2),(1.5,-21.4,2.6),(0,-6,4.0),29),fx((0,dict(squint=.35,grin=1)),(1.2,dict(op=.6,smile=1.2,up=.5)),(2.6,dict(squint=.4,smile=1.2))),loc=(0,-10,ZH),opt=dict(hi=.2),sc=.70,heel=1,rings=1,crowd="fr",slp=1,extra=[P_("hero",SHK(0),-5.6,-3.4,16,SCR()),P_("mama",SHK(1),5.6,-3.4,-16,SCR(.1)),P_("mayor",SHK(2),-9.6,-1.4,20,SCR(.2)),P_("gran",SHK(3),9.6,-1.4,-20,SCR(.15))],**N_)
# ================================================================ 6. Он постучал — она топнула
K2=(.22,.44,.66)
add("Он постучал",[("10",0,1)],post=.22,mop=1,knock=K2,dust=K2,crowd="fr",slp=1,heel=1,thump=K2,thumpk=4,bump=K2,actors=[P_("sister",HP(dict(DN,Rx=-1.5,Ry=-1.0,Rz=2.9,Lx=1.5,Ly=-1.0,Lz=2.9,np=12),K2,.4),0,0,0,dict(squint=.35,angry=.4,lookz=-.8))|dict(loc=HL(KX+1,DY,K2,1.6,ZH)),P_("hero",HP(FEAR,K2),0,0,0,dict(wide=1.2,up=1.2,o=.8))|dict(loc=HL(KX-6,DY+3,K2,1.4)),P_("mama",HP(FEAR,K2),0,0,0,dict(wide=1.2,up=1.2,o=.8))|dict(loc=HL(KX+8,DY+3,K2,1.4)),kr(KN(K2),face=dict(squint=.45,angry=.5),jaw=JW(.12,.2,9))],cam=C((KX-2,-104,6),(KX,-20,-26),(KX-2,-98,5),(KX,-20,-25),30),**K_)
S2=(.52,.92,1.30)
STM=lambda ts:(lambda t:(lambda u:full(dict(DN,Rx=-1.55,Ry=-1.0,Rz=2.95,Lx=1.55,Ly=-1.0,Lz=2.95,rz=1.35*u,ry=-.5*u,ko=.5*u,hz=.12*u,np=10,pit=4)))(max([0.]+[sin(pi*min(1.,max(0.,(t-ti+.30)/.31)))**1.3 for ti in ts])))
add("Топнула в ответ",[("10",2,5)],post=.22,mop=1,dust=S2,crowd="fr",slp=1,heel=1,rings=S2,thump=S2,thumpk=4,actors=[P_("sister",STM(S2),KX+1,DY,0,fx((0,dict(squint=.4,angry=.6)),(.5,dict(angry=.7,grin=1,squint=.3))),z=ZH),P_("hero",SHK(0),KX-6,DY+3,0,dict(wide=1.2,up=1.2,o=1.)),P_("mama",SHK(1),KX+8,DY+3,0,dict(wide=1.2,up=1.2,o=1.)),kr(lambda t:full(dict(KN(())(t),np=-30,hz=-.16-.10*sum(exp_(t-x) for x in S2))),face=fx((0,dict(squint=.3)),(.55,dict(wide=1.1,up=1.2)),(1.4,dict(wide=1.,up=1.1,sad=.3))),jaw=lambda t:.35)],cam=C((KX+3,-74,7),(KX+1,-22,-4),(KX+2,-84,4),(KX+1,-20,-14),30),**K_)
K3=(.62,)
add("Постучал громче",[("11",0,2)],post=.16,mop=1,knock=K3,dust=K3+(.66,.70),thump=K3,thumpk=12,actors=[kr(lambda t:full(dict(KN(K3,1.1)(t),hz=-.2-.7*sm(t/.34)*(1-sm((t-.44)/.14)),ko=.3+.8*sm(t/.34)*(1-sm((t-.44)/.14)))),face=dict(angry=.8,squint=.4,grin=1),jaw=lambda t:.10+.5*sm((t-.45)/.12))],cam=C((KX-13,-62,-40),(KX,-12,-30),(KX-10,-56,-38),(KX,-12,-24),29),**R_)
K4=(.16,)
add("Погас весь город",[("11",3,5)],post=.14,crowd="fr",thump=K4,thumpk=14,quake=.8,dark=.40,actors=[P_("hero",HP(FEAR,K4),0,0,0,dict(wide=1.3,up=1.2,o=1.))|dict(loc=HL(0,-10,K4,2.6)),P_("sister",HP(FEAR,K4),0,0,0,dict(wide=1.3,up=1.2,o=1.))|dict(loc=HL(-3.6,-11,K4,3.0,ZH)),P_("mayor",HP(FEAR,K4),0,0,0,dict(wide=1.3,up=1.2,o=1.))|dict(loc=HL(4.4,-9,K4,2.4))],heel=1,slp=1,cam=C((-3,-34,5.5),(0,0,10),(-2,-32,5.5),(0,0,10),27),**N_)
add("Все легли на пол",[("11",6,9)],post=.20,crowd="lie",dark=-1,slp=1,actors=[A(w,lambda t,s=s:LIE(s)(t),lambda t,D,x=x,y=y:(x,y,.55),r_,None,dict(wide=1.,up=1.),rxf=lambda t,i=i:88*sm((t-.05*i)/.30)) for i,(w,x,y,r_,s) in enumerate((("hero",0,-13,0,0),("mama",-4.6,-11,10,1),("mayor",4.8,-11.4,-10,2),("gran",-8.6,-7,16,3),("cop",8.8,-7,-16,4)))],cam=C((2.5,-33,11),(0,-11,2.6),(2,-30,8.5),(0,-11,1.8),29),**N_)
EAR=lambda t:full(dict(DN,Rx=-1.15,Ry=.15,Rz=5.2,Lx=1.2,Ly=.15,Lz=4.0,ny=-64,nr=0,np=-4))
add("Я послушал",[("12",0,2)],post=.10,dark=-1,actors=[A("hero",EAR,(-3.4,-9.6,.55),62,None,fx((0,dict(blink=1)),(.35,dict(blink=0,lookx=.4,up=.4)),(.8,dict(lookx=-.4,squint=.2))),rxf=lambda t:88.)],cam=C((2.2,-21.6,3.4),(-.2,-11,1.2),(2.0,-19.4,2.6),(.3,-11.4,1.1),31),**N_)
BT=.434;K5=(.16,.16+BT,.16+2*BT);K6=tuple(x+4*BT for x in K5)
add("Три удара",[("12",3,7)],dur=8*BT+.02,mop=1,knock=K5+K6,bump=K5+K6,rings=K5+K6,dark=-1,beatk=1,crowd="lie",actors=[A("hero",EAR,(KX+3,DY-1,.55),66,None,fx((0,dict(blink=1)),(1.6,dict(blink=0,wide=.6,up=.8)),(2.6,dict(wide=.9,up=1.))),rxf=lambda t:88.),kr(KN(K5+K6),face=dict(squint=.2,smile=.4),jaw=JW(.1,.2,7))],cam=C((KX+4,-104,14),(KX+3,-20,-23),(KX+3,-90,12),(KX+3,-20,-21),30),**K_)
add("Попадал в такт",[("12",8,11)],post=.22,dark=-1,beatk=1,actors=[P_("hero",lambda t:full(dict(CROUCH,np=-10+9*abs(sin(t*pi/BT)),ny=10*sin(t*pi/BT),Rx=-1.2,Rz=2.4,Lx=1.2,Lz=2.4)),0,-10,0,fx((0,dict(up=.5,lookz=-.4)),(.55,dict(wide=.9,up=1.1,o=.5)),(1.0,dict(op=.5,smile=1.2,up=.8))))],cam=C((1.6,-20.4,4.2),(0,-10,3.6),(1.1,-18.6,4.0),(0,-10,3.6),32),**N_)
# ================================================================ 7. «Громче»
add("Стучит тише",[("13",0,7)],post=.08,crowd="sgn",plate=0,actors=[P_("mayor",seq((0,dict(DN,Rx=-1.0,Ry=-1.0,Rz=4.9)),(.5,dict(Rz=5.1)),(9,dict())),SX-5.6,SY-6.8,24,dict(squint=.3,sad=.4)),P_("hero",seq((0,dict(DN,np=-10)),(1.3,dict(DN,np=-14,Rx=-.4,Ry=-1.25,Rz=4.3)),(9,dict())),SX+4.8,SY-7.2,-150,{})],cam=C((SX-3,SY-34,5.2),(SX,SY,8.2),(SX-1.6,SY-30,5.0),(SX,SY,8.4),28),**N_)
add("Стучал громче",[("13",8,11)],post=.30,crowd="sgn",plate=.62,actors=[P_("hero",seq((0,dict(DN,Lx=2.1,Ly=-.4,Lz=5.6)),(.50,dict(DN,Lx=2.3,Ly=-.8,Lz=6.0)),(.72,dict(DN,Lx=1.9,Ly=-1.2,Lz=3.4)),(1.1,dict(HU,Rz=5.6,Lz=5.6)),(9,dict())),SX-5.4,SY-3.4,20,fx((0,dict(squint=.2)),(.7,dict(op=.8,smile=1.3,up=1.))))],cam=C((SX+2,SY-29,5.6),(SX-.4,SY,8.2),(SX+1.4,SY-26,5.6),(SX-.4,SY,8.6),29),**N_)
LFT=seq((0,dict(DN,pit=44,np=-20,hz=-.9,Rx=-.9,Ry=-1.5,Rz=1.0,Lx=.9,Ly=-1.5,Lz=1.0,ko=.9)),(.34,dict(pit=30,Rz=1.6,Lz=1.6)),(.62,dict(DN,pit=6,np=8,hz=-.1,Rx=-1.4,Ry=-1.3,Rz=4.4,Lx=1.4,Ly=-1.3,Lz=4.4,ko=.2)),(9,dict()))
add("Поднял люк",[("14",0,2)],post=.14,hatch=.34,actors=[P_("hero",LFT,HX,HYY+2.2,0,fx((0,dict(squint=.5,grin=1)),(.6,dict(wide=1.,up=1.1,o=.6,lookz=-.8))))],cam=C((HX+3.4,HYY-14.4,5.0),(HX,HYY+1,3.4),(HX+2.4,HYY-13,5.4),(HX,HYY+1,3.6),31),**N_)
WLT=lambda t:full(dict(DN,Rx=-.75,Ry=-1.35,Rz=4.35,Lx=.55,Ly=-1.45,Lz=3.3,yaw=14*sin(t*3.0),hx=.45*sin(t*3.0),rol=5*sin(t*3.0),nr=10,np=6,rz=.35*max(0,sin(t*6)),lz=.35*max(0,-sin(t*6)),ko=.3))
add("Внизу великан",[("14",3,7)],post=.08,mop=1,hole=1,actors=[kr(WLT,(0,-6,ZF),0,face=dict(blink=1,smile=1.),jaw=JW(.05,.1,3))],cam=C((3,-46,-15),(0,-6,-44),(1,-50,-18),(0,-6,-42),24,26),**R_)
add("Один со шваброй",[("14",8,10)],post=.20,mop=1,actors=[kr(WLT,(0,-6,ZF),-14,face=fx((0,dict(blink=1,sad=.5)),(1.0,dict(blink=0,sad=1.,lookz=.4)),(1.6,dict(blink=1,sad=.6))),jaw=lambda t:.04)],cam=C((-20,-62,-34),(0,-8,-34),(-15,-54,-32),(0,-8,-31),31),**R_)
mdance("сосед","cwalk",CW0,3.56,"krot",C((-16,-88,-47),(0,-6,-39.5),(13,-80,-48),(0,-6,-39.5),29),fx((0,dict(squint=.3,smile=1.)),(1.4,dict(blink=1)),(1.9,dict(blink=0,up=.9,wide=.3)),(3.,dict(squint=.35))),loc=(0,-6,ZF),sc=GK,opt=dict(hi=.25),mop=1,akw=dict(jaw=KJ),**R_)
# ================================================================ 8. Тапочки долой
KCK=seq((0,dict(DN,np=10)),(.30,dict(DN,rz=.5,ry=.6,ko=.6,pit=6)),(.50,dict(DN,rz=1.5,ry=-1.5,pit=-10,Rx=-1.9,Ry=.3,Rz=3.4,Lx=1.9,Ly=-.8,Lz=3.6)),(.85,dict(DN,rz=0,ry=0)),(9,dict()))
add("Сняли тапочки",[("15",0,3)],post=.05,slfly=(.50,),slp="L",actors=[P_("hero",KCK,0,-10,-14,fx((0,dict(lookz=-.8,squint=.2)),(.5,dict(op=.8,smile=1.3,up=.9))))],cam=C((-3.2,-24,2.8),(0,-10,3.8),(-2.4,-22.4,2.6),(0,-10,3.9),30),**N_)
add("Весь город",[("15",4,5)],post=.10,slfly=2,crowd=1,jumps=1,actors=[P_(w,lambda t,s=s:joy(t+s,.80),x,y,0,dict(op=.8,smile=1.3,up=.9)) for w,x,y,s in(("gran",-4.4,-11,0),("mayor",0,-9.6,.2),("cop",4.4,-11,.4))],cam=C((0,-31,3.6),(0,-6,9),(0,-29,3.4),(0,-6,10),27),**N_)
DKK=lambda t:full(dict(DN,Rx=-1.9+.5*sin(t*31),Ry=-.8,Rz=4.6+.5*sin(t*37),Lx=1.9+.5*sin(t*33),Ly=-.8,Lz=4.6+.5*sin(t*29),yaw=16*sin(t*33),hz=.08*sin(t*40),rz=.35*max(0,sin(t*22)),lz=.35*max(0,-sin(t*22)),nr=14*sin(t*35)))
add("Даже собаки",[("15",6,7)],post=.30,slfly=(.42,.48,.54,.60),slp=.42,actors=[A("dog",seq((0,dict(DN,Rz=3.4,Lz=3.4,Ry=-.8,Ly=-.8)),(9,dict())) if 0 else (lambda t:DKK(t) if t<.75 else full(dict(HU,Rz=4.9,Lz=4.9,np=-8))),(0,-10,0),0,None,fx((0,dict(squint=.5)),(.75,dict(smile=1.,tongue=1.,up=.6))))],cam=C((1.4,-21.8,3.0),(0,-10,3.0),(1.0,-20.6,2.9),(0,-10,3.1),31),**N_)
add("Так громко",[("16",0,6)],post=.08,mop=1,crowd=1,jumps=1,barefoot=1,lit=1,actors=[P_("hero",lambda t:joy(t,.86),KX+6,DY,0,dict(op=.8,smile=1.3,up=.9)),P_("sister",lambda t:joy(t+.2,.86),KX+1.6,DY,0,dict(op=.8,smile=1.3,up=.9)),P_("mayor",lambda t:joy(t+.4,.86),KX+10.6,DY+2,0,dict(op=.8,smile=1.3,up=.9)),P_("gran",lambda t:joy(t+.1,.86),KX-3,DY+2,0,dict(op=.8,smile=1.3,up=.9)),kr(lambda t:mix(lambda x:joy(x+.3,.86),KN(()),9,10)(t),(KX+4,KY,ZF),0,dict(op=.6,smile=1.2,up=1.),jaw=KJ)],heel=1,cam=C((KX+16,-126,10),(KX+4,-20,-22),(KX+6,-112,6),(KX+4,-20,-24),30),**K_)
def ALL(t0,xs,hw=0):
    return [A(w,mc=mc("beat",t0,hi=.25),loc=(x,y,0),rz=r_,face=BF(.05*i)) for i,(w,x,y,r_) in enumerate(xs)]
BF=lambda s=0.:fx((0,dict(op=.6,smile=1.2,up=.7)),(1.1+s,dict(squint=.35,smile=1.2)),(2.3,dict(op=.8,smile=1.3,up=.9)))
R1=(("gran",-4.5,-8.2,4),("mama",4.5,-8.2,-4),("sister",-8.2,-5.6,6),("timka",8.2,-5.6,-6),("mayor",-12.2,-2,8),("cop",12.2,-2,-8),("gena",-16.6,2.4,8),("dog",16.4,2.4,-8))
mdance("весь город","beat",BI0,3.45,"hero",C((-2.8,-29.5,3.4),(0,-4,6.2),(1.8,-27.5,3.3),(0,-4,6.0),27),BF(),loc=(0,-10,0),opt=dict(hi=.25),crowd=1,jumps=1,disco=1,barefoot=1,heel=1,extra=ALL(BI0,R1),**N_)
R2=(("gran",-5.6,DY+1,2),("mama",4.8,DY+1,-2),("sister",-10.6,DY+2,3),("timka",9.8,DY+2,-3),("mayor",-16.2,DY+3,4),("cop",15,DY+3,-4))
mdance("город и сосед","beat",BI1,3.45,"hero",C((6,-120,10),(0,-20,-24),(-4,-108,7),(0,-20,-25),30),BF(),loc=(-.4,DY,0),opt=dict(hi=.25),crowd=1,jumps=1,disco=1,barefoot=1,heel=1,mop=1,extra=ALL(BI1,R2)+[kr(mc=mc("beat",BI1,hi=.2),loc=(0,-8,ZF),face=dict(up=.8,smile=1.),jaw=KJ)],**K_)
# ================================================================ 9. В полночь
K7=(1.36,1.62,1.88)
LKD=lambda t:full(dict(FRZ if t<1.36 else DN,np=(0 if t<1.4 else 24*sm((t-1.4)/.25)),pit=(0 if t<1.4 else 6)))
add("В полночь постучали",[("17",0,4)],post=.42,crowd="fr",clk=(0,0),bell=1,mopf=1,thump=K7,thumpk=5,actors=[P_("hero",LKD,-.4,DY,0,fx((0,dict(op=.6,smile=1.)),(1.38,dict(wide=1.1,up=1.2,lookz=-.9)))),P_("gran",LKD,-5.6,DY+1,2,fx((0,dict(op=.6,smile=1.)),(1.40,dict(wide=1.1,up=1.2,lookz=-.9)))),P_("mayor",LKD,4.8,DY+1,-2,fx((0,dict(op=.6,smile=1.)),(1.42,dict(wide=1.1,up=1.2,lookz=-.9)))),kr(seq((0,dict(DN,Rx=-1.8,Rz=4.2,Lx=1.8,Lz=4.2)),(1.36,dict()),(1.75,dict(DN,Rx=-2.3,Ry=-1.1,Rz=3.7,Lx=2.3,Ly=-1.1,Lz=3.7,np=-22)),(2.0,dict(ny=16)),(2.2,dict(ny=-16)),(2.4,dict(ny=0)),(9,dict())),(2,-8,ZF),0,fx((0,dict(smile=1.)),(1.4,dict(wide=1.,up=1.2)),(1.9,dict(up=1.,sad=.5))),jaw=lambda t:.10+.25*(t>1.4))],cam=C((3,-112,8),(0,-20,-23),(2,-98,6),(0,-20,-24),30),**K_)
K8=(1.05,1.50,1.95)
add("Уже сверху",[("18",0,2)],post=1.35,crowd="fr",skym=K8,thump=K8,thumpk=9,quake=.25,actors=[P_("hero",breath(dict(UPL,np=-26),.02,1.),-1.8,-14,176),P_("gran",breath(dict(UPL,np=-26),.02,1.2),2.6,-13,184),P_("sister",breath(dict(UPL,np=-26),.02,1.1),6.2,-13.6,188)],cam=C((1.5,-34,3.0),(0,10,16),(1.0,-33,2.6),(0,14,38),25,23,ease="out"),**N_)
KEYS=("crowd","mop","mopf","knock","bump","clk","music","jumps","gar","sign","slp","wed","pil","hph","disco","cake","box","heel","rings","dust","dark","beatk","plate","hatch","hole","slfly","barefoot","lit","bell","skym","light","sky","set","night","song","dance","drop","roll","sunk")
if __name__=="__main__":export(KEYS,"-v" in sys.argv)
