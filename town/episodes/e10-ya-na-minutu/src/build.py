"""«В этом городе» 10 «Я на минуту»: парк со стеблем, памятник, пруд, курятник, спальня мэра, мешок, бумажный театр, дом на облаках, стол великана → Town-E10.blend"""
import sys
sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep10")
from kit import *
import beasts as X_,pickle as PK
from beasts import leaf
from world import *
SH=init("/home/claude/ep10",10);r=random.Random(10);q=random.Random(3);EX=PK.load(open("/home/claude/ep10/extra.pkl","rb"))
hv,hn=houses();tree,pine,GRS,FLW=greens();TWR=towers();P_up,P_dn=people()
# ================================================================ город
B=MB();B.box((0,10,-.6),(900,760,1),'7cc25e');B.cone((0,-20,-.1),(0,-20,.03),64,64,'8fd06c',k=80)
for i in range(70):x,y=q.uniform(-60,60),q.uniform(-110,40);B.cone((x,y,.02),(x,y,.06),q.uniform(1.4,4),q.uniform(1.4,4),q.choice(['83c763','98d877','7bbf5a']),k=16)
B.box((0,-104,.03),(11,96,.10),'dcc39a');B.cone((0,-26,.0),(0,-26,.09),15,15,'dcc39a',k=48);B.box((-20,-34,.03),(30,7,.10),'dcc39a',r=(0,0,.05));B.box((18,-30,.03),(26,7,.10),'dcc39a',r=(0,0,.28))
for i in range(46):x=q.uniform(-4.6,4.6);y=q.uniform(-150,-58);B.box((x,y,.09),(q.uniform(.6,1.6),q.uniform(.5,1.3),.03),q.choice(['cfb48a','e6d0aa']),r=(0,0,q.uniform(0,3)))
put("town",obj(B,"Парк"));B=MB()
a_=[2*pi*i/60 for i in range(60)];rp=lambda a:PR*(1+.06*sin(3*a+.6)+.04*sin(5*a))
B.add([(PO[0]+(rp(a)+1.6)*cos(a),PO[1]+(rp(a)+1.6)*sin(a),.07) for a in a_],[tuple(range(60))],'e6d3a6');B.add([(PO[0]+rp(a)*cos(a),PO[1]+rp(a)*sin(a),.12) for a in a_],[tuple(range(60))],'3fa9e0')
for i in range(34):a=q.uniform(0,2*pi);R_=q.uniform(2,PR*.86);B.box((PO[0]+R_*cos(a),PO[1]+R_*sin(a),.16),(q.uniform(1.2,3.4),.16,.02),'9fe0ff')
for i in range(26):a=q.uniform(0,2*pi);R_=PR*1.06;B.ball((PO[0]+R_*cos(a),PO[1]+R_*sin(a),.3),(q.uniform(.6,1.3),q.uniform(.6,1.2),q.uniform(.4,.8)),q.choice(['b9b2a4','a49c8e','cbc4b6']),sub=2,sm=False)
for i in range(22):a=q.uniform(.2,2.9);R_=PR*1.02;x,y=PO[0]+R_*cos(a),PO[1]+R_*sin(a);h=q.uniform(3,5.4);B.cone((x,y,0),(x+q.uniform(-.4,.4),y,h),.10,.05,'5f9a3c',k=5);B.cone((x,y,h*.72),(x,y,h*.98),.22,.22,'8a5a2e',k=7)
put("town",obj(B,"Пруд"))
HSR=[]
for i in range(30):
    a=-2.45+4.9*i/29;R_=q.uniform(82,92);x,y=R_*sin(a),4+R_*cos(a)*.86
    if y<-50 and abs(x)<30:continue
    o=inst(hv[(i*5+1)%6],(x,y,0),-a,q.uniform(1.15,1.4),n="Дом");put("town",o)
    if x>30 and -6<y<34:HSR.append(o)
for i in range(26):
    a=-1.7+3.4*i/25;R_=q.uniform(112,126);x,y=R_*sin(a),4+R_*cos(a)*.9;o=inst(hv[(i*3)%6],(x,y,0),-a,q.uniform(1.4,1.8),n="Дом");put("town",o)
    if x>30 and -10<y<40:HSR.append(o)
for i in range(16):a=-1.2+2.4*i/15;R_=q.uniform(170,220);put("town",inst(TWR[i%4],(R_*sin(a),R_*cos(a),-2),0,q.uniform(.9,1.35),n="Высотка"))
for i in range(64):
    a=q.uniform(-3.1,3.1);R_=q.uniform(46,74);x,y=R_*sin(a),-8+R_*cos(a)
    if (4<x<66 and -92<y<4) or (abs(x)<14 and y<0) or (x-PO[0])**2+(y-PO[1])**2<24**2 or (abs(x-HH[0])<13 and abs(y-HH[1])<16) or (abs(x-BK[0])<14 and y<BK[1]+8 and y>BK[1]-45) or (abs(x-WX)<12 and y<WY+5) or(x>10 and 0<y<24):continue
    put("town",inst([tree,tree,pine][i%3],(x,y,0),q.uniform(0,6),q.uniform(1.1,1.9),n="Дерево"))
for i in range(90):x,y=q.uniform(-50,50),q.uniform(-110,-30);(put("town",inst((GRS+FLW)[i%7],(x,y,0),q.uniform(0,6),q.uniform(.6,1.1),n="Трава")) if abs(x)>7 and (x-PO[0])**2+(y-PO[1])**2>20**2 and (x-PO[0]+8)**2+(y-PO[1]+40)**2>9**2 else None)
put("sky2",clouds(44,(0,40),(230,330),(64,190),(7,13)))
# ================================================================ стебель
GC=['4f9a34','5fb040','6cc04a','478c30']
def strand(B,z0,z1,ph,R_=2.5,r0=2.9,r1=2.3,off=0.,N=12,st=2.4):
    k=int((z1-z0)/st);v=[];f=[];c=[]
    for j in range(k+1):
        z=z0+(z1-z0)*j/k;a=ph+z*.062;cx,cy=R_*cos(a),R_*sin(a);rr=(r0+(r1-r0)*max(0,z)/170)*(1+.05*sin(z*.9+ph))
        for i in range(N):b=2*pi*i/N;v.append((cx+rr*cos(b),cy+rr*sin(b),z-off))
    for j in range(k):
        for i in range(N):f.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i));c.append(GC[(i//3+j//3)%4])
    f+=[tuple(range(N))[::-1],tuple(range(k*N,k*N+N))];c+=['b8e88a','b8e88a'];B.add(v,f,c,sm=True)
CUT=4.6;STK=empty("Стебель",(ST[0],ST[1],CUT));B=MB();[strand(B,CUT,178,ph,off=CUT) for ph in(0,pi)];qq=random.Random(7)
for i in range(22):
    z=16+i*7.4;a=i*2.4+.5;d=(cos(a),sin(a),.42);
    if sin(a)<-.55 and z<62:continue
    leaf(B,(3.6*cos(a),3.6*sin(a),z-CUT),d,qq.uniform(12,18),qq.uniform(3.8,5.4),qq.choice(['7ccf4e','68bc42','8fdc5e']),None,fold=.22)
for i in range(9):
    z=24+i*15;a=i*1.9;p=Vector((4.4*cos(a),4.4*sin(a),z-CUT));P=[p+Vector((cos(a),sin(a),.2))*(k*.7)+Vector((1.1*cos(k*.9),1.1*sin(k*.9),.5*k*.6)) for k in range(12)];[B.cone(tuple(P[k]),tuple(P[k+1]),.26-.018*k,.24-.018*k,'8fdc5e',k=6) for k in range(11)]
o=obj(B,"Стебель верх");o.parent=STK;put("stalk",o);B=MB();[strand(B,-1.5,CUT,ph) for ph in(0,pi)]
for i in range(8):a=i*pi/4+.3;P=[(4*cos(a),4*sin(a),2.2),(7.5*cos(a+.15),7.5*sin(a+.15),.9),(11.5*cos(a+.35),11.5*sin(a+.35),-.3)];B.cone(P[0],P[1],1.5,1.0,GC[i%4],k=9,sm=True);B.cone(P[1],P[2],1.0,.35,GC[i%4],k=9,sm=True);B.ball(P[1],(1.02,)*3,GC[i%4],sub=2)
for i in range(30):a=q.uniform(0,2*pi);R_=q.uniform(6,12);B.ball((R_*cos(a),R_*sin(a),.1),(q.uniform(.6,1.6),q.uniform(.6,1.6),q.uniform(.3,.8)),q.choice(['8a6a44','a07c50','735636']),sub=2,sm=False)
STB=obj(B,"Пень стебля");STB.location=ST;put("stump",STB)
CHP=[]
for i,s in enumerate((1.,1.35,1.75)):B=MB();B.ball((ST[0]+3.6,ST[1]-4.35,4.3),(1.35*s,.95+.12*i,.52*s),'e6fbb8',sub=3,r=(0,0,.62));B.ball((ST[0]+3.8,ST[1]-4.62,4.3),(1.10*s,.95+.12*i,.24*s),'8fbf5a',sub=3,r=(0,0,.62));CHP.append(obj(B,f"Зарубка{i}"))
put("chop",CHP);PXC=pixels("chips",[(ST[0]+4+q.uniform(-1.4,1.4),ST[1]-6.2,4.4) for _ in range(9)],1.0,3,cols=('b8e88a','8fdc5e','5fb040','d8f5a8'))
B=MB();leaf(B,(0,8.5,TOPZ:=108.),(0,-1,-.02),15,6.0,'7ccf4e',None,fold=.02);o=obj(B,"Лист-площадка");o.location.z=-.7-3.0;put("ledge",o)
B=MB();B.box((0,0,2.6),(.5,.5,5.2),'6a4526',b=.05);B.box((0,-.3,5.2),(9.4,.3,3.9),'5a3a22',b=.12);B.box((0,-.5,5.2),(8.8,.10,3.4),'fff3da',b=.05);s_=empty("Табличка",(13.5,-62,0));o=obj(B,"Табличка");o.parent=s_;L=[o]
for t_,z,h in(("НЕ ЛАЗИТЬ",6.05,1.25),("ПО СТЕБЛЮ",4.5,1.25)):o=text(t_,(0,-.62,z),h,'c0262c',ex=.02);o.parent=s_;L.append(o)
put("sign",L)
# ================================================================ курица, яйцо, ботинок, чайник, тапок и прочее старьё
def hen(B,wh='fbf7ee',sh='e6dfd0'):
    B.ball((0,.05,.92),(.62,.86,.62),wh,sub=3);B.cone((0,-.42,1.05),(0,-.66,1.72),.42,.27,wh,k=14,sm=True);B.ball((0,-.70,1.80),(.33,.34,.33),wh,sub=3)
    for i,(y,z,s) in enumerate(((-.90,2.10,.12),(-.72,2.18,.15),(-.52,2.12,.12))):B.ball((0,y,z),(.07,s,s*1.15),'e8363c',sub=2)
    B.cone((0,-1.0,1.80),(0,-1.30,1.72),.12,.01,'ffa726',k=6);B.ball((0,-1.02,1.56),(.08,.07,.14),'e8363c',sub=2)
    for sx in(-1,1):
        B.ball((sx*.25,-.90,1.88),(.10,.07,.12),'ffffff',sub=2);B.ball((sx*.27,-.96,1.88),(.05,.04,.065),'15101a',sub=2);B.ball((sx*.58,.12,.98),(.14,.56,.40),sh,sub=3,r=(.25,0,0))
        for k in range(3):B.ball((sx*.64,.40+.12*k,.86-.10*k),(.09,.26,.12),wh,sub=2,r=(.5,0,0))
        B.cone((sx*.24,0,.45),(sx*.24,-.05,.05),.055,.05,'ffa726',k=5);[B.cone((sx*.24,-.05,.06),(sx*.24+k*.14,-.30,.03),.045,.02,'ffa726',k=4) for k in(-1,0,1)]
    for i in range(5):B.ball((0,.86+.02*i,1.22+.13*i),(.10+.02*i,.32,.16),[wh,sh][i%2],sub=2,r=(.9-.1*i,0,0))
B=MB();hen(B);HM=mesh(B,"Курица");HENO=inst(HM,(0,0,0),0,1.35,"Реквизит","Курица");put("hen",HENO)
B=MB();B.ball((0,0,.62),(.50,.50,.64),'ffc62e',sub=4);B.ball((-.16,-.40,.86),(.10,.06,.16),'fff6c8',sub=2,m=1);EGM=mesh(B,"Яйцо");gm=bpy.data.materials.new("Золото яйца");gm.use_nodes=True;b_=gm.node_tree.nodes["Principled BSDF"];b_.inputs["Base Color"].default_value=lin('ffc21e');b_.inputs["Metallic"].default_value=.35;b_.inputs["Roughness"].default_value=.22;b_.inputs["Emission Color"].default_value=lin('ffb400');b_.inputs["Emission Strength"].default_value=.38;EGM.materials[0]=gm
EGO=inst(EGM,(NEST[0]+.75,NEST[1]-1.05,1.05),0,1.1,"Реквизит","Яйцо");put("egg",EGO)
def shoe(B,c='e8463c',s='ffffff'):
    B.box((0,-.05,.10),(.72,1.42,.20),s,b=.07);B.ball((0,-.42,.32),(.36,.42,.26),c,sub=3);B.box((0,.18,.40),(.68,.88,.44),c,b=.14,seg=3);B.box((0,.42,.68),(.62,.42,.30),c,b=.08);B.box((0,-.52,.26),(.74,.40,.22),s,b=.08);[B.box((0,-.18+i*.17,.60+i*.05),(.40,.06,.05),s,r=(.3,0,.2*(-1)**i)) for i in range(3)]
B=MB();shoe(B);SHM=mesh(B,"Ботинок");SHOE=inst(SHM,(0,0,0),0,1.7,"Реквизит","Ботинок");put("shoe",SHOE)
def old(kind,B,p=(0,0,0),s=1.):
    x,y,z=p;v=len(B.v)
    if kind=="чайник":
        B.ball((0,0,1.0),(1.0,1.0,.86),'c94f3a',sub=4);B.cone((0,0,.12),(0,0,.30),.80,.92,'a83c2c',k=24);B.cone((0,0,1.70),(0,0,1.86),.50,.46,'a83c2c',k=20);B.ball((0,0,1.98),(.15,.15,.15),'f4e2b8',sub=2);B.cone((.80,0,.95),(1.55,0,1.65),.26,.13,'c94f3a',k=12,sm=True)
        for i in range(12):a,b=pi*.10+pi*.80*i/12,pi*.10+pi*.80*(i+1)/12;B.cone((-.98*cos(a),0,1.45+1.05*sin(a)),(-.98*cos(b),0,1.45+1.05*sin(b)),.085,.085,'5a3a2a',k=7)
        B.ball((-.30,-.86,1.25),(.24,.08,.30),'ff9a80',sub=2)
    if kind=="тапок":
        B.box((0,0,.14),(1.0,2.4,.26),'6a4a36',b=.12,seg=3);B.ball((0,0,.30),(.46,1.12,.10),'e8c9a0',sub=3);B.ball((0,-.55,.46),(.56,.72,.42),'8f5ac0',sub=4);[B.ball((sx*.18,-1.05,.62),(.09,.05,.10),'ffffff',sub=2) for sx in(-1,1)];[B.ball((sx*.18,-1.10,.62),(.045,.03,.05),'15101a',sub=1) for sx in(-1,1)];B.ball((0,-1.24,.48),(.08,.06,.06),'ff8aa0',sub=2);[B.cone((sx*.30,-.45,.82),(sx*.42,-.38,1.35),.14,.05,'8f5ac0',k=7) for sx in(-1,1)]
    if kind=="ключ":
        for i in range(18):a,b=2*pi*i/18,2*pi*(i+1)/18;B.cone((.55*cos(a),0,2.1+.55*sin(a)),(.55*cos(b),0,2.1+.55*sin(b)),.13,.13,'e0b040',k=7)
        B.cone((0,0,1.55),(0,0,.1),.13,.13,'e0b040',k=8);B.box((.28,0,.30),(.45,.16,.20),'e0b040');B.box((.24,0,.70),(.36,.16,.18),'e0b040')
    if kind=="будильник":
        B.cone((0,.28,1.1),(0,-.28,1.1),.92,.92,'2f8f8a',k=26);B.cone((0,-.27,1.1),(0,-.33,1.1),.76,.76,'fffaf0',k=26);B.box((.0,-.36,1.32),(.07,.03,.46),'23263a');B.box((.18,-.36,1.1),(.38,.03,.07),'23263a');[B.ball((sx*.55,0,1.98),(.30,.24,.24),'e0b040',sub=2) for sx in(-1,1)];[B.cone((sx*.5,0,.35),(sx*.72,0,.0),.09,.06,'23263a',k=6) for sx in(-1,1)]
    if kind=="колесо":
        for i in range(24):a,b=2*pi*i/24,2*pi*(i+1)/24;B.cone((1.15*cos(a),0,1.3+1.15*sin(a)),(1.15*cos(b),0,1.3+1.15*sin(b)),.13,.13,'2a2a33',k=7);B.cone((0,0,1.3),(1.1*cos(a),0,1.3+1.1*sin(a)),.022,.022,'c9d2da',k=4)
        B.ball((0,0,1.3),(.16,.16,.16),'c9d2da',sub=2)
    if kind=="лампа":B.cone((0,0,0),(0,0,.24),.62,.55,'4a4f5a',k=18);B.cone((0,0,.2),(0,0,1.4),.10,.08,'e0b040',k=8);B.cone((0,0,1.25),(0,0,2.25),.95,.50,'f08a4a',k=22);B.ball((0,0,1.35),(.26,.26,.26),'fff2b8',sub=2,m=1)
    if kind=="радио":B.box((0,0,.85),(2.1,.8,1.4),'b3472f',b=.16,seg=3);B.cone((-.48,-.40,.85),(-.48,-.46,.85),.46,.46,'3a2a24',k=20);B.box((.52,-.41,1.10),(.72,.06,.34),'fff3c8',b=.03);[B.ball((.34+i*.36,-.44,.60),(.12,.08,.12),'e0b040',sub=2) for i in range(2)];B.cone((.8,0,1.5),(1.25,0,2.5),.035,.02,'c9d2da',k=5)
    if kind=="зонт":B.cone((0,0,.2),(0,0,2.2),.06,.06,'5a3a2a',k=6);[B.add([(0,0,2.45),(1.15*cos(2*pi*i/8),1.15*sin(2*pi*i/8),1.75),(1.15*cos(2*pi*(i+1)/8),1.15*sin(2*pi*(i+1)/8),1.75)],[(0,1,2),(2,1,0)],['3f8fd8','fff4e0'][i%2]) for i in range(8)]
    if kind=="сапог":B.box((0,.1,1.2),(.80,.85,1.9),'4f9a4a',b=.16,seg=3);B.ball((0,-.42,.40),(.44,.72,.38),'4f9a4a',sub=3);B.box((0,-.25,.10),(.84,1.65,.18),'2a2a33',b=.05);B.box((0,.1,2.08),(.88,.93,.16),'3a7a36',b=.05)
    if kind=="кубок":B.cone((0,0,0),(0,0,.3),.55,.45,'5a3a2a',k=16);B.cone((0,0,.3),(0,0,.9),.12,.16,'ffcf4a',k=10);B.cone((0,0,.85),(0,0,1.9),.36,.72,'ffcf4a',k=20,sm=True);[B.ball((sx*.80,0,1.5),(.12,.10,.34),'ffcf4a',sub=2) for sx in(-1,1)]
    if kind=="мяч":B.ball((0,0,.95),(.92,.92,.92),'f08a3a',sub=4);B.ball((0,0,.95),(.935,.16,.935),'ffffff',sub=4)
    if kind=="кружка":B.cone((0,0,.1),(0,0,1.7),.72,.76,'3f8fd8',k=22,sm=True);B.cone((0,0,1.62),(0,0,1.71),.78,.78,'ffffff',k=22);[B.cone((.72+.42*sin(a),0,.95+.42*cos(a)),(.72+.42*sin(b),0,.95+.42*cos(b)),.09,.09,'3f8fd8',k=6) for a,b in((pi*i/8,pi*(i+1)/8) for i in range(8))]
    B.v[v:]=[(x+a*s,y+b*s,z+c*s) for a,b,c in B.v[v:]]
OM={}
for k in("чайник","тапок"):B=MB();old(k,B);OM[k]=mesh(B,k)
KET=inst(OM["чайник"],(WX-.4,WY-4.35,7.0),.2,1.0,"Реквизит","Чайник");put("kettle",KET);K2=inst(OM["чайник"],(FL[0]-2.0,FL[1]-.4,3.0),.3,1.0,"Реквизит","Чайник");SL2=inst(OM["тапок"],(FL[0]+2.2,FL[1]-.4,3.0),.5,.95,"Реквизит","Тапок");put("k2",K2);put("sl2",SL2)
def tag(B,x,y,z,s=1.):B.add([(x-.95*s,y,z-.42*s),(x+.95*s,y,z-.42*s),(x+.95*s,y,z+.42*s),(x-.62*s,y,z+.42*s),(x-.95*s,y,z+.18*s)],[(0,1,2,3,4),(4,3,2,1,0)],'fff3d2');B.cone((x-.68*s,y-.02,z+.22*s),(x-.68*s,y-.04,z+.22*s),.09*s,.09*s,'c0262c',k=9)
# ================================================================ дом с окном, банк, барахолка, курятник
B=MB();wl='f0a070';w,h=13,15.4;x0,y0=WX,WY;B.box((x0,y0+.9,h/2),(w,6.2,h),wl,b=.05);B.box((x0,y0,.9),(w+.3,8.3,1.8),'9a8f88',b=.05);B.box((x0,y0,h+.1),(w+.8,8.8,.5),'fff4e0',b=.05)
B.box((x0,y0-3.1,3.3),(w,1.8,6.6),wl);B.box((x0,y0-3.1,13.9),(w,1.8,3.4),wl);B.box((x0-5.6,y0-3.1,9.5),(1.8,1.8,6),wl);B.box((x0+4.6,y0-3.1,9.5),(3.8,1.8,6),wl);B.box((x0-1.0,y0-2.15,9.4),(7.6,.12,5.8),'ffdf9a')
for sx in(-1,1):B.box((x0+sx*3.6,y0,h+2.3),(9.0,9.4,.4),'a8483c',r=(0,sx*.60,0),b=.05)
for i in range(5):B.box((x0,y0-3.6,h+.7+i*.95),(w-1.0-2.5*i,.7,1.0),wl,b=.03)
for x in(-3.4,3.4):B.box((x0+x,y0-4.02,2.9),(2.6,.16,3.0),'fff4e0');B.box((x0+x,y0-4.10,2.9),(2.2,.10,2.6),'9fd0ea')
for sx in(-1,1):B.box((x0-1.0+sx*3.75,y0-4.12,9.4),(.5,.34,6.0),'fff4e0',b=.04);B.box((x0-1.0+sx*5.2,y0-4.12,9.4),(2.2,.22,5.8),'2f8f8a',b=.05);[B.box((x0-1.0+sx*5.2,y0-4.25,7.3+i*.7),(1.8,.06,.14),'23706c') for i in range(7)]
for z in(6.45,12.4):B.box((x0-1.0,y0-4.12,z),(8.0,.40,.5),'fff4e0',b=.04)
B.box((x0-1.0,y0-4.5,6.75),(8.6,1.5,.32),'fff4e0',b=.05);put("town",obj(B,"Дом с окном"))
B=MB();x0,y0=BK[0],BK[1];B.box((x0,y0+3,6.5),(22,8,13),'f4ead2',b=.06);B.box((x0,y0-2,.5),(24,4.4,1.0),'d8cbb4',b=.05);B.box((x0,y0-1.6,12.4),(24,4.6,1.8),'f4ead2',b=.08);B.add([(x0-12.4,y0-4.0,13.3),(x0+12.4,y0-4.0,13.3),(x0,y0-4.0,18.2),(x0-12.4,y0+6.8,13.3),(x0+12.4,y0+6.8,13.3),(x0,y0+6.8,18.2)],[(0,1,2),(5,4,3),(0,2,5,3),(1,4,5,2)],'e6d8ba')
for i in range(6):
    if i in(2,3):continue
    x=x0-10+i*4;B.cone((x,y0-3,1),(x,y0-3,11.6),.92,.80,'ffffff',k=16,sm=True);B.box((x,y0-3,1.3),(2.3,2.3,.6),'e6d8ba',b=.05);B.box((x,y0-3,11.4),(2.3,2.3,.6),'e6d8ba',b=.05)
B.box((x0,y0-1.05,5.2),(6.6,.3,8.4),'2a2f45',b=.05);GLD=['ffd23c','ffc21e','ffe27a','f0ae1a'];qq=random.Random(12)
def gold(B,c,R_,H,N,qq):
    B.ball((c[0],c[1],c[2]-.2),(R_*.92,R_*.70,H*.86),'f0ae1a',sub=3)
    for i in range(N):
        a=qq.uniform(0,2*pi);u=qq.random()**.5;x,y=c[0]+R_*u*cos(a),c[1]+R_*.78*u*sin(a);z=c[2]+H*max(0,1-u*u)**.6*.98
        if i%4==0:B.box((x,y,z+.2),(1.5,.72,.46),qq.choice(GLD),r=(qq.uniform(-.4,.4),qq.uniform(-.4,.4),qq.uniform(0,3)),b=.05)
        else:n_=Vector((qq.uniform(-.5,.5),qq.uniform(-.7,.2),1)).normalized();p=Vector((x,y,z));B.cone(tuple(p),tuple(p+n_*.14),.44,.44,qq.choice(GLD),k=12)
gold(B,(x0,y0-6.5,0),7.2,5.6,240,qq);put("town",obj(B,"Банк"),text("БАНК",(x0,y0-4.12,14.9),2.1,'c0262c',ex=.05))
B=MB();x0,y0=FL[0],FL[1];B.box((x0,y0,2.72),(11.4,4.2,.36),'b98a5a',b=.05);[B.box((x0+sx*5.2,y0+sy*1.7,1.35),(.42,.42,2.7),'8a5a34') for sx in(-1,1) for sy in(-1,1)]
for i in range(6):B.add([(x0-5.7+i*1.9,y0-2.14,2.6),(x0-3.8+i*1.9,y0-2.14,2.6),(x0-4.75+i*1.9,y0-2.14,1.5)],[(0,2,1)],['e8463c','fff4e0'][i%2])
for sx in(-1,1):B.box((x0+sx*6.2,y0+2.4,4.6),(.40,.40,9.2),'8a5a34')
B.box((x0,y0+2.2,8.7),(13.4,.3,2.3),'2f5fa8',b=.10);[old(k,B,(x0+x,y0+y,2.9),s) for k,x,y,s in(("радио",-4.3,.5,.8),("сапог",.3,.4,.8),("лампа",4.4,.3,.9),("колесо",-.4,1.2,1.0),("кружка",3.4,-1.1,.6))];put("town",obj(B,"Барахолка"),text("БАРАХОЛКА",(x0,y0+2.0,8.7),1.5,'ffffff',ex=.03))
B=MB();x0,y0=HH[0],HH[1];rd='c8362e'
for x,y,dx,dy in((0,3.6,10,.4),(-4.8,0,.4,7.4),(4.8,0,.4,7.4)):B.box((x0+x,y0+y,4.0),(dx,dy,7.4),rd);[B.box((x0+x+(k-4)*1.1*(dx>1),y0+y+(k-4)*.82*(dy>1),4.0),(.10 if dx>1 else .46,.10 if dy>1 else .46,7.42),'a82a24') for k in range(9)]
B.box((x0,y0,.35),(10.4,7.8,.7),'8a5a34',b=.05);B.box((x0,y0-3.6,1.15),(10,.4,1.7),rd);[B.box((x0+sx*4.6,y0-3.7,4.0),(.7,.5,7.4),'fff4e0',b=.05) for sx in(-1,1)];B.box((x0,y0-3.72,7.4),(10.2,.5,1.5),'fff4e0',b=.05);qq=random.Random(5)
for i in range(110):x,y=qq.uniform(-4.4,4.4),qq.uniform(-3.2,3.2);B.box((x0+x,y0+y,.8+qq.uniform(0,.5)),(1.5,.10,.08),qq.choice(['f2d47a','e6c260','ffe59a']),r=(qq.uniform(-.4,.4),qq.uniform(-.3,.3),qq.uniform(0,3)))
put("town",obj(B,"Курятник"),text("ШКОЛЬНЫЙ КУРЯТНИК",(x0,y0-4.02,7.4),.80,'c0262c',ex=.02));B=MB()
for sx in(-1,1):B.box((sx*2.9,0,1.55),(6.9,9.0,.40),'3a6ab0',r=(0,sx*.50,0),b=.05);[B.box((sx*2.9+.0,-4.2+i*1.4,1.80),(6.7,.12,.10),'2f5590',r=(0,sx*.50,0)) for i in range(7)]
for sy in(-1,1):B.add([(-4.9,sy*3.7,-.1),(4.9,sy*3.7,-.1),(0,sy*3.7,2.7)],[(0,1,2),(2,1,0)],'fff4e0')
CRF=obj(B,"Крыша курятника");CRF.location=(x0,y0,7.9);put("coop",CRF)
B=MB();B.box((x0-1.2,y0+.2,1.25),(3.2,2.6,.9),'b98a5a',b=.08);[B.box((x0-1.2+qq.uniform(-1.3,1.3),y0+.2+qq.uniform(-1,1),1.75),(1.2,.09,.08),qq.choice(['f2d47a','ffe59a']),r=(0,qq.uniform(-.3,.3),qq.uniform(0,3))) for _ in range(34)];B.box((x0+8.2,y0-3.3,3.2),(.3,.3,5.0),'8a5a34');B.box((x0+8.2,y0-3.5,5.4),(5.4,.25,3.0),'5a3a22',b=.08);B.box((x0+8.2,y0-3.66,5.4),(5.0,.08,2.6),'2a4a3c',b=.04);put("days",obj(B,"Доска дней"),text("ДНЕЙ БЕЗ ЯЙЦА",(x0+8.2,y0-3.74,6.2),.50,'fff3da',ex=.01),text("1826",(x0+8.2,y0-3.74,5.0),1.25,'ffcf4a',ex=.01))
B=MB();B.box((1.7,-77.5,3.6),(.3,.3,7.2),'6a4526');B.box((1.7,-77.7,7.9),(4.6,.25,2.0),'fff3da',b=.08);put("mud",obj(B,"Табличка день 2"),text("ДЕНЬ 2",(1.7,-77.88,7.9),1.05,'2f5fa8',ex=.02))
rh=[inst(hv[k],(-34.4+dx*11.4,-48.6+dx*7.0,0),-1.02,1.02,n="Дом под ногами") for k,dx in((0,0),)];put("roofs",rh)
# ================================================================ памятник: герой в золоте
tmp=M.human("Памятник",coll("Город"),G.E["DIM"]["human"],M.SPEC["hero"]);arm_,ob_=tmp;A.bake(arm_,[1],[EX["statue"]],jaw=[0.]);kb=ob_[1].data.shape_keys
for k,v in(("smile",.8),("up",.5)):
    if k in kb.key_blocks:kb.key_blocks[k].value=v
for o in [arm_]:
    if o.animation_data and o.animation_data.action and o.animation_data.action_slot is None:o.animation_data.action_slot=o.animation_data.action.slots[0]
G.s.frame_set(1);dg=bpy.context.evaluated_depsgraph_get();gst=bpy.data.materials.new("Золото памятника");gst.use_nodes=True;nt=gst.node_tree;b_=nt.nodes["Principled BSDF"];v_=nt.nodes.new("ShaderNodeVertexColor");v_.layer_name="Col";nt.links.new(v_.outputs[0],b_.inputs["Base Color"]);b_.inputs["Metallic"].default_value=.30;b_.inputs["Roughness"].default_value=.34;STO=[]
def lum2gold(me):
    ca=me.color_attributes["Col"];n=len(ca.data);a=np.zeros(n*4,np.float32);ca.data.foreach_get("color",a);a=a.reshape(-1,4);l=(a[:,:3]@np.array([.3,.59,.11]))**.45;l=.42+.62*l;c=np.array(lin('f2b23a')[:3]);a[:,:3]=np.clip(l[:,None]**1.7*c*1.55,0,1);ca.data.foreach_set("color",a.ravel())
for o in ob_:
    me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));lum2gold(me);me.materials.clear();me.materials.append(gst);me.materials.append(gst);s_=bpy.data.objects.new("Памятник золото",me);coll("Город").objects.link(s_);s_.location=(STAT[0],STAT[1],PED);STO.append(s_)
for o in ob_+[arm_]:bpy.data.objects.remove(o)
B=MB();hen(B,'f2c04a','d89a2e');me=mesh(B,"Золотая курица");lum2gold(me);me.materials.clear();me.materials.append(gst);me.materials.append(gst);STO.append(inst(me,(STAT[0]+1.35,STAT[1]-.75,PED+2.55),-.35,1.0,"Город","Курица памятника"))
B=MB();ax=(STAT[0]-1.45,STAT[1]-.55,PED+5.75);B.cone((ax[0]+.2,ax[1],ax[2]-1.6),(ax[0]-.5,ax[1],ax[2]+3.2),.13,.12,'d89a2e',k=8);B.add([(ax[0]-.40,ax[1]-.10,ax[2]+3.0),(ax[0]-1.75,ax[1]-.05,ax[2]+3.3),(ax[0]-1.95,ax[1]-.05,ax[2]+1.7),(ax[0]-.25,ax[1]-.10,ax[2]+2.1),(ax[0]-.40,ax[1]+.16,ax[2]+3.0),(ax[0]-1.75,ax[1]+.05,ax[2]+3.3),(ax[0]-1.95,ax[1]+.05,ax[2]+1.7),(ax[0]-.25,ax[1]+.16,ax[2]+2.1)],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3)],'f6d98a');STO.append(paint(obj(B,"Топор памятника"),gst))
B=MB();x0,y0=STAT[0],STAT[1];B.box((x0,y0,.4),(8.4,8.4,.8),'cfc7b8',b=.08);B.box((x0,y0,PED/2+.2),(6.0,6.0,PED-.4),'e6dfd0',b=.08);B.box((x0,y0,PED-.15),(6.8,6.8,.3),'cfc7b8',b=.06);B.box((x0,y0-3.05,1.95),(4.6,.12,1.5),'c9a044',b=.05);put("town",STO,obj(B,"Постамент"),text("СПАСИТЕЛЬ",(x0,y0-3.16,2.25),.66,'4a3210',ex=.01),text("ГОРОДА",(x0,y0-3.16,1.62),.58,'4a3210',ex=.01))
# ================================================================ бумажный театр
def fl(B,P,y,c):B.add([(x,y,z) for x,z in P],[tuple(range(len(P)))],c);B.add([(x,y+.18,z) for x,z in P],[tuple(range(len(P)))[::-1]],c)
rc=lambda x0,x1,z0,z1:[(x0,z0),(x1,z0),(x1,z1),(x0,z1)]
B=MB();fl(B,rc(PX-24,PX+36,-2,30),3,'a9dcf2')
for i in range(16):a,b=2*pi*i/16,2*pi*i/16+pi/16;fl(B,[(PX-9,12),(PX-9+34*cos(a),12+34*sin(a)),(PX-9+34*cos(b),12+34*sin(b))],2.9,'ffe48a')
fl(B,[(PX-9+6.4*cos(2*pi*i/30),12+6.4*sin(2*pi*i/30)) for i in range(30)],2.8,'ffd23c')
for x,k in((-20,5),(6,7),(20,6),(31,5)):fl(B,[(PX+x+k*1.9*cos(pi*i/16),-1+k*sin(pi*i/16)) for i in range(17)],2.2,'8fcf6a')
for x,h,c in((13,8,'f0a070'),(18.4,10,'f2c46b'),(24,7.4,'8fb8c9'),(29.4,9.4,'d9736a')):fl(B,rc(PX+x-2.4,PX+x+2.4,1,h),1.9,c);fl(B,[(PX+x-3,h),(PX+x+3,h),(PX+x,h+3)],1.85,'8a4238');[fl(B,rc(PX+x+k-.5,PX+x+k+.5,h-3.4,h-2),1.8,'fff4e0') for k in(-1.1,1.1)]
fl(B,rc(PX-24,PX+36,-4,1.4),1.5,'6fbf52');B.box((PX+6,-1.6,-9.0),(66,.9,17.8),'8a5228',b=.10);[B.box((PX+6,-1.6,24.4),(66,.9,3.0),'8a5228',b=.10)]
for i in range(34):B.ball((PX-25+i*1.9,-2.1,22.7),(1.02,.35,1.0),'c8303a',sub=2)
put("paper",obj(B,"Бумажный фон"));PST=empty("Бумажный стебель",(PX+1.2,.9,1.6));B=MB();P=[(-1.1+.35*sin(z*.8),z) for z in np.linspace(0,34,30)]+[(1.1+.35*sin(z*.8),z) for z in np.linspace(34,0,30)];fl(B,P,0,'4f9a34');[fl(B,[(s*(1+4.4*u*cos(.5)),4+i*4.4+3.2*u+1.5*sin(pi*u)) for u in np.linspace(0,1,8)]+[(s*(1+4.4*u*cos(.5)),4+i*4.4+3.2*u-1.1*sin(pi*u)) for u in np.linspace(1,0,8)],-.05,'7ccf4e') for i,s in enumerate((1,-1,1,-1,1,-1))];o=obj(B,"Бумажный стебель");o.parent=PST;put("paper",o)
B=MB();x0=PX-6.6;fl(B,rc(x0-1.5,x0-.25,1,4.2),.2,'3a4a86');fl(B,rc(x0+.25,x0+1.5,1,4.2),.2,'3a4a86');fl(B,rc(x0-1.7,x0-.2,.6,1.3),.1,'4a2f22');fl(B,rc(x0+.2,x0+1.7,.6,1.3),.1,'4a2f22');fl(B,rc(x0-1.9,x0+1.9,4.0,7.8),.15,'e8a83a');fl(B,rc(x0-1.5,x0+1.5,7.8,10.6),.1,'f2bf96');fl(B,[(x0-1.8,9.7),(x0-1.2,9.4),(x0-.6,10.0),(x0+.1,9.5),(x0+.8,10.0),(x0+1.3,9.4),(x0+1.8,9.8),(x0+1.8,10.7),(x0-1.8,10.7)],.02,'5a3320');fl(B,[(x0-2.0,10.3),(x0+2.0,10.3),(x0+1.8,11.5),(x0+.8,12.0),(x0-.8,12.0),(x0-1.8,11.5)],0,'2f5fd0');fl(B,rc(x0-2.7,x0+1.2,10.0,10.45),-.04,'2550b8');fl(B,[(x0,10.75),(x0+.33,11.15),(x0,11.55),(x0-.33,11.15)],-.03,'ffd23c')
for sx in(-1,1):fl(B,[(x0+sx*.62+.34*cos(a),9.0+.44*sin(a)) for a in np.linspace(0,2*pi,14)],.0,'ffffff');fl(B,[(x0+sx*.60+.17*cos(a),8.98+.24*sin(a)) for a in np.linspace(0,2*pi,10)],-.04,'15101a')
fl(B,[(x0+.7*cos(a),8.32+.34*sin(a)) for a in np.linspace(pi,2*pi,10)],0,'5a1c24');fl(B,rc(x0-3.0,x0-1.9,4.3,7.4),.12,'e8a83a');fl(B,rc(x0-3.0,x0-1.9,3.6,4.4),.1,'f2bf96');put("paper",obj(B,"Бумажный мальчик"));PAX=empty("Бумажная рука",(x0+1.7,-.1,7.2));B=MB();fl(B,rc(-.2,3.0,-.55,.55),0,'e8a83a');fl(B,rc(2.8,3.7,-.5,.5),-.03,'f2bf96');fl(B,rc(3.0,3.45,-1.2,6.2),-.05,'8a5a34');fl(B,[(3.3,6.0),(5.4,6.8),(5.8,5.3),(5.4,3.9),(3.3,4.6)],-.08,'c9d2da');fl(B,[(5.0,6.65),(5.4,6.8),(5.8,5.3),(5.4,3.9),(5.0,4.02),(5.35,5.3)],-.12,'ffffff');o=obj(B,"Бумажный топор");o.parent=PAX;put("paper",o);PCR=[]
for i in range(9):
    B=MB();c=['e8463c','3f8fd8','ffd23c','4fb56a','c86ad8','f08a4a'][i%6];fl(B,rc(-.9,.9,0,2.6),0,c);fl(B,rc(-.75,.75,2.6,4.1),-.03,['f2bf96','b9764a','e8b08a'][i%3]);fl(B,rc(-.85,.85,3.8,4.5),-.05,['5a3320','15101a','d8a850'][i%3]);[fl(B,[(s*.8,2.2),(s*1.2,2.6),(s*1.9,4.7),(s*1.4,4.9)],-.02,c) for s in(-1,1)];[fl(B,rc(s*.35-.12,s*.35+.12,3.2,3.55),-.06,'15101a') for s in(-1,1)];fl(B,rc(-.3,.3,2.8,3.05),-.06,'5a1c24');o=obj(B,"Бумажный народ");o.location=(PX+4+i*2.7,-.6-.15*(i%2),1.0);PCR.append(o)
put("paperc",PCR)
# ================================================================ спальня мэра
B=room(RX,0,wall='7f9fd0',side='6f8fc4',floor=('b0713e','a3663a','bb7d48'),dot='d8e4ff',rug=None,gable=False,h=9.5);o=obj(B,"Комната","Комната");v_=o.data
B=MB();QT=bed(B,RX,1.2,True);qq=random.Random(6);gold(B,(RX+.2,-1.5,0),4.4,1.25,130,qq)
for i in range(46):x,y=RX+qq.uniform(-7,7),qq.uniform(-7,-1.6);B.cone((x,y,.02),(x,y,.12),.40,.40,qq.choice(GLD),k=12)
B.box((RX-6.6,5.4,1.4),(2.2,2.2,2.8),'8a5228',b=.06);old("лампа",B,(RX-6.6,5.4,2.8),1.0);B.box((RX+5.6,7.8,6.2),(3.6,.2,3.0),'c9a044',b=.08);B.box((RX+5.6,7.66,6.2),(3.0,.1,2.4),'9fc8e0')
put("bed",obj(B,"Спальня мэра","Комната"),QT)
for ob in(o,):
    me=ob.data;bm=bpy.data.meshes;import bmesh as BM_;b2=BM_.new();b2.from_mesh(me);BM_.ops.delete(b2,geom=[f for f in b2.faces if f.calc_center_median().z>9.6],context='FACES');b2.to_mesh(me);b2.free();put("bed",ob)
# ================================================================ внутри мешка
B=MB();N=36;v=[];f=[];cc=[];Z=[0,1,3,6,9,12,15]
for z in Z:
    R_=8.2*(1-.04*(z-5)**2/10)+.5*sin(z)
    for i in range(N):a=2*pi*i/N;rr_=R_*(1+.045*sin(a*7+z*.5));v.append((SX+rr_*cos(a),1.5+rr_*sin(a),z))
for j in range(len(Z)-1):
    for i in range(N):
        if sin(2*pi*(i+.5)/N)<-.35:continue
        f.append((j*N+(i+1)%N,j*N+i,(j+1)*N+i,(j+1)*N+(i+1)%N));cc.append(['cdb585','c2a977','d8c296'][(i//2+j)%3])
B.add(v,f,cc);B.cone((SX,1.5,-.3),(SX,1.5,.0),8.6,8.4,'b89e6c',k=36);qq=random.Random(9)
for i in range(18):a=qq.uniform(0,2*pi);R_=qq.uniform(2.6,7);B.ball((SX+R_*cos(a),1.5+R_*sin(a),.1),(qq.uniform(1,2.2),qq.uniform(1,2),qq.uniform(.4,.9)),qq.choice(['c2a977','cdb585']),sub=2)
[old(k,B,(SX+x,y,z),s) for k,x,y,z,s in(("чайник",-4.6,2.0,.4,1.25),("тапок",4.4,1.0,.4,1.1),("будильник",-3.6,-2.0,.3,.9),("сапог",5.4,3.6,.4,1.0),("колесо",-1.0,6.0,.5,1.5),("радио",2.6,5.4,.5,1.0))];put("sack",obj(B,"Внутри мешка","Комната"),light("SPOT","Свет в мешок",(SX+1,1,17),5200,(1,.95,.82),sh=True,size=.8,spot=1.0,blend=.6,at=(SX,0,1)),light("POINT","Мягкий",(SX+2,-11,7),1300,(1,.90,.74),size=2))
# ================================================================ дом на облаках
B=MB();x0,y0=CX+22,26;W_,H_,Dp=74,40,40;wl='f2dfb4'
B.box((x0,y0,H_/2),(W_,Dp,H_),wl,b=.8);[B.box((x0,y0-Dp/2-.6,3+i*6.2),(W_+1.4,2.0,1.0),'e0c890',b=.3) for i in range(7)];[B.box((x0+sx*(W_/2-.5),y0-Dp/2-.5,H_/2),(4,4,H_),'b98a5a',b=.6) for sx in(-1,1)]
for sx in(-1,1):B.box((x0+sx*23,y0,H_+13),(58,Dp+12,4.5),'c9643a',r=(0,sx*.56,0),b=1.0);[B.box((x0+sx*(5+k*7.6),y0-Dp/2-6.2,H_+27.3-k*4.75),(7.4,2,2.6),['b3502c','d87848'][k%2],r=(0,sx*.56,0),b=.4) for k in range(6)]
for i in range(8):B.box((x0,y0-Dp/2+1,H_+1.8+i*3.1),(W_-4-8.2*i,4,3.2),wl,b=.3)
B.box((x0+18,y0+4,H_+25),(9,9,30),'c8765a',b=.6);B.box((x0+18,y0+4,H_+40),(11,11,3),'f4ead2',b=.5);P=[(9*cos(a),18+9*sin(a)) for a in np.linspace(0,pi,18)]
for k,c,y in((1.18,'8a5228',.0),(1.0,'c8362e',-.5)):B.add([(x0-9*k,y0-Dp/2-1.6+y,0),(x0+9*k,y0-Dp/2-1.6+y,0)]+[(x0+a*k,y0-Dp/2-1.6+y,18+(b-18)*k) for a,b in P],[tuple(range(20))],c)
[B.box((x0+x,y0-Dp/2-2.4,13),(.5,.4,25),'8f2620') for x in(-4.5,0,4.5)];B.ball((x0+6,y0-Dp/2-3,13),(1.1,1.1,1.1),'ffd24a',sub=3)
for sx in(-1,1):
    c=(x0+sx*24,y0-Dp/2-1.2,22)
    for R_,cl,dy in((7.6,'8a5228',0),(6.2,'ffe59a',-.5)):B.cone((c[0],c[1]+dy,c[2]),(c[0],c[1]+dy-.5,c[2]),R_,R_,cl,k=32,m=1 if cl=='ffe59a' else 0)
    B.box((c[0],c[1]-1.3,c[2]),(.8,.5,12.6),'8a5228');B.box((c[0],c[1]-1.3,c[2]),(12.6,.5,.8),'8a5228')
put("cloud",obj(B,"Дом великана"));B=MB();[strand(B,-60,34,ph,3.4,4.4,3.2) for ph in(0,pi)];[leaf(B,(4*cos(i*2.2),4*sin(i*2.2),6+i*6),(cos(i*2.2),sin(i*2.2),.5),15,5,['7ccf4e','68bc42'][i%2],None,fold=.2) for i in range(5)];o=obj(B,"Стебель над облаками");o.location=(CX-46,30,0);put("cloud",o);qq=random.Random(14)
CLT=[tintcloud('пол1','c3d8f2','8fb4e6',.10),tintcloud('пол2','d6e5f7','a8c6ee',.10)]
for i in range(150):
    x,y=CX+qq.uniform(-130,140),qq.uniform(-116,170);k=qq.uniform(4.2,7.6)*(1+max(0,y)/200)
    if abs(x-CX-6)<34 and y<16:k*=.72
    o=inst(CLT[i%2],(x,y,-k*1.25-qq.uniform(0,2)),qq.uniform(-.5,.5),(k*1.25,k*1.1,k*.85),"Небо","Облако");o.visible_shadow=False;put("cloud",o)
B=MB();B.box((CX,60,-16),(620,520,1),'b9d0ee');put("cloud",obj(B,"Дно облаков"));put("cloud",[inst(G.cloudmesh,(CX+qq.uniform(-220,220),qq.uniform(200,300),qq.uniform(60,170)),0,qq.uniform(8,13),"Небо","Облако") for _ in range(16)])
# ================================================================ стол великана
B=MB();[B.box((GX-44+i*8.2,4,-1.6),(8.0,44,3.2),['b9824e','c08a55','ad7644'][i%3],b=.25) for i in range(12)];B.box((GX,-17.4,-2.6),(100,2,4.4),'96643a',b=.4)
for i in range(16):B.box((GX-92+i*12,96,30),(11.8,3,150),['a8743f','b27d47','9c6a38'][i%3],b=.3)
B.box((GX,94,-30),(200,6,8),'7a4f2a');B.box((GX+46,93,44),(40,3,46),'7a4f2a',b=.6);B.box((GX+46,91.6,44),(34,1,40),'9fd4f2');B.box((GX+46,90.8,44),(1.6,1,40),'7a4f2a');B.box((GX+46,90.8,44),(34,1,1.6),'7a4f2a');B.ball((GX+52,91,34),(10,1,6),'ffffff',sub=3);B.ball((GX+40,91,52),(8,1,4),'ffffff',sub=3)
B.box((GX-60,88,30),(46,16,3),'8a5a30',b=.4)
for i,(x,c,h) in enumerate(((-76,'e8a04a',16),(-64,'4f9a8a',20),(-52,'c8506a',14),(-44,'e6d8ba',18))):B.cone((GX+x,86,32),(GX+x,86,32+h),5,4.4,c,k=20,sm=True);B.cone((GX+x,86,32+h),(GX+x,86,34+h),4.7,4.7,'fff4e0',k=20)
B.cone((GX+29,14,0),(GX+29,14,17),7.4,7.9,'e8e0cc',k=30,sm=True);B.cone((GX+29,14,16.4),(GX+29,14,17.2),8.2,8.2,'3f8fd8',k=30);[B.cone((GX+36.4+4.2*sin(pi*i/10),14,8.6+4.2*cos(pi*i/10)),(GX+36.4+4.2*sin(pi*(i+1)/10),14,8.6+4.2*cos(pi*(i+1)/10)),1.0,1.0,'e8e0cc',k=10) for i in range(10)]
put("gh",obj(B,"Стол великана","Комната"));B=MB();cx,cy=CAB[0],CAB[1];B.box((cx,cy+1.6,8.3),(24,.5,16.6),'7a4f2a')
for i in range(5):B.box((cx-11.6+i*5.8,cy,8.3),(.5,3.4,16.6),'96643a',b=.05)
for i in range(4):B.box((cx,cy,.3+i*5.35),(23.8,3.4,.5),'a8743f',b=.05)
B.box((cx,cy-.2,17.4),(25,4.2,1.1),'7a4f2a',b=.15);IT=["чайник","будильник","ключ","лампа","тапок","радио","колесо","кубок","сапог","зонт","мяч","кружка"];TG=[];TB=MB();n_=0
for rw in range(3):
    for cl in range(4):
        x,z=cx-8.7+cl*5.8,11.2-rw*5.35;k=IT[(rw*4+cl)%12];old(k,B,(x,cy-.2,z+.05),1.32 if k in("чайник","тапок","радио") else 1.45);tag(TB,x+1.05,cy-1.86,z+.75,1.05);TG.append(text("ВЕРНУТЬ",(x+1.15,cy-1.91,z+.75),.40,'c0262c',"Комната",ex=.006))
o=obj(B,"Шкаф со старьём","Комната");TO=obj(TB,"Бирки","Комната");put("gh",o,TO,TG)
SPK=[]
for i in range(5):
    B=MB();P=[(0,1),(.16,.16),(1,0),(.16,-.16),(0,-1),(-.16,-.16),(-1,0),(-.16,.16)];B.add([(x*.8,0,z*.8) for x,z in P],[tuple(range(8))[::-1]],'ffffff',m=1);o=obj(B,"Блеск","Реквизит");o.visible_shadow=False;o["p"]=[cx-8.7+(-.9,.7,-.2,1.3,-1.4)[i],cy-1.9,11.4+(2.0,1.4,.6,2.4,1.0)[i]];SPK.append(o)
put("shine",SPK)
B=MB();x0,y0=NEST[0],NEST[1];B.box((x0,y0,.35),(6.4,5.2,.6),'8a5a34',b=.05)
for sy in(-1,1):B.box((x0,y0+sy*2.5,1.0),(6.4,.4,1.5),'c8362e',b=.05)
for sx in(-1,1):B.box((x0+sx*3.1,y0,1.0),(.4,5.0,1.5),'c8362e',b=.05)
qq=random.Random(8);[B.box((x0+qq.uniform(-2.5,2.5),y0+qq.uniform(-2,2),.95+qq.uniform(0,.35)),(1.5,.10,.08),qq.choice(['f2d47a','e6c260','ffe59a']),r=(qq.uniform(-.4,.4),qq.uniform(-.3,.3),qq.uniform(0,3))) for _ in range(120)];B.box((x0-.9,y0-2.76,.98),(3.3,.10,1.05),'fff3da',b=.03);put("gh",obj(B,"Гнездо","Комната"),text("КУРИЦА",(x0-.9,y0-2.84,.98),.62,'c0262c',"Комната",ex=.008))
# ================================================================ рисунок: монстр и мальчик с курицей
def seg(B,a,b,w,c,y):
    a,b=Vector((a[0],0,a[1])),Vector((b[0],0,b[1]));d=(b-a).normalized();n_=Vector((-d.z,0,d.x))*w;B.add([(p.x,y,p.z) for p in(a-n_-d*w*.5,b-n_+d*w*.5,b+n_+d*w*.5,a+n_-d*w*.5)],[(0,1,2,3)],c)
def pl(B,P,w,c,y,close=False):[seg(B,a,b,w,c,y) for a,b in zip(P,P[1:]+([P[0]] if close else []))]
disc=lambda x,z,rx,rz,n=20:[(x+rx*cos(2*pi*i/n),z+rz*sin(2*pi*i/n)) for i in range(n)]
def drawing(n,ph):
    e=empty(n,(0,0,0),"Реквизит");B=MB();B.box((0,.25,0),(14.2,.4,16.4),'8a5228',b=.12);B.box((0,.02,0),(12.8,.1,15.0),'fff8e6');f=lambda P,y,c:B.add([(x,y,z) for x,z in P],[tuple(range(len(P)))],c);s=1 if ph else -1
    f(rc(-6.4,6.4,-7.5,-5.4),-.05,'b8e08a');[seg(B,(-6+i*.8,-5.5),(-5.7+i*.8,-4.9),.05,'6aa84a',-.06) for i in range(16)];f(disc(4.9,6.0,1.0,1.0),-.05,'ffd84a');[seg(B,(4.9+1.3*cos(a),6+1.3*sin(a)),(4.9+1.9*cos(a),6+1.9*sin(a)),.07,'ffd84a',-.06) for a in np.linspace(0,2*pi,10,endpoint=False)]
    pu='8a5ad0';x=-2.6;f(disc(x,-.6,2.3,2.9),-.06,pu);f(disc(x,-1.1,1.3,1.7),-.07,'f1e2c6');f(disc(x,3.4,1.8,1.6),-.07,pu)
    for sx in(-1,1):f(disc(x+sx*.72,3.7,.52,.62),-.08,'ffffff');f(disc(x+sx*.66,3.65,.24,.30),-.09,'15101a');pl(B,[(x+sx*.9,-3.0),(x+sx*(1.2+.3*s*sx),-5.3)],.42,pu,-.055);f(disc(x+sx*(1.35+.3*s*sx),-5.4,.75,.35),-.06,pu)
    pl(B,[(x-.9,2.65),(x-.4,2.35),(x+.4,2.35),(x+.9,2.65)],.09,'5a1c24',-.09);pl(B,[(x-2.0,1.0),(x-3.0,2.4+s*.9),(x-3.3,4.0+s*1.2)],.36,pu,-.055);pl(B,[(x+2.0,1.0),(x+2.9,2.2-s*.6),(x+3.1,3.7-s*.9)],.36,pu,-.055);pl(B,[(x,4.9),(x+.1,5.9)],.09,'4f9a34',-.08);f(disc(x+.6,6.1,.60,.26),-.08,'7ccf4e');f(disc(x-.5,6.2,.60,.26),-.08,'62b83e')
    x=3.1;pl(B,[(x-.4,-3.0),(x-.6-.35*s,-5.3)],.26,'3a4a86',-.055);pl(B,[(x+.4,-3.0),(x+.6-.35*s,-5.3)],.26,'3a4a86',-.055);f(rc(x-1.05,x+1.05,-3.1,-.6),-.06,'e8a83a');f(rc(x-1.15,x+1.15,-.6,1.55),-.07,'f2bf96');f([(x-1.35,.85),(x-.8,.65),(x-.3,1.05),(x+.3,.7),(x+.9,1.05),(x+1.35,.8),(x+1.35,1.5),(x-1.35,1.5)],-.08,'5a3320');f([(x-1.5,1.3),(x+1.5,1.3),(x+1.35,2.2),(x+.6,2.55),(x-.6,2.55),(x-1.35,2.2)],-.085,'2f5fd0');f([(x-1.95,1.12),(x+1.0,1.12),(x+1.0,1.42),(x-1.95,1.42)],-.088,'2550b8');f([(x,1.65),(x+.24,1.95),(x,2.25),(x-.24,1.95)],-.09,'ffd23c')
    for sx in(-1,1):f(disc(x+sx*.46,.25,.27,.34),-.085,'ffffff');f(disc(x+sx*.44,.24,.13,.18),-.09,'15101a')
    f([(x+.52*cos(a),-.18+.26*sin(a)) for a in np.linspace(pi,2*pi,9)],-.09,'5a1c24');pl(B,[(x-1.0,-1.0),(x-1.6,.2+s*.6),(x-1.7,1.5+s*.8)],.22,'e8a83a',-.075);pl(B,[(x+1.0,-1.1),(x+1.55,-1.9),(x+1.1,-2.3)],.22,'e8a83a',-.095)
    hx,hz=x+1.75,-1.35;f(disc(hx,hz,.85,.62),-.085,'ffffff');pl(B,disc(hx,hz,.85,.62),.05,'8a8a96',-.088,True);f(disc(hx+.72,hz+.72,.36,.36),-.09,'ffffff');pl(B,disc(hx+.72,hz+.72,.36,.36),.045,'8a8a96',-.092,True);f([(hx+1.0,hz+.8),(hx+1.4,hz+.68),(hx+1.0,hz+.58)],-.094,'ffa726');f(disc(hx+.70,hz+1.14,.20,.15),-.094,'e8363c');f(disc(hx+.80,hz+.78,.06,.07),-.096,'15101a')
    for nx,nz in((.2,5.9),(1.7,4.9),(-5.6,5.4)):f(disc(nx,nz,.26,.20),-.06,'3f8fd8');seg(B,(nx+.22,nz),(nx+.22,nz+1.1),.05,'3f8fd8',-.06);seg(B,(nx+.22,nz+1.1),(nx+.62,nz+.8),.07,'3f8fd8',-.06)
    o=obj(B,n,"Реквизит");o.parent=e;return e,[o]
DA,DAo=drawing("Рисунок А",0);DB_,DBo=drawing("Рисунок Б",1);DA.location=DB_.location=DRW;put("drA",DAo);put("drB",DBo)
B=MB();B.box((DRW[0],DRW[1]+1.2,9),(26,1.0,24),'96643a',b=.2);[B.box((DRW[0]-10.4+i*5.2,DRW[1]+.62,9),(5.0,.2,23.6),['a8743f','b27d47'][i%2],b=.05) for i in range(5)];B.box((DRW[0],DRW[1]+.6,21.2),(27,2.0,1.2),'7a4f2a',b=.15);put("gh",obj(B,"Стенка с рисунком","Комната"))
BKS=empty("Оборот",(0,0,0),"Реквизит");B=MB();B.box((0,0,0),(12.8,.10,15.0),'fff2d6');[B.box((q.uniform(-6,6),-.06,q.uniform(-7,7)),(q.uniform(.3,1.6),.01,q.uniform(.2,.8)),'f6e4bc') for _ in range(16)];o=obj(B,"Оборот","Реквизит");o.parent=BKS;L=[o]
for t_,x,z,h,ro in(("Я НА",-1.0,4.3,2.15,.05),("МИНУТУ.",.2,1.6,2.15,.03),("КУРИЦУ",-.3,-1.6,2.0,-.03),("ВЕРНУ.",.3,-4.1,2.0,-.02)):o=text(t_,(x,-.10,z),h,'2f4fa8',"Реквизит",(pi/2,-ro,0),.01);o.parent=BKS;L.append(o)
put("bks",L);SHE=empty("Лист в руках",(0,0,0),"Реквизит");B=MB();B.box((0,.0,0),(12.8,.06,15.0),'fff8e6');o=obj(B,"Лист","Реквизит");o.parent=SHE;L=[o]
for me,ry in((DAo[0].data,0),):o=inst(me,(0,.02,0),0,(.98,.3,.98),"Реквизит","Лист рисунок");o.parent=SHE;L.append(o)
o=inst(L[0].data,(0,.14,0),0,1,"Реквизит","Лист зад");o.parent=SHE;L.append(o)
for t_,x,z,h in(("Я НА",1.0,4.3,2.15),("МИНУТУ.",-.2,1.6,2.15),("КУРИЦУ",.3,-1.6,2.0),("ВЕРНУ.",-.3,-4.1,2.0)):o=text(t_,(x,.24,z),h,'2f4fa8',"Реквизит",(pi/2,0,pi),.01);o.parent=SHE;L.append(o)
put("sheet",L)
# ================================================================ одинокий танец
sx0=GX+300;B=MB();[B.box((sx0-80+i*11,10,-1),(10.8,90,2),['7a5a86','846392','72537e'][i%3],b=.2) for i in range(16)];B.box((sx0,42,45),(190,3,96),'5a4a7a');[B.box((sx0-84+i*14,40.3,45),(.6,.4,94),'4c3e6a') for i in range(13)];B.box((sx0,40,2.6),(190,2,5),'463860')
B.box((sx0+34,40,40),(30,2,34),'3a2f58',b=.5);B.box((sx0+34,38.8,40),(25,.6,29),'2a3f86');B.ball((sx0+39,38.2,47),(4.6,.6,4.6),'fff2c0',sub=3,m=1);B.box((sx0+34,38.2,40),(1.2,.6,29),'3a2f58');B.box((sx0+34,38.2,40),(25,.6,1.2),'3a2f58');[B.ball((sx0+34+q.uniform(-11,11),38.3,40+q.uniform(-13,13)),(.24,.2,.24),'ffffff',sub=1,m=1) for _ in range(16)]
B.box((sx0-36,30,14),(26,16,2.4),'6a4a5a',b=.4);[B.box((sx0-36+a*11,30+b*6,6.5),(2.2,2.2,13),'5a3e4c') for a in(-1,1) for b in(-1,1)];put("solo",obj(B,"Комната одинокая","Комната"));SDR=inst(DAo[0].data,(sx0-34,38.0,44),0,1.35,"Комната","Рисунок на стене");put("solo",SDR,light("SPOT","Луна в комнату",(sx0+60,-70,90),420000,(.62,.74,1),sh=True,size=3,spot=.9,at=(sx0,12,20)),light("POINT","Лампа",(sx0-34,-10,56),52000,(1,.74,.46),size=5))
# ================================================================ мелочи: круги на воде, всплеск, кувшинка, топор, мешки
RPL=[]
for i in range(3):
    B=MB();k=48
    for j in range(k):a,b=2*pi*j/k,2*pi*(j+1)/k;B.cone((cos(a),sin(a),0),(cos(b),sin(b),0),.030,.030,'d6f2ff',k=4)
    o=obj(B,f"Круг{i}","Реквизит");o.location=(PO[0]+1,PO[1]+3,.20);o.visible_shadow=False;RPL.append(o)
put("ripple",RPL);B=MB()
for i in range(14):a=2*pi*i/14;B.cone((3*cos(a),3*sin(a),0),(6.5*cos(a),6.5*sin(a),13+4*(i%3)),2.4,.3,['8fd8ff','c8efff','5fbdf0'][i%3],k=8,sm=True)
B.cone((0,0,0),(0,0,20),4.5,.6,'a8e2ff',k=12,sm=True);SPL=obj(B,"Всплеск","Реквизит");SPL.location=(PO[0],PO[1]+2,0);put("splash",SPL);B=MB();B.ball((0,0,0),(.7,.7,.9),'a8e2ff',sub=2);dm=mesh(B,"Капля");DRP=[inst(dm,(0,0,0),0,.0001,"Реквизит","Капля") for _ in range(46)]
for o in DRP:o["a"]=[q.uniform(0,2*pi),q.uniform(7,24),q.uniform(22,44),q.uniform(.6,1.8)]
put("splash",DRP)
def sackm(B,s=1.):
    B.ball((0,0,1.05*s),(1.02*s,.90*s,1.08*s),'d2bb8a',sub=4);B.cone((0,0,1.92*s),(0,0,2.30*s),.52*s,.26*s,'c2a977',k=16,sm=True);B.cone((0,0,2.28*s),(0,0,2.75*s),.24*s,.62*s,'d2bb8a',k=14,sm=True);B.cone((0,0,2.22*s),(0,0,2.34*s),.31*s,.31*s,'8a5228',k=14)
    B.box((-.35*s,-.86*s,1.0*s),(.55*s,.08*s,.5*s),'e8a04a',r=(.1,0,.2),b=.02*s);B.box((.5*s,-.72*s,1.5*s),(.42*s,.08*s,.38*s),'7fa8d0',r=(-.3,.1,-.5),b=.02*s)
B=MB();sackm(B,8.6);SKG=obj(B,"Мешок на земле");SKG.location=(BD[0]+21,BD[1]+4,0);put("sackg",SKG)
FX_c=flakes("conf","conf",120,(-34,34,-22,22,-15,15),3,1,.62)
DS=MB()
for i in range(10):a=i*.63;DS.ball((.9*cos(a),.9*sin(a),0),(.42,.42,.30),'e6d3a6',sub=2)
dme=mesh(DS,"Пыль");DU=[[inst(dme,(0,0,0),i,.0001,"Реквизит","Пыль") for i in range(16)] for _ in range(2)];put("dust",DU[0]);put("dust2",DU[1])
# толпы
crowd("peek",P_dn+P_up[8:],78,(-34,34,-112,-62),lambda x,y:BD[:2],False,3,lambda x,y:abs(x)<9 or(abs(x-HH[0])<9 and abs(y-HH[1])<9),1.,2.4)
crowd("lite",P_dn,34,(-46,46,-100,-48),lambda x,y:(x+r.uniform(-9,9),y+r.uniform(-9,9)),False,5,lambda x,y:abs(x-1.6)<9 or(abs(x-HH[0])<13 and abs(y-HH[1])<14) or (abs(x-STAT[0]-3)<11 and y<STAT[1]+9) or (abs(x-D2x)<17 if (D2x:=PO[0]-32) else False),1.,3.)
crowd("run",P_up,70,(-34,34,-104,-52),lambda x,y:(x*1.2,-300),True,6,lambda x,y:(abs(x+9)<9 and y>-80) or(abs(x-HH[0])<8 and abs(y-HH[1])<8),1.,2.4)
crowd("shore",P_dn+P_up[8:],70,(PO[0]-34,PO[0]+16,PO[1]-46,PO[1]-24),lambda x,y:PO[:2],False,7,None,1.,2.2)
crowd("shoreup",P_up,90,(PO[0]-30,PO[0]+20,PO[1]-46,PO[1]-20),lambda x,y:(x,-300),True,8,lambda x,y:abs(x-PO[0]+4)<8.5 and y<PO[1]-27,1.,2.)
DX=PO[0]-32;crowd("dance",P_up+P_up+P_dn[:2],130,(DX-34,DX+34,PO[1]-74,PO[1]-30),lambda x,y:(DX+(x-DX)*.2,PO[1]-60),True,9,lambda x,y:abs(x-DX)<8.5+max(0,(-y+PO[1]-50))*.12 or (x-PO[0])**2+(y-PO[1])**2<20.5**2,1.,2.1)
# ================================================================ свет, актёры
[put("gh",light("POINT","Лампа великана",(GX+x,-34,46),e,c,size=6)) for x,e,c in((-22,60000,(1,.90,.72)),(26,36000,(.86,.90,1)))]
put("bed",light("POINT","Свет спальни",(RX-4,-12,10),1500,(1,.88,.68),size=2));K_=lambda P:(lambda n,c,D:X_.beast(n,c,D,P));ACT=cast_all(dict(bob=K_(X_.BOB)))
def child(me,who,bone,loc,rot,sc,n):o=inst(me,(0,0,0),0,1,"Реквизит",n);bonechild(o,ACT[who][0],bone);o.location=loc;o.rotation_euler=rot;o.scale=(sc,)*3;return o
B=MB();sackm(B,1.);SKM=mesh(B,"Мешок");SKB=child(SKM,"bob","chest",(0,1.95,1.95),(-.12,0,0),1.12,"Мешок на спине");put("sackb",SKB);B=MB();[B.cone((sx*.10,1.7,4.7),(sx*1.35,-.2,4.95),.07,.07,'8a5228',k=6) for sx in(1,)];o=obj(B,"Верёвка мешка","Реквизит");bonechild(o,ACT["bob"][0],"chest");put("sackb",o)
HT=child(HM,"timka","chest",(.15,-1.18,2.72),(0,0,-1.25),1.0,"Курица у Тимки");put("hent",HT);ET=child(EGM,"timka","chest",(0,-1.25,3.25),(0,0,0),1.05,"Яйцо у Тимки");put("eggt",ET)
B=MB();B.box((.50,-.12,.20),(1.04,1.30,.44),'ffffff',b=.14,seg=3);[B.box((.50,-.12,.62+i*.24),(1.05,1.06,.13),['e8463c','ffffff'][i%2],b=.03) for i in range(3)];B.ball((.50,-.76,.22),(.17,.10,.15),'e8b08a',sub=2);o=obj(B,"Носок","Реквизит");bonechild(o,ACT["timka"][0],"ftL");put("sock",o)
B=MB();zh=M.rest(G.E["DIM"]["human"])["hdR"][2]-.36;hx_=-1.10;B.cone((hx_,.9,zh),(hx_,-3.6,zh),.13,.12,'8a5a34',k=8);B.add([(hx_-.12,-3.5,zh+.15),(hx_-.12,-2.6,zh+.15),(hx_-.05,-2.35,zh-1.5),(hx_-.05,-3.8,zh-1.6),(hx_+.12,-3.5,zh+.15),(hx_+.12,-2.6,zh+.15),(hx_+.05,-2.35,zh-1.5),(hx_+.05,-3.8,zh-1.6)],[(0,1,2,3),(7,6,5,4),(0,3,7,4),(1,5,6,2),(2,6,7,3),(0,4,5,1)],'c9d2da');o=obj(B,"Топор","Реквизит");bonechild(o,ACT["mayor"][0],"hdR");put("axe",o)
R_=M.rest(X_.D_BOB);czb=R_["head"][2]+1.02;B=MB();B.add([(0,0,czb+.80)]+[(1.25*cos(a),.05+1.15*sin(a),czb+.62+.05*sin(3*a)) for a in np.linspace(.25,2*pi-.25,22)],[(0,i,i+1) for i in range(1,22)]+[(0,i+1,i) for i in range(1,22)],'3f8f3a');[B.ball((.55+.22*cos(a),-.35+.22*sin(a),czb+1.02),(.16,.16,.22),['ff9ac4','ffc0da'][i%2],sub=2) for i,a in enumerate(np.linspace(0,2*pi,6,endpoint=False))];B.ball((.55,-.35,czb+1.05),(.12,.12,.14),'ffd23c',sub=2);o=obj(B,"Кувшинка","Реквизит");bonechild(o,ACT["bob"][0],"head");put("lily",o)
camera();sky(("day","night"));G.beat=dict(cosi=(60/108,.0),blin=(60/171*2,.0));noshadow("Блеск","Круг","Всплеск","Капля")
def hand(x,who="bob",hb="hdR"):
    a=x.pres[who];n=x.n;L=np.array(a["loc"],float);rz=np.radians(np.array(a["rz"],float));P=np.array([p[hb][0] for p in a["poses"]],float)*(a["sc"] if np.isscalar(a["sc"]) else 1);return np.stack([L[:,0]+P[:,0]*np.cos(rz)-P[:,1]*np.sin(rz),L[:,1]+P[:,0]*np.sin(rz)+P[:,1]*np.cos(rz),L[:,2]+P[:,2]],1)
def hook(q,x):
    f0,n,fr,u,t=x.f0,x.n,x.fr,x.u,x.t;st=q["set"];D=q["dur"];nm=q["name"];tn=st=="town";g=lambda k,d=None:q.get(k) if q.get(k) is not None else d;cd=g("chopd",0);dn=bool(g("stalkdown"));fa=g("fall")
    vis(GR["town"]+GR["sky2"]+GR["stump"],f0,tn);vis(GR["stalk"],f0,tn)
    if tn and(dn or fa is not None):vis(HSR,f0,False)
    for k in("bed","sack","cloud","gh","solo"):vis(GR[k],f0,st==k)
    vis(GR["paper"],f0,st=="paper");vis(GR["paperc"],f0,st=="paper");cw=g("crowd")
    for k in("peek","lite","run","shore","shoreup","dance"):vis(GR[k],f0,tn and cw==k)
    for k in("chop","chips","ledge","sign","hen","egg","shoe","kettle","k2","sl2","days","mud","roofs","shine","drA","drB","bks","sheet","ripple","splash","sackg","sackb","conf","dust","dust2","hent","eggt","sock","axe","lily"):vis(GR[k],f0,False)
    vis(GR["coop"],f0,tn and not g("coopopen"));vis(GR["kettle"]+GR["k2"]+GR["sl2"],f0,tn)
    # стебель
    if tn:
        key3(STK,"scale",[f0],np.ones((1,3)));key(STB,"scale",2,[f0],[1.]);key(STB,"scale",0,[f0],[1.]);key(STB,"scale",1,[f0],[1.]);key(STK,"location",2,[f0],[CUT])
        if g("grow") is not None:e=np.clip((t-q["grow"])/.75,0,1);z=1-(1-e)**3;w=np.clip((t-q["grow"])/.35,0,1);k=np.where(t<q["grow"],.0001,.35+.65*sm(w)+.10*np.sin(w*pi));key3(STK,"scale",fr,np.stack([k,k,np.maximum(.0001,z)],1));[key(STB,"scale",i,fr,np.maximum(.0001,sm(w))) for i in range(3)];key(STK,"location",2,fr,CUT*np.maximum(.02,sm(w)))
        if fa is not None:w=np.maximum(0,t-fa);ang=np.minimum(pi/2,.03+.10*w+1.55*w**2.4);key(STK,"rotation_euler",1,fr,ang)
        else:key(STK,"rotation_euler",1,[f0],[pi/2 if dn else 0.])
        key(STK,"location",0,[f0],[ST[0]]);nc=cd if isinstance(cd,(int,float)) else 0
        if g("chop"):
            k,t0=q["chop"];vis(CHP[:k-1],f0,True);vis([CHP[k-1]],f0+int(round(t0*30)),True);vis(GR["chips"],f0,True)
            for i,o in enumerate(PXC):h_=o["h"];w=np.maximum(0,t-t0);a=i*.8;key3(o,"location",fr,np.stack([h_[0]+w*(3+2*cos(a)),h_[1]-w*(6+3*sin(a)),np.maximum(.2,h_[2]+w*(8+i%4*2)-22*w*w)],1));s_=np.where((t>=t0)&(w<.6),.9*(1-w/.6)+.1,.0001);[key(o,"scale",j,fr,s_) for j in range(3)]
        elif nc:vis(CHP[:int(nc)],f0,not dn)
    if g("ledge"):vis(GR["ledge"],f0,True)
    for k in("sign","roofs","shine"):vis(GR[k],f0,bool(g(k)))
    if g("mudflag"):vis(GR["mud"],f0,True)
    if g("days"):vis(GR["days"],f0,True)
    if g("shine"):
        for i,o in enumerate(SPK):p=o["p"];key3(o,"location",[f0],np.array([p]));s_=np.maximum(.0001,np.sin(np.clip((t-.05-.09*i)/.34,0,1)*pi))*(1.1+.3*(i%2));[key(o,"scale",j,fr,s_) for j in range(3)];key(o,"rotation_euler",1,fr,t*2)
    # мешок
    sk=g("sack");vis(GR["sackb"],f0,sk=="back");vis(GR["sackg"],f0,sk=="ground")
    # крыша курятника
    if tn:
        z=np.array(q["coop"],float) if isinstance(g("coop"),(list,tuple)) else np.zeros(1);F_=fr if len(z)>1 else [f0];key(CRF,"location",2,F_,7.9+z);key(CRF,"rotation_euler",0,F_,-.018*z);key(CRF,"rotation_euler",1,F_,.012*z)
    # предмет в лапе
    for w_,o,ho in(("kettle",KET,(WX-.4,WY-4.35,7.0)),("k2",K2,(FL[0]-2.0,FL[1]-.4,3.0)),("sl2",SL2,(FL[0]+2.2,FL[1]-.4,3.0))):
        if g("take") and q["take"][0]==w_:H=hand(x);i0=min(n-1,int(q["take"][1]*30));P=np.array(ho)+np.where((t>=q["take"][1])[:,None],H-H[i0],0);key3(o,"location",fr,P)
        elif tn:key3(o,"location",[f0],np.array([ho],float))
    # курица
    ha=g("henat");vis(GR["hent"],f0,bool(g("timhen")));vis(GR["eggt"],f0,g("egghand")==1)
    if ha in("bob","nestdrop","nest","nestT"):
        vis(GR["hen"],f0,True);flap=.10*np.sin(t*23)
        if ha=="bob":H=hand(x);P=H+np.array([0,-2.2,-9.7]);rzv=np.full(n,.5)+.12*np.sin(t*5)
        elif ha=="nestT":P=np.stack([HH[0]-1.2+0*t,HH[1]+.0+0*t,1.72+0*t],1);rzv=.35+.10*np.sin(t*3)
        else:
            P=np.tile(np.array([NEST[0],NEST[1]+.2,1.15]),(n,1));rzv=np.full(n,-.3)+.10*np.sin(t*3)
            if ha=="nestdrop":t0=q["nest"];H=hand(x);i0=min(n-1,int(t0*30));P=np.where((t<t0)[:,None],P+(H-H[i0]),P)
            if g("egg") and q["egg"]>0:P[:,2]+=.35*np.maximum(0,np.sin(np.clip((t-q["egg"]+.16)/.30,0,1)*pi))
        key3(HENO,"location",fr,P);key(HENO,"rotation_euler",2,fr,rzv);key(HENO,"rotation_euler",1,fr,flap*(1 if ha=="bob" else .25))
    if g("egg") is not None:vis(GR["egg"],f0,True);t0=q["egg"];w=np.maximum(0,t-t0);s_=np.full(n,1.1) if t0<0 else np.where(t<t0,.0001,1.1*(1+.5*np.exp(-9*w)*np.cos(w*24)));[key(EGO,"scale",i,fr,s_) for i in range(3)];key(EGO,"rotation_euler",2,fr,.5*np.sin(t*2) if t0<0 else 0*t)
    if g("shoe")=="bob":vis(GR["shoe"],f0,True);H=hand(x);key3(SHOE,"location",fr,H+np.array([0,-2.0,-9.0]));key(SHOE,"rotation_euler",2,fr,.6+.3*np.sin(t*3));key(SHOE,"rotation_euler",0,[f0],[.35])
    if g("sock"):vis(GR["sock"],f0,True)
    if g("axe"):vis(GR["axe"],f0,True)
    if g("lily"):vis(GR["lily"],f0,True)
    if g("quilt"):t0=q["quilt"];w=sm((t-t0)/.45)-sm((t-t0-.62)/.35);key(QT,"location",2,fr,1.76+.55*w);key(QT,"location",1,fr,3.8+.55*sm((t-t0-.1)/.7));key(QT,"rotation_euler",0,fr,-.10*w)
    elif st=="bed":key3(QT,"location",[f0],np.array([[RX,3.8-.9,1.76]]));key(QT,"rotation_euler",0,[f0],[0.])
    # бумажный театр
    if st=="paper":
        k,t0=q["paper"]
        if k==0:key(PAX,"rotation_euler",1,fr,-.9+.05*np.sin(t*3));key(PST,"rotation_euler",1,[f0],[0.])
        elif k==1:key(PAX,"rotation_euler",1,fr,np.interp(t,[0,t0-.22,t0,t0+.4],[-1.1,-1.35,.55,.45]));w=np.maximum(0,t-t0-.05);key(PST,"rotation_euler",1,fr,np.minimum(1.42,.05*w+2.6*w**2.2)+.06*np.sin(np.maximum(0,w-.75)*20)*np.exp(-5*np.maximum(0,w-.75)))
        else:key(PAX,"rotation_euler",1,fr,-1.0+.2*np.sin(t*9));key(PST,"rotation_euler",1,[f0],[1.42])
        for i,o in enumerate(PCR):key(o,"location",2,fr,1.0+(1.1*np.abs(np.sin(t*7+i*1.1)) if k==2 else 0*t))
    # рисунок
    if st=="gh":
        if g("wobble"):
            for i in range(0,n,5):on=(i//5)%2==0;vis(GR["drA"],f0+i,on);vis(GR["drB"],f0+i,not on)
        else:vis(GR["drA"],f0,True)
    if g("sheet"):
        m,t0=q["sheet"]
        if m==0:vis(GR["sheet"],f0,True);e=sm((t-t0)/.42);key3(SHE,"location",fr,np.stack([PO[0]-6+0*t,PO[1]-36+1.75+0*t,4.6+.25*np.sin(e*pi)],1));[key(SHE,"scale",i,[f0],[.27]) for i in range(3)];key(SHE,"rotation_euler",2,fr,pi*e);key(SHE,"rotation_euler",0,[f0],[-.42])
        else:vis(GR["bks"],f0,True);key3(BKS,"location",[f0],np.array([[PO[0]-6,PO[1]-36,14.]]));[key(BKS,"scale",i,[f0],[.42]) for i in range(3)];key(BKS,"rotation_euler",1,fr,.02*np.sin(t*1.4))
    # вода
    if g("ripple"):
        vis(GR["ripple"],f0,True)
        for i,o in enumerate(RPL):p=((q["t"]+t)*.42+i/3)%1;s_=9.5+8.0*p;[key(o,"scale",j,fr,s_) for j in range(2)];key(o,"scale",2,fr,1.6*(1-p)+.05)
    if g("splash") is not None:
        t0=q["splash"];vis(GR["splash"],f0,True);w=np.maximum(0,t-t0);k=np.where(t<t0,.0001,np.sin(np.clip(w/.62,0,1)*pi)**.7);[key(SPL,"scale",i,fr,np.maximum(.0001,(.7+.8*np.clip(w/.62,0,1))*(k>.001))) for i in(0,1)];key(SPL,"scale",2,fr,np.maximum(.0001,1.5*k))
        for o in DRP:a,v,up,s0=o["a"];key3(o,"location",fr,np.stack([PO[0]+v*w*cos(a),PO[1]+2+v*w*sin(a),up*w-38*w*w],1));s_=np.where((t<t0)|(up*w-38*w*w<-1),.0001,s0);[key(o,"scale",j,fr,s_) for j in range(3)]
    if g("conf"):
        vis(GR["conf"],f0,True)
        for j,o in enumerate(FX_c):key(o,"location",2,fr,((j/3*30-(t+q["t"])*7*(1+.12*j))%30)-15+17);key(o,"location",0,fr,PO[0]-16+.8*np.sin(t*1.3+j));key(o,"location",1,[f0],[PO[1]-(12 if nm.startswith("Танец") else 32)])
    for k,L in(("dust",DU[0]),("dust2",DU[1])):
        if g(k):
            (dx,dy),t0=q[k];vis(GR[k],f0,True);w=np.maximum(0,t-t0)
            for i,o in enumerate(L):a=i*2*pi/16;R_=7+13*(1-np.exp(-3*w));key3(o,"location",fr,np.stack([dx+R_*cos(a),dy+R_*sin(a),1+2.4*w],1));s_=np.where(t<t0,.0001,3.2*np.exp(-2.6*w)+.0001);[key(o,"scale",j,fr,s_) for j in range(3)]
play(hook)
save("Town-E10",12)
