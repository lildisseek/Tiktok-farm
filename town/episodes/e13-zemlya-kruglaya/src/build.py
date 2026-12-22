"""«В этом городе» 13 «Земля круглая»: степь с протоптанной колеёй, заяц с городом на спине, погоня из восьми чудищ, площадка города, маленькая круглая Земля → Town-E13.blend"""
import sys
sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep13")
from kit import *
from world import *
import models as M,robot as RBT,faces,beasts as X_,giants as GT
SH=init("/home/claude/ep13",13);r=random.Random(13);q=random.Random(7)
hv,hn=houses();tree,pine,GRS,FLW=greens();P_up,P_dn=people()
# ================================================================ персонажи
def ex_brb(B,q_):
    t=q_["top"];hw,hd=q_["hw"],q_["hd"];y=-hd/2;cz=q_["c"].z
    for sx in(-1,1):
        B.box((sx*(hw/2+.02),.10,cz+.12),(.16,.80,.60),'3a2a22',"head",b=.06);[B.cone((sx*(.02+.17*i),y-.12,cz-.20+.05*i*i*.4),(sx*(.19+.17*i),y-.10,cz-.20+.05*(i+1)**2*.4),.09-.02*i,.07-.02*i,'3a2a22',"head",k=8,sm=True) for i in range(3)]
    B.ball((0,.02,t-.04),(.52,.50,.12),'ffe0c4',"head",3);z=q_["hz"];yb=-q_["td"]/2
    for sx in(-1,1):B.box((sx*.51,yb-.03,z-1.1),(.96,.07,2.2),'ffffff',{"chest":.5,"hips":.5},b=.03)
    B.box((0,yb-.08,z-.35),(.10,.05,.10),'e23b32',"chest");B.box((.50,yb-.08,z-.6),(.44,.05,.40),'dfe9f0',"chest",b=.02);B.box((.42,yb-.12,z-.44),(.06,.04,.5),'e8463c',"chest");B.box((.58,yb-.12,z-.42),(.06,.04,.5),'3f8fd8',"chest")
M.SPEC["brb"]=dict(skin='e8b08a',top='f4f8fb',pants='3a4a5a',shoe='2c2622',brow='3a2a22',extra=ex_brb)
K_=lambda P:(lambda n,c,D:X_.beast(n,c,D,P))
M.SPEC["mor"]=dict(GT.BASE_,extra=GT.ex_mor())
ACT=cast_all(dict(nash=K_(X_.NASH),wolf=K_(X_.WOLF),pickle=K_(X_.PICKLE),kos=K_(X_.KOS),zel=K_(X_.ZEL),bob=K_(X_.BOB),rob=RBT.robot));camera();G.cam.data.clip_end=26000;G.cam.data.clip_start=.6;sky(("day","dawn","void"))
G.beat=dict(run=(60/128.9,.210),ras=(60/128.4,.212),sta=(60/128.4,.295),tok=(60/130.3,.069),whip=(60/137.,.083));DIM=G.E["DIM"]
# ================================================================ степь: круг земли, холмы, колея, бегущие полосы
SG=empty("Степь");hx=lambda c:np.array([int(c[i:i+2],16) for i in(0,2,4)],float)
def mixc(CK,x):
    for (a,ca),(b_,cb) in zip(CK,CK[1:]):
        if x<=b_:u=(x-a)/(b_-a);return '%02x%02x%02x'%tuple(int(round(v)) for v in hx(ca)*(1-u)+hx(cb)*u)
    return CK[-1][1]
CK=[(0,'cdbb55'),(260,'d2bf5e'),(700,'d8c670'),(1600,'dfcf90'),(3200,'e2dab6'),(5200,'d6e2e2')];RR=[0]+[60*(5200/60)**(k/20) for k in range(21)];B=MB();N=72
for j in range(len(RR)-1):
    a,b=RR[j],RR[j+1];v=[(a*cos(2*pi*i/N),a*sin(2*pi*i/N),0) for i in range(N)]+[(b*cos(2*pi*i/N),b*sin(2*pi*i/N),0) for i in range(N)];B.add(v,[(i,i+N,(i+1)%N+N,(i+1)%N) for i in range(N)],mixc(CK,.5*(a+b)))
sg=lambda o,k="gr":(setattr(o,"parent",SG),put(k,o))[0]
sg(obj(B,"Степь круг"));B=MB();TRC=[(0,'b48748'),(300,'ba9052'),(900,'c6a068'),(2600,'d6c092'),(5000,'d8dcd0')];Y=[0]+[40*(5000/40)**(k/16) for k in range(17)]
for s_ in(-1,1):
    for a,b in zip(Y,Y[1:]):
        c=mixc(TRC,.5*(a+b));B.add([(-27,s_*a,.25),(27,s_*a,.25),(27,s_*b,.25),(-27,s_*b,.25)],[(0,1,2,3) if s_>0 else (3,2,1,0)],c);[B.add([(sx*27,s_*a,.25),(sx*33,s_*a,.0),(sx*33,s_*b,.0),(sx*27,s_*b,.25)],[(0,1,2,3) if s_*sx>0 else (3,2,1,0)],mixc([(0,'a47a40'),(5000,'d8dcd0')],.5*(a+b))) for sx in(-1,1)]
sg(obj(B,"Колея"));B=MB()
for i in range(46):
    a=q.uniform(-pi,pi);R_=q.uniform(1500,3600)
    if abs(sin(a))*R_<420:continue
    s_=R_/2600;B.ball((R_*sin(a),R_*cos(a),-20),(q.uniform(260,560)*s_,q.uniform(200,340)*s_,q.uniform(70,210)*s_),mixc([(1500,'b4bc66'),(2400,'b9c68e'),(3600,'b4cbcf')],R_),sub=4)
sg(obj(B,"Холмы"));NS,LS=5,300.;STR=[]
for k in range(NS):
    B=MB();qs=random.Random(50+k)
    for i in range(16):x=qs.choice([-1,1])*qs.uniform(44,460);y=qs.uniform(-LS/2,LS/2);s_=qs.uniform(8,30);n_=14;B.add([(x+s_*cos(2*pi*j/n_)*(1+.2*sin(3*j)),y+s_*.55*sin(2*pi*j/n_),.12) for j in range(n_)],[tuple(range(n_))],qs.choice(['b5a847','c0b04c','a9a744','d8c868']))
    for i in range(54):
        x=qs.choice([-1,1])*(36+430*qs.random()**1.5);y=qs.uniform(-LS/2,LS/2);s_=qs.uniform(1.6,4.6);c=qs.choice(['8f9a3a','a3a63e','7f9440','b8a83c','6f8a3c'])
        for j in range(4):B.cone((x+qs.uniform(-.5,.5)*s_,y+qs.uniform(-.5,.5)*s_,0),(x+qs.uniform(-1.2,1.2)*s_,y+qs.uniform(-.9,.9)*s_,s_*qs.uniform(.9,1.7)),s_*.34,.02,c,k=5)
    for i in range(16):x=qs.choice([-1,1])*qs.uniform(38,420);s_=qs.uniform(1.2,6);B.ball((x,qs.uniform(-LS/2,LS/2),s_*.25),(s_,s_*.8,s_*.65),qs.choice(['a89c86','b8ad98','968b78']),sub=1,sm=False)
    for i in range(18):x=qs.choice([-1,1])*qs.uniform(38,190);y=qs.uniform(-LS/2,LS/2);B.cone((x,y,0),(x,y,3.2),.16,.12,'6f8a3c',k=4);B.ball((x,y,3.6),(1.0,1.0,.8),qs.choice(['e8463c','ffd23c','fffdf0','e8463c']),sub=1)
    for i in range(6):                                                               # следы в колее
        y=-LS/2+LS*(i+.5)/6;x=(-1)**(i+k)*11;B.ball((x,y,.27),(7.5,11.5,.16),'8e6632',sub=3);[B.ball((x+(j-1)*5.2,y-12.5,.27),(2.3,3.4,.16),'8e6632',sub=2) for j in range(3)]
    e=empty(f"Полоса{k}");e.parent=SG;STR.append(e);o=obj(B,f"Степь{k}");o.parent=e;put("gr",o)
    for i in range(7):x=qs.choice([-1,1])*qs.uniform(70,430);o=inst(tree if qs.random()<.7 else pine,(x,qs.uniform(-LS/2,LS/2),0),qs.uniform(0,6),qs.uniform(2.4,4.2),n="Дерево");o.parent=e;put("gr",o)
CL=clouds(26,(0,0),(900,1500),(150,620),(24,52));put("cls",CL);[setattr(o,"visible_shadow",False) for o in CL]
# ================================================================ люди в городе на спине
if "nash" in ACT:
    B=MB();zt=DIM["nash"]["hipz"]+DIM["nash"]["neck"]
    for i in range(16):a=2*pi*i/16+.2;R_,dz=((1.92,.10),(1.36,.72))[i%2];k=.24 if i%2 else .26;b=person(i,[1,0,3][i%3]);rz=a+pi/2;c_,s_=cos(rz)*k/1.,sin(rz)*k/1.;GT.merge(B,b,lambda p,a=a,R_=R_,dz=dz,k=k,c_=c_,s_=s_:(R_*cos(a)+p[0]*c_*.22/.24*1.-p[1]*s_*.22/.24,2.95+R_*sin(a)+p[0]*s_*.22/.24+p[1]*c_*.22/.24,zt+.80+dz+p[2]*k-.06*R_*sin(a)))
    o=obj(B,"Горожане на спине","Реквизит");bonechild(o,ACT["nash"][0],"chest");put("ppl",o)
def ring_(B,rx,ry,y0,z,w,c,n=30,tilt=0.):[B.cone((rx*cos(2*pi*i/n),y0+ry*sin(2*pi*i/n),z+tilt*sin(2*pi*i/n)),(rx*cos(2*pi*(i+1)/n),y0+ry*sin(2*pi*(i+1)/n),z+tilt*sin(2*pi*(i+1)/n)),w,w,c,k=8,sm=True) for i in range(n)]
for w,(rx,ry,dz,c,c2) in dict(nash=(1.0,.94,.70,'ffffff','3f8fd8'),wolf=(1.0,.94,.60,'e8463c','ffffff')).items():
    if w in ACT:
        D_=DIM[w];z=D_["hipz"]+D_["neck"]+1.02+dz;B=MB();ring_(B,rx,ry,-.08,z,.13,c);ring_(B,rx*1.05,ry*1.05,-.08,z,.075,c2);o=obj(B,"Повязка "+w,"Реквизит");bonechild(o,ACT[w][0],"head");put("band",o)
# ================================================================ площадка
B=MB();N=60;B.add([(40*cos(2*pi*i/N),40*sin(2*pi*i/N),0) for i in range(N)],[tuple(range(N))],'82c860');v=[(40*cos(2*pi*i/N),40*sin(2*pi*i/N),0) for i in range(N)]+[(33*cos(2*pi*i/N),33*sin(2*pi*i/N),-14) for i in range(N)];B.add(v,[(i,i+N,(i+1)%N+N,(i+1)%N) for i in range(N)],'9a6a3c');B.add([(33*cos(2*pi*i/N),33*sin(2*pi*i/N),-14) for i in range(N)],[tuple(range(N-1,-1,-1))],'7a5230')
for i in range(150):a=2*pi*i/150;l=q.uniform(1.,3.4);B.cone((39.6*cos(a),39.6*sin(a),0),((40.4+q.random())*cos(a),(40.4+q.random())*sin(a),-l),.8,.05,q.choice(['5fae45','74c456','8ad468','4f9a3a']),k=5)
for i in range(26):
    for j in range(24):
        x,y=-16.25+i*1.3,-28+j*2.6
        if q.random()<.80 and abs(x)<17:B.box((x*1.0,y,.03),(1.22,2.5,.06),q.choice(['e2d3ac','d8c79c','eadcb8','d2c096']))
put("pl",obj(B,"Площадка"))
for i,(x,y,rz,s_) in enumerate(((-20,-13,.5*pi,1.),(-21,-3,.5*pi,.92),(-22,8,.5*pi,1.),(20,-13,-.5*pi,.95),(21,-3,-.5*pi,1.),(22,8,-.5*pi,.92),(-26,-20,.35*pi,1.1),(27,-20,-.35*pi,1.05))):put("pl",inst(hv[(i*2+1)%6],(x,y,0),rz,s_,n="Дом"))
for x,y,s_ in((-14.5,24,.9),(15.5,24.5,.95),(-30,2,1.),(31,1,1.1),(-24,18,.9),(25,18,1.)):put("pl",inst(tree,(x,y,0),x,s_,n="Дерево"))
for i in range(26):a=q.uniform(0,2*pi);R_=q.uniform(33,38);put("pl",inst((GRS+FLW)[i%7],(R_*cos(a),R_*sin(a),0),a,q.uniform(.8,1.2),n="Трава"))
for i in range(5):put("frow",inst(hv[(i*2)%6],(-17+i*8.6,-26,0),pi,1.,n="Дом"))
B=MB()
for i in range(15):x=-21+i*3;y=30-.018*x*x;B.box((x,y,1.3),(.45,.45,2.6),'8a5a34',b=.05);B.ball((x,y,2.75),(.34,.34,.26),'ffcf45',sub=2)
for z in(1.1,2.2):[B.cone((-21+i*3,30-.018*(-21+i*3)**2,z),(-18+i*3,30-.018*(-18+i*3)**2,z),.10,.10,'c9a45c',k=6) for i in range(14)]
put("rail",obj(B,"Перила"));bkc=lambda x,y:(x,400);crowd("bk",P_dn,16,(-15,15,15,27),bkc,False,4,ex=lambda x,y:abs(x)<9.2,md=2.7);crowd("ff",P_dn,18,(-14,14,-22,8),bkc,False,6,ex=lambda x,y:abs(x)<7.6,md=2.8);HOPS=empty("Толпа прыгает");[setattr(o,"parent",HOPS) for k in("bk","ff") for o in GR[k]]
# ---------------------------------------------------------------- суп
SPE=empty("Стол с супом");B=MB();TZ=2.45;B.cone((0,-6.2,0),(0,-6.2,TZ),.42,.34,'8a5a34',k=12);B.cone((0,-6.2,0),(0,-6.2,.3),1.5,1.2,'8a5a34',k=20);B.cone((0,-6.2,TZ),(0,-6.2,TZ+.25),3.7,3.7,'d9a05c',k=40);B.cone((0,-6.2,TZ+.22),(0,-6.2,TZ+.30),3.3,3.3,'fff4e0',k=40);n=30
for i in range(n):a=2*pi*i/n;B.box((3.32*cos(a),-6.2+3.32*sin(a),TZ),(.74,.05,.62),['e8463c','ffffff'][i%2],r=(0,0,a+pi/2))
def cup(x,y,mx,my,mz,c):
    z=TZ+.28;B.cone((x,y,z),(x,y,z+1.15),.50,.66,'fffaf0',k=24);B.cone((x,y,z+.28),(x,y,z+.80),.56,.63,c,k=24);B.cone((x,y,z+1.13),(x,y,z+1.27),.72,.70,'fffaf0',k=24);B.cone((x,y,z+1.27),(x,y,z+1.36),.58,.55,'e9dcc0',k=24);P=[(x,y,z+1.3),(x+(mx-x)*.12,y+(my-y)*.12,z+2.0),(mx,my,mz)];[B.cone(a,b_,.085,.085,'ff5a5a',k=8,sm=True) for a,b_ in zip(P,P[1:])];[B.box((x+dx*.22,y-.62,z+.55),(.07,.05,.24),'ffffff') for dx in(-1,0,1)];B.box((x,y,z+.98),(1.36,1.36,.09),'2a2f45',b=.03);B.box((x,y-.68,z+.98),(.28,.08,.20),'ffcf45',b=.03)
cup(0,-8.0,0,-4.12,5.0,'e8463c');cup(-2.0,-7.3,-3.6,-4.35,3.5,'ffb02e');cup(2.0,-7.3,3.6,-4.35,4.25,'4fb56a');B.box((0,-9.72,TZ-.15),(3.4,.12,.95),'fffaf0',b=.04);o=obj(B,"Стол и суп");o.parent=SPE;t_=text("СУП ДНЯ",(0,-9.80,TZ-.33),.62,'c9302a',ex=.01);t_.parent=SPE;put("soup",o,t_)
# ---------------------------------------------------------------- парикмахер
CHR=empty("Кресло");B=MB();B.cone((0,.2,0),(0,.2,.25),1.2,1.1,'8d95a3',k=24);B.cone((0,.2,.2),(0,.2,1.2),.30,.30,'c4ccd6',k=16);B.box((0,.2,1.45),(2.3,2.1,.45),'c9302a',b=.12);B.box((0,1.35,3.0),(2.2,.40,2.8),'c9302a',b=.14);[B.box((sx*1.28,.1,2.25),(.26,1.7,.22),'c4ccd6',b=.05) for sx in(-1,1)];o=obj(B,"Кресло парикмахера");o.parent=CHR;put("barb",o);B=MB()
B.box((4.0,4.0,3.6),(.5,.5,7.2),'8a5a34');[B.cone((4.0,3.4,2.4+i*.34),(4.0,3.4,2.74+i*.34),.52,.52,['e8463c','ffffff','3f8fd8','ffffff'][i%4],k=18) for i in range(9)];B.ball((4.0,3.4,5.6),(.58,.58,.42),'c4ccd6',sub=3);B.ball((4.0,3.4,2.3),(.58,.58,.3),'c4ccd6',sub=3);put("barb",obj(B,"Столбик"),text("СТРИЖЁМ",(-3.2,5.6,11.7),1.05,'c9302a',ex=.03),text("НА ЛЕТУ",(-3.2,5.6,10.3),1.05,'2f5fb8',ex=.03));B=MB();B.box((-3.2,5.9,11.4),(7.4,.3,3.6),'fffaf0',b=.08);[B.box((-3.2+sx*3.2,6.0,4.8),(.3,.3,9.6),'8a5a34') for sx in(-1,1)];put("barb",obj(B,"Вывеска"))
if "courier" in ACT:B=MB();B.cone((0,.02,4.62),(0,.02,2.9),.72,1.75,'fdfdfb',k=20,sm=True);B.cone((0,.02,4.70),(0,.02,4.58),.74,.76,'3f8fd8',k=20);o=obj(B,"Накидка","Реквизит");bonechild(o,ACT["courier"][0],"chest");put("cape",o)
if "brb" in ACT:
    B=MB();x,y0,z0=-1.34,-.30,2.62
    for s_ in(-1,1):B.cone((x+s_*.05,y0-.1,z0-.1),(x-s_*.34,y0-.2,z0-2.2),.10,.02,'c4ccd6',k=6);B.cone((x+s_*.05,y0-.1,z0-.1),(x+s_*.22,y0-.1,z0+.4),.06,.06,'e23b32',k=6)
    o=obj(B,"Ножницы","Реквизит");bonechild(o,ACT["brb"][0],"hdR");put("scis",o)
SNP=[pixels("snip",[(q.uniform(-.7,.5),-.3+q.uniform(-.6,.4),7.9+q.uniform(-.2,.3)) for _ in range(5)],.75,30+i,['4a2f1c','6a4526','3a2a22']) for i in range(2)]
# ---------------------------------------------------------------- кровати
BDS=[]
for i,x in enumerate((-3.4,3.4)):
    e=empty(f"Кровать{i}");B=MB();bed(B,0,0,False);o=B.obj("Кровать",coll("Город"));o.parent=e;put("beds",o);B=MB()
    for y,w in((.45,.62),(-1.75,.62)):B.box((0,y,3.28),(3.5,w,.14),['c9302a','2f5fb8'][i],b=.04);[B.box((sx*2.3,y,2.55),(1.5,w,.14),['c9302a','2f5fb8'][i],r=(0,sx*.92,0),b=.04) for sx in(-1,1)];B.box((0,y,3.40),(.80,w+.16,.12),'ffcf45',b=.04);B.box((0,y,3.46),(.42,w-.16,.12),['c9302a','2f5fb8'][i])
    o=obj(B,"Ремни");o.parent=e;e.location=(x,0,0);put("beds",o);BDS.append(e)
# ---------------------------------------------------------------- доска, два дома, забор, школа
B=MB();x=3.5;B.box((x,1.2,7.0),(7.6,.35,6.4),'8a5a34',b=.08);B.box((x,1.0,7.0),(7.0,.2,5.8),'2a5a44');[B.box((x+sx*3.0,1.5,2.4),(.4,.4,4.8),'6a4526') for sx in(-1,1)];put("board",obj(B,"Доска"),text("ДО ВОЛКА",(x,.86,8.55),1.12,'ffffff',ex=.01),text("1 КМ",(x,.86,5.3),2.4,'ffe14a',ex=.01))
for i,(x,y,k) in enumerate(((-7.6,15,4),(7.6,21,1))):
    put("two",inst(hv[k],(x,y,0),0.,1.,n="Дом"));B=MB();bx,by=x+(5.6 if i==0 else -5.6),y-7.;B.cone((bx,by,0),(bx,by,3.4),.18,.18,'8a5a34',k=8);B.box((bx,by-.1,4.7),(3.2,.25,3.0),'ffffff',b=.06);B.box((bx,by,4.7),(3.5,.2,3.3),'c9302a',b=.06);put("two",obj(B,"Табличка"),text("ДОМ",(bx,by-.26,5.35),.80,'2a2f45',ex=.01),text(str(i+1),(bx,by-.26,3.55),1.6,'c9302a',ex=.01))
B=MB()
for i in range(31):x=-23.2+i*1.55;h=7.0+q.uniform(-.35,.35);B.box((x,-28,h/2),(1.42,.35,h),q.choice(['a8703c','b57c45','9c6636']),b=.04)
for z in(1.6,5.4):B.box((0,-27.7,z),(48,.25,.5),'8a5a34')
[B.box((sx*5.2,-27.5,5.5),(.5,.4,11),'6a4526') for sx in(-1,1)];B.box((0,-27.3,10.2),(14.4,.35,6.0),'ffd23c',b=.08);B.box((0,-27.1,10.2),(13.8,.1,5.4),'fff6d0');put("wallf",obj(B,"Забор"))
for s_,z,h,c in(("ВПЕРЁД",10.55,2.0,'2a2f45'),("НЕ СМОТРЕТЬ",8.15,1.66,'c9302a')):put("wallf",text(s_,(0,-27.02,z),h,c,rot=(pi/2,0,pi),ex=.02))
B=MB();B.box((8.6,-24.8,1.4),(2.6,1.6,2.8),'b9783f',b=.06);put("wallf",obj(B,"Ящик"));SCE={k:empty("Школа "+k) for k in("whole","rest","give")};sm_me=mesh(school(),"Школа")
def sput(k,g,*o):
    for x_ in o:x_.parent=SCE[k]
    put(g,*o)
sput("whole","schw",inst(sm_me,(0,0,0),0,1.,n="Школа"),text("ШКОЛА",(0,-4.62,12.05),1.6,'c9302a',ex=.05));B=MB();qq=random.Random(4)
B.box((0,0,.8),(27.3,8.3,1.6),'a8584a',b=.05);PX=[-13.5+i*1.35 for i in range(21)];HX=[3.6+2.2*abs(sin(i*.9+.4))+(3.4 if i in(0,1,20) else 0) for i in range(21)]
for i,(x,h) in enumerate(zip(PX,HX)):
    B.box((x,-3.6,h/2),(1.36,.8,h),'f0c878');B.box((x,3.6,(h+1.6)/2),(1.36,.8,h+1.6),'e2b866');B.cone((x,-3.6,h-.1),(x+qq.uniform(-.3,.3),-3.6,h+qq.uniform(.5,1.1)),.7,.05,'f0c878',k=4)
for sx in(-1,1):B.box((sx*13.1,0,2.6),(.8,7.2,5.2),'e2b866')
for i in range(6):x=-10+i*4;B.box((x,.2,2.6),(2.2,1.5,.2),'d9a05c',b=.03);[B.box((x+a,.2,1.9),(.18,1.2,1.4),'8d95a3') for a in(-.9,.9)]
B.box((0,-4.1,2.0),(3.8,.3,3.8),'fff4e0',b=.05);B.box((0,-4.3,1.8),(3.1,.12,3.3),'8a4a34');B.box((-9.6,-4.3,8.4),(5.6,.3,2.4),'fff4e0',r=(0,.20,0),b=.05);[B.cone((-9.6+sx*2,-4.1,0),(-9.6+sx*2,-4.1,7.6),.14,.14,'8d95a3',k=6) for sx in(-1,1)]
for i in range(16):B.box((qq.uniform(-12,12),-5.5-qq.uniform(0,3),.35),(qq.uniform(.5,1.4),qq.uniform(.5,1.1),qq.uniform(.4,.9)),qq.choice(['f0c878','e2b866','a8584a']),r=(qq.uniform(0,1),qq.uniform(0,1),qq.uniform(0,3)))
sput("rest","schr",obj(B,"Школа надкушена"),text("ШК",(-9.7,-4.50,7.65),1.6,'c9302a',rot=(pi/2,.20,0),ex=.04));o=inst(sm_me,(0,0,0),0,1.,n="Школа");B=MB()
for x,z,s_ in((-13.2,10.6,2.6),(-8.6,12.0,1.9),(12.6,11.2,2.8),(7.4,12.4,1.6),(13.6,4.2,2.0),(-13.8,4.8,1.8)):B.ball((x,-3.9,z),(s_,1.3,s_*.92),'5a4632',sub=3);[B.cone((x+s_*.92*cos(a),-4.3,z+s_*.86*sin(a)),(x+s_*.45*cos(a),-5.0,z+s_*.45*sin(a)),.42,.05,'f0c878',k=4) for a in np.linspace(0,2*pi,9)[:-1]]
for x,z in((-10,9.),(-3.4,7.4),(4.6,8.6),(10.2,7.0),(1.0,10.6)):B.ball((x,-4.5,z),(.8,.34,.9),'a8f0c8',sub=3);B.cone((x,-4.55,z-.4),(x,-4.6,z-2.6),.42,.12,'a8f0c8',k=8,sm=True);B.ball((x,-4.6,z-2.7),(.26,.22,.32),'a8f0c8',sub=2)
B.cone((5.6,-5.2,11.8),(5.0,-7.4,10.4),.62,.05,'fffdf0',k=8,sm=True);sput("give","schg",o,obj(B,"Следы зубов"),text("ШКОЛА",(0.3,-4.66,12.05),1.6,'c9302a',rot=(pi/2,.12,0),ex=.05))
if "wolf" in ACT:
    zc=DIM["wolf"]["hipz"]+DIM["wolf"]["neck"]+1.02;B=MB();k=1/45
    for i in range(5):B.box(((i-2)*.16,-1.50,zc-.52+.03*(i%2)),(.17,.30,.20),['f0c878','fff4e0','e2b866'][i%3],r=(.3*(i%2),.2*(i-2)*.4,0),b=.01)
    B.box((0,-1.62,zc-.40),(.62,.20,.07),'a8584a',r=(0,.1,0));B.cone((.10,-1.70,zc-.40),(.16,-1.78,zc-.02),.012,.01,'8d95a3',k=5);B.box((.25,-1.78,zc-.06),(.17,.015,.10),'e8463c');o=obj(B,"Кусок школы","Реквизит");bonechild(o,ACT["wolf"][0],"head");put("chunk",o)
for i,(w,c) in enumerate((("hero",'3f8fd8'),("sister",'ff7ab8'),("timka",'4fb56a'))):
    if w in ACT:
        D_=DIM["human"];z=D_["hipz"]+.95;B=MB();B.box((0,.92,z),(1.45,.78,1.75),c,b=.16,seg=3);B.box((0,1.33,z-.30),(1.0,.22,.72),c,b=.08);B.box((0,1.45,z-.12),(.9,.06,.12),'ffcf45');[B.box((sx*.56,-.56,z+.1),(.24,.08,1.5),c,b=.03) for sx in(-1,1)];[B.box((sx*.56,.1,z+.92),(.24,1.3,.10),c,b=.03) for sx in(-1,1)];o=obj(B,"Рюкзак "+w,"Реквизит");bonechild(o,ACT[w][0],"chest");put("bags",o)
DBR=pixels("debris",[(q.uniform(-11,11),24+q.uniform(-4,6),q.uniform(3,13)) for _ in range(34)],3.4,40,['f0c878','a8584a','fff4e0','e2b866'])
# ================================================================ бабушкин руль: кресло, удочка, пирог
STE=empty("Сиденье");B=MB();B.box((0,.35,.62),(2.3,2.0,.55),'7a4fb0',b=.14);B.box((0,1.30,1.75),(2.3,.45,2.3),'7a4fb0',b=.16);[B.box((sx*1.25,.3,1.15),(.40,1.9,.62),'6a3f9a',b=.12) for sx in(-1,1)];[B.box((sx*1.0,yy,.16),(.24,.24,.5),'4a2a1a') for sx in(-1,1) for yy in(-.45,1.1)];[B.ball((sx*.5,1.05,2.0+.5*j),(.14,.06,.14),'ffcf45',sub=2) for sx in(-1,1) for j in(-1,0,1)];B.box((0,-.72,1.62),(2.3,.12,.22),'c9302a',b=.03);B.box((0,-.80,1.62),(.42,.10,.34),'ffcf45',b=.03);o=obj(B,"Кресло бабушки");o.parent=STE;put("chair",o)
B=MB();B.cone((0,.4,-4.6),(0,.4,-.02),8.2,9.0,'8a5a34',k=40);B.cone((0,.4,-.02),(0,.4,.0),9.0,9.0,'c98f52',k=40)
for i in range(13):x=-8.4+i*1.4;w_=math.sqrt(max(.1,80-x*x));B.box((x,.4,.03),(1.28,2*w_*.97,.07),q.choice(['c98f52','d9a05c','bd8246']))
for i in range(16):
    a=2*pi*i/16
    if -2.4<a-1.5*pi<.0 and 0:continue
    xx,yy=8.5*cos(a),.4+8.5*sin(a);h=1.5 if sin(a)<-.3 else 2.6;B.box((xx,yy,h/2),(.34,.34,h),'8a5a34',b=.04);B.ball((xx,yy,h+.1),(.27,.27,.22),'ffcf45',sub=2);a2=2*pi*(i+1)/16;h2=1.5 if sin(a2)<-.3 else 2.6;B.cone((xx,yy,h-.25),(8.5*cos(a2),.4+8.5*sin(a2),h2-.25),.09,.09,'c9302a',k=6)
B.box((-4.9,2.6,3.4),(4.6,.25,2.0),'fff6d0',b=.05);[B.box((-4.9+sx*1.9,2.8,1.6),(.22,.22,3.2),'8a5a34') for sx in(-1,1)];o=obj(B,"Рубка");o.parent=STE;t_=text("РУЛЬ",(-4.9,2.44,2.95),1.15,'c9302a',ex=.01);t_.parent=STE;put("deck",o,t_)
RDE=empty("Удочка");LR=70.;B=MB();B.cone((0,1.2,0),(0,-LR*.45,0),.34,.24,'c98a48',k=10,sm=True);B.cone((0,-LR*.45,0),(0,-LR,0),.24,.10,'e0a860',k=10,sm=True);[B.cone((0,-LR*u,0),(0,-LR*u-.5,0),.36-.2*u,.36-.2*u,'8a5a34',k=10) for u in(.1,.28,.5,.75)];B.cone((-.5,-1.0,-.2),(.5,-1.0,-.2),.55,.55,'8d95a3',k=16);B.cone((0,0,-3.2),(0,0,0),.22,.22,'6a4526',k=8);o=obj(B,"Удилище");o.parent=RDE;put("rod",o)
def piemesh(s=1.):
    B=MB();B.cone((0,0,-10.6*s),(0,0,-7.4*s),6.4*s,7.6*s,'d9963f',k=30);B.ball((0,0,-7.4*s),(7.5*s,7.5*s,2.7*s),'e6ab58',sub=4);n=26
    for i in range(n):a=2*pi*i/n;B.ball((7.6*s*cos(a),7.6*s*sin(a),-7.3*s),(1.15*s,1.15*s,1.0*s),'c97f30',sub=2)
    for i in range(-2,3):B.box((i*2.4*s,0,-5.0*s+.18*abs(i)*-s),(.9*s,12.6*s*(1-.06*i*i),.5*s),'c97f30',b=.1*s);B.box((0,i*2.4*s,-4.8*s+.18*abs(i)*-s),(12.6*s*(1-.06*i*i),.9*s,.5*s),'d9963f',b=.1*s)
    [B.ball((sx*3.*s,yy*3.*s,-5.1*s),(1.2*s,1.2*s,.5*s),'c9302a',sub=2) for sx in(-1,1) for yy in(-1,1)];return B
PIE=empty("Пирог на верёвке");LS_=34.;B=piemesh(1.45);B.cone((0,0,0),(0,0,LS_-4),.14,.14,'fff4e0',k=6);[B.cone((0,0,3.),(sx*5.4,yy*5.4,-6.4),.12,.12,'fff4e0',k=5) for sx in(-1,1) for yy in(-1,1)]
for i in range(len(B.v)):x_,y_,z_=B.v[i];B.v[i]=(x_,y_,z_-(LS_-4))
o=obj(B,"Пирог");o.parent=PIE;put("piel",o);B=piemesh(.42);B.cone((0,0,-1.),(0,0,34),.09,.09,'fff4e0',k=5);PG=obj(B,"Пирог у носа");put("pieg",PG)
if "hero" in ACT:
    B=MB();y0=-.72;[B.cone((-.29,y0-a,5.50),(-.29,y0-b,5.50),ra,rb,c,k=16) for a,b,ra,rb,c in((0,.16,.24,.24,'2a2f45'),(.14,1.5,.20,.22,'c9973a'),(1.45,1.62,.27,.27,'8a5a1a'),(1.6,3.0,.25,.28,'e0b050'),(2.95,3.2,.34,.34,'8a5a1a'))];B.cone((-.29,y0-3.19,5.50),(-.29,y0-3.215,5.50),.27,.27,'bfe6ff',k=16);o=obj(B,"Подзорная труба","Реквизит");bonechild(o,ACT["hero"][0],"head");put("scope",o)
B=MB()
def ann(B,r0,r1,z,c,n=64):v=[(r0*cos(2*pi*i/n),r0*sin(2*pi*i/n),z) for i in range(n)]+[(r1*cos(2*pi*i/n),r1*sin(2*pi*i/n),z) for i in range(n)];B.add(v,[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],c)
ann(B,.292,3.2,0,'07070c');ann(B,.274,.294,.001,'c9973a');MSK=obj(B,"Круг трубы","Реквизит");mb=bpy.data.materials.new("Чёрное");mb.use_nodes=True;nt=mb.node_tree;nt.nodes.clear();e1=nt.nodes.new("ShaderNodeEmission");e1.inputs[0].default_value=(0,0,0,1);o1=nt.nodes.new("ShaderNodeOutputMaterial");nt.links.new(e1.outputs[0],o1.inputs[0]);MSK.data.materials.append(mb);[setattr(p_,"material_index",len(MSK.data.materials)-1) for p_ in MSK.data.polygons if p_.center.length>.31];MSK.parent=G.cam;MSK.location=(0,0,-2.);MSK.visible_shadow=False;put("mask",MSK)
# ================================================================ двор на хвосте
B=MB();N=40;B.add([(13*cos(2*pi*i/N),13*sin(2*pi*i/N),0) for i in range(N)],[tuple(range(N))],'82c860');v=[(13*cos(2*pi*i/N),13*sin(2*pi*i/N),0) for i in range(N)]+[(7*cos(2*pi*i/N),7*sin(2*pi*i/N),-5) for i in range(N)];B.add(v,[(i,i+N,(i+1)%N+N,(i+1)%N) for i in range(N)],'9a6a3c')
for i in range(70):a=2*pi*i/70;B.cone((12.9*cos(a),12.9*sin(a),0),(13.3*cos(a),13.3*sin(a),-q.uniform(.7,2.)),.5,.05,q.choice(['5fae45','74c456','8ad468']),k=5)
for i in range(44):
    a=2*pi*i/44
    if abs(a-1.5*pi)<.20:continue
    B.box((11.6*cos(a),11.6*sin(a),.95),(.62,.18,1.9),'ffffff',r=(0,0,a+pi/2),b=.05);B.box((11.6*cos(a),11.6*sin(a),1.1),(1.7,.12,.22),'ffffff',r=(0,0,a+pi/2))
[B.box((q.uniform(-.8,.8),-11+i*1.3,.04),(1.6,1.1,.08),q.choice(['d8c79c','e2d3ac'])) for i in range(6)];P=[(0,9,-4),(0,20,-13),(0,34,-16),(0,60,-6)];[B.cone(a,b_,8.5,9.5,'dd6684',k=14,sm=True) for a,b_ in zip(P,P[1:])]
for i in range(130):u=q.uniform(0,2.95);j=int(u);p=Vector(P[j]).lerp(Vector(P[j+1]),u-j);a=q.uniform(0,2*pi);n_=Vector((cos(a),0,sin(a)));B.cone(tuple(p+n_*7.5),tuple(p+n_*11+Vector((0,-6,0))),1.6,.05,q.choice(['dd6684','f594a8','ffc6d0','a83a5e']),k=5)
put("yd",obj(B,"Двор"),inst(hv[1],(0,2.5,0),0,1.,n="Дом"),inst(tree,(8.2,1.,0),0,.9,n="Дерево"),*[inst(FLW[i%4],(-8.6+i*1.1,-7.4+.5*(i%2),0),i,1.1,n="Цветы") for i in range(4)]);B=MB();x,y=5.6,-6.9;[B.cone((x+a,y,0),(x+a,y,3.2),.14,.14,'8a5a34',k=8) for a in(-1.7,1.7)];B.box((x,y-.12,4.0),(5.4,.28,3.0),'fffaf0',b=.07);B.box((x,y-.10,4.0),(5.7,.2,3.3),'c9302a',b=.07);put("yd",obj(B,"Табличка"),text("САМЫЙ",(x,y-.32,4.55),.88,'2a2f45',ex=.01),text("ДЕШЁВЫЙ",(x,y-.32,3.12),.96,'c9302a',ex=.01))
# ================================================================ номера, экран робота
CNT=[]
for i,(w,s_,x,y) in enumerate(ROW[1:]):t_=text(str(i+1),(x,y-1.9*s_,(8.35 if i<6 else 4.2)*s_),(1.9 if i<6 else 1.2)*s_,'fff04a',ex=.03*s_,emit=1.2);t_.visible_shadow=False;put(f"cnt{i}",t_);CNT.append(t_)
if "rob" in ACT:
    C1,Y1='8ff8ff','ffe14a';RO=ACT["rob"][0];DR_=DIM["rob"];SCR=RBT.screens(RO,DR_,{"play":[("МУЗЫКА",.34,-.36,Y1)],"note":[("ПЛЯШЕМ",.34,-.36,Y1)]},put,text,obj,bonechild);cz=DR_["hipz"]+DR_["neck"]+.97;cx=-.20
    def scrshape(k,pts,c):B=MB();faces.poly(B,pts,-.713,c,1);o=obj(B,"Значок "+k,"Реквизит");bonechild(o,RO,"head");o.visible_shadow=False;SCR[k].append(o);put("scr:"+k,o)
    scrshape("play",[(cx-.24,cz+.42),(cx-.24,cz-.08),(cx+.26,cz+.17)],C1);[scrshape("note",[(cx-.52+.19*i,cz+.42*h),(cx-.52+.19*i,cz-.06),(cx-.40+.19*i,cz-.06),(cx-.40+.19*i,cz+.42*h)],C1) for i,h in enumerate((.5,.95,.7,1.,.45,.8))];RFACE=ACT["rob"][1][1]
# ================================================================ маленькая круглая Земля
B=MB();B.ball((0,0,0),(PR,PR,PR),'4a9fe0',sub=6);no=random.Random(3);DIRS=[(Vector((no.uniform(-1,1),no.uniform(-1,1),no.uniform(-1,1))).normalized(),no.uniform(.30,.62)) for _ in range(13)]
for fi,f in enumerate(B.f):
    c_=sum((Vector(B.v[i]) for i in f),Vector())/len(f);d_=c_.normalized();w=max(1-(d_-p).length/R_ for p,R_ in DIRS)+.05*sin(d_.x*19)+.05*sin(d_.y*23+1)+.05*sin(d_.z*21+2);a=abs(d_.x)
    if a<.115:B.c[fi]='b48748' if a<.085 else 'a47a40'
    elif a<.20:B.c[fi]='cdbb55'
    elif d_.x>.93 or d_.x<-.93:B.c[fi]='f4fbff'
    elif w>.12:B.c[fi]='7cc458' if w>.24 else 'a9c860'
    elif w>.05:B.c[fi]='e6d08a'
put("planet",obj(B,"Земля"));B=MB();SPH=lambda a,x,R_:(x,-R_*sin(a)*math.sqrt(max(0,1-(x/PR)**2)),R_*cos(a)*math.sqrt(max(0,1-(x/PR)**2)))
for i in range(90):
    a=no.uniform(0,2*pi);x=no.choice([-1,1])*no.uniform(5.4,24);p=Vector(SPH(a,x,PR));n_=p.normalized();s_=no.uniform(.8,1.7)
    if max(1-(n_-pp).length/R_ for pp,R_ in DIRS)<.10 and abs(x)>7:continue
    B.cone(tuple(p-n_*.3),tuple(p+n_*s_*.9),.22*s_,.16*s_,'6a4526',k=5);B.ball(tuple(p+n_*s_*1.7),(s_*.95,)*3,no.choice(['3f8f3a','57a846','6fbf4a','2f7a3e']),sub=1,sm=False)
for i in range(16):
    a=2*pi*i/16+.2;x=(-1)**i*no.uniform(6.,8.5);p=Vector(SPH(a,x,PR));n_=p.normalized();b=MB();[GT.mh(b,j*2.1-2.1,0,0,0,1.5,1.4,2.0+.5*(j%2),no.choice(GT.WALL),no.choice(GT.ROOF),None,True) for j in range(3)];R_=n_.to_track_quat('Z','Y').to_matrix();GT.merge(B,b,lambda v_:tuple(p+R_@Vector(v_)))
for i in range(8):a=no.uniform(0,2*pi);x=no.choice([-1,1])*no.uniform(12,26);p=Vector(SPH(a,x,PR));n_=p.normalized();B.cone(tuple(p-n_*.5),tuple(p+n_*no.uniform(3,5.5)),no.uniform(1.8,3.),.1,'a89c86',k=7);
put("planet",obj(B,"Земля мелочи"));B=MB()
for i in range(15):
    a=no.uniform(0,2*pi);x=no.choice([-1,1])*no.uniform(14,30);n_=Vector(SPH(a,x,PR)).normalized();p=n_*(PR+no.uniform(5,8));t1=n_.cross(Vector((1,0,.2))).normalized()
    for j in range(5):B.ball(tuple(p+t1*(j-2)*1.7),(1.7-.25*abs(j-2),)*3,'ffffff',sub=2)
CLP=obj(B,"Облака Земли");CLP.visible_shadow=False;put("planet",CLP);stars("planet",(0,0,0),260,5,1500,-1.35,pi,(1.6,2.2,3.0,4.4))
# ================================================================ пыль
DS=MB();[DS.ball((.9*cos(i*.63),.9*sin(i*.63),0),(.45,.45,.34),'e2cf9c',sub=2) for i in range(10)];DS.ball((0,0,.2),(.7,.7,.4),'ecdcb0',sub=2);dme=mesh(DS,"Пыль");DUS=[[inst(dme,(0,0,0),i*.7,1.,"Реквизит","Пыль") for i in range(12)] for _ in range(4)];[put(f"dust{j}",L) for j,L in enumerate(DUS)];HIT=[[inst(dme,(0,0,0),i*.7,1.,"Реквизит","Пыль") for i in range(12)] for _ in range(7)];[put(f"hit{j}",L) for j,L in enumerate(HIT)];STL=[inst(dme,(0,0,0),i*.7,1.,"Реквизит","Пыль") for i in range(18)];put("settle",STL)
noshadow("Пыль")
# ================================================================ планы
def bpos(x,who,b):
    a=x.pres[who];L=np.array(a["loc"],float);rz=np.radians(np.array(a["rz"],float));P=np.array([p[b][0] for p in a["poses"]],float)*(a["sc"] if np.isscalar(a["sc"]) else 1);return np.stack([L[:,0]+P[:,0]*np.cos(rz)-P[:,1]*np.sin(rz),L[:,1]+P[:,0]*np.sin(rz)+P[:,1]*np.cos(rz),L[:,2]+P[:,2]],1)
bnv=lambda t,a=.55,ph=0.:a*np.abs(np.sin(pi*(t+ph)/.465))
ALL=[k for k in GR]
def hook(q,x):
    f0,n,fr,u,t=x.f0,x.n,x.fr,x.u,x.t;st=q["set"];D=q["dur"];nm=q["name"];g=lambda k,d=None:q.get(k) if q.get(k) is not None else d;T=q["t"]+t;ar=lambda v:np.array(v,float) if isinstance(v,(list,tuple)) else np.full(n,float(v));on=set()
    if st!="sp":on|={"gr","cls"}
    if st=="pl":on|={"pl"}
    if g("frow"):on|={"frow"}
    if st=="yd":on|={"yd"}
    if g("crowd"):on|={q["crowd"]}
    if "nash" in x.pres and st=="g":on|={"ppl"}
    if "courier" in x.pres:on|={"cape"}
    if "brb" in x.pres:on|={"scis"}
    for k in("rail","soup","barb","snip","beds","board","two","bags","scope","mask","wallf","planet","pieg","settle","band","debris"):
        if g(k):on|={k}
    if g("seat"):on|={"rod","piel","deck"}|({"chair"} if q["seat"]==1 else set())
    for k in ALL:
        if k.startswith("scr:") or k[:3]=="sch" or k in("chunk",) or k[:3] in("cnt","hit") or k[:4]=="dust":continue
        vis(GR[k],f0,k in on)
    # экран робота
    if "rob" in ACT:
        for k in SCR:vis(SCR[k],f0,False)
        if "rob" in x.pres:
            for i,(t0,k) in enumerate(g("scr",((0,"face"),))):f=f0+int(round(t0*30));vis([RFACE],f,k=="face");[vis(SCR[j],f,j==k) for j in SCR]
    # степь: масштаб, высота, бег назад
    if st!="sp":
        s_=1. if st in("g",) else 5.;[key(SG,"scale",i,[f0],[s_]) for i in range(3)];key(SG,"location",2,[f0],[{"g":0.,"hd":0.,"pl":GZ,"yd":-150.}[st] if g("gz") is None else q["gz"]])
        v=g("v",75.);sp=np.full(n,float(v)) if not isinstance(v,(list,tuple)) else v[0]*(1-sm((t-v[1])/(v[2]-v[1])));off=np.cumsum(sp)/30+q["t"]*60
        for k,e in enumerate(STR):
            y=((k*LS+off)%(NS*LS))-NS*LS/2;key(e,"location",1,fr,y)
    # пыль из-под ног
    for j,L in enumerate(DUS):
        P=(g("dust") or ())[j:j+1];vis(L,f0,bool(P))
        for x0,y0,s_ in P:
            for i,o in enumerate(L):
                sd=-1 if i%2 else 1;p=((T/.70+i/12)%1);qx=.55*s_*sd+(.25+.9*p)*s_*.5*sin(i*2.4);k=s_*(.16+.50*p)*np.clip((1-p)*3.2,0.0002,1)*np.minimum(1,p*9+.05);key3(o,"location",fr,np.stack([x0+qx+0*t,y0+s_*(.35+3.4*p),s_*(.08+.62*p*(1+.3*sin(i)))],1));[key(o,"scale",c,fr,np.maximum(.0002,k*(1,1,.8)[c])) for c in range(3)]
    for j,L in enumerate(HIT):
        P=(g("hit") or ())[j:j+1];vis(L,f0,bool(P))
        for x0,y0,T0,s_ in P:
            for i,o in enumerate(L):a=2*pi*i/len(L);tt=np.maximum(0,t-T0-.01*(i%3));R_=s_*(1.0+2.1*(1-np.exp(-3.2*tt)));k=np.where(t<T0,.0002,s_*(.35+.55*np.minimum(1,tt*3))*np.clip(1.5-tt*1.1,.0002,1));key3(o,"location",fr,np.stack([x0+R_*cos(a),y0+R_*.7*sin(a),s_*(.25+.7*tt)],1));[key(o,"scale",c,fr,k*(1,1,.8)[c]) for c in range(3)]
    if g("settle"):
        for i,o in enumerate(STL):a=i*2.4;R_=26+11*(i%7);k=(13+3*(i%4))*np.clip(1.15-t/max(.1,D)*1.1,.02,1);key3(o,"location",fr,np.stack([R_*cos(a)+0*t,40+R_*1.3*sin(a)+0*t,4+3*(i%3)-2*t],1));[key(o,"scale",c,fr,k*(1,1,.6)[c]) for c in range(3)]
    key(HOPS,"location",2,fr,bnv(t,.5))
    if g("soup"):key(SPE,"location",2,fr,bnv(t))
    if g("beds"):[key(e,"location",2,fr,bnv(t,.62,ph)) for e,ph in zip(BDS,(0,.1))]
    if g("barb"):key(CHR,"location",2,fr,[max(0,p[2]-.55) for p in x.pres["courier"]["loc"]])
    if g("snip"):[pixanim(L,fr,t,[t0+.02*i for i in range(len(L))],2.4,.9,1.0,3+j) for j,(L,t0) in enumerate(zip(SNP,q["snip"]))]
    if g("debris"):pixanim(DBR,fr,t,[q["debris"]+.01*(i%8) for i in range(len(DBR))],9.,1.0,3.2,5)
    # школа
    for k in("schw","schr","schg"):vis(GR[k],f0,False)
    vis(GR.get("chunk",[]),f0,False);sc_=g("sch")
    if sc_:
        k=sc_[0]
        if k=="whole":
            f=f0+int(round(sc_[1]*30));key3(SCE["whole"],"location",[f0],np.array([[0,34,0.]]));key3(SCE["rest"],"location",[f0],np.array([[0,34,0.]]));vis(GR["schw"],f0,True);vis(GR["schw"],f,False);vis(GR["schr"],f,True);vis(GR["chunk"],f,True)
        if k=="rest":key3(SCE["rest"],"location",[f0],np.array([[2.5,15,0.]]));vis(GR["schr"],f0,True)
        if k=="give":
            H=bpos(x,"wolf","hdR");t1=sc_[1];z=np.where(t<t1,np.maximum(0,H[:,2]-40),.5*np.exp(-6*(t-t1))*np.abs(np.sin((t-t1)*16)));xx=np.where(t<t1,H[:,0],np.interp(t1,t,H[:,0]));yy=np.where(t<t1,H[:,1]-4,np.interp(t1,t,H[:,1])-4);key3(SCE["give"],"location",fr,np.stack([xx,yy,z],1));key(SCE["give"],"rotation_euler",1,fr,.07*np.clip(1-(t/t1),0,1)*np.sin(t*7)+.035);vis(GR["schg"],f0,True)
        if k=="back":key3(SCE["give"],"location",[f0],np.array([[1.5,17,0.]]));key(SCE["give"],"rotation_euler",1,[f0],[.035]);vis(GR["schg"],f0,True)
    # счёт
    for i in range(7):vis(GR[f"cnt{i}"],f0,False)
    if g("count") is not None:[vis(GR[f"cnt{i}"],f0+int(round((q["count"]+.19*i)*30)),True) for i in range(7)]
    # руль: кресло, удочка, пирог
    if g("seat"):
        L=np.array(x.pres["gran"]["loc"],float);key3(STE,"location",fr,L)
        am,per=q["pie"];yaw=np.radians(am)*np.sin(t*2*pi/(per or 1.3)) if am else .05*np.sin(t*5);pit=np.full(n,.10)+.03*np.sin(T*2*pi/.465)
        if g("pull"):pit=pit+1.75*sm((t-q["pull"])/.34)-.10*np.sin(np.clip((t-q["pull"]-.34)*14,0,9))*np.exp(-4*np.maximum(0,t-q["pull"]-.34))
        off=5.2 if q["seat"]==2 else 1.75;B0=L+np.array([off,-1.6,3.0]);key3(RDE,"location",fr,B0);key(RDE,"rotation_euler",2,fr,yaw);key(RDE,"rotation_euler",0,fr,-pit);tip=B0+np.stack([LR*np.cos(pit)*np.sin(yaw),-LR*np.cos(pit)*np.cos(yaw),LR*np.sin(pit)],1);key3(PIE,"location",fr,tip);key(PIE,"rotation_euler",1,fr,-.9*np.gradient(yaw)*30*.22+.10*np.sin(T*6));key(PIE,"rotation_euler",0,fr,.13*np.sin(T*2*pi/.93)-(1.15*np.sin(np.clip((t-g("pull",99))/.5,0,1)*pi) if g("pull") else 0))
    if g("pieg"):
        H=bpos(x,"nash","head");w=sm((t-.30)/.35);key3(PG,"location",fr,H+np.stack([0*t+1.*np.sin(t*5),-30+13*w,4+2*np.sin(t*7)*(1-w)+3*w],1));key(PG,"rotation_euler",0,fr,.35*np.sin(t*7)*np.exp(-2*t))
    if g("planet"):key(CLP,"rotation_euler",0,fr,.10*T)
play(hook)
save("Town-E13",12,.5)
