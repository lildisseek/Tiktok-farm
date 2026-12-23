"""«В этом городе» 24 «Снеговик» — хронометраж. Сюжет, текст и персонажи свои."""
import sys;sys.path.insert(0,"/home/claude/town")
from tl import *
KS=.62
go(24,dict(all="allo",xm="xmas",xm_b="xmas_b",fik="fikis",lux="lux"),dict(sn1=D_SNOW,sn2=D_SNOW,sn3=D_SNOW,snk=D_SNOW,par=D_SNOW,gr1=D_SNOW,gr2=D_SNOW,gr3=D_SNOW),dict(sn1=1.35,sn2=1.2,sn3=1.4,snk=KS,par=.95,gr1=.85,gr2=.95,gr3=.85,sister=.70,timka=.86))
GK,HM,BD,MK,FR,SM,DR=300,380,460,540,620,720,820
DAY=dict(set="st hd sky",light="day",sky="day",on=("flk","win"),amb=.9);NI=dict(set="st hn nsky",light="night",sky="night",on=("flk",));IN=lambda s,k="night":dict(set=s,light="room",sky=k)
Q_=dict(jaw=lambda t:0.)
SN=lambda who,p,x,y=0.,rz=0,face=None,z=0.,sc=None,**k:A(who,p,(x,y,z),rz,sc,face or {},jaw=lambda t:0.,**k)
STDS=dict(DN,Rx=-1.7,Ry=-.3,Rz=3.6,Lx=1.7,Ly=-.3,Lz=3.6)                       # веточки в стороны
# ================================================================ 1. Лепить нельзя
EY=.42
add("Хук",[("01",0,2)],pre=.02,dur=1.27,eyes=EY,actors=[SN(w,seq((0,dict(STDS,np=6)),(EY,dict()),(EY+.12,dict(np=-4,Rz=4.2,Lz=4.2)),(1.27,dict(pit=10,Ry=-1.4,Ly=-1.4)),(9,dict())),x,y,r,fx((0,dict(blink=1)),(EY+.05*i,dict(blink=0,wide=.8,up=.7)),(EY+.45,dict(smile=.7)))) for i,(w,x,y,r) in enumerate((("sn1",0,-3.4,0),("sn2",-6.0,1.6,8),("sn3",6.2,2.2,-8)))],cam=cv((0,-2,5.8),25,-7,-2.2,(0,-3,6.2),16.5,1,-2.4,f=28,ease="in"),**NI)
add("Лепить нельзя",[("02",0,2)],post=.05,actors=[P_("cop",wag(HIPS,1),.6,-5.0,-16,dict(angry=.8,squint=.3,op=.2)),P_("timka",seq((0,dict(DN,Rx=-.4,Ry=-1.3,Rz=3.0,Lx=.4,Ly=-1.3,Lz=3.0,np=14)),(.7,dict(np=18,ny=-20)),(9,dict())),-3.2,-6.4,26,dict(sad=.9,up=.4,lookz=-.4))],cam=cv((1.0,-5,5.0),21,-8,1.0,(.9,-5,4.9),18.5,-2,.6,f=30),**dict(DAY,on=("flk","win","sgn","ball")))
add("Они запоминают",[("02",3,7)],post=.05,actors=[SN("sn1",breath(dict(STDS),.01,.5),0,-2.0,0,lambda t:dict(lookx=-1.05+2.1*sm((t-.15)/1.35),squint=.35,angry=.25)),A("timka",walk(.46,.8,0,DN),lambda t,D:(-4.6+9.2*t/D,-4.7,0),88,None,dict(smile=.8))],cam=cv((0,-2,6.6),16.5,0,.9,(0,-2,6.8),13.4,0,.7,f=30),**dict(DAY,on=("flk","win","ruka")))
BLK=dict(DN,Rx=-1.0,Ry=-.5,Rz=2.6,Lx=1.0,Ly=-.5,Lz=2.6,rx=-.42,lx=.42)
add("Ночью приходят греться",[("02",8,11)],post=.12,bed=1,actors=[A("timka",lambda t:full(dict(BLK,hx=.04*sin(t*52),np=6,ny=26*sm((t-.45)/.25))),(BD-2.2,-1.35,3.05),0,None,fx((0,dict(squint=.4)),(.5,dict(wide=1.2,up=1.1,lookx=.8))),rxf=lambda t:-78),SN("sn2",breath(dict(STDS,np=2),.02,.5),BD+2.5,-1.7,0,dict(blink=.92,smile=1.2),z=2.75,sc=1.0,rxf=lambda t:-78)],cam=C((BD+.2,-11.5,15.2),(BD+.2,2.2,4.0),(BD+.2,-9.0,13.6),(BD+.2,2.7,4.0),29),**IN("bdr"))
# ================================================================ 2. Гена слепил троих
add("Гена слепил троих",[("03",0,3)],post=.03,actors=[P_("gena",seq((0,dict(DN)),(.35,dict(STAR,Rz=4.4,Lz=4.4,np=-8)),(9,dict())),0,-8.6,0,dict(smile=1.4,squint=.2,up=.5))]+[SN(w,STDS,x,-3.6,r,dict(smile=.2,lookz=-.2,lookx=l)) for w,x,r,l in(("sn1",0,0,0),("sn2",-5.4,8,.4),("sn3",5.6,-8,-.4))],cam=cv((0,-6,5.4),24,-7,1.2,(0,-6,5.4),21,-2,.8,f=29),**DAY)
SHV=lambda b,s=0.,a=.05:(lambda t,B=full(b):dict(B,hx=a*sin(t*50+s),rol=B["rol"]+1.4*sin(t*44+s),np=B["np"]+2*sin(t*47)))
add("На кухне минус двадцать",[("03",4,10)],post=.14,actors=[P_("gena",SHV(dict(CLASP,np=6)),GK-3.0,-6.6,12,dict(sad=.8,op=.25,wide=.4,up=.6)),SN("sn1",breath(dict(CHR,Rx=-1.2,Lx=1.2,Rz=3.3,Lz=3.3),.02,.6),GK+.6,2.6,0,dict(smile=.9,squint=.2),z=.9),SN("sn2",breath(dict(CHR,Rx=-1.2,Lx=1.2,Rz=3.3,Lz=3.3),.02,.7),GK-5.6,2.4,16,dict(smile=.7),z=.9),SN("sn3",seq((0,dict(CHR,Rx=-1.2,Lx=.9,Ly=-1.5,Rz=3.3,Lz=4.4)),(.8,dict(Lz=3.6)),(1.6,dict(Lz=4.4)),(9,dict())),GK+6.6,2.4,-16,dict(smile=1.,up=.4),z=.9)],cam=cv((GK+.2,-1,6.2),26,-8,1.8,(GK-.2,-2,5.8),20.5,-2,.8,f=29),on=("ice","bln"),**IN("gk","day"))
# ================================================================ 3. Маленький друг
NS=wat("04",3)+.05
add("Сестра слепила одного",[("04",0,4)],post=.03,nose=NS,actors=[P_("sister",seq((0,dict(DN,Lx=.7,Ly=-1.4,Lz=3.4,Rx=-1.2)),(NS-.05,dict(Lx=.35,Ly=-2.0,Lz=4.4)),(NS+.35,dict(Lx=.8,Ly=-1.2,Lz=3.4,pit=0)),(9,dict())),-1.75,-8.6,62,dict(smile=1.2,up=.6,op=.2)),SN("snk",STDS,1.35,-7.9,-22,fx((0,dict(blink=.0,wide=.2)),(NS,dict(blink=1)),(NS+.2,dict(blink=0,smile=.6,up=.4))))],cam=cv((-.1,-8,3.3),12.6,-10,1.0,(0,-8,3.2),10.4,-3,.6,f=30),**DAY)
add("Маленького",[("04",5,5)],post=.07,actors=[P_("sister",seq((0,dict(DN,Lx=.9,Ly=-.1,Lz=6.1)),(.35,dict(Lx=2.1,Ly=-.1,Lz=5.6)),(9,dict())),-1.25,-8.2,4,dict(smile=1.2,lookx=.7,up=.5)),SN("snk",STDS,1.35,-8.0,-4,dict(smile=.5,lookx=-.7,lookz=.4))],cam=cv((0,-8,3.0),10.6,3,.4,(0,-8,3.0),9.8,1,.3,f=30),**DAY)
HGA=dict(DN,Rx=-.75,Ry=-1.65,Rz=3.6,Lx=.75,Ly=-1.65,Lz=3.6,pit=6,nr=10)
add("Чтобы был друг",[("04",6,8)],post=.05,actors=[P_("sister",seq((0,dict(HGA,Rx=-1.4,Lx=1.4)),(.4,dict(HGA)),(9,dict())),-.75,-8.7,74,dict(blink=1,smile=1.4)),SN("snk",dict(STDS,nr=-8),1.0,-8.3,-30,fx((0,dict(smile=.5)),(.45,dict(blink=1,smile=1.2))))],cam=cv((.1,-8.4,3.1),10.4,-6,.5,(.1,-8.4,3.2),8.8,0,.3,f=30),**DAY)
a0,ad=cut("all",8,5.36)
D_("сестра одна","all",a0,ad,"sister",cv((.3,-8,3.7),18,-11,1.4,(.3,-8,3.4),14.2,5,.5,f=28),dict(smile=1.4,up=.6,op=.4),loc=(-1.9,-9.0,0),extra=[SN("snk",breath(STDS,.008,.4),2.7,-7.6,-24,lambda t:dict(lookx=-.8+.35*sin(t*5.3),up=.5,smile=.5+.5*sm((t-1.2)/.8),wide=.2))],**DAY)
# ================================================================ 4. Ночью
KN_=[.30,.52,.74]
add("Ночью он постучал",[("05",0,2)],post=.08,knocks=KN_,actors=[SN("snk",lambda t:full(dict(STDS,Lx=.9,Ly=-1.5-.55*max([float(np.exp(-((t-z)/.06)**2)) for z in KN_]),Lz=4.6,np=-4)),DR-.4,3.3,150,dict(up=.6,smile=.4,lookx=.3))],cam=cv((DR,2,3.6),14.5,-30,1.4,(DR,3,3.4),11.5,-24,.9,f=30),**dict(IN("door nsky"),light="night",amb=1.2,on=("flk2",)))
OPN=.12
add("Она открыла",[("05",3,4)],post=.12,opn=OPN,actors=[SN("snk",breath(dict(STDS),.02,.8),HM-6.6,6.2,8,fx((0,dict(up=.6,wide=.4)),(.6,dict(smile=1.3,up=.8)))),P_("sister",seq((0,dict(DN,Rx=-1.2,Ry=-1.5,Rz=3.4)),(.5,dict(CLASP,Rz=4.4,Lz=4.4)),(9,dict())),HM-3.2,1.6,148,{})],cam=cv((HM-5.2,4,4.4),17,14,1.0,(HM-5.6,5,4.0),13.5,9,.6,f=30),**IN("hm"))
x0,xd=cut("xm",8,2.62)
_p=wdur("05",5,8)+.10
add("Научила танцевать",[("05",5,8)],post=.07,song=("xm",x0-_p,-5.),dance=("xm",max(0,x0-_p)),actors=[W_("sister","xm",max(0,x0-_p),(HM-2.0,-6.4,0),14,dict(smile=1.3,up=.6,op=.3)),SN("snk",seq((0,dict(STDS,ny=-34,np=4)),(.5,dict(Rz=4.6,Lz=2.9,rol=6)),(.95,dict(Rz=2.9,Lz=4.6,rol=-6)),(1.3,dict(Rz=4.6,Lz=2.9,rol=6)),(9,dict())),HM+2.2,-6.0,-10,dict(up=.7,wide=.4,lookx=-.7))],cam=cv((HM,-6,3.6),17.5,-9,1.2,(HM,-6,3.4),15,-2,.7,f=29),**IN("hm"))
D_("вдвоём","xm",x0,xd,"sister",cv((HM,-6,3.6),17.5,9,1.2,(HM,-6,3.3),13.6,-7,.5,f=28),dict(smile=1.4,op=.5,up=.6),loc=(HM-2.0,-6.8,0),mates=[("snk","xm",(HM+2.1,-6.4,0),-4,dict(smile=1.4,up=.7,op=.4))],**IN("hm"))
# ================================================================ 5. Он таял
add("Танцевать нельзя",[("06",0,3)],post=.04,song=("xm",x0+xd,-10.),dance=("xm",x0+xd),drip_=1,actors=[W_("snk","xm",x0+xd,(HM+1.2,-6.6,0),0,fx((0,dict(smile=1.3,up=.6)),(.7,dict(smile=.8,up=.8,lookz=-.7)))),],cam=cv((HM+1.1,-6.6,3.3),10.2,-6,.4,(HM+1.1,-6.6,3.2),8.2,0,.3,f=30),**IN("hm"))
add("Становится тепло",[("06",4,7)],post=.05,heat=1,song=("xm",x0+xd+1.6,-10.),dance=("xm",x0+xd+1.6),actors=[W_("snk","xm",x0+xd+1.6,(HM+4.0,-1.2,0),-6,HAPPY),W_("sister","xm_b",x0+xd+1.6,(HM+8.4,.4,0),-14,HAPPY,main="xm")],cam=cv((HM+6.0,4,6.2),16.5,-6,.4,(HM+6.0,4,6.6),13.4,-2,.1,f=30),**IN("hm"))
f0,fd=cut("fik",8,5.3)
_m=[("07",0,1),("07",2,4),("07",5,10)];_L=[wdur(*x) for x in _m];_t=f0-sum(_L)-.45
def MELT(a,b,D=1.):return lambda t:a+(b-a)*sm(t/D)
P1=(HM+1.5,-6.6,0)
add("Он таял",[("07",0,1)],post=.08,melt=(.35,.75),song=("fik",_t,-6.),dance=("fik",_t),drip_=2,actors=[W_("snk","fik",_t,P1,0,dict(smile=1.,sad=.5,up=.5),sc=1.)],cam=cv((HM+1.5,-6.6,3.0),11.0,8,1.0,(HM+1.5,-6.6,2.8),10.0,4,.8,f=30),**IN("hm"))
st.shots[-1]["actors"][0]["scf"]=MELT(.60,.53,.8)
add("Не останавливался",[("07",2,4)],post=.06,melt=(.75,1.25),song=("fik",_t+_L[0]+.11,-6.),dance=("fik",_t+_L[0]+.11),drip_=2,actors=[W_("snk","fik",_t+_L[0]+.11,P1,0,dict(smile=1.4,op=.5,up=.6)),W_("sister","fik",_t+_L[0]+.11,(HM-2.4,-7.4,0),10,dict(blink=1,smile=1.4))],cam=cv((HM-.2,-6.8,3.2),15.5,-6,1.0,(HM-.2,-6.8,3.0),14,-2,.7,f=29),**IN("hm"))
st.shots[-1]["actors"][0]["scf"]=MELT(.53,.45,1.1)
_t3=round(f0-_L[2]-.12,3)
add("Первый раз позвали",[("07",5,10)],post=.09,melt=(1.25,1.8),song=("fik",_t3,-6.),dance=("fik",_t3),drip_=2,actors=[W_("snk","fik",_t3,P1,0,lambda t:dict(sad=.9,smile=1.4,up=.5,blink=.35))],cam=cv((HM+1.5,-6.6,2.5),8.6,-7,.5,(HM+1.5,-6.6,2.2),6.4,0,.3,f=30),**IN("hm"))
st.shots[-1]["actors"][0]["scf"]=MELT(.45,.37,2.)
D_("последний","fik",f0,fd,"snk",cv((HM+.5,-6.6,2.5),11.0,8,.9,(HM+.8,-6.6,1.75),8.0,-3,.7,f=28),lambda t:dict(smile=1.4,op=.4,up=.6,sad=.3),loc=P1,mates=[("sister","fik",(HM-1.7,-1.9,0),8,dict(blink=1,smile=1.4),.70)],melt=(1.8,2.9),drip_=2,**IN("hm"))
st.shots[-1]["actors"][0]["scf"]=MELT(.37,.16,fd)
# ================================================================ 6. Банка
add("Остались лужа шарф морковка",[("08",0,6)],post=.30,morn=1,actors=[A("sister",breath(dict(HUG,np=20),.02,.5),(HM+.3,-2.5,0),0,None,dict(sad=1.3,squint=.3,lookz=-.7))],cam=C((HM+.3,-19.5,7.4),(HM+.3,-5.6,2.4),(HM+.3,-16.2,6.6),(HM+.3,-6.2,1.7),30,ease="io"),**IN("hm","day"))
SQ=dict(HUG,hz=-.5,pit=16,np=16,Rx=-.30,Ry=-2.2,Rz=3.9,Lx=.30,Ly=-2.2,Lz=3.9)
add("Собрала его в банку",[("09",0,4)],post=.02,squz=1,morn=1,actors=[A("sister",lambda t:full(dict(SQ,Rx=-.24-.12*sin(t*9),Lx=.24+.12*sin(t*9),Rz=3.9+.1*sin(t*9),Lz=3.9+.1*sin(t*9))),(HM-.3,-5.4,0),0,None,dict(sad=.7,squint=.2,lookz=-.8))],cam=cv((HM-.2,-6.4,2.5),12.6,-13,1.5,(HM-.2,-6.4,2.4),10.6,-7,1.1,f=30),jar=(.10,.45),**IN("hm","day"))
add("Всего",[("09",5,5)],post=.08,morn=1,jar=(.45,.72),jarcl=1,actors=[],cam=cv((HM-.2,-7.7,1.05),5.4,6,.5,(HM-.2,-7.7,1.05),4.8,2,.35,f=30),**IN("hm","day"))
add("Даже с ковра",[("09",6,8)],post=.10,morn=1,wring=1,jar=(.72,1.),actors=[A("sister",lambda t:full(dict(DN,Rx=-.95,Ry=-1.35,Rz=3.75+.2*sin(t*13),Lx=.95,Ly=-1.35,Lz=3.75-.2*sin(t*13),pit=6,np=4,rol=4*sin(t*13))),(HM-.2,-5.6,0),0,None,dict(angry=.6,squint=.4,op=.2))],cam=cv((HM-.2,-6.4,2.7),12.6,4,1.3,(HM-.2,-6.4,2.6),11.2,0,1.1,f=30),**IN("hm","day"))
FO=.16
add("Поставила в холодильник",[("09",9,12)],post=.24,fopen=FO,put=.80,actors=[P_("sister",seq((0,dict(DN,Rx=-.5,Ry=-1.6,Rz=3.6,Lx=.5,Ly=-1.6,Lz=3.6)),(.45,dict()),(.80,dict(Ry=-2.3,Rz=4.3,Ly=-2.3,Lz=4.3,pit=12)),(1.05,dict(Rx=-.6,Ry=-1.0,Rz=3.4,Lx=1.1,Ly=-.7,Lz=5.0,pit=0)),(9,dict())),FR-.9,1.4,0,fx((0,dict(sad=.4,up=.4)),(.95,dict(sad=.5,smile=.9,up=.6,lookx=.5,lookz=-.4))),z=1.6)],cam=cv((FR,0,5.2),14.2,3,.5,(FR,0,5.2),12.6,0,.4,f=30),**IN("fri","day"))
# ================================================================ 7. Чайник
add("Мама захотела чаю",[("10",0,5)],post=.05,pour=1,actors=[P_("mama",seq((0,dict(DN,Lx=.7,Ly=-1.6,Lz=4.4,np=6)),(.7,dict(Lx=1.25,Ly=-1.75,Lz=5.1)),(9,dict())),MK-1.6,-1.4,24,dict(smile=.7,squint=.3,lookz=-.5,lookx=.5))],cam=cv((MK+.4,0,5.6),17.5,-9,1.0,(MK+.5,0,5.6),15,-3,.7,f=30),**IN("mk","day"))
add("Сестра закричала",[("11",0,1)],post=.06,actors=[A("sister",lambda t:full(dict(walk(.34,1.2,0,dict(DN,pit=14,np=-16),0.)(t),Rx=-1.0,Ry=-2.0,Rz=4.7,Lx=1.0,Ly=-2.0,Lz=4.7)),lambda t,D:(MK-6.4+1.2*t,2.6-7.0*t,.2*abs(sin(t*16))),10,None,dict(wide=1.3,up=1.2,op=1.5,sad=.7))],cam=cv((MK-5.8,-2,3.6),14.5,6,.6,(MK-5.6,-3.4,3.4),12.0,2,.3,f=28),streak=1,**IN("mk","day"))
add("Чайник уже кипел",[("11",2,5)],post=.06,boil=1,actors=[P_("sister",seq((0,dict(OOPS,np=-8)),(9,dict())),MK-1.9,-2.8,28,dict(wide=1.2,up=1.1,sad=.9,op=.6,lookx=.6))],cam=cv((MK-.5,0,4.6),14.5,-7,.7,(MK-.3,0,4.7),12.4,-3,.4,f=30),**IN("mk","day"))
l0,ld=cut("lux",8,3.5)
_q=wdur("12",0,2)+.10;PZ=4.4
FLT=lambda t:(MK+.4,.0,PZ+.22*sin(t*3.2))
add("Пар станцевал",[("12",0,2)],post=.07,boil=2,grow=1,song=("lux",l0-_q,-4.),dance=("lux",max(0,l0-_q)),actors=[W_("par","lux",max(0,l0-_q),(MK+.4,.0,PZ),0,dict(blink=.0,smile=1.2,up=.6)),P_("sister",seq((0,dict(OOPS,np=-14)),(.8,dict(CLASP,np=-18)),(9,dict())),MK-3.3,-3.6,34,fx((0,dict(sad=.8,wide=.8,up=1.)),(.8,dict(sad=.2,smile=1.3,wide=.8,up=1.)))),P_("mama",seq((0,dict(OOPS,np=-12)),(9,dict())),MK+4.4,-2.4,-30,WOW)],cam=cv((MK+.4,-1,6.0),22,8,.4,(MK+.4,-1,6.3),20.5,3,.0,f=28),**IN("mk","day"))
st.shots[-1]["actors"][0]["scf"]=lambda t:.95*max(.02,eo(min(1,t/.75),2))
D_("пар","lux",l0,ld,"par",cv((MK+.4,-1,6.0),23.5,-10,.6,(MK+.4,-1,6.0),20.4,7,-.2,f=28),dict(smile=1.4,op=.4,up=.6),loc=(MK+.4,.0,PZ),mates=[("sister","lux",(MK-3.1,-4.2,0),10,dict(smile=1.4,op=.5,up=.7),.70),("mama","lux",(MK+4.2,-3.6,0),-10,DF[1])],boil=2,**IN("mk","day"))
# ================================================================ 8. Облако
WX,WZ=MK-9.0,13.2
add("Вылетел в форточку",[("13",0,3)],post=.03,actors=[SN("par",lambda t:full(dict(DN,Rx=-1.0,Ry=-1.6,Rz=5.2,Lx=1.6,Ly=-.6,Lz=5.2+.5*sin(t*14),pit=18)),0,0,40,dict(smile=1.3,up=.6)),P_("sister",WV_(5.6) if 0 else (lambda t:full(dict(DN,Lx=1.2,Ly=-.8,Lz=5.9+.35*sin(t*15),np=-18))),MK-3.0,-4.6,-120,dict(smile=1.2,up=.7))],cam=cv((MK-4.4,2,8.4),23,10,1.0,(MK-5.6,3,9.6),19,4,.4,f=29),**IN("mk","day"))
st.shots[-1]["actors"][0]["loc"]=lambda t,D:(MK+.4+(WX-MK-.4)*sm(t/(D*.92)),0+7.2*sm(t/(D*.92)),PZ+(WZ-1.0-PZ)*sm(t/(D*.92))+1.2*sin(min(1,t/D)*3.14))
st.shots[-1]["actors"][0]["scf"]=lambda t:.95-.70*sm((t-.35)/.75)
add("Стал облаком",[("13",4,6)],post=.06,cloud=dict(par=lambda t:.35+.75*eo(min(1,t/.9),2)),actors=[SN("par",lambda t:full(dict(DN,Rx=-2.0,Ry=-.4,Rz=4.6+.3*sin(t*6),Lx=2.0,Ly=-.4,Lz=4.6-.3*sin(t*6))),0,-1.0,0,dict(smile=1.4,up=.7),z=0),P_("sister",dict(DN,np=-34,Rx=-1.6,Ry=-.7,Rz=5.2,Lx=1.6,Ly=-.7,Lz=5.2),-2.4,-7.6,170,{})],cam=cv((0,-3,9.0),25,-5,-6.0,(0,-3,11.0),23,0,-8.0,f=28),**dict(DAY,on=("win",)))
st.shots[-1]["actors"][0]["loc"]=lambda t,D:(0,-1.0,8.0+5.2*eo(min(1,t/D),2));st.shots[-1]["actors"][0]["scf"]=lambda t:.5+.9*eo(min(1,t/.9),2)
CP=lambda t:full(dict(DN,Rx=-1.4,Ry=-.9,Rz=3.4,Lx=1.0,Ly=-1.0,Lz=4.4,np=18,nr=8*sin(t*2)))
add("Летом тень",[("13",7,11)],post=.03,shade=1,cloud=dict(par=1.15),actors=[SN("par",CP,SM-1.4,-4.0,0,dict(smile=1.2,squint=.3,lookz=-.8),z=9.6,sc=1.2),A("sister",breath(dict(HUG,Rx=-1.3,Ry=.4,Rz=1.4,Lx=.5,Ly=-1.2,Lz=3.9,np=-6),.02,.6),(SM-1.4,-6.2,.1),0,None,dict(smile=1.2,blink=.9)),P_("hero",lambda t:full(dict(DN,Lx=.7,Ly=-1.0,Lz=4.9+.4*sin(t*17),np=8,pit=8,Rx=-1.2)),SM+4.6,-5.2,-14,dict(squint=.6,sad=.6,op=.4)),P_("timka",dict(LO,np=16),SM-6.8,-4.4,14,dict(squint=.6,sad=.6,op=.5))],cam=cv((SM-.6,-5,6.0),24,-8,1.6,(SM-.8,-5,6.2),21,-2,.8,f=29),on=("sum",),**dict(set="mdw sky",light="day",sky="day"))
add("Зимой снег",[("13",12,15)],post=.03,only=1,cloud=dict(par=1.15),actors=[SN("par",lambda t:full(dict(DN,Rx=-.9,Ry=-1.1,Rz=3.0+.4*sin(t*16),Lx=.9,Ly=-1.1,Lz=3.0-.4*sin(t*16),np=16)),SM-1.4,-4.0,0,dict(smile=1.4,lookz=-.8),z=9.6,sc=1.2),A("sister",lambda t:joy(t,.70,.35),(SM-1.4,-6.4,.15),0,None,dict(smile=1.4,op=.7,up=.8))],cam=cv((SM-1.4,-5,6.6),23.5,6,1.0,(SM-1.4,-5,6.7),21.5,2,.6,f=29),on=("bare","win"),**dict(set="mdw sky",light="day",sky="day",sunk=.75))
add("Только ей",[("13",16,17)],post=.30,only=1,cloud=dict(par=1.15),actors=[SN("par",lambda t:full(dict(DN,Rx=-.9,Ry=-1.1,Rz=3.0+.4*sin(t*16),Lx=.9,Ly=-1.1,Lz=3.0-.4*sin(t*16),np=16)),SM-1.4,-4.0,0,dict(smile=1.4,lookz=-.8),z=9.6,sc=1.2),A("sister",dict(HU,Rx=-1.5,Lx=1.5,np=-14),(SM-1.4,-6.4,.15),0,None,dict(blink=1,smile=1.4)),P_("hero",dict(DN,np=-14),SM+5.4,-5.6,-40,dict(sad=.6,up=.7,lookx=-.6)),P_("timka",dict(DN,np=-14),SM-7.6,-5.2,40,dict(sad=.6,up=.7,lookx=.6)),P_("mama",dict(CLASP),SM+8.2,-1.6,-34,dict(smile=1.,up=.5))],cam=cv((SM-.4,-5,6.0),27,-3,1.4,(SM-.4,-5,6.2),29,0,1.6,f=28),on=("bare","win"),**dict(set="mdw sky",light="day",sky="day",sunk=.75))
# ================================================================ 9. А у Гены дождь
GRP=[("gr1",-5.0,-1.2,9.4,10),("gr2",0.2,-2.6,10.8,0),("gr3",5.4,-1.2,9.6,-10)]
GRC=lambda s:(lambda t:full(dict(DN,Rx=.42,Ry=-1.05,Rz=3.42,Lx=-.42,Ly=-1.16,Lz=3.16,np=20,ny=6*sin(t*1.7+s))))
add("Над Геной дождь",[("14",0,6)],post=.04,rain=1,cloud={w:.92 for w,*_ in GRP},actors=[P_("gena",SHV(dict(DN,Rx=-.35,Ry=-1.0,Rz=4.3,np=4),0,.02),0.2,-7.0,0,dict(sad=.9,squint=.5))]+[SN(w,GRC(i),x,y,r,dict(angry=1.1,squint=.3,lookz=-.9),z=z) for i,(w,x,y,z,r) in enumerate(GRP)]+[A("j6",walk(.5,.75,0,DN),lambda t,D:(-8.4+1.5*t,-1.0,0),84,None,HAPPY)],cam=cv((.2,-5,7.0),29,-7,1.0,(.2,-5,7.2),25.5,-1,.0,f=28),on=("umb",),**dict(set="st hd sky",light="day",sky="day",amb=.9))
ZP=wdur("14",7,10)+.42
add("Своих выгнал",[("14",7,10)],post=1.38,rain=1,zap=ZP,cloud={w:.92 for w,*_ in GRP},actors=[P_("gena",seq((0,dict(DN,Rx=-.35,Ry=-1.0,Rz=4.3,np=-4)),(.8,dict(np=-22)),(ZP-.02,dict()),(ZP+.02,dict(STAR,Rz=4.6,Lz=4.6,np=0,hz=.3)),(ZP+.22,dict(DN,np=6,hz=0,Rx=-1.45,Rz=2.57)),(9,dict())),.2,-7.0,0,fx((0,dict(sad=.6,squint=.4)),(.8,dict(up=.8,sad=.8,lookz=.9)),(ZP,dict(wide=1.4,up=1.3,o=1.)),(ZP+.25,dict(blink=1,sad=.6)),(ZP+.65,dict(blink=0,squint=.4,sad=.9))))]+[SN(w,GRC(i),x,y,r,fx((0,dict(angry=1.1,squint=.3,lookz=-.9)),(ZP+.12,dict(angry=.6,smile=1.3,squint=.4))),z=z) for i,(w,x,y,z,r) in enumerate(GRP)],cam=cv((.2,-5,7.4),24,0,-.6,(.2,-5,7.0),19.8,0,-.4,f=28),on=("umb",),**dict(set="st hd sky",light="day",sky="day",amb=.9))
if __name__=="__main__":shots(("eyes","bed","nose","knocks","opn","drip_","heat","melt","morn","squz","jar","jarcl","wring","fopen","put","pour","streak","boil","grow","shade","only","rain","zap","thump"))
