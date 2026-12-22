"""«В этом городе» 17 «Живая очередь»: зимняя улица, «Горприём» с окошком монстра, очередь вдоль домов, дача в конце, старая фотография, тетрадка → Town-E17.blend"""
import sys
sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep17")
from kit import *
from world import *
import models as M,beasts as X_
SH=init("/home/claude/ep17",17);r=random.Random(17);q=random.Random(9)
hv,hn=houses();tree,pine,GRS,FLW=greens();DIM=G.E["DIM"];rad=math.radians
ACT=cast_all(dict(hud=lambda n,c,D:X_.beast(n,c,D,X_.HUD)));camera();G.cam.data.clip_end=2600;G.cam.data.clip_start=.25;sky(("day","dawn"))
G.beat=dict(maca=(60/103.,.10),cot=(60/132.,.10),kaz=(60/132.,.10),cha=(60/113.,.10))
exec(open("/home/claude/ep17/beats.py").read()) if __import__("os").path.exists("/home/claude/ep17/beats.py") else None
WHT='f7fbff'
# ================================================================ улица в снегу
B=MB();N=60;B.add([(900*cos(2*pi*i/N),900*sin(2*pi*i/N),0) for i in range(N)],[tuple(range(N))],'d6e2f2')
for i in range(80):x,y=q.uniform(-230,60),q.uniform(-90,-14);s_=q.uniform(4,12);B.ball((x,y,-.1),(s_,s_*.6,.30),q.choice(['e6eefa','dfe9f8','cfdcee']),sub=2)
for i in range(60):x=-150+i*3.1+q.uniform(-1,1);B.ball((x,8.3 if x<-32 else 7.9,0),(q.uniform(1.6,2.8),q.uniform(.9,1.4),q.uniform(.35,.75)),q.choice([WHT,'e6eefa']),sub=3) if abs(x)>5 else None
put("st",obj(B,"Снег"));B=MB()
for i in range(112):
    x=-196+i*2.0
    for y in(-1.2,1.0,3.2,5.4):
        if q.random()<.72:B.box((x+q.uniform(-.2,.2),y+q.uniform(-.1,.1),.02),(1.8,2.0,.06),q.choice(['bccbe2','c6d4e8','b2c2dc','cedaec']))
put("st",obj(B,"Утоптанная дорожка"));HP6=[p[1] for p in HP]
def snowcap(h,w=7.6):
    B=MB();s=WHT
    for x in(-1,1):B.box((x*w*.235,.4,h+1.95),(w*.64,6.7,.34),s,r=(0,x*.72,0),b=.10)
    B.ball((0,.4,h+4.35),(.8,3.4,.45),s,sub=3)
    for i in range(4):B.box((0,-3.1,h+1.50+i*1.05),(w*(.92-.22*i)+.24,1.35,.34),s,b=.12)
    B.box((0,-3.75,h+.36),(w+.6,.55,.34),s,b=.12)
    for f in range(int((h-2)/3.1)):
        for x in(-w*.29,0,w*.29):B.box((x,-3.80,3.6+f*3.1-.90),(1.55,.5,.20),s,b=.07)
    for i in range(8):B.cone((-w/2+.5+i*(w-1)/7,-4.0,h+.25),(-w/2+.5+i*(w-1)/7,-4.0,h-.5-.5*(i*7%3)),.10,.01,'cfe8ff',k=5)
    return mesh(B,"Снежная шапка")
CAP=[snowcap(h) for h in HP6]
def hou(x,y,rz=0,s_=1.,k=0,g="st"):put(g,inst(hv[k%6],(x,y,0),rz,s_,n="Дом"),inst(CAP[k%6],(x,y,0),rz,s_,n="Снег на крыше"))
for i in range(16):hou(-37.5-i*8.0,12.6,0,1.05,i*5+1) if abs(-37.5-i*8.0-BX)>5 else None
for i in range(9):hou(30+i*9.4,13.5,0,1.15,i*3+2)
for i in range(22):hou(-196+i*15.2,40,0,1.8,i*2+1)
for i in range(6):hou(112,-46+i*13,-.5*pi,1.3,i*2+1);hou(-262,-46+i*13,.5*pi,1.3,i*3+2)
for i in range(26):x=q.uniform(-250,100);y=q.uniform(24,31);put("st",inst(pine,(x,y,0),i,q.uniform(1.5,2.5),n="Ель"))
B=MB()
for x in(-29,-61,-93,-125,-157,29,52):B.cone((x,7.4,0),(x,7.4,.6),.55,.45,'3a4668',k=10);B.cone((x,7.4,.4),(x,7.4,8.8),.20,.15,'3a4668',k=8);B.box((x,7.4,9.4),(.8,.8,1.1),'ffe2a0',b=.1,m=1);B.cone((x,7.4,9.95),(x,7.4,10.6),.75,.06,'3a4668',k=4);B.ball((x,7.4,10.15),(.72,.72,.30),WHT,sub=2)
put("st",obj(B,"Фонари"));[garland("st",(-29-32*i,7.4,9.4),(-61-32*i,7.4,9.4),2.6,29,1.15) for i in(0,1,3)]
# ================================================================ «Горприём»
B=MB();C1,C2,C3='f0cf92','e4bd7c','fff4de';ZT=17.4;OW=2.6
for x0,x1,z0,z1 in((-31,-OW,0,ZT),(OW,24,0,ZT),(-OW,OW,0,WZ0),(-OW,OW,WZ1,ZT)):B.box(((x0+x1)/2,FY+.5,(z0+z1)/2),(x1-x0+.02,1.0,z1-z0+.02),C1)
B.box((-3.5,FY+5.5,ZT/2),(55,9,ZT),C2) if False else None
B.box((-3.5,FY+.1,.8),(55.4,1.3,1.6),'a8a0a8',b=.05);B.box((-3.5,FY+.05,ZT+.2),(56.4,2.0,.8),C3,b=.08);B.box((-3.5,FY+.0,ZT+.85),(56.8,2.4,.6),WHT,b=.18);B.box((-3.5,FY+.2,11.4),(55,1.2,.36),C3,b=.05)
for x in(-31,-23.6,-16.2,-8.6,8.6,16.2,24):B.box((x,FY-.12,ZT/2),(1.1,.7,ZT),C3,b=.06)
for x in(-27.3,-19.9,-12.4,12.4,20.1):
    for z in(5.4,14.4):
        B.box((x,FY-.08,z),(3.9,.3,4.0 if z<9 else 3.2),C3,b=.04);B.box((x,FY-.20,z),(3.3,.24,3.4 if z<9 else 2.6),'8fc4e4');B.box((x,FY-.30,z),(.14,.12,3.4 if z<9 else 2.6),C3);B.box((x,FY-.30,z+.3),(3.3,.12,.14),C3);B.box((x,FY-.42,z-(2.1 if z<9 else 1.7)),(4.2,.7,.22),WHT,b=.08)
B.box((0,FY-.10,WZ0-.1),(6.6,1.5,.34),'8a5630',b=.06);B.box((0,FY-.66,WZ0-.18),(6.4,.5,.20),WHT,b=.08) if False else None
for sx in(-1,1):B.box((sx*(OW+.22),FY-.10,(WZ0+WZ1)/2),(.50,.5,WZ1-WZ0+.7),'8a5630',b=.05)
B.box((0,FY-.10,WZ1+.22),(5.9,.5,.50),'8a5630',b=.05);B.box((0,FY-.55,WZ1+.52),(6.6,1.2,.22),WHT,b=.10)
B.box((0,FY-.25,14.5),(10.4,.44,3.0),'fffaf0',b=.10);B.box((0,FY-.30,14.5),(9.9,.44,2.5),'c8303a',b=.08);B.box((0,FY-.60,16.15),(10.8,.9,.36),WHT,b=.12);[B.cone((-4.8+i*1.06,FY-.86,16.0),(-4.8+i*1.06,FY-.86,15.5-.35*(i*5%3)),.10,.01,'cfe8ff',k=5) for i in range(10)]
put("st",obj(B,"Горприём"),text("МОНСТР",(0,FY-.60,14.72),1.75,'fff6e2',ex=.05),text("приём с 9:00",(0,FY-.60,13.62),.66,'ffd86a',ex=.02))
# часы
CX_,CZ,CR,CY=-5.9,9.9,1.75,FY-.35;B=MB();B.cone((CX_,CY+.35,CZ),(CX_,CY-.05,CZ),CR*1.14,CR*1.10,'2f3a5a',k=40);B.cone((CX_,CY-.04,CZ),(CX_,CY-.14,CZ),CR,CR,'fffaf0',k=40)
for i in range(12):a=pi/2-2*pi*i/12;k=1.35 if i%3==0 else .8;B.box((CX_+CR*.82*cos(a),CY-.18,CZ+CR*.82*sin(a)),(.12*k,.06,.27*k),'c9302a' if i==0 else '2a2f45',r=(0,pi/2-a,0))
put("st",obj(B,"Часы"));HND=[]
for L,wd,c_ in((.52,.15,'2a2f45'),(.82,.10,'c9302a')):e=empty("Стрелка",(CX_,CY-.24,CZ));B=MB();B.box((0,0,CR*L/2-.1),(CR*wd,.07,CR*L),c_,b=.02);o=obj(B,"Стрелка часов");o.parent=e;HND.append(e);put("st",o)
# объявление над окошком
B=MB();B.box((PX_,FY-.62,PZ),(3.05,.06,2.75),'fffdf2');[B.box((PX_,FY-.66,PZ+sz*1.27),(2.9,.03,.09),'c8303a') for sz in(-1,1)];[B.box((PX_+sx*1.42,FY-.66,PZ),(.09,.03,2.6),'c8303a') for sx in(-1,1)];[B.ball((PX_+sx*1.36,FY-.70,PZ+sz*1.22),(.09,.07,.09),'3f8fd8',sub=2) for sx in(-1,1) for sz in(-1,1)]
put("psa",obj(B,"Объявление"),text("ЗАПИСЬ",(PX_,FY-.68,PZ+.62),.72,'c8303a',ex=.012),text("НА",(PX_,FY-.68,PZ-.10),.50,'2a2f45',ex=.012),text("ТАНЦЫ",(PX_,FY-.68,PZ-.82),.82,'c8303a',ex=.012))
B=MB();x,y=LX,LY;B.box((x,y,LZ-.14),(2.2,1.8,.26),'c8844a',b=.08);[B.cone((x+sx*.8,y+sy*.6,0),(x+sx*.62,y+sy*.45,LZ-.2),.12,.12,'8a5630',k=8) for sx in(-1,1) for sy in(-1,1)];B.box((x,y,1.2),(1.7,.12,.14),'8a5630');put("psa",obj(B,"Табуретка"))
# внутри: полки, лампа, засечки
B=MB();IN='4a6a70';B.box((0,18.6,5.5),(18,.4,12),IN);[B.box((sx*8.2,14,5.5),(.4,9.4,12),'3e5a60') for sx in(-1,1)];B.box((0,14,-.1),(17,9.6,.3),'6a5648');B.box((0,14,11.2),(17,9.6,.4),'3e5a60');B.box((0,10.4,2.86),(16,1.7,.26),'b9783f',b=.05);B.box((0,10.9,1.3),(16,.3,2.7),'8a5630')
for sx in(-1,1):
    for z in(4.6,7.0,9.2):
        B.box((sx*5.6,18.0,z),(4.6,1.0,.2),'8a5630')
        for i in range(8):B.box((sx*5.6-1.85+i*.52,18.0,z+.85+.08*(i%3)),(.40,.8,1.45+.15*(i%3)),q.choice(['c8434c','3f8f8a','f4d27c','7a5aa8','5fa8e8','e8dcc4']),b=.03)
for i in range(4):
    for j in range(5):
        x,z=-2.0+i*1.15,9.6-j*.95;[B.box((x+.16*k,18.34,z),(.06,.04,.66),'f4ecd8',r=(0,q.uniform(-.08,.08),0)) for k in range(4)];B.box((x+.24,18.32,z),(.86,.04,.06),'f4ecd8',r=(0,-.55,0))
put("in",obj(B,"Кабинет"),text("20 ЛЕТ",(-.3,18.3,10.35),.62,'ffd86a',ex=.01));B=MB();B.cone((-3.6,15.6,3.0),(-3.6,15.6,3.2),.8,.7,'2f3a5a',k=16);B.cone((-3.6,15.6,3.2),(-3.6,15.6,5.2),.09,.09,'2f3a5a',k=8);B.cone((-3.6,15.6,5.0),(-3.6,15.6,6.3),1.2,.55,'3f8f5a',k=20,sm=True);B.ball((-3.6,15.6,5.1),(.42,.42,.36),'fff2c0',sub=2,m=1);put("in",obj(B,"Лампа"))
LIN=[lamp("in","POINT","Лампа в кабинете",(-2.6,12.6,8.2),620,(1,.84,.60),size=1.2),lamp("in","POINT","Свет на лицо",(1.8,7.0,7.6),150,(1,.90,.76),size=1.2)]
B=MB();x,y=1.62,10.15;[B.cone((x,y,3.0+.62*i),(x,y,3.58+.62*i),.92-.24*i,.92-.24*i,['b9b0b4','a8a0a8','c4bcc0'][i],k=22) for i in range(3)];[B.ball((x+(.92-.24*i)*cos(a),y+(.92-.24*i)*sin(a),3.58+.62*i),(.12,.12,.10),'d8d0d4',sub=1) for i in range(3) for a in np.linspace(0,2*pi,13)[:-1]];B.cone((x,y,4.80),(x,y,5.45),.07,.07,'c8303a',k=8);[B.cone((x-.55+.3*i,y-.95,4.95),(x-.2+.25*i,y-.85,3.6),.012,.012,'ffffff',k=4) for i in range(5)];B.box((x,8.75,3.50),(1.95,.07,.92),'fffdf2',r=(-.16,0,0),b=.02);put("cake",obj(B,"Пыльный торт"),text("1-му",(x,8.66,3.70),.40,'c8303a',ex=.01),text("посетителю",(x,8.70,3.31),.29,'2a2f45',ex=.01))
# ставня с тенью
SHT=empty("Ставня",(0,FY+.45,0));B=MB();B.box((0,0,(WZ0+WZ1)/2),(5.3,.10,WZ1-WZ0+.1),'ffdc92',m=1);o=obj(B,"Матовое стекло");o.parent=SHT;put("shut",o);B=MB();[B.box((sx*1.3,-.08,(WZ0+WZ1)/2),(.12,.08,5.3),'8a5630') for sx in(-1,1)];B.box((0,-.08,WZ0+.2),(5.3,.10,.36),'8a5630');o=obj(B,"Рейки ставни");o.parent=SHT;put("shut",o)
def sil(c='2a1838'):
    """тень чудовища: рога, лохматая голова, плечи"""
    B=MB();P=[];n=44
    for i in range(n):a=2*pi*i/n;k=1.0+.13*(i%2)*(1 if sin(a)>-.3 else 0);P.append((1.02*k*cos(a),0,3.55+.95*k*sin(a)))
    B.add(P,[tuple(range(n))],c);B.add([(-2.0,0,0),(2.0,0,0),(1.95,0,1.7),(1.25,0,2.7),(-1.25,0,2.7),(-1.95,0,1.7)],[(0,1,2,3,4,5)],c)
    for sx in(-1,1):B.add([(sx*.40,0,4.2),(sx*.92,0,3.95),(sx*1.42,0,4.75),(sx*1.18,0,5.5),(sx*1.12,0,4.9)],[(0,1,2,3,4)],c)
    return B
def claw_(c='2a1838'):
    B=MB();B.add([(-.32,0,0),(.32,0,0),(.24,0,1.5),(-.24,0,1.5)],[(0,1,2,3)],c);n=16;B.add([(.52*cos(2*pi*i/n),0,1.7+.46*sin(2*pi*i/n)) for i in range(n)],[tuple(range(n))],c)
    for i in range(4):a=-.75+.5*i;d=Vector((sin(a),0,cos(a)));p=Vector((0,0,1.75))+d*.35;s_=Vector((cos(a),0,-sin(a)))*.15;B.add([tuple(p-s_),tuple(p+s_),tuple(p+d*1.15+s_*.6)],[(0,1,2)],c)
    return B
TEN=empty("Тень в окошке",(0,FY+.33,WZ0-.4));o=obj(sil(),"Тень: туловище");o.parent=TEN;o.visible_shadow=False;put("shut",o);TCL=[]
for sx in(-1,1):e=empty("Тень: лапа",(sx*1.75,-.02,1.35));e.parent=TEN;o=obj(claw_(),"Тень: когти");o.parent=e;o.visible_shadow=False;put("shut",o);TCL.append(e)
HRN=empty("Огромная тень",(0,18.1,1.6));o=obj(sil('1c1230'),"Огромная тень тело");o.parent=HRN;put("horns",o);HCL=[]
for sx in(-1,1):e=empty("Огромная лапа",(sx*1.75,-.02,1.35));e.parent=HRN;o=obj(claw_('1c1230'),"Огромные когти");o.parent=e;put("horns",o);HCL.append(e)
# ================================================================ толпа в шапках
def wn(seed,mode):
    q_=random.Random(seed*3+1);B=person(seed,mode);c=q_.choice(['e8463c','3f8fd8','4fb56a','ffcf45','8a5ac8','ff8ac0','ffffff']);c2=q_.choice(['ffffff','ffcf45','2a2f45']);y_=5.72
    if c==c2:c2='2a2f45'
    B.ball((0,.03,y_+.05),(.76,.74,.62),c,sub=2);B.box((0,.02,y_-.02),(1.46,1.40,.34),c2,b=.08);B.ball((0,.03,y_+.78),(.24,.24,.24),c2,sub=2);[B.cone((.74*cos(a),.70*sin(a),4.52),(.74*cos(a+.6),.70*sin(a+.6),4.52),.17,.17,c,k=6) for a in np.linspace(0,2*pi,11)[:-1]];B.box((.42,-.62,4.05),(.32,.14,.95),c,r=(0,-.1,0),b=.03);return mesh(B,"Зимний житель")
W_up=[wn(s,1) for s in(1,4,6,11)]+[wn(s,3) for s in(2,7,12,14)];W_dn=[wn(s,0) for s in(3,5,8,9,13,16,18,21)];HOPC=empty("Толпа прыгает");LNE=[]
for i in range(74):
    x=-1.0-2.62*i+q.uniform(-.25,.25);y=QY+q.uniform(-.35,.35);o=inst(W_dn[q.randrange(len(W_dn))] if i%9 else W_up[4+q.randrange(4)],(x,y,0),pi/2+q.uniform(-.28,.28),q.uniform(.92,1.05),"Толпа","В очереди");o["x"],o["y"]=x,y;o.parent=HOPC;LNE.append(o)
put("line",LNE);RWF=[]
for y in(4.7,7.0):
    for i in range(26):
        x=HX-34+i*2.75+(1.3 if y>5 else 0)+q.uniform(-.3,.3);o=inst((W_up+W_dn)[q.randrange(16)],(x,y,0),q.uniform(-.2,.2),q.uniform(.94,1.05),"Толпа","Ряд танцует");o.parent=HOPC;RWF.append(o)
put("rowf",RWF);FRT=[]
for y in(2.2,4.8):
    for i in range(20):
        x=-26+i*2.8+q.uniform(-.4,.4)
        if -5.4<x<5.6:continue
        o=inst((W_up+W_dn[:3])[q.randrange(11)],(x,y,0),-x*.012,q.uniform(.94,1.05),"Толпа","У окошка");o.parent=HOPC;FRT.append(o)
put("front",FRT)
# ================================================================ доска правил и знак «Живая очередь»
B=MB();x,y=BX,8.0;[B.cone((x+sx*5.0,y,0),(x+sx*5.0,y,10.4),.28,.25,'8a5630',k=10) for sx in(-1,1)];B.box((x,y-.1,6.6),(10.8,.5,7.2),'2f7f5a',b=.1);B.box((x,y-.40,6.6),(10.1,.14,6.5),'fffaf0',b=.05);B.box((x,y-.52,9.0),(9.4,.10,1.1),'c8303a',b=.04);B.box((x,y-.4,10.5),(11.4,1.2,.4),WHT,b=.12)
S_='2a2f45';px=x-2.9;B.ball((px,y-.55,5.3),(.42,.08,.44),S_,sub=2);B.box((px,y-.55,4.2),(.9,.10,1.3),S_,b=.08);[B.box((px+sx*.25,y-.55,3.2),(.32,.10,.95),S_,b=.05) for sx in(-1,1)];B.box((x-.75,y-.55,4.2),(1.5,.10,.30),'c8303a');B.add([(x+.0,y-.60,4.65),(x+.75,y-.60,4.2),(x+.0,y-.60,3.75)],[(0,1,2)],'c8303a')
n=30;B.add([(x+2.7+1.55*cos(2*pi*i/n),y-.56,4.2+1.35*sin(2*pi*i/n)) for i in range(n)],[tuple(range(n))],S_);[B.add([(x+1.65+i*.42,y-.60,5.02),(x+2.05+i*.42,y-.60,5.02),(x+1.85+i*.42,y-.60,4.42)],[(0,1,2)],'ffffff') for i in range(5)];[B.add([(x+1.75+i*.42,y-.60,3.42),(x+1.95+i*.42,y-.60,4.0),(x+2.15+i*.42,y-.60,3.42)],[(0,1,2)],'ffffff') for i in range(4)]
put("rule",obj(B,"Доска правил"),text("ПРАВИЛА ПРИЁМА",(x,y-.62,9.0),.86,'fff6e2',ex=.02),text("1 ЧЕЛОВЕК В ДЕНЬ",(x,y-.52,7.2),1.02,'2a2f45',ex=.02));B=MB();x,y=HX+3.0,-2.8;[B.cone((x+sx*2.3,y+.1,0),(x+sx*2.3,y+.1,7.0),.17,.15,'8a5630',k=10) for sx in(-1,1)];B.box((x,y-.10,4.4),(5.6,.22,1.35),'fffaf0',b=.06);B.box((x,y-.16,4.4),(5.3,.18,1.05),'3f8fd8',b=.04);[B.ball((x+sx*2.3,y+.1,7.05),(.24,.24,.14),WHT,sub=2) for sx in(-1,1)];put("live",obj(B,"Столбики знака"),text("ОЧЕРЕДЬ",(x,y-.28,4.40),.92,'ffffff',ex=.02));LIV=empty("Доска ЖИВАЯ",(x-2.3,y-.12,6.55));B=MB();B.box((2.3,0,-.55),(5.6,.22,1.45),'fffaf0',b=.06);B.box((2.3,-.06,-.55),(5.3,.18,1.15),'2f9f5a',b=.04);B.ball((0,-.18,0),(.10,.08,.10),'8d95a3',sub=2);o=obj(B,"Дощечка ЖИВАЯ");o.parent=LIV;t_=text("ЖИВАЯ",(2.3,-.18,-.55),1.05,'ffffff',ex=.02);t_.parent=LIV;put("live",o,t_)
# стульчик, термос, плед
B=MB();x,y=HX+1.6,-3.2;[B.cone((x+sx*.7,y+sy*.55,0),(x-sx*.7,y+sy*.55,1.55),.08,.08,'8d95a3',k=7) for sx in(-1,1) for sy in(-1,1)];B.box((x,y,1.62),(1.8,1.4,.12),'3f8fd8',b=.04);B.cone((x+2.0,y-.2,0),(x+2.0,y-.2,1.5),.34,.34,'e8463c',k=16);B.cone((x+2.0,y-.2,1.5),(x+2.0,y-.2,1.9),.30,.26,'c4ccd6',k=16);B.cone((x+2.8,y-.4,0),(x+2.8,y-.4,.42),.22,.27,'ffffff',k=14);put("chair",obj(B,"Стульчик и термос"))
STM=empty("Штамп",(HX,-3.9,7.6));B=MB();[B.box((0,0,0),(.62,.24,3.4),'e8263a',r=(0,sx*pi/4,0),b=.06) for sx in(-1,1)];o=obj(B,"Крест","Реквизит");o.parent=STM;o.visible_shadow=False;put("stamp",o)
# ================================================================ дача
B=MB();x,y=DX+0,DY+8;W1,W2='b9783f','a8693a'
for i in range(9):B.box((x,y,.7+i*.95),(13,8,.98),[W1,W2][i%2],b=.12)
for sx in(-1,1):B.box((x+sx*3.75,y,11.0),(9.0,9.6,.45),'8a3a34',r=(0,sx*.62,0),b=.05);B.box((x+sx*3.75,y,11.42),(9.1,9.8,.50),WHT,r=(0,sx*.62,0),b=.16)
for i in range(5):B.box((x,y-3.9,9.2+i*.95),(12.2-2.6*(i+.4),.4,1.0),W1)
B.box((x-3.4,y-4.06,4.6),(3.0,.2,3.0),'ffffff',b=.04);B.box((x-3.4,y-4.14,4.6),(2.5,.14,2.5),'ffd884',m=1);B.box((x-3.4,y-4.22,4.6),(.12,.1,2.5),'ffffff');B.box((x-3.4,y-4.22,4.6),(2.5,.1,.12),'ffffff');[B.box((x-3.4+sx*1.9,y-4.1,4.6),(.7,.16,3.0),'3f8fd8',b=.04) for sx in(-1,1)];B.box((x+2.6,y-4.1,3.2),(2.8,.24,5.6),'3f8f5a',b=.05);B.ball((x+1.6,y-4.3,3.1),(.15,.15,.15),'ffcf45',sub=2);B.box((x+2.6,y-5.4,.35),(4.4,2.8,.7),'c8a070',b=.06);B.box((x+4.2,y+1.5,13.2),(1.5,1.5,4.4),'b8604a',b=.05);B.box((x+4.2,y+1.5,15.5),(1.8,1.8,.3),WHT,b=.08)
for i in range(22):                                                          # забор
    fx_=DX-17+i*1.55
    if 9.6<fx_-DX<13.4:continue
    B.box((fx_,DY-1.6,1.3),(1.0,.2,2.6),'5fa86a',b=.05);B.box((fx_,DY-1.6,2.75),(.72,.2,.72),'5fa86a',r=(0,pi/4,0));B.ball((fx_,DY-1.6,3.18),(.36,.22,.13),WHT,sub=2)
B.box((DX-3.6,DY-1.45,1.0),(26,.14,.26),'4a8a54');B.box((DX-3.6,DY-1.45,2.1),(26,.14,.26),'4a8a54')
gx,gy=DX+8.6,DY-7.4;B.box((gx,gy,1.9),(2.6,1.3,.7),'3a3a44',b=.06);[B.cone((gx+sx*1.1,gy+sy*.5,0),(gx+sx*1.0,gy+sy*.45,1.6),.08,.08,'3a3a44',k=6) for sx in(-1,1) for sy in(-1,1)];B.box((gx,gy,2.24),(2.3,1.0,.08),'ff7a2a',m=1);[(B.cone((gx-.85+.42*i,gy-1.1,2.5),(gx-.85+.42*i,gy+1.0,2.5),.035,.035,'c4ccd6',k=5),[B.ball((gx-.85+.42*i,gy-.55+.36*j,2.5),(.17,.17,.17),['a8502a','c86a3a'][j%2],sub=1) for j in range(4)]) for i in range(5)]
sx_,sy_=DX-7.6,DY-7.0;[B.ball((sx_,sy_,z),(s,s,s*.92),WHT,sub=3) for z,s in((1.3,1.55),(3.4,1.10),(4.95,.74))];B.cone((sx_,sy_-.7,5.0),(sx_,sy_-1.5,4.9),.15,.02,'ff8a2a',k=8);[B.ball((sx_+k*.26,sy_-.66,5.2),(.09,.07,.09),'20202a',sub=1) for k in(-1,1)];B.cone((sx_,sy_,5.5),(sx_,sy_,6.3),.62,.52,'e8463c',k=14);[B.cone((sx_+k*1.0,sy_,3.7),(sx_+k*2.4,sy_-.2,4.7),.07,.05,'6a4a2a',k=5) for k in(-1,1)]
for i in range(5):
    B.box((DX-14.5+i*2.3,DY+3.2,.25),(1.7,5.4,.5),'6a4a34',b=.08);B.box((DX-14.5+i*2.3,DY+3.2,.52),(1.6,5.2,.18),WHT,b=.08)
B.box((DX-14.4,DY-8.4,1.0),(1.7,3.6,.18),'ffcf45',r=(.22,0,0),b=.06);B.box((DX-14.4,DY-6.4,2.1),(1.7,.2,2.4),'ffcf45',r=(.45,0,0),b=.06);[B.cone((DX-14.4+k*.8,DY-9.6+3.4*j,0),(DX-14.4+k*.8,DY-9.6+3.4*j,1.1),.07,.07,'c4ccd6',k=6) for k in(-1,1) for j in(0,1)]
put("dacha",obj(B,"Дача дяди Гены"),text("ДАЧА №1",(x+2.6,y-4.4,7.1),1.02,'fff6e2',ex=.02));[put("dacha",inst(pine,(DX+q.choice([-1,1])*q.uniform(13,30),DY+q.uniform(9,18),0),i,q.uniform(1.6,2.6),n="Ель")) for i in range(9)];lamp("dacha","POINT","Угли",(gx,gy-1.0,3.2),160,(1,.5,.2),size=.6)
# ================================================================ старая фотография
B=MB();B.box((PHX,4.6,7),(40,.4,30),'4f7a68');[B.box((PHX-18+i*3,4.36,7),(1.2,.06,30),'5a8a76') for i in range(13)]
SP='e6cba0';x,z=PHX,6.6;B.box((x,2.6,z),(10,.2,12),SP);B.box((x,2.44,1.95),(10,.1,2.8),'bd9a68');[B.cone((x+sx*3.6,2.3,1.6),(x+sx*3.6,2.3,11.6),.62,.55,'e2caa0',k=14) for sx in(-1,1)];[B.box((x+sx*3.6,2.3,z_),(1.7,.9,.5),'e2caa0',b=.05) for sx in(-1,1) for z_ in(1.5,11.4)];B.box((x,1.4,2.9),(9.6,2.6,.5),'8f7048')
for a_,b_,c_,d_ in((0,6.9,12.4,1.5),(0,-6.9,12.4,1.5)):B.box((x+a_,.6,z+b_),(c_,1.2,d_),'c98a1e',b=.18);B.box((x+a_,-.02,z+b_*.94),(c_-1.4,.3,.34),'ffd86a',b=.08)
for sx in(-1,1):B.box((x+sx*5.65,.6,z),(1.5,1.2,13.2),'c98a1e',b=.18);B.box((x+sx*5.05,-.02,z),(.34,.3,12.6),'ffd86a',b=.08);[B.ball((x+sx*5.7,-.1,z+sz*6.9),(.72,.4,.72),'ffd86a',sub=3) for sz in(-1,1)]
B.box((x,-.1,-1.35),(5.4,.24,1.0),'ffd86a',b=.08);put("ph",obj(B,"Рамка с фотографией"),text("1968",(x,-.28,-1.35),.66,'5a3a1e',ex=.02))
lamp("ph","POINT","Свет на фото",(PHX-7,-14,16),9000,(1,.86,.64),size=4.);lamp("ph","POINT","Свет на фото 2",(PHX+8,-10,5),3200,(1,.80,.56),size=4.)
# ================================================================ тетрадка крупно
B=MB();B.box((NX,.6,5.0),(26,.3,30),'8a5630');[B.box((NX-12+i*2.4,.42,5),(.10,.1,30),'7a4a28') for i in range(11)];B.box((NX,.2,5.2),(12.6,.4,13.4),'3f6fb0',b=.15);B.box((NX,-.05,5.2),(12.0,.3,12.8),'fffdf4',b=.05);[B.box((NX,-.22,10.0-.62*i),(11.2,.02,.03),'b8d0ea') for i in range(17)];B.box((NX-4.7,-.22,5.2),(.05,.02,12.6),'f0909a');[B.cone((NX-6.0,-.3,11.0-.9*i),(NX-6.0,.5,11.0-.9*i),.12,.12,'8d95a3',k=8) for i in range(13)]
put("nb",obj(B,"Тетрадка"),text("ЗАПИСЬ НА ТАНЦЫ",(NX+.1,-.26,10.35),.66,'c8303a',ex=.01));RWT=[]
for i,(a_,b_) in enumerate((("ИМЯ:","БАБУШКА"),("РОСТ:","152"),("ВЕС:","48 КГ"))):
    z=8.0-2.05*i;L=[text(a_,(NX-2.55,-.26,z),.78,'5a6a8a',ex=.01),text(b_,(NX+1.35,-.26,z),1.04,'22357c',ex=.012)];RWT.append(L);put("nb",L)
UND=[]
for j,z in enumerate((3.10,2.72)):e=empty("Черта",(NX-1.0,-.30,z));B=MB();[B.box((.24+.47*i,0,.03*sin(i*1.7+j)),(.52,.05,.13),'e8263a') for i in range(10)];o=obj(B,"Красная черта");o.parent=e;put("nb",o);UND.append(e)
PNC=empty("Карандаш",(NX,-.4,3));B=MB();B.cone((0,0,0),(.42,-.5,.55),.02,.20,'f4d8b0',k=6);B.cone((.42,-.5,.55),(3.0,-3.6,3.9),.20,.20,'ffc83a',k=6);B.cone((3.0,-3.6,3.9),(3.2,-3.84,4.16),.22,.22,'c4ccd6',k=10);B.ball((3.3,-3.95,4.3),(.22,.22,.22),'ff8aa0',sub=2);B.cone((0,0,0),(.12,-.14,.16),.01,.07,'e8263a',k=6);o=obj(B,"Карандаш крупно","Реквизит");o.parent=PNC;put("nb",o)
lamp("nb","POINT","Свет на тетрадь",(NX-8,-15,17),5600,(1,.92,.80),size=4.);lamp("nb","POINT","Свет на тетрадь 2",(NX+9,-12,3),1500,(.86,.92,1),size=4.)
# ================================================================ реквизит на актёрах
D_=DIM["human"];HZ=D_["hipz"]+D_["neck"];R0=M.rest(D_);h0=R0["faR"][2]-D_["fa"]
SCF=dict(hero='e8463c',timka='4fb56a',sister='ff8ac0',mama='ffffff',courier='3f8fd8',cop='ffcf45',gran='4fb56a',mayor='c8303a',gena='4fb56a')
for w,c in SCF.items():
    if w in ACT:z=HZ-.06;B=MB();X_.ring_(B,.82,.68,0,z,.20,c,None,20);B.box((.45,-.72,z-.55),(.38,.16,1.0),c,r=(0,-.12,0),b=.05);B.box((.48,-.74,z-.92),(.40,.17,.12),'ffffff' if c!='ffffff' else 'e8463c',r=(0,-.12,0));o=obj(B,"Шарф "+w,"Реквизит");bonechild(o,ACT[w][0],"chest");put("scf_"+w,o)
for w,nmb in(("mayor","1"),("cop","2"),("courier","3"),("mama","4")):
    if w in ACT:B=MB();x=-1.34;B.box((x,-.62,h0-.12),(1.15,.06,1.35),'fffdf2',b=.03);B.box((x,-.66,h0+.38),(1.0,.03,.20),'c8303a');o=obj(B,"Талончик "+w,"Реквизит");bonechild(o,ACT[w][0],"hdR");t_=text(nmb,(x,-.68,h0-.24),.72,'2a2f45',"Реквизит",ex=.012);bonechild(t_,ACT[w][0],"hdR");put("tk_"+w,o,t_)
if "gena" in ACT:
    B=MB();x=-1.34;B.cone((x,-.05,h0-3.0),(x,-.05,h0+6.2),.10,.10,'8a5630',k=8);B.box((x,-.12,h0+5.7),(5.6,.2,2.4),'fffaf0',b=.08);B.box((x,-.18,h0+5.7),(5.2,.18,2.0),'e8463c',b=.05);o=obj(B,"Табличка конца","Реквизит");L=[o]
    for s_,z,h in(("КОНЕЦ",.42,.86),("ОЧЕРЕДИ",-.48,.78)):L.append(text(s_,(x,-.30,h0+5.7+z),h,'ffffff',"Реквизит",ex=.015))
    [bonechild(o_,ACT["gena"][0],"hdR") for o_ in L];put("tail",L);B=MB();B.cone((0,.02,HZ+1.10),(0,.02,HZ+1.16),1.75,1.70,'f2d27a',k=30);B.cone((0,.02,HZ+1.12),(0,.02,HZ+1.78),.86,.66,'f2d27a',k=24,sm=True);B.cone((0,.02,HZ+1.14),(0,.02,HZ+1.34),.88,.86,'c8303a',k=24);o=obj(B,"Соломенная шляпа","Реквизит");bonechild(o,ACT["gena"][0],"head");put("straw",o)
if "hud" in ACT:
    Dh=DIM["hud"];Rh=M.rest(Dh);hh=Rh["faR"][2]-Dh["fa"];B=MB();x=-(Dh["shx"]+.12);B.cone((x+.05,-.42,hh-.62),(x-.10,.55,hh+.95),.07,.07,'ffc83a',k=6);B.cone((x+.05,-.42,hh-.62),(x+.07,-.56,hh-.82),.07,.01,'f4d8b0',k=6);o=obj(B,"Карандаш монстра","Реквизит");bonechild(o,ACT["hud"][0],"hdR");put("pen",o)
B=MB();B.box((-.5,9.9,3.08),(2.4,1.7,.14),'3f6fb0',b=.04);B.box((-.5,9.88,3.17),(2.25,1.6,.08),'fffdf4');[B.box((-.5,9.35+.2*i,3.22),(1.9,.03,.01),'8ab0da') for i in range(6)];put("pen",obj(B,"Тетрадка на прилавке"))
# снег, пар, слёзы, конфетти, блики
SNE=empty("Снег у людей");SNA=flakes("snow","conf",90,(-22,22,-6.5,6.5,-13,13),3,3,.13,('ffffff','e6f0ff','f4f8ff'));[setattr(o,"parent",SNE) for o in SNA];SNB=flakes("snow","conf",220,(-160,-12,-2,34,-30,30),3,4,.34,('ffffff','e6f0ff','f4f8ff'))
CNE=empty("Конфетти у людей");CNF=flakes("conf","conf",150,(-14,14,-16,4,-10,10),3,7,.30);[setattr(o,"parent",CNE) for o in CNF]
B=MB();B.ball((0,0,0),(.5,.5,.42),'ffffff',sub=3);PM_=mesh(B,"Пар");PUF=[inst(PM_,(0,0,0),0,.0001,"Реквизит","Пар") for _ in range(26)];[setattr(o,"visible_shadow",False) for o in PUF];put("puf",PUF)
B=MB();B.ball((0,0,0),(.13,.13,.17),'8fd8ff',sub=2);B.cone((0,0,.08),(0,0,.34),.10,.01,'8fd8ff',k=8,sm=True);TM_=mesh(B,"Слеза");TRS=[inst(TM_,(0,0,0),0,.0001,"Реквизит","Слеза") for _ in range(12)];[setattr(o,"visible_shadow",False) for o in TRS];put("tears",TRS)
B=MB();B.add([((1.25 if k%2==0 else .17)*cos(k*pi/4),0,(1.25 if k%2==0 else .17)*sin(k*pi/4)) for k in range(8)],[tuple(range(8))],'ffffff',m=1);GL_=[obj(B,"Блик","Реквизит")]+[None];GL_[1]=bpy.data.objects.new("Блик 2",GL_[0].data);coll("Реквизит").objects.link(GL_[1]);[setattr(o,"visible_shadow",False) for o in GL_];put("glint",GL_)
noshadow("Снег у","Пар","Слеза","Блик","Тень","Огромн")
# ================================================================ планы
arr=lambda v,n:np.asarray(v,float) if isinstance(v,(list,np.ndarray)) and len(v)==n else np.full(n,float(v))
def bpos(x,who,b,off=(0,0,0)):
    a=x.pres[who];L=np.array(a["loc"],float);rz=np.radians(np.array(a["rz"],float));sc=a["sc"];P=np.array([np.asarray(p[b][0])+np.asarray(p[b][1])@np.array(off,float) for p in a["poses"]],float)*sc;return np.stack([L[:,0]+P[:,0]*np.cos(rz)-P[:,1]*np.sin(rz),L[:,1]+P[:,0]*np.sin(rz)+P[:,1]*np.cos(rz),L[:,2]+P[:,2]],1)
EIN=[l.data.energy for l in LIN]
def hook(q,x):
    f0,n,fr,u,t=x.f0,x.n,x.fr,x.u,x.t;D=q["dur"];nm=q["name"];g=lambda k,d=None:q.get(k) if q.get(k) is not None else d;on=set();st=q["set"];T=q["t"]+t
    if st=="st":on|={"st","snow"}
    if st in("ph","nb"):on|={st}
    if st=="st" and nm not in("Был худой","В очках","И плакал","Никто не дошёл","Никого не ел"):on|={"psa"}      # объявление видно только после разгадки
    c=g("crowd");on|={c} if c else set()
    cx=float(np.mean(np.asarray(x.l)[:,0])) if st=="st" else 0.
    near0=st=="st" and cx>-40
    if near0:on|={"in"}
    if near0 and (g("shut",1)==1 or 0<g("shut",1)<1):on|={"shut"}
    for k_ in("rule","live","chair","stamp","dacha","straw","cake","pen","conf","horns","tears"):
        if g(k_) is not None:on|={k_}
    if g("tail") and "gena" in x.pres:on|={"tail"}
    if g("tick"):on|={"tk_"+w for w in x.pres if "tk_"+w in GR}
    if g("glint") is not None or g("shine") is not None:on|={"glint"}
    if g("steam"):on|={"puf"}
    for w in x.pres:
        if "scf_"+w in GR:on|={"scf_"+w}
    for k_ in GR:vis(GR[k_],f0,k_ in on)
    if c=="line":                                       # на местах героев толпу убираем
        for o in LNE:
            hit=any(abs(float(np.mean(np.array(a["loc"])[:,0]))-o["x"])<2.05 and abs(float(np.mean(np.array(a["loc"])[:,1]))-o["y"])<2.7 and np.ptp(np.array(a["loc"])[:,0])<3 for a in q["actors"])
            if hit or o["x"]>-2.2 and near0:vis([o],f0,False)
    J=0*t
    if g("hop"):
        if q.get("dance"):Pb,ph=G.beat[q["dance"][0]];J=.75*np.abs(np.sin(pi*((t+q["dance"][1]-ph)/Pb)))
        else:J=.8*np.abs(np.sin(pi*t/.42))
    key(HOPC,"location",2,fr,J)
    # часы
    c_=g("clk",(12,5));a=2*pi*((c_[0]%12)+c_[1]/60)/12;b=2*pi*c_[1]/60;key(HND[0],"rotation_euler",1,[f0],[a]);key(HND[1],"rotation_euler",1,[f0],[b])
    # ставня и тень на ней
    sh=g("shut",1);v=0*t
    if 0<sh<1:w=np.clip((t-sh)/.46,0,1);v=6.2*w*w*(3-2*w)
    key(SHT,"location",2,fr,v);key(TEN,"location",2,fr,WZ0-.4+v+.10*np.sin(T*2.1));key(TEN,"location",0,fr,.22*np.sin(T*1.3));k_=.86+.05*np.sin(T*1.7);[key(TEN,"scale",i,fr,k_) for i in(0,2)]
    for e,sx in zip(TCL,(-1,1)):key(e,"rotation_euler",1,fr,sx*(.35+.35*np.sin(T*3.1+sx)))
    # огромная тень за спиной в финале
    if g("horns"):
        w=sm((t-.85)/.45);[key(HRN,"scale",i,fr,1.05+.75*w) for i in(0,2)];key(HRN,"location",0,fr,.3*np.sin(T*2.));key(HRN,"location",2,fr,2.6-1.1*w)
        for e,sx in zip(HCL,(-1,1)):key(e,"rotation_euler",1,fr,sx*(1.9-1.35*w+.10*np.sin(T*7+sx)))
    # свет в кабинете
    dm=g("dim");k_=np.ones(n)
    if dm is not None:k_=np.where(t<.55,1.,np.where((t<.63)|((t>.70)&(t<.76)),.10,dm))
    if 0<sh<1:k_=np.where(t<g("lampk",9),.15,np.clip(.15+.85*(t-g("lampk"))/.35,0,1))
    [crv(l.data,"energy",0,fr,e_*k_) for l,e_ in zip(LIN,EIN)]
    # дощечка «ЖИВАЯ» срывается
    if g("live"):w=t-g("fall",9);key(LIV,"rotation_euler",1,fr,np.where(w>0,1.32*(1-np.exp(-5.2*w)*np.cos(w*13)),0))
    if g("stamp") is not None:w=(t-g("stamp"));k_=np.where(w<0,.0001,np.where(w<.10,3.2-2.2*w/.10,1.+.06*np.exp(-9*np.maximum(0,w-.1))*np.sin(w*50)));k_=np.where(w>.95,np.maximum(.0001,1-(w-.95)/.12),k_);[key(STM,"scale",i,fr,k_) for i in range(3)]
    # тетрадка
    if g("rows"):
        for L,t0 in zip(RWT,q["rows"]):vis(L,f0,t0<0);vis(L,f0+int(round(t0*30)),True) if t0>=0 else None
        ud=g("und",(9.,9.));PX0=NX-1.0;tip=np.stack([0*t+NX+2.4,0*t-.34,0*t+2.2],1)
        for e,t0,z in zip(UND,ud,(3.10,2.72)):
            w=np.clip((t-t0)/.30,0,1) if t0>=0 else np.ones(n);k_=1-(1-w)**1.6;[key(e,"scale",ax_,fr,np.maximum(.0001,k_) if ax_==0 else np.where(k_<.02,.0001,1.)) for ax_ in(0,2)];m_=(t>=t0-.12)&(t<=t0+.45) if t0>=0 else np.zeros(n,bool);tip[m_]=np.stack([PX0+4.7*k_[m_],0*t[m_]-.34,0*t[m_]+z],1)
        if len([z for z in q["rows"] if z>=0]):
            for i,t0 in enumerate(q["rows"]):w=(t>=t0-.10)&(t<t0+.62);tip[w]=np.stack([NX-.9+4.2*np.clip((t[w]-t0)/.45,0,1),0*t[w]-.34,0*t[w]+8.0-2.05*i-.2+.22*np.sin(t[w]*46)],1)
        K1=np.ones(3)/3;tip=np.stack([np.convolve(np.pad(tip[:,i],1,mode="edge"),K1,"valid") for i in range(3)],1);key3(PNC,"location",fr,tip)
    # снег и конфетти
    if st=="st":
        L=np.asarray(x.l);key(SNE,"location",0,[f0],[float(np.round(cx))]);cy_=float(np.asarray(x.p)[:,1].max());key(SNE,"location",1,[f0],[min(1.4,cy_+12.5)]);vis(SNA,f0,"snow" in on and cy_<-10.5);key(SNE,"location",2,[f0],[0.]);[(key(o,"location",2,fr,((j/3*26-T*3.0*(1+.12*j))%26)-0.),key(o,"location",0,fr,.5*np.sin(T*1.3+j*2))) for j,o in enumerate(SNA)];[(key(o,"location",2,fr,((j/3*60-T*6.5*(1+.12*j))%60)+0.),key(o,"location",0,fr,1.4*np.sin(T*.9+j*2))) for j,o in enumerate(SNB)]
    if g("conf"):key(CNE,"location",0,[f0],[float(np.round(cx))]);[(key(o,"location",2,fr,((j/3*20-T*4.2*(1+.12*j))%20)),key(o,"location",0,fr,.6*np.sin(T*1.6+j*2))) for j,o in enumerate(CNF)]
    # пар изо рта, из термоса, из трубы
    if g("steam"):
        src=[]
        for w,a in x.pres.items():
            if w in("hud","yng","dama"):continue
            src.append((bpos(x,w,"head",(.10,-1.02,.16)),.26*(a["sc"] if np.isscalar(a["sc"]) else 1.),math.radians(float(np.mean(a["rz"]))),.30))
        if g("dacha"):src=src[:1]+[(np.tile((DX+4.2,DY+9.5,15.8),(n,1)),2.1,0.,2.2),(np.tile((DX+8.6,DY-7.4,2.8),(n,1)),1.0,0.,2.0)]
        if g("chair"):src.append((np.tile((HX+4.4,-3.6,.6),(n,1)),.42,0.,1.5))
        for i,o in enumerate(PUF):
            if not src:break
            P0,s0,rz,vz=src[i%len(src)];j=i//len(src);ph=j*.37+.21*(i%len(src));p=((T/1.25+ph)%1.);idx=np.clip(np.arange(n)-(p*1.25*30).astype(int),0,n-1);d_=np.array([math.sin(rz),-math.cos(rz)]);P=P0[idx].copy();P[:,0]+=d_[0]*p*1.1+.2*np.sin(p*6+i)+(.9*p if s0<.4 else 0);P[:,1]+=d_[1]*p*1.1;P[:,2]+=vz*p*1.2;k_=s0*(.25+1.0*p)*np.clip((1-p)*2.6,0,1);key3(o,"location",fr,P);[key(o,"scale",k,fr,np.maximum(.0001,k_)) for k in range(3)]
    # слёзы
    if g("tears"):
        for i,o in enumerate(TRS):
            sx=-1 if i%2 else 1;P0=bpos(x,"hud","head",(sx*.52,-1.22,1.02));p=((T/.62+(i//2)/6.+.08*(i%2))%1.);idx=np.clip(np.arange(n)-(p*.62*30).astype(int),0,n-1);P=P0[idx].copy();P[:,0]+=sx*(.10+.9*p);P[:,1]-=.5*p;P[:,2]+=.9*p-3.6*p*p;k_=np.clip(p*8,0,1)*1.35;key3(o,"location",fr,P);[key(o,"scale",k,fr,np.maximum(.0001,k_)) for k in range(3)]
    # блик на очках / на объявлении
    gt=g("glint",g("shine"))
    if gt is not None:
        w=t-gt;k_=np.where((w>0)&(w<.5),np.sin(pi*np.clip(w/.5,0,1))**.7,.0001)
        for i,o in enumerate(GL_):
            P=bpos(x,"hud","head",((-1,1)[i]*.45+.22,-1.34,1.70)) if g("glint") is not None and "hud" in x.pres else np.tile((PX_+(-1.4,1.45)[i],FY-1.0,PZ+(1.2,-1.1)[i]),(n,1));key3(o,"location",fr,P);[key(o,"scale",j,fr,np.maximum(.0001,k_*(.62 if g("glint") is not None else 1.))) for j in range(3)];key(o,"rotation_euler",1,fr,w*3)
play(hook)
save("Town-E17",12,.5)
