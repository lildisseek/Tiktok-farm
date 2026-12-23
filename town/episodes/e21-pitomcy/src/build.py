"""«В этом городе» 21 «Питомцы»: улица и парк выгула людей, салон, выставка с трибунами монстров, жюри, приют, спальня великана → Town-E21.blend"""
import sys,pickle;sys.path.insert(0,"/home/claude/town")
from sets import *
import cast2 as C2
SH=begin(21,dict(ryk=K_(X_.KOS),ryz=K_(X_.RYZ),bob=K_(X_.BOB),wolf=K_(X_.WOLF),krot=K_(X_.KROT),hud=K_(X_.HUD)),("day","dawn","night"));q=random.Random(6);beats(toc="toctoc",got="gotta",los="loser",bal="balenci")
PX,SX,RX,JX,KX,BX=250,400,500,640,800,1000;D0=G.DIM["human"];R0=M.rest(D0);NZ=R0["head"][2]
import dimsb
# ================================================================ вещи питомцев
def collar(w,c,tag='ffcf45',on=None):
    B=MB();ring3(B,.74,.68,NZ+.08,.15,c,28);[B.ball((.80*cos(a),.74*sin(a),NZ+.08),(.06,.06,.06),'fff2c0',sub=1) for a in np.linspace(0,2*pi,13)[:-1]];B.ball((0,-.86,NZ-.14),(.20,.06,.20),tag,sub=3);return on_(on or "a_"+w,w,obj(B,"Ошейник "+w,"Реквизит"),"chest")
for w,c in(("sister",'3f8fd8'),("mama",'4fb56a'),("cop",'e8463c'),("timka",'ffcf45'),("j6",'ff8a3a'),("j9",'ff7fb8'),("gran",'c8303a'),("gena",'8a5a34')):collar(w,c)
B=MB();ring3(B,.76,.70,NZ+.06,.17,'ff5a9a',30);[B.ball((.84*cos(a),.78*sin(a),NZ+.06),(.07,.07,.07),'ffffff',sub=1) for a in np.linspace(0,2*pi,15)[:-1]];heartmesh(B,(0,-1.00,NZ-.62),.62,'ffcf45',(0,0,0),0);on_("a_hero","hero",obj(B,"Ошейник Пуси","Реквизит"),"chest");on_("a_hero","hero",text("ПУСЯ",(0,-1.12,NZ-.52),.36,'a8184a',"Реквизит",ex=.02),"chest")
def bow(B,x,y,z,s,c='ff7ab8',c2='ff4f9a'):
    for sx in(-1,1):B.ball((x+sx*.52*s,y,z+.05*s),(.50*s,.18*s,.36*s),c,sub=3,r=(0,sx*.30,0));B.ball((x+sx*.40*s,y-.08*s,z+.02*s),(.26*s,.14*s,.14*s),c2,sub=2,r=(0,sx*.30,0));B.cone((x+sx*.08*s,y,z),(x+sx*.42*s,y,z-.62*s),.10*s,.17*s,c,k=8)
    B.ball((x,y-.08*s,z),(.19*s,.17*s,.21*s),c2,sub=2)
B=MB();bow(B,.46,-.52,NZ+1.62,.86);on_("a_hero","hero",obj(B,"Бантик","Реквизит"),"head")
B=MB();c='6a3f22'                                      # намордник
for x in(-.48,-.16,.16,.48):P=[(x*1.0,-.74,NZ+1.02),(x*.95,-1.12,NZ+.86),(x*.90,-1.20,NZ+.55),(x*.85,-.98,NZ+.22)];[B.cone(a,b,.055,.055,c,k=6,sm=True) for a,b in zip(P,P[1:])]
for z,y in((.95,-1.0),(.66,-1.20),(.34,-1.10)):P=[(-.74,-.30,NZ+z),(-.66,-.86,NZ+z),(-.40,y,NZ+z),(.40,y,NZ+z),(.66,-.86,NZ+z),(.74,-.30,NZ+z)];[B.cone(a,b,.060,.060,c,k=6,sm=True) for a,b in zip(P,P[1:])]
ring3(B,.80,.80,NZ+.70,.07,c,20);on_("muz","gena",obj(B,"Намордник","Реквизит"),"head")
# мячик в зубах
B=MB();B.ball((0,-1.02,NZ+.46),(.40,.40,.40),'e8263a',sub=3);ring3(B,.405,.405,NZ+.46,.035,'ffffff',22,-1.02);on_("ball","hero",obj(B,"Мячик","Реквизит"),"head")
# пудель
def pom(B,p,r,n=30,seed=1,c=('ffffff','f6f2fb','ece6f4')):
    q_=random.Random(seed);B.ball(p,(r*.82,)*3,c[1],sub=3)
    for i in range(n):a=q_.uniform(0,2*pi);u=q_.uniform(-1,1);k=sqrt(1-u*u);B.ball((p[0]+r*.72*k*cos(a),p[1]+r*.72*k*sin(a),p[2]+r*.72*u),(r*q_.uniform(.26,.40),)*3,q_.choice(c),sub=2)
sqrt=math.sqrt
B=MB();pom(B,(0,.05,NZ+2.05),1.12,44,1);[pom(B,(sx*1.02,.10,NZ+.62),.56,24,3+sx) for sx in(-1,1)];bow(B,0,-1.10,NZ+2.0,.9);on_("pdl","mayor",obj(B,"Чубчик пуделя","Реквизит"),"head")
B=MB();[pom(B,(x,-.34,NZ-.42+dz),.55,22,k) for k,(x,dz) in enumerate(((-.55,0),(0,-.20),(.55,0),(0,.16)))];on_("pdl","mayor",obj(B,"Манишка","Реквизит"),"chest");B=MB();B.cone((0,.45,D0["hipz"]+.1),(0,1.25,D0["hipz"]+.75),.10,.08,'f0c8b0',k=8);pom(B,(0,1.40,D0["hipz"]+.92),.52,24,9);on_("pdl","mayor",obj(B,"Хвост","Реквизит"),"hips")
for s in "RL":
    sx=-1 if s=="R" else 1;B=MB();pom(B,(sx*(D0["shx"]+.14),0,R0["fa"+s][2]-.62),.50,24,11+sx);on_("pdl","mayor",obj(B,"Манжет "+s,"Реквизит"),"fa"+s);B=MB();pom(B,(sx*D0["hipw"],0,.92),.62,26,14+sx);on_("pdl","mayor",obj(B,"Гетра "+s,"Реквизит"),"sh"+s)
B=MB();B.cone((0,0,NZ+.05),(0,-.10,NZ-2.5),.66,2.0,'ffffff',k=26,sm=True);ring3(B,.70,.66,NZ+.05,.10,'8fd0ea',22);on_("sheet","mayor",obj(B,"Простыня","Реквизит"),"chest")
# чемпион: корона, мантия, медали
B=MB();n=10
for i in range(n):a,b=2*pi*i/n,2*pi*(i+1)/n;r_=.74;P=lambda t_,z:(r_*cos(t_),r_*sin(t_),NZ+1.46+z);B.add([P(a,0),P(b,0),P(b,.34),P(a,.34)],[(0,1,2,3),(3,2,1,0)],'ffcf45');B.add([P(a,.34),P(b,.34),P((a+b)/2,.92)],[(0,1,2),(2,1,0)],'ffcf45');B.ball(P((a+b)/2,.95),(.09,.09,.09),['e8263a','3f8fd8'][i%2],sub=2)
ring3(B,.76,.76,NZ+1.48,.10,'ffe08a',24);on_("crown","gran",obj(B,"Корона","Реквизит"),"head")
B=MB();NC=18
for j in range(8):
    for i in range(NC):
        P=lambda i_,j_:(lambda a,u:((.84+1.15*u)*cos(a),.12+(.66+.90*u)*sin(a)+.25*u,NZ+.04-(NZ-.30)*u))(-.42+(pi+.84)*i_/NC,j_/8);B.add([P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)],[(0,1,2,3),(3,2,1,0)],'c8202a',sm=True)
    for i_ in(0,NC):B.ball(P(i_,j+.5),(.17,.17,.24),'ffffff',sub=2)
[B.ball((.80*cos(a),.18+.72*sin(a),NZ+.0),(.24,.22,.22),['ffffff','2a2a34'][i%5==0],sub=2) for i,a in enumerate(np.linspace(-.5,pi+.5,16))];on_("cape","gran",obj(B,"Мантия","Реквизит"),"chest")
B=MB()
for i,(x,z) in enumerate(((-.48,-.75),(0,-.95),(.48,-.75),(-.26,-1.38),(.26,-1.38))):B.box((x,-.62,NZ+z+.30),(.20,.05,.42),['3f8fd8','e8463c'][i%2]);B.ball((x,-.68,NZ+z),(.22,.06,.22),'ffcf45',sub=3)
on_("crown","gran",obj(B,"Медали","Реквизит"),"chest")
# последнее место
B=MB();B.box((0,-.66,NZ-.45),(.34,.05,.9),'8a8a96');B.cone((0,-.66,NZ-1.05),(0,-.80,NZ-1.05),.62,.62,'a8743c',k=24);B.cone((0,-.79,NZ-1.05),(0,-.83,NZ-1.05),.48,.48,'c8945a',k=24);on_("med","hero",obj(B,"Медаль последнего","Реквизит"),"chest");on_("med","hero",text("47",(0,-.86,NZ-1.05),.52,'5a3416',"Реквизит",ex=.02),"chest")
B=MB();B.box((0,-.63,NZ-.95),(1.35,.06,1.35),'ffffff',b=.05);heartmesh(B,(0,-.70,NZ-.95),.34,'ff5a8a',(0,0,0),0);ring3(B,.72,.66,NZ+.06,.08,'8fd0ea',22);on_("bib","hero",obj(B,"Слюнявчик","Реквизит"),"chest")
B=MB();B.box((0,-.70,NZ+1.02),(1.30,.14,.40),'b07ae0',b=.10);ring3(B,.76,.74,NZ+1.02,.05,'8a5ac8',22);on_("mask","hero",obj(B,"Маска для сна","Реквизит"),"head")
def slipper(B,x,y,z,s=1.,flip=1):
    B.ball((x,y,z+.12*s),(.42*s,.78*s,.20*s),'ff8ac0',sub=3);B.ball((x,y-.30*s,z+.32*s),(.44*s,.50*s,.32*s),'ffa8d0',sub=3);[B.ball((x+sx*.18*s,y-.28*s,z+.72*s),(.09*s,.07*s,.30*s),'ffffff',sub=2) for sx in(-1,1)];[B.ball((x+sx*.14*s,y-.76*s,z+.40*s),(.05*s,)*3,'2a1a24',sub=1) for sx in(-1,1)];B.ball((x,y-.80*s,z+.28*s),(.07*s,.05*s,.05*s),'ff4f8a',sub=1)
for s in "RL":sx=-1 if s=="R" else 1;B=MB();slipper(B,sx*D0["hipw"],-.10,.0,1.15);on_("slipon","hero",obj(B,"Тапок "+s,"Реквизит"),"ft"+s)
DK=G.DIM["ryk"];RK=M.rest(DK);KZ=RK["head"][2];B=MB();[slipper(B,sx*.56,-1.72,KZ-.72,.92) for sx in(-1,1)];B.box((0,-1.42,KZ-.42),(1.5,.30,.14),'ff8ac0',b=.05);on_("slip","ryk",obj(B,"Тапки в зубах","Реквизит"),"head")
B=MB();ring3(B,1.42,1.28,KZ-.08,.20,'3f8fd8',34,.02);[B.ball((1.52*cos(a),.02+1.38*sin(a),KZ-.08),(.09,.09,.09),'fff2c0',sub=1) for a in np.linspace(0,2*pi,17)[:-1]];B.cone((0,-1.42,KZ-.78),(0,-1.58,KZ-.78),.62,.62,'ffcf45',k=28);on_("rcol","ryk",obj(B,"Ошейник Рыка","Реквизит"),"chest");on_("rcol","ryk",text("РЫК",(0,-1.62,KZ-.78),.46,'7a3a10',"Реквизит",ex=.02),"chest")
for i,c in((1,'ff5a9a'),(2,'3fa8ff'),(3,'ffd23c'),(4,'3f8fd8')):leash("ld%d"%i,"поводок %d"%i,c,.13)
# ================================================================ улица
street("st",0,L=150,kh=("hd","hn"),second=False,seed=3,trees=True);hrow("hd",-60,60,36,1.9,8.6,(),3,0,False);sky_day();cl=tintcloud("закат","f8c8a8","f09a86",.18);cloudring("dsky",cl,24,4,(300,460),(70,170),(8,15),(-1.5,1.5));tree,pine,GRS,FLW=G.gn
B=MB();x,y=-6.8,-1.4;B.cone((x,y,0),(x,y,.3),.75,.70,'c8202a',k=14);B.cone((x,y,.3),(x,y,1.9),.50,.46,'e8362e',k=14);B.ball((x,y,1.95),(.50,.50,.40),'e8362e',sub=2);B.ball((x,y,2.4),(.14,.14,.14),'ffcf45',sub=2);[B.cone((x+sx*.4,y,1.3),(x+sx*.8,y,1.3),.22,.22,'ffcf45',k=10) for sx in(-1,1)];put("st",obj(B,"Гидрант"))
b,t_=signpost(["ВЫГУЛ","ЛЮДЕЙ"],w=4.6,h=2.6,z=5.0,size=.86,c='3f8a4a');put("park",[b.obj("Табличка парка",coll("Реквизит"))]+t_);[o.__setattr__("location",Vector(o.location)+Vector((PX-5.6,1.2,0))) for o in [bpy.data.objects["Табличка парка"]]+t_]
# ================================================================ парк
put("park",obj(disc('7cbc58',900,-.16,PX),"Газон"));B=MB();tiles(B,PX-40,PX+40,9.0,13.4,2.2,('e4d2aa','d8c49a','ecdcb8'),.02,4);put("park",obj(B,"Дорожка"))
for i in range(46):
    x=q.uniform(-34,34);y=q.uniform(12,44) if i%4 else q.uniform(3,9);
    if y<11 and abs(x)<13:continue
    put("park",inst(q.choice([tree,pine,tree]) if y>13 else q.choice(GRS+FLW),(PX+x,y+(4 if y>11 else 0),0),i,q.uniform(1.3,2.3) if y>13 else 1.4,n="Дерево парка"))
for i in range(60):put("park",inst(q.choice(GRS+FLW),(PX+q.uniform(-22,22),q.uniform(-15,7),0),i,q.uniform(.7,1.2),n="Трава парка"))
put("park",inst(me("Скамья парка",bench,13.,'a8683c'),(PX-9.5,9.0,0),0,1.35,n="Скамья"),inst(me("Скамья парка",bench,13.,'a8683c'),(PX+10,9.4,0),0,1.35,n="Скамья"));B=MB();[B.box((PX-42+i*2.2,15.2,1.1),(.36,.2,2.2),'fff6e6',b=.05) for i in range(39)];[B.box((PX,15.2,z),(86,.14,.26),'fff6e6') for z in(.8,1.7)];put("park",obj(B,"Штакетник"))
garland("park",(PX-14,8,9.6),(PX+14,8,9.6),2.4,29,1.1);B=MB();[B.cone((PX+sx*14,8,0),(PX+sx*14,8,9.8),.2,.16,'8a5a34',k=8) for sx in(-1,1)];put("park",obj(B,"Столбы гирлянды"))
# ================================================================ салон
rm("sal",SX,0,wl='ffc4dc',st='ffd4e6',fl=('f6eef2','e4d8e0','f6eef2'),W_=30,h=27,back=8.,win=None,skirt='ffffff',e=1.0);B=MB()
B.box((SX+4.6,7.3,7.2),(7.0,.4,9.6),'ffcf45',b=.25);B.box((SX+4.6,7.05,7.2),(6.2,.12,8.8),'cfeefa');[B.ball((SX+4.6+3.5*cos(a),7.0,7.2+4.7*sin(a)),(.26,.20,.26),'fff6d0',sub=2,m=1) for a in np.linspace(0,2*pi,19)[:-1]]
shelf(B,SX-6.8,7.2,7.6,7.6,4,9,'ffffff');shelf(B,SX-6.8,7.2,4.2,7.6,7,9,'ffffff');B.box((SX-1.2,-2.7,2.55),(3.2,2.9,.55),'e8463c',b=.18);B.box((SX-1.2,-1.1,4.2),(3.0,.6,3.2),'e8463c',b=.22);B.cone((SX-1.2,-2.7,0),(SX-1.2,-2.7,.25),1.5,1.4,'c8d0dc',k=24);B.cone((SX-1.2,-2.7,.2),(SX-1.2,-2.7,2.4),.34,.34,'c8d0dc',k=14)
for i in range(16):z=2.4+i*.42;B.cone((SX-12.4,6.2,z),(SX-12.4,6.2,z+.42),.62,.62,['e8263a','ffffff','3f6fd8','ffffff'][i%4],k=18);
B.ball((SX-12.4,6.2,9.4),(.62,.62,.62),'c8d0dc',sub=3);B.cone((SX-12.4,6.2,0),(SX-12.4,6.2,2.4),.5,.62,'c8d0dc',k=14);put("sal",obj(B,"Салон"),text("ЛЮДИ И ШЕРСТЬ",(SX-2.6,7.55,13.6),1.35,'e0408a',ex=.06));B=MB();q2=random.Random(5)
for i in range(70):a=q2.uniform(0,2*pi);d_=q2.uniform(1.4,5.0);B.ball((SX-1.2+d_*cos(a),-3.0+d_*.7*sin(a),.12),(q2.uniform(.12,.34),)*3,q2.choice(['ffffff','f2eef8','e8e2f0']),sub=1)
put("wool",obj(B,"Шерсть на полу"));CRL=balls("crl",34,'ffffff',.24,0,"Клок")
B=MB();[(B.box((-1.15,0,sz*.42),(2.3,.10,.26),'d8dfe8',r=(0,sz*.34,0),b=.04),ring3(B,.001,.001,0,.0,'000000',3) if 0 else None,[B.cone((.35+.42*cos(a),0,-sz*.55+.42*sin(a)),(.35+.42*cos(a+.7),0,-sz*.55+.42*sin(a+.7)),.10,.10,'e8463c',k=7,sm=True) for a in np.arange(0,6.3,.7)]) for sz in(-1,1)];B.ball((0,-.06,0),(.12,.12,.12),'8d95a3',sub=2);pr("scis","ножницы",B,(SX,0,6),0,1.25)
B=MB();q3=random.Random(2)
for i in range(18):a=q3.uniform(0,2*pi);r_=q3.uniform(3.2,5.4);p=(r_*cos(a),0,r_*sin(a));s_=q3.uniform(.22,.55);[B.add([(p[0]+s_*cos(b),0,p[2]+s_*sin(b)),(p[0]+s_*.16*cos(b+.785),0,p[2]+s_*.16*sin(b+.785)),(p[0]+s_*.16*cos(b-.785),0,p[2]+s_*.16*sin(b-.785))],[(0,1,2),(2,1,0)],'ffffff',m=1) for b in(0,pi/2,pi,3*pi/2)];B.ball(p,(s_*.16,.02,s_*.16),'ffffff',sub=1,m=1)
pr("twk","сияние",B,(SX-1,-3.4,5.4),0,1.,shadow=False)
# ================================================================ массовка-монстры, трибуны
DM=dimsb.D;FIG=[];FD=[]
for n,S in(("ryk",X_.KOS),("ryz",X_.RYZ),("zel",X_.ZEL),("bob",X_.BOB),("bor",X_.BOR),("krot",X_.KROT)):a,b=frozen(n,S,DM[n]);FIG.append(a);FD.append(b)
def stands(k,X,Y,W_=56,rows=3,step=6.4,seed=1,ex=()):
    q_=random.Random(seed);B=MB()
    for j in range(rows):z=1.4+2.6*j;B.box((X,Y+j*5.0,z/2),(W_,5.0,z),['c8485a','a83a4c'][j%2],b=.06);B.box((X,Y-2.4+j*5.0,z-.12),(W_+.2,.3,.34),'ffcf45',b=.04)
    put(k,obj(B,"Трибуна "+k))
    for j in range(rows):
        for i in range(int(W_/step)):x=X-W_/2+(i+.5+.5*(j%2))*step+q_.uniform(-.5,.5);(stand_(k,q_.choice(FIG if q_.random()<.55 else FD),x,Y+j*5.0,1.4+2.6*j,(X,-14),q_.uniform(1.0,1.22)) if x<X+W_/2 and not any(a<x-X<b and j<c for a,b,c in ex) else None)
def flagpoles(k,X,Y,W_,h,c=('e8463c','3f8fd8','ffcf45','4fb56a')):
    B=MB()
    for i in range(5):x=X-W_/2+i*W_/4;B.cone((x,Y,0),(x,Y,h),.18,.14,'fff6e6',k=8);B.ball((x,Y,h+.2),(.3,.3,.3),'ffcf45',sub=2);B.add([(x,Y,h-.2),(x+3.4,Y,h-1.2),(x,Y,h-2.2)],[(0,1,2),(2,1,0)],c[i%4])
    put(k,obj(B,"Флагштоки "+k));[garland(k,(X-W_/2+i*W_/4,Y,h-2.6),(X-W_/2+(i+1)*W_/4,Y,h-2.6),2.2,21,1.2) for i in range(4)]
# ================================================================ ринг выставки
put("ring",obj(disc('8cbc62',900,-.2,RX),"Поле"));B=MB();B.cone((RX,-3,-.10),(RX,-3,.02),17.5,17.5,'e8dcc0',k=64);B.cone((RX,-3,.0),(RX,-3,.06),15.2,15.2,'4f9f5a',k=64);B.cone((RX,-3,.05),(RX,-3,.09),12.4,12.4,'5fb46a',k=64);B.cone((RX,-3,.08),(RX,-3,.11),5.0,5.0,'6fc47a',k=48)
for i in range(44):
    a=2*pi*i/44
    if abs(((a+pi/2+pi)%(2*pi))-pi)<.62:continue
    x,y=RX+16.2*cos(a),-3+16.2*sin(a)
    if y>8.5:continue
    B.cone((x,y,0),(x,y,1.7),.14,.14,'ffffff',k=8);b=a+2*pi/44;B.cone((x,y,1.45),(RX+16.2*cos(b),-3+16.2*sin(b),1.45),.09,.09,'e8463c',k=6)
put("ring",obj(B,"Манеж"));stands("ring",RX,16.5,60,3,6.4,2);flagpoles("ring",RX,30.5,56,17)
B=MB();[B.cone((RX+sx*12.6,11.6,0),(RX+sx*12.6,11.6,16.4),.34,.30,'8a5a34',k=10) for sx in(-1,1)];B.box((RX,11.5,14.4),(24.6,.5,4.2),'c8303a',b=.12);B.box((RX,11.2,14.4),(23.8,.2,3.5),'fff6e0',b=.06);[heartmesh(B,(RX+sx*10.6,11.0,14.4),.8,'ff5a8a',(0,0,0),0) for sx in(-1,1)];put("ring",obj(B,"Вывеска"),text("ВЫСТАВКА ЛЮДЕЙ",(RX,11.0,14.4),1.86,'a8202a',ex=.06))
lp("ring","warm","POINT","Тёплый на манеж",(RX-9,-20,13),5200,(1,.82,.60),size=5.);lp("ring","cold","POINT","Холодный на манеж",(RX+13,-14,11),2600,(.70,.78,1),size=5.);spot("spt","Софит",(RX,-15,27),(RX,-4,1.5),30000,(1,.94,.80),.52,1.2,.5);bc=beamcone("Луч",(RX,-15,27),(RX,-4.4,.2),.7,7.4,"fff2c8",.10);put("spt",bc);bc.visible_shadow=False
B=MB();B.box((RX,1.0,1.2),(4.6,4.0,2.4),'ffcf45',b=.08);B.box((RX-4.7,1.0,.75),(4.6,4.0,1.5),'d8dfe8',b=.08);B.box((RX+4.7,1.0,.5),(4.6,4.0,1.0),'d8944a',b=.08);PD=[obj(B,"Подиум","Реквизит")]+[text(t,(x,-1.06,z),1.3,'8a5a10',"Реквизит",ex=.03) for t,x,z in(("1",RX,1.2),("2",RX-4.7,.72),("3",RX+4.7,.46))];put("pod",PD)
B=MB();B.box((RX,6.0,1.2),(4.6,4.0,2.4),'ffcf45',b=.08);B.box((RX-4.7,6.0,.75),(4.6,4.0,1.5),'d8dfe8',b=.08);B.box((RX+4.7,6.0,.5),(4.6,4.0,1.0),'d8944a',b=.08);put("pod2",obj(B,"Подиум сзади"),*[text(t,(x,3.94,z),1.3,'8a5a10',ex=.03) for t,x,z in(("1",RX,1.2),("2",RX-4.7,.72),("3",RX+4.7,.46))])
def cup(s=1.):
    B=MB();B.cone((0,0,0),(0,0,.35*s),.52*s,.46*s,'6a4326',k=14);B.cone((0,0,.35*s),(0,0,.95*s),.16*s,.12*s,'ffcf45',k=12);P=[(.14,.95),(.52,1.25),(.66,1.75),(.70,2.25)];[B.cone((0,0,a[1]*s),(0,0,b[1]*s),a[0]*s,b[0]*s,'ffcf45',k=20,sm=True) for a,b in zip(P,P[1:])];B.cone((0,0,2.2*s),(0,0,2.26*s),.62*s,.62*s,'c98f1c',k=20)
    for sx in(-1,1):[B.cone((sx*(.62+.34*sin(pi*i/6))*s,0,(1.35+.75*i/6)*s),(sx*(.62+.34*sin(pi*(i+1)/6))*s,0,(1.35+.75*(i+1)/6)*s),.07*s,.07*s,'ffcf45',k=6) for i in range(6)]
    return B
for i in range(11):pr("cups","кубок %d"%i,me("Кубок",cup),(RX-9.5+1.9*i,7.4,.05))
B=MB();B.cone((0,0,0),(0,0,4.0),.17,.15,'8a5a34',k=8);B.box((0,-.1,7.0),(5.4,.26,6.6),'e8262e',b=.20);B.box((0,-.22,7.0),(4.9,.16,6.1),'fffaf0',b=.15);z=7.9;B.ball((0,-.34,z-.35),(.62,.06,.78),'5f2716',sub=3);B.ball((0,-.36,z+.62),(.48,.06,.42),'5f2716',sub=3)
for sx in(-1,1):B.cone((sx*.30,-.36,z+.9),(sx*.72,-.36,z+1.35),.13,.02,'c8a06a',k=6);B.cone((sx*.5,-.36,z+.1),(sx*1.12,-.36,z+.95),.16,.12,'5f2716',k=8);B.cone((sx*.3,-.36,z-.9),(sx*.75 if sx>0 else sx*.35,-.36,z-1.55 if sx<0 else z-1.35),.19,.15,'5f2716',k=8);B.ball((sx*.17,-.42,z+.68),(.08,.03,.09),'fff2b0',sub=1)
ring3_=[B.cone((1.95*cos(2*pi*i/44),-.42,z+1.95*sin(2*pi*i/44)),(1.95*cos(2*pi*(i+1)/44),-.42,z+1.95*sin(2*pi*(i+1)/44)),.16,.16,'e8262e',k=6,sm=True) for i in range(44)];B.box((0,-.48,z),(3.8,.10,.30),'e8262e',r=(0,.78,0));pr("ban","запрет",[B.obj("Запрет",coll("Реквизит")),text("НЕ ТАНЦЕВАТЬ",(0,-.36,4.62),.56,'c8202a',"Реквизит",ex=.02)],(RX-3.6,.8,0),5)
for i,x in enumerate((-15,-9.4,-3.4,3.0,9.0,14.8)):stand_("frow",(FD if i%2 else FIG)[(i*2+1)%6],RX+x,-20-(i%2)*1.6,-4.6-(i%2)*.4,(RX,0),1.15,False)
B=MB();B.box((0,0,1.5),(4.4,.24,1.7),'a8743c',b=.08);B.box((0,-.14,1.5),(4.0,.08,1.35),'c8945a',b=.05);B.cone((0,.1,0),(0,.1,1.4),.13,.13,'6a4326',k=8);pr("last","место 47",[B.obj("Табличка 47",coll("Реквизит")),text("47 МЕСТО",(0,-.22,1.5),.66,'4a2a10',"Реквизит",ex=.02)],(RX-1.7,-11.6,0),0,1.12);B=cup(.62);pr("last","кубок последний",B,(RX+2.3,-11.6,0),0,1.);cn=[flakes("last","conf",60,(RX-12,RX+12,-14,2,-10,10),3,4,.30)]
# ================================================================ жюри
put("jury",obj(disc('8cbc62',900,-.2,JX),"Поле жюри"));B=MB();tiles(B,JX-26,JX+26,-16,10,2.6,('e8dcc0','ded0b0','f0e6cc'),.02,6);put("jury",obj(B,"Помост жюри"));stands("jury",JX,15.0,58,3,6.4,7);flagpoles("jury",JX,29,54,17)
B=MB();B.box((JX,-.4,4.55),(25,3.6,.42),'8a5630',b=.10);B.box((JX,-2.0,2.4),(24.6,.3,4.3),'c8303a',b=.06);[B.cone((JX-12+i*1.0,-2.2,.62),(JX-12+i*1.0,-2.2,.12),.32,.05,'ffcf45',k=6) for i in range(25)];B.box((JX,-2.2,4.1),(24.8,.2,.5),'ffcf45',b=.04)
for x in(-9.6,-3.2,4.0,10.2):B.cone((JX+x,-1.2,4.76),(JX+x,-1.2,6.1),.34,.42,'cfeefa',k=14)
[B.box((JX+x,-.9,4.80),(2.2,1.5,.06),'fffdf4',r=(0,0,.1)) for x in(-6.4,.8,7.6)];put("jtab",obj(B,"Стол жюри"),text("ЖЮРИ",(JX,-2.30,2.5),2.1,'ffe9b0',ex=.06));lp("jury","warm","POINT","Тёплый на жюри",(JX-9,-18,13),4600,(1,.82,.60),size=5.);lp("jury","cold","POINT","Холодный на жюри",(JX+13,-13,11),2400,(.70,.78,1),size=5.)
B=MB();B.cone((0,0,-1.6),(0,0,2.6),.15,.15,'8a5a34',k=8);B.box((0,-.1,3.9),(6.6,.28,3.2),'c8202a',b=.14);B.box((0,-.24,3.9),(6.1,.14,2.7),'fffaf0',b=.08);pr("sgn","знак",[B.obj("Знак судьи",coll("Реквизит")),text("В ПРИЮТ",(0,-.36,3.9),1.35,'c8202a',"Реквизит",ex=.03)],(JX+5,0,6),0,1.25)
B=MB();B.ball((0,-.10,0),(.92,.04,.74),'5a0f1c',sub=4);B.ball((0,-.13,-.34),(.52,.03,.30),'ff7a90',sub=3)
for sz in(-1,1):[B.box((-.66+.22*i+.0,-.15,sz*(.50-.16*((i-3)/3.)**2)),(.20,.05,.26 if i!=4 or sz<0 else .001),'fffdf4' if (i*3+sz)%5 else 'ffd23c',b=.03) for i in range(7)]
[B.cone((1.05*cos(2*pi*i/30),0,1.05*sin(2*pi*i/30)),(1.05*cos(2*pi*(i+1)/30),0,1.05*sin(2*pi*(i+1)/30)),.14,.14,'c98a1e',k=8,sm=True) for i in range(30)];B.cone((.95,0,-.75),(2.2,0,-1.9),.16,.20,'6a3a1e',k=10);e=pr("lup","лупа",B,(JX,-9.4,5.4),0,1.);gl=B.obj if 0 else None;B=MB();B.cone((0,.02,0),(0,-.02,0),1.02,1.02,'d8f4ff',k=30);o=B.obj("Стекло лупы",coll("Реквизит"));paint(o,flatmat("Стекло лупы","d8f4ff",.05,.15,0,.22));o.parent=e;o.visible_shadow=False;put("lup",o)
TRS=drops("tear",40,'6fc4f8',.17);SWT=drops("swt",7,'8fd4f8',.13)
# ================================================================ приют
B=MB();B.box((KX,9.4,8),(46,.6,17),'5a6a8a');[B.box((KX-23+i*3.1+(1.5 if j%2 else 0),9.05,.8+j*1.5),(2.9,.12,1.36),q.choice(['66789a','5f7092','6d80a4']),b=.05) for i in range(16) for j in range(11)];[B.box((KX-23+i*2.4,-6,-.13),(2.34,34,.26),['6a7284','626a7c','727a8c'][i%3],b=.03) for i in range(20)]
for i in range(3):
    x=KX+(i-1)*10.4;[B.box((x+sx*4.9,1.0,5.9),(.44,.44,11.8),'2f3a52',b=.06) for sx in(-1,1)];[B.box((x,1.0,z),(10.2,.44,.44),'2f3a52',b=.06) for z in(.3,11.6)];[B.cone((x-4.9+k*1.225,1.0,.3),(x-4.9+k*1.225,1.0,11.6),.11,.11,'46546f',k=8) for k in range(1,8)];[B.box((x+sx*4.9,5.2,5.9),(.30,8.4,11.8),'44526e') for sx in(-1,1)];B.box((x,5.2,11.7),(10.2,8.4,.30),'3a4660')
    B.box((x,.72,13.0),(6.8,.22,2.0),'8a5a34',b=.08);B.box((x,.58,13.0),(6.4,.10,1.6),'fff2d8',b=.05);[B.cone((x+sx*2.6,.8,12.0),(x+sx*2.6,.8,12.2),.08,.08,'2f3a52',k=6) for sx in(-1,1)];put("shel",text(("ЛИНЯЕТ","ХРАПИТ","ВЫРОС")[i],(x,.50,13.0),1.18,'8a2a1a',ex=.03))
    B.cone((x+3.4,2.4,.02),(x+3.4,2.4,.62),.85,.70,'e8463c' if i!=1 else '3f8fd8',k=20);B.cone((x+3.4,2.4,.60),(x+3.4,2.4,.64),.62,.62,'8a5a34',k=20);[B.cone((x+q.uniform(-4,4),q.uniform(2,8),.05),(x+q.uniform(-4,4),q.uniform(2,8),.12),.05,.05,'d8b45a',k=4) for _ in range(16)]
    B.cone((x,-2.2,16.2),(x,-2.2,14.6),.9,.14,'2f3a52',k=16);B.ball((x,-2.2,14.4),(.34,.34,.34),'ffe9b0',sub=2,m=1);lp("shel","b","POINT","Лампочка приюта %d"%i,(x,-4.6,12.0),3000,(1,.84,.58),size=.8);lp("shel","in","POINT","Свет в клетке %d"%i,(x,-.4,7.0),900,(1,.86,.66),size=1.5)
put("shel",obj(B,"Приют"));lp("shel","fill","POINT","Холодный в приюте",(KX-3,-20,9),6400,(.58,.70,1),size=6.);B=MB();q4=random.Random(4)
for i in range(120):a=q4.uniform(0,2*pi);d_=q4.uniform(0,3.0);p=(KX-10.4+d_*cos(a)*1.2,2.6+d_*.6*sin(a),.1+.5*max(0,1-d_/2.6)*q4.random());B.cone(p,(p[0]+q4.uniform(-.5,.5),p[1]+q4.uniform(-.4,.4),p[2]+q4.uniform(0,.35)),.09,.02,q4.choice(['f2f0ea','dcdad6','c8c6c4']),k=4)
put("shel",obj(B,"Клочья бороды"));HAIR=drops("hair",16,'f0eee8',.13);zzz("zz1","храп",(KX+1.4,.4,7.6),1.1);zzz("zz2","сон",(BX-9,-3.0,7.0),1.3)
# ================================================================ спальня Рыка
rm("bed",BX,0,wl='6a5aa8',st='7464b4',fl=('9a6a44','8e603c','a4744c'),W_=48,h=30,back=14.,win=-13.5,winz=17.,sky_='24346e',curt='e8a03a',skirt='f0e2c8',stp=3.0,e=1.55,light_=False);X=BX+3.0
lp("bed","key","POINT","Ночник",(BX-8,-17,16),7600,(1,.80,.56),size=5.);lp("bed","fill","POINT","Лунный",(BX+14,-15,15),4600,(.56,.68,1),size=6.);lp("bed","back","POINT","На стену",(BX-1,6,20),1500,(1,.82,.60),size=3.)
B=MB();B.box((X,1.3,1.3),(17.6,16.4,2.4),'8a5630',b=.2);B.box((X,1.3,3.2),(16.6,15.6,2.3),'fbf7ee',b=.5,seg=3);B.box((X,10.0,6.4),(18.4,1.0,11.6),'8a5630',b=.35);B.box((X,9.4,6.6),(15.6,.4,8.6),'a8683c',b=.25);[B.ball((X+sx*8.9,9.8,12.6),(.8,.8,.8),'ffcf45',sub=3) for sx in(-1,1)];[B.box((X+sx*4.0,6.6,5.2),(6.6,4.2,1.7),'ffffff',b=.7,seg=4) for sx in(-1,1)];[heartmesh(B,(X+sx*4.0,4.42,5.3),.7,'ff8ab8',(0,0,0),0) for sx in(-1,1)]
for i in range(6):
    for j in range(4):B.box((X-7.0+i*2.8,-4.8+j*2.5,4.36),(2.72,2.42,.22),['e8607a','ffd0dc','c8485f','ffb8c8'][(i+j*3)%4],b=.08)
[B.box((X-7.0+i*2.8,-6.62,3.2),(2.72,.24,2.5),['e8607a','ffd0dc','c8485f','ffb8c8'][(i+3)%4],b=.06) for i in range(6)];put("bed",obj(B,"Кровать великана"));B=MB();x,y=BX-9.2,-2.6
for i,c in enumerate(('b8744a','e0b080','b8744a','e8c8a0')):B.ball((x,y,.02+.03*i),(9.4-1.3*i,6.6-1.0*i,.12),c,sub=4)
[B.cone((x+9.3*cos(a),y+6.5*sin(a),.06),(x+9.9*cos(a),y+7.0*sin(a),.03),.12,.03,'e0b080',k=5) for a in np.linspace(0,2*pi,40)];put("bed",obj(B,"Коврик"))
B=MB();frame_(B,BX-13.2 if 0 else BX-3.6,13.6,19.5,7.4,8.4,'c98a1e','bfe3f2');x,z=BX-3.6,19.2;B.box((x,13.40,z-.1),(3.0,.10,2.8),'f0b48c',b=.3);B.box((x,13.34,z+1.6),(3.4,.10,1.3),'2f66c8',b=.3);B.box((x,13.30,z+.95),(3.6,.10,.30),'1f4fa0',b=.1);[(B.ball((x+sx*.62,13.30,z+.1),(.34,.05,.44),'ffffff',sub=2),B.ball((x+sx*.62,13.26,z+.05),(.18,.05,.24),'1a1420',sub=2)) for sx in(-1,1)];[B.cone((x-.6+.2*i,13.30,z-.75-.16*sin(pi*i/6)),(x-.6+.2*(i+1),13.30,z-.75-.16*sin(pi*(i+1)/6)),.08,.08,'8a2a2a',k=5) for i in range(6)];bow(B,x+1.0,13.28,z+2.5,1.1);heartmesh(B,(x-2.6,13.3,z-3.0),.5,'ff4f8a',(0,0,0),0);put("bed",obj(B,"Портрет Пуси"),text("ПУСЯ",(x+.3,13.3,z-3.1),1.0,'a8184a',ex=.02))
B=MB();x,y=BX-3.4,-9.0;B.cone((x,y,0),(x,y,.95),1.55,1.25,'ff7ab0',k=28);B.cone((x,y,.90),(x,y,.98),1.12,1.12,'c8803a',k=28);[B.ball((x+q.uniform(-.7,.7),y+q.uniform(-.7,.7),1.05),(.28,.28,.20),q.choice(['e8a03a','c86a2a','f0c060']),sub=2) for _ in range(12)];put("bowl",obj(B,"Миска"),text("ПУСЯ",(x,y-1.42,.46),.62,'ffffff',ex=.03,rot=(pi/2-.28,0,0)))
B=MB();put("bed",inst(me("Торшер великана",lampf,'ffcf7a',17.),(BX-20,7,0),0,1.,n="Торшер"));lp("bed","l","POINT","Торшер",(BX-18,3,17),1600,(1,.78,.45),size=1.);SPN=MB();SPN.cone((-2.4,0,-.5),(0,0,0),.09,.09,'d8dde6',k=8);SPN.ball((.40,0,.02),(.52,.36,.15),'d8dde6',sub=3);SPN.ball((.42,0,.16),(.42,.30,.20),'ffb84a',sub=3);pr("spoon","ложка",SPN,(BX,-8,7),0,1.0)
# ================================================================ планы
NK=D0["neck"]-D0["waist"];NKR=DK["neck"]-DK["waist"]
def more(q_,x,on,mv):
    f0,n,fr,t=x.f0,x.n,x.fr,x.t;T=q_["t"];nm=q_["name"];S0=q_["set"].split()[0]
    for (l,a,hb,p,sag) in q_.get("lead") or ():
        on.add("ld"+l[-1]);H=bpos(x,a,hb,(0,-.1,-.15));P=bpos(x,p,"chest",(0,-.66,NK) if p!="ryk" else (0,-1.30,NKR));leashmv(mv,l,H,P,sag)
    if S0=="jury" and nm not in("Зубы","Шерсть"):on.add("jtab")
    if q_.get("ball"):on.add("ball")
    if q_.get("snip"):
        on|={"scis","sheet","crl","wool"};H=bpos(x,"wolf","hdR",(0,0,-.35));k=np.zeros(n)
        for a in q_["snip"]:k=np.maximum(k,np.exp(-((t-a)/.07)**2))
        mv["ножницы"]=dict(at=H+np.array([0,-.35,.1]),sz=1.25*(1.25-1.05*k),ry=-8+0*t);burst(CRL,fr,t,q_["snip"],(SX-1.2,-3.2,8.4),4.6,4.6,15.,1.3,1.1,3,.2)
    if q_.get("poodle"):on|={"pdl","wool","twk"};z=q_["shine"];k=np.where(t<z,.0001,1.);mv["сияние"]=dict(s=k*(.85+.25*np.clip((t-z)*5,0,1)+.06*np.sin(t*17)),ry=10*np.sin(t*3))
    if q_.get("loupe"):on.add("lup");H=bpos(x,"krot","hdR",(0,0,-.2));L_=H+np.array([-2.15,-.45,1.95]);mv["лупа"]=dict(at=L_)
    if nm=="Шерсть":on|={"twk"};k=np.where(t<.14,.0001,.42);mv["сияние"]=dict(x=JX-1.35,y=-9.0,z=6.2,s=k*(1+.2*np.sin(t*30))*.7)
    if q_.get("ting"):
        for i in range(11):
            a=q_["ting"][i];w=t-a;k=np.where(w<0,.0001,np.minimum(1,w/.08)*(1+.35*np.exp(-9*np.maximum(w,0))*np.sin(17*w)));mv["кубок %d"%i]=dict(x=RX-5.2+1.04*i,y=-13.0,s=k*.66)
    elif "cups" in on and q_.get("bash"):
        th=q_.get("thump") or [.3,.9]
        for i in range(11):
            z=np.zeros(n);r_=np.zeros(n)
            for a in th:w=np.maximum(0,t-a-.01*i);z+=np.where(t>a+.01*i,np.maximum(0,(1.5+.5*((i*7)%5)/5)*np.sin(np.minimum(pi,w*11))),0);r_+=np.where((t>a+.01*i)&(w*11<pi),14*np.sin(w*22),0)
            mv["кубок %d"%i]=dict(z=.05+z,ry=r_+(0 if (q_.get("dance") is None or i%3) else 88*np.clip((t-th[min(len(th)-1,2+i//3)])*6,0,1)))
    if q_.get("sweat"):on.add("swt");H=bpos(x,"hero","head",(.0,-.50,1.10));dropanim(SWT,fr,t,H,.95,6.,.80,(t>q_["forgot"]+.05).astype(float),3,0.,1.6,.9,.8)
    if q_.get("sign") is not None or "sgn" in on:H=bpos(x,"hud","hdR",(0,0,-.3));mv["знак"]=dict(at=H+np.array([0,-.55,0]),ry=-3+3*np.sin(t*9)*np.exp(-np.maximum(0,t-q_["sign"])*4))
    if q_.get("cry"):
        on.add("tear");H=bpos(x,"hud","head",(0,-1.05,.95));S_=np.repeat(H[None],2,0);fr_=fr
        for j,sx in enumerate((-1,1)):dropanim(TRS[j*20:(j+1)*20],fr,t+1.,H+np.array([sx*.85,-.35,0]),.55,13.,.10,1.,5+j,0.,2.4,1.2,2.)
    if q_.get("shed"):on.add("hair");H=bpos(x,"ded","head",(0,-.9,.2));dropanim(HAIR,fr,t+2.,H,1.5,1.9,.75,1.,6,.15,0.,1.2,.5)
    if q_.get("snore"):on.add("zz1");p=(t*.9)%1.;mv["храп"]=dict(z=7.4+1.2*p,s=np.maximum(.0001,.5+.6*p),rz=0)
    if q_.get("zz"):on.add("zz2");p=(t*.45+.2)%1.;mv["сон"]=dict(x=BX-8.4+.8*p,y=-6.0,z=5.8+2.6*p,s=np.maximum(.0001,(.55+.7*p)*np.clip((1-p)*5,0,1)))
    if S0=="bed" and nm not in("На кровати я",):on.add("bowl")
    if nm=="Кормит":H=bpos(x,"ryk","hdR",(0,0,-.35));mv["ложка"]=dict(at=H+np.array([1.75,.25,.62]),ry=-16+0*t)
    if "last" in on:flakesanim(cn[0],fr,t,T,3.2,20.)
    if S0=="ring" and not "spt" in on:pass
roll(more);noshadow("Искры","Клок","Капля","Конфетти","Луч","поводок","Зеркал")
save("Town-E21")
