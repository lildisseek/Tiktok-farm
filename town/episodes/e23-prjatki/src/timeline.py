"""«В этом городе» 23 «Прятки» — хронометраж. Сюжет, текст и персонажи свои."""
import sys;sys.path.insert(0,"/home/claude/town")
from tl import *
GS=3.0
go(23,dict(nuj="nuja",toc="toctoc",toc_b="toctoc_b",toc_d="toctoc_d",toc_f="toctoc_f",toc_g="toctoc_g",wip="wipe"),dict(sch=D_RYZ),dict(sch=GS,sister=.70,timka=.86,vova=1.0))
CX=300
DAY=dict(set="pl sky hd",light="day",sky="day");DUS=dict(set="pl dsky hn",light="dawn",sky="dawn",sunk=.55,amb=.85);CLO=dict(set="clo",light="room",sky="night")
GX,GY,GZ=17.2,8.3,4.4
S_=lambda p,x,y=0.,rz=0,face=None,z=0.,jaw=None,**k:A("sch",p,(x,y,z),rz,None,face or {},jaw=jaw or JW(.05,.04,3.),**k)
CNT=dict(DN,pit=13,np=10,hz=-.10,Rx=-.40,Ry=-1.32,Rz=5.35,Lx=.40,Ly=-1.32,Lz=5.35)          # закрыл глаза лапами
TY=15.0
cnt=lambda f=2.2:(lambda t:full(dict(CNT,np=10+2.2*abs(sin(t*f*pi)))))
CJ=lambda f=2.2:(lambda t:.05+.26*abs(sin(t*f*pi)))
G0=lambda:S_(cnt(),0,TY,180,dict(blink=1),jaw=CJ())
ON=("wash","tail","board","n1")
# ================================================================ 1. Он водит
SH_=dict(DN,Rx=-.16,Ry=-1.02,Rz=4.62,Lx=1.25,Ly=-.9,Lz=3.0,pit=10,np=-4)
add("Хук",[("01",0,2)],pre=.02,dur=1.27,actors=[A("hero",walk(.72,.62,.95,SH_,0.),lambda t,D:(-.5+.3*t,-6.2-2.0*t,0),0,None,fx((0,dict(up=.8,wide=.6,lookx=-.5)),(.55,dict(lookx=.6)),(1.0,dict(lookx=0,squint=.2,smile=.4)))),G0()],cam=cv((0,-7,7.8),20,5,-3.4,(0,-8,7.6),16.5,1,-3.4,f=26),on=ON,**DAY)
add("Играем с монстром в прятки",[("02",0,5)],post=.02,actors=[G0(),P_("hero",seq((0,dict(DN,ny=150)),(9,dict())),-3.0,4.0,190,{}),P_("sister",IDL(1),-5.4,4.6,184,{}),P_("timka",IDL(2),3.6,3.4,176,{})],cam=C((-15,-20,5.0),(-1,14,8.6),(-8,-27,15.0),(0,18,12.0),28,ease="io"),on=ON,**DAY)
add("Он водит",[("02",6,7)],post=.16,actors=[G0()],cam=C((11.5,25.2,15.6),(0,17.6,17.0),(10.2,25.4,15.8),(0,18.0,17.2),27),on=ON+("flt",),**DAY)
YR=[.12,.42,.70,.96,1.24]
add("Считает с восемьдесят седьмого",[("03",0,4)],post=.04,pages=YR,actors=[G0(),P_("sister",IDL(0,np=-6,ny=20),3.8,9.4,-28,dict(up=.6,lookx=-.5))],cam=cv((-.2,10,5.2),18,-9,1.6,(-.2,10,5.0),14.6,-3,.8,f=29),on=ON+("cal",),**DAY)
add("До миллиона",[("03",5,6)],post=.10,actors=[G0()],cam=cv((-12.6,17,14.6),24,-8,-4,(-12.6,17,14.8),19.5,-3,-3.4,f=30),on=ON,**DAY)
# ================================================================ 2. Привыкли
add("Стоит лицом к башне",[("04",0,3)],post=.03,actors=[G0(),P_("cop",seq((0,dict(DN)),(.5,dict(SALUTE)),(9,dict())),-4.6,3.6,-150,CALM)],cam=C((-7.5,-9.5,1.9),(0,14,9.6),(-5.6,-7.0,1.7),(0,15,12.6),24,ease="io"),on=ON,**DAY)
HG=.55
add("Сушат бельё",[("04",4,9)],post=.03,actors=[G0(),P_("mama",seq((0,dict(DN,Rx=-.9,Ry=-1.0,Rz=5.3,Lx=.9,Ly=-1.0,Lz=5.3,ny=-24)),(HG,dict(Rz=5.9,Lz=5.9,np=-8)),(HG+.4,dict(Rz=5.2,Lz=5.4)),(9,dict())),3.0,TY-1.2,-34,dict(squint=.3,smile=.8,up=.4),z=21.6)],cam=cv((.2,TY,25.4),23,-14,2.4,(.2,TY,25.4),19.5,-6,1.6,f=30),on=ON,**DAY)
add("На хвосте рынок",[("04",10,13)],post=.08,actors=[P_("gran",seq((0,dict(HOLD)),(.5,dict(GIVE)),(1.,dict(HOLD)),(9,dict())),GX,GY,-8,dict(smile=.8),z=GZ),A("courier",walk(.5,.7,0,DN),lambda t,D:(8.0+3.0*t,-6.6,0),84,None,HAPPY),G0()],cam=C((25,-19,10.4),(15.6,6,5.4),(17,-21.0,9.4),(13.4,6,5.6),28,ease=None),on=ON,**DAY)
n0,nd=cut("nuj",8,.62)
_p=wdur("05",0,6)+.10
MT=[("sister",(-4.4,-6.2,0),6,DF[0]),("timka",(4.4,-6.0,0),-6,DF[2]),("mama",(-8.4,-2.6,0),8,DF[1]),("courier",(8.4,-2.4,0),-8,DF[0]),("cop",(-2.6,-.6,0),4,DF[1]),("j6",(3.4,-.4,0),-4,DF[2])]
NM=lambda t0:[W_(w,"nuj",t0,l,r,f) for w,l,r,f in MT]
add("Под его счёт танцуют",[("05",0,6)],post=.07,song=("nuj",n0,-5.),actors=[G0(),P_("hero",nod(IDL(0),2.8,14),0,-8.6,0,dict(smile=1.,up=.5))]+[P_(w,nod(IDL(i),2.8,14),l[0],l[1],r,f) for i,(w,l,r,f) in enumerate(MT)],cam=cv((0,-4,7.0),31,-12,2.0,(0,-4,7.0),28,-6,1.2,f=28),on=ON,**DAY)
D_("под счёт","nuj",n0,nd,"hero",cv((0,-4,6.4),27,-8,1.0,(0,-5,6.2),21.5,9,-.2,f=28),HAPPY,loc=(0,-8.6,0),mates=[(w,"nuj",l,r,f) for w,l,r,f in MT],extra=[G0()],on=ON,**DAY)
# ================================================================ 3. Почти миллион
add("А сегодня он сказал",[("06",0,3)],post=.02,song=("nuj",n0+nd,-9.),stop_=.12,actors=[G0(),P_("hero",seq((0,dict(HU,Rx=-1.6,Lx=1.6,Rz=4.8,Lz=4.8)),(.30,dict()),(.55,dict(ny=34,np=-14)),(9,dict())),0,-8.6,0,fx((0,HAPPY),(.32,dict(smile=0,op=0,wide=.6,up=.7)),(.6,dict(lookx=.8,lookz=.6)))),P_("sister",seq((0,dict(HU,Rx=-1.4,Lx=1.4,Rz=4.6,Lz=4.6)),(.4,dict()),(.65,dict(ny=30,np=-16)),(9,dict())),-3.4,-7.4,6,fx((0,HAPPY),(.4,dict(smile=0,wide=.7,up=.8,lookx=.7)))),P_("cop",seq((0,dict(STAR,rx=-.8,lx=.8,Rz=4.6,Lz=4.6)),(.5,dict()),(.7,dict(ny=-26,np=-12)),(9,dict())),3.6,-6.8,-6,fx((0,HAPPY),(.5,dict(smile=0,wide=.7,up=.8,lookx=-.7))))],cam=cv((0,-7,5.6),17.5,3,.4,(0,-7,5.8),14.6,0,.2,f=29),on=ON,**DAY)
add("999 тысяч",[("06",4,7)],post=.02,actors=[S_(cnt(2.9),0,TY,180,dict(blink=1),jaw=CJ(2.9))],cam=C((11.0,25.4,15.4),(0,18.0,16.6),(8.6,25.5,15.6),(0,18.6,16.4),28),on=("wash","tail","board","n2","flt"),**DAY)
add("Девятьсот девяносто",[("06",8,9)],post=.14,roll_=1,actors=[G0()],cam=cv((-12.6,17,15.0),19,-6,-3,(-12.6,17,15.4),13.0,-1,-1.6,f=30),on=("wash","tail","board","n2"),**DAY)
RU=lambda who,x,y0,v,s,rz=0,per=.32:A(who,(lambda t,f=flail(s),w=walk(per,1.25,0,dict(DN,pit=10),0.):dict(w(t),**{k:v_ for k,v_ in f(t).items() if k in("Rx","Ry","Rz","Lx","Ly","Lz","np")})),lambda t,D:(x+.6*sin(t*3+s),y0-v*t,.25*abs(sin(t*2*pi/per+s))),rz,None,(SCR,WOW,dict(wide=1.3,up=1.2,op=1.))[int(s)%3])
add("Город побежал",[("07",0,1)],post=.42,run=1,actors=[RU("hero",-.6,0,9.5,0),RU("sister",-3.6,-1.5,9.0,1,0,.26),RU("cop",3.0,.5,9.5,2),RU("mama",-6.6,2.0,9.5,3),RU("timka",5.6,-2.0,8.6,4,0,.28),RU("mayor",1.6,4.5,9.8,5),RU("courier",-2.6,6.0,10.,6),RU("j2",7.6,4.0,9.6,7),RU("j5",-8.4,6.5,10.,8),RU("j9",4.6,8.,10.2,9),RU("j11",-5.2,10.,10.4,10),G0()],cam=cv((0,-4,5.6),25,2,-1.6,(0,-6,5.4),24,0,-2.0,f=26),quake=.5,on=ON,**DAY)
# ================================================================ 4. Кто куда
VX,VY=-9.0,-6.0
add("Мэр залез в вазу",[("08",0,3)],post=.08,vase=1,actors=[A("mayor",seq((0,dict(DN,Rx=-1.1,Ry=-.9,Rz=3.2,Lx=1.1,Ly=-.9,Lz=3.2)),(.75,dict(np=-6,ny=-20)),(1.05,dict(ny=20)),(9,dict())),lambda t,D:(VX,VY,3.3-1.35*sm((t-.42)/.22)-.55*sm((t-1.12)/.15)),0,None,fx((0,dict(wide=1.,up=1.,op=.4)),(.6,dict(squint=.3,lookx=-.8)),(.95,dict(lookx=.8)),(1.15,dict(lookx=0,wide=.4))))],cam=cv((VX,VY,5.6),16.5,-7,1.2,(VX,VY,5.8),13.6,-1,.8,f=30),on=("board","n2","vase","tail"),**DAY)
PX_,PY=7.0,-6.0
GH=dict(DN,Rx=-.30,Ry=-1.05,Rz=3.4,Lx=.30,Ly=-1.05,Lz=3.4,rx=-.18,lx=.18)
add("Гена встал за столб",[("08",4,8)],post=.04,actors=[A("gena",seq((0,dict(DN,ny=40)),(.42,dict(GH,ny=0)),(9,dict())),lambda t,D:(PX_+4.6*(1-eo(min(1,t/.45),2)),PY+1.15,0),0,None,fx((0,WOW),(.5,dict(blink=1,smile=.9)))),],cam=cv((PX_,PY,4.6),17,8,1.0,(PX_,PY,4.6),14.6,3,.7,f=30),on=("board","n2","post","tail"),**DAY)
add("Столб был тоньше",[("08",9,13)],post=.14,suck=.95,actors=[P_("gena",seq((0,dict(GH)),(.90,dict()),(1.0,dict(GH,hz=.10,pit=-7,np=8,Rz=3.6,Lz=3.6)),(9,dict())),PX_,PY+1.15,0,fx((0,dict(blink=1,smile=.9)),(.62,dict(blink=0,squint=.4,lookx=-.8)),(.95,dict(blink=1,smile=0,o=.5)))) ],cam=cv((PX_,PY,4.4),11.5,-4,.5,(PX_,PY,4.3),9.8,0,.3,f=30),on=("board","n2","post","tail"),**DAY)
TX,TYY=-15.5,-5.0
KN=lambda f=3.2:(lambda t:full(dict(DN,pit=20+7*sin(t*2*pi*f*.5),np=6,hz=-.12+.08*sin(t*2*pi*f*.5),Rx=-.48,Ry=-1.55,Rz=2.95+.30*sin(t*2*pi*f*.5),Lx=.48,Ly=-1.55,Lz=2.95-.30*sin(t*2*pi*f*.5))))
add("Бабушка не пряталась",[("09",0,2)],post=.03,flour=1,actors=[P_("gran",KN(),TX,TYY,0,dict(squint=.5,lookz=-.7)),RU("j3",0,0,0,1),RU("j7",0,0,0,4),RU("cop",0,0,0,2)],cam=cv((TX,TYY,5.2),18.5,-8,1.4,(TX,TYY,5.1),16.5,-3,1.0,f=30),on=("board","n2","tbl"),**DAY)
for a_,x0 in zip(st.shots[-1]["actors"][1:],(-7.,-11.5,-15.)):a_["loc"]=(lambda x0:(lambda t,D:(TX+x0+9.8*t,TYY+6.4+.3*x0*.2,.25*abs(sin(t*18+x0)))))(x0);a_["rz"]=88
DP=[.30,.72]
add("У неё тесто",[("09",3,5)],post=.24,dough=DP,actors=[P_("gran",lambda t:full(dict(DN,pit=22 if 0 else 14+10*max([float(np.exp(-((t-z)/.09)**2)) for z in DP]),np=4,Rx=-.45,Ry=-1.5,Rz=4.9-1.75*max([float(np.exp(-((t-z)/.10)**2)) for z in DP]),Lx=.48,Ly=-1.5,Lz=2.95)),TX,TYY,0,dict(squint=.55,angry=.25))],cam=cv((TX,TYY,5.0),12.2,5,1.4,(TX,TYY,4.9),10.4,1,1.2,f=30),on=("board","n2","tbl"),**DAY)
# ================================================================ 5. Миллион
MI=.10
add("Миллион",[("10",0,0)],pre=.10,post=.38,roar=MI,quake=.35,actors=[A("sch",mix(cnt(),lambda t:full(dict(HU,Rx=-2.0,Lx=2.0,Rz=5.9+.2*sin(t*20),Lz=5.9-.2*sin(t*20),np=-12,pit=-4)),.02,.30),(0,TY-3.0,0),180,None,fx((0,dict(blink=1)),(.22,dict(blink=0,wide=1.,up=1.,smile=1.4))),jaw=lambda t:.10+.60*sm((t-.12)/.12),rzf=lambda t,D:180-180*eo(min(1,t/.36),3))],cam=cv((-1.5,TY-4,13.2),47,0,-6,(-1.0,TY-4,13.4),42,0,-6.6,f=28),on=("wash","board","n3","tl1","conf"),**DAY)
PN=.42
add("Кого нашёл",[("10",1,5)],post=.05,point=PN,actors=[S_(seq((0,dict(DN,pit=10)),(PN-.1,dict(pit=22)),(PN+.08,dict(pit=38,hz=-.7,np=-10,Lx=.55,Ly=-2.5,Lz=1.7)),(9,dict())),3.4,10.5,0,dict(smile=1.4,up=.7,lookz=-.8,lookx=.3),jaw=lambda t:.30),P_("gena",seq((0,dict(GH)),(PN+.15,dict(GH,np=-4)),(PN+.40,dict(SHRUG)),(9,dict())),PX_,PY+1.15,0,fx((0,dict(blink=1,smile=.9)),(PN+.15,dict(blink=0,smile=0,wide=1.1,up=1.,lookz=.6)),(PN+.5,dict(wide=.4,sad=.6,smile=.4))))],cam=cv((5.0,0,8.6),33,-6,-2.4,(6.0,-2,7.4),25,-3,-2.6,f=28),on=("wash","board","n3","post","tl1"),**DAY)
t0,d=cut("toc",4,1.32);BT=bt("toc")
CLP=lambda s=0:(lambda t:full(dict(DN,Rx=-.55,Ry=-1.6,Rz=3.6+.25*abs(sin(pi*t/BT)),Lx=.55,Ly=-1.6,Lz=3.6+.25*abs(sin(pi*t/BT)),pit=18,np=6+5*abs(sin(pi*t/BT)))))
D_("Гена","toc",t0,d,"gena",cv((PX_,PY-1,4.4),17.5,-7,1.0,(PX_,PY-1,4.4),14.8,3,.6,f=28),dict(op=.7,up=.8,smile=1.2),loc=(PX_-.2,PY-2.2,0),extra=[S_(CLP(),1.6,11.0,10,dict(smile=1.4,up=.7,lookz=-.6),jaw=lambda t:.25)],on=("board","n3","post","tl1"),**DAY)
D_("мэр в вазе","toc_g",round(t0+d,3),d,"mayor",cv((VX,VY,6.0),17.5,8,.8,(VX,VY,6.0),14.8,-2,.5,f=28),dict(smile=1.3,up=.6,op=.4),loc=(VX,VY,2.3),extra=[S_(CLP(),-3.0,11.0,-8,dict(smile=1.4,up=.7,lookz=-.6,lookx=-.4),jaw=lambda t:.25)],on=("board","n3","vase","tl1"),vased=1,**DAY)
D_("куст","toc_d",round(t0+2*d,3),d,"cop",cv((0,-8,4.6),19,-6,1.0,(0,-8,4.6),16,4,.6,f=28),dict(smile=1.3,op=.5,up=.7),loc=(0,-9.0,0),mates=[("courier","toc_f",(-3.8,-6.4,0),6,DF[0]),("mama","toc_b",(3.8,-6.4,0),-6,DF[1])],extra=[S_(CLP(),0,11.0,0,dict(smile=1.4,up=.7,lookz=-.6),jaw=lambda t:.25)],on=("board","n3","bush","tl1"),**DAY)
for q_ in st.shots[-3:]:
    q_["drop"]=("toc",(t0,round(t0+d,3),round(t0+2*d,3))[st.shots.index(q_)-len(st.shots)+3],0.)
# ================================================================ 6. Вова!
LN=[("gena",-6.6),("mayor",-3.9),("cop",-1.2),("mama",1.4),("courier",4.0),("sister",6.4)]
add("Нашёл всех",[("11",0,4)],post=.03,actors=[S_(seq((0,dict(DN,Rx=-.3,Ry=-1.4,Rz=4.4,ny=20)),(1.2,dict(ny=-20)),(9,dict())),.4,11.5,0,dict(sad=.4,lookz=-.6))]+[P_(w,(seq((0,dict(DN,np=-10,Rx=-.2,Ry=-1.0,Rz=4.7)),(.7,dict(np=8)),(9,dict())) if i in(0,3) else breath(dict(CLASP if i%2 else DN,np=10),.03,.6)),x,-5.0+.5*abs(i-2.5),-x*1.2,(lambda t,i=i:dict(blink=.8,op=.9*max(0,sin(t*2.4)),sad=.2)) if i in(0,3) else dict(squint=.6,sad=.2)) for i,(w,x) in enumerate(LN)],cam=cv((0,0,8.4),36,-7,-1.6,(0,0,8.2),32,0,-2.0,f=28),on=("tl1","lampn"),**DUS)
add("Домой не идёт",[("11",5,8)],post=.03,actors=[A("sch",walk(1.3,.55,0,dict(DN,pit=14,np=14)),lambda t,D:(9.0-6.0*t,8.0,0),-58,None,dict(sad=1.1,lookz=-.6),jaw=JW(.03,.03))],cam=cv((4.6,6,11.0),46,5,-3.6,(2.4,6,11.0),42,2,-4.0,f=28),on=("tl1","lampn","cars"),**DUS)
add("Под машины",[("11",9,11)],post=.03,lift=.22,actors=[S_(seq((0,dict(CROUCH,pit=40,hz=-1.2,np=6,Rx=-1.0,Ry=-2.3,Rz=1.2,Lx=.8,Ly=-1.9,Lz=.9)),(.32,dict(Rz=2.9,np=16,pit=48)),(9,dict())),2.0,4.2,-6,dict(sad=.7,up=.6,lookz=-.8,lookx=-.3),jaw=JW(.03,.03))],cam=cv((.4,-1,5.6),30,-9,-1.4,(.0,-2,5.0),25.5,-4,-1.6,f=28),on=("tl1","lampn","cars"),**DUS)
VC=wat("11",14,12)+.02
add("Вова",[("11",12,14)],post=.52,call=VC,actors=[S_(seq((0,dict(DN,ny=-16)),(VC-.1,dict(Rx=-.62,Ry=-1.35,Rz=4.55,Lx=.62,Ly=-1.35,Lz=4.55,np=-14,ny=0)),(9,dict())),0,8.0,0,fx((0,dict(sad=.9)),(VC,dict(sad=1.1,up=.8,wide=.3,lookz=.5))),jaw=lambda t:.06+.62*sm((t-VC)/.08)*(1-sm((t-VC-.55)/.25)))],cam=cv((0,7,15.0),33,-5,-5.6,(0,7,16.4),24.5,0,-6.0,f=28),on=("tl1","lampn","cars"),**DUS)
# ================================================================ 7. Шкаф
add("Сидел в школьном шкафу",[("12",0,5)],post=.05,slats=1,actors=[A("hero",seq((0,dict(HUG,hz=-1.9,ny=-22,np=2)),(.5,dict(ny=20)),(1.1,dict(ny=-6,np=-6)),(9,dict())),(CX-1.7,.2,.55),4,None,fx((0,dict(wide=1.,up=.9,lookx=-.8)),(.5,dict(lookx=.8)),(1.1,dict(lookx=0,lookz=.5))))],cam=cv((CX-.6,0,4.2),17,-6,1.0,(CX-.8,0,4.1),14.4,-2,.7,f=30),lk=dict(clo=.55),on=("slat",),**CLO)
EY=wat("12",9,6)-.12
add("Там было занято",[("12",6,9)],post=.30,eyes=EY,actors=[A("hero",seq((0,dict(HUG,hz=-1.9,ny=6,np=0)),(EY,dict(ny=8)),(EY+.18,dict(ny=46,np=2)),(9,dict())),(CX-1.7,.2,.55),4,None,fx((0,dict(up=.5)),(EY+.1,dict(wide=1.3,up=1.2,lookx=.8,o=.6)))),A("vova",dict(HUG,hz=-1.9,ny=-40),(CX+1.9,.2,.55),-6,None,fx((0,dict(blink=1)),(EY,dict(blink=0,wide=.6,up=.4,lookx=-.7))))],cam=cv((CX,0,4.3),13.6,4,.8,(CX+.1,0,4.3),11.8,1,.5,f=30),lk=dict(clo=.62),**CLO)
VO=lambda ny=0,**k:breath(dict(HUG,hz=-1.9,ny=ny,**k),.02,.7)
add("Борода до пояса",[("13",0,2)],post=.05,actors=[A("vova",VO(-6),(CX+1.9,.2,.55),-4,None,dict(squint=.2,up=.4))],cam=C((CX+1.6,-8.4,6.0),(CX+1.9,0,5.6),(CX+1.7,-8.0,3.9),(CX+1.9,0,3.5),30,ease="io"),**CLO)
add("Шорты",[("13",3,3)],post=.12,actors=[A("vova",VO(-6),(CX+1.9,.2,.55),-4,None,dict(squint=.2,up=.4))],cam=cv((CX+1.9,0,2.6),8.2,-12,.9,(CX+1.9,0,2.5),7.2,-6,.7,f=30),**CLO)
add("Рогатка",[("13",4,5)],post=.14,sling=.18,actors=[A("vova",seq((0,dict(HUG,hz=-1.9,Lx=.9,Ly=-1.5,Lz=1.9)),(.18,dict()),(.34,dict(Lx=.75,Ly=-1.7,Lz=3.6)),(9,dict())),(CX+1.9,.2,.55),-4,None,fx((0,dict(squint=.2)),(.3,dict(squint=.35,smile=.8,up=.4)))),],cam=cv((CX+2.0,0,4.5),9.6,7,.5,(CX+2.1,0,4.6),8.4,2,.3,f=30),**CLO)
LQ_=wat("13",11,6)
add("Он уже ушёл",[("13",6,11)],post=.26,sling=-9,actors=[A("hero",seq((0,dict(HUG,hz=-1.9,ny=44)),(LQ_+.1,dict(ny=44,np=2)),(LQ_+.45,dict(ny=10,np=0)),(9,dict())),(CX-1.7,.2,.55),6,None,fx((0,dict(wide=.9,up=.9,lookx=.7)),(LQ_+.4,dict(lookx=.0,wide=.5,sad=.4)))),A("vova",seq((0,dict(HUG,hz=-1.9,ny=-46,rol=-4,Rx=-.30,Ry=-1.1,Rz=3.6,Lx=.75,Ly=-1.7,Lz=3.4)),(.5,dict(rol=-9,np=6)),(9,dict())),(CX+1.9,.2,.55),-10,None,lambda t:dict(lookx=-.8,up=.6,wide=.3,op=(.10+.32*abs(sin(t*9)))*(t>.95)*(t<LQ_+.35)))],cam=cv((CX,0,4.6),12.6,-4,.6,(CX,0,4.7),10.4,0,.4,f=30),**CLO)
# ================================================================ 8. Тридцать девять лет
add("Вова спрятался лучше всех",[("14",0,3)],post=.05,actors=[A("vova",walk(.8,.55,0,dict(DN,np=-4,Rx=-.35,Ry=-1.0,Rz=4.9),0.),lambda t,D:(-1.6+.5*t,-9.0-1.2*t,0),4,None,fx((0,dict(blink=.7,squint=.4)),(.8,dict(blink=0,squint=.3,up=.6)),(1.4,dict(up=.8,wide=.4)))),P_("hero",seq((0,dict(PT(-1,3.6,-1.3,1.6),ny=-10)),(9,dict())),3.0,-8.2,-14,dict(smile=1.2,up=.6,lookx=-.6)),S_(seq((0,dict(CROUCH,pit=40,hz=-1.2,ny=0)),(.7,dict(DN,pit=10,hz=-.2,ny=-10,np=6)),(1.0,dict(OOPS,ny=0,np=8)),(9,dict())),1.0,13.0,0,fx((0,dict(sad=.9)),(.75,dict(wide=1.3,up=1.2,lookz=-.7))),jaw=lambda t:.05+.4*sm((t-.8)/.15))],cam=cv((.4,-6,7.6),26,-7,-.8,(.4,-7,7.2),22.5,-1,-1.2,f=28),on=("tl1","lampn"),**DUS)
HGG=dict(CROUCH,hz=-1.45,pit=42,np=2,Rx=-.62,Ry=-2.30,Rz=1.30,Lx=.62,Ly=-2.30,Lz=1.30)
add("Тридцать девять лет назад",[("14",4,7)],post=.24,tears=1,actors=[S_(lambda t:full(dict(HGG,hx=.03*sin(t*22),np=6+3*sin(t*9))),0,2.2,0,dict(blink=.85,sad=1.2,smile=1.3),jaw=lambda t:.12+.08*abs(sin(t*9))),P_("vova",seq((0,dict(DN,Rx=-1.5,Ry=.7,Rz=4.2,Lx=1.5,Ly=.7,Lz=4.2,np=-20)),(.5,dict(np=-10,nr=10)),(9,dict())),0,-6.6,0,dict(blink=1,smile=1.4))],cam=cv((0,-4,8.4),25,8,-1.4,(0,-4.6,7.8),20.5,1,-1.6,f=28),on=("tl1","lampn"),**DUS)
w0,wd=cut("wip",8,1.05)
D_("Вова","wip",w0,wd,"vova",cv((0,-4,7.4),34,-10,-.6,(0,-5,7.0),27.5,7,-1.6,f=28),dict(smile=1.4,op=.5,up=.6),loc=(-2.6,-8.8,0),mates=[("hero","wip",(3.0,-8.0,0),-6,DF[0]),("sch","wip",(.6,9.5,0),0,dict(smile=1.4,up=.8,op=.4)),("gena","wip",(-7.0,-4.6,0),8,DF[1]),("mama","wip",(7.4,-4.4,0),-8,DF[2])],on=("tl1","lampn"),hop=0,**DUS)
# ================================================================ 9. Обернись
add("Теперь водит Вова",[("15",0,2)],post=.05,actors=[A("vova",lambda t:full(dict(DN,Rx=-.30,Ry=-.98,Rz=4.95,Lx=.30,Ly=-.98,Lz=4.95,np=10+3*abs(sin(t*7)),pit=10)),(0,24.3,0),180,None,dict(blink=1)),A("hero",walk(.44,.8,.8,dict(DN,ny=30),0.),lambda t,D:(-4.6-2.2*t,14.0-1.0*t,0),-70,None,dict(up=.7,wide=.5))],cam=cv((-1.6,18,6.2),25,8,1.2,(-1.8,19,6.0),21,3,.6,f=29),on=("board","n0"),**DAY)
add("Прячется монстр",[("15",3,5)],post=.22,actors=[S_(seq((0,dict(GH,ny=20)),(.55,dict(GH,ny=0,pit=-6,hz=.05)),(9,dict())),PX_-3.0,6.0,0,fx((0,dict(wide=.6,up=.7,lookx=.6)),(.6,dict(blink=1,smile=1.))),jaw=JW(.02,.02))],cam=cv((PX_-3.0,4,11.0),45,7,-3.6,(PX_-3.0,4,11.2),39,1,-4.4,f=28),on=("post2","tl1"),**DAY)
add("Не можем найти",[("16",0,4)],post=.05,vase=1,actors=[P_("hero",seq((0,dict(DN,Rx=-.9,Ry=-1.3,Rz=4.2,Lx=.9,Ly=-1.3,Lz=4.2,pit=20,np=20)),(.8,dict(pit=26,np=28)),(9,dict())),VX+3.2,VY-.4,-86,dict(up=.6,lookz=-.7)),P_("sister",seq((0,dict(CROUCH,ny=30)),(.6,dict(ny=-30)),(9,dict())),VX-3.4,VY-1.6,20,dict(up=.7,lookz=-.5)),P_("cop",seq((0,dict(DN,Rx=-.62,Ry=-1.05,Rz=5.05,ny=-30)),(.9,dict(ny=30)),(9,dict())),VX+7.0,VY+2.0,-10,dict(squint=.4)),P_("vova",seq((0,dict(DN,Lx=.62,Ly=-1.05,Lz=5.05,ny=30)),(.9,dict(ny=-30)),(9,dict())),VX+.4,VY+6.0,0,dict(squint=.4))],cam=cv((VX+1.6,VY+1,5.4),24,-8,1.6,(VX+1.8,VY+1,5.2),21,-2,1.0,f=29),on=("vase","board","n0"),**DAY)
add("Четыре этажа",[("16",5,9)],post=.06,actors=[P_("hero",seq((0,dict(DN)),(.35,dict(DN,Lx=1.3,Ly=-.5,Lz=6.5,np=-16)),(.95,dict(SHRUG,np=2)),(9,dict())),-1.2,-9.0,4,fx((0,dict(sad=.4,up=.6)),(.35,dict(up=.9,lookz=.8)),(.95,dict(up=1.,sad=.4,lookz=0)))),P_("vova",IDL(1,np=-2),2.4,-8.0,-8,fx((0,dict(squint=.3)),(.4,dict(up=.7,lookx=-.5)))),P_("sister",IDL(2),-4.6,-8.2,10,dict(up=.6,lookx=.5))],cam=cv((-.6,-8,5.2),16.5,-4,.8,(-.6,-8,5.2),14.4,0,.5,f=30),on=("board","n0"),**DAY)
FIN=[("hero",-1.2,-9.0,4),("vova",2.4,-8.0,-8),("sister",-4.6,-8.2,10),("gena",5.8,-6.4,-12),("mama",-7.2,-5.6,12)]
FC=cv((-.4,-8,5.4),14.4,0,.5,f=30)
add("Обернись",[("17",0,0)],pre=.16,post=.02,actors=[P_(w,seq((0,dict(DN,np=0)),(.30,dict(DN,np=-10)),(9,dict())),x,y,r,fx((0,dict(up=.5)),(.32,dict(wide=.7,up=.8,lookz=.6)))) for w,x,y,r in FIN],cam=FC,on=("board","n0"),**DAY)
FGR=.10
add("Сзади",dur=1.62,fing=FGR,actors=[P_(w,seq((0,dict(DN,np=-10)),(.35+.06*i,dict(FEAR,np=-22,pit=-6,hz=-.2)),(9,dict())),x,y,r,fx((0,dict(wide=.7,up=.8,lookz=.6)),(.30+.06*i,dict(wide=1.4,up=1.3,lookz=.9,op=.7,sad=.3)))) for i,(w,x,y,r) in enumerate(FIN)],cam=cv((-.4,-8,5.4),14.4,0,.5,(-.4,-8,5.5),12.8,0,.4,f=30),on=("board","n0","fing"),**dict(DAY,sunk=.30,amb=.62))
if __name__=="__main__":shots(("pages","stop_","roll_","run","vase","vased","suck","flour","dough","roar","point","lift","call","slats","eyes","sling","tears","fing","thump"))
