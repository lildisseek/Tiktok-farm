"""«В этом городе» 24 «Снеговик»: зимняя улица, кровать на двоих, кухня −20, дверь ночью, комната с ёлкой, лужа, банка, холодильник, мамина кухня с чайником, облака → Town-E24.blend"""
import sys;sys.path.insert(0,"/home/claude/town")
from sets import *
import cast2 as C2
SN_=lambda hat,sc:dict(C2.SNOW,extra=C2.snow_(hat,sc))
def ex_kid(B,q):
    """маленький: без ведра, веточки-вихры и розовый шарф"""
    C2.snow_(False,'ff5a8a')(B,q);cz=q["cz"]
    for i,(x,a) in enumerate(((-.18,-.5),(.02,.05),(.22,.5))):B.cone((x,.0,cz+.82),(x+a*.55,.02,cz+1.42),.05,.02,'6a4526',{"head":.6,"head.lag":.4},k=6);B.cone((x+a*.30,.0,cz+1.12),(x+a*.30+.18,.02,cz+1.34),.035,.012,'6a4526',{"head":.4,"head.lag":.6},k=5)
GRY=dict(C2.STEAM,col=dict(dk='4a5468',md='667188',lt='8490a6',hi='a0acc0',hand='667188',claw=None,head='768298',foot='5a667c'),extra=C2.puffs_(150,(.20,.46),5,('66718a','7884a0','5a647c')))
SH=begin(24,dict(sn1=K_(SN_(True,'e8363c')),sn2=K_(SN_(True,'3f8fd8')),sn3=K_(SN_(True,'ffb52e')),snk=K_(dict(C2.SNOW,extra=ex_kid)),par=K_(C2.STEAM),gr1=K_(GRY),gr2=K_(GRY),gr3=K_(GRY)),("day","night"));q=random.Random(6);beats(all="allo",xm="xmas",fik="fikis",lux="lux")
C2.softmat(G.ACT["par"][1][0]);[C2.softmat(G.ACT[w][1][0],e=.10,tint=(.30,.36,.50,1)) for w in("gr1","gr2","gr3")]
GK,HM,BD,MK,FR,SM,DR=300,380,460,540,620,720,820;D0=G.DIM["human"];R0=M.rest(D0);NZ=R0["head"][2]
tree,pine,GRS,FLW=G.gn;snowy=lambda a:np.where((a[:,1]>a[:,0]*1.05)[:,None],np.array([[.72,.82,.95]])*(.55+1.5*a[:,1:2]),a);TS,PS=recolor(tree,"Дерево в снегу",snowy),recolor(pine,"Ель в снегу",lambda a:np.where((a[:,1]>a[:,0]*1.05)[:,None],np.array([[.55,.72,.80]])*(.45+1.7*a[:,1:2]),a))
# ================================================================ зимняя улица
G.gn=(TS,PS,GRS,FLW);street("st",0,L=150,kh=("hd","hn"),second=False,seed=5,c=dict(road='b8c6da',line='dfe8f4',grass='eef4fc',walk=('e6eef8','dce6f2','f0f5fc','d2deec'),curb='c4d0e0'));G.gn=(tree,pine,GRS,FLW)
for k,nt in(("hd",False),("hn",True)):hrow(k,-60,60,36,1.9,8.6,(),3,0,nt)
sky_day();sky_night();B=MB()
for i in range(120):x,y=q.uniform(-40,40),q.choice([q.uniform(-2.4,1.0),q.uniform(-19.5,-16.8),q.uniform(6,8)]);r_=q.uniform(.6,1.9);B.ball((x,y,.02),(r_,r_*.7,r_*q.uniform(.18,.38)),q.choice(['ffffff','f4f8ff','eaf1fb']),sub=2)
for x in np.arange(-56,60,3.7):B.ball((x,9.1,.2),(2.3,.9,q.uniform(.5,1.0)),'ffffff',sub=2)
put("st",obj(B,"Сугробы"));FL=flakes("flk","conf",70,(-16,16,-18,8,-13,13),3,2,.17,cols=('ffffff','f4f8ff'));FL2=flakes("flk2","conf",60,(DR-9,DR+9,-2.5,4,-10,10),3,5,.10,cols=('ffffff','f4f8ff'))
lp("hn","moon","POINT","Луна на снег",(-9,-16,13),3000,(.64,.76,1),size=5.);lp("hn","warm","POINT","Тёплый от окон",(9,-9,7),900,(1,.76,.48),size=2.)
for w,c in(("sister",'ff7ab0'),("timka",'ff8a3a'),("hero",'3f8fd8'),("gena",'8a5ac8'),("mama",'4fb56a')):hat_on("win",w,c) if w in G.ACT else None
# знак «не лепить»
B=MB();B.cone((0,.1,0),(0,.1,4.4),.16,.14,'8a5a34',k=8);B.cone((0,0,6.2),(0,-.16,6.2),2.0,2.0,'e8262e',k=44);B.cone((0,-.12,6.2),(0,-.24,6.2),1.66,1.66,'ffffff',k=44);[B.ball((0,-.30,z),(r_,.05,r_),'cfdcf0',sub=3) for z,r_ in((5.55,.66),(6.42,.46),(7.02,.30))];[B.ball((sx*.10,-.36,7.06),(.05,.03,.05),'22242e',sub=1) for sx in(-1,1)];B.cone((0,-.36,6.98),(.26,-.40,6.94),.06,.01,'ff8a2a',k=6);B.box((0,-.42,6.2),(3.3,.08,.28),'e8262e',r=(0,.78,0));pr("sgn","знак",B,(4.4,-3.6,0),-8)
def onh(k,w,b,f,n):
    D=G.DIM.get(w,D0);R=M.rest(D);x=(-1 if b[-1]=="R" else 1)*(D["shx"]+.22);B=MB();f(B,x,R["fa"+b[-1]][2]-D["fa"]);return on_(k,w,obj(B,n,"Реквизит"),b)
onh("ball","timka","hdR",lambda B,x,z:B.ball((x+.5,-.55,z-.1),(.62,.62,.60),'ffffff',sub=3),"Снежок")
# ================================================================ кровать на двоих
rm("bdr",BD,0,wl='4a6aa8',st='5474b4',W_=26,h=20,back=7.5,win=7.0,winz=11.,sky_='1c2a58',curt='e8a03a',e=.85);X=BD+.2;B=MB();B.box((X,.6,1.1),(11.4,13.4,1.9),'8a5630',b=.15);B.box((X,.6,2.45),(10.8,12.8,1.1),'fbf7ee',b=.35,seg=3);B.box((X,7.0,4.6),(11.8,.6,6.4),'a8683c',b=.25);[B.box((X+sx*2.5,4.6,3.35),(4.4,3.0,1.0),'ffffff',b=.4,seg=3) for sx in(-1,1)];put("bdr",obj(B,"Кровать"));B=MB()
for i in range(6):
    for j in range(5):x,y=X-4.6+i*1.84,-4.9+j*1.55;B.box((x,y,3.95+.26*cos((i-2.5)*1.25)),(1.86,1.57,.34),['e8463c','fff2dc','3f8fd8','ffcf45'][(i+j*3)%4],b=.10)
[B.box((X-4.6+i*1.84,-5.72,3.0),(1.86,.26,2.0),['e8463c','fff2dc','3f8fd8','ffcf45'][(i+1)%4],b=.08) for i in range(6)];put("bdr",obj(B,"Одеяло"))
# ================================================================ кухня дяди Гены: минус двадцать
rm("gk",GK,0,wl='a4c4e4',st='b4d2ee',fl=('c8d8ea','bccee2','d4e2f0'),W_=32,h=22,back=8.6,win=-9.5,winz=10.5,sky_='dcecfa',curt='8fb4dc',skirt='eef5fc',e=1.0);B=MB()
for i in range(44):x=GK-15.4+i*.72;L_=q.uniform(.4,1.4);B.cone((x,8.0,21.0-q.uniform(5.6,5.9)),(x,8.0,15.2-L_),.24,.01,'e8f4ff',k=6)
B.box((GK,8.0,15.6),(31.4,.6,1.0),'ffffff',b=.2);[B.cone((GK-6.4+i*.72,-1.5,3.5),(GK-6.4+i*.72,-1.5,3.5-q.uniform(.4,1.3)),.14,.01,'dff0ff',k=6) for i in range(19)];[B.ball((GK+q.uniform(-15,15),q.uniform(5.5,8.2),.05),(q.uniform(1.,2.4),1.1,q.uniform(.4,1.2)),'ffffff',sub=2) for _ in range(16)];B.box((GK+.2,.4,3.7),(14.4,3.6,.36),'d8e6f4',b=.10);[B.box((GK+.2+sx*6.6,.4,1.8),(.5,2.8,3.6),'b4c8dc',b=.05) for sx in(-1,1)]
for x in(-5.6,.6,6.6):B.box((GK+x,2.6,1.55),(3.2,2.4,.4),'b8926a',b=.08);[B.box((GK+x+a,2.6+b,.7),(.3,.3,1.4),'8a6a4a') for a in(-1.2,1.2) for b in(-.8,.8)]
for x,c in((-4.4,'e8463c'),(.4,'3f8fd8'),(5.0,'ffcf45')):B.cone((GK+x,-.3,3.88),(GK+x,-.3,4.7),.42,.48,c,k=16);B.cone((GK+x,-.3,4.66),(GK+x,-.3,4.72),.40,.40,'dff0ff',k=16);[B.cone((GK+x+.15*i,-.3,4.7),(GK+x+.22*i,-.35,5.1),.09,.02,'e8f6ff',k=5) for i in(-1,0,1)]
B.box((GK+3.7,8.2,9.2),(2.6,.3,7.2),'ffffff',b=.12);B.box((GK+3.4,8.0,9.7),(.34,.1,5.0),'cfd8e4');B.box((GK+3.4,7.94,7.6),(.34,.1,1.4),'3f6fd8',m=1);B.ball((GK+3.4,7.9,6.6),(.44,.2,.44),'3f6fd8',sub=3,m=1);[B.box((GK+4.05,7.98,7.3+i*.45),(.5 if i%2==0 else .3,.06,.07),'2a2f45') for i in range(11)];put("gk",obj(B,"Кухня в инее"),text("−20°",(GK+7.4,7.95,12.2),2.0,'2f5fc8',ex=.04));lp("gk","ice","POINT","Холод",(GK-4,-9,9),2400,(.60,.76,1),size=4.)
B=MB();[B.cone((x,-.80,NZ+.44),(x*1.05,-.86,NZ+.44-L_),.06,.008,'dff2ff',k=5) for x,L_ in((-.42,.42),(-.28,.60),(-.12,.40),(.10,.52),(.26,.38),(.42,.56))];[B.cone((x,-.72,NZ+1.22),(x,-.78,NZ+1.22-L_),.05,.008,'dff2ff',k=5) for x,L_ in((-.5,.24),(-.2,.30),(.15,.22),(.5,.30))];B.ball((0,-.92,NZ+.62),(.19,.16,.17),'7fa8e8',sub=2);on_("ice","gena",obj(B,"Сосульки на усах","Реквизит"),"head");B=MB();B.cone((0,.05,NZ+.10),(0,.05,NZ-3.4),.86,1.75,'c8505a',k=22,sm=True);[ring3(B,.95+.26*i,.95+.26*i,NZ-.5-.95*i,.07,'ffd8a0',22,.05) for i in range(3)];ring3(B,.84,.80,NZ+.06,.18,'fff2dc',20,.05);on_("bln","gena",obj(B,"Одеяло Гены","Реквизит"),"chest")
# ================================================================ дверь ночью
B=MB();y=5.0;B.box((DR,y+.3,8),(26,.6,20),'c86a5a');[B.box((DR-13+i*2.1+(1. if j%2 else 0),y-.03,.6+j*1.15),(1.98,.10,1.05),q.choice(['b85a4c','c4685a','d0766a']),b=.03) for i in range(14) for j in range(15)];B.box((DR+.2,y-.10,3.9),(5.0,.5,8.0),'fff6e6',b=.08);B.box((DR+.2,y-.30,3.7),(4.1,.3,7.2),'2f6a5a',b=.08);[B.box((DR+.2+sx*.95,y-.48,z),(1.4,.10,h_),'3f8270',b=.05) for sx in(-1,1) for z,h_ in((2.0,2.2),(5.2,2.8))];B.ball((DR-1.4,y-.62,3.5),(.17,.17,.17),'ffcf45',sub=2);B.box((DR+.2,y-1.4,.12),(6.4,3.4,.34),'d2deec',b=.06);B.box((DR,-8,-.1),(80,30,.2),'e6eef8');[B.ball((DR+q.uniform(-12,12),q.uniform(1.5,4.4),.1),(q.uniform(1,2),1.,q.uniform(.4,.9)),'ffffff',sub=2) for _ in range(9)]
B.box((DR+4.6,y-.5,7.4),(.5,.9,.3),'2a2f45');B.box((DR+4.6,y-1.1,7.0),(.8,.8,1.1),'ffe7a8',b=.1,m=1);B.cone((DR+4.6,y-1.1,7.5),(DR+4.6,y-1.1,8.0),.7,.05,'2a2f45',k=4);B.box((DR-7.6,y-.15,6.8),(4.8,.4,5.2),'fff6e6',b=.06);B.box((DR-7.6,y-.35,6.8),(4.0,.1,4.4),'ffd98a',m=1);[B.box((DR-7.6,y-.42,6.8),d_,'fff6e6') for d_ in((.2,.1,4.4),(4.0,.1,.2))];ring3(B,.9,.02,0,.0,'000000',3) if 0 else None;put("door",obj(B,"Дверь ночью"));lp("door","l","POINT","Фонарь у двери",(DR+4.2,y-2.6,6.8),900,(1,.78,.46),size=.7);lp("door","moon","POINT","Луна у двери",(DR-6,-10,10),1600,(.60,.74,1),size=4.)
# ================================================================ комната: ёлка, ковёр, дверь на улицу, градусник
rm("hm",HM,0,wl='e8a86a',st='f0b87c',fl=('a8683c','9a5c34','b47446'),W_=30,h=20,back=9.,win=5.4 if 0 else None,skirt='fff2dc',rug=('c8303a','fff2dc','c8303a','ffcf45'),rugp=(.6,-5.6),e=.92);B=MB();x=HM-6.6;y=8.6;B.box((x,y-.10,4.4),(5.4,.5,8.9),'fff6e6',b=.08);B.box((x,y-.36,4.2),(4.4,.08,8.0),'16244e',m=1);[B.ball((x+q.uniform(-2,2),y-.42,q.uniform(.6,8.0)),(.07,.03,.07),'ffffff',sub=1,m=1) for _ in range(40)];B.ball((x+1.1,y-.43,6.6),(.55,.03,.55),'fff2c4',sub=3,m=1);[B.ball((x+q.uniform(-1.9,1.9),y-.5,.25),(.8,.4,.35),'ffffff',sub=2) for _ in range(6)];put("hm",obj(B,"Проём"));B=MB();B.box((2.2,0,3.95),(4.3,.28,7.7),'2f6a5a',b=.08);[B.box((2.2+sx*1.0,-.18,z),(1.5,.10,h_),'3f8270',b=.05) for sx in(-1,1) for z,h_ in((2.1,2.3),(5.6,3.0))];B.ball((3.9,-.3,3.7),(.18,.18,.18),'ffcf45',sub=2);pr("hm","створка",B,(HM-8.8,8.1,.1))
B=MB();x,y=HM+10.2,5.4;B.cone((x,y,0),(x,y,1.4),.5,.42,'6a4526',k=9);[B.cone((x,y,1.0+i*2.5),(x,y,5.0+i*2.35),3.6-.72*i,.05,['2f7a3e','3a8c48','2f7a3e','3a8c48'][i],k=11) for i in range(4)];X_.star5(B,(x,y-.05,12.7),.75,'ffcf45',None,.10,m=1);[B.ball((x+(3.3-.72*(j*.5))*cos(a)*.86,y-(3.3-.72*(j*.5))*abs(sin(a))*.86-.1,1.9+j*1.22),(.30,.30,.30),['e8463c','ffcf45','5fc8f8','ff7ab8'][(i+j)%4],sub=2,m=1 if (i+j)%3==0 else 0) for j in range(8) for i,a in enumerate(np.linspace(.2,2.94,5))];[B.box((x-3.0+i*1.7,y-3.0+.4*(i%2),.7),(1.4,1.3,1.35),c,b=.08) for i,c in enumerate(('3f8fd8','e8463c','ffcf45','4fb56a'))];[B.box((x-3.0+i*1.7,y-3.7+.4*(i%2),.7),(.24,.06,1.4),'ffffff') for i in range(4)];put("hm",obj(B,"Ёлка"));lp("hm","tree","POINT","Огни ёлки",(x-1.6,y-4.6,5.2),620,(1,.72,.42),size=1.2)
B=MB();x=HM+6.0;y=8.55;B.box((x,y,8.0),(2.5,.3,8.2),'ffffff',b=.14);B.box((x-.25,y-.20,8.4),(.40,.10,5.8),'d8dfe8');B.ball((x-.25,y-.24,5.3),(.52,.20,.52),'e8303a',sub=3);[B.box((x+.50,y-.18,6.1+i*.46),(.6 if i%5==0 else .34,.06,.08),'2a2f45') for i in range(12)];put("hm",obj(B,"Градусник"));B=MB();B.box((0,0,.5),(.40,.12,1.0),'e8303a',m=1);pr("hm","столбик",B,(x-.25,y-.26,5.6),0,1.);G.ME_TERM=1
PDL=puddle('7fc4ee',1.,3);pr("pud","лужа",PDL,(HM+1.5,-6.6,.20));B=MB();PD_=[(0,0),(1.0,.35),(1.9,.05),(2.8,.55),(3.6,.25)]
for i in range(4):
    a,b=PD_[i],PD_[i+1]
    for j in range(3):u,v=j/3,(j+1)/3;p=(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u);r_=(a[0]+(b[0]-a[0])*v,a[1]+(b[1]-a[1])*v);B.box(((p[0]+r_[0])/2,(p[1]+r_[1])/2,.10),(.42,.66,.14),['ff5a8a','fff4e0'][(i*3+j)%2],r=(0,0,math.atan2(r_[1]-p[1],r_[0]-p[0])),b=.04)
pr("rest","шарф",B,(HM-2.1,-6.9,.26),8,.95);B=MB();B.cone((0,0,.16),(1.5,.1,.10),.26,.03,'ff8a2a',k=12,sm=True);[B.cone((.25*i,.0,.16),(.25*i+.04,.0,.16),.265-.045*i,.265-.045*i,'e8701a',k=12) for i in range(1,5)];pr("rest","морковка",B,(HM+1.7,-7.2,.24),-24,1.25);[pr("rest","веточка %d"%i,(lambda B:(B.cone((0,0,.06),(1.6,.1,.08),.07,.03,'6a4526',k=6),B.cone((.9,.05,.08),(1.3,.5,.08),.04,.015,'6a4526',k=5),B)[-1])(MB()),(HM+x_,y_,.24),r_) for i,(x_,y_,r_) in enumerate(((-1.6,-5.2,24),(1.5,-5.4,-16)))]
lp("mor","m","POINT","Утро",(HM-10,-12,13),3200,(1,.93,.80),size=5.);DRP=drops("drp",34,'8fd4f8',.11)
# банка
GLS=flatmat("Стекло банки","dff4ff",.04,.05,0,.26)
def jar(k,n,loc,sc=1.):
    e=pr(k,n,[],loc,0,sc);B=MB();P=[(.02,.02),(.92,.05),(1.0,.25),(1.0,2.0),(.78,2.35),(.78,2.62)];[B.cone((0,0,a[1]),(0,0,b[1]),a[0],b[0],'dff4ff',k=28,sm=True) for a,b in zip(P,P[1:])];o=B.obj("Стекло "+n,coll("Реквизит"));paint(o,GLS);o.parent=e;o.visible_shadow=False;put(k,o);B=MB();ring3(B,.80,.80,2.62,.07,'cfeafc',24);B.box((0,-1.02,1.10),(1.15,.05,.80),'fffaf0',b=.04);heartmesh(B,(.0,-1.08,.86),.13,'ff5a8a',(0,0,0),0);o=B.obj("Этикетка "+n,coll("Реквизит"));o.parent=e;put(k,o);t_=text("ДРУГ",(0,-1.07,1.24),.34,'2a5fa8',"Реквизит",ex=.01);t_.parent=e;put(k,t_);return e
jar("jar","банка",(HM-.2,-7.7,.22),.82);B=MB();B.cone((0,0,0),(0,0,1.),.93,.93,'7fc8f4',k=26,sm=True);B.cone((0,0,.995),(0,0,1.0),.92,.92,'c4ecff',k=26);pr("jar","вода",B,(HM-.2,-7.7,.27),0,(.80,.80,.5))
B=MB();B.box((0,0,0),(1.3,.8,.62),'ffcf45',b=.16);[B.ball((q.uniform(-.5,.5),-.40,q.uniform(-.2,.2)),(.07,.03,.07),'d8a020',sub=1) for _ in range(9)];pr("spg","губка",B,(HM-.2,-7.6,2.6));B=MB()
for i in range(16):a=i*.7;x=-1.9+i*.253;[B.ball((x,.26*cos(a+b),.26*sin(a+b)),(.24,.22,.22),c,sub=2) for b,c in((0,'c8303a'),(2.1,'fff2dc'),(4.2,'ffcf45'))]
[B.cone((sx*(2.0+.08*i),.0,.16-.10*i),(sx*(2.5+.1*i),.0,.25-.2*i),.06,.03,'fff2dc',k=5) for sx in(-1,1) for i in range(4)];pr("wrg","коврик жгутом",B,(HM-.2,-7.4,4.4))
# ================================================================ холодильник изнутри
B=MB();[B.box((FR+sx*5.0,-3.4,5),(1.0,7,12),'dff0fa',b=.05) for sx in(-1,1)];B.box((FR,-3.4,10.2),(11,7,.9),'dff0fa');B.box((FR,-3.4,.9),(11,7,1.8),'cfe4f2');[B.box((FR,-3.0,z),(9.2,4.6,.14),'b8dcf0') for z in(2.9,7.4)];[B.cone((FR-4.4+i*.8,-5.3,z),(FR-4.4+i*.8,-.9,z),.05,.05,'9fc4dc',k=5) for i in range(12) for z in(3.0,7.5)]
B.box((FR-2.7,-2.2,4.3),(1.4,1.4,2.6),'ffffff',b=.06);B.add([(FR-3.4,-2.9,5.6),(FR-2.0,-2.9,5.6),(FR-2.0,-2.2,6.4),(FR-3.4,-2.2,6.4)],[(0,1,2,3),(3,2,1,0)],'3f8fd8');B.box((FR-2.7,-2.92,4.2),(1.2,.04,1.0),'3f8fd8');[B.ball((FR+2.55+.55*i,-2.6+.3*(i%2),3.42),(.36,.36,.46),'fff2dc',sub=3) for i in range(3)];B.add([(FR+.9,-3.9,7.5),(FR+3.0,-3.9,7.5),(FR+3.0,-3.9,8.8),(FR+.9,-2.6,7.5),(FR+3.0,-2.6,7.5),(FR+3.0,-2.6,8.8)],[(0,1,2),(3,5,4),(0,2,5,3),(0,3,4,1),(1,4,5,2)],'ffcf45');[B.ball((FR-2.8+.9*i,-3.2,7.95),(.42,.42,.42),c,sub=3) for i,c in enumerate(('e8463c','ff8a3a','4fb56a'))];put("fri",obj(B,"Полки холодильника"),text("МОЛОКО",(FR-2.7,-2.96,4.2),.27,'ffffff',ex=.01));B=MB();B.box((FR,8.0,8),(40,.6,22),'ffd8a4');[B.box((FR-18+i*2.2,7.62,8),(.9,.06,22),'ffe2b8') for i in range(17)];B.box((FR,2,-.2),(40,20,.3),'c89a6a');B.box((FR+6.4,7.0,3.0),(5,2.0,6),'ffffff',b=.1);put("fri",obj(B,"Кухня за дверцей"));tri("fri",FR,4.,.55);lp("fri","in","POINT","Лампочка холодильника",(FR,-4.6,8.8),420,(.86,.95,1),size=.8);B=MB();B.box((5.0,0,0),(10.4,.5,13.5),'e8f4fc',b=.2);B.box((5.0,-.30,1.6),(8.6,.5,1.0),'cfe4f2',b=.1);B.box((5.0,-.30,-2.2),(8.6,.5,1.0),'cfe4f2',b=.1);pr("fri","дверца",B,(FR-5.0,.5,5.4));jar("frj","банка 2",(FR+.95,-1.4,2.98),.80);B=MB();B.cone((0,0,0),(0,0,1.),.93,.93,'7fc8f4',k=26,sm=True);B.cone((0,0,.995),(0,0,1.0),.92,.92,'c4ecff',k=26);pr("frj","вода 2",B,(FR,-.6,3.04),0,(.92,.92,1.9))
# ================================================================ мамина кухня
rm("mk",MK,0,wl='8fd0b0',st='a0dcc0',W_=34,h=24,back=9.,win=-9.0,winz=11.2,sky_='bfe3f6',curt='ffcf45',e=1.02);B=MB();B.box((MK+.4,3.0,1.8),(4.8,3.8,3.6),'fbfaf4',b=.12);B.box((MK+.4,1.05,1.7),(3.8,.12,2.2),'2a2f45',b=.08);B.box((MK+.4,.96,2.95),(3.4,.12,.16),'8d95a3');B.box((MK+.4,3.0,3.66),(4.8,3.8,.14),'2f3440',b=.04);[B.cone((MK+.4+x,3.0+y,3.72),(MK+.4+x,3.0+y,3.82),.72,.72,'14161c',k=20) for x in(-1.15,1.15) for y in(-.9,.9)];[B.ball((MK-1.2+i*.8,1.0,3.3),(.18,.14,.18),'e8463c',sub=2) for i in range(5)];[B.box((MK+x,3.4,1.75),(5.2,3.4,3.5),'e8b070',b=.10) for x in(-4.8,5.8)];[B.box((MK+x,3.3,3.62),(5.4,3.8,.24),'fff6e6',b=.06) for x in(-4.8,5.8)];[B.box((MK+x+sx*1.25,1.62,1.7),(2.2,.12,2.7),'d89a58',b=.05) for x in(-4.8,5.8) for sx in(-1,1)]
[B.box((MK-7+i*2.05,8.4,13.6),(1.95,1.8,4.0),'e8b070',b=.08) for i in range(4,9)];put("mk",obj(B,"Кухонные шкафы"),inst(me("Холодильник",fridge,'fbf7f0',4.4,10.0),(MK+11.6,5.6,0),0,1.,n="Холодильник"));calendar_("mk","март",(MK-3.0,8.3,12.8),"МАРТ","ЧАЙ",c='4fb56a',s=1.15);B=MB();B.box((MK-9.0,8.5,14.4),(2.6,.10,1.9),'dff2fc',m=1);[B.box((MK-9.0,8.42,14.4+sz*1.0),(2.9,.24,.22),'fff6e6') for sz in(-1,1)];[B.box((MK-9.0+sx*1.4,8.42,14.4),(.22,.24,2.2),'fff6e6') for sx in(-1,1)];put("mk",obj(B,"Форточка"))
KT=MB();P=[(.95,0),(1.18,.35),(1.12,1.0),(.70,1.55),(.42,1.62)];[KT.cone((0,0,a[1]),(0,0,b[1]),a[0],b[0],'e8463c',k=28,sm=True) for a,b in zip(P,P[1:])];KT.cone((-.8,0,.85),(-1.75,0,1.45),.26,.15,'e8463c',k=12,sm=True);[KT.cone((.95*cos(a)*1.0,0,1.35+.95*sin(a)),(.95*cos(a+.3),0,1.35+.95*sin(a+.3)),.09,.09,'2a2f45',k=7) for a in np.arange(.25,2.8,.3)];[KT.ball((.55*cos(a)*1.0,-1.02,.65+.0*a),(.16,.05,.16),'fff6e6',sub=2) for a in(0,)];pr("mk","чайник",KT,(MK+.4,2.0,3.82),0,1.05);B=MB();B.cone((0,0,0),(0,0,.16),.60,.52,'c8303a',k=22);B.ball((0,0,.26),(.14,.14,.14),'2a2f45',sub=2);pr("mk","крышка",B,(MK+.4,2.0,5.52),0,1.05)
jar("mjr","банка 3",(MK,-1,5),.70);B=MB();B.cone((0,0,0),(0,0,1.),.93,.93,'7fc8f4',k=26,sm=True);pr("mjr","вода 3",B,(MK,-1,5),0,(.66,.66,.9));B=MB();B.cone((0,0,-1.),(0,0,0),.13,.17,'8fd4f8',k=9,sm=True);pr("mjr","струя",B,(MK,1,6));STM=puffs("stm",20,'f4f8ff',.55,"Пар");lp("mk","fire","POINT","Огонь плиты",(MK+.4,.6,4.2),160,(.5,.7,1),size=.5)
# ================================================================ облака
def cloud_(k,n,c,seed):
    B=MB();r=random.Random(seed)
    for i in range(34):a=r.uniform(0,2*pi);u=math.sqrt(r.random());x,y=3.5*u*cos(a),1.9*u*sin(a);s_=r.uniform(.8,1.35)*(1.15-.45*u);B.ball((x,y,r.uniform(-.35,.35)+.25*(1-u)),(s_,s_*.9,s_*.72),r.choice(c),sub=2)
    e=pr(k,n,B,(0,0,-60),shadow=False);o=e.children[0];C2.softmat(o,e=.34 if c[0]=='ffffff' else .08,tint=(.84,.92,1,1) if c[0]=='ffffff' else (.30,.36,.50,1));return e
cloud_("cl_par","облако par",('ffffff','f2f7ff','e6eefc'),2)
for i,w in enumerate(("gr1","gr2","gr3")):cloud_("cl_"+w,"облако "+w,('5a657c','6b768e','4a5468'),5+i)
put("mdw",obj(disc('86c45a',900,-.16,SM),"Луг"));DSC=B=MB();[put("mdw",inst(q.choice([tree,pine,tree]),(SM+q.uniform(-44,44),q.uniform(16,48),0),i,q.uniform(1.5,2.6),n="Лес")) for i in range(34)]
[put("sum",inst(q.choice(GRS+FLW),(SM+q.uniform(-20,20),q.uniform(-14,12),0),i,q.uniform(.8,1.4),n="Луговая трава")) for i in range(90)];B=MB();B.cone((SM-1.4,-6.0,.0),(SM-1.4,-6.0,.03),4.4,4.4,'4f8a3e',k=48);put("sum",obj(B,"Тень на траве"));B=MB();[B.box((SM-1.4+x,-6.0,.05),(.98,4.2,.05),['e8463c','fff6e6'][i%2]) for i,x in enumerate(np.arange(-2.5,2.6,1.0))];put("sum",obj(B,"Плед"));B=MB();B.cone((0,0,0),(0,0,-1.1),.34,.04,'e8b070',k=10);B.ball((0,0,.22),(.40,.40,.40),'ff8ac0',sub=3);B.ball((0,0,.62),(.32,.32,.30),'fff6e6',sub=3);pr("sum","мороженое",B,(SM,-7,4))
put("bare",obj(disc('b4a888',900,-.14,SM),"Голая земля"));B=MB();B.ball((SM-1.4,-6.0,-.02),(4.6,3.6,.30),'ffffff',sub=4);[B.ball((SM-1.4+4.3*cos(a),-6.0+3.3*sin(a),.0),(.8,.6,.26),'f4f8ff',sub=2) for a in np.arange(0,6.2,.45)];put("bare",obj(B,"Снег только ей"));FL3=flakes("only","conf",60,(SM-5.2,SM+2.4,-8.6,-3.2,-5,5),3,8,.17,cols=('ffffff','f4f8ff'))
RN=drops("rain",80,'7fb8ee',.10);B=MB();[B.cone((q.uniform(-4,4),q.uniform(-2,2),.0),(0,0,.0),.0,.0,'000000',k=3) for _ in range(0)];pr("rpud","лужа Гены",puddle('7fc4ee',4.2,8),(.2,-7.2,.04))
B=MB();B.cone((0,0,0),(0,0,3.6),.07,.07,'3a2a20',k=7)
for i in range(10):
    if i in(2,6):continue
    for j in range(5):
        p=lambda i_,j_:(2.6*sin(.5*pi*j_/5)*cos(2*pi*i_/10),2.6*sin(.5*pi*j_/5)*sin(2*pi*i_/10),2.5+1.25*cos(.5*pi*j_/5));B.add([p(i,j),p(i+1,j),p(i+1,j+1),p(i,j+1)],[(0,1,2,3),(3,2,1,0)],'8a5ac8' if i%2 else '6a45a0')
for i in(2,6):[B.cone((0,0,3.75),(2.6*cos(2*pi*(i+k)/10),2.6*sin(2*pi*(i+k)/10),2.4),.04,.03,'8d95a3',k=5) for k in(0,1)]
pr("umb","зонт",B,(0,-7,4),0,1.);B=MB();P=[(.0,0,0),(.9,0,-2.3),(.15,0,-2.0),(.8,0,-4.6)];w=(.5,.42,.34,.02)
for i in range(3):a,b=P[i],P[i+1];B.add([(a[0]-w[i],0,a[2]),(a[0]+w[i],0,a[2]),(b[0]+w[i+1],0,b[2]),(b[0]-w[i+1],0,b[2])],[(0,1,2,3),(3,2,1,0)],'fff2a0',m=1)
pr("zap","молния",B,(0,-7.2,11),0,1.25,shadow=False);lp("zap","z","POINT","Вспышка",(.2,-9,8),9000,(.86,.92,1),size=1.);SMK=puffs("smk",12,'4a4650',.6,"Дым");B=MB();[B.cone((.66*cos(a)*.6,.6*sin(a)*.6,NZ+1.35),(1.5*cos(a),1.3*sin(a),NZ+1.9+.9*abs(sin(a*2.3))),.12,.01,'2a2026',k=5) for a in np.arange(0,6.2,.42)];on_("frz","gena",obj(B,"Дыбом","Реквизит"),"head")
B=MB();q2=random.Random(3)
for i in range(46):a=q2.uniform(0,2*pi);r0=q2.uniform(3.0,4.2);r1=r0+q2.uniform(1.5,3.4);w=q2.uniform(.02,.06);B.add([(r0*cos(a)-w*sin(a),0,r0*sin(a)+w*cos(a)),(r0*cos(a)+w*sin(a),0,r0*sin(a)-w*cos(a)),(r1*cos(a),0,r1*sin(a))],[(0,1,2),(2,1,0)],'ffffff',m=1)
pr("strk","полосы",B,(MK-5.6,-7,4.6),shadow=False)
# ================================================================ планы
def more(q_,x,on,mv):
    f0,n,fr,t=x.f0,x.n,x.fr,x.t;T=q_["t"];nm=q_["name"];S0=q_["set"].split()[0]
    if "flk" in on:flakesanim(FL,fr,t,T,3.0,22.,.8);[key(o,"location",1,[fr[0]],[0.]) for o in FL]
    if "flk2" in on:flakesanim(FL2,fr,t,T,2.6,18.,.6)
    if S0=="hm":
        a=q_.get("opn");A_=0*t if a is None else -112*np.clip((t-a)/.34,0,1)**.6;mv["створка"]=dict(rz=A_)
        if q_.get("heat"):h=.7+4.4*np.clip((t-.25)/1.1,0,1)**1.2+.12*np.sin(t*30)*(t>1.2);mv["столбик"]=dict(sz=h)
        elif q_.get("melt"):mv["столбик"]=dict(sz=5.3+.1*np.sin(t*20))
        else:mv["столбик"]=dict(sz=np.full(n,.7 if not q_.get("morn") else 1.6))
    if q_.get("melt") is not None:on.add("pud");a,b=q_["melt"];mv["лужа"]=dict(s=a+(b-a)*(t/max(1e-6,t[-1])))
    if q_.get("drip_"):
        on.add("drp");s_=np.asarray(x.pres["snk"]["sc"],float)*np.ones(n);H=bpos(x,"snk","head",(0,-1.3 if q_["drip_"]==1 else -.6,.80));HD=bpos(x,"snk","head",(0,0,0));CH=bpos(x,"snk","chest",(0,0,0));W=1.02*s_
        if q_["drip_"]==1:dropanim(DRP[:7],fr,t+1.,H,.70,11.,.04,1.,5,.15,0.,.85,1.)
        else:
            for a_,b_,C_,w_,dz in((0,7,HD,.80,.9),(7,14,HD,-.80,.9),(14,24,CH,1.25,.5),(24,34,CH,-1.25,.5)):dropanim(DRP[a_:b_],fr,t+1.+.13*a_,np.stack([C_[:,0]+w_*s_*1.25,C_[:,1]-.2*s_,C_[:,2]+dz*s_],1),.58,9.5,.14,1.,5+a_,.15,0.,.62,.5)
        if q_["drip_"]==1:[key(o,"scale",i,[fr[0]],[.0001]) for o in DRP[7:] for i in range(3)]
    if q_.get("morn"):on.add("mor")
    if nm=="Остались лужа шарф морковка":on|={"pud","rest"};mv["лужа"]=dict(x=HM+.3,y=-6.6,s=2.9)
    if q_.get("jar") is not None:
        on.add("jar");a,b=q_["jar"];u=t/max(1e-6,t[-1]);mv["вода"]=dict(sx=np.full(n,.80),sy=np.full(n,.80),sz=.12+1.55*(a+(b-a)*u))
    if q_.get("squz"):on|={"spg","drp","pud"};H=.5*(bpos(x,"sister","hdR",(0,0,-.3))+bpos(x,"sister","hdL",(0,0,-.3)));k=.5+.5*np.sin(t*18);mv["губка"]=dict(at=H+np.array([0,-.1,0]),sx=1-.35*k,sz=1+.15*k,sy=np.ones(n));dropanim(DRP,fr,t+1.,H+np.array([0,-.1,-.3]),.40,13.,.16,1.,5,.6,0.,.62,.2);mv["лужа"]=dict(x=HM+3.2,y=-6.0,s=2.0)
    if q_.get("jarcl"):on.add("drp");dropanim(DRP,fr,t+1.,(HM-.2,-7.7,3.9),.44,13.,.20,1.,5,.7,0.,.55,.2)
    if q_.get("wring"):on|={"wrg","drp"};H=.5*(bpos(x,"sister","hdR",(0,0,-.3))+bpos(x,"sister","hdL",(0,0,-.3)));mv["коврик жгутом"]=dict(at=H+np.array([0,-.2,0]),rx=60*np.sin(t*13),sx=1-.10*np.sin(t*13)**2);dropanim(DRP,fr,t+1.,np.stack([np.full(n,HM-.2),H[:,1]-.2,H[:,2]-.3],1),.5,13.,.34,1.,5,.6,0.,.66,.1)
    if q_.get("fopen") is not None:
        on.add("frj");u=np.clip((t-q_["fopen"])/.36,0,1);mv["дверца"]=dict(rz=118*(1-(1-u)**2));p=q_["put"];H=.5*(bpos(x,"sister","hdR",(0,0,-.3))+bpos(x,"sister","hdL",(0,0,-.3)));w=np.clip((t-p+.12)/.14,0,1)[:,None];C_=(H+np.array([0,-.5,-1.2]))*(1-w)+np.array([[FR+.95,-1.4,2.98]])*w;k=.02*np.sin(np.maximum(0,t-p)*30)*np.exp(-np.maximum(0,t-p)*7);mv["банка 2"]=dict(at=C_,ry=60*k);mv["вода 2"]=dict(at=C_+np.array([0,0,.06]),sx=np.full(n,.76),sy=np.full(n,.76),sz=np.full(n,1.48),ry=40*k)
    if q_.get("pour"):
        on|={"mjr"};H=bpos(x,"mama","hdL",(0,-.2,-.3));u=np.clip((t-.45)/.45,0,1);u=u*u*(3-2*u);J=H+np.array([.35,-.35,-.6]);mv["банка 3"]=dict(at=J,ry=98*u);mv["вода 3"]=dict(at=J+np.array([.06,0,.05]),ry=98*u,sx=np.full(n,.62),sy=np.full(n,.62),sz=1.35*(1-.75*np.clip((t-.75)/1.0,0,1)))
        lip=J+np.stack([1.85*np.sin(np.radians(98*u)),0*t,1.85*np.cos(np.radians(98*u))-.45],1);on_s=(t>.72)&(t<t[-1]-.12);mv["струя"]=dict(x=np.full(n,MK+.5),y=np.full(n,1.95),z=np.maximum(lip[:,2],5.9),sx=np.where(on_s,1.2,.0001),sy=np.where(on_s,1.2,.0001),sz=np.where(on_s,np.maximum(lip[:,2],5.9)-5.3,.0001));mv["крышка"]=dict(x=MK+2.6,y=2.0,z=3.9)
        mv["чайник"]=dict(x=MK+.5);J2=J.copy();s2=np.clip((t-.4)/.4,0,1)[:,None];tgt=np.array([[MK+.5-1.75,1.75,7.0]]);J2=J*(1-s2)+tgt*s2;mv["банка 3"]["x"],mv["банка 3"]["y"],mv["банка 3"]["z"]=J2[:,0],J2[:,1],J2[:,2]
        for c,i in(("x",0),("y",1),("z",2)):mv["вода 3"][c]=J2[:,i]+(.05 if c=="z" else 0)
        [mv["банка 3"].pop("at",None),mv["вода 3"].pop("at",None)];lz=J2[:,2]-.15;mv["струя"]["z"]=lz;mv["струя"]["x"]=np.full(n,MK+.5);mv["струя"]["sz"]=np.where(on_s,np.maximum(.2,lz-5.3),.0001)
    if q_.get("boil"):
        on.add("stm");k=np.abs(np.sin(t*37));mv["чайник"]=dict(ry=2.2*np.sin(t*43),z=3.82+.05*k);mv["крышка"]=dict(z=5.52+.22*k,ry=9*np.sin(t*41))
        if q_["boil"]==1:puffanim(STM,fr,t+2.*(t*0+1),(MK-1.5,1.9,5.5),-9,.75,3.6,.7,1.3,4,(-1.2,0))
        else:s_=np.asarray(x.pres["par"]["sc"],float)*np.ones(n);puffanim(STM,fr,t+2.,(MK+.4,1.4,5.6),-9,.9,2.0,1.5,1.5,4)
    if q_.get("streak"):on.add("strk");C_=np.array(x.l);mv["полосы"]=dict(x=C_[:,0],y=C_[:,1]-5.2,z=C_[:,2]+.1,s=.60+.22*((t*3.2)%1.),ry=40*np.floor(t*3.2))
    if q_.get("cloud"):
        for w,s in q_["cloud"].items():on.add("cl_"+w);L=np.array(x.pres[w]["loc"],float);sc=np.asarray(x.pres[w]["sc"],float)*np.ones(n);mv["облако "+w]=dict(x=L[:,0],y=L[:,1]+.1,z=L[:,2]+1.05*sc,s=arr(s,n)*(1+.025*np.sin(t*3.1)))
    if q_.get("shade"):H=bpos(x,"sister","hdL",(0,0,-.3));mv["мороженое"]=dict(at=H+np.array([0,-.2,.65]))
    if q_.get("only"):on.add("only");flakesanim(FL3,fr,t,T,2.6,9.,.5);[key(o,"location",2,fr,(((j/3*9-(t+T)*2.6*(1+.12*j))%9)-4.5)+5.2) for j,o in enumerate(FL3)]
    if q_.get("rain"):
        on|={"rain","rpud"};z=q_.get("zap");dropanim(RN,fr,t+2.,(.2,-7.0,9.4),.55,20.,3.0,1.,5,.05,-7.,1.1,.05);H=bpos(x,"gena","hdR",(0,0,-.3))
        if z is None:mv["зонт"]=dict(at=H+np.array([.1,-.1,.35]),ry=6+4*np.sin(t*5));mv["лужа Гены"]=dict(s=1+.03*np.sin(t*9))
        else:
            hit=t>z;mv["зонт"]=dict(at=H+np.array([.1,-.1,.35])+np.stack([4.*np.maximum(0,t-z),0*t,9*np.maximum(0,t-z)-14*np.maximum(0,t-z)**2],1),ry=8+400*np.maximum(0,t-z),s=np.where(t-z>.7,.0001,1.));on|={"zap","smk"};mv["молния"]=dict(x=.2,s=np.where(hit&(t<z+.16),1.25*(1+.2*np.sin(t*90)),.0001));q_["lk"]=dict(zap=np.where(hit&(t<z+.20),1.,0.));puffanim(SMK,fr,t,bpos(x,"gena","head",(0,0,1.2)),z+.12,1.0,2.4,.7,1.);[x.lens.__imul__(1.)]
roll(more);noshadow("Конфетти","Капля","Пар","Дым","полосы")
save("Town-E24")
