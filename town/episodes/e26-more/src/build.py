"""«В этом городе» 26 «Море волнуется»: пляж, море-великан, вышки спасателей, постамент, якорь на песке, замёрзшая волна-горка → Town-E26.blend"""
import sys;sys.path.insert(0,"/home/claude/town")
from sets import *
import cast2 as C2
begin(26,dict(sea=K_(C2.SEA)),("day","dawn","night"));q=random.Random(5);beats(nif="nifour",tik="tiktok",tai="tai",toc="toctoc");SX,SY,SZ=1.6,17.5,-7.6;D0=G.DIM["human"]
def cwater(o):
    """вода блестит: шероховатость ниже"""
    for m in o.data.materials:
        b=m.node_tree.nodes.get("Principled BSDF") if m and m.use_nodes else None
        if b:pass
# ================================================================ пляж и вода
B=MB();B.box((0,-46,-.55),(260,100,1.1),'f3d9a2')
for i in range(70):x,y=q.uniform(-40,40),q.uniform(-34,1.6);r_=q.uniform(.8,3.4);B.ball((x,y,-.05),(r_,r_*.6,q.uniform(.06,.16)),q.choice(['f7e2b4','eecf92','f3d9a2']),sub=2)
B.box((0,4.0,-.24),(260,3.4,.60),'d9bb82');B.box((0,5.6,-.42),(260,3.0,.60),'c9ab74')
for i in range(26):x,y=q.uniform(-16,16),q.uniform(-16,2.4);k=i%3;(B.cone((x,y,.02),(x,y,.12),.22,.10,q.choice(['fff2e0','ffb8a0','ffe08a']),k=7) if k==0 else B.ball((x,y,.05),(.16,.12,.10),q.choice(['b8a488','a08c70','d8c8a8']),sub=1) if k==1 else X_.star5(B,(x,y,.06),.001,'ff8a5a',None,.02))
put("be",obj(B,"Песок"));B=MB()
Y_=[4.6,8.5,14.,24.,42.,80.,170.,520.];CL=['a4e8f6','7cd6f0','54bce8','3aa6de','2f94d2','2a86c6','2a80c0']
for i in range(7):B.add([(-700,Y_[i],-.12-.004*i),(700,Y_[i],-.12-.004*i),(700,Y_[i+1],-.12-.004*i),(-700,Y_[i+1],-.12-.004*i)],[(0,1,2,3)],CL[i])
put("be",obj(B,"Море"))
def ribbon(n,y,w,seed,c='ffffff',X0=-60,X1=60):
    B=MB();r=random.Random(seed);xs=np.arange(X0,X1,.9);f=[r.uniform(0,6.28) for _ in range(3)];Y=lambda x:.55*sin(x*.42+f[0])+.35*sin(x*.93+f[1])+.18*sin(x*1.9+f[2])
    for a,b in zip(xs,xs[1:]):B.add([(a,Y(a)-w*(1+.3*sin(a*1.3)),0),(b,Y(b)-w*(1+.3*sin(b*1.3)),0),(b,Y(b)+w*(1+.3*sin(b*2.1)),0),(a,Y(a)+w*(1+.3*sin(a*2.1)),0)],[(0,1,2,3)],c)
    for x in np.arange(X0,X1,1.5):B.ball((x+r.uniform(-.4,.4),Y(x)-w,.02),(r.uniform(.25,.55),r.uniform(.18,.34),r.uniform(.10,.2)),c,sub=1)
    return B
for i,(y,w) in enumerate(((4.9,.34),(6.6,.22),(9.2,.16))):pr("be","пена %d"%i,ribbon("п",y,w,i+3),(0,y,.02),shadow=False)
for i,(y,h,s) in enumerate(((12.,.7,3),(20.,1.0,5),(31.,1.3,7),(47.,1.7,9),(72.,2.3,11))):
    B=MB();r=random.Random(s);[B.ball((x+r.uniform(-3,3),r.uniform(-1.2,1.2),0),(r.uniform(4,7.5)*(1+i*.4),1.5+i*.5,h*r.uniform(.7,1.1)),CL[min(6,i+2)],sub=3) for x in np.arange(-60-i*22,61+i*22,9+4*i)];pr("be","вал %d"%i,B,(0,y,-.35),shadow=False)
    B=MB();[B.ball((x+r.uniform(-3,3),r.uniform(-1.0,.2),h*.80),(r.uniform(1.0,2.2)*(1+i*.3),.28+.08*i,.12+.04*i),'ffffff',sub=2) for x in np.arange(-60-i*22,61+i*22,11+5*i)];pr("be","гребень %d"%i,B,(0,y,-.35),shadow=False)
B=MB();x,y=-34,210;B.ball((x,y,0),(26,12,7),'5fae5a',sub=3);B.ball((x+16,y+4,0),(14,8,5),'4f9a4c',sub=3);B.ball((x-3,y-10,0),(28,5,1.4),'f3d9a2',sub=3);put("be",obj(B,"Остров"));B=MB();x,y=30,120;B.add([(x-5,y,0),(x+5,y,0),(x+3.6,y,-2),(x-3.6,y,-2)],[(0,1,2,3),(3,2,1,0)],'8a5230');B.add([(x-.3,y,.8),(x-.3,y,11),(x-4.6,y,1.2)],[(0,1,2),(2,1,0)],'ffffff');B.add([(x+.4,y,.8),(x+.4,y,9),(x+3.8,y,1.2)],[(0,1,2),(2,1,0)],'ff8a7a');pr("be","парусник",B,(0,0,0))
sky_day();sky_night();lp("nsky","moon","POINT","Луна на пляж",(-12,-16,16),6200,(.62,.75,1),size=6.);lp("nsky","moon","POINT","Луна на море",(14,2,18),4200,(.55,.70,1),size=6.)
B=MB();B.cone((0,0,0),(0,.4,0),9.,9.,'fff0b8',k=40,m=1);pr("suns","солнце",B,(-30,300,40),shadow=False)
# зонты, полотенца, мяч, замок
for i,(x,y,c1,c2,r_) in enumerate(((-9.4,-4.6,'e8463c','fff2dc',.16),(13.4,-1.2,'3f8fd8','ffffff',-.14),(-15.5,-9.0,'ffcf45','ffffff',.1),(17.,-9.5,'4fb56a','ffffff',-.12))):
    o=inst(me("Зонт %d"%i,umbrella,c1,c2,3.6),(x,y,2.2),i,1.15,n="Пляжный зонт",rot=(.0,r_,i*.4));put("be",o);B=MB();B.cone((x,y,0),(x+r_*2.4,y,2.6),.10,.10,'f4ead4',k=8);[B.box((x+2.4*(1 if x<0 else -1)+dx,y-.6,.06),(.62,4.6,.08),[c1,'ffffff'][j%2],b=.02) for j,dx in enumerate(np.arange(-1.24,1.3,.62))];put("be",obj(B,"Полотенце"))
B=MB();x,y=-6.6,-9.4;[B.cone((x+dx,y+dy,0),(x+dx,y+dy,h),r_,r_*.86,'e8c480',k=10) for dx,dy,h,r_ in((0,0,1.7,.55),(-.95,.2,1.1,.42),(.95,.1,1.2,.42),(0,-.8,.8,.7))];[B.cone((x+dx,y+dy,h),(x+dx,y+dy,h+.6),r_*.95,.02,'d8b068',k=10) for dx,dy,h,r_ in((0,0,1.7,.55),(-.95,.2,1.1,.42),(.95,.1,1.2,.42))];B.cone((x,y,2.2),(x,y,2.9),.03,.03,'8a5a34',k=5);B.box((x+.22,y,2.75),(.42,.03,.26),'e8463c');put("be",obj(B,"Замок из песка"));B=MB();[B.add([(1.0*cos(a+k*2*pi/6)*cos(b),1.0*sin(a+k*2*pi/6)*cos(b),1.0*sin(b)) for a,b in((0,-1.57),(0,-.8),(0,0),(0,.8),(0,1.57),(1.047,.8),(1.047,0),(1.047,-.8))],[(1,2,6,7),(2,3,5,6),(3,4,5),(0,1,7)],['e8463c','ffffff','3f8fd8','ffffff','ffcf45','ffffff'][k]) for k in range(6)];pr("be","мяч",B,(8.2,-8.8,1.0),20,.95)
# пальмы
def palm(x,y,h,ln,seed):
    B=MB();r=random.Random(seed);P=[(x+ln*(i/8)**1.6,y,h*i/8) for i in range(9)];[B.cone(P[i],P[i+1],.55-.03*i,.52-.03*i,['a8784a','96683e'][i%2],k=9) for i in range(8)];X,Y,Z=P[-1]
    for i in range(9):
        a=2*pi*i/9+r.uniform(-.15,.15);L_=r.uniform(3.6,4.6);p=[(X+L_*u*cos(a),Y+L_*u*sin(a),Z+1.3*sin(u*2.0)-1.9*u*u) for u in np.linspace(0,1,7)];w=(.10,.62,.80,.74,.58,.34,.03)
        for j in range(6):
            nx,ny=-sin(a),cos(a);A_,C_=p[j],p[j+1];B.add([(A_[0]-nx*w[j],A_[1]-ny*w[j],A_[2]-.18*w[j]),(A_[0]+nx*w[j],A_[1]+ny*w[j],A_[2]-.18*w[j]),(C_[0]+nx*w[j+1],C_[1]+ny*w[j+1],C_[2]-.18*w[j+1]),(C_[0]-nx*w[j+1],C_[1]-ny*w[j+1],C_[2]-.18*w[j+1])],[(0,1,2,3),(3,2,1,0)],r.choice(['3f9a4a','4fae58','378a42']))
    [B.ball((X+.5*cos(a),Y+.5*sin(a),Z-.35),(.34,.34,.36),'7a4a2a',sub=2) for a in(0,2.1,4.2)];return B
put("be",obj(palm(-13.5,1.4,11.5,3.0,1),"Пальма"),obj(palm(15.,.8,12.5,-3.4,2),"Пальма"),obj(palm(-22,-3,10.,2.2,3),"Пальма"))
# ================================================================ вышки спасателей
def tower_(B,x,y):
    [B.cone((x+sx*1.55,y+sy*1.2,-.6),(x+sx*1.05,y+sy*.9,4.4),.17,.15,'ffffff',k=7) for sx in(-1,1) for sy in(-1,1)];B.box((x,y,4.45),(3.2,2.9,.3),'f4e6cc',b=.05);B.box((x,y+.35,5.55),(2.5,2.2,.55),'e8463c',b=.12);B.box((x,y+1.5,6.7),(2.7,.45,2.9),'e8463c',b=.12);[B.box((x+sx*1.35,y+.2,6.1),(.28,2.2,.3),'ffffff',b=.05) for sx in(-1,1)];[B.box((x,y-1.35-.05*i,.6+i*.95),(2.4-.12*i,.16,.16),'ffffff') for i in range(4)]
    B.cone((x+1.9,y+.9,4.4),(x+1.9,y+.9,10.6),.08,.08,'c8ccd4',k=6);B.box((x+2.7,y+.9,10.0),(1.5,.05,.95),'e8463c')
B=MB();TW=((-1.6,0),(2.0,6.05),(5.0,12.05),(7.6,18.05),(9.8,25.),(11.8,33.),(13.6,42.));[tower_(B,x,y) for x,y in TW];put("tow",obj(B,"Вышки"))
RG=MB();[RG.cone((.95*cos(2*pi*i/20),.72*sin(2*pi*i/20),0),(.95*cos(2*pi*(i+1)/20),.72*sin(2*pi*(i+1)/20),0),.26,.26,'e8463c' if (i//5)%2 else 'ffffff',k=9,sm=True) for i in range(20)];RGM=mesh(RG,"Круг")
for i,w in enumerate(("cop","j2","j5","j8")):pr("tow","круг "+w,RGM,(0,0,0),0,1.12)
B=MB();B.ball((0,0,0),(.20,.13,.15),'ffcf45',sub=2);B.box((0,-.16,.06),(.14,.22,.10),'ffcf45');pr("tow","свисток",B,(0,0,0))
[put("tow",o) for o in cr("towx",0,(0,1,0,1),(0,0))] if 0 else None
# ================================================================ магнитофон
B=MB();w,h=5.4,3.0;B.box((0,0,h/2+.1),(w,1.6,h),'ff8a4a',b=.22);B.box((0,-.02,h/2+.1),(w-.3,1.64,h-.3),'e8603a',b=.18)
for sx in(-1,1):B.cone((sx*1.72,-.80,1.35),(sx*1.72,-.92,1.35),1.02,1.02,'2a2f45',k=26);B.cone((sx*1.72,-.90,1.35),(sx*1.72,-.98,1.35),.74,.62,'5a6078',k=26);B.cone((sx*1.72,-.96,1.35),(sx*1.72,-1.06,1.35),.26,.20,'ffcf45',k=16)
B.box((0,-.84,1.0),(1.2,.10,1.0),'2a2f45',b=.05);[B.cone((sx*.28,-.90,1.05),(sx*.28,-.95,1.05),.20,.20,'fff2dc',k=12) for sx in(-1,1)];B.box((0,-.84,2.05),(1.2,.10,.55),'14141c',b=.04);[B.box((-.45+.18*i,-.90,2.05),(.10,.04,.12+.08*((i*5)%4)),'4fe07a',m=1) for i in range(6)]
B.box((0,0,h+.62),(4.2,.34,.30),'2a2f45',b=.1);[B.box((sx*2.0,0,h+.35),(.30,.34,.7),'2a2f45',b=.05) for sx in(-1,1)];X_.star5(B,(2.35,-.86,2.6),.28,'ffe08a',None,.05);X_.star5(B,(-2.35,-.86,2.6),.28,'ffb8c8',None,.05);[B.cone((-2.7+.1*i,-.3,2.9-.2*i),(-2.9-.1*i,-.5,1.7-.3*i),.10,.03,['2f8a4a','3fa85a'][i%2],k=5) for i in range(4)];e=pr("box","магнитофон",B,(5.2,-3.6,0),0,1.7)
for n_,x,c in(("кнопка play",-.95,'4fe07a'),("кнопка stop",.95,'ff4a3a')):
    B=MB();B.box((0,0,0),(1.05,.95,.34),c,b=.09)
    if n_.endswith("play"):B.add([(-.18,-.22,.19),(.26,0,.19),(-.18,.22,.19)],[(0,1,2)],'ffffff',m=1);B.add([(-.16,-.49,-.10),(.20,-.49,.02),(-.16,-.49,.14)],[(0,1,2),(2,1,0)],'ffffff',m=1)
    else:B.box((0,0,.17),(.40,.40,.05),'ffffff',m=1);B.box((0,-.48,.0),(.26,.03,.22),'ffffff',m=1)
    pr("box",n_,B,(5.2+x*1.7,-3.7,3.22*1.7),0,1.7)
B=MB();e2=me("Магнитофон малый",boombox,'ff8a4a');pr("bsh","магнитофон на плече",e2,(0,0,0),0,3.2)
def note(c):B=MB();B.ball((0,0,0),(.42,.14,.32),c,sub=3,m=1);B.box((.34,0,.85),(.12,.12,1.7),c,m=1);B.box((.70,0,1.55),(.8,.12,.34),c,r=(0,.35,0),m=1);return B
for i in range(9):pr("not","нота %d"%i,note(('ff7ab8','ffd23f','5fd8f8')[i%3]),(0,0,2),shadow=False)
# ================================================================ застывшие горожане, якорь, постамент, чайки, краб
CRP=[(-10.5,-1.0),(-7.4,.6),(8.6,.4),(11.8,-1.4),(-13.6,-5.),(14.,-5.6),(-9.0,2.6),(9.8,2.8)];U,Dn=people();[put("crz",inst((U if i%2 else Dn)[i%len(U if i%2 else Dn)],(x,y,0),(.25 if x<0 else -.25)+q.uniform(-.2,.2),1.,"Толпа","Застыл",rot=(0,q.choice((-.13,.12,.0)),(.25 if x<0 else -.25)))) for i,(x,y) in enumerate(CRP)]
B=MB();x,y=0,-8.6;c='b89a62';zz=.10
def arcs(r0,a0,a1,cx,cy,w,c,n=22,z=zz):
    for i in range(n):a,b=a0+(a1-a0)*i/n,a0+(a1-a0)*(i+1)/n;B.cone((cx+r0*cos(a),cy+r0*sin(a),z),(cx+r0*cos(b),cy+r0*sin(b),z),w,w,c,k=6)
arcs(1.05,0,2*pi,x,y+7.5,.20,c);B.cone((x,y+6.5,zz),(x,y-1.0,zz),.24,.24,c,k=6);B.cone((x-2.6,y+5.2,zz),(x+2.6,y+5.2,zz),.22,.22,c,k=6);arcs(3.6,pi+.35,2*pi-.35,x,y+1.9,.26,c)
for sx in(-1,1):tx,ty=x+sx*3.6*cos(.35),y+1.9-3.6*sin(.35);B.add([(tx+sx*.75,ty-.25,zz+.1),(tx-sx*.85,ty-.10,zz+.1),(tx+sx*.05,ty+1.25,zz+.1)],[(0,1,2),(2,1,0)],c)
for i in range(9):arcs(.42,0,2*pi,x+1.35+.82*i,y+8.0+.35*sin(i*.9),.11,'9a8050',10)
put("anch",obj(B,"Якорь на песке"));B=MB();y=-3.6;B.box((0,y,.35),(4.6,3.8,.7),'b8bcc8',b=.08);B.box((0,y,1.75),(3.5,2.9,2.3),'cdd1dc',b=.08);B.box((0,y,2.97),(4.0,3.4,.24),'b8bcc8',b=.05);B.box((0,y-1.48,1.75),(2.4,.08,1.2),'c9a24a',b=.03);put("ped",obj(B,"Постамент"),text("МЭРУ",(0,y-1.54,2.02),.46,'5a3a18'),text("ОТ МЭРА",(0,y-1.54,1.52),.40,'5a3a18'))
def gull_(wing):
    B=MB();B.ball((0,.05,.42),(.32,.62,.32),'ffffff',sub=3);B.ball((0,-.46,.86),(.23,.25,.24),'ffffff',sub=3);B.cone((0,-.66,.84),(0,-1.02,.76),.08,.02,'ffa62e',k=6);[B.ball((sx*.17,-.60,.92),(.045,.045,.045),'14141c',sub=1) for sx in(-1,1)];B.box((0,.70,.44),(.34,.5,.08),'c8d0dc');[B.cone((sx*.12,-.05,.14),(sx*.12,-.05,-.02),.03,.03,'ffa62e',k=5) for sx in(-1,1)]
    if wing:[B.add([(sx*.24,-.18,.55),(sx*.24,.42,.55),(sx*1.15,.30,1.05),(sx*1.95,.10,.80),(sx*1.15,-.16,1.05)],[(0,1,2,4),(4,2,1,0),(4,2,3),(3,2,4)],'b8c4d6') for sx in(-1,1)]
    else:[B.ball((sx*.28,.10,.50),(.10,.52,.24),'b8c4d6',sub=2) for sx in(-1,1)]
    return mesh(B,"Чайка летит" if wing else "Чайка сидит")
GA,GBm=gull_(True),gull_(False)
for i in range(4):pr("gul","чайка л%d"%i,GA,(0,0,9),0,1.15);pr("gul","чайка с%d"%i,GBm,(0,0,9),0,1.15)
B=MB();[B.ball((.0+.10*i,-.02*i,-.12*i),(.15-.03*i,.10,.14),'ffffff',sub=2) for i in range(4)];pr("gul","клякса",B,(0,0,9))
for i in range(5):pr("gfly","чайка н%d"%i,GA,(-16+i*8,60+i*14,22+3*(i%3)),20*(i%3-1),2.2,shadow=False)
B=MB();B.ball((0,0,.30),(.52,.36,.26),'e8402e',sub=3);[B.cone((sx*.16,-.22,.48),(sx*.18,-.26,.74),.04,.04,'e8402e',k=5) for sx in(-1,1)];[B.ball((sx*.18,-.28,.78),(.09,.09,.09),'ffffff',sub=2) for sx in(-1,1)];[B.ball((sx*.18,-.35,.79),(.045,.04,.045),'14141c',sub=1) for sx in(-1,1)];[(B.cone((sx*.45,-.12,.34),(sx*.78,-.34,.46),.08,.07,'c83420',k=6),B.ball((sx*.86,-.42,.56),(.20,.13,.17),'e8402e',sub=2)) for sx in(-1,1)];[B.cone((sx*.40,.0+.14*i,.24),(sx*.74,.06+.18*i,.0),.04,.02,'c83420',k=4) for sx in(-1,1) for i in range(3)];pr("crab","краб",B,(4,-8,0),0,1.0)
B=MB();B.ball((0,0,0),(.09,.13,.08),'2a2a34',sub=2);[B.ball((sx*.11,.03,.06),(.12,.06,.02),'dfe8f4',sub=1) for sx in(-1,1)];pr("fly","муха",B,(0,0,6),0,1.5);SWT=drops("swt",10,'8fd4f8',.10);SW2=drops("sw2",4,'8fd4f8',.34);TRS=drops("trs",6,'cdeeff',.42)
# ================================================================ брызги: живые и застывшие
SPL=drops("spl",40,'9fe0f8',.34);B=MB();q4=random.Random(12)
for i in range(70):
    a=q4.uniform(-.2,pi+.2);u=q4.uniform(5.,11.5);x,z=SX+u*cos(a),1.0+u*abs(sin(a))*.95+q4.uniform(-1,2);k=q4.uniform(.14,.42);B.ball((x,SY-6-q4.uniform(0,6),z),(k*.8,k*.8,k*1.15),q4.choice(['9fe0f8','c4eefc','7fd0f2']),sub=2)
put("frost",obj(B,"Застывшие брызги"));B=MB()
for i in range(3):x,z=((-7.2,6.2),(9.8,9.4),(-3.6,15.4))[i];B.ball((x,SY-8,z),(.85,.30,.42),['ff9a2a','ffcf45','ff7ab0'][i],sub=3);B.add([(x+.7,SY-8,z),(x+1.45,SY-8,z+.5),(x+1.45,SY-8,z-.5)],[(0,1,2),(2,1,0)],['ff7a1a','e8a82a','e8508a'][i]);B.ball((x-.45,SY-8.27,z+.10),(.11,.06,.11),'ffffff',sub=1);B.ball((x-.48,SY-8.33,z+.10),(.055,.04,.055),'14141c',sub=1)
put("frost",obj(B,"Рыбки замерли"))
# горка — замершая волна слева от моря
B=MB();N=26;PTH=[]
for i in range(N+1):u=i/N;PTH.append((-9.4+7.6*u**1.15,15.5-20.5*u,12.6*(1-u)**1.55+.35*(1-u)))
for i in range(N):
    A_,C_=Vector(PTH[i]),Vector(PTH[i+1]);w=1.75
    for j in range(8):
        f=lambda P,k:(P.x+w*(-1+k/4),P.y,P.z+.62*((k-4)/4)**2);B.add([f(A_,j),f(A_,j+1),f(C_,j+1),f(C_,j)],[(0,1,2,3),(3,2,1,0)],['8fdcf6','aee8fb','c4f0fd','aee8fb'][(j+i)%4])
    for sx in(-1,1):B.ball((A_.x+sx*w*1.05,A_.y,A_.z+.66),(.42,.62,.38),q.choice(['ffffff','eef9ff']),sub=2)
for i in range(N):A_=Vector(PTH[i]);[B.box((A_.x+sx*1.2,A_.y,A_.z*.5-.3),(.9,.95,max(.2,A_.z-.1)),'5fc0ea') for sx in(-1,0,1)] if A_.z>.9 else None
put("frost2",obj(B,"Горка"))
def sled():
    B=MB();[B.cone((sx*.62,-1.3,.10),(sx*.62,1.2,.10),.07,.07,'8d95a3',k=6) for sx in(-1,1)];[B.cone((sx*.62,-1.3,.10),(sx*.62,-1.72,.52),.07,.06,'8d95a3',k=6) for sx in(-1,1)];[B.box((sx*.31*k,0,.48),(.26,2.5,.10),'e8463c' if k else 'ffcf45',b=.02) for sx in(-1,1) for k in(0,1,2)];[B.cone((sx*.62,y,.10),(sx*.62,y,.46),.05,.05,'8d95a3',k=5) for sx in(-1,1) for y in(-.8,.8)];return B
SLM=mesh(sled(),"Санки");[pr("sld","санки "+w,SLM,(0,0,0)) for w in("timka","sister","mayor")]
# украшения на застывшем море
hat_on("deco","sea",'e8463c','fff6e6',big=.9,lift=.0) if 0 else None
B=MB();[B.cone((0,0,0),(0,0,-1.5),.035,.035,'8a6a4a',k=5)];B.box((0,-.05,-2.2),(3.6,.14,1.5),'fffaf0',b=.05);pr("deco","табличка",B,(0,0,0),0,1.0);e=EM["табличка"][0];t_=text("НЕ ТРОГАТЬ",(0,-.14,-1.95),.46,'e8303a',"Реквизит");t_.parent=e;t2=text("ИГРАЕТ",(0,-.14,-2.5),.50,'2a2f45',"Реквизит");t2.parent=e;put("deco",t_,t2)
[pr("deco","чайка д%d"%i,GBm,(0,0,9),(20,-30,8)[i],2.2) for i in range(3)];B=MB();B.cone((0,0,0),(0,0,4.6),.10,.07,'8a5a34',k=6);pr("stk","палка",B,(0,0,3))
B=MB();q2=random.Random(3)
for i in range(46):a=q2.uniform(0,2*pi);r0=q2.uniform(3.0,4.2);r1=r0+q2.uniform(1.5,3.4);w=q2.uniform(.02,.06);B.add([(r0*cos(a)-w*sin(a),0,r0*sin(a)+w*cos(a)),(r0*cos(a)+w*sin(a),0,r0*sin(a)-w*cos(a)),(r1*cos(a),0,r1*sin(a))],[(0,1,2),(2,1,0)],'ffffff',m=1)
pr("strk","полосы",B,(0,-9,5),shadow=False)
B=MB();x,y=SX-5.2,1.4;B.cone((x,y,0),(x,y,1.0),.55,.75,'e8463c',k=16);B.cone((x,y,1.0),(x,y,1.02),.70,.70,'f3d9a2',k=16);B.cone((x+1.3,y-.4,.05),(x+1.9,y-.7,1.0),.06,.06,'3f8fd8',k=6);B.box((x+1.15,y-.3,.08),(.42,.55,.10),'3f8fd8',r=(0,0,.4));put("lone",obj(B,"Ведёрко"));lp("lone","bb","POINT","Огонёк магнитофона",(SX-1.6,-.2,3.4),120,(.4,1,.6),size=.3)
# ================================================================ планы
def more(q_,x,on,mv):
    f0,n,fr,t=x.f0,x.n,x.fr,x.t;nm=q_["name"];T=q_["t"]+t;fz=q_.get("frost");on.add("gfly")
    tt=T if not fz else np.full(n,7.3)
    for i,(y,a,v) in enumerate(((4.9,.85,1.5),(6.6,.7,1.3),(9.2,.6,1.1))):mv["пена %d"%i]=dict(y=y+a*np.sin(tt*v+i*1.7)-(.0),x=.6*np.sin(tt*.5+i))
    for i,(y,h) in enumerate(((12.,.7),(20.,1.0),(31.,1.3),(47.,1.7),(72.,2.3))):
        d=dict(x=2.2*np.sin(tt*.6+i*1.3),z=-.35-.30*h+.42*h*np.sin(tt*1.25+i*1.9));mv["вал %d"%i]=d;mv["гребень %d"%i]=dict(d)
    for i in range(5):
        if fz:mv["чайка н%d"%i]=dict(x=-16+i*8,ry=8*(i%2))
        else:mv["чайка н%d"%i]=dict(x=-16+i*8+((T*(3+i*.4))%30)-10,z=22+3*(i%3)+1.2*np.sin(T*1.4+i),ry=9*np.sin(T*5+i),y=60+i*14)
    mv["парусник"]=dict(x=(T*.5)%8,ry=2.5*np.sin(tt*1.1));mv["мяч"]=dict(z=1.0)
    if q_.get("rise"):on.add("spl");a,b=q_["rise"];burst(SPL,fr,t,[a+.05,a+.18,a+.32],[(SX-3,SY-5,.2),(SX+3,SY-5,.2),(SX,SY-6,.2)],up=17.,sp=9.,g=22.,life=1.5,sc=1.5,z0=-.2)
    if q_.get("wade"):on|={"spl","suns"};L=np.array(x.pres["sea"]["loc"],float);dropanim(SPL,fr,t+2.,np.stack([L[:,0],L[:,1]-3.5,np.full(n,.4)],1),.8,16.,4.5,1.,3,-.2,8.,1.1,.4)
    if q_.get("boxs"):on.add("bsh");H=bpos(x,"sea","hdR",(0,0,-.3));mv["магнитофон на плече"]=dict(at=H+np.array([1.0,-1.2,-1.4]),rx=-6,ry=-14+4*np.sin(t*10))
    if q_.get("btn") or nm=="Танец: пляж" or nm in("Хук","На три замереть"):
        if q_.get("btn"):on.add("box");z=q_["press"];k=.16*np.clip((t-z+.05)/.05,0,1)*(1-.75*np.clip((t-z-.14)/.1,0,1));mv["кнопка "+q_["btn"]]=dict(z=(3.22-k)*1.7)
        pl=(q_.get("btn")=="play");st_=q_.get("stopm") or 99;z=q_.get("press") or 0;play=(t>=z)&(t<st_) if pl else(t<st_)
        if q_.get("btn"):mv["магнитофон"]=dict(sz=1.7+.05*np.where(play,np.abs(np.sin(T*2*pi/.692)),0),ry=np.where(play,1.2*np.sin(T*2*pi/.692),0))
        if q_.get("btn") or nm=="Танец: пляж":
            on.add("not")
            for i in range(9):p=((T*.5+i/9)%1.);X0=(5.2 if q_.get("btn") else -7.5+i*1.9);mv["нота %d"%i]=dict(x=X0+(i%3-1)*2.2+.5*np.sin(p*9+i),y=np.full(n,-2.2 if q_.get("btn") else 1.4),z=5.6+7*p if q_.get("btn") else .8+9*p,ry=18*np.sin(p*11+i),s=np.where(play,np.maximum(.0001,np.minimum(1,p*6)*np.clip((1-p)*5,0.0001,1)*.8),.0001))
    if q_.get("fly") is not None:on.add("fly");z=q_["fly"];H=bpos(x,"cop","head",(0,-1.12,-.02));w=np.clip((t-z)/.05,0,1)[:,None];C_=H+np.stack([.05*np.sin(t*9),0*t,.03*np.sin(t*13)],1);u=np.clip(t/.22,0,1)[:,None];P=C_*u+(H+np.array([2.5,-1.,1.6]))*(1-u);mv["муха"]=dict(at=P*(1-w)+(P+np.stack([6*np.maximum(0,t-z),-3*np.maximum(0,t-z),5*np.maximum(0,t-z)],1))*w,rz=25*np.sin(t*40))
    if q_.get("tow"):
        on.add("tow")
        for w in("cop","j2","j5","j8"):mv["круг "+w]=dict(at=bpos(x,w,"hips",(0,-.02,.62)),rx=-6)
        mv["свисток"]=dict(at=bpos(x,"cop","chest",(.1,-.70,.55)))
    if q_.get("anch"):on.add("anch")
    if q_.get("ped"):on.add("ped")
    if q_.get("crz"):on.add("crz")
    if q_.get("gulls"):
        on.add("gul");K=q_["gulls"];PT_=[bpos(x,"mayor","head",(0,.0,2.05)),bpos(x,"mayor","hdR",(0,0,.10)),bpos(x,"mayor","chest",(1.05,.0,1.18)),bpos(x,"mayor","faR",(0,0,-.2))]
        for i,k in enumerate(K):
            P=PT_[i]+np.array([0,0,(-.05,.25,-.05,.22)[i]]);u=np.clip((k-t)/.42,0,1)[:,None];S_=np.array([(-5,-3,4),(-6,-1,3.4),(6,-3,3.6),(-6,-4,1.4)][i],float);mv["чайка л%d"%i]=dict(at=P+S_*u,rz=(40,30,-40,30)[i],ry=16*np.sin(t*34),s=np.where(t<k,1.15,.0001));mv["чайка с%d"%i]=dict(at=P,rz=(18,40,-24,60)[i],s=np.where(t>=k,1.15,.0001),rx=6*np.sin(t*7+i))
        z=K[3]+.16;H=bpos(x,"mayor","chest",(-.55,-.72,.86));mv["клякса"]=dict(at=H,s=np.where(t>z,1.25,.0001))
    if q_.get("crab"):
        on|={"crab"};a,b=q_["crab"];H=bpos(x,"hero","head",(0,.0,1.62));P=np.stack([3.6-3.0*np.clip((t-a)/.55,0,1),np.full(n,-8.4),np.zeros(n)],1);u=np.clip((t-b+.18)/.18,0,1)[:,None];mv["краб"]=dict(at=P*(1-u)+H*u,rz=np.where(t<b,14*np.sin(t*30),12*np.sin(t*5)))
    if q_.get("sweat"):on.add("swt");dropanim(SWT,fr,t+1.,bpos(x,"hero","head",(0,-.72,1.0)),.8,7.,.75,np.clip((t-.3)/.6,0,1),5,.1,0.,1.,.1)
    if q_.get("suns"):on.add("suns");mv["солнце"]=dict(x=-46+58*np.clip(t/(q_["dur"]),0,1),z=30+26*np.sin(np.clip(t/q_["dur"],0,1)*pi))
    if nm=="Приходит каждое лето":mv["солнце"]=dict(x=-26,y=300,z=74)
    if q_.get("tear"):on.add("trs");H=bpos(x,"sea","head",(.62,-1.02,.02));[(key3(o,"location",fr,H+np.array([.05*i,0,-.0])),[key(o,"scale",j,[fr[0]],[1. if i==0 else .0001]) for j in range(3)]) for i,o in enumerate(TRS)]
    if q_.get("lone"):on|={"lone","box"};mv["магнитофон"]=dict(x=SX-1.8,y=.6,rz=-12,s=1.0);mv["кнопка play"]=dict(s=.0001);mv["кнопка stop"]=dict(s=.0001)
    if fz:on.add("frost")
    if fz and q_["light"]=="day" or q_.get("deco"):on.add("frost2")
    if q_.get("slide"):
        on.add("sld")
        for w,t0,off,sc_ in(("timka",-.15,-.0,.9),("sister",.42,.0,.8),("mayor",1.02,.0,1.)):
            u=np.clip((t-t0)/1.12,0,1.45);i_=np.clip(u,0,1)*N;P=np.stack([np.interp(i_,range(N+1),[p[k] for p in PTH]) for k in range(3)],1);P[:,1]-=np.maximum(0,u-1)*14;P[:,0]+=np.maximum(0,u-1)*5;D_=np.gradient(P,axis=0);pt=np.degrees(np.arctan2(-D_[:,2],np.maximum(.02,-D_[:,1])))
            vis_=(t>t0)&(u<1.45) if t0>0 else(u<1.45);mv["санки "+w]=dict(at=P+np.array([0,0,.12]),rx=pt,rz=-14*0,s=np.where(vis_,1.45,.0001))
            arm=G.ACT[w][0];ca=cos(0);SEAT=1.02*sc_;off_=np.stack([0*t,-np.sin(np.radians(pt))*.0,0*t],1);key3(arm,"location",fr,P+np.array([0,.35,.62])-np.array([0,0,.0]));key(arm,"rotation_euler",0,fr,np.radians(pt));[key(arm,"scale",k,fr,np.where(vis_,(.86 if w=="timka" else .72 if w=="sister" else 1.),.0001)) for k in range(3)]
    if q_.get("deco"):
        on.add("deco");H=bpos(x,"sea","hdR",(0,-.2,-.35));mv["табличка"]=dict(at=H+np.array([0,-.8,-.2]),s=np.full(n,1.35),ry=3*np.sin(T*1.6))
        for i,P in enumerate((bpos(x,"sea","head",(.3,-.1,2.95)),bpos(x,"sea","hdL",(0,0,.55)),bpos(x,"sea","chest",(-1.6,-.1,2.2)))):mv["чайка д%d"%i]=dict(at=P,rx=5*np.sin(T*3+i))
    if q_.get("stick"):on.add("stk");H=bpos(x,"hero","hdL",(0,0,-.35));mv["палка"]=dict(at=H,rx=-66)
    if q_.get("sweat2"):on.add("sw2");H=bpos(x,"sea","head",(-.92,-.88,.62));z=q_["sweat2"];u=np.clip((t-z)/1.6,0,1);[(key3(o,"location",fr,H+np.stack([0*t-.1*u,-.2*u,-3.2*u**1.5],1)),[key(o,"scale",j,fr,np.where((t>z)&(u<1),.9,.0001) if i==0 else np.full(n,.0001)) for j in range(3)]) for i,o in enumerate(SW2)]
    if q_.get("streak"):on.add("strk");z=q_["streak"];C_=np.array(x.l);mv["полосы"]=dict(x=C_[:,0],y=C_[:,1]-2.6,z=C_[:,2]+.1,s=np.where(t>z-.05,.52+.22*((t*3.2)%1.),.0001),ry=40*np.floor(t*3.2))
roll(more);noshadow("Капля","полосы")
save("Town-E26")
