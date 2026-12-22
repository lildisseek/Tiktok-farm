"""«В этом городе» 09 «Не листай»: город в телефоне, лицо пацана вместо неба, башня, Котоград, табло, зал, дом с крышей; накладка «рука с телефоном» → Town-E09.blend"""
import sys
sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep09")
from kit import *
from kidface import *
from world import *
M.SPEC["hero2"]=dict(M.SPEC["hero"]);M.SPEC["gran2"]=dict(M.SPEC["gran"])
SH=init("/home/claude/ep09",9);r=random.Random(9);q=random.Random(4)
hv,hn=houses();tree,pine,GRS,FLW=greens();TWR=towers();P_up,P_dn=people()
# ================================================================ город: земля, улица, дома
B=MB();B.box((0,-30,-.6),(760,620,1),'4f8f5c');B.box((0,-34,-.06),(64,156,.10),'b9a88e');B.box((0,-56,.00),(13.4,112,.08),'474d63')
for i in range(14):B.box((0,-108+i*8,.05),(.45,3.2,.02),'f2ead8')
for i in range(24):
    for j in range(17):
        if(i+j)%2:B.box((-28.7+i*2.5,2+j*2.5,.0),(2.42,2.42,.03),'a7957b')
for sx in(-1,1):B.box((sx*6.9,-56,.05),(.42,112,.26),'d8cbb4')
put("town",obj(B,"Улица"))
for sx in(-1,1):
    for j in range(14):
        y=-100+j*8.3
        if y>18 and sx<0:continue
        put("town",inst(hn[(j*2+(sx>0)*3)%6],(sx*19.4,y,0),-sx*pi/2,1.0,n="Дом"));put("town",inst(hn[(j*3+(sx>0)*2+1)%6],(sx*30.5,y+2,0),-sx*pi/2,1.05,n="Дом"))
for i in range(22):
    a=-1.35+2.7*i/21;R_=q.uniform(95,170);x,y=R_*sin(a),30+R_*cos(a)*.8
    if abs(x)<26:continue
    put("town",inst(TWR[i%4],(x,y,-2),q.uniform(-.3,.3),q.uniform(.62,.98),n="Высотка"))
for i in range(26):x=q.choice([-1,1])*q.uniform(34,80);put("town",inst(tree if i%3 else pine,(x,q.uniform(-90,40),0),q.uniform(0,6),q.uniform(1,1.7),n="Дерево"))
B=MB()
for sx in(-1,1):
    for j in range(7):
        x,y=sx*11.5,-92+j*17;B.cone((x,y,0),(x,y,6.6),.16,.12,'2f3448',k=7);B.cone((x,y,6.6),(x-sx*1.5,y,7.4),.10,.08,'2f3448',k=6);B.ball((x-sx*1.6,y,7.1),(.42,.42,.42),'fff0b8',sub=2,m=1)
put("lamps",obj(B,"Фонари"))
for y in(-6,8,22,36):put("gar",garland("garx",(-15.6,y,12.6),(15.6,y,12.6),3.4,31,1.25))
# ================================================================ часовая башня
def clockpart(B,lo,hi,top):
    br,b2,tr='c25a44','ab4a37','f4ead2';h=hi-lo;B.box((TX,50,lo+h/2),(10,10,h),br);qq=random.Random(int(lo)+3)
    for z in np.arange(lo+.6,hi-.4,1.15):
        for k in range(5):
            if qq.random()<.55:
                x=-4+k*2+qq.uniform(-.3,.3);B.box((TX+x,44.97,z),(1.5,.10,.5),b2);B.box((TX+5.03,46+k*2,z),(.10,1.5,.5),b2);B.box((TX-5.03,46+k*2,z),(.10,1.5,.5),b2)
    for i,z in enumerate(np.arange(lo+.9,hi-.3,1.7)):
        for sx in(-1,1):B.box((TX+sx*(4.75-.18*(i%2)),45.0,z),(1.0+.36*(i%2),.5,1.2),tr,b=.05)
    a0,a1=(0,pi) if top else (pi,2*pi);P=[(4.35*cos(a),4.35*sin(a)) for a in np.linspace(a0,a1,30)];F=[(3.85*cos(a),3.85*sin(a)) for a in np.linspace(a0,a1,30)]
    for rr,y,c in((P,44.62,'2a2f45'),(F,44.52,'fffaf0')):B.add([(TX+x,y,TCZ+z) for x,z in rr],[tuple(range(len(rr)))],c);B.add([(TX+x,44.9,TCZ+z) for x,z in rr]+[(TX+x,y,TCZ+z) for x,z in rr],[(i,i+1,i+1+len(rr),i+len(rr)) for i in range(len(rr)-1)],c)
    for i in range(12):
        a=pi/2-i*pi/6;x,z=3.25*cos(a),3.25*sin(a)
        if (z>.05)==top or abs(z)<=.05 and top:B.box((TX+x,44.44,TCZ+z),(.30 if i%3 else .46,.10,.85 if i%3 else 1.15),'2a2f45',r=(0,-(a-pi/2),0))
    if top:
        for a,l,w in((pi*.62,2.2,.42),(pi*.30,3.1,.30)):B.box((TX+l/2*cos(a),44.36,TCZ+l/2*sin(a)),(w,.10,l),'c9262c',r=(0,pi/2-a,0),b=.04)
        B.ball((TX,44.34,TCZ+.02),(.38,.14,.38),'c9262c',sub=2)
B=MB();clockpart(B,0,TCZ,False);B.box((TX,50,.8),(11,11,1.6),'8f8578',b=.08);B.box((TX,50,24.2),(11,11,.7),'f4ead2',b=.06);B.box((TX,44.86,2.7),(3.4,.3,5.4),'f4ead2',b=.05);B.box((TX,44.72,2.5),(2.6,.2,4.9),'5a3a2a',b=.05)
for z in(10,17):
    for x in(-2.4,2.4):B.box((TX+x,44.9,z),(2.1,.2,3.6),'f4ead2',b=.05);B.box((TX+x,44.8,z),(1.6,.12,3.1),'ffd884',m=1);B.box((TX+x,44.72,z),(.12,.08,3.1),'f4ead2');B.box((TX+x,44.72,z+.3),(1.6,.08,.12),'f4ead2')
put("town",obj(B,"Башня низ"))
B=MB();clockpart(B,TCZ,42.6,True);B.box((TX,50,42.95),(13,13,.8),'f4ead2',b=.07)
for sx in(-1,1):
    for i in range(7):B.box((TX+sx*6.2,44.4+i*1.9,44.3),(.22,.22,2.0),'f4ead2');B.box((TX-5.7+i*1.9,56.2,44.3),(.22,.22,2.0),'f4ead2')
    B.box((TX+sx*6.2,50,45.35),(.34,12.8,.26),'f4ead2');[B.box((TX+sx*3.3,50+sy*3.3,47.4),(1.1,1.1,8.2),'c25a44',b=.06) for sy in(-1,1)]
B.box((TX,56.2,45.35),(12.8,.34,.26),'f4ead2');B.box((TX,50,51.7),(9.6,9.6,.7),'f4ead2',b=.06);B.cone((TX,50,52),(TX,50,63),6.6,.2,'2f7f9a',k=4);B.cone((TX,50,62.6),(TX,50,66.5),.16,.05,'ffcf4a',k=6);B.ball((TX,50,63.2),(.6,.6,.6),'ffcf4a',sub=2);B.cone((TX,50,46.6),(TX,50,49.8),2.0,1.0,'e0a93a',k=20);B.ball((TX,50,46.5),(.5,.5,.5),'8a5a1a',sub=2)
TOPM=dissolve("башня",.95,TCZ,64,.62);TOPO=paint(obj(B,"Башня верх"),TOPM);put("ttop",TOPO)
B=MB();B.box((TX,50,TCZ+.02),(9.9,9.9,.12),'8a5a3a')
for i in range(20):
    a=2*pi*i/20;x,y=max(-4.7,min(4.7,7*cos(a))),max(-4.7,min(4.7,7*sin(a)))
    if y>-3:B.box((TX+x,50+y,TCZ+.35),(1.0,1.0,.6+.9*q.random()),q.choice(['c25a44','ab4a37']),r=(0,0,q.uniform(-.2,.2)))
put("stump",obj(B,"Срез башни"))
PXT=pixels("pxt",[(TX+q.uniform(-5.5,5.5),q.uniform(43.5,46),TCZ+31*(1-i/43.)*.98+q.uniform(-1,1)) for i in range(44)],2.0,1)
# ================================================================ лица, пальцы, окна в небе
K1=kid("пацан");K2=kid("друг",skin='f0c49c',skin2='dfa57c',hair='3a2a24',hair2='2c1e1a',iris='2f5f3a',body='4fa06a',style="friend");K3=kid("девочка",skin='c98a5e',skin2='b0734a',hair='33201c',hair2='281814',iris='3a2414',body='ff7fae',style="girl")
TH=thumb("пацана",cuff=None)
RIP=[]
for i in range(3):
    B=MB();k=56
    for j in range(k):a,b=2*pi*j/k,2*pi*(j+1)/k;B.cone((cos(a),0,sin(a)),(cos(b),0,sin(b)),.016,.016,'cfeaff',k=5,m=1)
    o=obj(B,f"Рябь{i}","Небо");o.visible_shadow=False;RIP.append(o)
put("rip",RIP)
def rr(hw,hh,rad,n=8,cx=0,cy=0):
    P=[]
    for sx,sy,a0 in((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,3*pi/2)):
        for i in range(n+1):a=a0+pi/2*i/n;P.append((cx+sx*(hw-rad)+rad*cos(a),cy+sy*(hh-rad)+rad*sin(a)))
    return P
def ringXZ(B,o,i,y,c,flip=1):
    """рамка между контурами o и i в плоскости XZ, лицом к −Y"""
    n=len(o);B.add([(x,y,z) for x,z in o]+[(x,y,z) for x,z in i],[(a,(a+1)%n,(a+1)%n+n,a+n) for a in range(n)],c)
def wall(B,p,y0,y1,c):n=len(p);B.add([(x,y0,z) for x,z in p]+[(x,y1,z) for x,z in p],[(a,(a+1)%n,(a+1)%n+n,a+n) for a in range(n)],c)
WE={}
for who,bg,ac in(("friend",'2f5a4a','8fe0b0'),("girl",'7a3a68','ffa0d0')):
    e=empty("Окно "+who,(0,0,0),"Небо");B=MB();o,i=rr(1.62,2.75,.34),rr(1.46,2.58,.24);ringXZ(B,o,i,0,'23263a');wall(B,o,0,.16,'151826');wall(B,i,0,.5,'34384e');B.add([(x,2.3,z) for x,z in rr(1.6,2.7,.3)],[tuple(range(36))],bg);[B.box((sx*1.5,1.15,0),(.10,2.3,5.2),bg) for sx in(-1,1)];B.box((0,1.15,2.6),(3.1,2.3,.10),bg);B.box((0,1.15,-2.6),(3.1,2.3,.10),bg)
    B.box((0,-.02,-2.18),(2.3,.03,.07),'5a6076',b=.01);B.box((-.86,-.05,-2.18),(.58,.03,.075),'ffffff',m=1);B.ball((-.57,-.07,-2.18),(.10,.05,.10),'ffffff',sub=2,m=1);B.ball((0,-.02,2.42),(.07,.03,.07),'0a0c14',sub=2);[B.ball((q.uniform(-1.2,1.2),2.2,q.uniform(-1.6,2.3)),(.09,.03,.09),ac,sub=1,m=1) for _ in range(9)]
    b=obj(B,"Рамка окна "+who,"Небо");b.parent=e;b.visible_shadow=False;WE[who]=(e,[b])
ARC={}
for k,(f,N) in {1:(lambda u:(TX+5+(WF[0]-TX-5)*u,42.5+(WF[1]-14-42.5)*u,48.5+(WF[2]-6-46)*u+12*sin(pi*u)),30),2:(lambda u:(1+(WG[0]+2)*u,HY[1]+1+(WG[1]-HY[1]-12)*u,DECK+3.5+(WG[2]-DECK-12)*u+8*sin(pi*u)),30)}.items():
    B=MB();B.ball((0,0,0),(.5,.5,.5),'7fe8ff',sub=2,m=1);me=mesh(B,"Точка пути");ARC[k]=[inst(me,f(i/(N-1)),0,.0001,"Реквизит","Точка пути") for i in range(N)];put(f"arc{k}",ARC[k])
# ================================================================ диалог, «сохранено», кнопка «поделиться»
DLG=empty("Диалог",(17,118,59),"Небо");B=MB()
def card(B,hw,hh,rad,y,c,m=0,cx=0,cz=0):P=rr(hw,hh,rad,8,cx,cz);B.add([(x,y,z) for x,z in P],[tuple(range(len(P)))],c,m=m)
card(B,33,17,4,0,'f4f6ff');card(B,33.8,17.8,4.4,.2,'2b2f48');card(B,13.6,4.6,2.4,-.3,'ff4a5a',cx=-15,cz=-8.6);card(B,13.6,4.6,2.4,-.3,'ff4a5a',cx=15,cz=-8.6);b=obj(B,"Карточка","Небо");b.parent=DLG;b.visible_shadow=False;DL=[b]
for t_,x,z,h,c in(("УДАЛИТЬ",0,10.4,7.2,'23263a'),("ПРОЛИСТАННОЕ?",0,2.6,6.0,'23263a'),("ДА",-15,-8.7,6.0,'ffffff'),("ДА",15,-8.7,6.0,'ffffff')):o=text(t_,(x,-.8,z),h,c,"Небо",ex=.1);o.parent=DLG;DL.append(o)
put("dlg",DL)
SV=empty("Сохранено",(0,170,84),"Небо");sv=[text("СОХРАНЕНО",(0,0,0),20.5,'7dff9a',"Небо",ex=.8,emit=1.15)];B=MB()
B.box((-8.6,0,20.5),(4.6,2,14),'7dff9a',r=(0,-.80,0),b=.6,m=1);B.box((4.6,0,24.6),(4.6,2,25),'7dff9a',r=(0,.66,0),b=.6,m=1);sv.append(obj(B,"Галочка","Небо"))
for o in sv:o.parent=SV;o.visible_shadow=False
put("saved",sv);B=MB();v=[];f=[];cc=[]
for i in range(18):
    a=2*pi*i/18;b_=a+pi/18*1.15;k=len(v);v+=[(0,0,0)]+[(R_*cos(x),0,R_*sin(x)) for R_ in(60,150,300) for x in(a,b_)];f+=[(k,k+1,k+2),(k+1,k+3,k+4,k+2),(k+3,k+5,k+6,k+4)];cc+=['ffffff','b0b0b0','505050']
B.add(v,f,cc);RAYS=paint(obj(B,"Лучи сохранения","Небо"),ray('5dff8a',.34,1.3));RAYS.location=(0,235,92);RAYS.visible_shadow=False;put("rays",RAYS)
SHI=empty("Поделиться",SI,"Небо");B=MB();S_=13.
for rr_,y,c in((S_*1.18,1.0,'2b2f48'),(S_*1.06,.6,'ff4a6a')):B.add([(rr_*cos(2*pi*i/48),y,rr_*sin(2*pi*i/48)) for i in range(48)],[tuple(range(48))],c)
pts=[(-7.2,-5.6),(-6.4,-1.6),(-3.8,1.6),(0.6,3.0)]
for a,b in zip(pts,pts[1:]):B.cone((a[0],0,a[1]),(b[0],0,b[1]),1.45,1.55,'ffffff',k=14,m=0);B.ball((b[0],0,b[1]),(1.55,1.2,1.55),'ffffff',sub=2)
B.ball((-7.2,0,-5.6),(1.45,1.2,1.45),'ffffff',sub=2);B.add([(.2,-.6,8.2),(8.6,-.6,2.6),(.2,-.6,-3.0)],[(0,2,1)],'ffffff');B.box((.2,0,2.8),(.9,1.2,11),'ffffff',b=.3)
o=obj(B,"Кнопка поделиться","Небо");o.parent=SHI;o.visible_shadow=False;put("share",o)
# ================================================================ Котоград
def cat(c1,c2,ey='9fe86a',seed=0,sit=False):
    B=MB();qq=random.Random(seed)
    if sit:B.ball((0,.25,1.15),(.95,1.05,1.25),c1,sub=3);B.ball((0,-.35,1.05),(.62,.62,.95),c2,sub=3);[B.box((sx*.42,-.72,.32),(.40,.66,.62),c2,b=.14) for sx in(-1,1)];hz,hy=2.62,-.18;B.cone((.6,1.0,.5),(1.5,1.2,1.5),.24,.20,c1,k=9,sm=True);B.ball((1.55,1.2,1.6),(.24,.24,.30),c2,sub=2)
    else:B.box((0,.10,.44),(1.85,1.30,.86),c1,b=.24,seg=3);[B.box((-.55+i*.55,.10,.875),(.22,1.0,.04),c2) for i in range(3)];[B.box((sx*.62,-.62,.16),(.42,.50,.30),c2,b=.10) for sx in(-1,1)];hz,hy=.92,-.66;B.cone((.85,.55,.35),(1.35,-.15,.30),.17,.15,c1,k=8,sm=True)
    B.box((0,hy,hz),(1.22,.92,.98),c1,b=.24,seg=3);B.box((0,hy-.44,hz-.20),(.62,.16,.36),c2,b=.08);B.box((0,hy-.53,hz-.08),(.15,.06,.09),'ff8f98',b=.02)
    for sx in(-1,1):B.cone((sx*.40,hy,hz+.38),(sx*.50,hy,hz+.88),.27,.02,c1,k=5);B.cone((sx*.40,hy-.10,hz+.42),(sx*.48,hy-.10,hz+.74),.15,.01,'ff9aa8',k=4);B.ball((sx*.30,hy-.45,hz+.12),(.185,.07,.205),'ffffff',sub=2);B.ball((sx*.29,hy-.50,hz+.11),(.105,.05,.165),ey,sub=2);B.ball((sx*.28,hy-.535,hz+.11),(.045,.03,.135),'12101a',sub=2)
    return B
CC=[('f09a3e','ffe2b8'),('8a8f9c','e8ebf2'),('2c2c36','f6f2ea'),('f6f0e4','ffd9b0'),('b8743a','f4dfc0'),('5d5a66','c8c4d0')];CM=[mesh(cat(a,b,['9fe86a','ffd24a','7fd4ff'][i%3],i),"Кот") for i,(a,b) in enumerate(CC)];CS=[mesh(cat(a,b,['9fe86a','ffd24a','7fd4ff'][i%3],i,True),"Кот сидит") for i,(a,b) in enumerate(CC)]
CATS=[];LAY=[7,7,6,6,6,5,5,5,5,4,4,4,4,3,3,3,3,3,2,2,2,2,2,1,1,1,1,1,1,1];CK=1.55;CH_=1.30;RAD={1:0,2:.98,3:1.22,4:1.52,5:1.84,6:2.16,7:2.5}
for l,nn in enumerate(LAY):
    for k in range(nn):a=2*pi*k/nn+l*.7+q.uniform(-.12,.12);R_=RAD[nn]*CK*.92;o=inst(CM[(l*3+k*5+l//4)%6],(CX+R_*sin(a),-R_*cos(a),l*CH_),a+q.uniform(-.2,.2),CK*q.uniform(.95,1.05),"Котоград","Кот");o["z"]=l*CH_;o["x"]=R_*sin(a);o["y"]=-R_*cos(a);o["k"]=o.scale[0];CATS.append(o)
CTOP=len(LAY)*CH_
put("cats",CATS);B=MB();B.box((CX,60,-.5),(700,420,1),'74c25a')
for i in range(16):x=CX+q.uniform(-180,180);y=q.uniform(110,200);k=q.uniform(26,60);B.ball((x,y,-k*.35),(k,k*.6,k*.62),q.choice(['5fae4c','69b854','55a046']),sub=3)
for i in range(60):x,y=CX+q.uniform(-60,60),q.uniform(-60,90);B.cone((x,y,0),(x,y,.06),q.uniform(1,3),q.uniform(1,3),q.choice(['6ab651','7ecb62']),k=14)
for sx in(-1,1):B.box((CX-7.6+sx*4.6,-7,3.2),(.5,.5,6.4),'6a4526',b=.05)
B.box((CX-7.6,-7.3,5.7),(11.6,.4,3.4),'5a3a22',b=.12);B.box((CX-7.6,-7.55,5.7),(11.0,.12,2.9),'fff3da',b=.05);put("cats",obj(B,"Луг","Котоград"),text("КОТОГРАД",(CX-7.6,-7.7,5.7),1.72,'e8703a',"Котоград",ex=.02))
for i,(x,y,s,rz) in enumerate(((7.4,-15.5,1.9,.35),(-6.4,-17.5,1.6,-.45),(12.5,-8,1.5,.5),(-15.5,-3,1.5,-.6),(5.0,-7.0,1.2,.2),(-3.8,-6.5,1.15,-.2),(17,4,1.6,.6))):o=inst(CS[(i*5+2)%6],(CX+x,y,0),rz,s,"Котоград","Кот зритель");put("cats",o)
for i in range(26):put("cats",inst(tree if i%2 else pine,(CX+q.choice([-1,1])*q.uniform(22,90),q.uniform(10,95),0),q.uniform(0,6),q.uniform(1.2,2.2),"Котоград","Дерево"))
for i in range(50):put("cats",inst(FLW[i%4],(CX+q.uniform(-26,26),q.uniform(-34,6),0),0,q.uniform(.7,1.2),"Котоград","Цветок"))
_c=clouds(1);bpy.data.objects.remove(_c[0])
for i in range(17):x=CX+q.uniform(-170,170);o=inst(G.cloudmesh,(x,q.uniform(190,300),q.uniform(48,170)),q.uniform(-.3,.3),q.uniform(5,10),"Небо","Облако");o.visible_shadow=False;put("cats",o)
B=MB();B.cone((0,0,0),(0,0,4.4),.10,.08,'6a4526',k=6);B.add([(0,0,4.3),(3.2,0,3.6),(0,0,2.8)],[(0,2,1),(0,1,2)],'e8463c');FLAG=obj(B,"Флаг котов","Котоград");put("cats",FLAG)
PXC=pixels("pxc",[(CX+q.uniform(-2.6,2.6)*(1-i/46),q.uniform(-3,1)*(1-i/46),i*CTOP/40+1) for i in range(40)],1.7,5)
# ================================================================ табло ∞
B=MB();B.box((BX,60,-.5),(360,300,1),'3d4a63');B.box((BX,0,16.5),(34,1.6,25),'2a2f48',b=.5);B.box((BX,-.9,16.5),(32,.3,23),'10131f',b=.2);[B.box((BX+sx*11,.6,2.2),(1.6,1.6,5),'2a2f48',b=.1) for sx in(-1,1)]
for i in range(27):
    for z in(4.6,28.4):B.ball((BX-15.8+i*31.6/26,-1.0,z),(.26,.16,.26),'ffe08a',sub=1,m=1)
for i in range(19):
    for sx in(-1,1):B.ball((BX+sx*16.4,-1.0,5.2+i*22.6/18),(.26,.16,.26),'ffe08a',sub=1,m=1)
lem=lambda s,a=11.4:(a*cos(s)/(1+sin(s)**2),1.45*a*sin(s)*cos(s)/(1+sin(s)**2));NL=90
for i in range(NL):a,b=lem(2*pi*i/NL),lem(2*pi*(i+1)/NL);B.cone((BX+a[0],-1.35,14.2+a[1]),(BX+b[0],-1.35,14.2+b[1]),.62,.62,'aab4d8',k=10,sm=True)
put("board",obj(B,"Табло"),text("ДО КОНЦА ВИДЕО",(BX,-1.25,25.2),3.1,'ffffff',ex=.05,emit=.7))
B=MB();B.ball((0,0,0),(1.35,1.0,1.35),'ff4a7a',sub=3,m=1);KN=[obj(B,"Бегунок")]
for i in range(16):B=MB();k=1.0*(1-i/17);B.ball((0,0,0),(k,k*.8,k),'ff7aa0',sub=2,m=1);KN.append(obj(B,f"След бегунка{i}"))
put("board",KN);[put("board",inst(hn[(i*5)%6],(BX-34+i*8.6,24+3*(i%2),0),0,1.2,n="Дом")) for i in range(9)];[put("board",inst(TWR[i%4],(BX-60+i*24,80,-2),.2*i,.9,n="Высотка")) for i in range(6)]
# ================================================================ сцена мэра
mx=MX[0];B=MB();B.box((mx,4,-.3),(26,20,.6),'8a5a34',b=.05)
for i in range(26):B.box((mx-12.5+i,4,.02),(.94,19.8,.04),['9c6a3e','916036','a87446'][i%3])
for i in range(40):x=mx-13+i*.67;B.cone((x,7.6+.25*sin(i*1.9),0),(x,7.6+.25*sin(i*1.9),15),.46,.40,['b3202a','c8303a','a01822'][i%3],k=8,sm=True)
B.box((mx,6.9,14.6),(27,1.0,2.2),'8a1520',b=.2);[B.ball((mx-12+i*2.0,6.5,13.4),(1.1,.4,.9),'c8303a',sub=2) for i in range(13)];[B.ball((mx-11+i*2.0,-5.4,.35),(.28,.28,.28),'ffe08a',sub=1,m=1) for i in range(12)]
CXL=mx-3.5;B.box((CXL,2.6,5.4),(5.0,.3,7.0),'5a3a22',b=.10);B.box((CXL,2.4,5.2),(4.6,.12,6.2),'fffaf0',b=.04);B.box((CXL,2.32,7.6),(4.6,.10,1.35),'c9262c',b=.03);[B.cone((CXL+x,2.5,8.5),(CXL+x,2.5,9.1),.12,.12,'9aa0ae',k=8) for x in(-1.3,0,1.3)]
for i in range(3):
    z=6.35-i*1.12
    for s_ in(-1,1):B.box((CXL+1.05,2.26,z),(1.15,.07,.22),'e0303a',r=(0,s_*.78,0),b=.03)
for i in range(22):a=2*pi*i/22;b=a+2*pi/22;B.cone((CXL+1.05+.52*cos(a),2.26,2.98+.46*sin(a)),(CXL+1.05+.52*cos(b),2.26,2.98+.46*sin(b)),.07,.07,'2f8f5a',k=5)
put("stage",obj(B,"Сцена мэра"),text("ПОЁТ",(CXL,2.22,7.6),1.02,'ffffff',ex=.01),*[text(w,(CXL-.95,2.30,6.35-i*1.12),.98,'23263a',ex=.01) for i,w in enumerate(("ВТ","СР","ЧТ","ПТ"))])
MIC=empty("Микрофон");B=MB();B.cone((0,0,0),(0,0,.14),.85,.78,'23263a',k=20);B.cone((0,0,.1),(0,0,4.0),.08,.07,'9aa0ae',k=8);B.cone((0,0,3.9),(.0,.30,4.42),.13,.17,'23263a',k=10);B.ball((0,.38,4.55),(.27,.27,.29),'c9d2da',sub=3);o=obj(B,"Стойка");o.parent=MIC;put("mic",o)
[put("stage",light("SPOT","Рампа",(mx+x,-14,13),5200,c,sh=x<0,size=.6,spot=.75,blend=.5,at=(mx+1,0,3.6))) for x,c in((-6,(1,.95,.86)),(7,(1,.72,.80)))];put("stage",light("POINT","Свет на календарь",(mx-5,-6,8),900,(1,.92,.8),size=1.2))
B=MB();heartmesh(B,(0,0,0),.62,'ff3f6a');HH=obj(B,"Сердечко на шляпе","Реквизит");put("hat",HH)
# ================================================================ зал
B=room(HX,0,wall='6a5a9a',side='5c4d88',floor=('b98a5a','ab7c4e','c59868'),dot='7f6fb0',rug=None,gable=False,h=12,beam='4a3d70');b_=B
for s_ in(-1,1):B.box((HX,-.4,.05),(6.2,.62,.03),'fff6e0',r=(0,0,s_*.785))
B.box((HX-5.6,7.7,5.6),(4.6,.25,6.0),'d8c08a',b=.1);B.box((HX-5.6,7.55,5.6),(4.2,.1,5.6),'9fc8e0');B.box((HX+5.4,7.7,6.4),(4.4,.2,3.2),'fff3da',b=.06);B.box((HX+7.2,3,1.4),(1.6,5.0,2.8),'8a5a3a',b=.1);[B.box((HX-7.6,-1+i*2.6,.9),(1.4,2.0,1.8),['e8703a','3f8fd8','4fb56a'][i],b=.1) for i in range(3)]
[B.box((HX-8.5+i,-19,-.1),(.97,20,.2),('b98a5a','ab7c4e','c59868')[i%3]) for i in range(18)];B.cone((HX,.0,11.9),(HX,0,11.3),1.5,1.7,'2a2438',k=24);B.cone((HX,0,11.32),(HX,0,11.26),1.35,1.35,'fff6d8',k=24,m=1);put("hall",obj(B,"Зал","Комната"),text("ТАНЦЫ",(HX+5.4,7.5,6.4),1.25,'c0262c',ex=.02))
put("hall",light("SPOT","Луч на крест",(HX,-1.6,11.0),5200,(1,.95,.84),sh=True,size=.35,spot=1.05,blend=.55,at=(HX,-.1,0)),light("POINT","Заполняющий",(HX-4,-13,8),1500,(.80,.84,1),size=2),light("POINT","Тёплый зал",(HX+5,-10,6),900,(1,.86,.7),size=2))
WE_=empty("Секундомер");B=MB();B.cone((0,.13,0),(0,-.13,0),.72,.72,'e8b23a',k=36);B.cone((0,-.12,0),(0,-.17,0),.60,.60,'fffaf0',k=36);B.box((0,0,.86),(.22,.18,.26),'e8b23a',b=.04);B.box((0,0,1.04),(.40,.24,.16),'c9262c',b=.05);[B.box((.52*sin(a),-.19,.52*cos(a)),(.03,.02,.09),'23263a',r=(0,a,0)) for a in np.linspace(0,2*pi,12,endpoint=False)];o=obj(B,"Секундомер","Реквизит");o.parent=WE_;t_=text("0:04",(0,-.21,-.02),.40,'23263a',"Реквизит",ex=.01);t_.parent=WE_;put("watch",o,t_)
# ================================================================ двор с домом героя
hx,hy=0.,HY[1];FY=hy-5
B=MB();B.box((hx,hy-4,-.05),(150,42,.12),'5fa35a');B.box((hx,hy-31,.0),(150,13,.10),'474d63');[B.box((hx-70+i*7.5,hy-31,.06),(3.0,.4,.02),'f2ead8') for i in range(20)];B.box((hx,hy-23.4,.02),(150,3.4,.14),'b9a88e');B.box((hx+3.4,hy-13.5,.03),(3.0,17,.10),'cdbd9f')
for i in range(34):
    x=hx-33+i*2.0
    if abs(x-3.4)<2.2:continue
    B.box((x,hy-20.4,1.1),(.95,.22,2.0),'f4ead2',b=.03);B.cone((x,hy-20.4,2.05),(x,hy-20.4,2.6),.52,.02,'f4ead2',k=4)
for sx in(-1,1):B.box((hx+sx*17.4+(1.7 if sx<0 else 1.7),hy-20.25,1.0),(30.6,.12,.22),'e6dabc')
put("yard",obj(B,"Двор"))
W,Dp,H_=13.,10.,9.;wl,tr='ffcf5a','fff4e0'
B=MB();B.box((hx,hy+4.8,H_/2),(W,.4,H_),wl);[B.box((hx+sx*(W/2-.2),hy,H_/2),(.4,Dp,H_),wl) for sx in(-1,1)]
wx0,wx1,wz0,wz1=-4.9,-.3,3.1,7.5;B.box(((-6.5+wx0)/2,FY+.2,H_/2),(wx0+6.5,.4,H_),wl);B.box(((wx1+6.5)/2,FY+.2,H_/2),(6.5-wx1,.4,H_),wl);B.box(((wx0+wx1)/2,FY+.2,wz0/2),(wx1-wx0,.4,wz0),wl);B.box(((wx0+wx1)/2,FY+.2,(wz1+H_)/2),(wx1-wx0,.4,H_-wz1),wl);B.box((hx,hy,.7),(W+.4,Dp+.4,1.4),'8f8578',b=.05);B.box((hx,hy,1.55),(W-.8,Dp-.8,.12),'b98a5a')
xc,zc=(wx0+wx1)/2,(wz0+wz1)/2
for x in(wx0,wx1):B.box((x,FY-.06,zc),(.34,.4,wz1-wz0+.5),tr,b=.04)
for z in(wz0-.05,wz1+.05):B.box((xc,FY-.06,z),(wx1-wx0+.7,.44,.34),tr,b=.04)
B.box((xc,FY-.35,wz0-.12),(wx1-wx0+1.0,.95,.22),tr,b=.04);[B.box((xc+sx*2.0,FY+.75,zc),(.75,.16,4.2),'e0483e',r=(0,sx*.05,0),b=.05) for sx in(-1,1)];B.box((xc,hy+4.4,5.2),(12,.1,7),'ffe2a8');B.box((xc-1.2,hy+4.2,5.4),(1.6,.12,1.2),'7fb0d8',b=.03);B.box((xc+1.5,hy+4.2,5.0),(1.2,.12,1.5),'e88a5a',b=.03)
B.box((3.4,FY-.05,3.6),(2.9,.24,5.4),tr,b=.04);B.box((3.4,FY-.16,3.5),(2.3,.16,5.0),'2f8f8a',b=.05);B.ball((4.25,FY-.3,3.4),(.14,.14,.14),'ffd24a',sub=2);B.box((3.4,FY-1.1,.75),(3.6,1.9,.5),'cfc2ae',b=.05);B.box((3.4,FY-1.6,.35),(4.2,2.8,.5),'c2b49e',b=.05);B.box((3.4,FY-.8,6.7),(3.8,1.7,.25),'d8453a',r=(.18,0,0),b=.05);B.ball((5.6,FY-.4,5.6),(.26,.26,.34),'ffe9a8',sub=2,m=1)
for x in(-W/2,W/2):B.box((x,FY+.02,H_/2),(.5,.5,H_),tr,b=.05)
B.box((hx,hy,ATT-.13),(W-.3,Dp-.3,.24),'b98a5a');[B.box((hx-5.9+i*1.07,hy,ATT-.02),(1.0,Dp-.5,.04),['c99a68','bd8d5a','d2a674'][i%3]) for i in range(12)]
put("yard",obj(B,"Дом героя"))
B=MB();rc=['d8453a','c93b32','e05248','bf342c']      # крыша: скаты и площадка
B.box((hx,hy,ATT-.25),(W+1.7,Dp+1.7,.5),tr,b=.08);N_=6;bx,by,tx_,ty_=W/2+.85,Dp/2+.85,4.9,3.7;z0,z1=ATT,DECK-.12
for j in range(N_):
    u0,u1=j/N_,(j+1)/N_;x0,x1=bx+(tx_-bx)*u0,bx+(tx_-bx)*u1;y0,y1=by+(ty_-by)*u0,by+(ty_-by)*u1;za,zb=z0+(z1-z0)*u0,z0+(z1-z0)*u1
    for i in range(12):
        a,b=-1+2*i/12,-1+2*(i+1)/12;c=rc[(i+j*2)%4]
        for s_ in(-1,1):
            P=[(a*x0,s_*y0,za+.10),(b*x0,s_*y0,za+.10),(b*x1,s_*y1,zb),(a*x1,s_*y1,zb)];B.add([(hx+x,hy+y,z) for x,y,z in P],[(0,1,2,3) if s_<0 else (3,2,1,0)],c);B.add([(hx+a*x0,hy+s_*y0,za-.02),(hx+b*x0,hy+s_*y0,za-.02),(hx+b*x0,hy+s_*y0,za+.10),(hx+a*x0,hy+s_*y0,za+.10)],[(0,1,2,3) if s_<0 else (3,2,1,0)],'9c2a22')
            P=[(s_*x0,a*y0,za+.10),(s_*x0,b*y0,za+.10),(s_*x1,b*y1,zb),(s_*x1,a*y1,zb)];B.add([(hx+x,hy+y,z) for x,y,z in P],[(0,1,2,3) if s_>0 else (3,2,1,0)],c)
B.box((hx,hy,DECK-.13),(2*tx_+.3,2*ty_+.3,.26),'b8322a',b=.05)
for i in range(10):
    for j in range(8):B.box((hx-tx_+.49+i*.98,hy-ty_+.46+j*.92,DECK-.012),(.92,.86,.03),rc[(i+j)%4 if (i+j)%2 else 0])
B.box((hx+4.4,hy+3.0,DECK+.6),(1.5,1.5,3.4),'c8765a',b=.05);B.box((hx+4.4,hy+3.0,DECK+2.4),(1.9,1.9,.4),tr,b=.05);B.cone((hx-4.2,hy+3.0,DECK),(hx-4.2,hy+3.0,DECK+4.2),.07,.05,'8d95a3',k=6);[B.box((hx-4.2,hy+3.0,DECK+3.0+i*.45),(1.8-.4*i,.07,.07),'8d95a3') for i in range(3)]
ROOFM=dissolve("крыша",.55,ATT-.5,DECK+4,.35);ROOF=paint(obj(B,"Крыша"),ROOFM);put("roof",ROOF)
PXR=pixels("pxr",[(hx+q.uniform(-7,7),hy+q.uniform(-5.4,5),q.uniform(ATT,DECK+1)) for _ in range(46)],1.1,9)
PXU=pixels("pxu",[(hx+q.choice([-1,1])*q.uniform(3.4,7.4),hy+q.uniform(-5.5,5),q.uniform(ATT-2,ATT+2)) for _ in range(40)],.62,13)
B=MB();LA,LB=Vector((3.2,FY-3.4,0)),Vector((3.2,FY-.2,DECK+1.0))
for sx in(-1,1):B.cone(tuple(LA+Vector((sx*.75,0,0))),tuple(LB+Vector((sx*.75,0,0))),.12,.12,'b98a5a',k=7)
for i in range(13):p=LA.lerp(LB,(i+.6)/13.6);B.cone((p.x-.75,p.y,p.z),(p.x+.75,p.y,p.z),.09,.09,'c99a68',k=6)
put("ladder",obj(B,"Лестница"))
POTS=[]
for i in range(3):
    B=MB();B.cone((0,0,0),(0,0,.62),.30,.42,'c8643a',k=14);B.cone((0,0,.56),(0,0,.70),.47,.47,'d87a4a',k=14);[B.ball((.22*cos(a),.22*sin(a),1.02+.10*(j%2)),(.24,.24,.24),['ff4f5a','ffd23c','ff8aa0','ffffff'][(i+j)%4],sub=2) for j,a in enumerate(np.linspace(0,2*pi,6,endpoint=False))];B.ball((0,0,.85),(.36,.36,.22),'4f9434',sub=2);o=obj(B,"Горшок");o["x"]=xc-1.35+i*1.35;POTS.append(o)
put("yard",POTS);NBM=[];NB=[]
for i,x in enumerate((-50,-34,-18,18,34,50)):
    m=dissolve(f"сосед{i}",1.0,0,16,.25);o=inst(hn[(i*5+1)%6].copy(),(x,hy+1,0),0,1.08,n="Дом соседа");o.data.materials.clear();o.data.materials.append(m);o.data.materials.append(m);NBM.append(m);NB.append(o)
put("nb",NB);PXN=pixels("pxn",[(-50+16*(i%3)+q.uniform(-4,4),hy+q.uniform(-4,3),q.uniform(1,13)) for i in range(48)],1.7,17)
for i in range(18):x=q.choice([-1,1])*q.uniform(10,64);put("yard",inst(tree if i%3 else pine,(x,hy+q.uniform(8,15),0),q.uniform(0,6),q.uniform(1,1.6),n="Дерево"))
for x in(-10.4,10.6):put("yard",inst(tree,(x,hy-9,0),x,1.35,n="Дерево"))
for i in range(40):x=q.uniform(-14,14);put("yard",inst((GRS+FLW)[i%7],(x,q.uniform(hy-19,hy-6.4),0),q.uniform(0,6),q.uniform(.6,.95),n="Трава"))
put("yard",light("POINT","Свет в доме",(xc,hy-1.2,8.0),420,(1,.84,.60),size=.8),light("POINT","Свет в окне",(xc+.6,FY-2.4,6.4),90,(1,.92,.8),size=.6))
GLB=[]
for i in range(6):B=MB();B.box((0,0,0),(q.uniform(2.2,4.4),.05,q.uniform(.10,.30)),['7ff4ff','ff7ad0','ffffff'][i%3],m=1);o=obj(B,f"Помеха{i}","Реквизит");o.location=(xc+q.uniform(-.8,.8),FY+1.1,zc-1.7+i*.72);o.visible_shadow=False;GLB.append(o)
put("glitch",GLB)
JK=[]
for i in range(9):B=MB();k=q.uniform(1.1,1.9);(B.box((0,0,k/2),(k,k,k),['b98a5a','8a5a34'][i%2],b=.06),[B.box((0,-k/2-.02,k/2),(k*.9,.05,.16),'6a4526',r=(0,s_*.78,0)) for s_ in(-1,1)]) if i%3 else (B.cone((0,0,0),(0,0,1.8),.75,.75,'c8643a',k=16),[B.cone((0,0,z),(0,0,z+.14),.79,.79,'4a4f5a',k=16) for z in(.3,1.3)]);o=obj(B,f"Ящик{i}","Реквизит");o["h"]=[-9+i*1.9,-22-4.2*(i*7%5),0.];JK.append(o)
put("junk",JK)
# ================================================================ телефон со стороны
B=MB();o_,i_=rr(13.4,25.6,3.0,8,PX,25.6+.6),rr(12.2,24.2,2.2,8,PX,25.6+.6);n=len(o_);ringXZ(B,o_,i_,-4.2,'1d2030');wall(B,o_,-4.2,2.5,'3a3f58');wall(B,i_,-4.2,8.4,'141726')
g=[(0,'2f86b8'),(.12,'2a6fae'),(.3,'1c4a92'),(.55,'122c6a'),(.8,'0b1a48'),(1,'081236')]
for (a,c),(b,_) in zip(g,g[1:]):z0,z1=2+48.4*a,2+48.4*b;B.box((PX,8.3,(z0+z1)/2),(24.6,.1,z1-z0),c,m=1 if 0 else 0)
[B.ball((PX+q.uniform(-11,11),8.1,q.uniform(24,48)),(.12,.05,.12),'ffffff',sub=1,m=1) for _ in range(46)];B.box((PX,2.2,3.4),(24.4,12.6,3.2),'4f8f5c');B.box((PX,2.0,5.0),(6.0,12.4,.06),'474d63');[B.box((PX,-3.6+i*2.2,5.05),(.25,1.1,.02),'f2ead8') for i in range(6)]
B.ball((PX,-4.25,48.6),(.42,.12,.42),'05060c',sub=2);put("phone",obj(B,"Телефон"))
for sx in(-1,1):
    for j in range(4):put("phone",inst(hn[(j*2+(sx>0))%6],(PX+sx*(6.6+.25*j),-1.4+j*2.7,5),-sx*pi/2*.86,.42,n="Домик"))
for i in range(5):put("phone",inst(TWR[i%4],(PX-9+i*4.5,7.0,3),0,.27+.05*(i%2),n="Высотка"))
o=inst(TOPO.data.copy(),(PX-TX*.36+3.2,6.2-50*.36,5),0,.36,n="Башенка верх");o.data.materials.clear();[o.data.materials.append(m) for m in M.materials()];put("phone",o);put("phone",inst([x for x in GR["town"] if x.name.startswith("Башня низ")][0].data,(PX-TX*.36+3.2,6.2-50*.36,5),0,.36,n="Башенка низ"))
B=MB();heartmesh(B,(PX+9.6,-4.6,20.5),1.25,'ffffff');B.ball((PX+9.6,-4.5,16.6),(1.25,.2,1.05),'ffffff',sub=3,m=1);B.box((PX,-4.5,5.6),(20,.14,.32),'8a90a8');B.box((PX-6.6,-4.6,5.6),(6.8,.14,.36),'ffffff',m=1);B.ball((PX-3.2,-4.7,5.6),(.55,.2,.55),'ffffff',sub=2,m=1);put("phone",obj(B,"Значки телефона"))
B=MB();[sup(B,(PX-14.0,-4.6,33.5-i*5.4),(3.6,2.0,2.35),'f2bf96',2.6,3) for i in range(4)];[B.ball((PX-11.4,-6.1,33.5-i*5.4),(1.05,.35,1.35),'ffe4d6',sub=3) for i in range(4)];B.box((PX,20,30),(210,1,190),'1b2148');[B.ball((PX+x,12,z),(a,7,b),c,sub=4) for x,z,a,b,c in((-46,-6,46,24,'2b3a86'),(40,-10,52,26,'26337a'),(0,-16,60,20,'31429a'),(-40,66,34,26,'3a2f6a'),(46,60,30,22,'33285e'))];[B.box((PX+q.uniform(-60,60),19.2,q.uniform(-20,90)),(1.1,.1,1.1),'ffd24a',r=(0,.785,0),m=1) for _ in range(26)];put("phone",obj(B,"Рука и одеяло"))
o=thumb("сбоку",ridges=False,cuff='3f86d8');o.scale=(4.4,)*3;zd=Vector((.50,-.10,-.86)).normalized();yd=(Vector((0,-1,0))-zd*(Vector((0,-1,0)).dot(zd))).normalized();xd=yd.cross(zd);o.rotation_euler=Matrix((xd,yd,zd)).transposed().to_euler();o.location=(PX+8.2,-7.2,12.0);put("phone",o,light("POINT","Свет экрана",(PX,-22,26),26000,(.70,.84,1),size=6))
# ================================================================ накладка «рука с телефоном»: в осях камеры (x вправо, y вверх, −z вдаль)
camera();CAM=G.cam;DO=4.
def camobj(B,n,z=0,flat=True):
    """меш построен в плоскости XZ лицом к −Y → переносим в оси камеры"""
    o=obj(B,n,"Накладка");o.parent=CAM;o.rotation_euler=(-pi/2,0,0);o.location=(0,0,-DO+z);o.visible_shadow=False;return o
def camtext(t_,x,y,h,c,z=.05,emit=1.2):o=text(t_,(x,y,-DO+z),h,c,"Накладка",(0,0,0),.004,emit=emit);o.parent=CAM;o.visible_shadow=False;return o
HC,HW_,HH_=.24,.74,1.42;OVL={}
def camthumb(n,skin,skin2,nail,cuff,s):
    o=thumb(n,skin,skin2,nail,False,"Накладка",cuff);o.parent=CAM;o.scale=(s,)*3;return o
def thmat(d,tw=0.):
    """палец в осях камеры: d — куда уходит палец (x,y), ноготь к зрителю"""
    zz=Vector((d[0],d[1],-.16)).normalized();yy=(Vector((0,0,1))-zz*zz.z).normalized();xx=yy.cross(zz);return Matrix((xx,yy,zz)).transposed().to_euler()
for who,sk,s2,nl_,cf,bl_ in(("boy",'f2bf96','dd9f78','ffe0d0','3f86d8',('27336e','2f3d82','1f2a5c','4a58a8')),("friend",'f0c49c','d9a47c','ffe6d6','4fa06a',('4a6a58','53765f','3f5c4c','6a8f7a')),("girl",'c98a5e','b0734a','ff5a8a','ff9ac4',('8a4a78','9c568a','7a3f6a','c882b4'))):
    B=MB();o_,i_=rr(.82,1.50,.21,8,0,HC),rr(HW_,HH_,.15,8,0,HC);ringXZ(B,o_,i_,0,'171925');wall(B,o_,0,.16,'2f3346');wall(B,i_,0,.05,'3a3f56');e_=rr(.834,1.514,.222,8,0,HC);ringXZ(B,e_,o_,.012,'5a607a');B.ball((0,-.012,HC+1.33),(.030,.012,.030),'05060c',sub=2)
    st=.13;qq=random.Random(ord(who[0]))
    for i in range(-16,16):
        for j in range(-24,24):
            x,z=(i+.5)*st,(j+.5)*st
            if abs(x)<.80 and abs(z-HC)<1.46:continue
            k=0 if(i%6 in(0,1)) ^ (j%6 in(0,1)) else 1;c=bl_[3] if (i%6==0 or j%6==0) else bl_[(k+(i*j)%2)%3];B.box((x,.12+.018*sin(i*.9+j*.5),z),(st*.99,.05,st*.99),c)
    for i in range(4):sup(B,(-.965,-.045,.92-i*.325),(.215,.115,.142),sk,2.6,3);B.ball((-.815,-.150,.92-i*.325),(.062,.020,.082),nl_,sub=3)
    OVL[who]=[camobj(B,"Рука "+who),camthumb("накладка "+who,sk,s2,nl_,cf,.235)];put("ov",OVL[who])
B=MB();z_=-.03;B.ball((.585,z_,-.18),(.105,.012,.085),'ffffff',sub=3,m=1);B.add([(.53,z_,-.24),(.60,z_,-.26),(.52,z_,-.31)],[(0,1,2)],'ffffff',m=1);B.add([(.53,z_,-.60),(.53,z_,-.46),(.545,z_,-.42),(.60,z_,-.40),(.60,z_,-.34),(.70,z_,-.44),(.60,z_,-.54),(.60,z_,-.48),(.565,z_,-.49)],[tuple(range(9))],'ffffff',m=1);ICO=camobj(B,"Значки");B=MB();heartmesh(B,(.585,z_,.10),.098,'ffffff');HW0=camobj(B,"Сердце белое");B=MB();heartmesh(B,(.585,z_,.10),.118,'ff2f5a');HW1=camobj(B,"Сердце красное");put("ovi",ICO);put("ov0",HW0);put("ov1",HW1,camtext("999К",.585,-.045,.075,'ffffff'));put("ov0",camtext("0",.585,-.045,.08,'ffffff'))
def bar(n,x0,x1,y,h,c,z):
    B=MB();B.box((0,0,0),(1,.012,h),'9aa0b4',b=0);tr_=camobj(B,n+" дорожка",z);tr_.location[0]=(x0+x1)/2;tr_.location[1]=y;tr_.scale=(x1-x0,1,1)
    B=MB();B.box((.5,-.01,0),(1,.012,h*1.25),c,m=1);fl_=camobj(B,n+" полоса",z);fl_.location[0]=x0;fl_.location[1]=y
    B=MB();B.ball((0,-.02,0),(h*1.7,.02,h*1.7),'ffffff',sub=3,m=1);kn=camobj(B,n+" бегунок",z);kn.location[1]=y;return dict(o=[tr_,fl_,kn],x0=x0,x1=x1,y=y)
BR1=bar("Шкала1",-.60,.60,-1.02,.026,'ffffff',.04);BR2=bar("Шкала2",-.86,.86,.985,.046,'ff3f6a',.10);BR3=bar("Шкала3",-.80,.80,-1.04,.04,'ffffff',.04)
D1=[camtext(f"0:0{k}",-.0,1.40,.16,'ffffff') for k in(0,1,2,3,4)];D2=[camtext(str(k),0,1.365,.40,'ffffff' if k>1 else 'ff5a6a',.10,1.6) for k in(0,1,2,3,4)];put("dg",D1,D2);B=MB();B.add([(.27*cos(2*pi*i/40),0,.27*sin(2*pi*i/40)) for i in range(40)],[tuple(range(40))],'0d1128');[B.cone((.285*cos(2*pi*i/48),-.01,.285*sin(2*pi*i/48)),(.285*cos(2*pi*(i+1)/48),-.01,.285*sin(2*pi*(i+1)/48)),.022,.022,'ff3f6a',k=6,m=1) for i in range(48)];BDG=camobj(B,"Кружок счёта",.06);BDG.location[1]=1.38;put("dg",BDG)
B=MB();B.box((0,.05,HC),(2.0,.02,3.6),'ffb23c');[B.box((x,.035,HC),(.20,.01,3.4),'ffc65c',r=(0,.35,0)) for x in(-.6,0,.6)];NX=[camobj(B,"Следующее видео",0)];c_=inst(CS[0],(0,0,0),0,.40,"Накладка","Кот в ленте");c_.parent=CAM;c_.rotation_euler=(-pi/2,0,0);c_.visible_shadow=False;NX.append(c_);tn=camtext("КОТ УПАЛ",0,0,.24,'c0262c',.02,.4);NX.append(tn);put("next",NX)
B=MB();
for i in range(26):a,b=.5+5.2*i/26,.5+5.2*(i+1)/26;B.cone((.34*cos(a),0,.34*sin(a)),(.34*cos(b),0,.34*sin(b)),.045,.045,'ffffff',k=8,m=1)
a=.5;B.add([(.34*cos(a)-.13,-.02,.34*sin(a)+.05),(.34*cos(a)+.13,-.02,.34*sin(a)+.02),(.34*cos(a)+.02,-.02,.34*sin(a)-.17)],[(0,1,2)],'ffffff',m=1);LOOP=camobj(B,"Повтор",.05);LOOP.location[1]=HC;put("loop",LOOP)
VT=camthumb("зрителя",'d99c74','b97c56','f4c3ae',None,.40);put("vth",VT)
# ================================================================ хлопья, огонь, толпы, небо
CF=flakes("conf","conf",110,(-16,16,-30,10,-13,13),3,1,.36);HT=flakes("hearts","heart",64,(-16,16,-32,16,-13,13),3,2,.62);HT2=flakes("hearts2","heart",26,(mx-6,mx+7,-3,4,-8,8),3,4,.34);FL=flames("fire",40)
exA=lambda x,y:(y<-20 and abs(x)<9.5) or (x-TX)**2+(y-50)**2<100
crowd("up",P_up+P_up+P_dn[:3],120,(-14.5,14.5,-34,30),lambda x,y:(x*.3,-60),True,3,exA,1.,1.8)
crowd("look",P_dn+P_up[8:11],96,(-14.5,14.5,-30,32),lambda x,y:(x*.5,160),False,5,lambda x,y:(y<-19 and abs(x)<8.4) or (abs(x+1)<4.2 and y<-7) or (x-TX)**2+(y-50)**2<100,1.,1.9)
crowd("few",P_dn+P_up,60,(-14,14,-100,20),lambda x,y:(x+r.uniform(-9,9),y+r.uniform(-9,9)),False,7,None,1.,2.4);crowd("bcrowd",P_dn,22,(BX-15,BX+15,-22,-8),(BX,30),False,8,None,1.,2.2)
stars("st",(0,0,-20),420,3,640,.02,1.5,(.7,.9,1.2,1.9));NC=tintcloud("ночь",'7f8cc8','4a58a0',.18);cloudring("st",NC,13,4,(260,330),(34,84),(5,9),(-1.45,-.52));cloudring("st",NC,13,6,(260,330),(34,84),(5,9),(.52,1.45))
KL=light("POINT","Экран светит в лицо",(0,120,40),95000,(.62,.80,1),size=20);put("klight",KL);GS=sunto("Зелёный свет",(-.1,-.75,-.62),1.0,(.30,1,.50));put("gs",GS)
ACT=cast_all({})
for n in("hero2","gran2"):
    for o in ACT[n][1]:
        if o.type=='MESH':o.data.materials.clear();[o.data.materials.append(glass('8feaff',.42,1.1)) for _ in range(3)];o.visible_shadow=False
sky(("glass","day"));G.beat=dict(redr=(60/126,.0),morn=(60/118,.0));noshadow("Рябь","Палец","Лучи","Точка","Помеха")
# ================================================================ проигрыватель
def pre(q,x):pass
def yard_static(f0):
    for o in POTS:key3(o,"location",[f0],np.array([[o["x"],FY-.45,wz0+.0]]));key(o,"rotation_euler",1,[f0],[0.])
GONE=[False]
def seg(A_,f0,fr,t,vals):
    """шкала: vals 0..1 по кадрам"""
    vis(A_["o"],f0,True);L=A_["x1"]-A_["x0"];v=np.clip(vals,.004,1);key(A_["o"][1],"scale",0,fr,L*v);key(A_["o"][2],"location",0,fr,A_["x0"]+L*v)
def hook(q,x):
    f0,n,fr,u,t=x.f0,x.n,x.fr,x.u,x.t;st=q["set"];D=q["dur"];nm=q["name"];tn=st in("town","yard");g=lambda k,d=None:q.get(k) if q.get(k) is not None else d;f1=f0+n
    vis(GR["town"],f0,tn);vis(GR["lamps"],f0,tn and st=="town");vis(GR["gar"],f0,False);vis(GR["garx"],f0,st=="town" and bool(g("gar")));vis(GR["st"],f0,st!="cats");vis(GR["yard"],f0,st=="yard" or nm=="Хук")
    for k in("cats","board","stage","hall","phone"):vis(GR[k],f0,st==k)
    cw=g("crowd");vis(GR["up"],f0,cw=="up");vis(GR["look"],f0,cw=="look");vis(GR["few"],f0,cw=="few");vis(GR["bcrowd"],f0,st=="board")
    for k in("ttop","stump","pxt","dlg","saved","rays","share","mic","hat","watch","roof","pxr","pxu","ladder","nb","pxn","glitch","junk","ov","ovi","ov0","ov1","dg","next","loop","vth","conf","hearts","hearts2","fire","arc1","arc2","rip","klight","gs","pxc"):vis(GR[k],f0,False)
    vis(BR1["o"]+BR2["o"]+BR3["o"],f0,False)
    # башня: до/после потери верха
    half=g("half");late=q["f0"]>=HALF_F
    if tn:
        if isinstance(half,(list,tuple)):a,b=half;v=np.clip((t-a)/(b-a),0,1);vis(GR["ttop"]+GR["stump"]+GR["pxt"],f0,True);disanim(TOPM,fr,v);pixanim(PXT,fr,t,[a+(b-a)*i/44*.85 for i in range(44)],14,.75,1.1)
        elif late:vis(GR["stump"],f0,True)
        else:vis(GR["ttop"],f0,True);disanim(TOPM,[f0],0.)
    # лица
    kd=g("kid");kidanim(K1,f0,fr,t,D,kd,bool(kd));vis(GR["klight"],f0,bool(kd));w=g("win")
    for who,K in(("friend",K2),("girl",K3)):
        on=bool(w) and w[0]==who;e,ob=WE[who];vis(ob,f0,on)
        if on:
            _,lc,sc,ro=w;key3(e,"location",[f0],np.array([lc],float));key3(e,"rotation_euler",[f0],np.array([ro],float));[key(e,"scale",i,[f0],[sc]) for i in range(3)];R_=Euler(ro).to_matrix();p=Vector(lc)+R_@Vector((0,1.28*sc,-.12*sc));e_=sm((t-D*.45)/.3)
            kidanim(K,f0,fr,t,D,dict(loc=tuple(p),rot=tuple(ro),sc=sc*.92,sway=.12,m="smile" if who=="girl" else "flat",lid=list(.42-.36*e_),br=list(.8*e_),lz=-.7,lx=-.2 if who=="friend" else .3))
        else:kidanim(K,f0,fr,t,D,None,False)
    # палец за стеклом
    th=g("th");vis([TH],f0,bool(th))
    if th:
        th=th if isinstance(th,list) else [th]*n;L_=np.array([a for a,_,_ in th],float);R_=np.array([b for _,b,_ in th],float);S_=np.array([c for *_,c in th],float);key3(TH,"location",fr,L_);key3(TH,"rotation_euler",fr,R_);[key(TH,"scale",i,fr,S_) for i in range(3)]
        if g("rip") is not None:
            t0=q["rip"];i0=min(n-1,int(t0*30)+4);vis(RIP,f0,True)
            for i,o in enumerate(RIP):w_=t-t0-i*.20;k=np.where((w_>0)&(w_<1.0),6+46*np.clip(w_,0,1)**.7,.0001);key3(o,"location",[f0],np.array([[L_[i0][0],L_[i0][1]-16,L_[i0][2]+3]]));[key(o,"scale",j,fr,k) for j in range(3)]
    # Котоград
    if st=="cats":
        t0=q["cats"][1];T=q["t"]+t;amp=3.0*np.sin(T*1.5)
        for i,o in enumerate(CATS):
            z=o["z"];k=(z/CTOP)**1.6;xs=o["x"]+amp*k+.07*np.sin(T*6+i);key(o,"location",0,fr,CX+xs);key(o,"location",1,fr,o["y"]+.25*np.sin(T*1.7+i*.2)*k);key(o,"rotation_euler",1,fr,.075*np.sin(T*1.5)*(z/CTOP)**.6)
            s_=np.full(n,o["k"])
            if t0:ti=t0+z/CTOP*.70+.04*(i%3);s_=np.where(t>=ti,.0001,o["k"]*(1+.35*np.clip(1-np.abs(t-ti)/.08,0,1)))
            [key(o,"scale",j,fr,s_) for j in range(3)]
        key(FLAG,"location",0,fr,CX+amp);key(FLAG,"location",1,[f0],[0.]);key(FLAG,"location",2,fr,CTOP+.9 if not t0 else np.where(t<t0+.74,CTOP+.9,CTOP+.9-30*np.maximum(0,t-t0-.74)**2));key(FLAG,"rotation_euler",1,fr,.10*np.sin(T*1.5)+(0 if not t0 else 5*np.maximum(0,t-t0-.74)))
        if t0:vis(GR["pxc"],f0,True);pixanim(PXC,fr,t,[t0+i/40*.72 for i in range(40)],15,.85,1.2)
    # площадь
    if g("conf"):vis(GR["conf"],f0,True);flakesanim(CF,fr,t,q["t"],5,26);[key(o,"location",2,fr,((j/3*26-(t+q["t"])*5*(1+.12*j))%26)-13+14) for j,o in enumerate(CF)]
    if g("hearts"):
        A_=HT if q["hearts"]==1 else HT2;vis(A_,f0,True);H=26 if A_ is HT else 16;z_=14 if A_ is HT else 7.5;[key(o,"location",2,fr,((j/3*H-(t+q["t"])*(4.4 if A_ is HT else 2.6)*(1+.1*j))%H)-H/2+z_) for j,o in enumerate(A_)];[key(o,"location",0,fr,.7*np.sin(t*1.7+j*2)) for j,o in enumerate(A_)]
        if q["hearts"]==2:vis(GR["hat"],f0,True);e=np.clip(t/.80,0,1);key3(HH,"location",fr,np.stack([mx+1.2+1.0*np.sin(t*4)*(1-e),-.15+0*t,13-5.55*e+.10*np.sin(np.maximum(0,t-.8)*22)*np.exp(-7*np.maximum(0,t-.8))],1));key(HH,"rotation_euler",1,fr,.6*np.sin(t*5)*(1-e))
    if g("fire"):org,dr,ln,sz=q["fire"];vis(GR["fire"],f0,True);flamesanim(FL,fr,t,org,dr,ln,sz,2.3,np.clip((t-(.20 if nm=="Гена огонь" else -1))/.12,0,1))
    if g("mic") or st=="stage":vis(GR["mic"],f0,True);key3(MIC,"location",[f0],np.array([q["mic"] if g("mic") else (mx+.85,-1.75,0)],float))
    # табло
    if g("inf"):
        v=q["inf"];ph=v[0]*t+(0 if len(v)<2 else (v[1]-v[0])*t*t/(2*D))+.8*q["t"]
        for i,o in enumerate(KN):s_=ph-i*.075*(1 if len(v)<2 else 1+.8*t.mean());p=np.array([lem(a) for a in s_]);key3(o,"location",fr,np.stack([BX+p[:,0],-1.9+0*t,14.2+p[:,1]],1))
    if g("dlg") is not None:vis(GR["dlg"],f0,True);w_=np.maximum(0,t-q["dlg"]);k=1.16*np.where(t<q["dlg"],.0001,1-np.exp(-9*w_)*np.cos(w_*20));[key(DLG,"scale",i,fr,np.maximum(.0001,k)) for i in range(3)]
    if g("arc"):
        k=q["arc"];vis(GR[f"arc{k}"],f0,True);N=len(ARC[k])
        for i,o in enumerate(ARC[k]):e=sm(t/(D*.95));s_=np.where(e>=i/(N-1)-.02,1.,.0001)*(.55+.9*i/N if k==1 else .5+.8*i/N);[key(o,"scale",j,fr,s_) for j in range(3)]
    if g("watch"):vis(GR["watch"],f0,True);b=(HX,0) if st=="hall" else (0,-26);key3(WE_,"location",fr,np.stack([b[0]-.75+0*t,b[1]-2.05+0*t,4.62+.02*np.sin(t*7.5)-(0 if q["watch"]==1 else .92*sm((t-.78)/.32))],1));key(WE_,"rotation_euler",1,fr,.05*np.sin(t*5))
    if g("junk"):
        vis(JK,f0,True)
        for i,o in enumerate(JK):h=o["h"];key3(o,"location",fr,np.stack([h[0]+(5+i%3)*t*t,h[1]+0*t,.25*np.abs(np.sin(t*9+i))],1));key(o,"rotation_euler",2,fr,.8*t*(-1)**i);key(o,"rotation_euler",1,fr,.25*np.sin(t*8+i))
    # двор
    if st=="yard" or nm=="Хук":
        yard_static(f0);vis(GR["nb"],f0,True);rf=g("roof");vis(GR["roof"],f0,not rf or isinstance(rf,(list,tuple)))
        if g("slab"):
            vis(GR["pxn"],f0,True)
            for i in range(3):disanim(NBM[i],fr,np.clip((t-.10-.38*i)/.55,0,1))
            pixanim(PXN,fr,t,[.12+.38*(i%3)+.5*r.random() for i in range(48)],13,.8,1.4);GONE[0]=True
        elif GONE[0]:vis(NB[:3],f0,False)
        for i in range(3,6) if g("slab") else range(6):disanim(NBM[i],[f0],0.)
        if isinstance(rf,(list,tuple)):a,b=rf;disanim(ROOFM,fr,np.clip((t-a)/(b-a),0,1));vis(GR["pxr"],f0,True);pixanim(PXR,fr,t,[a+(b-a)*r.random()*.95 for _ in PXR],9,.8,1.1)
        elif not rf:disanim(ROOFM,[f0],0.)
        if g("ladder") or st=="yard" and not rf:vis(GR["ladder"],f0,nm in("Залез на крышу","Станцевал","Палец остановился","Первая копия","Пропала крыша"))
        if g("pots"):
            for i,o in enumerate(POTS):w_=np.maximum(0,t-.10-.10*(2-i));xs=o["x"]+3.2*w_*w_;fl=np.maximum(0,xs-(wx1+.6));key3(o,"location",fr,np.stack([xs,FY-.45+0*t,wz0-np.where(fl>0,14*np.maximum(0,(xs-(wx1+.6)))**1.2,0)],1));key(o,"rotation_euler",1,fr,.35*np.sin(w_*9)+1.6*fl)
        if g("rise"):vis(GR["pxu"],f0,True);pixanim(PXU,fr,t,[.15+3.7*i/40 for i in range(40)],8,1.0,.5)
        elif rf==1 and nm!="Мама мигнула":vis(GR["pxu"],f0,True);pixanim(PXU,fr,t,[.1+(D-.2)*i/40*1.0 if i%3==0 else 99 for i in range(40)],7,1.0,.5)
        if g("blinkm"):
            ob=ACT["mama"][1];F_=[(0,1),(.30,0),(.37,1),(.47,0),(.62,1),(.70,0),(.94,1),(1.0,0),(1.07,1)];T0=q["voend"]-.62
            for a,on in F_:fa=f0+int(round((0 if a==0 else T0+a)*30));vis(ob,fa,on);vis(GLB[::2] if int(a*50)%2 else GLB[1::2],fa,False);vis(GLB if a else [],fa,not on)
    if g("saved") is not None or g("glowsky"):
        gs=np.array(q["glowsky"],float);vis(GR["rays"]+GR["gs"],f0,True);k=.35+.65*gs;[key(RAYS,"scale",i,fr,np.maximum(.0001,k*sm(t/.4+(1 if g("saved") is not None else 0)))) for i in range(3)];key(RAYS,"rotation_euler",1,fr,.12*(q["t"]+t));key(GS.data,"energy",0,fr,1.9*gs)
        if g("saved") is not None:vis(GR["saved"],f0,True);w_=np.maximum(0,t-q["saved"]);k=1.66*np.where(t<q["saved"],.0001,1+.6*np.exp(-11*w_)*np.cos(w_*17));[key(SV,"scale",i,fr,np.maximum(.0001,k)) for i in range(3)]
    if g("share"):
        t0=q["share"];vis(GR["share"],f0,True);w_=t-t0;k=np.where(w_<0,1+.03*np.sin(t*9),1-.22*np.exp(-9*np.maximum(0,w_))*np.cos(np.maximum(0,w_)*18));[key(SHI,"scale",i,fr,k) for i in range(3)];vis(RIP,f0,True)
        for i,o in enumerate(RIP):w2=w_-i*.16;k=np.where((w2>0)&(w2<1.1),15+75*np.clip(w2,0,1.1)**.7,.0001);key3(o,"location",[f0],np.array([[SI[0],SI[1]-2,SI[2]]],float));[key(o,"scale",j,fr,k) for j in range(3)]
    # накладка с телефоном
    ov=g("ov")
    if ov:
        who,a,b=ov[:3];ts=ov[3] if len(ov)>3 else None;hand,tb=OVL[who];vis([hand,tb],f0,True);vis(GR["ovi"],f0,True);vis(GR["ov1"] if g("love") else GR["ov0"],f0,True);sw=np.zeros(n) if ts is None else sm((t-ts)/.20);sl_=np.zeros(n) if ts is None else sm((t-ts-.03)/.24)
        bx_,by_=.545+.012*np.sin(t*2.1),-1.02+.02*np.sin(t*2.7);back=np.zeros(n) if ts is None else sm((t-ts-.26)/.22);pr=np.zeros(n) if ts is None else sm((t-ts+.22)/.18);mv=1.25*(sw-back);key3(tb,"location",fr,np.stack([bx_-.20*pr*(1-back)-.10*mv,by_+.10*pr+mv,-DO+.20+0*t],1));e0=thmat((.44,-.90));key3(tb,"rotation_euler",[f0],np.array([list(e0)]))
        vv=a+(b-a)*np.clip(t/(D if ts is None else ts),0,1);seg(BR1,f0,fr,t,vv);key(BR1["o"][0],"location",1,fr,BR1["y"]+0*t)
        if ts is not None:
            vis(NX,f0,True);yy=-3.75*(1-sl_);key(NX[0],"location",1,fr,yy);key(NX[0],"location",2,[f0],[-DO-.62]);key3(NX[1],"location",fr,np.stack([0*t,-.70+yy+HC,-DO-.60+0*t],1));key3(NX[2],"location",fr,np.stack([0*t,1.06+yy+HC,-DO-.55+0*t],1));x.l[:,2]-=9.4*sl_
        if g("cnt4"):
            vis(D1,f0,False)
            for k in range(5):
                a_=(4-k);ta=a_*1.0;tb_=ta+1.0
                if ts is not None and ts<ta:continue
                if k==0:ta=3.97
                if ta<D:vis([D1[k]],f0+int(round(ta*30)),True)
                te=min(tb_ if k>0 else 99,D) if ts is None else min(tb_,ts+.05)
                if k==1 and ts is None:te=3.97
                if te<D:vis([D1[k]],f0+int(round(te*30)),False)
    if g("loop"):vis(GR["loop"],f0,True);k=np.clip(t/.12,0,1)*np.clip((.62-t)/.15,.0001,1);[key(LOOP,"scale",i,fr,np.maximum(.0001,k)) for i in range(3)];key(LOOP,"rotation_euler",0,[f0],[-pi/2]);key(LOOP,"rotation_euler",2,fr,-5*t)
    if g("bar3"):a,b=q["bar3"];seg(BR3,f0,fr,t,a+(b-a)*u)
    # палец зрителя, шкала и счёт в финале
    vt=g("vth")
    if vt:
        vis(GR["vth"],f0,True);lf=32./x.lens;e=sm((t-vt)/.55) if vt>0 else np.ones(n);dn=g("vbar")==-2;wob=(.05*np.sin(t*5.1)+.10*np.maximum(0,np.sin(t*1.55-.6))) if dn else .03*np.sin(t*4.2);key3(VT,"location",fr,np.stack([(1.25-.71*e)*lf+.02*np.sin(t*3),(-3.0+2.16*e+wob)*lf,-DO+.45+0*t],1));key3(VT,"rotation_euler",[f0],np.array([list(thmat((.30,-.95)))]));[key(VT,"scale",i,fr,.40*lf) for i in range(3)]
    vb=g("vbar")
    if vb:
        vis(D2,f0,False);vis([BDG],f0,not(vb>0));(vis([BDG],f0+int(round(vb*30)),True) if vb>0 else None)
        if vb==-2:
            seg(BR2,f0,fr,t,np.clip(t/(D-.06),0,1))
            for k in(4,3,2,1):ta=4-k;vis([D2[k]],f0+int(ta*30),True);(vis([D2[k]],f0+int((ta+1)*30),False) if ta+1<D-.05 else None);w_=t-ta;s_=np.where((w_>=0)&(w_<1.02),1+.55*np.exp(-10*np.maximum(0,w_)),1);[key(D2[k],"scale",i,fr,s_) for i in range(3)]
        else:
            t0=vb if vb>0 else 0;seg(BR2,f0,fr,t,np.full(n,.004));fa=f0+int(round(t0*30))
            if t0>0:vis(BR2["o"],f0,False);vis(BR2["o"],fa,True)
            vis([D2[4]],fa,True);[key(D2[4],"scale",i,fr,1+(.8*np.exp(-9*np.maximum(0,t-t0)) if t0>0 else 0*t)) for i in range(3)]
HALF_F=[s for s in SH if s["name"]=="Со второй половины"][0]["f0"]
play(hook,pre)
save("Town-E09",12)
