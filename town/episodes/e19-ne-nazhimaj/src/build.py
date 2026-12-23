"""«В этом городе» 19 «Не нажимай»: площадь с кнопкой, таз, верёвка, великан, на лице которого стоит город, гора, берег с чёрной кнопкой → Town-E19.blend"""
import sys;sys.path.insert(0,"/home/claude/town")
from sets import *
import cast2,giants as GT,kidface as KF
SH=begin(19,{},("day","night"));q=random.Random(5);beats(toc="toctoc",bal="balenci",hey="heyhi",got="gotta")
RED=flatmat("Кнопка","e01824",.16);BLK=flatmat("Чёрная кнопка","2a1f48",.18);BLUE=flatmat("Эмаль","3f7fd0",.22)
# ================================================================ площадь
plaza("sq",0,0,ex=((-9,9),),kh=("hd","hn"));tower("sq",0,36,(.9,-.35),"ГОРОД");sky_day();sky_night()
def pedestal(B,x,y,c=('d8c4a0','c8b48e','e6d6b4'),st=('ffcf2e','2a2a34')):
    B.cone((x,y,0),(x,y,.5),3.3,3.2,c[0],k=40);B.cone((x,y,.5),(x,y,1.0),2.8,2.7,c[1],k=40);B.cone((x,y,1.0),(x,y,1.5),2.4,2.34,c[2],k=40)
    for i in range(28):a,b=2*pi*i/28,2*pi*(i+1)/28;B.add([(x+2.42*cos(a),y+2.42*sin(a),1.06),(x+2.42*cos(b),y+2.42*sin(b),1.06),(x+2.38*cos(b+.11),y+2.38*sin(b+.11),1.44),(x+2.38*cos(a+.11),y+2.38*sin(a+.11),1.44)],[(0,1,2,3)],st[i%2])
    [B.cone((x+1.96*cos(2*pi*i/40),y+1.96*sin(2*pi*i/40),1.52),(x+1.96*cos(2*pi*(i+1)/40),y+1.96*sin(2*pi*(i+1)/40),1.52),.17,.17,'3a3a48' if st[0]!='6a7a5a' else '4a5a44',k=8,sm=True) for i in range(40)]
def dome(m,r=1.78,h=1.42):
    B=MB();B.ball((0,0,0),(r,r,h),'ffffff',sub=5);o=B.obj("Купол",coll("Реквизит"));paint(o,m);B=MB();B.ball((-.62*r/1.78,-.70*r/1.78,h*.74),(.34,.20,.13),'ffffff',sub=3,m=1,r=(.55,-.35,0));return [o,B.obj("Блик",coll("Реквизит"))]
B=MB();pedestal(B,0,0);put("sq",obj(B,"Постамент"));pr("sq","кнопка",dome(RED),(0,0,1.5))
b,t_=signpost(["НЕ","НАЖИМАЙ"],w=5.0,h=2.7,z=4.3,size=.86);pr("sg1","табличка",[b.obj("Табличка",coll("Реквизит"))]+t_,(4.8,1.4,0),-9)
b,t_=signpost(["НАЖИМАЙ","НЕЖНО"],w=5.0,h=2.7,z=4.3,size=.86,c='e85a9a',bg='fff4f8');B2=MB();[heartmesh(B2,(sx*2.0,-.34,3.2),.26,'ff4f7a',(0,0,0),0) for sx in(-1,1)];pr("sg2","табличка 2",[b.obj("Табличка 2",coll("Реквизит")),B2.obj("Сердечки на табличке",coll("Реквизит"))]+t_,(4.4,1.2,0),-9)
# толпа вокруг, верёвка, очередь
cr("ring",46,(-27,27,-7,24),lambda x,y:(0,0),lambda x,y:abs(x)<16 and y<9.5 or abs(x)<9 and y>21,3,2.5,.35)
B=MB();PS=[(4.4*cos(a),4.4*sin(a)) for a in np.linspace(0,2*pi,9)[:-1]+.39]
for x,y in PS:B.cone((x,y,0),(x,y,.2),.55,.5,'c98a1e',k=16);B.cone((x,y,.2),(x,y,2.6),.11,.11,'ffcf45',k=10);B.ball((x,y,2.75),(.22,.22,.22),'ffcf45',sub=2)
for i,(a,b) in enumerate(zip(PS,PS[1:]+PS[:1])):
    if i==5 or i==6:continue                                 # проход спереди
    for j in range(8):u,v=j/8,(j+1)/8;P=lambda w:(a[0]+(b[0]-a[0])*w,a[1]+(b[1]-a[1])*w,2.45-1.0*4*w*(1-w)*.6);B.cone(P(u),P(v),.09,.09,'c8202a',k=6)
put("rope",obj(B,"Верёвка"));row("queue",[-9.5-2.5*i for i in range(9)],5.4,lambda x,y:(3,3.4),4,.0,jit=.4)
B=MB();[B.ball((-9.0-2.5*i,4.6,3.0),(.24,.24,.24),'ffe9a0',sub=2,m=1) for i in range(0,9,2)];put("queue",obj(B,"Фонарики очереди"));[lp("queue","fl","POINT","Фонарик очереди",(-9-5*i,3.4,3.6),160,(1,.86,.6),size=.4) for i in range(3)];lp("queue","key","POINT","Луна на кнопку",(-6,-10,9),1500,(.62,.72,1),size=3.);lp("queue","key","POINT","Тёплый на кнопку",(8,-6,7),700,(1,.80,.55),size=2.)
# таз
B=MB();n=36;P=[(2.95,0.),(2.72,.10),(2.36,1.55),(2.10,1.78),(0.,1.80)]
for (r0,z0),(r1,z1) in zip(P,P[1:]):B.cone((0,0,z0),(0,0,z1),r0,max(.01,r1),'3f7fd0',k=n,sm=True)
[B.cone((2.90*cos(2*pi*i/n),2.90*sin(2*pi*i/n),.06),(2.90*cos(2*pi*(i+1)/n),2.90*sin(2*pi*(i+1)/n),.06),.13,.13,'ffffff',k=8,sm=True) for i in range(n)]
for sx in(-1,1):[B.cone((sx*(2.55+.42*sin(pi*i/8)),-.7+1.4*i/8,.75),(sx*(2.55+.42*sin(pi*(i+1)/8)),-.7+1.4*(i+1)/8,.75),.10,.10,'ffffff',k=7) for i in range(8)]
[B.ball((2.60*cos(a),2.60*sin(a),.62),(.24,.24,.24),c,sub=2) for a,c in((-1.9,'ff6a7a'),(-1.55,'ffcf45'),(-1.2,'ff6a7a'))];o=B.obj("Таз",coll("Реквизит"));pr("tub","таз",[o],(0,0,1.5))
# календарь
B=MB();B.cone((-4.5,-1.6,0),(-4.5,-1.6,2.8),.16,.14,'8a5a34',k=8);B.box((-4.5,-1.7,4.6),(3.9,.26,4.4),'8a5a34',b=.08);put("cal",obj(B,"Доска календаря"));[calendar_("cal","лист%d"%(3-i),(-4.5,-1.9-.09*i,4.6),w,"ДЕНЬ",s=.94) for i,w in enumerate(("СР","ВТ","ПН"))]
# нога за домами
B=MB();sk='eab48c';sk2='d89a74'
for i in range(9):B.cone((0,0,i*6),(0,0,i*6+6),8.6-.25*i,8.35-.25*i,['5f8fe0','f2f6ff'][i%2],k=28,sm=True)
B.cone((0,0,54),(0,0,57),7.4,7.0,'3f6fc0',k=28);B.cone((0,0,56),(0,0,66),5.4,5.0,sk,k=24,sm=True);B.ball((0,2.5,70),(6.4,7.0,6.4),sk,sub=4);B.ball((0,-7.0,72.5),(6.6,12.5,5.0),sk,sub=4);B.ball((0,-13,71),(6.8,5.5,4.2),sk,sub=4)
for i,(x,s) in enumerate(((-4.6,3.0),(-1.0,2.2),(1.7,2.0),(4.0,1.8),(5.9,1.5))):B.ball((x,-19+.5*i,72.4),(s*.9,s*1.25,s),sk,sub=3);B.ball((x,-19.7+.5*i-s*.65,73.4),(s*.62,s*.50,s*.55),'ffe0d0',sub=2)
pr("leg","нога",B,(27,96,-8),0,1.12,shadow=False)
# ================================================================ гора
X=500;B=MB();N_=40;z_=lambda x:max(0.,.2+.4667*(x-493))
for i in range(N_):
    x0,x1=455+i*1.9,455+(i+1)*1.9
    if x1>524:break
    for j in range(16):y0,y1=-26+j*3.4,-26+(j+1)*3.4;B.add([(x0,y0,z_(x0)),(x1,y0,z_(x1)),(x1,y1,z_(x1)),(x0,y1,z_(x0))],[(0,1,2,3)],q.choice(['74b04e','6ca648','7ebc56']) if not(-2.2<(y0+y1)/2-(-2+.4*((x0+x1)/2-493))<2.2) else 'd8bc8a',sm=True)
put("hl",obj(disc('7ab052',700,-.2,X,60),"Земля у горы"),obj(B,"Склон"));B=MB();mountain(B,520,34,33,34,('74a452','68984a','82b45c'),'8cbc64',4,11,.0);B.cone((520,20,0),(520,20,25.0),26,8.5,'78ac54',k=14);B.cone((520,20,24.9),(520,20,25.15),8.5,8.2,'8cc262',k=14)
for i in range(16):a=q.uniform(0,2*pi);d_=q.uniform(4.5,8);B.ball((520+d_*cos(a),20+d_*sin(a),25.1),(q.uniform(.4,.9),)*3,q.choice(['a8a29a','8f8a84','bdb6ac']),sub=1,sm=False)
B.cone((524.6,24,25),(524.6,24,34),.14,.11,'8a5a34',k=8);B.box((526.4,24,32.6),(3.4,.08,2.0),'e8463c',b=.03);put("hl",obj(B,"Вершина"));tree,pine,GRS,FLW=G.gn
for i in range(46):x=q.uniform(470,516);bk=i%3>0;y=(q.uniform(4.5,17) if bk else q.uniform(-7,-3.2))+.4*(x-493);put("hl",inst(q.choice([pine,tree,pine,GRS[0],FLW[i%4]]) if bk else q.choice([GRS[0],GRS[1],FLW[i%4]]),(x,y,z_(x)-.1),i,q.uniform(1.0,1.7),n="Куст на горе"))
for i in range(30):a=q.uniform(0,2*pi);d_=q.uniform(3,8);put("hl",inst(q.choice(GRS+FLW),(520+d_*cos(a),20+d_*sin(a),25.1),i,q.uniform(.9,1.4),n="Трава на вершине"))
for i in range(9):put("hl",inst(G.cloudmesh,(520-46+i*11.5,62+q.uniform(-6,10),20+q.uniform(-4,9)),0,q.uniform(2.6,4.4),"Небо","Облако у горы"))
# ================================================================ великан: город стоит у него на лице
S_=30.;KD=KF.kid("великан",'e6c48e','d0a56e','4f9a3a','3f8430','4a7a3a','5f8fe0',"boy");B=MB();HF=lambda p:(p[0],-.905-p[2],p[1])
def fz(x,z):return -.92*(max(.02,1-abs(x)**3.4-abs(z/1.04)**3.4))**(1/3.4)
def hs_(x,z,s,a=0,w=None):
    b=MB();GT.mh(b,0,0,0,a,s,s*.92,s*q.uniform(1.0,1.7),w or q.choice(GT.WALL),q.choice(GT.ROOF),None,False);y0=fz(x,z);GT.merge(B,b,lambda p:(p[0]+x,y0+.012-p[2],p[1]+z))
PT_=[]
for i in range(900):
    x,z=q.uniform(-.90,.90),q.uniform(-.90,.46)
    if any(((x-sx*.43)/.30)**2+((z-.13)/.33)**2<1 for sx in(-1,1)) or (x/.27)**2+((z+.13)/.24)**2<1 or (x/.44)**2+((z+.52)/.17)**2<1 or x*x*.9+z*z*.8>.74:continue
    if abs(x)<.045 or abs(abs(x)-.78)<.0 or any((x-a)**2+(z-b)**2<.0098 for a,b in PT_):continue
    PT_.append((x,z));hs_(x,z,q.uniform(.058,.078),q.choice([0,pi/2]))
    if len(PT_)>84:break
for i in range(150):
    x,z=q.uniform(-.92,.92),q.uniform(-.92,.50)
    if any(((x-sx*.43)/.28)**2+((z-.13)/.31)**2<1 for sx in(-1,1)) or (x/.24)**2+((z+.13)/.20)**2<1 or (x/.42)**2+((z+.52)/.15)**2<1 or x*x*.9+z*z*.8>.80 or any((x-a)**2+(z-b)**2<.0030 for a,b in PT_):continue
    k=q.uniform(.020,.034);B.ball((x,fz(x,z)-k*.6,z),(k,k,k),q.choice(['5fae45','74c456','4f9a3a']),sub=1,sm=False)
for (x0,z0),(x1,z1) in(((0,.42),(0,.06)),((-.20,-.13),(-.86,-.20)),((.20,-.13),(.86,-.20)),((0,-.34),(0,-.42)),((0,-.66),(0,-.90)),((-.70,-.60),(.70,-.60))):
    for i in range(18):
        a,b=[(x0+(x1-x0)*u,z0+(z1-z0)*u) for u in(i/18,(i+1)/18)]
        if abs((a[1]+b[1])/2+.60)<.01 and abs(a[0])<.43:continue
        d_=Vector((b[0]-a[0],0,b[1]-a[1])).normalized();n_=Vector((d_.z,0,-d_.x))*.026;V_=[Vector((a[0],fz(*a)-.006,a[1])),Vector((b[0],fz(*b)-.006,b[1]))];B.add([tuple(V_[0]-n_),tuple(V_[0]+n_),tuple(V_[1]+n_),tuple(V_[1]-n_)],[(0,1,2,3),(3,2,1,0)],'f2e4c2')
for i in range(40):a,b=2*pi*i/40,2*pi*(i+1)/40;B.add([(.0,-.935,-.13),(.215*cos(a),-.925,-.13+.20*sin(a)),(.215*cos(b),-.925,-.13+.20*sin(b))],[(0,1,2),(2,1,0)],'f2e4c2' if i%2 else 'dcc69a')
def onface(B,n,k="gf"):o=obj(B,n,"Небо");o.parent=KD["root"];put(k,o);return o
onface(B,"Городок на лице");B=MB();B.cone((0,-.90,-.13),(0,-1.0,-.13),.158,.150,'d8c4a0',k=36);[B.cone((.142*cos(2*pi*i/36),-1.0,-.13+.142*sin(2*pi*i/36)),(.142*cos(2*pi*(i+1)/36),-1.0,-.13+.142*sin(2*pi*(i+1)/36)),.012,.012,'3a3a48',k=6) for i in range(36)];onface(B,"Кольцо у носа");B=MB();B.ball((0,-1.0,-.13),(.130,.125,.130),'ffffff',sub=5);o=onface(B,"Нос-кнопка");paint(o,RED);B=MB();B.ball((-.045,-1.105,-.075),(.030,.012,.020),'ffffff',sub=2,m=1);onface(B,"Блик на носу")
B=MB();[B.ball((400+q.uniform(-150,150),q.uniform(-190,-70),q.uniform(-6,2)),(q.uniform(16,34),q.uniform(14,26),q.uniform(5,9)),q.choice(['7fb45a','74a852','8abf62']),sub=3) for _ in range(26)];put("gf",obj(disc('7fb45a',900,-14,400,0),"Земля под великаном"),obj(B,"Холмы у великана"))
U_,D__=people();E_=empty("Горстка",(0,0,0));L=[]
for i in range(13):a=2*pi*i/13+.2;o=inst((U_+D__)[(i*5)%24],((6.6+.8*(i%2))*cos(a),(6.2+.8*(i%2))*sin(a),0),a+pi/2 if 0 else 0,.40,"Толпа","Человечек на лице");L.append(o)
pr("gppl","человечки",L,(400,-3.9,28.2));zzz("gz","сон",(400+14,10,40),1.);EM["сон"][0].rotation_euler=(-.9,0,0);EM["сон"]=(EM["сон"][0],EM["сон"][1],(-.95,0,.0),EM["сон"][3])
# ================================================================ берег
X=700;put("rv",obj(disc('2f4a44',900,-.2,X),"Берег"));B=MB();B.box((X,26,-.12),(400,30,.10),'31507e');[B.box((X+q.uniform(-60,60),q.uniform(13,40),-.04),(q.uniform(2,7),.16,.04),q.choice(['5f86c0','86a8dc','4a6ea8'])) for _ in range(90)];put("rv",obj(B,"Река ночью"));B=MB()
for i in range(120):x=X+q.uniform(-34,34);y=q.uniform(8.6,11.6);h=q.uniform(1.6,3.6);B.cone((x,y,0),(x+q.uniform(-.3,.3),y,h),.07,.03,q.choice(['3f6a4a','4a7a54','35584a']),k=4);(B.cone((x,y,h),(x,y,h+.8),.13,.12,'5a3a28',k=6) if i%4==0 else None)
for i in range(60):x=X+q.uniform(-26,26);y=q.uniform(-9,7);(B.ball((x,y,0),(q.uniform(.3,.8),)*2+(q.uniform(.15,.4),),q.choice(['3a5a4e','44685a','2f4e46']),sub=2) if (x-X)**2+(y-1.2)**2>16 else None)
put("rv",obj(B,"Камыш и кочки"));B=MB();pedestal(B,X,1.2,('6a7a70','5a6a62','7a8a7e'),('6a7a5a','4a5a4a'))
for i in range(70):a=q.uniform(0,2*pi);z=q.uniform(.1,1.5);R_=3.25-.62*z;B.ball((X+R_*cos(a),1.2+R_*sin(a),z),(q.uniform(.12,.34),)*3,q.choice(['4f7a3f','5f8f4a','3f6636']),sub=1,sm=False)
put("rv",obj(B,"Мшистый камень"));pr("rv","кнопка 2",dome(BLK),(X,1.2,1.5));EM["кнопка 2"]=(EM["кнопка 2"][0],EM["кнопка 2"][1],EM["кнопка 2"][2],(1,1,.62));b,t_=signpost(["НЕ","ОТПУСКАЙ"],w=5.0,h=2.6,z=4.6,size=.80,c='4a3a78',bg='d8d4e8');pr("rv","табличка 3",[b.obj("Табличка 3",coll("Реквизит"))]+t_,(X+4.6,1.6,0),-10)
B=MB()                                                             # паутина от старика к табличке и к камню
for (a,b) in(((X+1.0,2.6,4.6),(X+4.0,1.4,5.6)),((X+1.2,2.7,3.6),(X+4.2,1.4,4.2)),((X-1.2,2.8,4.4),(X-3.0,1.6,.6)),((X-1.4,2.8,3.4),(X-2.6,1.0,1.0))):
    a,b=Vector(a),Vector(b)
    for j in range(6):P=lambda u:a.lerp(b,u)-Vector((0,0,.35*4*u*(1-u)));B.cone(tuple(P(j/6)),tuple(P((j+1)/6)),.018,.018,'c8d0e0',k=4)
put("rv",obj(B,"Паутина"));hv,hn=G.hs
for i in range(17):put("rv",inst(hn[(i*5)%6],(X-76+i*9.5,58+q.uniform(-3,3),0),0,q.uniform(.9,1.3),n="Дом за рекой"))
for i in range(8):put("rv",inst(pine if i%2 else tree,(X+(-1)**i*q.uniform(11,26),q.uniform(3,8),0),i,q.uniform(1.5,2.4),n="Дерево на берегу"))
FG=tintcloud("туман","6a78a8","5a68a0",.10)
for i in range(9):o=put("rv",inst(FG,(X-34+i*8.5,15+3*(i%3),.6),0,(3.0,1.6,.55),"Небо","Туман"));o.visible_shadow=False
lp("rv","key","POINT","Луна на старика",(X-9,-12,11),3600,(.62,.72,1),size=4.);lp("rv","warm","POINT","Фонарь у кнопки",(X+5.4,-3.4,5.6),900,(1,.72,.42),size=1.);lp("rv","rim","POINT","Свет от кнопки",(X,2.0,1.4),0.,(.72,.40,1),size=1.4)
for o in L:pass
WET=drops("wet",22,'8fd4f8',.10)
def more(q,x,on,mv):
    f0,n,fr,t=x.f0,x.n,x.fr,x.t;D=q["dur"];gf=q["set"].startswith("gf");p=dict(q.get("face") or {});cr_=p.pop("cross",0);KF.kidanim(KD,f0,fr,t,D,dict(dict(loc=(400,0,0),rot=(-pi/2,0,0),sc=S_,sway=.25),**p) if gf else None,gf)
    if gf and cr_:
        for sx,k in((-1,"R"),(1,"L")):key(KD["pup"+k],"location",0,fr,sx*.43-sx*.088*sm(t/.22))
    if "wet" in on:dropanim(WET,fr,t,bpos(x,"hero","hdR",(0,-.10,-.35)),.55,16.,.16,1.,4,.3)
    if q["name"]=="Подержи минутку":
        for l,e,tag in LMP["rv"]:
            if tag=="rim":crv(l.data,"energy",0,fr,1600*sm((t-q["rise"])/.6))
roll(more);noshadow("Туман","Капля","Паутина")
save("Town-E19")
