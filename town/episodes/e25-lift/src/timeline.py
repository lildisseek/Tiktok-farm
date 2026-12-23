"""«В этом городе» 25 «Лифт» — хронометраж. Сюжет, текст и персонажи свои."""
import sys;sys.path.insert(0,"/home/claude/town")
from tl import *
GS=1.12
go(25,dict(dee="deepend",los="loser",nas="nasty",hus="huss",mj="mj",got="gotta",got_b="gotta_b",got_c="gotta_c",vou="voudy"),dict(lft=D_LIFT,krt=D_KROT),dict(lft=GS,krt=.92,sister=.72,timka=.86))
CB,LD,BS,RF,FC,SH,MR=300,380,460,560,680,800,900
IN=lambda s,k="night",**k2:dict(set=s,light="room",sky=k,**k2);DAY=lambda s:dict(set=s,light="day",sky="day",amb=.9);NI=lambda s:dict(set=s,light="night",sky="night",amb=1.1)
M_=lambda who,p,x,y=0.,rz=0,face=None,z=0.,jaw=None,sc=None,**k:A(who,p,(x,y,z),rz,sc,face or {},jaw=jaw or JW(.05,.04,3.),**k)
def DG(*L):return [(float(t),str(d)) for t,d in L]
# ================================================================ 1. Есть танцы
d0,dd=cut("dee",8,.0)
add("Хук",[("01",0,2)],pre=.02,dur=1.30,song=("dee",.45,-7.),dance=("dee",.45),doors=(.06,.34,0,1),dig=DG((0,"7")),lamps=1,actors=[W_("hero","dee",.45,(LD,8.6,0),0,DF[0]),W_("mama","dee",.45,(LD-2.25,10.4,0),0,DF[1]),W_("cop","dee",.45,(LD+2.25,10.4,0),0,DF[2])],cam=cv((LD,6,5.4),24,-6,-.6,(LD,6,5.0),17.5,0,-.4,f=29,ease="out"),**IN("ld","day"))
PRS=lambda t:full(dict(DN,Lx=.95,Ly=-2.35-.35*abs(sin(t*8.5)),Lz=4.55+.45*sin(t*4.25),np=2,pit=4))
add("Нет кнопок",[("02",0,3)],post=.05,dig=DG((0,"1")),actors=[P_("timka",lambda t:PRS(t) if t<1.05 else full(dict(SHRUG,ny=-66*sm((t-1.05)/.22),ty=-14*sm((t-1.05)/.22))),CB+1.35,-1.6,82,fx((0,dict(squint=.3,lookz=.1)),(1.05,dict(up=.9,sad=.5,wide=.4,lookx=0))))],cam=cv((CB+1.2,-1,5.2),17,-13,.6,(CB+1.6,-1,5.0),13.6,-9,.3,f=30),**IN("cb"))
add("Есть танцы",[("02",4,5)],post=.02,disco=1,sgn=.25,dig=DG((0,"1")),song=("dee",max(0,d0-1.02),-6.),dance=("dee",0),actors=[P_("timka",seq((0,dict(DN,np=-14)),(.42,dict(HU,np=-4)),(9,dict())),CB,-.6,0,fx((0,dict(up=.8,wide=.4)),(.42,dict(smile=1.4,op=.5,up=.7))))],cam=cv((CB,1,8.2),15.5,-5,-1.8,(CB,1,7.6),13.5,0,-1.4,f=30),**IN("cb"))
D_("в кабине","dee",d0,dd,"timka",cv((CB,0,4.8),20,-9,.8,(CB,0,4.6),15.6,6,.2,f=29),DF[0],loc=(CB-1.7,-1.2,0),mates=[("sister",None,(CB+1.8,-.6,0),0,DF[2],.72)],disco=1,sgn=0.,ride=9.,dig=DG(*[(.30+.55*i,str(2+i)) for i in range(5)]),**IN("cb"))
add("Какой станцуешь",[("02",6,8)],post=.03,disco=1,sgn=0.,ride=9.,dig=DG((0,"2"),(.35,"3"),(.7,"4")),song=("dee",d0+dd,-9.),dance=("dee",d0+dd),actors=[W_("timka","dee",d0+dd,(CB,-1.2,0),0,DF[0])],cam=cv((CB,0,6.4),17,7,.2,(CB,0,6.8),14.4,3,-.2,f=29),**IN("cb"))
add("На такой этаж",[("02",9,12)],post=.12,doors=(.12,.42,0,1),dig=DG((0,"5")),lamps=1,actors=[P_("timka",seq((0,dict(DN,hz=-.2,pit=6)),(.45,dict(STAR,np=-6)),(1.4,dict()),(9,dict())),0,0,0,fx((0,dict(squint=.3,smile=.6)),(.45,dict(smile=1.5,op=.8,up=.7))))],cam=cv((LD,5,5.4),22,8,.0,(LD,5,5.0),17.0,3,-.2,f=29),**IN("ld","day"))
st.shots[-1]["actors"][0]["loc"]=lambda t,D:(LD,9.4-4.6*sm((t-.42)/.35),.0+1.1*max(0,sin(min(1,max(0,(t-.42)/.35))*3.14)))
# ================================================================ 2. Гена, мэр, бабушка
g0=1.55
add("Гена живёт на втором",[("03",0,6)],post=.05,years=1,dig=DG((0,"2")),song=("los",g0,-8.),dance=("los",g0),actors=[W_("gena","los",g0,(CB-.3,-1.0,0),0,dict(sad=.5,squint=.45,op=.1))],cam=cv((CB+.1,0,5.4),20,-8,.5,(CB+.2,0,5.6),16.0,3,.2,f=29),**IN("cb"))
FLP=.66
add("Другого танца он не выучил",[("03",7,11)],post=.10,thump=[FLP+.13],lamps=1,dig=DG((0,"2")),doors=(9,9.1,0,1),actors=[A("gena",seq((0,dict(DN)),(.25,dict(STAR,lz=1.5,rz=0,lx=1.5,Rz=5.8,Lz=4.2,hz=.0)),(FLP-.08,dict(rol=14)),(FLP+.12,dict(DN,Rx=-2.2,Rz=4.6,Lx=2.2,Lz=4.6,rx=-.9,lx=.9,np=6)),(FLP+.38,dict(np=6)),(FLP+.62,dict(np=-42)),(9,dict())),(LD+.2,3.6,0),0,None,fx((0,dict(op=.3,up=.6)),(FLP-.1,dict(wide=1.2,o=.9)),(FLP+.16,dict(blink=1,sad=.6)),(FLP+.60,dict(blink=0,squint=.45,sad=.8,lookz=.2))),rxf=lambda t:85*sm((t-FLP+.10)/.22))],cam=cv((LD,1.5,4.2),19,-8,1.6,(LD,-.5,2.6),14.5,-3,2.4,f=29),**IN("ld","day"))
add("Мэр едет на девятый",[("04",0,5)],post=.03,ride=9.,dig=DG((0,"3"),(.35,"4"),(.7,"5"),(1.05,"6"),(1.4,"7"),(1.75,"8")),song=("nas",.0,-8.),dance=("nas",.0),disco=1,actors=[W_("mayor","nas",.0,(CB,-1.0,0),0,dict(smile=1.1,squint=.4,up=.4))],cam=cv((CB,0,5.4),20,9,.4,(CB,0,5.4),16.0,-2,.1,f=29),**IN("cb"))
add("И каждый день",[("04",6,8)],post=.02,ride=-42.,quake=.05,dig=DG((0,"8"),(.16,"5"),(.28,"3"),(.40,"1"),(.52,"П")),actors=[P_("mayor",flail(0,3.2),CB,-1.0,0,SCR)],cam=cv((CB,0,6.4),19,-3,-.6,(CB,0,7.4),17,4,-1.2,f=28),**IN("cb"))
st.shots[-1]["actors"][0]["loc"]=lambda t,D:(CB+.2*sin(t*9),-1.0,3.2*sm((t-.12)/.4))
add("Приезжает в подвал",[("04",9,11)],post=.16,doors=(.04,.26,0,1),dig=DG((0,"П")),lamps=1,actors=[P_("mayor",breath(dict(DN,np=4),.01,.4),BS+.9,6.0,-6,dict(squint=.62,sad=.35,lookx=-.5)),M_("krt",seq((0,dict(DN,Rx=-1.7,Ry=-1.0,Rz=6.4)),(.28,dict(Rx=-2.4)),(.56,dict(Rx=-1.5)),(.84,dict(Rx=-2.4)),(1.12,dict(Rx=-1.5)),(9,dict())),BS-4.7,1.4,38,dict(smile=1.3,up=.5))],cam=cv((BS-1.2,3,4.8),23,7,1.0,(BS-1.0,3,4.8),18,2,.6,f=29),**IN("bs"))
h0,hd=cut("hus",8,.0)
add("Бабушка ездит на крышу",[("05",0,4)],post=.05,doors=(.04,.28,0,1),dig=DG((0,"К")),lamps=1,fly=.35,actors=[A("gran",walk(.34,1.0,0,dict(DN,Rx=-1.6,Rz=4.6,Lx=1.6,Lz=4.6,np=-4)),lambda t,D:(RF,10.6-10.2*sm(t/D),0),0,None,dict(smile=1.4,up=.5,op=.3))],cam=cv((RF,3,5.4),27,-11,2.6,(RF,-1,4.8),19,-6,1.2,f=29),**DAY("rf sky"))
_p=wdur("05",5,6)+.08
add("Просто так",[("05",5,6)],post=.08,dig=DG((0,"К")),song=("hus",max(0,h0-_p),-6.),dance=("hus",0),actors=[P_("gran",seq((0,dict(SHRUG)),(.42,dict(HIPS)),(9,dict())),RF,-1.4,0,fx((0,dict(smile=1.,up=.6)),(.42,dict(winkL=1,smile=1.5))))],cam=cv((RF,-1,5.5),10.5,-4,.3,(RF,-1,5.6),9.2,0,.2,f=30),**DAY("rf sky"))
D_("на крыше","hus",h0,hd,"gran",cv((RF,-1,4.2),20,-10,-.6,(RF,-1,4.0),15.4,8,-1.2,f=28),dict(smile=1.4,up=.5,op=.4),loc=(RF,-1.4,0),dig=DG((0,"К")),**DAY("rf sky"))
# ================================================================ 3. Десятое окно
add("Этажей девять",[("06",0,3)],post=.04,actors=[],cam=C((FC-6,-34,5),(FC,8,9),(FC-3.5,-36,22),(FC,8,24),30,ease="io"),**DAY("fc sky"))
add("Десятое окно",[("06",4,9)],post=.20,w10=.95,actors=[],cam=C((FC+4,-38,12),(FC,8,22),(FC+1.2,-13,31.5),(FC,8,34.0),30,ease="io"),**NI("fc nsky"))
add("Слушал шахту",[("07",0,3)],post=.06,dark=1,lamps=1,dig=DG((0,"3")),doors=(99,99.1,0,1),actors=[P_("hero",breath(dict(DN,rol=-9,nr=-13,np=4,Lx=.55,Ly=-.5,Lz=5.45,Rx=-1.1,Rz=2.7),.01,.4),LD-.7,4.55,46,fx((0,dict(squint=.5,lookx=.6)),(1.1,dict(squint=0,wide=.5,up=.7,lookz=.7,lookx=.2))))],cam=cv((LD+.3,4.5,5.0),13.5,-12,.4,(LD+.3,4.5,5.1),10.6,-6,.2,f=30),**IN("ld"))
KN=[wat("07",i) for i in(6,7,8,9)];o7=wat("07",4);KNK=[KN[0]-o7,KN[1]-o7,KN[1]-o7+.26,KN[2]-o7,KN[3]-o7,KN[3]-o7+.26]
add("Сверху стучали",[("07",4,9)],post=.22,kn=[round(x+.03,2) for x in KNK],thump=[x+.03 for x in KNK],actors=[],cam=C((SH+.6,-3.6,-3.),(SH+.2,.2,40.),(SH+.6,-3.6,7.),(SH+.1,.2,46.),24,ease="io"),**IN("sh"))
STP=[.10,.62,.86]
add("И я повторил",[("08",0,2)],post=.10,thump=[x+.10 for x in STP],kn2=STP,dig=DG((0,"1")),actors=[P_("hero",lambda t:full(dict(DN,Rx=-1.2,Rz=3.4,Lx=1.2,Lz=3.4,rz=.95*max(0,1-abs(t-STP[0])/.10),lz=.95*max(0,1-abs(t-STP[1])/.10,1-abs(t-STP[2])/.10),hz=-.08*max([0]+[1-abs(t-x-.10)/.08 for x in STP]))),CB,-1.0,0,fx((0,dict(angry=.35,squint=.3)),(1.0,dict(up=.8,wide=.5))))],cam=cv((CB,0,3.6),15.5,-6,.6,(CB,0,4.4),13.6,-1,.3,f=30),**IN("cb"))
m0,md=cut("mj",8,3.9)
D_("повторил","mj",m0,md,"hero",cv((CB,0,4.8),20,9,.8,(CB,0,4.7),15.2,-4,.2,f=28),dict(squint=.35,smile=.8,up=.3),loc=(CB,-1.2,0),ride=11.,flick=1,dig=DG((0,"1")),**IN("cb"))
W9=[wat("09",i)-wat("09",0)+.02 for i in range(4)]
add("Десятый",[("09",0,3)],post=.34,song=("mj",m0+md,-9.),dance=("mj",m0+md),ride=14.,flick=1,ten=W9[3],dig=DG(*[(W9[i],d) for i,d in enumerate(("2","5","9","10"))]),actors=[W_("hero","mj",m0+md,(CB,-1.2,0),0,fx((0,dict(squint=.35,smile=.8)),(W9[3],dict(wide=1.1,up=1.,smile=0,o=.4))))],cam=cv((CB,0,6.0),17.5,-4,.3,(CB,0,8.4),11.5,0,-1.2,f=29),**IN("cb"))
# ================================================================ 4. Там жил лифт
SHK=lambda b,a=.035,s=0.:(lambda t,B=full(b):dict(B,hx=B["hx"]+a*sin(t*47+s),rol=B["rol"]+.9*sin(t*41+s),Rz=B["Rz"]+.05*sin(t*53),Lz=B["Lz"]+.05*sin(t*53+.6)))
ROPE=dict(DN,Rx=-.55,Ry=-1.62,Rz=3.75,Lx=-.02,Ly=-1.70,Lz=2.75,hz=-.35,rx=-1.15,lx=1.15,pit=-5,np=4)
add("Там жил лифт",[("10",0,2)],post=.14,rope=1,actors=[M_("lft",SHK(ROPE),MR+.6,-.6,-4,dict(sad=.7,squint=.35,lookx=-.5,lookz=-.5)),P_("hero",seq((0,dict(DN,np=-16)),(.5,dict(OOPS,np=-18,Rz=4.6,Lz=4.6)),(9,dict())),MR-4.4,-8.0,150,dict(wide=1.,up=1.))],cam=cv((MR-.4,-2,6.8),27,-7,1.4,(MR+.2,-2,6.8),20.5,-3,.4,f=28),**IN("mr"))
add("Держал верёвку двумя руками",[("10",3,7)],post=.08,rope=1,actors=[M_("lft",SHK(ROPE,.05),MR+.6,-.6,-4,dict(sad=.8,squint=.55,op=.12))],cam=cv((MR+.1,-2.3,4.9),8.6,-10,.5,(MR+.4,-2.0,7.2),9.6,0,.2,f=30,ease="io"),**IN("mr"))
add("Сорок лет",[("10",8,9)],post=.16,rope=1,web=1,actors=[M_("lft",SHK(ROPE,.03),MR+.6,-.6,-4,fx((0,dict(sad=1.1,squint=.6,lookx=.3)),(.45,dict(blink=1)),(.75,dict(blink=0,sad=1.1,squint=.55,lookx=.0,lookz=.3))))],cam=cv((MR+.9,-1,8.0),9.6,7,.1,(MR+.9,-1,7.9),8.0,3,.0,f=30),**IN("mr"))
add("Слышал все наши танцы",[("11",0,4)],post=.06,rope=1,notes=1,song=("got",0.,-17.),dance=("got",0),actors=[M_("lft",lambda t:full(dict(SHK(ROPE,.012)(t),nr=9*sin(t*8.9),hx=.16*sin(t*8.9),lz=.34*max(0,sin(t*17.8)))),MR+.6,-.6,-4,dict(blink=1,smile=1.2,up=.4))],cam=cv((MR+.2,-2,6.2),19.5,-8,1.0,(MR+.4,-2,6.4),16.6,-3,.4,f=29),**IN("mr"))
SL=.42
add("А сам не мог",[("11",5,8)],post=.05,rope=1,slip=SL,thump=[SL+.38],actors=[M_("lft",lambda t:full(dict(SHK(ROPE,.03+.05*(SL<t<SL+.6))(t),**(dict(Lx=-.02+1.6*sm(t/.3)*(1-sm((t-SL-.12)/.18)),Lz=2.75+2.7*sm(t/.3)*(1-sm((t-SL-.12)/.18)),pit=-5+16*sm((t-SL)/.12)*(1-.7*sm((t-SL-.35)/.3)),hz=-.35-.45*sm((t-SL)/.12)*(1-.6*sm((t-SL-.4)/.3)))))),MR+.6,-.6,-4,fx((0,dict(smile=.9,up=.8,lookx=.5)),(SL,dict(wide=1.3,up=1.2,op=.7,lookx=0)),(SL+.5,dict(sad=1.,squint=.4))))],cam=cv((MR+.6,-2,6.4),16.5,5,.6,(MR+.6,-2,6.4),14.5,1,.4,f=29),**IN("mr"))
add("Руки заняты",[("11",9,10)],post=.18,rope=1,tear=1,actors=[M_("lft",SHK(dict(ROPE,np=14),.02),MR+.6,-.6,-4,dict(sad=1.3,squint=.35,lookz=-.8))],cam=cv((MR+.5,-1.6,7.0),10.4,-7,.3,(MR+.5,-1.6,7.4),8.8,-4,.4,f=30),**IN("mr"))
# ================================================================ 5. Всем подъездом
RW=[("gena",-5.9),("mama",-3.6),("cop",-1.3),("hero",1.0),("mayor",3.4),("timka",5.7)]
def PULL(s=0.,a=.10):
    B=full(dict(HOLD,Rx=-.75,Ry=-1.45,Rz=3.45,Lx=.75,Ly=-1.45,Lz=3.45,hz=-.35,rx=-.9,lx=.9,rol=5,pit=-4));return lambda t:dict(B,hx=a*sin(t*2*pi*1.42+s),hz=B["hz"]-.06*abs(sin(t*2*pi*1.42+s)),np=4*sin(t*2*pi*1.42+s))
add("Мы взяли верёвку",[("12",0,2)],post=.05,rope=2,actors=[P_("hero",SHK(dict(HOLD,Rx=-.85,Ry=-1.5,Rz=3.9,Lx=.25,Ly=-1.5,Lz=3.5,hz=-.3,pit=-8,rx=-.8,lx=.8),.02),MR-2.9,-3.6,12,dict(angry=.5,squint=.4,op=.25)),P_("timka",SHK(dict(HOLD,Rx=-.5,Rz=3.8,Lx=.6,Lz=3.5,hz=-.3,pit=-8),.02,2.),MR+3.2,-3.4,-12,dict(angry=.5,squint=.4,op=.25)),M_("lft",seq((0,dict(ROPE)),(.35,dict(DN,Rx=-.85,Ry=-1.5,Rz=3.9,Lx=.85,Ly=-1.5,Lz=3.9,np=14)),(9,dict())),MR+.3,1.2,0,fx((0,dict(wide=1.,up=1.)),(.45,dict(wide=1.1,up=1.1,lookz=-.8,o=.5))))],cam=cv((MR+.3,-2,6.0),20,-8,.8,(MR+.4,-2,6.0),16.6,-2,.4,f=29),**IN("mr"))
add("Всем подъездом",[("12",3,4)],post=.12,rope=3,actors=[P_(w,PULL(i*.5),MR+x,3.6,0,(dict(angry=.6,squint=.4,op=.3),dict(blink=1,op=.4),dict(squint=.5,smile=.6))[i%3]) for i,(w,x) in enumerate(RW)]+[P_("gran",flail(0,1.6),MR-4.4,-2.6,14,dict(smile=1.2,op=.7,squint=.3)),A("sister",flail(1.,1.6),(MR+4.4,-2.6,0),-14,.72,dict(blink=1,op=.9))],cam=cv((MR+1.6,2,4.6),20,10,2.0,(MR-.1,2,4.8),24,-2,2.2,f=29),**IN("mr"))
q0,qd=cut("got",12,4.45)
D_("лифт танцует первый раз","got",q0,qd,"lft",cv((MR+.2,0,5.4),27,-9,1.6,(MR+.3,0,5.4),20.5,5,.2,f=28),lambda t:dict(smile=1.4,up=.7,op=.5,blink=1. if .9<t<1.5 or 3.0<t<3.4 else 0.),loc=(MR+.3,-4.2,0),rope=3,extra=[P_(w,PULL(i*.5,.22),MR+x,3.6,0,DF[i%4]) for i,(w,x) in enumerate(RW)],**IN("mr"))
# ================================================================ 6. По средам
add("По средам не работает",[("13",0,7)],post=.04,lamps=1,wed=1,dig=DG((0,"1")),doors=(99,99.1,0,1),actors=[P_("mayor",seq((0,dict(HIPS)),(.7,dict(PT(1,4.6),np=2)),(1.35,dict(SHRUG)),(9,dict())),LD-4.2,2.6,40,dict(angry=.4,squint=.4,op=.3)),P_("gena",breath(dict(HUG),.02,.5),LD+4.4,2.0,-30,dict(sad=.6,squint=.4))],cam=cv((LD,4,5.4),25,-6,.6,(LD,5,5.6),20.5,0,.1,f=29),**IN("ld","day"))
v0,vd=cut("vou",8,4.08);_v=wdur("13",8,9)+.08
CRT=lambda t0:[("hero","vou",(FC-4.0,-8.6,0),6,DF[1]),("sister","vou",(FC+3.6,-9.4,0),-6,DF[2],.72),("gran","vou",(FC+4.6,-5.6,0),-6,DF[3]),("mama","vou",(FC-5.2,-4.8,0),6,DF[0])]
add("Лифт танцует",[("13",8,9)],post=.06,tied=1,song=("vou",v0-_v,-7.),dance=("vou",v0-_v),actors=[W_("lft","vou",v0-_v,(FC,-4.6,0),0,DF[0])]+[W_(w,k,v0-_v,l,r,f,*o) for w,k,l,r,f,*o in CRT(0)],cam=cv((FC,-4,5.6),28,-9,1.8,(FC,-4,5.4),25,-4,1.2,f=28),**DAY("fc sky"))
D_("во дворе","vou",v0,vd,"lft",cv((FC,-4,5.4),25,-4,1.2,(FC,-4,5.0),19.5,8,-.2,f=28),DF[0],loc=(FC,-4.6,0),mates=CRT(0),tied=1,**DAY("fc sky"))
# ================================================================ 7. Снизу
o14=wat("14",0);K14=[wat("14",6)-o14+.03,wat("14",7)-o14+.03,wat("14",7)-o14+.29]
LKD=lambda **k:breath(dict(dict(DN,pit=14,np=20,Rx=-1.0,Ry=-.9,Rz=3.0,Lx=1.0,Ly=-.9,Lz=3.0),**k),.01,.5)
add("Опять постучали",[("14",0,7)],post=.16,rope=4,hole=1,kn3=[round(x,2) for x in K14],thump=K14,actors=[M_("lft",LKD(hz=-.5,np=2),MR+1.5,1.8,-4,fx((0,dict(squint=.2,lookz=-.9)),(K14[0],dict(wide=.8,up=.9,lookz=-.9)))),P_("hero",LKD(),MR-4.0,-1.2,24,fx((0,dict(lookz=-.9)),(K14[0],dict(wide=1.,up=1.,lookz=-.9)))),P_("timka",LKD(),MR+4.6,-1.8,-26,fx((0,dict(lookz=-.9)),(K14[0],dict(wide=1.,up=1.,sad=.6,lookz=-.9)))) ],cam=cv((MR,-1,4.8),24,-6,4.6,(MR,-1,4.2),18.6,2,3.4,f=29),**IN("mr"))
add("Снизу",[("15",0,0)],post=.12,rope=4,hole=1,actors=[M_("lft",LKD(hz=-.5),MR+1.3,1.8,-6,dict(wide=1.3,up=1.2,lookz=-.9,sad=.5)),P_("hero",LKD(np=10),MR-3.9,-.2,18,dict(wide=1.1,up=1.1,lookz=-.9,sad=.4)),P_("timka",dict(MOUTH,pit=12,np=18),MR+4.3,-.6,-20,dict(wide=1.2,up=1.1,lookz=-.9))],cam=C((MR+.2,-13.6,1.6),(MR+.2,0,5.6),(MR+.2,-12.4,1.3),(MR+.2,0,5.9),24),**IN("mr"))
_t=wdur("15",1,2)
add("Ниже подвала",[("15",1,2)],post=2.05,deep=(1.0,1.62,2.05),pull=1.62,actors=[],cam=C((SH-1.5,-2.2,33.),(SH-.2,.6,-40.),(SH-1.3,-1.6,-9.),(SH-.1,.4,-60.),24,ease="io"),**IN("sh"))
if __name__=="__main__":shots(("doors","dig","lamps","disco","sgn","ride","years","fly","w10","dark","kn","kn2","kn3","flick","ten","rope","web","notes","slip","tear","wed","tied","hole","deep","pull","thump"))
