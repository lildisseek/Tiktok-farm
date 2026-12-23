"""«В этом городе» 20 «Пол — это лава»: улица с диванами и вулканом в конце, лава, остановка, класс, бассейн, шкаф дяди Гены → Town-E20.blend"""
import sys;sys.path.insert(0,"/home/claude/town")
from sets import *
import cast2 as C2
LVS=[f"lav{i}" for i in("",2,3,4,5)]
SH=begin(20,dict({n:K_(C2.LAV) for n in LVS},lmom=K_(C2.LAV)),("dawn","night"));q=random.Random(6);beats(toc="toctoc",slo="sloyer",xm="xmas",got="gotta")
for n in LVS+["lmom"]:C2.allglow(G.ACT[n][1][0])
BX,WX,WT=-35.2,34.,8.95
# ================================================================ улица; в конце проспекта — вулкан
street("st",0,L=220,ex=((-11.5,11.5),),kh=("hd","hn"),second=False,seed=4,trees=True)
for k,nt in(("hd",False),("hn",True)):hrow(k,-112,-14,35,1.9,8.6,(),3,0,nt);hrow(k,14,112,35,1.9,8.6,(),6,0,nt)
B=MB();B.box((0,34,-.10),(16,70,.2),'c8b48e');[B.box((sx*8.4,34,.12),(.8,70,.4),'b8a47e') for sx in(-1,1)];put("st",obj(B,"Проспект"));tree,pine,GRS,FLW=G.gn
for i in range(7):[put("st",inst(tree if i%2 else pine,(sx*10.2,14+i*9,0),i,1.3+.1*i,n="Дерево")) for sx in(-1,1)]
def volcano(B,x,y,h,r0,r1,seed=3,k=22,n=9):
    q_=random.Random(seed);V=[]
    for j in range(n+1):u=j/n;R_=r1+(r0-r1)*(1-u)**1.7;V.append([(x+R_*(1+q_.uniform(-.05,.05))*cos(2*pi*(i+.5*(j%2))/k),y+R_*(1+q_.uniform(-.05,.05))*sin(2*pi*(i+.5*(j%2))/k),h*u) for i in range(k)])
    for j in range(n):
        for i in range(k):B.add([V[j][i],V[j][(i+1)%k],V[j+1][(i+1)%k],V[j+1][i]],[(0,1,2,3)],q_.choice(['5a4650','4e3c48','665058']) if j>2 else q_.choice(['6a7a52','5e6e4a','748458']))
    for a,w,u0 in((-1.75,.10,.12),(-1.35,.07,.34),(-2.15,.06,.42),(-1.05,.05,.55)):      # потоки
        for m in range(14):
            u,v=[u0+(1-u0)*z for z in(m/14,(m+1)/14)];P=[]
            for z,s in((u,-1),(u,1),(v,1),(v,-1)):R_=(r1+(r0-r1)*(1-z)**1.7)*1.03;P.append((x+R_*cos(a+s*w+.05*sin(z*14)),y+R_*sin(a+s*w+.05*sin(z*14)),h*z+.3))
            B.add(P,[(0,1,2,3)],['ff7a1a','ffa82a','ff5a12'][m%3],m=1)
B=MB();volcano(B,0,122,46,64,13);put("st",obj(B,"Вулкан"));B=MB();B.cone((0,122,42),(0,122,43),12.6,12.6,'ffb02a',k=30,m=1);put("st",obj(B,"Жерло"));SMV=puffs("st",10,'6a5866',7.5,"Дым вулкана")
cl=tintcloud("закат","f4b8a4","e08a8a",.22);cloudring("dsky",cl,22,4,(300,460),(70,170),(8,15),(-1.5,1.5));sky_night()
# ================================================================ лава
LVM=liquid("лава",([(0,'6a0e04'),(.40,'c82c08'),(.52,'ff6a12'),(.62,'ff9a1e'),(.72,'ffd84a')],[(0,'2c1c1c'),(.44,'3c2826'),(.485,'ff7a1e'),(.505,'ffb43a'),(.53,'ff6a14'),(.575,'3a2624'),(1,'2a1a1a')]),.20,.92,rough=.75)
B=MB();B.add([(-260,-70,0),(560,-70,0),(560,60,0),(-260,60,0)],[(0,1,2,3)],'ffffff');o=B.obj("Лава",coll("Город"));paint(o,LVM);o.visible_shadow=False;pr("lava","лава",[o],(0,0,.35))
RIG=empty("Свет лавы",(0,0,0));LGL=[]
for x,y,e in((-6.5,-11.5,560),(6.5,-11.5,560),(-7,-1.5,340),(7,-1.5,340),(0,-15,420)):o=lp("lglow","lava","POINT","Отсвет лавы",(x,y,1.1),e,(1,.44,.12),size=1.6);o.parent=RIG;LGL.append(o)
SPK=sparks("spk",(-12,12,-10,5,-6,6),24,3,.055);[setattr(o,"parent",RIG) for o in SPK]
# ================================================================ диваны
COL=['e8463c','3f8fd8','ffcf45','4fb56a','8a5ac8','ff8a3a','ff8ac0','30b0a8'];sm_=lambda i:me("Диван%d"%(i%8),sofa,COL[i%8]);U,D_=people()
for k in range(-12,13):
    x=.4+8.4*k
    if k==-4 or abs(x-WX)<5.2 or -70<x<-54:continue
    put("sof",inst(sm_(k*3+40),(x,-2.7,0),q.uniform(-.04,.04),n="Диван"));put("sof",inst(sm_(k*5+3),(x+3.4,-13.4,0),pi+q.uniform(-.2,.2),n="Диван")) if k%3==0 and abs(x)>18 else None
    if abs(x)>13 and not -46<x<-28 and not -22<x<-7:
        for dx in(-1.7,1.6):o=inst(q.choice(U+D_[:4]),(x+dx,-3.4,1.72),q.uniform(-.35,.35),q.uniform(.92,1.02),"Толпа","Житель на диване");o.parent=hops("sof");put("sof",o)
for i,x in enumerate((-3.6,3.6)):put("sof2",inst(sm_(i*2+1),(x,-2.5,0),0,n="Диван"))
for i,x in enumerate((-12.4,12.4)):put("sof2",inst(sm_(i*2+4),(x,-2.5,0),0,n="Диван"))
for i,x in enumerate((-3.6,3.6)):B=MB();[B.box((sx*.72,-.06*abs(sx),0),(1.45,.05,1.75),'f6f2e6',r=(.25,0,sx*.22),b=.01) for sx in(-1,1)];[B.box((sx*.72,-.12+.02*j,.55-.24*j),(1.05,.04,.09 if j else .20),'5a5a66' if j else '2a2a34',r=(.25,0,sx*.22)) for sx in(-1,1) for j in range(5)];pr("gaz","газета %d"%(i+1),B,(x,-6.3,3.95))
cr("dcr",40,(-26,26,-6,9),lambda x,y:(x*.2,-40),lambda x,y:abs(x)<15.5 and y<3.2,5,2.5,.6)
# магнитофон на тумбе
B=MB();B.box((BX,-3.6,.95),(2.9,2.0,1.9),'a8683c',b=.08);B.box((BX,-4.62,.95),(2.4,.08,1.4),'c08450',b=.04);put("sof",obj(B,"Тумба"));e=pr("sof","магнитофон",boombox('e8463c',3.6,2.1),(BX,-3.7,1.9));EK["магнитофон"].add("dcr");put("dcr",list(e.children));SMK=puffs("smk",12,'5a5560',1.0)
B=MB();B.cone((0,0,-.30),(0,0,0),1.75,1.55,'2c1c1c',k=13);B.cone((0,0,0),(0,0,.10),1.55,1.35,'46302c',k=13);[B.ball((1.62*cos(a),1.62*sin(a),-.12),(.26,.26,.16),'ff8a1e',sub=1,m=1) for a in np.linspace(0,6.1,15)];pr("isl","островок",B,(-14,-9.5,.34))
# ================================================================ остановка
B=MB();X=-61.6;[B.cone((X+sx*6.4,sy+5.2,0),(X+sx*6.4,sy+5.2,8.2),.18,.18,'3a4a68',k=8) for sx in(-1,1) for sy in(0,2.0)];B.box((X,5.2,8.5),(14.4,5.2,.4),'3f8fd8',b=.12);B.box((X,7.2,4.6),(12.6,.12,5.4),'bfe3f2');B.box((X,2.5,9.2),(6.8,.3,1.3),'fffaf0',b=.08);B.cone((X+8.4,2.4,0),(X+8.4,2.4,8.6),.14,.14,'8d95a3',k=8);B.box((X+8.4,2.25,7.6),(2.0,.16,2.0),'ffcf2e',b=.08);put("stop",obj(B,"Остановка"),text("ОСТАНОВКА",(X,2.32,9.2),.86,'2f5fa8',ex=.02),text("А",(X+8.4,2.14,7.6),1.5,'2a2f45',ex=.02));put("stop",inst(me("Диван остановки",sofa,'e8463c',12.4),(X,3.8,0),0,n="Диван"))
# ================================================================ класс
rm("cls",300,0,wl='f2d9a0',st='f7e3b4',W_=31,h=16,back=9.,win=-11.2,sky_='ffc890',skirt='c98a5a',curt='4fb56a',e=1.0);B=MB();B.box((300+1.6,8.6,8.6),(13.6,.3,6.6),'8a5630',b=.06);B.box((300+1.6,8.42,8.6),(12.8,.12,5.8),'2f6a4a');B.box((300+1.6,8.1,5.2),(12.8,.7,.2),'a8683c');put("cls",obj(B,"Доска"),text("НОГИ НА ДИВАН!",(300+1.6,8.30,9.6),1.05,'f4f4ea',ex=.01),text("2 + 2 = ЛАВА",(300+1.6,8.30,7.4),.95,'ffe27a',ex=.01))
put("cls",inst(sm_(2),(300-2.6,4.8,0),0,n="Диван"),*[inst(me("Пуф%d"%j,sofa,COL[j],w,back=False),(300+x,-1.8,z),pi,n="Диван") for x,z,j,w in((-5.0,0,0,3.6),(-1.0,.35,3,3.6),(4.6,.2,4,3.6))]);B=MB();B.box((311,6.5,2.4),(3.6,2.2,4.8),'a8683c',b=.08);B.ball((311,6.4,5.9),(1.05,1.05,1.05),'3f8fd8',sub=3);B.ball((311.2,5.6,6.1),(.5,.3,.6),'4fb56a',sub=2);put("cls",obj(B,"Глобус"));lp("cls","lv","POINT","Отсвет лавы в классе",(300,-3,1.),700,(1,.45,.14),size=2.)
# ================================================================ бассейн
X=400;B=MB();tiles(B,X-18,X+18,8.0,14.0,2.0,('bfe8f8','ffffff'),.7,3);[B.box((X-17+i*2,7.6,.55),(1.94,.8,1.1),['3f8fd8','ffffff'][i%2],b=.05) for i in range(18)];[B.box((X-17+i*2,-9.6,.45),(1.94,.8,.9),['3f8fd8','ffffff'][i%2],b=.05) for i in range(18)];B.box((X,14.6,7.5),(44,.6,16),'a8dcf0')
for i in range(20):
    for j in range(7):B.box((X-19+i*2,14.25,1.8+j*2),(1.9,.08,1.9),['b8e4f6','c8ecfa'][(i+j)%2],b=.03)
for sx in(-1,1):[B.cone((X+sx*9.5+d,7.4,.9),(X+sx*9.5+d,7.4,3.0),.12,.12,'c8d0dc',k=8) for d in(-.9,.9)];[B.cone((X+sx*9.5+d,7.4,3.0),(X+sx*9.5+d,6.3,3.2),.12,.12,'c8d0dc',k=8) for d in(-.9,.9)]
B.cone((X+13.2,7.8,.9),(X+13.2,7.8,6.2),.3,.3,'8d95a3',k=10);B.box((X+13.2,5.0,6.3),(1.9,7.2,.28),'e8463c',b=.06);[B.ball((X-14+i*1.15,-4.6,.45),(.34,.34,.34),['e8463c','ffffff'][i%2],sub=2) for i in range(25)];put("pool",obj(disc('9ab8c0',300,-.3,X),"Пол бассейна"),obj(B,"Бассейн"),text("БАССЕЙН",(X,14.1,12.6),2.3,'2f5fa8',ex=.05),text("ЛАВА 1200°",(X,14.1,10.4),1.05,'e8463c',ex=.03))
for i,(x,y,c) in enumerate(((-3.6,-1.6,'ff8a3a'),(4.4,-1.0,'3f8fd8'))):
    B=sofa(c);[B.cone((3.9*cos(a),2.0*sin(a),.12),(3.9*cos(a+.27),2.0*sin(a+.27),.12),.42,.42,['ffffff','ff5a7a'][k%2],k=9,sm=True) for k,a in enumerate(np.arange(0,2*pi,.262))];pr("pool","диван в бассейне %d"%(i+1),B,(X+x,y,.12),(6,-6)[i])
for x,y,c in((-10.4,3.4,'4fb56a'),(9.8,3.8,'8a5ac8')):put("pool",inst(me("Диван б"+c,sofa,c),(X+x,y,.1),.1,n="Диван"),inst(U[int(abs(x))%8],(X+x,y-.4,1.75),0,1.,"Толпа","Житель в бассейне"))
B=MB();z=M.rest(G.DIM["human"])["head"][2]
def cap(w,c,k):B=MB();B.ball((0,.02,z+.78),(.74,.71,.55),c,sub=3);[B.ball((sx*.34,-.70,z+.78),(.24,.10,.18),'2a2f45',sub=2) for sx in(-1,1)];B.box((0,-.66,z+.78),(.3,.08,.08),'2a2f45');on_(k,w,obj(B,"Шапочка "+w,"Реквизит"))
# ================================================================ шкаф дяди Гены
put("gen",inst(me("Шкаф",wardrobe,'a8683c','c08450',6.4,8.5),(WX,2.4,0),0,n="Шкаф"));B=MB();B.box((WX,2.3,WT+.03),(5.6,2.9,.10),'c8434c',b=.03);[B.box((WX,2.3-1.0+i*.66,WT+.09),(5.2,.14,.03),'f2dca0') for i in range(4)];B.cone((WX-2.6,2.9,WT),(WX-2.6,2.9,WT+3.6),.07,.07,'d8a85a',k=7);B.cone((WX-2.6,2.9,WT+3.3),(WX-2.6,2.9,WT+4.4),.95,.55,'ffcf7a',k=16,m=1);B.box((WX+2.35,2.9,WT+.75),(1.4,1.2,1.4),'5a3a2a',b=.08);B.box((WX+2.35,2.28,WT+.80),(1.05,.06,.95),'8fd0ea',b=.05,m=1);[B.cone((WX+2.35,2.9,WT+1.45),(WX+2.35+sx*.8,2.9,WT+2.8),.03,.03,'c8d0dc',k=5) for sx in(-1,1)]
B.cone((WX+1.35,1.2,WT+.05),(WX+1.35,1.2,WT+.5),.22,.30,'b8603a',k=12);[B.cone((WX+1.35,1.2,WT+.5),(WX+1.35+.45*cos(a),1.2+.3*sin(a),WT+1.3),.09,.01,'4f9a3a',k=5) for a in(0,1.3,2.6,3.9,5.2)];B.box((WX,1.0,4.9),(2.4,.12,1.0),'fffaf0',b=.04);put("gen",obj(B,"Быт на шкафу"),text("КВ. 1",(WX,.90,4.9),.62,'8a4a2a',ex=.01));lp("gen","l","POINT","Торшер на шкафу",(WX-2.0,.6,WT+3.4),300,(1,.78,.45),size=.6);garland("gen",(WX-3.4,2.0,WT+4.2),(WX+3.4,2.0,WT+4.4),.8,15,.55)
def onb(k,w,b,f,n):
    """вещь в руке: f(B,x,z) рисует у кисти покоя"""
    R=M.rest(G.DIM["human"]);x=(-1 if b[-1]=="R" else 1)*1.34;B=MB();f(B,x,R["fa"+b[-1]][2]-G.DIM["human"]["fa"]);return on_(k,w,obj(B,n,"Реквизит"),b)
onb("a_gena","gena","hdR",lambda B,x,z:(B.cone((x,-.55,z-.28),(x,-.55,z+.42),.30,.33,'e8463c',k=16),B.cone((x,-.55,z+.36),(x,-.55,z+.38),.28,.28,'7a4a2a',k=16),B.box((x-.36,-.55,z+.06),(.14,.12,.42),'e8463c',b=.04)),"Кружка Гены")
onb("a_courier","courier","hdR",lambda B,x,z:(B.box((x,-.35,z-.30),(1.5,.10,1.0),'fffaf0',b=.02),B.add([(x-.72,-.42,z+.16),(x+.72,-.42,z+.16),(x,-.42,z-.34)],[(0,1,2),(2,1,0)],'e4dcc8'),B.ball((x,-.44,z-.30),(.13,.05,.13),'e8263a',sub=2)),"Письмо")
onb("a_courier","courier","hdL",lambda B,x,z:[B.box((x+.08*i,-.35-.05*i,z-.25+.10*i),(1.35,.08,.9),c,r=(0,.25*i-.2,0),b=.02) for i,c in enumerate(('cfe4ff','fffaf0','ffe0c8'))],"Письма")
for b in("R","L"):onb("knit","gran","hd"+b,lambda B,x,z,s=(1 if b=="R" else -1):(B.cone((x-s*.2,-.35,z-.05),(x+s*1.25,-.55,z+.55),.055,.02,'d8dde6',k=6),B.ball((x-s*.25,-.33,z-.08),(.10,.10,.10),'e8463c',sub=2)),"Спица "+b)
onb("knit","gran","hdL",lambda B,x,z:[B.box((x-.55,-.55,z-.10-.36*i),(1.25,.10,.36),['e8463c','fff6e6','3f8fd8','ffcf45'][i%4],b=.02) for i in range(9)],"Вязанье")
R=M.rest(G.DIM["human"]);B=MB()                      # светящаяся ладошка на пятке
B.ball((.5,.55,.62),(.30,.07,.27),'ff7a12',sub=2,m=1);[B.ball((.5+d,.56,1.08-abs(d)*.6),(.10,.06,.24),'ffa42a',sub=2,m=1) for d in(-.27,0,.27)];[B.ball((.5+sx*.52,.22,.62),(.07,.30,.24),'ff7a12',sub=2,m=1) for sx in(-1,1)];on_("heel","hero",obj(B,"След лавёнка","Реквизит"),"ftL");lp("heel","h","POINT","Свет от пятки",(2.2,-7.6,1.4),200,(1,.5,.15),size=.5);lp("heel","k","POINT","Лицо ночью",(-4,-17,8),1500,(.62,.72,1),size=3.);lp("heel","k","POINT","Тёплый ночью",(6,-15,5),900,(1,.62,.35),size=2.)
cap("gran",'ff8ac0',"pcap");cap("mayor",'3f8fd8',"pcap")
# ================================================================ мелочи
DUCK=MB();DUCK.ball((0,0,.55),(1.05,.78,.62),'ffd23c',sub=3);DUCK.ball((-.72,0,1.35),(.52,.50,.50),'ffd23c',sub=3);DUCK.ball((-1.22,0,1.28),(.30,.24,.12),'ff8a2a',sub=2);[DUCK.ball((-.98,sy*.32,1.50),(.09,.09,.11),'17131c',sub=2) for sy in(-1,1)];DUCK.ball((.95,0,.95),(.30,.28,.22),'ffd23c',sub=2,r=(0,-.6,0));pr("duck","утка",DUCK,(-14,-10.8,.42),0,.8)
B=MB();B.ball((0,0,0),(1.5,1.3,.9),'ffffff',sub=4);o=B.obj("Горб лавы",coll("Реквизит"));paint(o,LVM);pr("hump","горб",[o],(-9.7,-10.6,-.55))
DRP=balls("drp",36,'ffa02a',.20);STM=puffs("stm",8,'e8dcd8',.7,"Пар");B=MB();q2=random.Random(3)
for i in range(46):a=q2.uniform(0,2*pi);r0=q2.uniform(3.0,4.2);r1=r0+q2.uniform(1.5,3.4);w=q2.uniform(.02,.06);B.add([(r0*cos(a)-w*sin(a),0,r0*sin(a)+w*cos(a)),(r0*cos(a)+w*sin(a),0,r0*sin(a)-w*cos(a)),(r1*cos(a),0,r1*sin(a))],[(0,1,2),(2,1,0)],'ffffff',m=1)
pr("strk","полосы",B,(0,-4.5,10.4),shadow=False)
R_=M.rest(G.DIM["lmom"]);B=MB();x=-1.0*(R_["uaR"][0]*-1+.12);z=R_["faR"][2]-G.DIM["lmom"]["fa"];B.cone((x,-.3,z-.4),(x,-.3,z+3.2),.10,.10,'d8dde6',k=8);B.ball((x,-.55,z+3.4),(.62,.62,.40),'d8dde6',sub=3);on_("a_lmom","lmom",obj(B,"Половник","Реквизит"),"hdR")
B=MB();z=R_["hips"][2];B.box((0,-1.22,z+.75),(1.7,.10,1.5),'fffaf0',b=.05);B.ball((0,-1.32,z+.85),(.30,.06,.28),'ff5a7a',sub=2);on_("a_lmom","lmom",obj(B,"Фартук","Реквизит"),"chest")
# ================================================================ планы
def more(q_,x,on,mv):
    f0,n,fr,t=x.f0,x.n,x.fr,x.t;T=q_["t"];nm=q_["name"];c=q_.get("crust");c=0. if c is None else c;cx=float(np.mean(np.asarray(x.l)[:,0]))
    if "lava" in on:
        liqanim(LVM,fr,T,c);key(RIG,"location",0,[f0],[cx]);k=arr(c,n);h=arr((mv.get("лава") or {}).get("z",.35),n);lv=np.clip((h+1.2)/1.4,0,1)*(1-.62*k)
        for o in LGL:crv(o.data,"energy",0,fr,[e for l,e,_ in LMP["lglow"] if l is o][0]*lv)
        flakesanim(SPK,fr,t,T,-2.2,12.,.5);[key(o,"location",2,fr,((j/3*12+(t+T)*2.2*(1+.12*j))%12)-2.) for j,o in enumerate(SPK)]
        if "lglow" in on:q_["lk"]=dict(q_.get("lk") or {},lglow=1.)
    if "st" in on:puffanim(SMV,fr,t+T,(0,122,46),per=5.,vz=9.,spread=2.4,sc=1.)
    ev=[]
    if q_.get("splash") is not None:ev=[(q_["splash"],(-10.4,-9.0,.4))]
    if q_.get("sizz") is not None:ev=[(q_["sizz"],(.9,-7.2,.4))]
    if q_.get("pop") is not None:ev=[(q_["pop"]+.06,(-7.4,-10.2,.4))]
    if q_.get("tagt") is not None:ev=[(q_["tagt"],(-9.2,-10.6,.4))]
    if q_.get("pops"):ev=[(a+.05,(x_,y_,.4)) for a,(x_,y_) in zip([.10,.38,.62,.86,.50],((.2,-10.5),(-5.4,-7.4),(5.6,-7.2),(-9.6,-12.0),(10.0,-9.6)))]
    if ev:on.add("drp");burst(DRP,fr,t,[a for a,_ in ev],np.array([p for _,p in ev],float),10. if q_.get("splash") else 7.,4.2,20.,1.1,1.3 if q_.get("splash") else .9,7,.2)
    if nm=="В бассейне":on.add("pcap")
    if q_.get("sizz") is not None:on.add("stm");puffanim(STM,fr,t,(.9,-7.2,.6),q_["sizz"],.8,3.2,.5,1.,5,(0,0),q_["sizz"]+.35)
    if q_.get("brk") is not None:puffanim(SMK,fr,t,(BX,-3.9,4.0),q_["brk"],1.0,2.8,.5,1.)
    if "strk" in on:mv["полосы"]=dict(s=.75+.75*((t*3.2)%1.),ry=40*np.floor(t*3.2))
    for k in("isl","duck"):
        if q_.get(k) or (k=="duck" and nm=="Как ванна"):on.add(k)
roll(more);noshadow("Искры","Брызги","Клуб","Пар","Дым","Лава","Горб","Полосы")
save("Town-E20")
