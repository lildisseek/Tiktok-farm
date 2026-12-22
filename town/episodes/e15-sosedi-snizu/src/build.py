"""«В этом городе» 15 «Соседи снизу»: ночная площадь, под ней в разрезе комната великана-крота со шваброй → Town-E15.blend"""
import sys
sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep15")
from kit import *
from world import *
import models as M,beasts as X_
SH=init("/home/claude/ep15",15);r=random.Random(15);q=random.Random(7)
hv,hn=houses();tree,pine,GRS,FLW=greens();P_up,P_dn=people();DIM=G.E["DIM"]
K_=lambda P:(lambda n,c,D:X_.beast(n,c,D,P))
ACT=cast_all(dict(krot=K_(X_.KROT),dog=M.dog));camera();G.cam.data.clip_end=2600;sky(("night","day"))
G.beat=dict(shuf=(60/114.2,.030),love=(60/127.8,.12),stomp=(60/157.9,.096),cwalk=(60/101.,2.07),beat=(60/139.,.01))
# ================================================================ площадь
GRC=['8f7fae','8676a6','9a8ab8','7d6d9c','a294c0','8a7eb0']
def tiles(B,x0,x1,y0,y1,s=4.,z=0.):
    for i in range(int((x1-x0)/s)):
        for j in range(int((y1-y0)/s)):B.box((x0+(i+.5)*s,y0+(j+.5)*s,z-.15),(s-.12,s-.12,.42),q.choice(GRC),b=.05)
B=MB();N=60;B.add([(900*cos(2*pi*i/N),900*sin(2*pi*i/N),-.16) for i in range(N)],[tuple(range(N))],'5a6a58');B.box((0,-7,-.12),(272,92,.2),'5c4e78');tiles(B,-132,132,-52,28);put("up",obj(B,"Площадь"))
B=MB();B.box((0,(YC+70)/2,-.40),(300,70-YC,.5),'5c4e78');tiles(B,-132,132,YC,30);put("cut",obj(B,"Площадь в разрезе"))
def hou(x,y,rz=0,s_=1.,k=0):o=inst(hn[k%6],(x,y,0),rz,s_,n="Дом");put("lit",o);o2=inst(hv[k%6],(x,y,0),rz,s_,n="Дом тёмный");put("unlit",o2)
for i in range(29):
    x=-134+i*9.6
    if abs(x-TX)<8:continue
    hou(x,30,0,1.12,i*3+1)
for i in range(20):hou(-150+i*15.8,48,0,1.6,i*5+2)
for sx in(-1,1):
    for i in range(6):hou(sx*146,-40+i*13,-sx*.5*pi,1.25,i*2+(sx>0))
for i in range(14):x=q.choice([-1,1])*q.uniform(40,128);y=q.uniform(14,22);put("town",inst(q.choice([tree,pine]),(x,y,0),i,q.uniform(1.1,1.6),n="Дерево"))
B=MB();LMP=[(x,18.) for x in(-122,-98,-50,-26,26,50,98,122)]+[(x,-3.) for x in(-104,-46,46,104)]
for x,y in LMP:B.cone((x,y,0),(x,y,.6),.55,.45,'2a3050',k=10);B.cone((x,y,.4),(x,y,8.8),.20,.15,'2a3050',k=8);B.cone((x,y,9.95),(x,y,10.6),.75,.06,'2a3050',k=4)
put("town",obj(B,"Фонари"));B=MB();[B.box((x,y,9.4),(.8,.8,1.1),'ffe2a0',b=.1,m=1) for x,y in LMP];put("glow",obj(B,"Свет фонарей"))
for i,(p0,p1) in enumerate((((-60,24,16),(-22,24,17)),((22,24,17),(60,24,16)),((-104,24,16),(-60,24,16)),((60,24,16),(104,24,16)))):garland("glow",p0,p1,4,25,1.4,wire='2a3050')
# башня с часами
B=MB();B.box((TX,TY+4,16),(13,10,32),'c98a6a',b=.1);B.box((TX,TY+3.6,1.2),(14,11,2.4),'8a6a74',b=.1);B.box((TX,TY+3.6,24),(14,11,.7),'fff0d8',b=.1);B.box((TX,TY+3.6,37),(14.4,11.4,.9),'fff0d8',b=.1);B.box((TX,TY+4,30.5),(12.6,9.6,13),'d89a76',b=.1);B.cone((TX,TY+4,37.4),(TX,TY+4,50),10,.2,'4a5ea8',k=4);B.cone((TX,TY+4,50),(TX,TY+4,54),.25,.1,'ffcf45',k=6);B.ball((TX,TY+4,54),(.8,.8,.8),'ffcf45',sub=2)
for z in(8,15):
    for x in(-3.6,0,3.6):B.box((TX+x,TY-1.05,z),(1.9,.2,3.2),'fff0d8',b=.03);B.box((TX+x,TY-1.16,z),(1.5,.16,2.7),'2c3a66')
B.box((TX,TY-1.1,2.8),(4.2,.4,5.6),'5a3a4a',b=.06);put("town",obj(B,"Башня"));CZ,CR,CY=30.6,5.3,TY-1.0;B=MB();B.cone((TX,CY+.2,CZ),(TX,CY-.5,CZ),CR*1.10,CR*1.06,'c98a1e',k=48);[B.cone((TX+CR*1.02*cos(2*pi*i/48),CY-.55,CZ+CR*1.02*sin(2*pi*i/48)),(TX+CR*1.02*cos(2*pi*(i+1)/48),CY-.55,CZ+CR*1.02*sin(2*pi*(i+1)/48)),.30,.30,'ffcf45',k=8,sm=True) for i in range(48)];put("town",obj(B,"Обод часов"));B=MB();B.cone((TX,CY-.42,CZ),(TX,CY-.62,CZ),CR*.98,CR*.98,'fff2cc',k=48,m=1);put("glow",obj(B,"Циферблат"));B=MB();B.cone((TX,CY-.40,CZ),(TX,CY-.60,CZ),CR*.98,CR*.98,'8a86a0',k=48);put("noglow",obj(B,"Циферблат тёмный"));B=MB()
for i in range(12):a=pi/2-2*pi*i/12;k=1.35 if i%3==0 else .8;B.box((TX+CR*.82*cos(a),CY-.70,CZ+CR*.82*sin(a)),(.34*k,.12,.80*k),'c9302a' if i==0 else '2a2f45',r=(0,pi/2-a,0))
put("town",obj(B,"Деления"));HND=[]
for L,wd,c_ in((.50,.13,'2a2f45'),(.80,.085,'c9302a')):e=empty("Стрелка",(TX,CY-.80,CZ));B=MB();B.box((0,0,CR*L/2-.2),(CR*wd,.16,CR*L),c_,b=.03);B.cone((0,.1,0),(0,-.14,0),CR*.09,CR*.09,c_,k=16);o=obj(B,"Стрелка часов");o.parent=e;HND.append(e);put("town",o)
CLK=text("ТИХИЙ ЧАС",(TX,CY-.35,22.2),1.5,'fff0d8',ex=.05);put("town",CLK)
# свет площади
lamp("sql","POINT","Тёплый ключ",(-34,-58,46),62000,(1,.82,.60),size=9.,sh=False);lamp("sql","POINT","Тёплый люди",(16,-52,20),13500,(1,.86,.68),size=5.);lamp("sql","POINT","Холодный сбоку",(48,-26,40),26000,(.62,.74,1),size=8.);lamp("sql","POINT","Свет башни",(TX-10,TY-26,22),12000,(1,.84,.62),size=5.)
for x in(GX,WX,SX):lamp("sql","POINT","Свет сценки",(x-12,-40,26),21000,(1,.85,.66),size=6.);lamp("sql","POINT","Свет сценки 2",(x+16,-22,20),8000,(.70,.80,1),size=5.)
lamp("dkl","POINT","Луна",(-22,-46,40),17000,(.55,.66,1),size=9.)
CL=clouds(1);[bpy.data.objects.remove(o) for o in CL];ncl=tintcloud("ночь",'8ea2d0','5a6aa8',.12);cloudring("sky",ncl,26,5,(330,520),(70,240),(10,22));stars("sky",(0,0,0),240,8,800,.10,1.5,(1.0,1.3,1.8,2.6))
# ================================================================ разрез земли и комната
def soil():
    B=MB();CC=[(0,-3,'7a5a44'),(-3,-9,'6a4a38'),(-9,-24,'7a543c'),(-24,-44,'664632'),(-44,-64,'5a3c2e'),(-64,-120,'4a3026')]
    for z1,z0,c in CC:
        for sx in(-1,1):
            x0,x1=RW+1.6,260;n=9
            for i in range(n):a,b=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n;B.box((sx*(a+b)/2,YC+20+q.uniform(-.25,.25),(z0+z1)/2),(b-a+.1,40,z1-z0+.1),c)
        if z0>=ZC-1.01 or z1<=ZF-.9:
            for i in range(14):a=-RW-2+(2*RW+4)*i/14;w=(2*RW+4)/14;B.box((a+w/2,YC+20+q.uniform(-.25,.25),(max(z0,-7.4) if z0>-30 else z0)/2+z1/2),(w+.1,40,z1-(max(z0,-7.4) if z0>-30 else z0)+.1),c)
    B.box((0,YC+20,-92),(2*RW+6,40,56),'4a3026')
    for i in range(150):
        x=q.choice([-1,1])*q.uniform(RW+4,170);z=q.uniform(-100,-2.5);s_=q.uniform(.7,2.6);B.ball((x,YC-.1,z),(s_,.8,s_*q.uniform(.6,.9)),q.choice(['8d8578','a39a8a','6f685e','8a6248']),sub=2,sm=False)
    for i in range(26):x=q.uniform(-RW,RW);s_=q.uniform(.5,1.1);B.ball((x,YC-.1,q.uniform(-6.4,-2.2)),(s_,.6,s_*.75),q.choice(['8d8578','a39a8a','6f685e']),sub=2,sm=False)
    for sx in(-1,1):                                                            # корни, кости, труба
        for k in range(5):
            x=sx*(RW+12+k*17);P=[(x,YC-.3,0)]
            for j in range(6):P.append((P[-1][0]+q.uniform(-2.2,2.2),YC-.35,P[-1][2]-q.uniform(1.6,3.4)))
            [B.cone(P[j],P[j+1],.42-.06*j,.36-.06*j,'9a6a44',k=6) for j in range(6)]
    for x,z,a in((66,-30,.4),(-70,-46,-.5),(82,-62,.1)):
        B.box((x,YC-.5,z),(5.4,.8,.9),'f2ead8',r=(0,a,0),b=.2)
        for s1 in(-1,1):
            for s2 in(-1,1):B.ball((x+s1*2.8*cos(a)+s2*.45*sin(a),YC-.5,z-s1*2.8*sin(a)+s2*.45*cos(a)),(.72,.5,.72),'f2ead8',sub=2)
    B.cone((-58,YC-.8,0),(-58,YC-.8,-26),1.5,1.5,'7fa0b4',k=14,sm=True);B.cone((-58,YC-.8,-26),(-RW-1,YC-.8,-26),1.5,1.5,'7fa0b4',k=14,sm=True);[B.cone((-58,YC-.8,z),(-58,YC-.8,z-1.2),1.9,1.9,'5f8094',k=14) for z in(-8,-20)];B.ball((-58,YC-.8,-26),(1.7,1.7,1.7),'5f8094',sub=2);return B
put("soil",obj(soil(),"Земля в разрезе"))
B=MB();W1,W2='5f9a8a','548c7e'
for i in range(23):x=-RW+(i+.5)*4;B.box((x,YB+.3,(ZC+ZF)/2),(4.02,.6,ZC-ZF),[W1,W2][i%2])
for i in range(23):
    for j in range(9):x=-RW+(i+.5)*4;z=ZF+6+j*5.6+(i%2)*2.8;B.ball((x,YB-.05,z),(.55,.12,.55),['f4d27c','ffb4c4'][(i+j)%2],sub=1)
for sx in(-1,1):B.box((sx*(RW+.6),(YC+YB)/2,(ZC+ZF)/2),(1.2,YB-YC,ZC-ZF+2),'4a7e70');B.box((sx*(RW+.6),YC-.2,(ZC+ZF)/2),(2.0,1.0,ZC-ZF+2.4),'c98a52',b=.1)
B.box((0,(YC+YB)/2,ZC+.35),(2*RW+2,YB-YC,.7),'a8703c');[B.box((x,(YC+YB)/2,ZC-.35),(1.3,YB-YC,1.1),'8a5630',b=.06) for x in range(-40,41,10)];B.box((0,YC-.2,ZC+.2),(2*RW+3.2,1.,1.6),'c98a52',b=.1);B.box((0,YB-.2,ZF+1.4),(2*RW,.8,2.8),'c98a52',b=.08)
for i in range(16):B.box((-RW+(i+.5)*5.75,(YC+YB)/2,ZF-.4),(5.65,YB-YC,.8),['b9783f','a8693a','c4854a'][i%3],b=.03)
B.box((0,YC-.2,ZF-.5),(2*RW+3.2,1.,1.8),'8a5630',b=.1)
for k,c in enumerate(('c8434c','f4d27c','3f8f8a','f4d27c','c8434c')):rr=24-4.4*k;B.cone((0,-8,ZF),(0,-8,ZF+.10+.05*k),rr,rr*.999,c,k=56)
put("room",obj(B,"Комната соседа"));B=MB();AX=31                                         # кресло, торшер, стол с магнитофоном, полка, портреты
B.box((AX,6,ZF+6),(17,15,7),'d8783c',b=.9);B.box((AX,13,ZF+15),(17,4.6,19),'c8682e',b=1.);[B.box((AX+sx*9.4,5.4,ZF+9),(4,14.5,11),'c8682e',b=1.1) for sx in(-1,1)];B.box((AX,4.6,ZF+10.4),(14,12,2.4),'f0a060',b=.7);B.ball((AX-3,9.4,ZF+15.5),(4.2,1.6,3.8),'3f8f8a',sub=3)
B.cone((-37,10,ZF),(-37,10,ZF+1),4,3.6,'5a3a4a',k=20);B.cone((-37,10,ZF+1),(-37,10,ZF+31),.5,.5,'5a3a4a',k=10)
B.box((-24,13,ZF+9),(15,9,1.2),'8a5630',b=.1);[B.box((-24+sx*6.4,13+sy*3.4,ZF+4.4),(1.1,1.1,8.8),'6a4024') for sx in(-1,1) for sy in(-1,1)];B.box((-24,12,ZF+13.2),(12.5,5,7),'2a2f45',b=.4);[B.cone((-24+sx*3.9,9.6,ZF+13),(-24+sx*3.9,9.2,ZF+13),2.3,2.3,'8d95a3',k=26) for sx in(-1,1)];[B.cone((-24+sx*3.9,9.3,ZF+13),(-24+sx*3.9,8.9,ZF+13),1.5,.9,'4a5266',k=26) for sx in(-1,1)];B.box((-24,9.4,ZF+15.2),(3.0,.3,1.2),'5fd0ff',m=1);B.cone((-28.6,12,ZF+17.2),(-28.6,12,ZF+17.4),.2,.2,'c4ccd6',k=6);B.box((-24,12,ZF+17.8),(9,.9,.7),'8d95a3',b=.2);[B.box((-24+sx*4.2,12,ZF+17.2),(.8,.8,1.4),'8d95a3') for sx in(-1,1)]
for x,z,w,h,c in((-9,ZF+36,13,15,'ffe2b0'),(9,ZF+38,11,11,'bfe3f2')):B.box((x,YB-.5,z),(w+1.6,.7,h+1.6),'c98a1e',b=.15);B.box((x,YB-.9,z),(w,.3,h),c)
B.ball((-9,YB-1.2,ZF+38),(3.2,.4,3.4),'7c6886',sub=3);B.ball((-9,YB-1.6,ZF+37.4),(1.0,.3,1.0),'ff7a90',sub=2);[B.ball((-9+sx*1.3,YB-1.6,ZF+39.4),(.8,.2,.8),'ffffff',sub=2) for sx in(-1,1)];[B.ball((-9+sx*1.3,YB-1.8,ZF+39.3),(.35,.1,.35),'2a1a24',sub=1) for sx in(-1,1)];B.box((-9,YB-1.2,ZF+32),(7,.3,4),'c8434c')
B.cone((9,YB-1.2,ZF+35.6),(9,YB-1.2,ZF+37.6),1.6,1.0,'ffcf45',k=16);B.cone((9,YB-1.2,ZF+37.6),(9,YB-1.2,ZF+41.4),1.0,2.6,'ffcf45',k=16)
B.box((26,YB-2,ZF+37),(16,4,.9),'8a5630',b=.1);[B.box((20+i*2.2,YB-2,ZF+40+(i%3)*.4),(1.5,3,5.2+(i%3)*.8),['c8434c','3f8f8a','f4d27c','7a5aa8','5fa8e8'][i%5],b=.06) for i in range(5)]
put("room",obj(B,"Мебель соседа"),text("1 МЕСТО",(9,YB-1.4,ZF+33.6),1.7,'2a2f45',ex=.02),text("ТАНЦЫ 1986",(-9,YB-1.4,ZF+31.6),1.2,'fff4e0',ex=.02));B=MB();B.cone((-37,10,ZF+27),(-37,10,ZF+36),7,4.2,'ffd890',k=26,m=1);put("room",obj(B,"Абажур"));B=MB();B.cone((0,-6,ZC-.6),(0,-6,ZC-6),.25,.25,'5a3a4a',k=6);B.cone((0,-6,ZC-6),(0,-6,ZC-8.5),1.,5.,'c8434c',k=24)
lamp("room","POINT","Торшер",(-34,2,ZF+33),26000,(1,.74,.44),size=5.);lamp("room","POINT","Свет комнаты",(14,-54,ZF+34),40000,(1,.84,.64),size=8.);lamp("room","POINT","Свет комнаты сзади",(20,10,ZC-6),15000,(1,.70,.50),size=5.);lamp("room","POINT","Холодный край",(-44,-40,ZF+20),13000,(.60,.78,1),size=6.)
# швабра соседа: начало координат — правая кисть, ось вверх
MOP=empty("Швабра",(0,0,0),"Реквизит");B=MB();LT,LB=13.,27.;B.cone((0,0,-LB),(0,0,LT),.62,.62,'d99a52',k=14,sm=True);B.ball((0,0,LT),(.66,.66,.5),'c98a40',sub=2);B.cone((0,0,-LB-1.8),(0,0,-LB+.4),2.5,1.5,'c8434c',k=18)
for i in range(46):a=q.uniform(0,2*pi);k=q.uniform(.4,2.3);z=-LB-1.4;p=(k*cos(a),k*sin(a),z);e=(k*1.7*cos(a)+q.uniform(-.5,.5),k*1.7*sin(a)+q.uniform(-.5,.5),z-q.uniform(4.6,6.6));B.cone(p,e,.42,.26,q.choice(['f7f3ea','ffffff','e6e0d2','d8e6f0']),k=6)
o=obj(B,"Швабра соседа","Реквизит");o.parent=MOP;put("mop",o)
DST=pixels("dust",[(KX+q.uniform(-3,3),KY-6+q.uniform(-3,3),ZC-1.2) for _ in range(40)],1.0,60,['b8a488','9a8468','7e6a52','c9b8a0']);RNG=[]
for i in range(9):
    B=MB();n=40
    for k in range(n):a,b=2*pi*k/n,2*pi*(k+1)/n;B.cone((cos(a),sin(a),0),(cos(b),sin(b),0),.055,.055,'fff2c8',k=5,m=1)
    o=obj(B,"Волна","Реквизит");o.visible_shadow=False;RNG.append(o)
put("ring",RNG);BMP=empty("Бугор",(0,0,0));B=MB()
for i in range(3):
    for j in range(3):B.box(((i-1)*3.4,(j-1)*3.4,-.6-.5*(abs(i-1)+abs(j-1))),(3.2,3.2,1.6),q.choice(GRC),r=((j-1)*-.30,(i-1)*.30,0),b=.1)
o=obj(B,"Плитки бугром");o.parent=BMP;put("bump",o)
# ================================================================ гараж
GAR=empty("Гараж",(GX,GY,0));B=MB();B.box((0,0,5),(15,13,10),'e8a04a',b=.12);B.box((0,-.2,10.4),(16.4,14.6,1.),'c8434c',b=.1);[B.box((-6.6+i*2.2,-.2,11.0),(.5,14.4,.4),'a83440') for i in range(7)];B.box((0,-6.55,4.2),(10.4,.3,8.4),'fff4e0',b=.06);[B.box((0,-6.75,.9+i*1.55),(9.6,.2,1.4),'5fa8e8',b=.05) for i in range(5)];B.box((0,-6.95,1.6),(1.6,.2,.4),'2a2f45',b=.05);B.box((0,-6.9,9.2),(9,.4,1.5),'2a2f45',b=.06);o=obj(B,"Гараж дяди Гены");o.parent=GAR;t_=text("ГАРАЖ",(0,-7.14,9.2),1.25,'ffcf45',ex=.02);t_.parent=GAR;B=MB()
for sx in(-1,1):B.box((sx*3.6,-7.1,4.6),(7.6,.12,.7),'e8463c',r=(0,sx*.10,0));B.ball((sx*1.1,-7.3,5.1),(1.15,.35,.75),'e8463c',sub=2,r=(0,sx*.4,0));B.box((sx*.6,-7.25,3.5),(.6,.1,2.2),'e8463c',r=(0,sx*.25,0))
B.ball((0,-7.4,5.0),(.5,.4,.5),'ffcf45',sub=2);rb=obj(B,"Лента");rb.parent=GAR;put("gar",o,t_,rb);B=MB();B.box((GX,GY,.08),(16.6,14.2,.12),'6a5a4a');[B.box((GX+q.uniform(-7,7),GY+q.uniform(-6,6),.2),(q.uniform(.5,1.4),q.uniform(.4,1.),.3),q.choice(['8a7a6a','a89a88']),r=(0,0,q.uniform(0,3))) for _ in range(22)];put("garx",obj(B,"След гаража"));B=MB();X_.star5(B,(0,0,0),1.,'ffffff',None,.2,m=1);STR=obj(B,"Блик","Реквизит");STR.visible_shadow=False;put("star",STR)
# ================================================================ табличка «ТИШЕ»
B=MB();x,y=SX,SY;B.box((x,y,1.0),(13,6,2.0),'8d95a3',b=.15);B.box((x,y,2.4),(10.6,4.6,1.0),'a8b0bc',b=.12);[B.cone((x+sx*4.2,y,2.6),(x+sx*4.2,y,13.4),.36,.32,'5a4636',k=10) for sx in(-1,1)];put("sgn",obj(B,"Постамент"),text("40 ЛЕТ ТИШИНЫ",(x,y-3.05,1.05),1.05,'2a2f45',ex=.02));PLT=empty("Доска",(x,y-.4,10.2));B=MB();B.box((0,0,0),(12.4,.5,6.0),'fff4e0',b=.15);[B.box((0,sy*.28,sz*2.8),(12.8,.2,.5),'c8434c',b=.05) for sy in(-1,1) for sz in(-1,1)];[B.box((sx*6.1,sy*.28,0),(.5,.2,6.0),'c8434c',b=.05) for sy in(-1,1) for sx in(-1,1)];o=obj(B,"Доска соседа");o.parent=PLT;t1=text("«ТИШЕ!»",(0,-.32,.0),2.5,'c8434c',ex=.03);t1.parent=PLT;t2=text("«ГРОМЧЕ!»",(0,.32,0),2.0,'2f8f5a',ex=.03);t2.parent=PLT;t2.rotation_euler=(pi/2,0,pi);put("sgn",o,t1,t2);B=MB()
for sx,sz in((-1,1),(1,1),(-1,-1)):
    c0=Vector((x+sx*5.9,y-.8,10.2+sz*2.7))
    for k in range(6):a=pi/2*k/5;d_=Vector((-sx*cos(a),0,-sz*sin(a)));B.cone(tuple(c0),tuple(c0+d_*2.6),.025,.02,'ffffff',k=4)
    for rr in(.8,1.5,2.2):
        for k in range(5):a,b=pi/2*k/5,pi/2*(k+1)/5;B.cone(tuple(c0+Vector((-sx*cos(a),0,-sz*sin(a)))*rr),tuple(c0+Vector((-sx*cos(b),0,-sz*sin(b)))*rr),.02,.02,'ffffff',k=4)
put("web",obj(B,"Паутина"));B=MB();x,y=7.0,-4.6;B.cone((x,y,0),(x,y,7.6),.20,.18,'8d95a3',k=8);B.box((x,y-.15,7.2),(5.4,.3,3.0),'fff4e0',b=.12);put("sign",obj(B,"Знак"),text("ТИХО!",(x,y-.34,7.75),1.05,'c8434c',ex=.02),text("после 22:00",(x,y-.34,6.55),.62,'2a2f45',ex=.02))
# ================================================================ свадьба
B=MB();x,y=WX,WY+3
for sx in(-1,1):B.cone((x+sx*4.6,y,0),(x+sx*4.6,y,8.4),.22,.22,'ffffff',k=10)
for i in range(30):a=pi*i/29;p=(x+4.6*cos(a),y,8.4+3.0*sin(a));B.ball(p,(.62,.55,.62),q.choice(['ffb4c8','ffffff','ff8aa8','ffd8e4']),sub=2)
for sx in(-1,1):
    for j in range(9):B.ball((x+sx*4.6,y,.6+j*.95),(.50,.50,.50),q.choice(['ffb4c8','ffffff','ff8aa8']),sub=2)
B.box((x,WY-1,.04),(5.2,22,.10),'c8434c');put("wed",obj(B,"Арка"),text("ГОРЬКО",(x,y-.7,12.9),1.7,'ff8aa8',ex=.05,m=1) if False else text("ГОРЬКО",(x,y-.7,12.9),1.7,'ffd8e4',ex=.05))
D_=DIM["human"];HZ=D_["hipz"]+D_["neck"]
if "mama" in ACT:
    B=MB();n=16;v=[];f=[]
    for j in range(6):
        for i in range(n+1):a=pi*(i/n);w=.80+.10*j;v.append((w*cos(a),.30+.42*sin(a)+.10*j,HZ+1.28-.72*j))
    for j in range(5):f+=[(j*(n+1)+i,(j+1)*(n+1)+i,(j+1)*(n+1)+i+1,j*(n+1)+i+1) for i in range(n)]
    B.add(v,f,'ffffff',sm=True);[B.ball((.70*cos(a),-.05-.62*sin(a)*0,HZ+1.26),(.15,.15,.15),'ffd8e4',sub=1) for a in np.linspace(0,pi,9)];[B.ball((-.62+.155*i,-.56,HZ+1.24),(.12,.12,.12),['ffffff','ffb4c8'][i%2],sub=1) for i in range(9)];o=obj(B,"Фата","Реквизит");bonechild(o,ACT["mama"][0],"head");put("veil",o);B=MB();[B.ball((1.34+q.uniform(-.4,.4),-.62+q.uniform(-.2,.2),2.62+q.uniform(-.1,.45)),(.24,.24,.22),q.choice(['ff8aa8','ffffff','ffcf45','ffb4c8']),sub=2) for _ in range(12)];B.cone((1.34,-.6,2.5),(1.34,-.5,1.6),.22,.08,'4f9434',k=8);o=obj(B,"Букет","Реквизит");bonechild(o,ACT["mama"][0],"hdL");put("veil",o)
if "courier" in ACT:B=MB();[B.ball((sx*.24,-.60,HZ-.10),(.24,.10,.16),'c8434c',sub=2,r=(0,sx*.3,0)) for sx in(-1,1)];B.ball((0,-.64,HZ-.10),(.10,.09,.10),'8a2830',sub=1);o=obj(B,"Бабочка","Реквизит");bonechild(o,ACT["courier"][0],"chest");put("veil",o)
for w,c in(("gran",'bfe3f2'),("mayor",'ffd8e4')):
    if w in ACT:B=MB();B.box((0,0,0),(2.3,.85,1.6),c,b=.34,seg=3);[B.ball((sx*1.05,0,sz*.70),(.16,.2,.16),'ffffff',sub=1) for sx in(-1,1) for sz in(-1,1)];o=obj(B,"Подушка "+w,"Реквизит");o.location=(0,-1.02,HZ+.42);e=o;bonechild(o,ACT[w][0],"head");put("pil",o)
def crr(k,me,N,box,look,ex=None,seed=1,b=True,md=2.4,par=None,z=0.):
    n0=len(GR.get(k,[]));crowd(k,me,N,box,look,b,seed,ex=ex,md=md,z=z)
    if par:[setattr(o,"parent",par) for o in GR[k][n0:]]
PILM=[]                                                                    # гости с подушками
for s_ in range(6):B=person(s_+60,1);[None];B.box((0,-1.0,5.05),(2.1,.8,1.5),q.choice(['ffffff','ffd8e4','bfe3f2','fff0c0','d8f0c8']),b=.30,seg=3);PILM.append(mesh(B,"Гость с подушкой"))
def armsin(s_):
    q_=random.Random(s_*7);B=MB();sk=q_.choice(['e8b08a','d99a70','b9764a','8a5636']);t=q_.choice(['e0483e','3d6fc0','f2c14b','4f9f5a','8f5ac0','f08a4a','30b0a8']);p=q_.choice(['27375e','3a3a44','5a4636']);hr=q_.choice(['2c1c14','17110f','7a4a2c','d8a850','d6d8de'])
    for x in(-1,1):B.box((x*.49,0,1.3),(.94,.96,2.4),p,b=.06);B.box((x*.49,-.1,.14),(.98,1.3,.30),q_.choice(['c8434c','5fa8e8','f4d27c','7ac88a']),b=.06)
    B.box((0,0,3.5),(1.96,1.0,2.05),t,b=.08);B.box((0,0,5.12),(1.25,1.2,1.14),sk,b=.14);B.box((0,.06,5.66),(1.36,1.28,.42),hr,b=.1);B.box((0,.6,5.2),(1.3,.2,.8),hr);[B.box((x*.29,-.61,5.24),(.30,.05,.08),'2a1a1a') for x in(-1,1)]
    for x in(-1,1):a,e=Vector((x*1.25,0,4.2)),Vector((x*.95,-1.0,4.75));u=e-a;rot=u.to_track_quat('Z','Y').to_euler();B.box(tuple(a+u*.4),(.64,.66,u.length*1.0),t,r=rot,b=.05);B.box(tuple(a+u*1.0),(.60,.60,.5),sk,r=rot,b=.05)
    B.box((0,-1.12,4.92),(2.2,.85,1.55),q_.choice(['ffffff','ffd8e4','bfe3f2','fff0c0','d8f0c8']),b=.32,seg=3);return mesh(B,"Гость с подушкой")
PILM=[armsin(k) for k in range(8)];crr("cw_wed",PILM,26,(WX-20,WX+20,WY-9,WY+9),lambda x,y:(WX,WY-14),lambda x,y:abs(x-WX)<4.4 or(abs(x-WX)<8 and y<WY-3),31,False,2.3)
# ================================================================ толпа площади
HOPC=empty("Толпа прыгает");exM=lambda x,y:abs(x)<15 and y<7
crr("cw1",P_up,40,(-44,44,-16,14),lambda x,y:(x*.3,-60),exM,3,True,2.6,HOPC);crr("cw1",P_up,46,(-126,126,8,17),lambda x,y:(x*.6,-60),lambda x,y:abs(x)<44,4,True,3.2,HOPC)
crr("cwf",P_dn,30,(-40,40,-6,14),lambda x,y:(TX,TY),exM,5,False,2.8,HOPC);crr("cg",P_dn+P_up[:4],22,(GX-26,GX+24,GY-15,GY-2),lambda x,y:(GX,GY-10),lambda x,y:abs(x-GX)<11,6,True,2.4);crr("cs",P_dn,16,(SX-22,SX+17,SY-7,SY+9),lambda x,y:(SX,SY-4),lambda x,y:abs(x-SX)<9.6,7,False,2.4)
LYM=P_dn
for i in range(26):
    x,y=q.uniform(-34,34),q.uniform(-2,13)
    if abs(x)<13 and y<0:continue
    o=inst(LYM[i%len(LYM)],(x,y,.5),0,1.,"Толпа","Лежит");o.rotation_euler=(pi/2*.98,0,q.uniform(-2.6,2.6));put("cl",o)
HPM=[]
def hphone(B,H=None,c='c8434c',z=0.):
    for i in range(12):a,b=pi*i/12,pi*(i+1)/12;B.cone((.82*cos(a),.02,z+.62+.78*sin(a)),(.82*cos(b),.02,z+.62+.78*sin(b)),.10,.10,'2a2f45',H,k=8,sm=True) if H else B.cone((.82*cos(a),.02,z+.62+.78*sin(a)),(.82*cos(b),.02,z+.62+.78*sin(b)),.10,.10,'2a2f45',k=8,sm=True)
    for sx in(-1,1):B.cone((sx*.70,.02,z+.56),(sx*.98,.02,z+.56),.40,.34,c,k=18);B.ball((sx*.99,.02,z+.56),(.06,.18,.18),'5fd0ff',sub=2,m=1)
for k in range(8):B=person(80+k,[1,3,0,1][k%4]);hphone(B,None,FLG[k%4],4.60);HPM.append(mesh(B,"В наушниках"))
crr("cwh",HPM,40,(-42,42,-14,14),lambda x,y:(x*.3,-60),exM,9,True,2.7,HOPC)
# ================================================================ реквизит на актёрах: тапочки, туфли, наушники
SC_=dict(hero=('5fa8e8','ffffff'),timka=('7ac88a','ffffff'),gran=('ff8ab8','ffffff'),mama=('f4d27c','ffffff'),mayor=('2a2f45','c8434c'),cop=('4a6ad0','ffcf45'),courier=('ff8a3c','ffffff'),gena=('8a5a34','f4d27c'));SLP={}
def slipm(c,c2,x=0.,big=1.):
    B=MB();B.box((x,-.14,.09),(1.10*big,1.52*big,.18),'6a5a6a' if c!='2a2f45' else '8a3038',b=.07);B.box((x,-.14,.20),(1.02*big,1.42*big,.08),'f4ead8',b=.03);B.ball((x,-.48*big,.40),(.55*big,.48*big,.30),c,sub=3);B.box((x,-.20*big,.36),(1.08*big,.62*big,.26),c,b=.12);B.ball((x,-.72*big,.50),(.20,.20,.20),c2,sub=2);return B
for w,(c,c2) in SC_.items():
    if w in ACT:
        L=[]
        for n_,sx in(("R",-1),("L",1)):o=obj(slipm(c,c2,sx*.49),"Тапок "+w+n_,"Реквизит");bonechild(o,ACT[w][0],"ft"+n_);L.append(o)
        SLP[w]=L;put("slp_"+w,L)
if "dog" in ACT:
    Dd=DIM["dog"];L=[];R_=M.rest(Dd)
    for n_,sx in(("R",-1),("L",1)):
        o=obj(slipm('c8434c','ffffff',sx*.48,1.06),"Тапок пса "+n_,"Реквизит");bonechild(o,ACT["dog"][0],"ft"+n_);L.append(o);h=R_["fa"+n_][2]-Dd["fa"];B=slipm('5fa8e8','ffffff',0,.92);o=B.obj("Тапок пса лапа "+n_,coll("Реквизит"));o.data.transform(Matrix.Translation((sx*1.28,-.05,h-.42))@Matrix.Rotation(pi/2-.10,4,'X'));bonechild(o,ACT["dog"][0],"hd"+n_);L.append(o)
    SLP["dog"]=L;put("slp_dog",L)
if "sister" in ACT:
    for n_,sx in(("R",-1),("L",1)):
        B=MB();x=sx*.49;B.box((x,-.46,-.22),(1.02,1.02,.46),'c8142e',b=.10);B.box((x,-.52,.16),(.98,.92,.20),'e8203c',b=.08);B.ball((x,-.70,.34),(.50,.44,.30),'ff3050',sub=3);B.box((x,.10,.50),(.92,.62,.22),'e8203c',r=(-.42,0,0),b=.06);B.box((x,.34,.56),(1.02,.46,.52),'ff3050',b=.12);B.cone((x,.46,.34),(x,.46,-.45),.24,.15,'2a1a24',k=12);B.ball((x,-.78,.62),(.16,.10,.14),'ffcf45',sub=2,m=1);B.box((x,-.08,.80),(1.04,.16,.14),'ff3050',b=.04);o=obj(B,"Туфля "+n_,"Реквизит");bonechild(o,ACT["sister"][0],"ft"+n_);put("heel",o)
for w in("hero","gran","mama","cop","timka"):
    if w in ACT:B=MB();hphone(B,None,dict(hero='c8434c',gran='ff8ab8',mama='f4d27c',cop='4a6ad0',timka='7ac88a')[w],HZ);o=obj(B,"Наушники "+w,"Реквизит");bonechild(o,ACT[w][0],"head");put("hph_"+w,o)
# торт, коробка, люк, летящие тапочки, небо со шваброй, диско
B=MB();y=-13.4;B.box((0,y,1.3),(5.4,3.6,.3),'c98a48',b=.05);[B.box((sx*2.3,y+sy*1.4,.6),(.3,.3,1.2),'8a5a34') for sx in(-1,1) for sy in(-1,1)];B.cone((0,y,1.45),(0,y,2.55),1.5,1.5,'ffd8e4',k=36,sm=True);B.cone((0,y,2.5),(0,y,2.72),1.56,1.5,'ffffff',k=36);[B.ball((1.46*cos(a),y+1.46*sin(a),2.6),(.20,.20,.20),['ff5a78','ffffff'][i%2],sub=2) for i,a in enumerate(np.linspace(0,2*pi,17)[:-1])]
for i in range(5):x=-.8+.4*i;B.cone((x,y-.1-.2*(i%2),2.7),(x,y-.1-.2*(i%2),3.4),.07,.07,['5fa8e8','ffcf45','ff8ab8','7ac88a','c8434c'][i],k=8)
put("cake",obj(B,"Торт"),text("5",(0,y-1.56,2.0),.95,'c8434c',ex=.03));FLM=[]
for i in range(5):B=MB();B.ball((0,0,0),(.10,.10,.18),'ffd23c',sub=2,m=1);o=obj(B,"Огонёк","Реквизит");o.location=(-.8+.4*i,y-.1-.2*(i%2),3.58);o.visible_shadow=False;FLM.append(o)
put("cake",FLM);lamp("cake","POINT","Свечи",(0,y-1.2,4.4),260,(1,.72,.40),size=.6);B=MB();y=-11.6;B.box((0,y,.75),(3.2,2.2,1.3),'5fa8e8',b=.05);B.box((0,y,1.42),(2.9,1.9,.06),'2a3a66');B.box((0,y-1.12,.75),(.46,.05,1.32),'ffcf45');put("box",obj(B,"Коробка туфель"));LID=empty("Крышка",(0,y,1.5));B=MB();B.box((0,0,.16),(3.4,2.4,.40),'74b8f4',b=.05);B.box((0,0,.18),(.48,2.44,.42),'ffcf45');[B.ball((sx*.45,0,.62),(.46,.20,.30),'ffcf45',sub=2,r=(0,sx*.5,0)) for sx in(-1,1)];o=obj(B,"Крышка коробки","Реквизит");o.parent=LID;put("box",o);SHO=empty("Туфли",(0,y,1.2));B=MB()
for sx in(-1,1):x=sx*.62;B.box((x,-.46,.10),(.80,.80,.18),'e8203c',b=.07);B.ball((x,-.62,.26),(.42,.38,.26),'ff3050',sub=3);B.box((x,.08,.42),(.76,.56,.20),'e8203c',r=(-.42,0,0),b=.05);B.box((x,.30,.48),(.84,.40,.46),'ff3050',b=.1);B.cone((x,.38,.30),(x,.38,-.2),.14,.10,'2a1a24',k=10);B.ball((x,-.70,.50),(.13,.09,.12),'ffcf45',sub=2,m=1)
o=obj(B,"Туфли из коробки","Реквизит");o.parent=SHO;put("box",o);lamp("box","POINT","Сияние",(0,y-1.8,3.0),220,(1,.5,.5),size=.6)
B=MB();n=28
for i in range(n):a,b=2*pi*i/n,2*pi*(i+1)/n;B.cone((HX+2.5*cos(a),HYY+2.5*sin(a),.18),(HX+2.5*cos(b),HYY+2.5*sin(b),.18),.24,.24,'5a6272',k=8,sm=True)
put("hatch",obj(B,"Обод люка"));B=MB();B.cone((HX,HYY,.02),(HX,HYY,.16),2.45,2.45,'d8903c',k=32,m=1);put("hatch",obj(B,"Свет из люка"));LUK=empty("Крышка люка",(HX,HYY+2.4,.25));B=MB();B.cone((0,-2.4,0),(0,-2.4,.35),2.35,2.3,'4a5262',k=32);[B.box((-1.4+.7*i,-2.4,.38),(.28,3.2,.08),'6a7486',b=.02) for i in range(5)];o=obj(B,"Люк","Реквизит");o.parent=LUK;put("hatch",o);HLG=lamp("hatch","POINT","Луч из люка",(HX,HYY-1.0,1.4),700,(1,.78,.46),size=1.6)
SF=[];SFM=[mesh(slipm(c,c2),"Летящий тапок") for c,c2 in(('5fa8e8','ffffff'),('ff8ab8','ffffff'),('f4d27c','ffffff'),('7ac88a','ffffff'),('c8434c','ffcf45'),('8a5ac8','ffffff'))];qf=random.Random(4)
for i in range(44):o=inst(SFM[i%6],(0,0,0),0,.0001,"Реквизит","Летящий тапок");SF.append(o)
put("slf",SF);SKM=empty("Швабра с неба",(4,16,150));B=MB();B.cone((0,0,0),(0,0,260),3.0,3.0,'d99a52',k=22,sm=True);B.ball((0,0,0),(3.1,3.1,2.2),'c98a40',sub=3);[B.cone((0,0,z),(0,0,z+1.6),3.15,3.15,'c98a40',k=22) for z in(14,40,80)];o=obj(B,"Черенок с неба","Реквизит");o.parent=SKM;put("skym",o);B=MB();n=26
for i in range(n):a=2*pi*i/n;rr=q.uniform(8,11);B.ball((4+rr*cos(a),16+rr*sin(a)*.8,118+q.uniform(-2,2)),(q.uniform(4,6.4),q.uniform(3.6,5),q.uniform(3,4.4)),q.choice(['9aaad8','8898cc','aab8e4']),sub=3)
put("skym",obj(B,"Дыра в облаках","Небо"));B=MB();B.cone((4,16,124),(4,16,124.6),9.,9.,'ffe8b0',k=36,m=1);put("skym",obj(B,"Свет сверху","Небо"));lamp("skym","SPOT","Луч сверху",(4,14,120),150000,(1,.86,.60),spot=.75,blend=.8,size=4.,at=(2,-8,0))
DB=empty("Диско",(0,0,22));B=MB()
for i in range(16):
    for j in range(8):a=2*pi*i/16;e=-pi/2+pi*(j+.5)/8;B.box((2.4*cos(e)*cos(a),2.4*cos(e)*sin(a),2.4*sin(e)),(.72*max(.35,cos(e)),.72*max(.35,cos(e)),.72),q.choice(['e6f0ff','bcd4ff','ffffff','9ab8f0']),r=(0,-e,a),b=.02)
o=obj(B,"Диско-шар","Реквизит");o.parent=DB;put("disco",o);B=MB();B.cone((0,0,24),(0,0,60),.10,.10,'c4ccd6',k=6);put("disco",obj(B,"Трос"));DSC=[lamp("disco","POINT",f"Диско{i}",p,1,c,size=3.) for i,(c,p) in enumerate((((1,.2,.35),(-16,-22,13)),((.25,.5,1),(17,-20,13)),((1,.8,.15),(-6,4,17)),((.7,.25,1),(12,6,16))))]
NOTE=[]
for i in range(10):
    B=MB();c=['ffcf45','ff8ab8','5fd0ff','7ae08a'][i%4];B.ball((0,0,0),(.42,.18,.32),c,sub=2,m=1);B.box((.36,0,1.0),(.12,.12,2.0),c,m=1);B.box((.66,0,1.8),(.62,.12,.34),c,r=(0,.4,0),m=1);o=obj(B,"Нота","Реквизит");o.visible_shadow=False;NOTE.append(o)
put("note",NOTE);noshadow("Волна","Нота","Огонёк","Блик")
# ================================================================ планы
def bpos(x,who,b):
    a=x.pres[who];L=np.array(a["loc"],float);rz=np.radians(np.array(a["rz"],float));P=np.array([p[b][0] for p in a["poses"]],float)*(a["sc"] if np.isscalar(a["sc"]) else 1);return np.stack([L[:,0]+P[:,0]*np.cos(rz)-P[:,1]*np.sin(rz),L[:,1]+P[:,0]*np.sin(rz)+P[:,1]*np.cos(rz),L[:,2]+P[:,2]],1)
def hands(fr,h,m):a=2*pi*((h%12)+m/60)/12;b=2*pi*m/60;key(HND[0],"rotation_euler",1,fr,a);key(HND[1],"rotation_euler",1,fr,b)
def hook(q,x):
    f0,n,fr,u,t=x.f0,x.n,x.fr,x.u,x.t;st=q["set"];D=q["dur"];nm=q["name"];g=lambda k,d=None:q.get(k) if q.get(k) is not None else d;ls=lambda v:list(v) if isinstance(v,(list,tuple)) else [v];on=set()
    if st in("up","cut"):on|={st,"town","sky"}
    if st in("room","cut"):on|={"room","soil"}
    dk=g("dark");on|=({"lit","glow","sql"} if dk is None or(dk>0) else {"unlit","noglow","dkl"}) if st!="room" else set()
    c=g("crowd");on|={1:{"cw1"},"fr":{"cwf"},"gar":{"cg"},"wed":{"cw_wed"},"lie":{"cl"},"hp":{"cwh"},"sgn":{"cs"}}.get(c,set())
    if q["set"]=="up":on|={"sgn"}|({"gar"} if g("gar",0) is not None and (nm.startswith(("Нов","Хук","Нель","Сниз","Танец: гараж","Гараж"))) else {"garx"})
    if g("plate") is not None and nm=="Стучит тише":on|={"web"}
    if g("mop") is not None:on|={"mop"}
    if g("mopf") is not None:on|={"mop"}
    for k in("sign","wed","cake","box","hatch","disco","skym"):
        if g(k) is not None:on|={k}
    if g("wed"):on|={"veil","pil"}
    if g("heel"):on|={"heel"}
    if g("gar")==-1:on|={"star","gar"}
    if g("skym") is not None:on|={"gar"}
    if g("dust") is not None:on|={"dust"}
    if g("rings") is not None:on|={"ring"}
    if g("bump") is not None and st=="up":on|={"bump"}
    if g("slfly") is not None:on|={"slf"}
    if (g("music") or q.get("dance") and q["dance"][0] in("cwalk","beat","love") and nm!="Танец: весь город") and st!="room" or nm in("Внизу великан","Один со шваброй","Танец: сосед"):on|={"note"}
    for w in SLP:
        if w in x.pres and g("slp") is not None and not g("barefoot"):on|={"slp_"+w}
    if g("hph"):on|={"hph_"+w for w in x.pres if "hph_"+w in GR}
    for k in GR:vis(GR[k],f0,k in on)
    # часы
    c=g("clk",(22,30) if nm not in("Так громко","Танец: весь город","Танец: город и сосед") else (23,40));a=c[0]*60+c[1];b=c[2]*60+c[3] if len(c)>3 else a;m=a+(b-a)*np.floor(np.clip((t-.62)/.10,0,1)*4)/4 if b!=a else np.full(n,float(a));hands(fr,np.floor(m/60)%24,m%60)
    # свет гаснет
    if dk is not None and dk>0:
        f=f0+int(round(dk*30))
        for k in("lit","glow","sql"):vis(GR[k],f,False)
        for k in("unlit","noglow","dkl"):vis(GR[k],f,True)
    # толпа подпрыгивает
    ts=[z for z in ls(g("thump",())) ] if c is not None else []
    key(HOPC,"location",2,fr,1.3*np.abs(np.sin(pi*t/.43)) if g("jumps") else sum([4*1.5*np.clip((t-z)/.32,0,1)*(1-np.clip((t-z)/.32,0,1)) for z in ts],0*t))
    # швабра
    if "krot" in x.pres and g("mop"):
        H=bpos(x,"krot","hdR");top=ZC-.2;kn=ls(g("knock",()));z=H[:,2]
        if kn:z=z+(top-LT-max(z));z=np.minimum(z,top-LT)
        else:z=np.clip(z,ZF+LB+6.6,top-LT)
        P=np.stack([H[:,0]+.3,H[:,1]-2.2,z],1);key3(MOP,"location",fr,P);vx=np.gradient(H[:,0]) if n>1 else 0*t;vy=np.gradient(H[:,1]);K1=np.ones(7)/7;s1=np.convolve(np.pad(vx,3,mode="edge"),K1,"valid");s2=np.convolve(np.pad(vy,3,mode="edge"),K1,"valid");dn=bool(q.get("dance"));key(MOP,"rotation_euler",1,fr,np.clip(s1*.22,-.42,.42) if dn else (.10*np.sin(t*3.0) if nm in("Внизу великан","Один со шваброй") else 0));key(MOP,"rotation_euler",0,fr,np.clip(-s2*.18,-.25,.25) if dn else 0);key(MOP,"rotation_euler",2,fr,0)
        PT=(float(P[:,0].mean()),float(P[:,1].mean()))
    elif g("mopf"):key3(MOP,"location",fr,np.tile((24,-14,ZF+3.0),(n,1)));key(MOP,"rotation_euler",1,fr,1.50);key(MOP,"rotation_euler",0,fr,0);key(MOP,"rotation_euler",2,fr,.35)
    PT=(KX,KY-8) if "krot" not in x.pres or not g("mop") else PT
    if g("dust") is not None:
        d_=ls(q["dust"]);nk=len(DST)
        for i,o in enumerate(DST):o["h"]=[PT[0]+(i*37%11-5)*.6,PT[1]+(i*53%9-4)*.6,ZC-1.2]
        pixanim(DST,fr,t,[d_[i%len(d_)]+.004*(i%7) for i in range(nk)],-16.,.85,2.2,7)
    if g("rings") is not None:
        rg=g("rings")
        if rg==1:                                    # каблуки: каждая доля
            Pb,ph=G.beat["stomp"];t0=q["dance"][1];rg=[k*Pb*2+ph-t0 for k in range(-2,20) if 0<=k*Pb*2+ph-t0<D-.05]
        rg=list(rg);who="sister" if "sister" in x.pres and nm!="Три удара" else None;c_=np.mean(np.array(x.pres[who]["loc"]),0) if who else np.array((PT[0],PT[1]+3,0.))
        for i,o in enumerate(RNG):
            my=[z for j,z in enumerate(rg) if j%len(RNG)==i];R_=np.full(n,.0001);key3(o,"location",fr,np.tile((c_[0],c_[1],.35),(n,1)))
            for z in my:w=t-z;k=np.clip(w/.62,0,1);R_=np.where((w>=0)&(k<1),.8+(9 if st=="up" else 17)*(1-(1-k)**2.2),R_)
            zz=np.where(R_>.01,1.,.0001);[key(o,"scale",i2,fr,R_) for i2 in(0,1)];key(o,"scale",2,fr,np.where(R_>.01,np.maximum(.5,5*(1-R_/18)),.0001))
    if g("bump") is not None and st=="up":
        bx,by=(3.4,-15.) if nm!="Гараж подпрыгнул" else (GX,GY);key3(BMP,"location",fr,np.tile((bx,by,0),(n,1)));b_=sum([np.where(t>=z,np.exp(-(t-z)*5.)*np.abs(np.cos((t-z)*11)),0) for z in ls(q["bump"])],0*t);key(BMP,"location",2,fr,-1.6+2.6*np.clip(b_,0,1.1));k_=3.2 if nm=="Гараж подпрыгнул" else 1.;[key(BMP,"scale",i,fr,k_) for i in range(3)]
    # гараж
    gz=np.zeros(n);gx=np.zeros(n);gr=np.zeros(n);gs=1.
    if g("gar") is not None and g("gar")>0:w=np.maximum(0,t-q["gar"]);gz=46*w*(1+.10*w);gr=.35*w
    if g("gar")==-1:gz=46+46*u**.8;gx=-1+5*u;gr=.5+2.4*u;gs=1-.93*np.clip(u*1.15,0,1)**.8
    GL=np.stack([GX+gx,GY+(0 if g("gar")!=-1 else 40)+0*t,gz],1)
    if g("skym") is not None:
        s_=np.zeros(n)
        for z in q["skym"]:w=t-z;s_=np.maximum(s_,np.where(w<0,sm(1+w/.20),1-sm(w/.30)))
        GL=np.stack([4+0*t,16+0*t,96-46*sm(t/.75)-9*s_+2.2],1);gr=.16+.05*np.sin(t*9)*np.exp(-.5*t)
    key3(GAR,"location",fr,GL);key(GAR,"rotation_euler",1,fr,gr);[key(GAR,"scale",i,fr,gs) for i in range(3)]
    if g("gar")==-1:t1=D-.42;w=t-t1;key3(STR,"location",fr,np.stack([GX+gx,GY+38+0*t,gz],1));k=np.where(w>0,9*np.exp(-w*5)*np.minimum(1,w*20),.0001);[key(STR,"scale",i,fr,k) for i in range(3)];key(STR,"rotation_euler",1,fr,w*4)
    # табличка
    pl=g("plate");key(PLT,"rotation_euler",2,fr,(pi*np.clip((t-pl)/.34,0,1)**2*(3-2*np.clip((t-pl)/.34,0,1))+.18*np.exp(-np.maximum(0,t-pl-.34)*7)*np.sin(np.maximum(0,t-pl-.34)*24)) if pl else (.02*np.sin(t*4) if pl==0 else 0*t))
    # торт
    if g("cake"):f=f0+int(round(.86*30));vis(FLM,f,False);[key(o,"scale",2,fr,1+.25*np.sin(t*23+i*2)) for i,o in enumerate(FLM)]
    if g("box") is not None:t0=q["box"];v=sm((t-t0)/.28);key3(LID,"location",fr,np.stack([3.0*v,-11.6+0*t,1.5+2.4*np.sin(v*pi)-1.2*v],1));key(LID,"rotation_euler",1,fr,1.0*v);w=sm((t-t0-.05)/.35);key(SHO,"location",2,fr,1.0+1.5*w+.06*np.sin(t*5));key(SHO,"rotation_euler",2,fr,.5*np.sin(t*2.4))
    if g("hatch") is not None:t0=q["hatch"];v=sm((t-t0)/.24);key(LUK,"rotation_euler",0,fr,-1.92*v);crv(HLG.data,"energy",0,fr,700*v*(1+.15*np.sin(t*21)))
    # тапочки в полёт
    sf=g("slfly")
    if sf is not None:
        for i,o in enumerate(SF):
            if sf==2:ph=qf_(i,0)*.35-.12;x0,y0=qf_(i,1)*26-13,qf_(i,2)*14-14;v0=24+10*qf_(i,3);vx,vy=(qf_(i,4)-.5)*9,(qf_(i,5)-.5)*6;z0=1.
            elif len(sf)==1:
                if i:key(o,"scale",0,fr,.0001);[key(o,"scale",k,fr,.0001) for k in(1,2)];continue
                ph=sf[0];x0,y0,z0=-.9,-11.4,1.7;v0,vx,vy=13.,3.2,-9.
            else:
                if i>3:[key(o,"scale",k,fr,.0001) for k in range(3)];continue
                ph=sf[i];sx=-1 if i%2 else 1;x0,y0,z0=(sx*1.3,-10.8,3.6) if i<2 else (sx*.5,-10.8,.6);v0,vx,vy=(14.,sx*7,-4.) if i<2 else (11.,sx*5,-5.)
            w=t-ph;on_=w>=0;P=np.stack([x0+vx*w,y0+vy*w,np.maximum(.2,z0+v0*w-20*w*w)],1);key3(o,"location",fr,P);k=np.where(on_,1.,.0001);[key(o,"scale",j,fr,k) for j in range(3)];[key(o,"rotation_euler",j,fr,(qf_(i,6+j)-.5)*18*w) for j in range(3)]
    if isinstance(g("slp"),(int,float)) and not isinstance(g("slp"),bool) and 0<g("slp")<1:
        for w in SLP:
            if w in x.pres:[vis([o],f0+int(round((sf[(2,0,3,1)[j]] if len(sf)>j else q["slp"])*30)),False) for j,o in enumerate(SLP[w])]
    if g("slp")=="L":vis([SLP["hero"][0]],f0+int(round(sf[0]*30)),False)
    if g("skym") is not None:
        s_=np.zeros(n)
        for z in q["skym"]:w=t-z;s_=np.maximum(s_,np.where(w<0,sm(1+w/.20),1-sm(w/.30)))
        key(SKM,"location",2,fr,96-46*sm(t/.75)-9*s_);key(SKM,"location",0,fr,4.);key(SKM,"location",1,fr,16.)
    if g("disco"):
        key(DB,"rotation_euler",2,fr,(q["t"]+t)*1.6);[crv(o.data,"energy",0,fr,5200*(.25+.75*np.clip(np.sin((q["t"]+t)*2*pi/.47*(.5+.25*(i%3))+i*1.7),0,1))) for i,o in enumerate(DSC)]
    if "note" in on:
        cx,cy,cz=(0,-14,8) if st=="up" else (0,-16,ZF+16) if nm!="Хук" else (0,DY,8)
        for i,o in enumerate(NOTE):v=((q["t"]+t)*.55+i*.1)%1;a=i*2.4;key3(o,"location",fr,np.stack([cx+(20 if st!="up" else 10)*sin(a)+1.5*np.sin((q["t"]+t)*3+i),cy+6*cos(a)+0*t,cz-6+(26 if st!="up" else 13)*v],1));k=np.sin(pi*v)*(2.2 if st!="up" else .9);[key(o,"scale",j,fr,np.maximum(.0001,k)) for j in range(3)];key(o,"rotation_euler",1,fr,.3*np.sin((q["t"]+t)*4+i))
_qf=np.random.default_rng(5).random((60,12));qf_=lambda i,j:float(_qf[i,j])
play(hook)
save("Town-E15",12,.5)
