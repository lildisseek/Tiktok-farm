"""«В этом городе» 22 «До трёх»: осенняя улица с объявлением, кастинг, жюри с окном, площадь с великаном, лежачий город, «3» в цепях, столовая на сорок монстров → Town-E22.blend"""
import sys,pickle;sys.path.insert(0,"/home/claude/town")
from sets import *
import cast2 as C2,robot as RBT
GS=3.0
SH=begin(22,dict(yug=K_(X_.RYZ),bor=K_(X_.BOR),rob=RBT.robot,hom=K_(X_.HOM),kos=K_(X_.KOS),bob=K_(X_.BOB),zel=K_(X_.ZEL)),("day","night"));q=random.Random(6);beats(jay="jaywalk",dud="dudu",mid="midas",aeo="aeao",hey="heyhi")
import dimsb
CX,JX,PX,VX=300,380,600,900;D0=G.DIM["human"];R0=M.rest(D0);NZ=R0["head"][2]
tree,pine,GRS,FLW=G.gn;AT=[autumn(tree,"Осеннее дерево %d"%i,c) for i,c in enumerate(((1.30,.45,.06),(1.40,.80,.10),(1.05,.20,.07)))];G.gn=(AT[0],pine,[autumn(g,"Сухая трава %d"%i,(1.05,.72,.18)) for i,g in enumerate(GRS)],FLW);GR_A='c4ac5e'
# ================================================================ улица
street("st",0,L=150,second=False,seed=3,c=dict(grass=GR_A));hrow("st",-60,60,36,1.9,8.6,(),3,0,False);sky_day()
LF=flakes("leaf","conf",42,(-15,15,-15,6,-12,12),3,2,.36,cols=('e8863a','d8502a','f0b840','c8702a'))
B=MB()
for i in range(150):x,y=q.uniform(-26,26),q.uniform(-20,8);B.box((x,y,.06 if y<-3 else .30),(.42,.30,.03),q.choice(['e8863a','d8502a','f0b840','c8702a']),r=(q.uniform(-.2,.2),q.uniform(-.2,.2),q.uniform(0,3)))
put("st",obj(B,"Листья на земле"))
B=MB();[B.cone((sx*9.4,2.2,0),(sx*9.4,2.2,19.4),.24,.20,'8a5a34',k=9) for sx in(-1,1)];B.box((0,2.1,17.0),(18.4,.24,4.4),'fff6e0',b=.10);[B.box((0,1.96,17+sz*2.05),(18.2,.10,.26),'e8463c') for sz in(-1,1)];put("bye",obj(B,"Транспарант"),text("СПАСИБО",(0,1.9,18.05),1.45,'c8303a',ex=.04),text("ЗА 40 ЛЕТ УЖАСА",(0,1.9,16.1),1.45,'2a2f45',ex=.04));cr("bye",30,(-13,13,-.2,9),lambda x,y:(x*.2,-20),lambda x,y:abs(x)<4.6 and y<4 or abs(y-2.1)<.9,4,2.4,.55)
# чемодан, удочка, панама у Борьки
DB=G.DIM["bor"];RB=M.rest(DB)
def onh(k,w,b,f,n):
    """вещь в руке любого актёра: f(B,x,z) — у кисти покоя"""
    D=G.DIM.get(w,D0);R=M.rest(D);x=(-1 if b[-1]=="R" else 1)*(D["shx"]+.22);B=MB();f(B,x,R["fa"+b[-1]][2]-D["fa"]);return on_(k,w,obj(B,n,"Реквизит"),b)
onh("case","bor","hdL",lambda B,x,z:(B.box((x,0,z-1.55),(.95,2.5,1.75),'a8683c',b=.16),[B.box((x,sy*.75,z-1.55),(1.0,.22,1.80),'6a3f22',b=.04) for sy in(-1,1)],[B.cone((x,a,z-.62),(x,b,z-.62+c),.08,.08,'6a3f22',k=7) for a,b,c in((-.4,-.3,.35),(.4,.3,.35))],B.cone((x,-.3,z-.27),(x,.3,z-.27),.08,.08,'6a3f22',k=7),B.box((x-.50,-.3,z-1.4),(.04,.9,.6),'fff2c8',b=.02)),"Чемодан")
B=MB();B.cone((-1.2,1.1,DB["hipz"]-.4),(1.9,1.35,DB["hipz"]+6.0),.10,.03,'c89a5a',k=8);B.cone((-.95,1.0,DB["hipz"]+.0),(-.75,1.0,DB["hipz"]+.0),.36,.36,'3a4a68',k=14);on_("bagg","bor",obj(B,"Удочка","Реквизит"),"chest")
t_,rx_,ry_=headfit("bor");nb=DB["hipz"]+DB["neck"];B=MB();B.cone((0,0,nb+t_-.36),(0,-.05,nb+t_-.26),rx_*1.75,rx_*1.62,'f0e2b8',k=30);B.cone((0,0,nb+t_-.30),(0,0,nb+t_+.42),rx_*1.02,rx_*.80,'f0e2b8',k=26);B.cone((0,0,nb+t_-.22),(0,0,nb+t_-.0),rx_*1.05,rx_*.98,'3f8fd8',k=26);on_("bagg","bor",obj(B,"Панама","Реквизит"),"head")
# объявление на столбе
B=MB();B.cone((2.9,-5.3,0),(2.9,-5.3,12.5),.42,.34,'8a5a34',k=10);B.cone((2.9,-5.3,0),(2.9,-5.3,.4),.8,.7,'8d8478',k=12);[B.box((2.9,-5.3,11.2+i*.8),(3.4,.2,.2),'6a4326') for i in range(2)];[B.cone((2.9+sx*1.3,-5.3,11.3+i*.8),(2.9+sx*1.3,-5.3,11.75+i*.8),.14,.12,'e8f0f8',k=8) for sx in(-1,1) for i in range(2)];put("ad",obj(B,"Столб"))
B=MB();B.box((0,0,0),(5.0,.12,6.9),'eee0bc',b=.03);[B.box((sx*2.2,-.10,3.1),(.9,.05,.34),'cfe0f0',r=(0,sx*.7,0)) for sx in(-1,1)];[B.box((-2.0+i*.8,-.02,-3.75),(.70,.05,1.05),'fff2d0',r=(.05*(i%3),0,.0)) for i in range(6)];[B.box((-2.0+i*.8,-.07,-3.75),(.08,.03,.7),'8a94a8') for i in range(6)];pr("ad","афиша",[B.obj("Лист объявления",coll("Реквизит"))],(2.9,-6.0,5.3))
pr("adt","строка 1",[text("ТРЕБУЕТСЯ",(0,0,.62),.74,'2a2f45',"Реквизит",ex=.02),text("МОНСТР",(0,0,-.40),1.12,'c8202a',"Реквизит",ex=.03)],(2.9,-6.12,7.5))
B=MB();B.ball((0,0,0),(.86,.10,.80),'7450bc',sub=3);[B.cone((sx*.45,0,.55),(sx*.85,0,1.15),.20,.02,'fff2c8',k=7) for sx in(-1,1)];[B.ball((sx*.30,-.10,.22),(.22,.05,.25),'ffffff',sub=2) for sx in(-1,1)];[B.ball((sx*.28,-.15,.20),(.09,.03,.11),'17131c',sub=2) for sx in(-1,1)];B.box((0,-.11,-.28),(.86,.05,.30),'2a0e18',b=.06);[B.cone((-.32+.16*i,-.15,-.16),(-.32+.16*i,-.15,-.34),.07,.01,'ffffff',k=5) for i in range(5)]
pr("adt","рожица",B,(2.9,-6.16,5.55),0,1.0);pr("adt","строка 2",[text("СТРАШНЫЙ",(0,0,0),.80,'c8202a',"Реквизит",ex=.02)],(2.9,-6.12,3.95));pr("adt","строка 3",[text("ОПЫТ НЕ ВАЖЕН",(0,0,0),.54,'2a2f45',"Реквизит",ex=.02)],(2.9,-6.12,3.05))
onh("ham","mayor","hdR",lambda B,x,z:(B.cone((x,0,z+.2),(x,-1.35,z-.35),.09,.09,'c89a5a',k=8),B.cone((x,-1.25,z-.85),(x,-1.40,z+.15),.24,.24,'5a6474',k=12)),"Молоток")
# ================================================================ кастинг
rm("cas",CX,0,wl='7a3f6a',st='8a4a78',fl=('b98252','ad7848','c18a5a'),W_=34,h=26,back=9.,win=None,skirt='f0d8a0',e=1.05);B=MB()
for i in range(26):x=CX-15+i*1.2;B.cone((x,8.0+.35*(i%2),.3),(x,8.0+.35*(i%2),17.6),.74,.66,['c8262e','a81e28'][i%2],k=12,sm=True)
B.box((CX,7.6,18.2),(32,1.2,1.8),'ffcf45',b=.2);[B.cone((CX-15+i*1.0,7.0,17.4),(CX-15+i*1.0,7.0,16.7),.42,.05,'ffcf45',k=6) for i in range(31)];[B.box((CX,-4.4,.03),(3.6,.42,.04),'fff6e0',r=(0,0,a)) for a in(pi/4,-pi/4)];B.box((CX,7.0,13.2),(17.6,.4,4.2),'2a2f45',b=.15);B.box((CX,6.75,13.2),(16.8,.12,3.5),'fff6e0',b=.06);[B.ball((CX-8.6+i*1.43,6.7,13.2+sz*2.1),(.22,.16,.22),'ffe08a',sub=2,m=1) for i in range(13) for sz in(-1,1)]
put("cas",obj(B,"Сцена кастинга"),text("КАСТИНГ",(CX,6.6,13.9),1.7,'c8202a',ex=.05),text("ГОРОДСКОЙ МОНСТР",(CX,6.6,12.35),.92,'2a2f45',ex=.04));spot("cas","Софит кастинга",(CX,-16,24),(CX,-3,2),24000,(1,.94,.80),.50,1.2,.5)
B=MB();[B.cone((sx*.45,.0,NZ+1.30),(sx*1.05,-.10,NZ+2.35),.30,.03,'fff2dc',k=10) for sx in(-1,1)];[B.cone((sx*(.45+.2*i),-.03*i,NZ+1.30+.35*i),(sx*(.50+.2*i),-.03*i,NZ+1.40+.35*i),.29-.09*i,.27-.09*i,'e8463c',k=10) for sx in(-1,1) for i in range(3)];ring3(B,.76,.74,NZ+1.26,.05,'2a2f45',20);on_("horn","gena",obj(B,"Картонные рога","Реквизит"),"head")
B=MB();B.cone((CX,-5.2,0),(CX,-5.2,2.1),1.9,1.7,'c8303a',k=30);B.cone((CX,-5.2,2.1),(CX,-5.2,2.55),2.1,2.1,'ffcf45',k=30);X_.star5(B,(CX,-7.1,1.15),.62,'ffcf45',None,.06);put("stool",obj(B,"Тумба"))
B=MB();B.box((0,0,0),(2.2,.16,2.9),'3f8fd8',b=.05);B.box((0,-.10,-.2),(1.9,.05,1.0),'fff6e0');pr("book","инструкция",[B.obj("Инструкция",coll("Реквизит")),text("КАК",(0,-.12,.95),.50,'ffffff',"Реквизит",ex=.015),text("ПУГАТЬ",(0,-.14,-.2),.46,'c8202a',"Реквизит",ex=.015)],(CX+2,-4.6,5))
SCB=RBT.screens(G.ACT["rob"][0],G.DIM["rob"],{"bat":[("1%",.50,.0,'ff5a4a')]},put,text,obj,bonechild)
# ================================================================ жюри и окно, в которое заглядывают
wl,st_='8fb0e0','a4c0ea';B=MB();y=8.2;B.box((JX-12.6,y,13),(11.2,.7,26),wl);B.box((JX+12.6,y,13),(11.2,.7,26),wl);B.box((JX,y,3.0),(14.4,.7,6.0),wl);B.box((JX,y,21.0),(14.4,.7,10.0),wl)
for i in range(17):
    x=JX-17.6+i*2.2
    if abs(x-JX)<7.4:[B.box((x,y-.38,zz),(.9,.06,hh),st_) for zz,hh in((3.0,6.0),(21.0,10.0))]
    else:B.box((x,y-.38,13),(.9,.06,26),st_)
[B.box((JX+sx*7.2,y-.2,11.0),(.7,1.0,10.6),'fff6e6',b=.08) for sx in(-1,1)];[B.box((JX,y-.2,z),(15.1,1.0,.7),'fff6e6',b=.08) for z in(5.9,16.1)];B.box((JX,y-.1,11.0),(.34,.5,10),'fff6e6');B.box((JX,y-.1,12.6),(14.2,.5,.34),'fff6e6')
for sx in(-1,1):[B.box((JX+sx*(7.7+.42*i),y-.95-.14*(i%2),11.0),(.52,.40,12.4),'e8604a',b=.12) for i in range(4)]
B.cone((JX-9.8,y-1.0,17.4),(JX+9.8,y-1.0,17.4),.17,.17,'8a5a34',k=8);[B.box((JX-19+i*1.92,-6,-.13),(1.88,30,.26),['b98252','ad7848','c18a5a'][i%3],b=.03) for i in range(21)];put("jur",obj(B,"Зал жюри"));B=MB();B.box((JX,70,20),(260,.3,120),'a4d8f6',m=1);put("jur",obj(B,"Небо за окном"),*[inst(G.hs[0][i%6],(JX-26+i*9.6,38,-3.0),0,1.0,n="Дом") for i in range(6)]);tri("jur",JX,0,1.0);lp("jur","sun","POINT","Свет на улицу",(JX+6,10,20),5200,(1,.95,.85),size=4.)
B=MB();B.box((JX,-.2,3.35),(19.0,3.4,.36),'8a5630',b=.10);B.box((JX,-1.85,1.7),(18.6,.24,3.2),'2f5fa8',b=.06);B.box((JX,-2.0,3.05),(18.8,.16,.40),'ffcf45',b=.04);[B.box((JX+x,-.8,3.56),(1.7,1.2,.05),'fffdf4',r=(0,0,.12)) for x in(-6.2,-1.2,4.2)];put("jur",obj(B,"Стол комиссии"),text("КОМИССИЯ",(JX,-2.05,1.55),1.35,'ffe9b0',ex=.05))
for i,x in enumerate((-3.0,2.6,7.6)):B=MB();B.cone((0,0,0),(0,0,1.15),.28,.36,'d8f0fc',k=14);B.cone((0,0,.70),(0,0,.74),.33,.33,'6fc4f8',k=14);pr("jur","стакан %d"%i,B,(JX+x,-1.0,3.55))
B=MB();B.cone((0,.1,-2.6),(0,.1,0),.09,.09,'8a5a34',k=7);B.box((0,0,.9),(3.5,.14,1.9),'fffaf0',b=.05);pr("cgen","карточка",[B.obj("Карточка Гена",coll("Реквизит")),text("ГЕНА",(0,-.09,.9),1.05,'2a2f45',"Реквизит",ex=.02)],(JX-2,1.0,7))
for i,x in enumerate((-4.1,0.,4.1)):B=MB();B.cone((0,.1,-3.2),(0,.1,0),.09,.09,'8a5a34',k=7);B.box((0,0,1.0),(2.5,.14,2.2),'ffcf45',b=.08);B.box((0,-.05,1.0),(2.1,.12,1.8),'fffaf0',b=.05);pr("ten","десятка %d"%i,[B.obj("Десятка %d"%i,coll("Реквизит")),text("10",(0,-.12,1.0),1.35,'c8202a',"Реквизит",ex=.02)],(JX+x,4.0,8.0))
# ================================================================ площадь
plaza("pl",PX,0,W_=100,H_=66,ring=34,kh=("hd","hn"),grass=GR_A,cols=('d8b88a','cda876','e0c498','c69c6a'),sides=True);tower("pl",PX+31,40,(.9,-.35),"РАТУША");DY=G.DIM["yug"];RY=M.rest(DY);OY=G.ACT["yug"][1]
def ringfit(ob,z,cap=2.4):V_=np.array([v.co[:] for v in ob.data.vertices]);m=(np.abs(V_[:,2]-z)<.10)&(np.abs(V_[:,0])<cap)&(np.abs(V_[:,0])<np.where(np.abs(V_[:,1])<.55,1.75,cap));return float(np.percentile(np.abs(V_[m,0]),95)),float(np.percentile(np.abs(V_[m,1]),95))
zl=DY["hipz"]+1.55;ra,rb=ringfit(OY[0],zl);B=MB();q5=random.Random(4);FC=['ff5a8a','ffcf45','ffffff','ff8a3a','c86ad8']
for i in range(26):
    a=2*pi*i/26;p=((ra+.10)*cos(a),(rb+.12)*sin(a),zl-.42*max(0,-sin(a))**2)
    for j in range(5):b=2*pi*j/5;B.ball((p[0]+.11*cos(b)*abs(sin(a))+.02,p[1]-.02,p[2]+.11*sin(b)),(.10,.10,.10),FC[i%5],sub=1)
    B.ball((p[0],p[1]-.09*(1 if sin(a)<0 else -1),p[2]),(.07,.07,.07),'ffe27a' if i%5!=1 else 'e8463c',sub=1);B.ball((p[0]*1.0,p[1],p[2]-.12),(.10,.08,.08),'4fa85a',sub=1)
on_("lei","yug",obj(B,"Цветочная гирлянда","Реквизит"),"chest")
fo=OY[1];ca=fo.data.color_attributes["Col"];c_=np.zeros(len(ca.data)*4,np.float32);ca.data.foreach_get("color",c_);c_=c_.reshape(-1,4)[:,:3];V_=np.array([v.co[:] for v in fo.data.vertices])
idx=np.array([l.vertex_index for l in fo.data.loops]) if ca.domain=='CORNER' else np.arange(len(V_));m=np.abs(c_-np.array(lin('fffdf0')[:3])).sum(1)<.03;W_=V_[np.unique(idx[m])];W_=W_[np.abs(W_[:,0])<.7];W_=W_[W_[:,2]>np.percentile(W_[:,2],20)];ey=(float(W_[:,0].mean()),float(W_[:,1].min()),float(.5*(W_[:,2].min()+W_[:,2].max())),float(.5*np.ptp(W_[:,2])));print("ГЛАЗ",[round(v,2) for v in ey])
B=MB();r_=ey[3]*1.18;B.cone((0,ey[1]-.02,ey[2]),(0,ey[1]-.16,ey[2]),r_*1.10,r_*1.04,'e8463c',k=36);B.cone((0,ey[1]-.12,ey[2]),(0,ey[1]-.20,ey[2]),r_*.94,r_*.90,'14141c',k=36);B.box((-.18,ey[1]-.22,ey[2]+.22),(.30,.03,.09),'8fa0c8',r=(0,-.6,0));[B.cone((sx*r_*1.0,ey[1]-.02,ey[2]+.05),(sx*(ra*.96),.1,ey[2]+.15),.07,.07,'e8463c',k=7) for sx in(-1,1)];on_("shad","yug",obj(B,"Очки на один глаз","Реквизит"),"head")
B=MB()
for i in range(9):a=.10*i;B.cone((.35*sin(a*1.1),0,-3.6+i*1.5),(.35*sin((a+.1)*1.1),0,-2.1+i*1.5),.62-.035*i,.56-.035*i,['a8743c','96652f'][i%2],k=10)
for i in range(9):
    a=2*pi*i/9;P=[(.3,0,9.9)]+[(.3+cos(a)*r1,sin(a)*r1,9.9+h1) for r1,h1 in((1.6,1.1),(3.2,.9),(4.6,-.4),(5.4,-2.2))]
    for u,v in zip(P,P[1:]):w1=.75;n_=(-sin(a)*w1,cos(a)*w1);B.add([(u[0]-n_[0],u[1]-n_[1],u[2]-.25),(u[0],u[1],u[2]+.1),(v[0],v[1],v[2]+.1),(v[0]-n_[0],v[1]-n_[1],v[2]-.25)],[(0,1,2,3),(3,2,1,0)],'4f9f3a');B.add([(u[0]+n_[0],u[1]+n_[1],u[2]-.25),(u[0],u[1],u[2]+.1),(v[0],v[1],v[2]+.1),(v[0]+n_[0],v[1]+n_[1],v[2]-.25)],[(0,1,2,3),(3,2,1,0)],'62b548')
[B.ball((.3+.5*cos(a),.5*sin(a),9.4),(.42,.42,.46),'7a4a26',sub=2) for a in(0,2.1,4.2)];pr("palm","пальма",B,(PX+10,8,12),0,1.25)
B=MB();x,y=PX-5.2,11.0;B.box((x,y,13.4),(4.4,.5,27),'fff6e0',b=.10);[B.box((x-1.9+(.5 if j%6 else .9)/2,y-.3,.8+j*1.0),(.5 if j%6 else .9,.10,.12 if j%6 else .22),'2a2f45') for j in range(26)];[B.box((x,y-.28,6.1*i+.3),(4.3,.08,.18),'c8202a') for i in range(1,5)];put("rule",obj(B,"Ростомер"),*[text(str(i),(x+.4,y-.36,6.1*i-2.6),2.6,'c8202a',ex=.04) for i in range(1,5)],*[text("ЭТАЖ",(x+.4,y-.36,6.1*i-4.4),.80,'2a2f45',ex=.03) for i in range(1,5)])
B=MB();x,y=PX-7.4,3.0
for sy in(-1,1):
    for sx in(-1,1):B.cone((x+sx*2.0,y+sy*3.6,0),(x+sx*1.3,y+sy*.5,12.2),.20,.18,'e8a03a',k=8)
    [B.box((x,y+sy*(3.6-3.1*i/9),12.2*i/9),(3.9-1.3*i/9,.30,.24),'f0b85a',b=.04) for i in range(1,9)]
B.box((x,y,12.3),(3.6,2.6,.26),'c8703a',b=.06);put("lad",obj(B,"Стремянка"))
B=MB();B.box((0,0,0),(3.9,.10,5.4),'fffdf4',b=.03);[B.box((-.2,-.07,1.0-i*.62),(2.9-.5*(i%3),.04,.13),'8a94a8') for i in range(6)];B.box((1.2,-.07,1.75),(1.0,.04,1.1),'cfe0f0');pr("form","анкета",[B.obj("Анкета",coll("Реквизит")),text("АНКЕТА",(-.35,-.07,2.0),.66,'2a2f45',"Реквизит",ex=.02)],(PX,8,16));CRM=balls("crm",22,'fffdf4',.26,0,"Крошка")
# лежачий город: дома на пустышках, падают на спину
HP_=[(-24,3),(-13.4,1.5),(13.8,1.0),(24.5,3),(-26,22),(-14,24),(-1.5,25),(11.5,24),(24,22)];hv=G.hs[0]
for i,(x,y) in enumerate(HP_):pr("lay","лёг %d"%i,inst(hv[(i*5+2)%6],(0,0,0),0,1.12,"Реквизит","Дом лёг"),(PX+x,y,0)) if 0 else pr("lay","лёг %d"%i,[inst(hv[(i*5+2)%6],(0,0,0),0,1.12,"Реквизит","Дом лёг")],(PX+x,y,0))
hrow("lay",PX-70,PX+70,58,1.9,8.6,(),5,0,False)
for i in range(3):pr("hugh" if i else "pick","домик %d"%i,[inst(hv[i*2+1],(0,0,0),0,.62,"Реквизит","Домик в руках")],(PX,0,10))
DST=puffs("dst",22,'d8c0a0',2.2,"Пыль");WLF=flakes("wlf","conf",30,(-6,6,-3,3,-4,4),2,7,.42,cols=('e8863a','d8502a','f0b840'))
# ---------------------------------------------------------------- шапки
def cap_(k,n,who,c,c2='fff6e6',**kw):B=MB();khat(B,headfit(who),c,c2,0.,**kw);return pr(k,n,B,(0,0,-40))
cap_("don_yug","шапка yug","yug",'e8463c');hat_on("hy","yug",'e8463c');hat_on("hh","heron",'3f8fd8');hat_on("hk","kos",'4fb56a',big=.92,lift=.32);hat_on("hb","bob",'ffcf45','ffffff');hat_on("hz","zel",'ff7ab0');hat_on("hg","gena",'8a5ac8')
for w,c in(("mama",'4fb56a'),("heron",'3f8fd8'),("mayor",'e8a03a'),("gena",'8a5ac8')):cap_("don_"+w,"шапка "+w,w,c)
B=MB();khat(B,(.95,.72,.72),'e8463c','fff6e6',0.);pr("mhat","шапка мамы",B,(PX,-8,3),0,1.)
onh("fin1","mama","hdL",lambda B,x,z:B.box((x+.12,-.12,z-.42),(.24,.24,.70),'e8a87c',b=.08),"Палец мамы");onh("fing","gran","hdL",lambda B,x,z:B.box((x+.12,-.12,z-.42),(.24,.24,.70),'eab690',b=.08),"Палец бабушки")
B=MB();x,y=PX+5.4,-5.6;B.cone((x,y,0),(x,y,.7),.60,.46,'3a4a68',k=10);B.cone((x,y,.5),(x,y,10.2),.24,.18,'3a4a68',k=9);B.box((x,y,10.8),(1.0,1.0,1.3),'fff0c0',b=.12);B.cone((x,y,11.4),(x,y,12.1),.9,.06,'3a4a68',k=4);put("post",obj(B,"Фонарь"))
B=MB();X_.star5(B,(.40,-.66,NZ-.85),.42,'ffcf45',None,.07);on_("badge","mama",obj(B,"Значок","Реквизит"),"chest");on_("badge","mama",text("1",(.40,-.76,NZ-.88),.36,'a8202a',"Реквизит",ex=.02),"chest")
# ================================================================ «три» в цепях
put("void",obj(disc('241f38',900,-.2,VX),"Пол темноты"));B=MB();B.box((VX+10,26,20),(260,.4,90),'171428');put("void",obj(B,"Темнота"));B=MB()
for i,x in enumerate((-9.5,0,10.5)):B.cone((VX+x,4,-.1),(VX+x,4,1.0),4.4,4.0,'4a4468',k=36);B.cone((VX+x,4,1.0),(VX+x,4,1.35),4.1,4.1,'5c5682',k=36)
put("num",obj(B,"Постаменты"));put("num",text("1",(VX-9.5,3.4,5.6),15.5,'ffe08a',ex=.9,emit=.15),text("2",(VX,3.4,5.6),15.5,'ffb04a',ex=.9,emit=.15),text("3",(VX+10.5,3.4,5.6),15.5,'ff2a34',ex=.9,emit=.55));B=MB()
def chain(a,b,n,sag):
    P=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n,a[2]+(b[2]-a[2])*i/n-sag*4*(i/n)*(1-i/n)) for i in range(n+1)]
    for i in range(n):
        p,r=Vector(P[i]),Vector(P[i+1]);d=(r-p);c=(p+r)/2;L=d.length*.72;q_=d.to_track_quat('X','Z')
        for j in range(12):u,v=[c+q_@(Vector((L*cos(t)*.95,(L*.52*sin(t) if i%2 else 0),(0 if i%2 else L*.52*sin(t))))) for t in(2*pi*j/12,2*pi*(j+1)/12)];B.cone(tuple(u),tuple(v),.17,.17,'aab4c4',k=6,sm=True)
for a,b,s_ in(((5.0,2.2,11.4),(16.2,2.2,2.2),.5),((5.0,2.2,2.2),(16.2,2.2,11.0),.5)):chain((VX+a[0],a[1],a[2]),(VX+b[0],b[1],b[2]),13,s_)
B.box((VX+13.6,1.6,2.9),(1.7,.7,1.5),'ffcf45',b=.2);B.cone((VX+13.6,1.2,3.05),(VX+13.6,1.1,3.05),.24,.24,'2a1a08',k=16);B.box((VX+13.6,1.1,2.7),(.20,.08,.5),'2a1a08');[B.cone((VX+13.6+.55*cos(a),1.6,3.6+.70*sin(a)),(VX+13.6+.55*cos(a+.35),1.6,3.6+.70*sin(a+.35)),.13,.13,'c8d0dc',k=8,sm=True) for a in np.arange(0,pi,.35)]
for sz,z0 in((.10,3.0),(-.08,1.4)):
    for i in range(17):B.box((VX+3.6+i*.86,-1.0,z0+sz*i),(.88,.08,.72),['ffcf2e','1c1c24'][i%2],r=(0,-sz*1.1,0))
[B.cone((VX+x,-1.0,0),(VX+x,-1.0,5.4),.14,.14,'8d95a3',k=8) for x in(3.4,17.6)];put("num",obj(B,"Цепи"));lp("num","key","POINT","На цифры",(VX-6,-14,14),8200,(1,.84,.62),size=5.);lp("num","red","POINT","Красный на тройку",(VX+12,-6,3.5),4200,(1,.18,.14),size=2.);lp("num","cold","POINT","Холодный в темноте",(VX+2,-17,9),4600,(.56,.66,1),size=5.);FOG=None
rm("rec",VX+48,0,wl='3f6a5a',st='4a7a68',fl=('9a6a44','8e603c','a4744c'),W_=26,h=22,back=7.,win=None,skirt='f0e2c8',e=.95);B=MB();B.box((VX+50.4,6.6,8.6),(9.4,.5,9.6),'c98a1e',b=.2);B.box((VX+50.4,6.3,8.6),(8.5,.16,8.7),'fff6e0',b=.06);X_.star5(B,(VX+50.4,6.0,15.0),1.3,'ffcf45',None,.2);put("rec",obj(B,"Доска рекордов"),text("РЕКОРД",(VX+50.4,6.1,11.4),1.55,'2a2f45',ex=.04),text("2,5",(VX+50.4,6.1,8.3),3.2,'c8202a',ex=.05),text("ДЯДЯ ГЕНА",(VX+50.4,6.1,5.5),1.02,'2a2f45',ex=.04))
# ================================================================ столовая: длинный стол, монстры в шапках
DM=dimsb.D;HC=[('e8463c','fff6e6'),('3f8fd8','ffffff'),('ffcf45','ffffff'),('4fb56a','fff6e6'),('ff7ab0','ffffff'),('8a5ac8','fff6e6'),('ff8a3a','ffffff'),('30b0a8','fff6e6')];FG=[]
for i,(n,S) in enumerate((("ryz",X_.RYZ),("kos",X_.KOS),("zel",X_.ZEL),("bob",X_.BOB),("bor",X_.BOR),("krot",X_.KROT),("wolf",X_.WOLF),("hom",X_.HOM))):FG+=frozen(n,S,DM[n],[dict(smile=1.1,up=.5),dict(smile=.8,squint=.4)],[HC[i],HC[(i+3)%8]])
q6=random.Random(9);B=MB();x0,x1=PX-42,PX+26;B.box(((x0+x1)/2,-1.0,4.45),(x1-x0,4.0,.36),'8a5630',b=.08)
for i in range(int((x1-x0)/1.7)):
    for j in range(2):B.box((x0+.85+i*1.7,-2.0+j*2.0,4.66),(1.68,1.98,.05),['e8463c','fff6e6'][(i+j)%2])
    B.box((x0+.85+i*1.7,-3.06,3.7),(1.68,.08,1.7),['fff6e6','e8463c'][i%2])
[B.box((x0+2+i*8,-1,2.1),(.6,3.2,4.2),'6a4326',b=.06) for i in range(9)];TB=obj(B,"Длинный стол");put("can",TB);put("can1",TB)
bw=MB();bw.cone((0,0,0),(0,0,.62),.62,1.05,'fbf7ee',k=22,sm=True);bw.cone((0,0,.52),(0,0,.56),.96,.96,'e8803a',k=22);[bw.ball((x,y,.60),(.16,.16,.10),c,sub=1) for x,y,c in((-.3,.2,'4fa85a'),(.3,-.2,'ffcf45'),(.1,.4,'e8463c'))];BM=mesh(bw,"Тарелка супа");k=0
for i in range(13):
    x=PX-39.5+i*5.2;put("can",inst(BM,(x,-1.6,4.68),0,1.,"Реквизит","Тарелка"));f=FG[(i*5+1)%len(FG)];stand_("can",f,x,3.4+q6.uniform(-.2,.2),0,(x,-30),1.25*(1.4 if i%16==99 else 1.))
for r_,y in enumerate((9.4,15.4)):
    for i in range(13):
        x=PX-37+i*5.4+(1.6 if r_ else 0)
        if r_==1 and abs(x-PX-3)<7.5:continue
        L=stand_("can",FG[(i*3+r_*5+2)%len(FG)],x,y,1.6*r_+1.2,(x*.7+PX*.3,-30),1.28);put("can1",L)
[put("can1",inst(BM,(PX+x,-1.6,4.68),0,1.15,"Реквизит","Тарелка")) for x in(-6.4,.2,6.6)];B=MB();[B.box((PX-6,y,z/2),(80,5.2,z),'c89a5a',b=.06) for y,z in((9.4,1.2),(15.4,2.8))];o=obj(B,"Помосты");put("can",o);put("can1",o)
bw=MB();bw.cone((0,0,.62),(0,0,0),1.35,.85,'fbf7ee',k=22,sm=True);bw.cone((0,0,.62),(0,0,.66),1.40,1.40,'e8e0d0',k=22);BW2=mesh(bw,"Пустая тарелка")
for w in("kos","bob","zel"):pr("bwl","пусто "+w,[inst(BW2,(0,0,0),0,.86,"Реквизит","Пустая")],(PX,0,12))
B=MB();B.cone((0,0,-.5),(0,0,2.6),.09,.09,'c8d0dc',k=8);B.ball((0,-.25,2.75),(.52,.52,.40),'c8d0dc',sub=3);B.ball((0,-.27,2.92),(.42,.42,.22),'e8803a',sub=2);pr("ladl","поварёшка",B,(PX,-11,4))
# ================================================================ лавочка бабушки
put("gbn",inst(me("Лавочка",bench,7.,'a8683c'),(0,-.75,.20),0,1.,n="Лавочка"));B=MB();B.box((-2.4,-1.4,1.9),(1.5,1.3,.9),'c8a06a',b=.2);[B.ball((-2.4+x,-1.4+y,2.45),(.38,.38,.38),c,sub=3) for x,y,c in((-.35,0,'e8463c'),(.3,-.2,'3f8fd8'),(.1,.35,'ffcf45'))];put("gbn",obj(B,"Корзинка с клубками"))
for b in("R","L"):s=1 if b=="R" else -1;onh("knit","gran","hd"+b,lambda B,x,z,s=s:(B.cone((x-s*.2,-.35,z-.05),(x+s*1.25,-.55,z+.55),.055,.02,'d8dde6',k=6),B.ball((x-s*.25,-.33,z-.08),(.10,.10,.10),'e8463c',sub=2)),"Спица "+b)
B=MB();khat(B,(.95,.80,.80),'e8463c','fff6e6',0.);pr("knit","вяжет шапку",B,(.1,-3.0,1.75),0,.78)
# ================================================================ планы
def more(q_,x,on,mv):
    f0,n,fr,t=x.f0,x.n,x.fr,x.t;T=q_["t"];nm=q_["name"];S0=q_["set"].split()[0]
    if "leaf" in on:flakesanim(LF,fr,t,T,2.6,20.,1.6)
    if q_.get("nail"):on.add("ham");k=np.zeros(n);[k.__iadd__(np.exp(-np.maximum(0,t-z)*16)*np.sin((t-z)*70)*(t>z)) for z in q_["nail"]];mv["афиша"]=dict(ry=-2+1.6*k)
    if q_.get("adt"):
        P_=[("строка 1",0,1.),("рожица",0,1.),("строка 2",1,1.),("строка 3",2,1.)]
        for nm_,j,s in P_:a=q_["adt"][j]+(.32 if nm_=="рожица" else 0);w=t-a;mv[nm_]=dict(s=np.where(w<0,.0001,np.minimum(1,w/.08)*(1+.30*np.exp(-9*np.maximum(w,0))*np.sin(17*w)))*s)
    if nm=="Робот пугал":H=bpos(x,"rob","hdL",(0,0,-.2));mv["инструкция"]=dict(at=H+np.array([.0,-.75,.9]),ry=6*np.sin(t*6),rx=8+0*t)
    if q_.get("die") is not None:
        on.add("scr:bat");k=np.where(t>q_["die"]-.62,1,.0001)*np.where((t>q_["die"]-.62)&(t<q_["die"])&(np.floor(t*9)%2>0),.0001,1)
        for o in SCB["bat"]:[key(o,"scale",i,fr,k*o.get("s0%d"%i,1.)) for i in range(3)]
    if q_.get("card") is not None:H=bpos(x,"mayor","hdR",(0,0,-.2));mv["карточка"]=dict(at=H+np.array([-.2,-.45,1.9]))
    if q_.get("cards") is not None:
        for i in range(3):a=q_["cards"]+.07*i;u=np.clip((t-a)/.16,0,1);mv["десятка %d"%i]=dict(z=2.0+6.4*(1-(1-u)**3)+.25*np.sin(np.maximum(0,t-a-.16)*20)*np.exp(-np.maximum(0,t-a-.16)*7),ry=7*np.sin(t*9+i))
    if q_.get("shake"):
        for i in range(3):k=np.exp(-3.5*((t-.12*i*.0)%.45));mv["стакан %d"%i]=dict(z=3.55+.16*k*np.abs(np.sin(t*41+i)),ry=7*k*np.sin(t*47+i),rx=5*k*np.cos(t*43+i))
    if "palm" in on:H=bpos(x,"yug","hdL",(0,0,-.3));mv["пальма"]=dict(at=H+np.array([0,.4,0]),ry=26+3*np.sin(t*5),rx=8+0*t)
    if q_.get("eat") is not None:
        on|={"form","crm"};H=bpos(x,"yug","hdR",(0,0,-.35));a=q_["eat"];k=np.clip(1-(t-a+.02)/.10,.0001,1);mv["анкета"]=dict(at=H+np.array([1.1,-.9,1.4]),ry=-10+4*np.sin(t*7),s=k);burst(CRM,fr,t,[a+.02,a+.22,a+.40],bpos(x,"yug","head",(0,-1.5,.2))[int(min(n-1,a*30))],5.5,4.5,22.,1.0,1.2,6)
    if q_.get("stomp") is not None:on.add("dst");puffanim(DST,fr,t,(PX+2.5,5.0,.5),q_["stomp"],.95,3.4,7.,1.25,4,(0,-1),q_["stomp"]+.16)
    if "lay" in on:
        for i,(X_0,Y_0) in enumerate(HP_):
            if q_.get("lie") is not None:a=q_["lie"]+.055*(abs(X_0)/6+ (1 if Y_0>10 else 0)*1.6);u=np.clip((t-a)/.34,0,1);w=np.maximum(0,t-a-.34);A_=88*u**2-7*np.abs(np.sin(w*12))*np.exp(-7*w)
            elif q_.get("up_"):a=q_["don"][0][1]+.12+.05*i;u=np.clip((t-a)/.40,0,1);A_=88*(1-(1-(1-u)**3)*1.0)-6*np.sin(np.maximum(0,t-a-.3)*18)*np.exp(-6*np.maximum(0,t-a-.3))*(t>a+.3)
            else:A_=np.full(n,88.)
            z_=4.6*np.sin(np.radians(np.clip(A_,0,90)))
            if q_.get("bounce"):Pb,ph=G.beat[q_["dance"][0]];z_=z_+1.5*np.abs(np.sin(pi*((t+q_["dance"][1]-ph)/Pb)+.5*(i%2)))
            mv["лёг %d"%i]=dict(rx=-A_,z=z_)
    if q_.get("pick"):on.add("pick");H=bpos(x,"yug","hdR",(0,0,-.35));mv["домик 0"]=dict(at=H+np.array([.6,-1.2,-1.5]),ry=-12+9*np.sin(t*4),rz=20+0*t)
    if q_.get("hugc"):
        for i,b in((1,"hdR"),(2,"hdL")):H=bpos(x,"yug",b,(0,0,-.3));mv["домик %d"%i]=dict(at=H+np.array([(1.9,-1.9)[i-1],-.4,-5.4]),ry=(14,-14)[i-1]+4*np.sin(t*8+i))
    if "mhat" in on:H=bpos(x,"mama","hdL" if nm!="Она искала меня" else "hdL",(0,0,-.35));mv["шапка мамы"]=dict(at=H+np.array([.0,-.15,-1.35]),rx=0*t,ry=8*np.sin(t*7))
    if q_.get("wind") is not None:
        on.add("wlf");a=q_["wind"];S_=np.array([PX+3.6,3.0,11.0]);E_=np.array([PX-6.5,-14.,5.0])
        for j,o in enumerate(WLF):u=np.clip((t-a-.16*j)/.62,0,1.4);P=S_+(E_-S_)*u[:,None];key3(o,"location",fr,P);[key(o,"scale",i,fr,np.where((u>0)&(u<1.4),.3+.9*u,.0001)) for i in range(3)]
    for w,a,h in q_.get("don") or ():on.add("don_"+w);u=np.clip((t-a+.30)/.30,0,1);mv["шапка "+w]=follow(x,w,"head",(0,0,0),h*(1-u**2)+.0);mv["шапка "+w]["s"]=np.where(t<a-.30,.0001,mv["шапка "+w]["s"])
    if q_.get("don2") is not None:
        for i,w in enumerate(("mama","heron","mayor","gena","yug")):a=q_["don2"]+.045*i;h=4.5 if w!="yug" else 14.;on.add("don_"+w);u=np.clip((t-a)/.22,0,1);f=follow(x,w,"head",(0,0,0),h*(1-u**2));f["s"]=np.where(t<a,.0001,f["s"]);mv["шапка "+w]=f
    if q_.get("fin") is not None:on|={"fing"}
    if S0=="void" and "rec" not in on:on.add("num")
    if "knit" in on:mv["вяжет шапку"]=dict(ry=4*np.sin(t*9),z=1.75+.05*np.sin(t*17))
    if q_.get("bowls") is not None:
        for w in("kos","bob","zel"):H=.5*(bpos(x,w,"hdR",(0,0,-.35))+bpos(x,w,"hdL",(0,0,-.35)));mv["пусто "+w]=dict(at=H+np.array([0,-.9,.0]),rx=66+0*t)
    if "ladl" in on:H=bpos(x,"mama","hdR",(0,0,-.3));mv["поварёшка"]=dict(at=H+np.array([0,-.25,0]),ry=-10+8*np.sin(t*7))
for o in SCB["bat"]:
    for i in range(3):o["s0%d"%i]=float(o.scale[i])
for o in bpy.data.objects:
    if o.type=='MESH' and o.data==AT[0]:o.data=q.choice(AT)
roll(more);noshadow("Конфетти","Крошка","Пыль","Туман")
save("Town-E22")
