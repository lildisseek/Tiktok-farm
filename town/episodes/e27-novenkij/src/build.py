"""«В этом городе» 27 «Новенький»: класс с дырой, школьный двор, спортзал, ночной стадион с комнатой под полем, концертный зал, площадь, гора-папа → Town-E27.blend"""
import sys;sys.path.insert(0,"/home/claude/town")
from sets import *
import cast2 as C2
begin(27,dict(nvk=K_(C2.NVK),mom=K_(C2.NMOM)),("day","night"));q=random.Random(8);beats(sup="supa",lux="lux",tt2="toctoc2")
CL,SY,GY,ST,CN,PT_=300,440,580,720,860,1000;GS=2.35;tree,pine,GRS,FLW=G.gn;BRK=('c8603a','b85432','d06c44','a84c2e')
def bricks(B,x0,x1,z0,z1,y,d=.7,seed=1,miss=.0,cols=BRK,s=(1.5,.72)):
    r=random.Random(seed);j=0;z=z0
    while z<z1-.1:
        x=x0+(-.75 if j%2 else 0)
        while x<x1:
            a,b=max(x,x0),min(x+s[0]-.08,x1)
            if b-a>.25 and r.random()>miss:B.box(((a+b)/2,y,z+s[1]/2),(b-a,d,s[1]-.08),r.choice(cols),b=.04)
            x+=s[0]
        z+=s[1];j+=1
# ================================================================ класс
X=CL;HX0,HX1,HZ=X-1.6,X+8.6,12.6;B=MB();y=9.0;W1,W2='f2d9a0','f7e3b4';B.box((X,y+.4,22),(32,.8,10.4),W1);[B.box((X-15+i*2.2,y-.04,22),(.9,.06,10.4),W2) for i in range(15)]
B.box(((X-16+HX0)/2,y+.4,8.5),(HX0-X+16,.8,17),W1);B.box(((X+16+HX1)/2,y+.4,8.5),(X+16-HX1,.8,17),W1);B.box(((HX0+HX1)/2,y+.4,HZ+2.2),(HX1-HX0,.8,4.4),W1)
for i in range(15):
    x=X-15+i*2.2
    if x<HX0-.5 or x>HX1+.5:B.box((x,y-.04,8.5),(.9,.06,17),W2)
for sx in(-1,1):B.box((X+sx*15.8,y-11,8.5),(.6,23,17),W2);B.box((X+sx*15.4,y-11,.6),(.4,23,1.2),'c98a5a',b=.04)
B.box((X-8.6,y-.1,.6),(14,.5,1.2),'c98a5a',b=.05);B.box((X+12.2,y-.1,.6),(7.2,.5,1.2),'c98a5a',b=.05);[B.box((X-15+.96+i*1.92,y-16,-.13),(1.88,34,.26),('b98252','ad7848','c18a5a')[i%3],b=.03) for i in range(17)]
B.box((X-8.4,y-.35,8.4),(11.2,.3,6.0),'8a5630',b=.06);B.box((X-8.4,y-.53,8.4),(10.4,.12,5.2),'2f6a4a');B.box((X-8.4,y-.8,5.3),(10.4,.7,.2),'a8683c');put("cls",obj(B,"Класс"),text("3 «Б»",(X-8.4,y-.63,9.5),1.5,'f4f4ea',ex=.01),text("НОВЕНЬКИЙ",(X-8.4,y-.63,7.3),1.0,'ffe27a',ex=.01));tri("cls",X,0,.98)
B=MB();B.box(((HX0+HX1)/2,y+.4,HZ/2),(HX1-HX0,.8,HZ),W1);[B.box((X-15+i*2.2,y-.04,HZ/2),(.9,.06,HZ),W2) for i in range(15) if HX0-.5<=X-15+i*2.2<=HX1+.5];B.box(((HX0+HX1)/2,y-.1,.6),(HX1-HX0,.5,1.2),'c98a5a',b=.05);B.box((X+3.4,y-.1,8.6),(5.6,.3,3.8),'8a5a34',b=.05);B.box((X+3.4,y-.28,8.6),(5.0,.1,3.2),'bfe3f2');[B.ball((X+2.2+i*1.3,y-.34,8.2+.6*(i%2)),(.6,.05,.4),'5fae5a',sub=2) for i in range(3)];put("clo",obj(B,"Стена цела"))
B=MB();bricks(B,HX0-.5,HX0+1.3,0,HZ+.4,y+.4,.72,3,.42);bricks(B,HX1-1.3,HX1+.5,0,HZ+.4,y+.4,.72,5,.42);bricks(B,HX0,HX1,HZ-1.1,HZ+.5,y+.4,.72,7,.40);r=random.Random(4)
for i in range(46):x,yy=r.uniform(HX0-1,HX1+1),r.uniform(3.2,8.6);B.box((x,yy,.3+.25*(i%3)),(1.4,.7,.64),r.choice(BRK),r=(r.uniform(-.4,.4),r.uniform(-.4,.4),r.uniform(0,3)),b=.04)
for i in range(10):x,yy=r.uniform(HX0,HX1),r.uniform(4,8);B.box((x,yy,.5),(r.uniform(1.2,2.4),r.uniform(.8,1.6),.3),r.choice((W1,W2)),r=(r.uniform(-.5,.5),r.uniform(-.4,.4),r.uniform(0,3)),b=.05)
put("clh",obj(B,"Дыра и кирпичи"));B=MB();B.box((X+3.4,40,10),(60,.4,44),'a8dcf4',m=1);B.box((X+3.4,26,-.3),(60,28,.4),'86c45a');[B.ball((X-8+i*6,34,18+2*(i%2)),(3.2,.6,1.4),'ffffff',sub=2,m=1) for i in range(5)];put("cls",obj(B,"Небо за стеной"));[put("cls",inst(tree,(X+x,30,0),i,1.9,n="Дерево за окном")) for i,x in enumerate((-6,11,15))];lp("cls","sun","POINT","Свет из дыры",(X+3,20,14),3000,(1,.95,.84),size=4.)
BM=[(lambda B,c:(B.box((0,0,0),(1.4,.7,.64),c,b=.05),B)[-1])(MB(),c) for c in BRK];BM=[mesh(b,"Кирпич %d"%i) for i,b in enumerate(BM)];BRL=[]
for i in range(44):o=inst(BM[i%4],(0,0,-30),0,.0001,"Реквизит","Летит кирпич");o.rotation_euler=(q.uniform(0,6),q.uniform(0,6),q.uniform(0,6));BRL.append(o)
put("brs",BRL);DUST=puffs("dst",22,'d8c8a8',1.1,"Пыль")
DSK=me("Парта",table,4.2,2.2,2.5,'d8a060','8a5630');CHM=me("Стул школьный",chair,'c98a48');[put("cls",inst(DSK,(X+x,yy+2.6,0),0,1.,n="Парта"),inst(CHM,(X+x,yy+.1,0),pi,1.,n="Стул")) for x,yy in((-4.6,-3.4),(-.6,-4.2),(3.0,-3.2))];put("cls",inst(me("Стол учителя",table,5.2,2.6,2.9,'a8683c'),(X-10.4,5.0,0),0,1.,n="Стол"));pr("chr","стульчик",CHM,(X+.6,-1.4,0),-20,.8)
# рама стены на шее
B=MB();w,h=5.4,4.8
for sx in(-1,1):bricks(B,sx*w-(1.5 if sx>0 else 0),sx*w+(1.5 if sx<0 else 0),-h,h,0,.8,sx+4,.0);B.box((sx*(w-.75),-.44,0),(1.3,.10,2*h-.5),W1)
bricks(B,-w,w,h-1.4,h,0,.8,8,.12);bricks(B,-w,w,-h,-h+1.4,0,.8,9,.12);B.box((0,-.44,h-.75),(2*w-.6,.10,1.1),W1);B.box((0,-.44,-h+.75),(2*w-.6,.10,1.1),W1);[B.box((-4.4+2.2*i,-.50,-h+.75),(.8,.04,1.1),W2) for i in range(5)];B.box((-w+.9,-.60,1.6),(1.5,.14,1.9),'8a5a34',b=.04);B.box((-w+.9,-.69,1.6),(1.2,.06,1.6),'fff6e6');pr("frm","кусок стены",B,(X,8,10))
B=MB();B.cone((0,0,-2.4),(0,0,.0),.10,.10,'4fae5a',k=7);[B.ball((.30*cos(a),.30*sin(a),.42),(.34,.34,.62),'e8364a',sub=2) for a in(0,1.57,3.14,4.71)];B.ball((0,0,.3),(.42,.42,.44),'d02a3e',sub=2);[B.ball((sx*.45,0,-1.4),(.16,.10,.80),'3f9a4a',sub=2,r=(0,sx*.5,0)) for sx in(-1,1)];pr("flw","тюльпан",B,(X,0,5),0,1.7)
# ================================================================ двор и школа
sky_day();sky_night();put("yd",obj(disc('8ecb60',900,-.18,SY),"Двор"));B=MB();[B.box((SY-19+i*2.6,-9+j*2.6,-.08),(2.54,2.54,.16),q.choice(['e0cda6','d6c096','e8d8b4']),b=.02) for i in range(16) for j in range(6)];put("yd",obj(B,"Плитка школы"))
WS,HS=26.,13.
def school(roof=True):
    B=MB();B.box((0,6.,HS/2),(WS,12.,HS),'f0a878');B.box((0,-.1,.7),(WS+.3,.4,1.4),'8a94a8');[B.box((0,-.12,z),(WS+.2,.3,.24),'fff2dc') for z in(4.6,8.8,HS-.1)];[B.box((sx*(WS/2-.3),-.12,HS/2),(.7,.3,HS),'fff2dc') for sx in(-1,1)]
    for j,z in enumerate((2.9,6.7,10.9)):
        for i in range(6):
            x=-10.6+i*4.24
            if j==0 and i in(2,3):continue
            B.box((x,-.16,z),(2.5,.24,2.5),'fff6e6',b=.04);B.box((x,-.30,z),(2.1,.10,2.1),'a8dcf4');B.box((x,-.36,z),(.12,.06,2.1),'fff6e6');B.box((x,-.36,z),(2.1,.06,.12),'fff6e6')
    B.box((0,-.2,2.2),(4.6,.4,4.4),'fff6e6',b=.05);[B.box((sx*1.0,-.45,2.0),(1.8,.16,3.9),'8a4a3a',b=.04) for sx in(-1,1)];B.box((0,-1.6,4.75),(6.4,3.2,.35),'c8503a',b=.08);[B.cone((sx*2.8,-2.9,0),(sx*2.8,-2.9,4.6),.20,.20,'fff2dc',k=10) for sx in(-1,1)];B.box((0,-.5,7.0),(8.0,.4,1.9),'2f5fa8',b=.08);return B
e=pr("sch","школа",school(),(SY,8.,0));t_=text("ШКОЛА",(0,-.74,7.0),1.35,'ffffff',"Реквизит");t_.parent=e;put("sch",t_)
B=MB();B.box((0,6.,HS+.4),(WS+1.2,13.2,.9),'c8503a',b=.1);B.box((0,6.,HS+1.3),(WS-3,9.8,1.0),'a83f2e',b=.1);[B.box((x,8,HS+2.6),(1.4,1.4,2.4),'b86a4a',b=.05) for x in(-9.5,9.5)];pr("rfo","крыша",B,(SY,8.,0))
B=MB();[B.box((sx*(WS/4+3.4),6.,HS+.4),(WS/2-6.2,13.2,.9),'c8503a',b=.1) for sx in(-1,1)];B.box((0,.6,HS+.4),(14.,2.4,.9),'c8503a',b=.1);B.box((0,11.6,HS+.4),(14.,2.,.9),'c8503a',b=.1);r=random.Random(9)
for i in range(30):a=2*pi*i/30;B.box((6.9*cos(a),6.+4.7*sin(a),HS+.9),(1.5,.8,.7),r.choice(BRK+('c8503a','a83f2e')),r=(r.uniform(-.6,.6),r.uniform(-.6,.6),a),b=.05)
[B.box((x,8,HS+2.0),(1.4,1.4,2.4),'b86a4a',b=.05) for x in(-10.6,10.6)];pr("rfh","крыша с дырой",B,(SY,8.,0));[put("yd",inst(tree if i%3 else pine,(SY+x,yy,0),i,sc,n="Дерево двора")) for i,(x,yy,sc) in enumerate(((-19,10,1.7),(-24,16,2.1),(19,11,1.8),(25,17,2.),(-30,8,1.8),(31,9,1.9),(-15.6,13,1.4),(36,20,2.2),(-37,20,2.2)))]
hrow("yd",SY-70,SY+70,40,1.3,9.,(),4,0,False);[put("yd",inst(q.choice(GRS+FLW),(SY+q.uniform(-30,30),q.choice([q.uniform(5,7.4),q.uniform(-22,-15)]),0),i,q.uniform(.8,1.3),n="Трава двора")) for i in range(60)]
B=MB();x=SY-6.8;yy=-.6;[B.cone((x+sx*1.9,yy,0),(x+sx*1.6,yy+.2,6.2),.12,.10,'a8683c',k=7) for sx in(-1,1)];B.box((x,yy-.05,4.6),(4.6,.24,3.2),'8a5630',b=.05);B.box((x,yy-.20,4.6),(4.2,.10,2.8),'2f6a4a');put("brd",obj(B,"Доска на улице"),text("3 «Б»",(x,yy-.28,5.2),.95,'f4f4ea',ex=.01),text("НА УЛИЦЕ",(x,yy-.28,4.0),.62,'ffe27a',ex=.01));[put("brd",inst(DSK,(SY+xx,y_-1.6,0),0,1.,n="Парта"),inst(CHM,(SY+xx,y_-4.1,0),pi,1.,n="Стул")) for xx,y_ in((-1.6,-1.4),(2.0,-2.4),(5.4,-1.2))]
# автобус-рюкзак
e=pr("bsb","автобус",me("Автобус рюкзак",bus),(SY,-2.95,5.2),0,.86);B=MB()
for sx in(-1,1):
    P=[(SY+sx*2.3,-.9,6.2),(SY+sx*2.5,-1.1,9.4),(SY+sx*2.4,.6,11.3),(SY+sx*2.3,2.6,11.2),(SY+sx*2.2,4.2,9.6)];[B.cone(P[i],P[i+1],.42,.42,'c8303a',k=8,sm=True) for i in range(4)]
B.box((SY+3.55,-5.35,7.35),(3.0,1.3,2.6),'ffcf2e',b=.25);B.box((SY+3.55,-6.02,7.35),(2.3,.10,1.7),'ffdc5a',b=.05);B.box((SY+3.55,-5.35,8.66),(3.1,1.4,.16),'2a2f45',b=.04);B.box((SY+5.5,-5.6,9.2),(.24,.5,1.1),'2a2f45',b=.05);put("bsb",obj(B,"Лямки и дверца"))
# бутерброд и столовая
B=MB();B.box((0,0,.55),(7.4,5.4,1.1),'e0a862',b=.42,seg=3);B.box((0,0,1.0),(7.0,5.0,.4),'f7dfae',b=.15)
for i in range(26):a=2*pi*i/26;B.ball((3.6*cos(a),2.6*sin(a),1.42+.12*(i%2)),(.75,.60,.26),q.choice(['6cc04a','5aae3c','7fd05a']),sub=2)
B.box((0,0,1.75),(7.7,5.7,.34),'ff9aa8',b=.1);B.box((0,-.1,2.10),(7.9,5.9,.24),'ffcf3a',b=.04);B.add([(-3.9,-3.0,2.2),(-1.2,-3.0,2.2),(-2.6,-3.35,1.0)],[(0,1,2),(2,1,0)],'ffcf3a');B.add([(1.0,-3.0,2.2),(3.6,-3.0,2.2),(2.4,-3.35,.9)],[(0,1,2),(2,1,0)],'ffcf3a');[B.cone((x,yy,2.22),(x,yy,2.52),1.2,1.2,'e8463c',k=20) for x,yy in((-2.2,-1.3),(.4,-1.5),(2.6,-1.1),(-1,1.2),(1.8,1.3))];B.box((0,0,3.0),(7.0,5.0,.5),'f7dfae',b=.15);B.box((0,0,3.55),(7.4,5.4,1.3),'e0a862',b=.55,seg=3);[B.ball((q.uniform(-3,3),q.uniform(-2,2),4.2),(.14,.10,.05),'fff2d0',sub=1) for _ in range(26)];pr("snd","бутерброд",B,(SY-.8,-5.0,0),8,1.15)
B=MB();B.box((0,0,0),(8.2,5.0,4.6),'bfe0c8',b=.08);B.box((0,-2.55,-1.0),(2.2,.2,2.6),'8a5230',b=.05);[B.box((x,-2.55,.0),(1.9,.2,1.7),'fff6e6',b=.04) for x in(-2.7,2.7)];[B.box((x,-2.68,.0),(1.5,.1,1.3),'8fd0ea') for x in(-2.7,2.7)];B.box((0,-2.7,1.55),(7.2,.3,1.1),'e8463c',b=.06);[B.box((x,-3.3,.98),(1.0,1.2,.12),['e8463c','ffffff'][i%2],r=(.35,0,0)) for i,x in enumerate(np.arange(-3.5,3.6,1.0))];e=pr("cnt","столовая",B,(SY,0,8));t_=text("СТОЛОВАЯ",(0,-2.88,1.55),.80,'ffffff',"Реквизит");t_.parent=e;put("cnt",t_);B=MB();B.box((-.9,0,2.55),(6.6,5.8,.6),'c8503a',b=.1);pr("cnt","крыша столовой",B,(SY,0,8));B=MB();B.box((3.2,0,2.55),(2.4,5.8,.6),'c8503a',b=.1);pr("cnt","кусок крыши",B,(SY,0,8));CRB=[]
for i in range(18):o=inst(BM[i%4],(0,0,-30),0,.0001,"Реквизит","Крошка");CRB.append(o)
put("cnt",CRB);[put("hid",inst(tree,(SY,2.6,0),1,1.35,n="Деревце"))]
B=MB();[B.cone((SY+sx*7.4,8.,0),(SY+sx*7.4,8.,9.0),.24,.24,'ffffff',k=10) for sx in(-1,1)];B.cone((SY-7.4,8.,9.0),(SY+7.4,8.,9.0),.24,.24,'ffffff',k=10);[B.cone((SY-7.4+i*1.48,8.6,0),(SY-7.4+i*1.48,8.6,9.),.04,.04,'e8ecf4',k=4) for i in range(11)];[B.cone((SY-7.4,8.6,i*1.5),(SY+7.4,8.6,i*1.5),.04,.04,'e8ecf4',k=4) for i in range(7)];put("goa",obj(B,"Ворота"))
B=MB();B.ball((0,0,0),(1.25,1.25,1.25),'ffffff',sub=4);[B.ball((1.18*cos(a)*cos(b),1.18*sin(a)*cos(b),1.18*sin(b)),(.40,.40,.40),'2a2f45',sub=2) for a,b in((-1.57,0),(-.5,.5),(-2.6,.5),(-.5,-.6),(-2.6,-.6),(1.2,.3),(0,1.5),(-1.57,1.1))];pr("goa","мячик",B,(SY+1.1,1.6,1.25));B=MB();B.ball((0,0,.12),(2.2,2.0,.14),'f4f4f0',sub=3);[B.ball((1.3*cos(a),1.2*sin(a),.20),(.55,.45,.07),'2a2f45',sub=2) for a in np.arange(.4,6.4,1.25)];[B.box((-.2,-.5,.28),(1.6,.36,.05),'f0b890',r=(0,0,s_)) for s_ in(.75,-.75)];pr("goa","блин",B,(SY+1.1,1.6,.02))
# ================================================================ спортзал
rm("gym",GY,0,wl='a8c8e8',st='b8d4f0',fl=('d8a060','cc9452','e0ac6c'),W_=48,h=27,back=13.,skirt='3f6fb0',e=1.15);B=MB();y=12.6
for g_ in(-19.5,-14.2):
    [B.box((GY+g_+sx*2.2,y-.4,6),(.4,.6,12),'c98a48',b=.05) for sx in(-1,1)];[B.cone((GY+g_-2.1,y-.6,.8+i*.95),(GY+g_+2.1,y-.6,.8+i*.95),.13,.13,'e8b070',k=7) for i in range(12)]
B.box((GY+16,y-.3,14),(6.4,.3,4.6),'ffffff',b=.06);B.box((GY+16,y-.5,13.4),(2.8,.1,2.0),'e8463c');B.box((GY+16,y-.56,13.4),(2.4,.1,1.6),'ffffff');[B.cone((GY+16+1.0*cos(a),y-1.6+1.0*sin(a),12.2),(GY+16+1.0*cos(a+.4),y-1.6+1.0*sin(a+.4),12.2),.09,.09,'ff7a2a',k=6) for a in np.arange(0,6.2,.4)]
B.box((GY,-3,.02),(.24,26,.04),'ffffff');[B.box((GY+5.5*cos(a),-1+5.5*sin(a),.02),(.24,.62,.04),'ffffff',r=(0,0,a)) for a in np.arange(0,6.28,.11)];[B.cone((GY+x,4,26),(GY+x,4,5),.12,.12,'d8b070',k=6) for x in(-9.2,20)];B.box((GY-11,3.6,.35),(6.4,3.6,.7),'3f8fd8',b=.12);put("gym",obj(B,"Спортзал"))
B=MB();B.box((0,0,0),(17.6,.16,2.6),'ffffff',b=.05);B.box((0,-.02,1.2),(17.6,.18,.25),'e8463c');B.box((0,-.02,-1.2),(17.6,.18,.25),'e8463c');e=pr("gym","растяжка",B,(GY,11.6,18.6));t_=text("ЗАЧЁТ ПО ТАНЦАМ",(0,-.14,0),1.45,'2a2f45',"Реквизит");t_.parent=e;put("gym",t_)
def horse(B):
    B.box((0,0,2.7),(3.6,1.5,1.2),'a8683c',b=.35,seg=3);B.box((0,0,2.7),(1.0,1.56,1.24),'8a5230',b=.34,seg=3);[B.cone((sx*1.3,sy*.4,2.2),(sx*1.7,sy*.8,0),.13,.12,'e8c25a',k=8) for sx in(-1,1) for sy in(-1,1)];return B
pr("gho","козёл",horse(MB()),(GY+11.6,3.2,0),-14,1.1);r=random.Random(6);B=MB()
for a0 in(-2.4,-1.6,-.6,.3,1.2,2.2,2.9):
    p=(GY+q.uniform(-1.,1.),12.94,21.0);a=a0
    for i in range(7):l_=r.uniform(1.4,2.6);n_=(p[0]+l_*sin(a),12.94,p[2]+l_*cos(a)*.8);B.cone(p,n_,.16-.018*i,.14-.018*i,'3a4a68',k=4);p=n_;a+=r.uniform(-.6,.6)
put("crk",obj(B,"Трещины"));PLS=[];PLM=[mesh((lambda B,c:(B.box((0,0,0),(1.5,.4,1.1),c,b=.05),B)[-1])(MB(),c),'Кусок '+c) for c in('b8d4f0','e4ecf6')]
for i in range(30):o=inst(PLM[i%2],(0,0,-30),0,.0001,"Реквизит","Штукатурка");o.rotation_euler=(q.uniform(0,6),)*3;PLS.append(o)
put("crb",PLS)
B=MB();[B.box((sx*.62,0,0),(1.2,.14,1.7),'8a4a3a' ,b=.03,r=(0,0,sx*.25)) for sx in(-1,1)];[B.box((sx*.60,-.11,0),(1.05,.08,1.5),'fffaf0',b=.02,r=(0,0,sx*.25)) for sx in(-1,1)];[B.box((sx*.60,-.17,.5-.25*i),(.8,.02,.05),'8fa0b8',r=(0,0,sx*.25)) for sx in(-1,1) for i in range(5)];pr("jou","журнал",B,(GY,0,5))
B=MB();B.box((0,0,0),(2.5,.12,3.2),'fffaf0',b=.05);B.box((0,-.05,0),(2.2,.06,2.9),'ffffff');e=pr("mrk","двойка",B,(GY,0,7));t_=text("2",(0,-.12,0),2.7,'e8242a',"Реквизит",ex=.05);t_.parent=e;put("mrk",t_)
TR=drops("trr",60,'9fdcf8',.55);WTR=flatmat("Вода в спортзале","5fc0ee",.45,.06,0,.80);B=MB();B.box((0,0,-20),(47.2,30,40),'5fc0ee');e=pr("wat","вода",[],(GY,-2,1));o=B.obj("Вода",coll("Реквизит"));paint(o,WTR);o.parent=e;o.visible_shadow=False;put("wat",o);B=MB();[B.ball((q.uniform(-20,20),q.uniform(-14,10),.05),(q.uniform(.6,1.8),q.uniform(.3,.7),.05),'dff4ff',sub=2) for _ in range(46)];pr("wat","рябь",B,(GY,0,1),shadow=False)
B=MB();B.box((0,0,.3),(5.6,3.4,.6),'3f8fd8',b=.14);[B.box((x,0,.62),(.14,3.4,.05),'2f6fb8') for x in(-1.4,0,1.4)];pr("wat","мат",B,(GY-6,-3,2));B=MB();[B.cone((1.25*cos(2*pi*i/22),1.05*sin(2*pi*i/22),.3),(1.25*cos(2*pi*(i+1)/22),1.05*sin(2*pi*(i+1)/22),.3),.44,.44,'ffcf2e',k=10,sm=True) for i in range(22)];B.ball((0,-1.4,1.25),(.55,.5,.5),'ffcf2e',sub=3);B.cone((0,-1.8,1.2),(0,-2.3,1.12),.22,.08,'ff8a2a',k=8);[B.ball((sx*.24,-1.80,1.42),(.08,.06,.08),'14141c',sub=1) for sx in(-1,1)];pr("wat","уточка",B,(GY,-5,2));pr("wat","козёл плывёт",horse(MB()),(GY+7,-3,2),-14,1.)
pr("wat","зонтик",me("Зонт училки",umbrella,'e8463c','fff2dc',1.9),(GY+7,-3,6))
# ================================================================ стадион ночью, под полем — комната мамы
B=MB();Y0=-13.;[B.box((ST-34+i*6.8,8,-.35),(6.8,42,.7),['4a9a48','55aa52'][i%2]) for i in range(11)];put("sta",obj(B,"Поле"));B=MB();B.box((ST,8.6,.02),(70,.3,.05),'ffffff');[B.box((ST+7*cos(a),8.6+7*sin(a),.02),(.3,.9,.05),'ffffff',r=(0,0,a)) for a in np.arange(0,6.28,.12)];[B.box((ST+sx*26,8,.02),(.3,40,.05),'ffffff') for sx in(-1,1)];put("sta",obj(B,"Разметка"));B=MB();[B.box((ST-34+i*6.8,-40,-.35),(6.8,54,.7),['4a9a48','55aa52'][i%2]) for i in range(11)];B.box((ST,-13.0,.03),(70,.3,.05),'ffffff');put("stf",obj(B,"Поле ближе"));B=MB()
for j in range(7):B.box((ST,31+j*2.4,1.2+j*1.5),(96,2.4,2.4+j*3.0),'4a5a80');[B.box((ST-46+i*2.4,30.4+j*2.4,2.9+j*3.0),(1.7,.8,1.1),['e8463c','ffffff','3f8fd8'][(i//6)%3],b=.05) for i in range(39)]
B.box((ST,49,24.5),(98,1.,6),'3a4668');put("sta",obj(B,"Трибуны"));B=MB()
for x in(-31,31):
    B.cone((ST+x,27,0),(ST+x,27,34),.9,.6,'6a7690',k=8);B.box((ST+x,26,36),(11,1.2,6.4),'3a4668',b=.1);[B.cone((ST+x-4+i*2.0,25.4,34.4+j*2.0),(ST+x-4+i*2.0,25.2,34.4+j*2.0),.80,.80,'fff8e0',k=14,m=1) for i in range(5) for j in range(3)]
B.box((ST+14,28.6,9.),(12,.6,6),'14161f',b=.1);[B.cone((ST+14+sx*5,28.8,0),(ST+14+sx*5,28.8,6.4),.3,.3,'6a7690',k=7) for sx in(-1,1)];put("sta",obj(B,"Прожекторы"),text("0 : 0",(ST+14,28.2,9.),2.4,'ffb52e',emit=3.))
for x in(-1,1):spot("sta","Прожектор %d"%x,(ST+x*28,-16,34),(ST,0,2),60000,(.92,.96,1),.62,2.)
lp("sta","fill","POINT","Мягкий на стадионе",(ST-6,-22,12),5200,(.70,.80,1),size=8.);lp("sta","rim","POINT","Контур на стадионе",(ST+8,18,20),5200,(.75,.85,1),size=4.)
B=MB();yf=-12.8;r=random.Random(3);B.box((ST,yf-.2,-1.2),(80,.6,1.6),'7a5230');B.box((ST-31,-2,-15),(34,22,28),'6a4428');B.box((ST+31,-2,-15),(34,22,28),'6a4428');B.box((ST,-2,-3.0),(28.4,22,2.4),'6a4428');B.box((ST,-2,-25),(80,22,8),'5a3820');[B.ball((ST+r.choice((-1,1))*r.uniform(15,30),-13.,-r.uniform(3,24)),(r.uniform(.4,1.4),.3,r.uniform(.3,.9)),r.choice(['8a94a8','a8a090','5a3a22']),sub=2) for _ in range(34)];[B.cone((ST-22+i*9.,-13.1,-.9),(ST-21.6+i*9.,-13.1,-4.5-r.uniform(0,2)),.20,.03,'4a7a3a',k=5) for i in range(6)]
B.box((ST,6.8,-12),(28.4,.6,18),'6a4a90');[B.box((ST-13+i*2.4,6.42,-12),(1.1,.06,18),'7a58a4') for i in range(12)];B.box((ST,-2,-20.8),(28.4,20,.6),'8a5a3a');[B.box((ST+sx*14.,-2,-12),(.4,20,18),'5a3c80') for sx in(-1,1)]
B.box((ST-9.6,5.6,-9.4),(4.4,.3,5.4),'e8b84a',b=.06);B.box((ST-9.6,5.4,-9.4),(3.6,.1,4.6),'bfe3f6');put("und",obj(B,"Земля и комната"))
B=MB();B.box((ST+.6,3.,-18.6),(15.6,8.,2.8),'8a5630',b=.3);B.box((ST+.6,6.2,-13.4),(16.4,.8,9.4),'a8683c',b=.4);B.box((ST+.6,3.,-17.0),(14.8,7.4,1.4),'fbf7ee',b=.5,seg=3);put("und",obj(B,"Кровать мамы"));B=MB()
for i in range(8):
    for j in range(4):B.box((ST+.6-6.6+i*1.89,-1.2,-19.6+j*1.75),(1.86,1.9,1.72),['ff8ab8','fff2dc','c8a0f0','ffcf45'][(i+j*3)%4],b=.18)
put("und",obj(B,"Одеяло мамы"));B=MB();B.box((ST-10.6,2.,-19.2),(3.,3.,2.8),'a8683c',b=.1);B.cone((ST-10.6,2.,-17.8),(ST-10.6,2.,-16.4),.2,.2,'c9a24a',k=8);B.cone((ST-10.6,2.,-16.6),(ST-10.6,2.,-14.4),1.7,.9,'ffd98a',k=16,m=1);put("und",obj(B,"Ночник"));lp("und","n","POINT","Ночник свет",(ST-9.,-4.,-14),2600,(1,.72,.44),size=1.6);lp("und","n","POINT","Мягкий в комнате",(ST+5,-16,-9),3200,(.8,.68,1),size=4.);ZZ=[pr("und","з%d"%i,[text("Z",(0,0,0),1.8+.5*i,'e8dcff',"Реквизит",emit=1.2)],(ST+7,-2,-9+3*i),shadow=False) for i in range(3)]
B=MB();B.cone((0,0,0),(0,0,2.2),.05,.05,'4fae5a',k=6);[B.ball((.55*cos(a)*cos(b),.55*sin(a)*cos(b),2.5+.55*sin(b)),(.10,.10,.10),'ffffff',sub=1) for a in np.arange(0,6.2,.55) for b in(-.8,-.2,.4,1.)];B.ball((0,0,2.5),(.22,.22,.22),'e8e0c8',sub=2);DM=mesh(B,"Одуванчик");[pr("sta","одуванчик %d"%i,DM,(ST+x,yy,0),i*40,s_) for i,(x,yy,s_) in enumerate(((2.0,-3.2,1.),(3.4,-2.2,.8),(-3.4,-4.2,.9)))];B=MB();B.ball((0,0,.32),(.52,.62,.40),'e8303a',sub=3);B.ball((0,-.55,.30),(.26,.22,.24),'14141c',sub=2);[B.ball((x,yy,z),(.10,.10,.06),'14141c',sub=1) for x,yy,z in((.24,.1,.66),(-.24,.1,.66),(.20,-.25,.60),(-.20,-.25,.60))];B.box((0,.05,.42),(.04,1.1,.62),'14141c');pr("sta","божья коровка",B,(ST+1.2,-4.6,0),-60,.9);FLF=flakes("flf","conf",34,(ST-13,ST+13,-9,8,-12,12),3,5,.16,cols=('ffffff','eef4ff'))
# ================================================================ концертный зал
X=CN;rm("con",X,0,wl='7a2436',st='8a2c40',fl=('5a3420','643a24','4e2c1a'),W_=60,h=34,back=20.,skirt='c9a24a',e=1.0);B=MB();B.box((X,11.5,1.1),(40,17,2.2),'c98a48',b=.05);[B.box((X-19+i*2.,3.2-.2,1.1),(1.9,.3,2.0),['a8683c','b87848'][i%2],b=.03) for i in range(20)]
for i in range(26):B.cone((X-21+i*1.68,19.0+.5*(i%2),2),(X-21+i*1.68,19.0+.5*(i%2),30),.95,.95,['c8283a','b02234'][i%2],k=8,sm=True)
for sx in(-1,1):[B.cone((X+sx*(17+i*1.3),14-.4*(i%2)-i*1.5,2),(X+sx*(17+i*1.3),14-.4*(i%2)-i*1.5,30),.9,.9,['d8303f','c02638'][i%2],k=8,sm=True) for i in range(5)]
[B.ball((X-20+i*1.6,8.0,28.2-1.8*abs(sin(i*.62))),(1.2,.5,1.5),['e8463c','d8303f'][i%2],sub=2) for i in range(26)];[B.box((X-19+i*2.4,2.95,2.35),(.5,.4,.5),'ffe9a0',b=.1,m=1) for i in range(17)];put("con",obj(B,"Сцена"));B=MB();B.box((0,0,0),(17,.2,2.8),'ffcf2e',b=.08);e=pr("con","вывеска",B,(X,17.2,24.6));t_=text("КОНЦЕРТ 3 «Б»",(0,-.16,0),1.6,'8a2230',"Реквизит");t_.parent=e;put("con",t_)
for i,(x,c) in enumerate(((-15,(1,.55,.75)),(0,(1,.95,.82)),(15,(.55,.8,1)))):spot("con","Луч %d"%i,(X+x,-14,29),(X+x*.25,9,5),110000,c,.46,1.6)
cr("aud",70,(X-22,X+22,-9.,1.2),(X,14),ex=lambda x_,y_:abs(x_-CN)<3.4 and y_<-3.5,seed=3,md=2.3,up=.35);B=MB();TBY=-15.6;B.box((X,TBY,2.9),(12.,3.4,.3),'fff6e6',b=.06);[B.box((X-5.5+i*1.0,TBY-1.74,2.2),(.96,.10,1.6),['ffffff','f0e4d0'][i%2]) for i in range(12)];[B.cone((X+sx*5,TBY,0),(X+sx*5,TBY,2.8),.2,.2,'a8683c',k=8) for sx in(-1,1)];put("gls",obj(B,"Столик"))
GLM=flatmat("Стекло стакана","e4f6ff",.04,.06,0,.34);B=MB();B.cone((0,0,0),(0,0,2.1),.62,.78,'e4f6ff',k=24,sm=True);B.cone((0,0,0),(0,0,.12),.62,.64,'cfeafc',k=24);GO=mesh(B,"Стакан");B=MB();B.cone((0,0,.12),(0,0,1.35),.58,.68,'5fc0ee',k=24,sm=True);B.cone((0,0,1.34),(0,0,1.35),.68,.68,'aee4fa',k=24);WO=mesh(B,"Вода в стакане")
for i in range(5):
    x=X-4.4+i*2.2;o=inst(GO,(x,TBY-.3,3.05),0,1.,"Реквизит","Стакан");o.data=GO;put("gls",o,inst(WO,(x,TBY-.3,3.05),0,1.,"Реквизит","Вода"))
GO.materials.clear();GO.materials.append(GLM);GO.polygons.foreach_set("material_index",[0]*len(GO.polygons))
lp('gls','t','POINT','Свет на столик',(CN-3,-24,9),2200,(1,.90,.74),size=2.);lp('con','front','POINT','Рампа',(CN,-4,9),3800,(1,.88,.74),size=5.)
# ================================================================ площадь, мама, дядя Гена
plaza("st",0,0,W_=104,H_=70,ring=33,kh=("hd","hn"),ex=((-13,13),),sides=True);B=MB();r=random.Random(5)
B=MB();B.cone((0,0,0),(0,0,-1.5),.46,.05,'e8b070',k=12);B.ball((0,0,.26),(.52,.52,.50),'ff8ac0',sub=3);B.ball((0,0,.86),(.42,.42,.40),'fff6e6',sub=3);B.ball((.12,-.1,1.28),(.14,.14,.14),'e8242a',sub=2);pr("ice","рожок",B,(0,-3,5));CRX=[];[CRX.append((x,yy)) for x,yy in((-10,-5),(-11.5,1.5),(-8.4,6.6),(10,-5.4),(11.5,1.),(8.6,7.),(-1,8.6),(3.4,9.4),(-14,-1.6),(14,-2.),(-12.6,8.4),(12.8,9.))];U,Dn=people();[put("crw",inst((U if i%4==0 else Dn)[i%len(U if i%4==0 else Dn)],(x,yy,0),math.atan2(-2.4-yy,-x)+pi/2,1.,"Толпа","Житель")) for i,(x,yy) in enumerate(CRX)]
# ================================================================ объявление и гора-папа
X=PT_;put("pap",obj(disc('8ecb60',1400,-.2,X),"Луг у горы"));B=MB();[B.box((X-13+i*2.6,-12+j*2.6,-.06),(2.54,2.54,.14),q.choice(['e0cda6','d6c096','e8d8b4']),b=.02) for i in range(11) for j in range(7)];put("pap",obj(B,"Плитка у горы"));B=MB();[B.cone((X+sx*3.2,2.,0),(X+sx*3.2,2.,9.2),.22,.20,'8a5a34',k=8) for sx in(-1,1)];B.box((X,1.8,6.3),(7.4,.3,5.0),'a8683c',b=.06);B.box((X,1.62,6.3),(6.7,.1,4.3),'fffaf0',b=.03);B.box((X,1.54,7.75),(6.7,.08,1.2),'e8463c');B.box((X,1.7,9.1),(8.2,1.4,.3),'8a4a3a',b=.05);put("ntc",obj(B,"Доска объявлений"),text("ПОНЕДЕЛЬНИК",(X,1.46,7.75),.70,'ffffff'),text("РОДИТЕЛЬСКОЕ\nСОБРАНИЕ",(X,1.50,6.0),.66,'2a2f45'),text("3 «Б»",(X,1.50,4.6),.60,'c8303a'))
[put("pap",inst(G.hs[0][(i*5+2)%6],(X-66+i*12.+q.uniform(-1,1),q.uniform(46,54),0),0,1.05,n="Дом у горы")) for i in range(12) if abs(-66+i*12.)>16 or True];[put("pap",inst(tree if i%3 else pine,(X+q.uniform(-50,50),q.uniform(22,40),0),i,q.uniform(1.3,2.),n="Дерево у горы")) for i in range(22)]
B=MB();mountain(B,X-150,240,92,95,seed=4,k=11);mountain(B,X+160,260,104,100,seed=6,k=11);mountain(B,X-250,320,120,120,seed=8,k=10);mountain(B,X+270,330,110,120,seed=9,k=10);put("pap",obj(B,"Горы"));B=MB();mountain(B,0,0,112,92,c=('5a6a9a','66789f','7488ac'),seed=12,k=13,cap=.24);pr("pap","папа",B,(X,150,0));B=MB();EY=80.;RY=lambda z:92*(1-z/112)**.9
yy=-RY(EY)-1.5
for sx in(-1,1):B.ball((sx*15,yy,EY),(12.6,9.,12.6),'2f3a5a',sub=4)
pr("pfc","глазницы",B,(X,150,0))
for i,sx in enumerate((-1,1)):
    B=MB();B.ball((0,0,0),(11.4,9.4,11.4),'fffdf6',sub=4);B.ball((0,-6.6,-1.2),(6.2,4.2,6.2),'4a8a3a',sub=3);B.ball((0,-9.2,-1.4),(3.3,2.4,3.3),'14141c',sub=3);B.ball((-1.6,-10.8,.6),(1.2,.8,1.2),'ffffff',sub=2);pr("pfc","глаз %d"%i,B,(X+sx*15,150+yy-1.4,EY),shadow=False)
    B=MB();B.ball((0,0,0),(12.0,9.8,12.0),'5a6a9a',sub=4);pr("pfc","веко %d"%i,B,(X+sx*15,150+yy-1.6,EY),shadow=False)
    B=MB();[B.box((sx*(-9+j*4.4),0,.8*j-.3*j*j),(5.2,5.,4.2),['3a4468','465278'][j%2],r=(0,-sx*.16,q.uniform(-.2,.2)),b=.6) for j in range(5)];pr("pfc","бровь %d"%i,B,(X+sx*15,150+yy-9,EY+12.5))
B=MB();zt=36.;ytt=-RY(zt)-4;B.box((0,ytt,zt+5),(10,4,6),'c8303a',b=1.2);n=7
for j in range(n):w=7+7*j/n;B.box((0,ytt-1.2*j*.9,zt+2-4.6*j),(w,3.,4.7),['c8303a','ffcf45','c8303a'][j%3],b=.4)
for sx in(-1,1):B.box((sx*11.5,ytt+2,zt+7.5),(15,4,6),'ffffff',r=(0,sx*.50,0),b=1.)
pr("tie","галстук",B,(X,150,0));B=MB();B.box((0,-RY(59)-1.5,59),(20,3,3.4),'2f3a5a',b=1.);[B.box((-7.2+i*3.6,-RY(59)-3.2,59.2),(2.8,1.4,2.6),'e8ecf4',b=.3) for i in range(5)];pr("pfc","рот папы",B,(X,150,0));BRD=[pr("brdz","птица %d"%i,(lambda B:(B.add([(0,0,0),(1.9,.2,.9),(3.4,.1,.1),(1.8,.3,.4)],[(0,1,2,3),(3,2,1,0)],'2a2f45'),B.add([(0,0,0),(-1.9,.2,.9),(-3.4,.1,.1),(-1.8,.3,.4)],[(0,1,2,3),(3,2,1,0)],'2a2f45'),B)[-1])(MB()),(X,100,60),0,1.) for i in range(9)];STN=puffs("rck",14,'b8b0a0',6.,"Пыль горы")
# ================================================================ планы
def more(q_,x,on,mv):
    f0,n,fr,t=x.f0,x.n,x.fr,x.t;nm=q_["name"];T=q_["t"]+t;S0=q_["set"].split()[0]
    if S0=="cls":
        z=q_.get("burst")
        if z is None:on.add("clh")
        else:
            on|={"clo","clh","brs","dst"};k=int(z*30);[vis([o],f0,True) or None for o in ()]
            burst(BRL,fr,t,z,(CL+3.4,8.6,6.4),up=13.,sp=15.,g=24.,life=1.6,sc=1.1,seed=4,z0=.2);puffanim(DUST,fr,t,(CL+3.4,8.0,5.),z,1.1,3.0,7.,1.8,4,(0,-3),z+.35);q_["_wall"]=k
    if q_.get("flower"):on.add("flw");H=bpos(x,"nvk","hdL",(0,-.35,-.55));u=np.clip((t-.35)/.35,0,1);mv["тюльпан"]=dict(at=H+np.array([0,-.3,1.2]),s=1.7*u+.0001,ry=8*np.sin(t*5))
    if q_.get("frame"):on.add("frm");H=bpos(x,"nvk","head",(0,-.15,-.55));mv["кусок стены"]=dict(at=H,rx=np.full(n,-14.),ry=4*np.sin(t*2.4))
    if q_.get("chair"):on.add("chr");mv["стульчик"]=dict(s=.62*(1+.0*t))
    if S0=="yd":
        z=q_.get("sat");on|={"sch"}
        if z is not None:
            on|={"rfo","rfh","brs","dst"};w=t<z;a=np.maximum(0,t-z);mv["крыша"]=dict(z=np.where(w,0.,26*a-30*a*a),x=SY+9*a,ry=80*a,s=np.where(a<1.,1.,.0001));mv["крыша с дырой"]=dict(s=np.where(w,.0001,1.));burst(BRL,fr,t,z,(SY,13.,13.5),up=17.,sp=16.,g=26.,life=1.5,sc=1.3,seed=6,z0=.2);puffanim(DUST,fr,t,(SY,12.,13.),z,1.2,5.0,11.,2.2,4,(0,-2),z+.35);mv["школа"]=dict(sz=np.where(w,1.,1-.05*np.exp(-a*7)*np.cos(a*30)))
        elif q_.get("insch"):on|={"rfh"}
        else:on|={"rfo"}
        if q_.get("brd"):on.add("brd")
        if q_.get("busb"):on.add("bsb")
        if q_.get("hopsch"):
            K=q_["hopsch"];H=np.zeros(n);sq=np.ones(n)
            for i,k in enumerate(K):h=(4.6,3.6,2.6)[i];u=(t-k)/.32;H+=np.where((u>0)&(u<1),4*h*u*(1-u),0.);b=t-k-.32;sq*=np.where((b>=0)&(b<.20),1-.16*np.sin(b/.20*pi),1.)
            mv["школа"]=dict(z=H,sz=sq,sx=1+(1-sq)*.5,ry=1.6*np.sin(t*15)*(H>.05));mv["крыша"]=dict(z=H*1.12-(1-sq)*13,ry=1.6*np.sin(t*15)*(H>.05));on.add("dst");[puffanim(DUST[i*7:(i+1)*7],fr,t,(SY+(-9,9,0)[i],7.,.3),k+.30,.8,2.,7.,1.6) for i,k in enumerate(K)]
        if q_.get("sandw"):on.add("snd")
        if q_.get("cant"):
            on.add("cnt");H=.5*(bpos(x,"nvk","hdR",(0,-.2,-.2))+bpos(x,"nvk","hdL",(0,-.2,-.2)))+np.array([0,-1.6,.4]);z=q_["bite"]
            for k in("столовая","крыша столовой","кусок крыши"):mv[k]=dict(at=H,rz=-6,ry=3*np.sin(t*5))
            mv["кусок крыши"]["s"]=np.where(t<z,1.,.0001);burst(CRB,fr,t,z,(SY+4.6,3.,12.6),up=7.,sp=7.,g=22.,life=1.4,sc=.7,seed=3,z0=.2)
        if q_.get("hide"):on.add("hid")
        if q_.get("goal"):on.add("goa");z=q_["kick"];mv["мячик"]=dict(s=np.where(t<z+.02,1.,.0001));mv["блин"]=dict(s=np.where(t<z+.02,.0001,1.15))
    if S0=="gym":
        ms=q_.get("mess");mv["растяжка"]=dict(ry=-13 if ms else 0,z=17.2 if ms else 18.6)
        if q_.get("jour"):on.add("jou");H=bpos(x,"uchi","hdR",(0,-.25,-.35));mv["журнал"]=dict(at=H+np.array([.35,-.25,.45]),rx=-24)
        if q_.get("mark") is not None:on.add("mrk");z=q_["mark"];H=bpos(x,"uchi","hdL",(0,-.2,-.3));mv["двойка"]=dict(at=H+np.array([.2,-.3,1.5]),s=np.maximum(.0001,np.where(t<z-.05,0.,np.minimum(1,(t-z+.05)/.1)*(1+.2*np.exp(-9*np.maximum(0,t-z))*np.sin(20*(t-z))))),ry=5*np.sin(t*6))
        if ms:on.add("crk")
        if not q_.get("flood"):on.add("gho")
        z=q_.get("crack")
        if z is not None:on|={"crk","crb","dst"};[vis([o],f0,False) for o in GR["crk"]];q_["_crk"]=int(z*30);burst(PLS,fr,t,z,(GY,3.,24.),up=2.,sp=16.,g=22.,life=1.4,sc=.9,seed=5,z0=.2);puffanim(DUST,fr,t,(GY,3.,.5),z,1.0,2.6,12.,1.9,4,(0,0),z+.3)
        if q_.get("cry"):
            on.add("trr");HL=bpos(x,"nvk","head",(.50,-1.05,.25));HR=bpos(x,"nvk","head",(-.50,-1.05,.25));dropanim(TR[:30],fr,t+2.,HL,.62,26.,.18,1.,3,.5,3.,1.5,4.);dropanim(TR[30:],fr,t+2.,HR,.62,26.,.18,1.,5,.5,3.,1.5,4.)
        if q_.get("flood"):
            on.add("wat");a,b=q_["flood"];L=a+(b-a)*np.clip(t/(q_["dur"]*.9),0,1)**.8;mv["вода"]=dict(z=L);mv["рябь"]=dict(z=L+.06,x=GY+.6*np.sin(t*2))
            for w,k,X0,Y0_,sc_,dz,ph in(("hero","мат",GY-6.2,-3.4,1.,.55,0.),("sister","уточка",GY-.8,-5.4,.70,.35,1.4),("uchi","козёл плывёт",GY+6.6,-3.0,1.,3.0,2.6)):
                bob=.30*np.sin(t*2.6+ph);tl=4.*np.sin(t*2.1+ph);P=np.stack([X0+.5*np.sin(t*1.3+ph),np.full(n,Y0_),L+bob],1);mv[k]=dict(at=P-np.array([0,0,(0.,0.,1.2)[0] if k!="козёл плывёт" else .6]),ry=tl,rz=(20,-6,-20)[("hero","sister","uchi").index(w)])
            H=bpos(x,"uchi","hdR",(0,0,-.3));PU=np.stack([GY+6.6+.5*np.sin(t*1.3+2.6)-.2,np.full(n,-3.2),L+.30*np.sin(t*2.6+2.6)+7.4],1);mv["зонтик"]=dict(at=PU,ry=6*np.sin(t*2.1+2.6))
    if S0=="stad":
        on.add("sta")
        if not q_.get("under"):on.add("stf")
        if q_.get("under"):
            on.add("und");lk=q_.setdefault("lk",{})
            for i in range(3):p=((T*.45+i/3)%1.);mv["з%d"%i]=dict(x=ST+6.2+3.2*p+.5*np.sin(p*8),z=-9.2+5.2*p,s=np.minimum(1,p*4)*np.clip((1-p)*3,.0001,1))
        if q_.get("fluff"):on.add("flf");flakesanim(FLF,fr,t,T,1.1,24.,1.2)
        z=q_.get("foot")
        mv["божья коровка"]=dict(x=ST+2.6-1.0*np.minimum(t,z or 9)*1.0,z=0*t)
        for i in range(3):mv["одуванчик %d"%i]=dict(ry=5*np.sin(T*1.7+i)+(0 if z is None else -14*np.exp(-np.maximum(0,t-z)*3)*(t>z)*(i<2)))
    if S0=="con":
        on.add("aud")
        if q_.get("glass"):on.add("gls")
    if q_.get("crw"):on|={"crw","ice"};H=bpos(x,"gena","hdR",(0,-.1,-.3));z=q_["point"];mv["рожок"]=dict(at=H+np.array([.35,-.3,1.4])+np.stack([0*t,0*t,np.maximum(-4.6,-13*np.maximum(0,t-z-.95)**2)],1),ry=np.minimum(150,400*np.maximum(0,t-z-.95)))
    if S0=="pap":
        if q_.get("notice"):on.add("ntc")
        pz=q_.get("papa");o1=np.zeros(n);R_=np.zeros(n)
        if pz:on|={"tie","brdz","rck","pfc"};a,b,c=pz;o1=np.clip((t-a)/.30,0,1)*(1-np.clip((t-b)/.07,0,1)*(1-np.clip((t-b-.12)/.07,0,1)));R_=26*np.clip((t-c)/1.2,0,1)**1.5+.5*np.sin(t*40)*((t>c)&(t<c+1.2))
        lkx=np.zeros(n) if not pz else -3.*np.clip((t-a-.35)/.2,0,1)
        for i,sx in enumerate((-1,1)) if pz else ():
            mv["глаз %d"%i]=dict(z=EY+R_,rx=np.full(n,13.) if not pz else 13*np.clip((t-a-.3)/.3,0,1),s=np.where(o1>.03,1.,.0001));mv["веко %d"%i]=dict(z=EY+R_+17*o1,y=150+yy-1.6+5*o1,s=np.where(o1<.97,1.,.0001));mv["бровь %d"%i]=dict(z=EY+11.5+R_+4*o1)
        mv["папа"]=dict(z=R_)
        if pz:[mv.__setitem__(k,dict(z=R_)) for k in("глазницы","рот папы")]
        if pz:
            mv["галстук"]=dict(z=R_,s=np.where(t<0,.0001,1.));puffanim(STN,fr,t,(PT_,70,2.),c,1.8,9.,52.,1.8)
            for i in range(9):a_=np.maximum(0,t-a-.1*i*.5);mv["птица %d"%i]=dict(x=PT_-40+i*10+(-1 if i<5 else 1)*a_*22,y=np.full(n,96.),z=30+4*(i%3)+a_*22,s=np.where(a_>0,1.5+.0*t,.0001),sz=1.5*np.sin(t*18+i)+.2)
roll(more)
for q_ in G.E["shots"]:
    f0=q_["f0"]
    if q_.get("burst"):k=int(q_["burst"]*30);[vis([o],f0+k,False) for o in GR["clo"]];[(vis([o],f0,False),vis([o],f0+k,True)) for o in GR["clh"]]
    if q_.get("crack"):k=int(q_["crack"]*30);[(vis([o],f0,False),vis([o],f0+k,True)) for o in GR["crk"]]
noshadow("Капля","Пыль","Конфетти","Летит","Крошка","Штукатурка")
save("Town-E27")
