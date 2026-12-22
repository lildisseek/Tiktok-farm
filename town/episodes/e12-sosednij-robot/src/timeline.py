"""«В этом городе» 12 «Соседний робот» — хронометраж. Порядок сцен — по образцу 7714535612778384671; текст, робот-телевизор, таблички городов и финал со счётчиком свои."""
import sys
sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep12")
from act import *
from dims import *
from world import *
start("/home/claude/ep12","/home/claude/ep12/voice",1.28,dict(kaka="kaka",say="say",flo="flo",gang="gang",sav="sav"),dict(monster=D_MON,rob=D_ROB),dict(monster=GM,rob=GR_,sister=.70,hol1=.62,hol2=.62,hol3=.62))
exec(open("/home/claude/ep12/cuts.py").read())
AR=dict(set="ar");SQ=dict(set="sq");IN_=dict(set="in",light="void");EV=dict(dawn=1)
mon=lambda p=None,loc=MN,rz=0,face=None,**k:A("monster",p,loc,rz,GM,face,jaw=k.pop("jaw",None) or(lambda t:.14+.10*sin(t*4)),**k)
rob=lambda p=None,loc=RB,rz=0,face=None,**k:A("rob",p,loc,rz,GR_,face,**k)
RDN=dict(DN,Rx=-2.0,Lx=2.0,Rz=2.5,Lz=2.5,Ry=-.25,Ly=-.25)
RI=breath(RDN,.03,.8);MI=breath(dict(LO,pit=8,np=6),.05,1.0)
BAL=lambda s=0:(lambda t:full(dict(DN,hz=-.25,Rx=-2.1,Ry=-.3,Rz=4.3+.55*sin(t*9+s),Lx=2.1,Ly=-.3,Lz=4.3-.55*sin(t*9+s),rx=-.85,lx=.85,ko=.6,pit=6)))
CLAP=lambda s=0,f=11:(lambda t:full(dict(DN,Rx=-.10-.42*(.5+.5*sin(t*f+s)),Ry=-1.45,Rz=4.1,Lx=.10+.42*(.5+.5*sin(t*f+s)),Ly=-1.45,Lz=4.1,hz=.05*sin(t*f+s),np=-10,rol=2*sin(t*3+s))))
# падения: назад столбом и вперёд ничком; H — высота бёдер
def fallb(t0,H,w=.55,kick=1.):
    F=(H-.3)*.95
    def g(t):
        u=min(1,max(0,(t-t0)/w))**2.1;b=sm((t-t0+.22)/.22);k=max(0,t-t0-w);j=.30*np.exp(-9*k)*abs(sin(17*k))*(t>t0+w)
        return full(dict(DN,hz=-(H-.80)*u+j,hpit=-86*u,pit=-84*u-6*b*(1-u),np=8*b*(1-u)+16*u,Rx=(-1.4-1.1*b)*(1-u)-2.5*u,Lx=(1.4+1.1*b)*(1-u)+2.5*u,Rz=(2.6+3.0*b)*(1-u)+.55*u,Lz=(2.6+3.0*b)*(1-u)+.55*u,Ry=-.4*b*(1-u)+2.7*u,Ly=-.4*b*(1-u)+2.5*u,rx=-.55-.3*u,lx=.55+.35*u,ry=-1.5*kick*b*(1-u)-F*u,ly=-.5*kick*b*(1-u)-F*u,rz=1.2*kick*b*(1-u)+(.35+.9*np.exp(-3*k)*(1 if t>t0+w else u))*u,lz=.4*b*(1-u)+.35*u,ko=.4))
    return g
def prone(H,np_=-78,**k):F=(H-.3)*.97;return dict(DN,hz=-(H-.50),hpit=86,pit=84,np=np_,Rx=-2.2,Ry=-2.9,Rz=.35,Lx=2.2,Ly=-2.9,Lz=.35,rx=-.7,ry=F,rz=.10,lx=.7,ly=F,lz=.10,ko=.1,**k)
def fallf(t0,H,w=.6,np_=-78,L=0,pre=None):
    P=prone(H,np_)
    if L>0:P.update(Lx=1.7,Ly=.9,Lz=.3)
    if L<0:P.update(Rx=-1.8,Ry=.9,Rz=.3)
    S=full(dict(DN,Rx=-2.6,Lx=2.6,Rz=5.2,Lz=5.2,pit=10));Q=full(P);Z=full(DN)
    def g(t):
        z=pre(t) if pre else Z
        u,b=min(1,max(0,(t-t0)/w))**2.0,sm((t-t0+.25)/.25);return {k:((S[k] or 0)*b+(z[k] or 0)*(1-b))*(1-u)+(Q[k] or 0)*u for k in d.CH}
    return g
HM,HR=3.55,2.72
KJ=lambda t:.18+.22*abs(sin(t*6.3))
# ================================================================ 1. Наш монстр
def stomp(t):
    """шаг на площадь и стойка"""
    return seq((0,dict(LO,rz=1.5,ry=-1.6,rx=-.7,hx=.35,pit=12)),(.30,dict(rz=.0,ry=-.5,hx=0,hz=-.5)),(.62,dict(DN,Rx=-2.3,Lx=2.3,Rz=4.6,Lz=4.6,pit=-4,np=-6,hz=0)),(3,dict()))(t)
add("Хук",[("01",0,2)],pre=.02,dur=1.08,crowd="ours",thump=(.30,),thumpk=5,actors=[mon(stomp,ML,jaw=lambda t:.2+.6*(t>.5),face=fx((0,dict(squint=.3,angry=.4)),(.55,dict(up=.9,wide=.5))))],cam=C((-68,-104,6),(-55,0,35),(-65,-95,6),(-55,0,36),27),**AR)
add("Танцует монстр",[("02",0,3)],post=.05,crowd="ours",actors=[mon(mc=mc("kaka",.05,hi=.2),loc=ML,face=dict(up=.7,squint=.1),jaw=KJ),A("gran",CLAP(1),(-61.2,-78,0),rz=172,face={}),A("hero",CLAP(0),(-55.2,-79,0),rz=183,face={})],song=("kaka",.05,-11),cam=C((-60,-95,4.6),(-55.5,0,34),(-58,-93,4.4),(-55,0,33.5),25),**AR)
KF=fx((0,dict(up=.8,wide=.3)),(1.0,dict(squint=.4,brR=.8)),(1.9,dict(up=1,wide=.5)),(3.0,dict(squint=.35)))
mdance("монстр","kaka",KA0,2.50,"monster",C((-64,-92,9),(-55,0,33.5),(-59,-88,9),(-55,0,33),28),KF,loc=ML,sc=GM,opt=dict(hi=.2),crowd="ours",akw=dict(jaw=KJ),**AR)
mdance("монстр 2","kaka",KA1,1.80,"monster",C((-42,-66,5),(-55,0,37),(-46,-64,5),(-55,0,37),25),KF,loc=ML,sc=GM,opt=dict(hi=.2),crowd="ours",akw=dict(jaw=KJ),**AR)
# ================================================================ 2. Соседи и робот
add("Монстра нет",[("02",4,8)],post=.12,crowd=None,place=1,actors=[A("rab",seq((0,dict(DN,np=-6)),(.55,dict(Rx=-1.5,Ry=-.9,Rz=3.6,Lx=1.5,Ly=-.9,Lz=3.6,np=0)),(1.0,dict(Rz=3.2,Lz=3.2,nr=9)),(3,dict())),(61.6,-60,0),rz=-14,face=fx((0,dict(sad=.6,up=.4)),(.55,dict(sad=1.,brL=.7,lookx=-.5))),blink=1)],cam=C((55.5,-83,4.4),(57.6,-56,8.2),(56,-80,4.3),(57.6,-56,8.2),27),**AR)
add("Собрали робота",[("02",9,12)],post=.18,crowd="theirs",scaf=1,crane=lambda t,D:sm((t-.55)/.8),sparks=(.05,.3,.5,.8),scr=((0,"off"),(.80,"face")),actors=[rob(seq((0,dict(RDN,np=16,Rx=-1.7,Lx=1.7)),(.78,dict(np=16)),(1.0,dict(np=-6,pit=-3)),(1.45,dict(HU,Rx=-2.6,Lx=2.6,Rz=5.6,Lz=5.6,np=-8)),(3,dict())),RR,face=fx((0,dict(blink=1)),(.80,dict(blink=1)),(.90,dict(wide=.9,up=.8,blink=0)),(1.4,dict(smile=1.2,op=.7))),noblink=1)],cam=C((44,-98,7),(55,0,34),(49,-92,7),(55,0,35),27),**AR)
RF=fx((0,dict(smile=.9,up=.5)),(1.1,dict(smile=1.2,op=.7)),(2.0,dict(squint=.5,grin=.8)),(3.0,dict(smile=1.2,op=.5,up=.7)),(3.9,dict(winkL=1,smile=1.)))
mdance("робот","say",SA0,2.40,"rob",C((46,-90,9),(55,0,31.5),(51,-86,9),(55,0,31),28),RF,loc=RR,sc=GR_,opt=dict(hi=.25),crowd="theirs",**AR)
mdance("робот 2","say",SA1,2.10,"rob",C((69,-66,5),(55,0,34),(65,-63,5),(55,0,34),25),RF,loc=RR,sc=GR_,opt=dict(hi=.25),crowd="theirs",**AR)
# ================================================================ 3. Поединок
go=lambda x0,x1,T:(lambda t,D:(x0+(x1-x0)*sm(t/T),0,0))
add("Раз в год",[("03",0,5)],post=.06,crowd="both",banner=1,thump=(.42,.95),thumpk=3,actors=[mon(lambda t:walk(1.05,1.2,.4,dict(LO,pit=8,np=4),1.)(t) if t<1.2 else full(dict(LO,pit=8,np=4)),lambda t,D:(-42+19*sm(t/1.3),0,0),rz=0,rzf=lambda t,D:70-58*sm((t-.7)/.7),face=dict(angry=.6,squint=.2)),rob(lambda t:walk(1.05,1.1,.3,dict(RDN),1.)(t) if t<1.2 else full(RDN),lambda t,D:(42-19*sm(t/1.3),0,0),rzf=lambda t,D:-70+58*sm((t-.7)/.7),face=dict(squint=.3,smile=.6))],cam=C((0,-150,16),(0,0,44),(0,-136,14),(0,0,42),28),**AR)
add("Кто проиграл",[("03",6,10)],post=.14,actors=[],convoy=1,cam=C((RD[0]-3,-32,3.8),(RD[0]-1.6,6,8.2),(RD[0]+.6,-30.5,3.6),(RD[0]+.2,6,8.0),25),set="road")
add("Четыре тысячи",[("04",0,4)],post=.05,crowd=None,scr=((0,"face"),(.30,"1000"),(.55,"2000"),(.80,"3000"),(1.05,"4000")),actors=[rob(breath(dict(RDN,np=4),.02,.8),RB,rz=0,face=dict(smile=.8,up=.5))],cam=C((13,-46,51.5),(18.2,0,54.6),(16,-39,52.5),(18.0,0,54.6),29),**AR)
add("Наш знает пять",[("04",5,7)],post=.04,crowd=None,actors=[mon(seq((0,dict(LO,pit=6,np=2)),(.32,dict(DN,Rx=-1.5,Ry=-1.6,Rz=6.0,Lx=1.9,Lz=2.6,np=-4,pit=0)),(3,dict())),MN,face=fx((0,dict(squint=.2)),(.35,dict(up=.9,brR=.8,wide=.3))),jaw=lambda t:.35)],cam=C((-26,-66,46),(-20,0,49),(-24,-61,47),(-20,0,50),28),**AR)
add("Падать",[("04",8,13)],post=.22,crowd="both",thump=(1.02,),thumpk=13,dust=(MN[0],8,1.02,3.0),hop=1.02,actors=[mon(fallb(.50,HM,.52,1.2),MN,rz=-16,face=fx((0,dict(up=.6)),(.45,dict(wide=1.3,up=1.2)),(1.02,dict(blink=1))),jaw=lambda t:.3+.5*(t>.5))],cam=C((-30,-112,10),(-19,0,28),(-28,-106,9),(-19,4,20),27),**AR)
# ================================================================ 4. Помогали все
add("Помогали все",[("05",0,2)],post=.02,crowd="sqc",actors=[A("hero",seq((0,dict(DN)),(.45,dict(HU,Rx=-1.2,Lx=1.2,Rz=5.6,Lz=5.6)),(3,dict())),(-3.4,-92,0),rz=8,face=dict(op=.9,smile=1.,up=.8)),A("gran",lambda t:joy(t*.8),(0.2,-93.6,0),rz=0,face=dict(op=1,smile=1.,up=.8)),A("mayor",seq((0,dict(DN)),(.4,dict(DN,Rx=-1.3,Rz=5.7,Ry=-.7,Lx=1.5,Lz=2.6)),(3,dict())),(3.8,-92,0),rz=-8,face=dict(op=.8,up=1))],cam=C((0,-111,4.0),(0,-60,9.5),(0,-108.5,3.8),(0,-60,9.0),28),**SQ)
add("Памятник",[("05",3,4)],post=.16,ped=1,noblink=1,actors=[A("pam",seq((0,dict(DN,Rx=-1.1,Ry=-1.1,Rz=6.1,Lx=1.2,Lz=2.6)),(.38,dict(ny=2)),(.56,dict(ny=-34,np=4)),(.95,dict(ny=30)),(3,dict())),(PM[0],PM[1],2.5),rz=0,face=fx((0,dict()),(.45,dict(up=.8,wide=.5)),(.98,dict(smile=1.,brL=.8))))],cam=C((3.0,-106,6.5),(.2,-90,7.4),(2.2,-103.6,6.7),(.1,-90,7.7),31),**SQ)
REC=lambda x,y,p=RI,**k:rob(p,(x,y,0),**k)
mdance("памятник","flo",FL0,3.40,"pam",C((-2.6,-107.5,4.4),(0,-88,7.0),(2.0,-106,4.2),(0,-88,6.8),28),fx((0,dict(smile=.9,squint=.3)),(1.2,dict(op=.7,smile=1.1,up=.8)),(2.4,dict(grin=1,squint=.4))),loc=(PM[0],PM[1],2.5),ped=1,scr=((0,"rec"),),extra=[REC(13,-6,breath(dict(RDN,np=14,pit=6),.03,.8),rz=8)],**SQ)
add("Даже мэр",[("06",0,1)],post=.02,ped=0,hall=0,actors=[A("mayor",seq((0,dict(DN,np=8)),(.4,dict(DN,np=-4)),(3,dict())),(HL[0],HL[1],1.2),rz=0,face=dict(squint=.3,brR=.7))],cam=C((HL[0]-2.6,-103,5.4),(HL[0],-89,6.6),(HL[0]-2.0,-101.6,5.5),(HL[0],-89,6.7),30),**SQ)
add("Первый раз за срок",[("06",2,6)],post=.08,hall=.95,shades=.52,actors=[A("mayor",seq((0,dict(DN,Rx=-.9,Ry=-1.3,Rz=4.2)),(.42,dict(Rx=-.42,Ry=-1.12,Rz=5.35)),(.60,dict(Rx=-.42,Ry=-1.12,Rz=5.35)),(.95,dict(DN,Rx=-1.7,Lx=1.7,Rz=3.0,Lz=3.0,Ry=-.5,Ly=-.5,np=-6,yaw=-8)),(3,dict())),(HL[0],HL[1],1.2),rz=0,face=fx((0,dict(squint=.3)),(.95,dict(smile=.8,grin=.5,brR=.8))))],cam=C((HL[0]+3.2,-107.5,5.0),(HL[0]+2.4,-88,6.6),(HL[0]+2.8,-105.8,5.0),(HL[0]+2.4,-88,6.5),30),**SQ)
mdance("мэр","gang",GA0,3.40,"mayor",C((HL[0]+3.0,-108.5,4.2),(HL[0],-88,6.6),(HL[0]-1.5,-106.5,4.0),(HL[0],-88,6.4),29),fx((0,dict(grin=1)),(1.1,dict(op=.7,smile=1.,up=.8)),(2.3,dict(smile=1.1,op=.3))),loc=(HL[0],HL[1],1.2),opt=dict(hi=.25),hall=1,shades=0,**SQ)
add("Даже бабушка",[("07",0,1)],post=.03,clin=1,iv=lambda t,D:(-3.6+1.6*sm(t/.8),-.4),actors=[A("gran",walk(.6,.45,0,dict(DN,Rx=-1.35,Ry=-.75,Rz=4.0)),lambda t,D:(CL[0]-1.4+1.6*sm(t/.8),CL[1],0),rzf=lambda t,D:55-50*sm((t-.3)/.5),face=dict(squint=.35,smile=.6))],cam=C((CL[0]-2.4,-105,4.6),(CL[0]+.6,-88,5.6),(CL[0]-1.8,-103.4,4.6),(CL[0]+.6,-88,5.6),30),**SQ)
add("Отпросилась с уколов",[("07",2,5)],post=.10,clin=1,iv=lambda t,D:(-4.5,-1.6),actors=[A("med",seq((0,dict(DN,Rx=-1.55,Ry=-.75,Rz=4.9,Lx=1.2,Ly=-.8,Lz=3.6)),(.8,dict(ny=10,np=6,Lz=4.4)),(1.3,dict(ny=-14,np=0,Rz=5.2)),(3,dict())),(CL[0]+3.4,CL[1]+6.6,1.2),rz=-8,face=fx((0,dict(squint=.35,angry=.4)),(.8,dict(up=.6,lookz=-.6,lookx=.4)),(1.3,dict(squint=.5,brL=.9)))),A("gran",breath(dict(DN,Rx=-1.45,Ry=-.6,Rz=4.0,np=4),.02,1.),(CL[0]-2.4,CL[1]-1.4,0),rz=10,face=fx((0,dict(squint=.2)),(.7,dict(lookx=1.,smile=.7)),(1.2,dict(winkR=1,smile=1.1))))],cam=C((CL[0]-1.4,-108,5.0),(CL[0]+.4,-86,5.8),(CL[0]-1.0,-106,4.9),(CL[0]+.4,-86,5.8),30),**SQ)
mdance("бабушка","sav",SV0,3.40,"gran",C((CL[0]-3.4,-107.5,4.0),(CL[0],-88,4.8),(CL[0]+1.6,-105.6,3.8),(CL[0],-88,4.6),29),fx((0,dict(grin=1,squint=.4)),(1.2,dict(op=.8,smile=1.1,up=1)),(2.4,dict(squint=.5,smile=1.)),(3.1,dict(winkL=1,op=.6,smile=1.2))),loc=(CL[0]-.2,CL[1],0),opt=dict(hi=.2),clin=1,iv=lambda t,D:(-3.7,1.4),**SQ)
# ================================================================ 5. Лучше
add("Робот повторил",[("08",0,3)],post=.05,crowd="both",banner=1,scr=((0,"rec"),(.62,"play")),actors=[rob(seq((0,dict(RDN,np=14)),(.62,dict(np=2)),(1.0,dict(RDN,Rx=-2.1,Lx=2.1,Rz=3.4,Lz=3.4,hz=-.2,ko=.4)),(3,dict())),RB,rz=0,face={}),mon(MI,MN,rz=10,face=dict(sad=.4,lookx=.6))],cam=C((10,-78,30),(17,0,43),(12,-73,31),(17,0,43),28),**AR)
R3=dict(sc=GR_,loc=RB,crowd="both",banner=1)
mdance("робот: памятник","flo",2.42,1.10,"rob",C((9,-92,8),(19,0,31),(12,-88,8),(19,0,31),28),dict(grin=.8,squint=.4),**R3,**AR)
mdance("робот: мэр","gang",2.72,1.15,"rob",C((31,-86,6),(19,0,32),(28,-83,6),(19,0,32),27),dict(smile=1.,op=.5),opt=dict(hi=.25),**R3,**AR)
mdance("робот: бабушка","sav",.62,1.15,"rob",C((19,-82,5),(19,0,33),(19,-76,5),(19,0,34),27),dict(squint=.5,smile=1.2,op=.4),opt=dict(hi=.2),**R3,**AR)
droop=lambda s:breath(dict(DN,np=24,pit=13,hz=-.12,Rx=-1.15,Lx=1.15,Ry=-.5,Ly=-.5,Rz=2.4,Lz=2.4),.03,.8+.1*s)
add("Лучше",[("08",4,4)],pre=.12,post=.40,shades=0,actors=[A("pam",droop(0),(0,-88,0),rz=0,face=dict(sad=1.2,squint=.3,lookz=-.6)),A("mayor",droop(1),(-3.1,-89.4,0),rz=10,face=dict(sad=1.2)),A("gran",droop(2),(3.1,-89.4,0),rz=-10,face=dict(sad=1.2,squint=.4,lookz=-.6))],cam=C((0,-106.5,3.8),(0,-88,4.4),(0,-105,3.7),(0,-88,4.2),30),**SQ)
# ================================================================ 6. Я
BEND=dict(RDN,pit=30,np=16,hpit=6,hz=-.35,Rx=-1.9,Ry=-1.2,Rz=1.7,Lx=1.9,Ly=-1.2,Lz=1.7,ko=.5)
add("Посмотрел на меня",[("09",0,3)],post=.08,scr=((0,"face"),),actors=[rob(seq((0,dict(RDN,np=10)),(.75,dict(BEND)),(3,dict())),(5,-46,0),rz=0,face=fx((0,dict(squint=.2)),(.7,dict(up=1.,wide=.6,lookz=-.5)))),A("hero",seq((0,dict(DN,np=-10)),(.55,dict(DN,np=-28,pit=-6,hz=-.1)),(3,dict())),(1.4,-91.5,0),rz=182,face={})],cam=C((-2.4,-106,3.2),(3.4,-50,26),(-2.0,-104.6,3.1),(3.4,-52,28),24),**SQ)
add("Не умею",[("09",4,8)],post=.06,actors=[A("hero",seq((0,dict(FEAR,np=-8)),(.45,dict(DN,Rx=-1.5,Ry=-.9,Rz=3.5,Lx=1.5,Ly=-.9,Lz=3.5,np=2)),(1.1,dict(SHY)),(3,dict())),(0,-91,0),rz=0,face=fx((0,dict(wide=.7,up=.9)),(.45,dict(sad=.9,up=.5)),(1.1,dict(sad=.9,lookz=-.7,squint=.2))))],cam=C((1.6,-103.4,5.6),(0,-91,5.1),(1.2,-101.6,5.5),(0,-91,5.2),32),**SQ)
stepf=lambda t:walk(.8,.8,0,dict(DN))(t)
add("Споткнулся",[("09",9,12)],post=.32,laces=1,thump=(1.22,),thumpk=2,actors=[A("hero",fallf(.72,HR,.50,-70,pre=stepf),lambda t,D:(0,-87.6-3.4*sm(t/.75)-1.3*sm((t-.72)/.5),0),rz=0,face=fx((0,dict(squint=.2,up=.3)),(.62,dict(wide=1.3,o=1,up=1)),(1.22,dict(blink=1,grin=1))))],cam=C((4.6,-106.4,2.8),(.2,-90,3.8),(4.0,-105.4,2.6),(.1,-91,2.2),32),**SQ)
add("Искал танец",[("10",0,3)],post=.05,crowd=None,scr=((0,"s1"),(.30,"s2"),(.60,"s3"),(.90,"s1"),(1.2,"s2")),actors=[rob(breath(dict(RDN,np=8,nr=6),.02,.8),RB,face={})],cam=C((16,-47,51),(18.4,0,54.0),(16.6,-42,52),(18.4,0,54.2),29),**AR)
add("Не нашёл",[("10",4,5)],post=.12,crowd=None,scr=((0,"none"),),actors=[rob(seq((0,dict(RDN,nr=6)),(.3,dict(nr=-10)),(3,dict())),RB,face={})],cam=C((21,-43,52.5),(18.6,0,54.4),(20.4,-39,53),(18.6,0,54.4),29),**AR)
glit=lambda t:full(dict(RDN,Rx=-2.2,Ry=-.9,Rz=5.2,Lx=2.4,Ly=-.3,Lz=3.4,rol=9+(1.6*sin(t*61) if t>.25 else 0),nr=-15+2.4*sin(t*53),rz=.7*sm(t/.2),ry=-.4,hx=.12*sin(t*47)*.3))
add("Завис",[("10",6,7)],pre=.08,post=.30,crowd="both",banner=1,puff=.25,scr=((0,"err"),(.32,"off"),(.42,"err"),(.74,"off"),(.82,"err")),actors=[rob(glit,RB,rz=-6,face={}),mon(MI,MN,rz=24,face=dict(up=1.,wide=.6,lookx=.9))],cam=C((6,-86,24),(16,0,43),(8,-80,25),(16,0,43.5),28),**AR)
# ================================================================ 7. Все упали
add("Монстр следом",[("11",0,4)],post=.10,crowd="ours",thump=(1.52,),thumpk=14,quake=.0,dust=(-30,-30,1.52,3.4),hop=1.52,actors=[mon(fallf(.82,HM,.70,-60,pre=lambda t:walk(1.1,.9,.2,dict(LO,pit=6,np=2))(t)),lambda t,D:(-30,8-10*sm(t/.8),0),rz=0,face=fx((0,dict(squint=.2)),(.75,dict(wide=1.3,up=1.2)),(1.52,dict(blink=1))),jaw=lambda t:.2+.6*(t>.8))],cam=C((-44,-122,12),(-31,-8,32),(-42,-117,11),(-31,-24,14),26),**AR)
LN=[("cop",-7.6,.10),("courier",-4.6,.30),("timka",-1.6,.50),("mayor",1.5,.70),("gran",4.6,.90),("pam",7.7,1.10)]
add("Весь город",[("11",5,9)],post=.30,thump=tuple(t+.52 for _,_,t in LN),thumpk=1.3,actors=[A(w,fallb(t,HR,.52,.7),(x,-88-.5*(i%2),0),rz=[10,-8,6,-6,8,-10][i],face=fx((0,dict(up=.5,smile=.6)),(t+.05,dict(wide=1.3,o=1,up=1)),(t+.55,dict(blink=1,grin=1)))) for i,(w,x,t) in enumerate(LN)],cam=C((-3.4,-112.5,4.6),(-.6,-86,4.8),(2.4,-111,4.4),(.6,-86,3.8),28),**SQ)
add("Поклонился",[("12",0,1)],post=.16,crowd="both",banner=1,scr=((0,"face"),),actors=[rob(seq((0,dict(RDN)),(.55,dict(RDN,pit=44,np=10,hpit=16,hy=.3,Rx=-.45,Ry=-1.25,Rz=3.7,Lx=2.4,Ly=.5,Lz=3.0,hz=-.12)),(3,dict())),RB,rz=0,face=fx((0,dict(smile=.4)),(.4,dict(blink=1,smile=.9))))],cam=C((8,-96,9),(18,0,31),(10,-91,9),(18,0,30),28),**AR)
add("Все хлопали",[("12",2,3)],post=.08,crowd="sqc",conf=1,actors=[A("rab",CLAP(0),(-4.2,-91,0),rz=8,face=dict(smile=1.1,op=.6,up=.6)),A("gran",CLAP(1.4),(0,-93,0),rz=0,face=dict(smile=1.,squint=.4,op=.4)),A("cop",CLAP(2.6),(4.2,-91,0),rz=-8,face=dict(smile=1.,op=.6,up=.8))],cam=C((0,-110,4.4),(0,-80,7.4),(0,-107.6,4.2),(0,-80,7.2),28),**SQ)
CUP=dict(DN,Rx=-.52,Ry=-1.02,Rz=4.9,Lx=.52,Ly=-1.02,Lz=4.9,np=-22,pit=-5)
add("Я спросил",[("12",4,11)],post=.10,scr=((0,"face"),),actors=[rob(breath(dict(BEND,np=4,ny=-6),.03,.8),(11,-58,0),rz=-20,face=fx((0,dict(up=.7,lookz=-.5,lookx=-.5)),(1.5,dict(squint=.2,sad=.5)),(2.2,dict(sad=1.,lookz=-.8)))),A("hero",breath(CUP,.05,2.),(-.2,-90.2,2.5),rz=162,face=dict(op=.8,up=.8))],ped=1,cam=C((-16,-113,7.0),(3.4,-76,20),(-14.4,-111,6.7),(3.4,-76,20.6),25),**SQ)
# ================================================================ 8. Дверца
DW=(RB[0],RB[1]-.68*GR_,39.)
add("Дверца на груди",[("13",0,4)],post=.06,crowd=None,door=lambda t,D:sm((t-.55)/.85),scr=((0,"face"),),actors=[rob(seq((0,dict(RDN,np=22)),(.45,dict(Rx=-.35,Ry=-1.55,Rz=4.15)),(1.4,dict(Rx=-1.35,Ry=-1.7,Rz=4.0,np=26)),(3,dict())),RB,rz=0,face=dict(sad=.5,lookz=-.9,squint=.2))],cam=C((27,-52,38),(18.5,0,41.5),(23.5,-42,38),(18.6,0,40.6),28),**AR)
hol=lambda i,clip,t0,x,z:A(f"hol{i}",mc=mc(clip,t0),loc=(IN[0]+x,IN[1]-3.0,z),rz=0,face={})
add("Таблички",[("13",5,7)],post=.10,lit=9,actors=[hol(1,"flo",.4,-7.2,17.35),hol(2,"gang",.5,0,17.35),hol(3,"say",.3,7.2,17.35)],cam=C((IN[0]-3,IN[1]-34,21.5),(IN[0],IN[1],21.6),(IN[0]-1.6,IN[1]-29,21.6),(IN[0],IN[1],21.6),28),**IN_)
add("Четыре тысячи городов",[("13",8,10)],post=.08,lit=9,actors=[hol(1,"flo",1.8,-7.2,17.35),hol(2,"gang",1.9,0,17.35),hol(3,"say",1.7,7.2,17.35)],cam=C((IN[0]-1.6,IN[1]-29,21.6),(IN[0],IN[1],21.6),(IN[0]+5,IN[1]-128,48),(IN[0],IN[1],52),28,ease="in"),**IN_)
add("По танцу от каждого",[("13",11,14)],post=.14,lit=9,actors=[hol(1,"flo",2.4,-7.2,17.35),hol(2,"gang",2.6,0,17.35),hol(3,"say",3.0,7.2,17.35)],cam=C((IN[0]-5.6,IN[1]-17.5,19.0),(IN[0]-1.0,IN[1]-2,20.0),(IN[0]+4.6,IN[1]-17.5,19.0),(IN[0]+1.0,IN[1]-2,20.0),30),**IN_)
add("Больше нет",[("14",0,5)],post=.42,lit=-1,holoff=(1.62,1.86,2.12),actors=[hol(1,"flo",3.6,-7.2,17.35),hol(2,"gang",3.2,0,17.35),hol(3,"say",4.4,7.2,17.35)],cam=C((IN[0]+2,IN[1]-118,40),(IN[0],IN[1],46),(IN[0],IN[1]-40,22),(IN[0],IN[1],22),28,ease="in"),**IN_)
# ================================================================ 9. Запоминал
add("Не соревновался",[("15",0,2)],post=.08,crowd=None,scr=((0,"face"),),actors=[rob(breath(dict(RDN,pit=14,np=8,Lx=.75,Ly=-2.35,Lz=3.0,Rx=-1.7,Rz=2.6),.02,.7),(17,0,0),rz=-76,face=dict(sad=.6,smile=.4,lookz=-.4)),mon(breath(dict(SIT,Rx=-.75,Ry=-2.3,Rz=3.3,Lx=1.3,Ly=-.5,Lz=1.0,np=-10),.04,.9),(-24,0,0),rz=66,face=dict(up=.9,wide=.3,lookz=.6))],cam=C((-3,-104,16),(0,0,30),(-2,-98,16),(0,0,31),27),**EV,**AR)
add("Запоминал",[("15",3,5)],post=.30,lit=2,actors=[],newp=1,cam=C((IN[0]+9,IN[1]-20,29.6),(IN[0]+7.2,IN[1],30.6),(IN[0]+8.2,IN[1]-14.5,30.4),(IN[0]+7.2,IN[1],31.2),30),**IN_)
add("Обернулся",[("16",0,4)],post=.10,crowd=None,wall=(470,390),scr=((0,"face"),),actors=[rob(seq((0,dict(RDN,np=6)),(.5,dict(RDN,ny=0)),(1.1,dict(np=-4)),(3,dict())),(24,-14,0),rzf=lambda t,D:-10+196*sm((t-.25)/1.1),face=fx((0,dict(sad=.6)),(.4,dict(wide=.6,up=1.)))),mon(breath(dict(LO,np=-4),.05,1.),(-22,-8,0),rz=178,face={})],cam=C((-2,-104,36),(6,0,46),(-10,-108,38),(-4,60,52),25),**EV,**AR)
add("Ещё раз",[("16",5,8)],post=.12,scr=((0,"face"),(.72,"again")),actors=[rob(seq((0,dict(RDN,pit=14,np=6)),(.6,dict(BEND,pit=24,np=4,Rx=-1.0,Ry=-2.5,Rz=2.6)),(3,dict())),(5,-46,0),rz=0,face=dict(sad=.9,up=.8,lookz=-.4)),A("hero",breath(dict(DN,np=-22,pit=-4),.02,1.),(-.6,-91.5,0),rz=176,face={})],cam=C((-4.4,-107,3.6),(3.2,-52,27.5),(-3.8,-105.4,3.4),(3.2,-52,28.5),24),**EV,**SQ)
# ================================================================ 10. Пока можно
def ALLD(t0,hx=0.):
    f=dict(op=.7,smile=1.2,up=.8);m=lambda dt=0:mc("say",t0+dt,hi=.25)
    return [A("gran",mc=m(),loc=(-4.7,-88.6,0),rz=4,face=dict(op=.6,smile=1.1,squint=.3)),A("mayor",mc=m(),loc=(4.7,-88.6,0),rz=-4,face=dict(op=.6,smile=1.,up=.7)),rob(mc=m(),loc=(17.5,0,0),rz=-4,face=dict(smile=1.1,up=.6)),mon(mc=m(),loc=(-17.5,0,0),rz=4,face=dict(up=.9,squint=.1),jaw=KJ),A("timka",mc=m(),loc=(-9.6,-80,0),rz=6,face=f),A("pam",mc=m(),loc=(9.6,-80,0),rz=-6,face=f)]
HF=fx((0,dict(op=.7,smile=1.2,up=.8)),(1.3,dict(smile=1.2,squint=.3)),(2.4,dict(op=.8,smile=1.3,up=1)))
mdance("все","say",SB0,2.45,"hero",C((-1.6,-111,3.4),(0,-60,11.4),(0,-109.5,3.3),(0,-60,11.0),25),HF,loc=(0,-92.6,0),opt=dict(hi=.25),scr=((0,"face"),),wall=(330,250),conf=1,extra=ALLD(SB0),**EV,**SQ)
mdance("все 2","say",SB1,2.25,"hero",C((9,-117,7.5),(0,-40,21),(6,-119,8),(0,-30,25),24),HF,loc=(0,-92.6,0),opt=dict(hi=.25),scr=((0,"face"),),wall=(215,135),extra=ALLD(SB1),sunk=lambda t,D:1-.35*t/D,**EV,**SQ)
add("Пока можно",[("16",9,10)],pre=.16,post=.34,wall=(120,84),scr=((0,"face"),),sunk=lambda t,D:.62-.45*sm(t/D),actors=[A("hero",seq((0,dict(DN,Rx=-1.7,Lx=1.7,Rz=3.4,Lz=3.4)),(.45,dict(DN,np=-4)),(3,dict())),(0,-92.6,0),rz=0,face=fx((0,dict(smile=1.,op=.3)),(.45,dict(smile=0,up=.6,sad=.3)),(.9,dict(sad=.7,up=.6,wide=.4)))),rob(breath(dict(RDN,np=10),.02,.8),(17.5,0,0),rz=-4,face=dict(sad=1.)),mon(MI,(-17.5,0,0),rz=4,face=dict(sad=.8,up=.8))],cam=C((1.4,-107,5.0),(.4,-80,8.4),(1.0,-104.8,5.0),(.3,-80,7.6),29),**EV,**SQ)
add("Счётчик",dur=1.55,light="void",crowd=None,noblink=1,dark=1,scr=((0,"n0"),(.72,"n1")),actors=[rob(lambda t:full(dict(RDN)),RB,face={})],cam=C((17.2,-31,53.2),(17.2,0,54.2),(17.2,-28,53.6),(17.2,0,54.2),29),**AR)
KEYS=("crowd","banner","ped","hall","clin","scr","puff","door","lit","newp","wall","dust","conf","convoy","scaf","crane","sparks","night","dawn","light","set","song","dance","drop","hop","shades","laces","place","iv","holoff","dark","sunk")
if __name__=="__main__":export(KEYS,"-v" in sys.argv)
