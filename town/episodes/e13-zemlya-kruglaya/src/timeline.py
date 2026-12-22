"""«В этом городе» 13 «Земля круглая» — хронометраж. Порядок сцен — по образцу 7714165876265618718; текст, погоня по кругу и финал со школой свои."""
import sys
sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep13")
from act import *
from dims import *
from world import *
start("/home/claude/ep13","/home/claude/ep13/voice",1.28,dict(run="run",ras="ras1",sta="ras2",tok="tok",whip="whip"),dict(nash=D_NASH,wolf=D_WOLF,pickle=D_PICK,rob=D_ROB,kos=D_KOS,zel=D_ZEL,bob=D_BOB,mor=D_MOR),dict(nash=GN,wolf=GW,sister=.70,timka=.86))
exec(open("/home/claude/ep13/cuts.py").read())
G_=dict(set="g");PL=dict(set="pl");HD=dict(set="hd");YD=dict(set="yd");SP=dict(set="sp",light="day",sky="void",amb=2.6,v=0,sunrot=(.2545,-.895,0.),rimk=.8)
# ---------------------------------------------------------------- бег
def runm(per=.93,amp=1.30,ph=0.,**k):
    """бег чудищ: корпус вперёд, руки машут"""
    b=dict(DN,pit=15,np=-9,Rx=-1.9,Ry=-.9,Rz=3.5,Lx=1.9,Ly=-.9,Lz=3.5);b.update(k);w=walk(per,amp,.10,b,1.30);return lambda t:w(t+ph)
def chase(per=.93,ph=0.,**k):return runm(per,1.3,ph,**{**dict(pit=20,np=8,Rx=-1.6,Ry=-2.3,Rz=4.6,Lx=1.6,Ly=-2.3,Lz=4.6),**k})          # тянет лапы вперёд
def back(per=.93,ph=0.,s=1,**k):return runm(per,1.3,ph,**{**dict(ny=62*s,yaw=26*s,np=-2,Rx=-1.5,Rz=4.6,Lx=1.5,Lz=4.6),**k})                 # бежит и оглядывается
JW=lambda a=.35,b=.25,f=7.:(lambda t:a+b*abs(sin(t*f)))
PF=dict(wide=1.1,up=1.0,sad=.7);AF=dict(angry=.9,squint=.15)
M_=lambda who,p,loc=(0,0,0),sc=8.,rz=0,face=None,jaw=None,**k:A(who,p,loc,rz,sc,face or {},jaw=jaw or JW(),**k)
nash=lambda p=None,loc=(0,0,0),sc=GN,rz=0,face=None,**k:M_("nash",p or runm(),loc,sc,rz,face or PF,**k)
wolf=lambda p=None,loc=(0,0,0),sc=GW,rz=0,face=None,**k:M_("wolf",p or chase(),loc,sc,rz,face or AF,**k)
HP_=.465                                                                                       # площадка подпрыгивает в такт бегу
bn=lambda t,a=.55,ph=0.:a*abs(sin(pi*(t+ph)/HP_))
B_=lambda x,y,z=0.,a=.55,ph=0.:(lambda t,D:(x,y,z+bn(t,a,ph)))
P_=lambda who,p,x,y,rz=0,face=None,z=0.,a=.55,ph=0.,**k:A(who,p,B_(x,y,z,a,ph),rz,None,face or {},**k)
KJ=lambda t:.18+.22*abs(sin(t*6.76))
# ================================================================ 1. Живём на спине
add("Хук",[("01",0,2)],pre=.02,dur=1.12,dust=((0,6,8.),(16,100,19.)),actors=[nash(runm()),wolf(chase(ph=.2),(16,96,0))],cam=C((-28,-132,15),(2,14,62),(-20,-120,14),(3,14,63),26),**G_)
add("На спине у монстра",[("02",0,5)],post=.05,dust=((0,6,8.),),actors=[nash(runm())],cam=C((-78,-78,88),(1,7,55),(-64,-70,82),(1,8,56),28),**G_)
add("От монстра побольше",[("02",6,10)],post=.06,dust=((0,-16,8.),(0,66,19.)),actors=[nash(runm(),(0,-24,0)),wolf(chase(ph=.1),(0,66,0),rz=0)],cam=C((-236,16,46),(0,26,72),(-222,4,42),(0,20,70),27),**G_)
mdance("бег","run",RU0,2.79,"nash",C((-10,-112,8),(1,8,45),(5,-102,8),(1,8,44),27),fx((0,dict(wide=.9,up=1.)),(1.4,dict(squint=.2,up=.6)),(2.2,dict(wide=1.2,up=1.1,sad=.5))),sc=GN,opt=dict(hi=.25),dust=((0,6,8.),(20,78,15.)),akw=dict(jaw=KJ),extra=[M_("wolf",None,(20,72,0),15.,0,AF,mc=mc("run",RU0,hi=.25))],**G_)
add("Тот от ещё большего",[("03",0,5)],post=.10,dust=((-34,60,16.),(80,250,44.)),actors=[wolf(back(ph=.1),(-36,60,0),16.,face=PF),M_("bob",chase(1.2,.3),(92,262,0),46.,-10,dict(angry=.8))],cam=C((-30,-112,12),(14,120,112),(-22,-102,11),(14,120,116),21),**G_)
# ================================================================ 2. Вперёд никто не смотрит
LOOK=lambda i:breath(dict(DN,np=-9+2*(i%3),Rx=-1.3-.1*(i%2),Lx=1.3,Ry=-.3*(i%2)),.03,.7+.1*i)
W_=lambda y=250,z=GZ,ph=0.,x=0.,p=None,face=None,**k:wolf(p or chase(ph=ph),(x,y,z),HW,face=face,**k)
add("Никто не смотрит",[("04",0,6)],post=.10,crowd="bk",rail=1,actors=[W_(262)]+[P_(w,LOOK(i),x,22+.5*(i%2),180,ph=.05*i) for i,(w,x) in enumerate((("mayor",-6.8),("gran",-3.4),("hero",0),("cop",3.5),("mama",6.9)))],cam=C((-3.2,-7,8.6),(0,40,15.5),(-2.0,-3.5,8.2),(0,40,15.0),25),**PL)
FR=lambda i:fx((0,dict(up=.8,wide=.6,sad=.6)),(.35+.06*i,dict(up=1.1,wide=1.1,sad=.8,op=.35)))
add("Только назад",[("04",7,8)],post=.16,rail=0,actors=[P_(w,breath(dict(DN,np=-14,Rx=-1.0,Ry=-1.0,Rz=3.2,Lx=1.0,Ly=-1.0,Lz=3.2),.03,1.+.1*i),x,22,180,FR(i),ph=.05*i) for i,(w,x) in enumerate((("mayor",-6.8),("gran",-3.4),("hero",0),("cop",3.5),("mama",6.9)))],frow=1,cam=C((2.4,44,5.2),(0,22,5.6),(1.6,41.5,5.2),(0,22,5.6),33),**PL)
SOUP=dict(DN,np=12,pit=12,Rx=-1.2,Ry=-1.0,Rz=2.9,Lx=1.2,Ly=-1.0,Lz=2.9)
add("Суп через трубочку",[("05",0,4)],post=.05,soup=1,actors=[P_("hero",breath(SOUP,.03,1.),0,-3.05,0,fx((0,dict(o=.8,lookz=-.6)),(.9,dict(o=1,up=.7,lookz=-.2)))),P_("sister",breath(SOUP,.03,1.1),-3.9,-3.4,16,dict(o=1,lookz=-.4)),P_("timka",breath(SOUP,.03,.9),3.9,-3.3,-16,dict(o=1,up=.6))],cam=C((1.6,-22.5,7.6),(0,-3,4.7),(1.0,-20.4,7.2),(0,-3,4.6),29),**PL)
J2=lambda t:2.5*max(0,sin(pi*(t-.18)/.72)) if .18<t<.90 else (2.5*max(0,sin(pi*(t-1.0)/.72)) if t>1.0 else 0)
CUT=lambda t:full(dict(DN,Rx=-.62,Ry=-1.5,Rz=5.2+.12*sin(t*30),Lx=1.5,Ly=-.9,Lz=3.9,rz=.8*min(1,J2(t)),lz=.5*min(1,J2(t)),ry=.5*min(1,J2(t)),pit=6))
add("Стрижёт в прыжке",[("05",5,8)],post=.05,barb=1,snip=(.52,1.34),actors=[A("courier",breath(dict(SIT,hz=-1.35,pit=4,np=0,Rx=-1.2,Ry=-.9,Rz=1.5,Lx=1.2,Ly=-.9,Lz=1.5,rx=-.55,lx=.55,ry=-1.6,ly=-1.6),.02,1.),lambda t,D:(0,0,.55+.92*J2(t)),0,None,fx((0,dict(up=.6)),(.35,dict(wide=1.2,up=1,o=.5)),(1.0,dict(wide=.6)),(1.2,dict(wide=1.2,up=1,o=.5)))),A("brb",CUT,lambda t,D:(-2.35,1.1,J2(t)),14,None,dict(squint=.35,smile=.9))],cam=C((3.4,-20,5.4),(-.8,0,6.0),(2.6,-18.4,5.4),(-.8,0,6.0),29),**PL)
BEDP=dict(DN,Rx=-1.35,Ry=-.05,Rz=2.6,Lx=1.35,Ly=-.05,Lz=2.6)
def lie(who,x,ph,face):return A(who,breath(BEDP,.01,.5),lambda t,D:(x,.2,-.62+1.5*bn(t,.62,ph)),0,None,face,flip=lambda t:-90.)
add("Кровати с ремнями",[("05",9,12)],post=.10,beds=1,actors=[lie("timka",-3.4,0,fx((0,dict(wide=.9,up=.9)),(.7,dict(wide=.9,up=.9,lookx=.8)))),lie("sister",3.4,.1,dict(blink=1,smile=.6))],cam=C((3.0,-11.5,17.5),(0,.4,2.4),(1.6,-9.4,17.2),(0,.5,2.4),29),**PL)
# ================================================================ 3. Бабушка за рулём
SEAT=dict(EDGE,hz=-1.15,Rx=-.55,Ry=-1.55,Rz=3.1,Lx=.35,Ly=-1.65,Lz=3.3,np=2)
ON=lambda x=0.,y=.52,z=79.5,by="nash":dict(by=by,hand="head",off=(x,y,z),neck=0.,floor=-999.,smooth=3)
drv=lambda p=None,loc=(0,0,0),face=None,**k:nash(p or runm(np=-4),loc,HN,face=face or dict(up=.8,wide=.4,lookz=.2),**k)
add("Рулит бабушка",[("06",0,1)],post=.02,seat=1,pie=(0.,0.),actors=[drv(),wolf(chase(ph=.2),(26,330,0),62.),A("gran",lambda t:full(dict(SEAT,Rx=-.55+.25*sin(t*6),Lx=.35+.25*sin(t*6),yaw=5*sin(t*6))),rz=0,face=fx((0,dict(squint=.45,angry=.2)),(.6,dict(squint=.3,smile=.9,brR=.7))),hang=ON())],cam=C((-5,-18,2.8),(0,0,0),(-4,-16.4,2.6),(0,0,0),28,follow=("gran",-5,-18,4.2,3.3),fsm=1),**HD)
add("Пирогом на палке",[("06",2,4)],post=.06,seat=1,pie=(16.,0.),actors=[drv(face=fx((0,dict(up=1.,wide=.6)),(.5,dict(up=1.,pup=.8,lookz=-.2)))),wolf(chase(ph=.2),(40,330,0),62.),A("gran",breath(SEAT,.02,1.),face=dict(squint=.4,smile=.8),hang=ON())],cam=C((-58,-236,276),(0,-26,266),(-44,-214,274),(0,-26,265),30),**HD)
DR=lambda t,D:(13*sin(t*2*pi/1.84),0,0)
mdance("бабушка","tok",TD0,2.76,"gran",C((-2.6,-19.5,1.5),(0,0,0),(1.6,-17.8,1.2),(0,0,0),28,follow=("gran",-2.6,-19.5,4.4,2.9),fsm=1),fx((0,dict(squint=.5,grin=.8)),(1.1,dict(op=.7,smile=1.1,up=.8)),(2.0,dict(squint=.5,smile=1.))),opt=dict(hi=.25),akw=dict(hang=ON()),seat=2,pie=(12.,1.84),**HD)
s=st.shots[-1];s["actors"]=[drv(runm(np=-4),DR,rzf=lambda t,D:-7*cos(t*2*pi/1.84),face=dict(up=1.,wide=.8)),wolf(chase(ph=.1),(30,330,0),62.)]+s["actors"]
# ================================================================ 4. Дом на хвосте
add("Дом на хвосте",[("07",0,4)],post=.03,dust=((0,6,8.),),actors=[nash(runm())],cam=C((-46,104,56),(0,50,40),(-34,92,50),(0,54,38),29),**G_)
WV=lambda s=0:(lambda t:full(dict(DN,Rx=-1.55+.4*sin(t*9+s),Ry=-.5,Rz=5.5,nr=4*sin(t*3+s))))
SW=lambda t,D:6.5*sin(t*2*pi/1.86)
add("Самый дешёвый",[("07",5,8)],post=.03,yard=1,roll=SW,gz=-150.,actors=[P_("hero",WV(0),-3.0,-5.2,8,dict(smile=.9,op=.3,up=.6)),P_("mama",WV(1.5),1.2,-5.4,-6,dict(smile=.8,up=.5))],cam=C((-1.2,-33,8.0),(1.2,0,7.4),(-.4,-31,7.8),(1.2,0,7.4),28),**YD)
add("Угадай почему",[("07",9,10)],post=.62,yard=1,roll=lambda t,D:SW(t,D)*.5,gz=-280.,actors=[P_("hero",seq((0,dict(DN,Rx=-1.5,Rz=5.2)),(.35,dict(DN)),(.75,dict(DN,np=-22)),(3,dict())),-3.0,-5.2,8,fx((0,dict(smile=.7)),(.4,dict(smile=.1,up=.5)),(.8,dict(wide=1.,up=1.)))),P_("mama",breath(DN,.03,1.),1.2,-5.4,-6,fx((0,dict(smile=.7)),(.5,dict(up=1,wide=.9)))),wolf(chase(ph=.1,ny=0),(4,128,-272),HW,jaw=lambda t:.25+.75*sm((t-.35)/.5),face=fx((0,dict(squint=.3,angry=.6)),(.6,dict(wide=.6,angry=1.))))],cam=C((-.4,-31,7.8),(1.2,0,7.6),(-3,-54,12),(2,30,25),28,ease="out"),**YD)
PNT=seq((0,dict(DN,Lx=1.4)),(.25,dict(Lx=2.45,Ly=-.35,Lz=4.7,yaw=8)),(9,dict()))
add("Был километр",[("08",0,6)],post=.03,rail=1,board="km",actors=[P_("hero",PNT,-3.2,-3.4,-6,fx((0,dict(up=.4)),(1.2,dict(lookx=.8,sad=.4)))),W_(1500,GZ-20,.2,-210.)],cam=C((-2.6,-23,6.4),(.9,0,7.4),(-1.8,-21,6.2),(1.0,0,7.4),28),**PL)
add("Сегодня два дома",[("08",7,10)],post=.12,rail=0,two=1,noblink=1,actors=[W_(158,GZ-42,.1,0.,jaw=lambda t:.3+.3*abs(sin(t*6)))],cam=C((-2.4,-26,8.4),(0,60,21),(-1.4,-19,8.8),(0,60,23),23),**PL)
# ================================================================ 5. Школа
BY=lambda t,D:(0,176-78*sm((t-.35)/.60)+44*sm((t-1.12)/.6),-262-14*sm((t-.35)/.60)+42*sm((t-1.12)/.6))
add("Откусил школу",[("09",0,3)],post=.36,sch=("whole",.98),thump=(.98,),thumpk=3,debris=.98,actors=[wolf(runm(.93,.5,0,pit=26,np=-12,Rx=-2.6,Ry=-1.2,Rz=4.4,Lx=2.6,Ly=-1.2,Lz=4.4),BY,HW,face=fx((0,dict(squint=.2,angry=.8)),(.5,dict(wide=.6,angry=1.)),(1.0,dict(squint=.6,angry=.6))),jaw=lambda t:.35+.65*sm((t-.2)/.4)-.95*sm((t-.88)/.10))],cam=C((-6,-46,11.),(0,32,19),(-5,-38,10.),(0,32,19),25),**PL)
KID=lambda i:breath(dict(DN,np=2),.02,1.+.1*i)
SMK=lambda i:fx((0,dict(up=.7,wide=.4)),(.42+.1*i,dict(lookx=[.9,-.7,-.9][i],up=.3)),(.85+.08*i,dict(smile=1.2,grin=.7,up=.7)))
add("Никто не расстроился",[("09",4,6)],post=.22,sch=("rest",),bags=1,actors=[P_("sister",KID(0),-3.3,-1.6,6,SMK(0)),P_("hero",KID(1),0,-1.2,0,SMK(1)),P_("timka",KID(2),3.4,-1.5,-6,SMK(2))],cam=C((1.4,-19.5,5.2),(0,6,6.2),(.8,-18,5.1),(0,6,6.0),28),**PL)
HF=lambda s=0.:fx((0,dict(op=.7,smile=1.2,up=.8)),(1.1+s,dict(smile=1.2,squint=.35)),(2.1,dict(op=.8,smile=1.3,up=1)))
mdance("дети","whip",WH0,3.06,"hero",C((-2.2,-19,3.5),(0,4,4.7),(1.6,-17.4,3.3),(0,4,4.5),28),HF(),loc=(0,-1.2,0),opt=dict(hi=.25),sch=("rest",),bags=1,extra=[A("sister",mc=mc("whip",WH0,hi=.25),loc=(-3.9,-.2,0),rz=5,face=HF(.1)),A("timka",mc=mc("whip",WH0,hi=.25),loc=(4.0,-.2,0),rz=-5,face=HF(.2))],**PL)
# ================================================================ 6. Дедова труба
TUB=dict(DN,Rx=-.55,Ry=-1.75,Rz=4.65,Lx=.30,Ly=-2.0,Lz=4.55)
add("Дедова труба",[("10",0,3)],post=.03,scope=1,rail=0,frow=1,actors=[P_("hero",seq((0,dict(TUB,np=16,pit=6)),(.62,dict(np=0,pit=0)),(9,dict())),0,18,180,fx((0,dict(squint=.2)),(.6,dict(winkL=1,squint=.2))))],cam=C((5.6,33,6.8),(.4,17,5.4),(4.4,31,6.6),(.3,17,5.4),29),**PL)
add("Волку в глаза",[("10",4,8)],post=.04,mask=1,actors=[W_(320,GZ-48,.1,face=fx((0,dict(squint=.1,angry=.5)),(.7,dict(lookx=.9,angry=.0,up=.5)),(1.2,dict(lookx=-.9,up=.7,sad=.4))),p=runm(.93,1.0,.1,np=-6),jaw=lambda t:.2)],cam=C((0,-10,12),(0,300,16),(0,-10,12),(0,300,18),52),**PL)
add("Не на нас",[("10",9,14)],post=.04,actors=[W_(330,GZ-50,.1,p=lambda t:runm(.93,1.2,.1,ny=-62*sm((t-.18)/.42),yaw=-24*sm((t-.18)/.42),np=-2)(t),face=fx((0,dict(angry=.4)),(.35,dict(up=.8,wide=.6)),(.8,dict(up=1.,wide=1.1,sad=.8))),jaw=lambda t:.25)],rail=0,cam=C((-9,-14,11),(-22,320,22),(-6,-8,11),(-26,320,24),30),**PL)
add("Он оглядывался",[("10",15,16)],post=.10,dust=((0,0,19.),(26,-110,8.)),actors=[wolf(back(ph=.2,s=-1),(0,0,0),19.,face=PF),nash(runm(),(34,-112,0))],cam=C((-150,-150,54),(6,-20,92),(-138,-138,52),(6,-20,92),27),**G_)
add("За ним кто-то больше",[("11",0,4)],post=.06,dust=((0,0,14.),(70,190,50.)),quake=.5,actors=[wolf(back(ph=.1),(-14,0,0),14.,face=PF),M_("bob",chase(1.15,.2),(48,190,0),50.,0,dict(angry=1.))],cam=C((-46,-158,14),(16,120,142),(-40,-146,14),(16,120,150),21),**G_)
add("Тоже оглядывался",[("11",5,7)],post=.05,dust=((0,0,46.),),actors=[M_("bob",lambda t:runm(1.15,1.2,.2,ny=-62*sm((t-.10)/.45),yaw=-24*sm((t-.1)/.45))(t),(0,0,0),46.,0,fx((0,dict(angry=.7)),(.25,dict(up=.9,wide=.6)),(.6,dict(up=1.1,wide=1.2,sad=.9))))],cam=C((-128,-230,214),(10,0,250),(-112,-208,212),(10,0,250),27),**G_)
def parade(per=.93):return [M_(w,back(.93+.05*i,.13*i,1 if i%2 else -1) if i%2==0 else chase(.93+.05*i,.13*i),(x,y,0),s_,0,PF if i%2==0 else dict(up=.7,wide=.6)) for i,(w,s_,x,y) in enumerate(ROW)]
add("Насчитал семерых",[("11",8,10)],post=.42,dust=tuple((x,y,s_) for w,s_,x,y in ROW[:4]),count=.12,actors=parade(),cam=C((-16,-250,20),(4,260,150),(-10,-266,20),(4,260,205),25),**G_)
add("Закрывал полнеба",[("12",0,2)],post=.05,dust=((36,-292,8.),(0,0,100.)),quake=.6,actors=[M_("mor",runm(1.05,1.2,.1,np=0),(0,0,0),100.,0,dict(up=.8,wide=.6)),nash(runm(),(42,-300,0)),wolf(back(ph=.2),(10,-226,0),14.,face=PF)],cam=C((-70,-430,10),(0,0,300),(-60,-404,10),(0,0,320),20),**G_)
add("Быстрее всех",[("12",3,6)],post=.08,dust=((0,0,100.),(60,-190,14.)),quake=1.3,v=190,thump=(.26,.52,.78,1.04,1.30),thumpk=9,actors=[M_("mor",runm(.52,1.5,0,np=0),(0,0,0),100.,0,PF),wolf(runm(.5,1.4,.1),(64,-190,0),14.,face=PF)],cam=C((-150,-300,16),(20,-40,90),(-140,-280,16),(20,-40,96),19),**G_)
# ================================================================ 7. Посмотрел вперёд
add("Чего никто не делал",[("13",0,10)],post=.05,wallf=1,crowd="ff",actors=[A("hero",walk(.78,.7,0,dict(DN,np=2)),lambda t,D:(.4+7.*sm((t-1.6)/2.2),12-31*t/D,bn(t,.25)),0,None,{},rzf=lambda t,D:-24*sm((t-1.6)/.5)*(1-sm((t-3.2)/.6)))]+[P_(w,seq((0,dict(DN,np=-8)),(t_,dict(np=0)),(t_+.35,dict(DN,Rx=-.45,Ry=-1.15,Rz=4.5,Lx=.45,Ly=-1.15,Lz=4.5,ny=n_)),(9,dict())),x,y,180,fx((0,dict(up=.6)),(t_,dict(wide=1.2,up=1.1,o=.9)))) for w,x,y,t_,n_ in(("mayor",-4.8,-2,1.0,-30),("cop",5.2,-4,1.25,30),("gran",-5.4,-10,1.7,-30),("mama",5.6,-12,1.9,30))],cam=C((1.6,21,7.2),(.4,-24,8.6),(1.6,12,6.9),(1.4,-26,8.6),28),**PL)
add("Посмотрел вперёд",[("13",11,12)],post=.14,wallf=1,scope=1,actors=[A("hero",seq((0,dict(TUB,np=10)),(.45,dict(np=-2)),(9,dict())),lambda t,D:(8.6,-24.8,.2+2.9*sm(t/.42)),0,None,fx((0,dict(squint=.2)),(.4,dict(winkL=1,up=.4))))],cam=C((3.6,-43,9.2),(8.2,-26,7.8),(4.8,-41.4,9.0),(8.2,-26,8.0),30),**PL)
add("Там была спина",[("14",0,2)],post=.12,mask=1,actors=[M_("mor",runm(.8,1.2,.1),(0,-760,0),100.,0,{})],cam=C((0,0,120),(0,-760,430),(0,0,120),(0,-760,440),50),**G_)
add("Самая большая",[("14",3,4)],post=.12,dust=((0,8,8.),(0,-520,100.)),actors=[nash(runm(),(6,0,0)),M_("mor",runm(.9,1.25,.2),(-20,-520,0),100.,0,{})],cam=C((44,196,60),(-6,-300,170),(38,178,56),(-6,-300,184),21),**G_)
add("Бежал перед нами",[("14",5,8)],post=.05,dust=((0,16,8.),(30,-190,34.)),quake=.9,thump=(.25,.72,1.18),thumpk=7,actors=[nash(runm(np=-20),(0,18,0),face=dict(wide=1.2,up=1.1,sad=.7)),M_("mor",runm(.93,1.35,.05),(26,-190,0),86.,0,{})],cam=C((-206,104,26),(4,-40,72),(-194,94,24),(4,-44,76),21),**G_)
add("Оглядывался на нас",[("14",9,12)],post=.18,dust=((0,0,100.),),actors=[M_("mor",lambda t:runm(.93,1.1,.1,ny=-64*sm((t-.12)/.5),yaw=-36*sm((t-.12)/.5),np=6)(t),(0,0,0),100.,0,fx((0,dict(up=.6)),(.45,dict(up=1.,wide=.8)),(.8,dict(wide=1.3,up=1.2,sad=1.,op=.35))))],cam=C((-400,330,640),(-14,0,548),(-350,290,630),(-14,0,552),30),**G_)
# ================================================================ 8. Земля круглая
OM=17.
def ring(pose=None,w0=0.,om=OM,only=None,mcl=None,face=None):
    L=[]
    for i,(w,s_,a0) in enumerate(RING):
        th=lambda t,a0=a0:a0+w0+om*t
        k=dict(loc=lambda t,D,th=th:(0,-PR*sin(rad(th(t))),PR*cos(rad(th(t)))),sc=s_,face=face or (PF if i%2==0 else dict(up=.8,wide=.6)),rxf=th)
        L.append(A(w,mc=mcl,jaw=JW(),**k) if mcl else A(w,(back if i%2==0 else runm)(.70+.03*i,ph=.11*i),jaw=JW(),**k))
    return L
add("Земля круглая",[("15",0,1)],pre=.10,post=.62,planet=1,quake=0,actors=ring(w0=8.),cam=C((-60,-24,56),(0,-12,42),(-224,0,8),(0,-3,0),30,ease="out"),**SP)
add("Никто не гнался",[("16",0,5)],post=.05,planet=1,actors=ring(w0=42.),cam=C((-138,-86,72),(0,-6,10),(-126,-94,68),(0,-6,10),29),**SP)
add("Убегали по кругу",[("16",6,9)],post=.18,planet=1,actors=ring(w0=178.,om=40.),cam=C((-112,10,60),(0,0,38),(-106,-14,62),(0,0,38),29),**SP)
# ================================================================ 9. Остановились
PUL=seq((0,dict(DN,Rx=-.7,Ry=-1.6,Rz=3.6,Lx=.7,Ly=-1.6,Lz=3.6,pit=10)),(.42,dict(pit=12)),(.72,dict(Rx=-.7,Ry=-.3,Rz=3.9,Lx=.7,Ly=-.3,Lz=3.9,pit=-20,np=6,ry=-.9,rx=-.7,lx=.7,hz=-.35,ko=.6)),(9,dict()))
add("Дёрнул пирог",[("17",0,4)],post=.05,seat=1,pie=(0.,0.),pull=.52,actors=[drv(),A("gran",breath(SEAT,.02,1.),face=fx((0,dict(squint=.3)),(.5,dict(wide=1.1,up=1.,o=.6))),hang=ON(-3.0)),A("hero",PUL,rz=0,face=fx((0,dict(angry=.5,squint=.2)),(.5,dict(angry=.8,grin=1)),(.9,dict(up=.8,op=.5))),hang=ON(2.0,-1.6))],cam=C((3,-20,2.4),(0,0,0),(2,-18.6,2.2),(0,0,0),28,follow=("hero",1.4,-19.5,4.6,3.0),fsm=1),**HD)
STP=lambda t:runm(.93,1.3,.1)(t) if t<.18 else mix(lambda q:full(dict(DN,pit=-16,np=6,rx=-.9,lx=.9,ry=-1.9,ly=-1.5,rz=.15,hz=-.75,ko=.7,Rx=-2.4,Ry=-1.2,Rz=4.6,Lx=2.4,Ly=-1.2,Lz=4.6)),lambda q:full(dict(DN,np=-4,hz=-.05)),.62,1.0)(t)
add("Наш встал",[("17",5,6)],post=.06,v=(75,.16,.62),dust=((0,-6,10.),),brake=1,pieg=1,actors=[nash(STP,lambda t,D:(0,-14*sm((t-.1)/.5),0),face=fx((0,dict(wide=1.1,up=1.)),(.5,dict(blink=.2,up=.8)),(.75,dict(pup=.9,up=1.,lookz=-.2))),jaw=lambda t:.2+.5*(t>.7))],cam=C((-86,-104,26),(0,-8,40),(-78,-96,25),(0,-10,40),28),**G_)
def slam(t0,rec=1.,**k):
    """добежал и врезался: корпус вперёд, руки в стороны, отскок"""
    r0=chase(.62,.1);S=full(dict(DN,pit=34,np=-30,hz=-.5,Rx=-2.7,Ry=-1.4,Rz=4.8,Lx=2.7,Ly=-1.4,Lz=4.8,rx=-.9,lx=.9,ry=1.3,ly=.2,rz=.6,ko=.6));Z=full(dict(DN,pit=6,np=10,hz=-.2,Rx=-2.0,Lx=2.0,Rz=2.9,Lz=2.9))
    def g(t):
        if t<t0:return r0(t)
        u=sm((t-t0)/.10);w=sm((t-t0-.18)/.45);a=r0(t0);a=full(a);return {c:(((a[c] or 0)*(1-u)+(S[c] or 0)*u)*(1-w)+(Z[c] or 0)*w) for c in d.CH}
    return g
JOLT=lambda t0,a=9.,y0=0.:(lambda t,D:(0,y0-(a*(1-np.exp(-7*(t-t0))) if t>t0 else 0),0))
HITF=lambda t0:fx((0,dict(angry=.8)),(max(.02,t0-.10),dict(wide=1.3,up=1.2)),(t0+.04,dict(blink=1)),(t0+.42,dict(up=.9,wide=.7)))
nst=lambda t0:(lambda t:full(dict(DN,np=-4)) if t<t0 else mix(lambda q:full(dict(DN,pit=20,np=-26,Rx=-2.4,Rz=4.4,Lx=2.4,Lz=4.4,ry=-.9,rx=-.7,lx=.7,ko=.5)),lambda q:full(dict(DN)),t0+.12,t0+.55)(t))
add("Волк врезался",[("17",7,10)],post=.10,v=0,thump=(.40,),thumpk=8,hit=((0,50,.40,14.),),actors=[nash(nst(.40),JOLT(.40),face=fx((0,dict(up=.5)),(.42,dict(wide=1.3,up=1.2)))),wolf(slam(.40),lambda t,D:(0,(74+200*max(0,.40-t)/.40) if t<.40 else 74+6*sm((t-.40)/.3),0),14.,face=HITF(.40),jaw=lambda t:.8 if .3<t<.8 else .3)],cam=C((-196,22,36),(0,34,58),(-186,20,35),(0,32,58),27),**G_)
add("В волка третий",[("17",11,14)],post=.08,v=0,thump=(.62,),thumpk=12,hit=((0,96,.62,20.),),actors=[nash(nst(.66),JOLT(.66,10.),face=HITF(.66)),wolf(nst(.62),JOLT(.62,8.,74),14.,face=HITF(.62)),M_("pickle",slam(.62),lambda t,D:(0,(128+260*max(0,.62-t)/.62) if t<.62 else 128,0),21.,0,HITF(.62),jaw=lambda t:.8 if .5<t<1. else .3)],cam=C((-262,44,42),(0,56,74),(-248,44,41),(0,54,74),26),**G_)
CR=[("nash",8.,0.,0.),("wolf",14.,8.,70.),("pickle",21.,-12.,122.),("rob",26.,16.,186.),("kos",31.,-14.,258.),("zel",37.,18.,340.),("bob",45.,-16.,440.),("mor",92.,-40.,620.)]
TC=[.10+.17*i for i in range(8)]
def crw(i):
    w,s_,x,y=CR[i];t0=TC[i];gap=s_*9.
    if i==0:return nash(nst(TC[1]),JOLT(TC[1],8.),face=HITF(TC[1]))
    return M_(w,slam(t0),lambda t,D:(x,y+(gap*(t0-t)/.25 if t<t0 else -(3.+s_*.12)*(1-np.exp(-6*(t-t0)))),0),s_,0,HITF(t0),jaw=lambda t:.8 if t0-.1<t<t0+.4 else .3)
add("Все семеро",[("17",15,18)],post=.46,v=0,thump=tuple(TC[1:]),thumpk=9,hit=tuple((CR[i][2],CR[i][3]-CR[i][1]*1.4,TC[i],CR[i][1]) for i in range(1,8)),actors=[crw(i) for i in range(8)],cam=C((-140,-232,60),(-6,150,100),(-186,-330,84),(-34,220,160),24,ease="out"),**G_)
STD=lambda i:breath(dict(DN,np=2+3*(i%2),ny=14*(1 if i%2 else -1),Rx=-1.9,Lx=1.9),.02,.35+.05*i)
QF=lambda i:fx((0,dict(up=.6)),(.35+.1*(i%3),dict(up=.7,lookx=.9*(1 if i%2 else -1))),(.95,dict(up=.9,lookx=-.7*(1 if i%2 else -1),blink=0)))
V8=[("nash",8.,0.,0.),("wolf",13.,34.,44.),("pickle",17.,-46.,60.),("rob",20.,66.,120.),("kos",25.,-76.,150.),("zel",31.,84.,240.),("bob",38.,-92.,300.),("mor",66.,6.,470.)]
add("Стало тихо",[("18",0,1)],pre=.12,post=.16,v=0,settle=1,actors=[M_(w,STD(i),(x,y,0),s_,0,QF(i),jaw=lambda t:.12) for i,(w,s_,x,y) in enumerate(V8)],cam=C((-20,-196,20),(0,120,104),(-16,-190,20),(0,120,106),24),**G_)
NOSE=dict(DN,pit=56,np=-46,hz=-.9,Rx=-2.0,Lx=2.0,Ry=-.6,Ly=-.6,ko=.5)
add("Первый раз за сто лет",[("18",2,6)],post=.12,v=0,actors=[nash(breath(dict(DN,np=-22,pit=-4),.02,.8),(0,4,0),rz=180,face=fx((0,dict(wide=.9,up=1.)),(.7,dict(blink=1)),(.82,dict(blink=0,up=.8)),(1.3,dict(up=.6,lookx=.2))),jaw=lambda t:.10),wolf(breath(NOSE,.02,.7),(0,58,0),11.,face=fx((0,dict(up=.7)),(.95,dict(blink=1)),(1.07,dict(blink=0,up=.8)),(1.4,dict(up=1.,sad=.4))),jaw=lambda t:.08)],cam=C((-122,14,56),(0,19,52),(-110,16,55),(0,19,52),28),**G_)
add("Кто-то включил музыку",[("18",7,10)],pre=.10,post=.14,v=0,scr=((0,"face"),(.86,"play")),actors=[M_("rob",seq((0,dict(DN,Rx=-2.0,Lx=2.0,Rz=2.5,Lz=2.5,ny=16)),(.45,dict(ny=0)),(.80,dict(Rx=-1.2,Ry=-1.5,Rz=5.6)),(1.0,dict(Rz=5.2)),(9,dict())),(0,0,0),26.,0,fx((0,dict(lookx=.7,up=.4)),(.5,dict(lookx=0,smile=1.,winkR=1)))),M_("kos",STD(4),(62,86,0),25.,-10,dict(up=.9,lookx=-.8),jaw=lambda t:.12),M_("zel",STD(5),(-70,120,0),30.,10,dict(up=.9,lookx=.8),jaw=lambda t:.12)],cam=C((-34,-168,120),(2,0,138),(-26,-150,122),(2,0,140),28),**G_)
# ================================================================ 10. Rasputin
RF=lambda i:fx((0,dict(up=.9,wide=.3)),(1.0+.1*(i%3),dict(squint=.35,up=.6)),(1.9,dict(up=1.1,wide=.4)))
CREW=lambda clip,t0:[M_(w,None,(x,y,0),s_,0,RF(i),jaw=KJ,mc=mc(clip,t0,hi=.25)) for i,(w,s_,x,y) in enumerate(V8) if i]
mdance("все семеро","ras",RS0,2.80,"nash",C((-22,-150,10),(2,60,70),(14,-138,10),(0,60,70),25),RF(0),sc=GN,opt=dict(hi=.25),akw=dict(jaw=KJ),extra=CREW("ras",RS0),scr=((0,"note"),),v=0,**G_)
PF_=lambda i:fx((0,dict(op=.7,smile=1.2,up=.8)),(1.0+.1*i,dict(smile=1.2,squint=.3)),(1.9,dict(op=.8,smile=1.3,up=1)))
mdance("город","sta",RS1,2.76,"hero",C((-3,-22,3.6),(0,6,6.6),(2,-20,3.4),(0,6,6.4),26),PF_(0),loc=(0,-3,0),opt=dict(hi=.25),rail=1,extra=[A(w,mc=mc("sta",RS1,hi=.25),loc=(x,y,0),rz=rz,face=PF_(i)) for i,(w,x,y,rz) in enumerate((("gran",-4.3,-1.6,4),("mayor",4.3,-1.6,-4),("cop",-8.2,3.4,6),("mama",8.2,3.4,-6)))]+[M_("wolf",None,(58,330,GZ+4),HW,0,RF(1),jaw=KJ,mc=mc("sta",RS1,hi=.25)),M_("nash",None,(-66,320,GZ+44),HN,0,RF(2),jaw=KJ,mc=mc("sta",RS1,hi=.25))],v=0,**PL)
st.win["ras"]=(RS0,RS0+2.8)
add("Танец: планета",dur=3.27,planet=1,drop=("ras",RS2,0.),dance=("ras",RS2),actors=ring(w0=-10.,om=9.,mcl=mc("ras",RS2,hi=.25),face=dict(up=.9,squint=.1)),cam=C((-198,-26,22),(0,0,0),(-190,26,12),(0,0,0),30),scr=((0,"note"),),**SP)
# ================================================================ 11. Для здоровья
jog=lambda per=1.02,ph=0.,**k:runm(per,.85,ph,**{**dict(pit=5,np=-3,Rx=-1.45,Ry=-1.35,Rz=3.35,Lx=1.45,Ly=-1.35,Lz=3.35),**k})
add("Бегаем по утрам",[("19",0,5)],pre=.08,post=.03,v=46,band=1,dawn=1,dust=((-14,6,8.),(24,24,13.)),actors=[nash(jog(),(-20,0,0),rz=-4,face=dict(up=.6,squint=.15)),wolf(jog(1.02,.06),(26,18,0),13.,rz=4,face=dict(up=.6,lookx=-.6)),M_("pickle",jog(1.02,.1),(-58,76,0),17.,0,dict(up=.5)),M_("kos",jog(1.02,.15),(74,112,0),24.,0,dict(up=.5)),M_("bob",jog(1.02,.2),(-50,220,0),36.,0,dict(up=.6))],cam=C((-14,-142,16),(0,30,62),(-6,-132,16),(0,30,62),25),**G_)
add("Для здоровья",[("19",6,7)],post=.10,v=46,band=1,dawn=1,actors=[wolf(lambda t:(lambda b:dict(b,Rx=-2.1,Ry=-1.5,Rz=4.7))(jog(1.02,.06)(t)) if t>.25 else jog(1.02,.06)(t),(0,0,0),13.,face=fx((0,dict(up=.6)),(.35,dict(winkL=1,up=.7)),(.8,dict(winkL=0,up=.8))),jaw=lambda t:.3)],cam=C((-24,-92,84),(0,-6,86),(-20,-84,84),(0,-6,86),27),**G_)
# ================================================================ 12. Школу вернул
add("Школу вернул",[("20",0,3)],post=.16,rail=0,sch=("give",1.02),thump=(1.02,),thumpk=3,bags=1,actors=[wolf(seq((0,dict(DN,pit=10,np=-2,Rx=-1.5,Ry=-3.0,Rz=6.4,Lx=1.9,Lz=2.6)),(1.0,dict(Rz=4.6)),(1.35,dict(Rz=5.4,Ry=-2.3)),(9,dict())),(26,190,GZ-30),HW,face=fx((0,dict(up=.6,lookz=-.5)),(1.1,dict(up=1.,wide=.3,lookz=-.4))),jaw=lambda t:.3,handat=((1,40,44),1.0,"hdR"))]+[A(w,seq((0,dict(DN,np=-14)),(1.0,dict(np=-6)),(9,dict())),(x,y,0),r_,None,{}) for w,x,y,r_ in(("sister",-3.4,-9.6,172),("hero",0,-10.0,180),("timka",3.6,-9.6,188))],band=1,cam=C((-6.0,-34,8.0),(9,30,22),(-5.0,-31,7.8),(9,30,21),23),v=0,**PL)
SDF=lambda i:fx((0,dict(up=.6,smile=.5)),(.42+.10*i,dict(up=.6,sad=.4)),(.9+.08*i,dict(sad=1.25,lookz=-.4,squint=.15)))
SDP=lambda i:seq((0,dict(DN)),(.55+.1*i,dict(DN)),(1.05+.1*i,dict(DN,np=22,pit=13,hz=-.12,Rx=-1.15,Lx=1.15,Ry=-.5,Ly=-.5,Rz=2.4,Lz=2.4)),(9,dict()))
add("Расстроились",[("20",4,8)],post=.62,rail=0,sch=("back",),bags=1,actors=[A("sister",SDP(1),(-3.6,-3.4,0),6,None,SDF(1)),A("hero",SDP(0),(0,-3.8,0),0,None,SDF(0)),A("timka",SDP(2),(3.7,-3.4,0),-6,None,SDF(2)),A("mayor",SDP(3),(-7.2,.4,0),10,None,SDF(1)),A("mama",SDP(3),(7.4,.4,0),-10,None,SDF(2))],cam=C((.8,-21.5,5.0),(0,4,6.6),(.3,-18.2,4.8),(0,4,5.6),29),v=0,**PL)
KEYS=("crowd","frow","rail","soup","barb","snip","beds","seat","pie","pull","yard","gz","board","two","sch","bags","scope","mask","count","wallf","planet","v","brake","pieg","hit","settle","scr","band","debris","night","dawn","light","sky","amb","set","song","dance","drop","roll")
if __name__=="__main__":export(KEYS,"-v" in sys.argv)
