"""«В этом городе» 18 «Под кроватью»: спальни, мир под кроватью, дом в разрезе, роддом, стол Тимки, особняк мэра, комната бабушки, детство папы, улица, кровать зрителя → Town-E18.blend"""
import sys
sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep18")
from kit import *
from world import *
import models as M,beasts as X_,anim_io as AIO
SH=init("/home/claude/ep18",18);r=random.Random(18);q=random.Random(5)
hv,hn=houses();tree,pine,GRS,FLW=greens();DIM=G.E["DIM"];rad=math.radians
K_=lambda S:(lambda n,c,D:X_.beast(n,c,D,S))
ACT=cast_all(dict(tap=K_(X_.TAP),hom=K_(X_.HOM),bor=K_(X_.BOR),zel=K_(X_.ZEL),kos=K_(X_.KOS),bob=K_(X_.BOB)));camera();G.cam.data.clip_end=2600;G.cam.data.clip_start=.15;sky(("night","day"))
exec(open("/home/claude/ep18/beats.py").read())
LMP={}                                                                        # лампы наборов: имя → [(объект, энергия, метка)]
def lp(g,tag,kind,n,loc,e,c,**k):o=light(kind,n,loc,e,c,**k);put(g,o);LMP.setdefault(g,[]).append((o,e,tag));return o
def eyes_(B,x,y,z,s,c='fff6c8',look=(0,0),m=1,gap=1.25):
    for sx in(-1,1):B.ball((x+sx*s*gap,y,z),(s*.86,s*.30,s),c,sub=3,m=m);B.ball((x+sx*s*gap+look[0]*s*.3,y-s*.28,z+look[1]*s*.3),(s*.40,s*.10,s*.46),'140a1c',sub=2)
def fluff(B,p,R_,cols,n=60,L=.5,seed=1,w=None):
    r_=random.Random(seed);B.ball(p,(R_*.92,R_*.86,R_*.86),cols[0],w,3)
    for i in range(n):
        a,e=r_.uniform(0,2*pi),r_.uniform(-.7,1.5);d=Vector((cos(a)*cos(e),sin(a)*cos(e),sin(e)));P=Vector(p)+d*R_*.8;B.cone(tuple(P),tuple(P+d*R_*L+Vector((0,0,-R_*.08))),R_*.17,.004,r_.choice(cols),w,k=4)
# ================================================================ спальня
def bedroom(g,X,c1,c2,qu,rug,wood='8a5a34',extra=None):
    B=MB();B.box((X,9.4,8.4),(31,.6,18),c1);[B.box((X-14+i*2,9.07,8.4),(.8,.06,18),c2) for i in range(15)];B.box((X,8.95,.6),(31,.5,1.2),'fff2dc',b=.05)
    for sx in(-1,1):B.box((X+sx*14.8,-2,8.4),(.6,24,18),c1);B.box((X+sx*14.4,-2,.6),(.4,24,1.2),'fff2dc',b=.04)
    for i in range(16):B.box((X-14.4+i*1.92,-7,-.13),(1.88,34,.26),['b98252','ad7848','c18a5a'][i%3],b=.03)
    B.box((X,-7,16.6),(31,34,.4),'e8e0ee') if False else None
    B.ball((X-.2,-4.6,.0),(8.2,4.8,.16),rug[0],sub=4);B.ball((X-.2,-4.6,.03),(6.8,3.8,.18),rug[1],sub=4);B.ball((X-.2,-4.6,.06),(5.2,2.8,.19),rug[0],sub=4)
    put(g,obj(B,"Комната "+g))
    # кровать
    B=MB()
    for x in(X-7.0,X+4.1):
        for y in(3.3,7.9):B.box((x,y,1.6),(.7,.7,3.2),wood,b=.08)
    B.box((X-7.2,5.6,4.2),(.6,5.5,5.4),wood,b=.16);B.ball((X-7.2,5.6,6.9),(.32,2.4,1.0),wood,sub=3);B.box((X-6.86,5.6,4.9),(.12,4.2,3.2),'a8703f',b=.06);B.box((X+4.3,5.6,3.4),(.55,5.5,3.2),wood,b=.14)
    B.box((X-1.5,3.05,2.75),(11.0,.4,1.05),wood,b=.08);B.box((X-1.5,8.1,2.75),(11.0,.4,1.05),wood,b=.08);B.box((X-1.5,8.3,1.15),(11.2,.1,2.3),'1c1838');B.box((X-1.5,5.6,2.42),(10.8,4.8,.14),'2a2040')
    put(g,obj(B,"Кровать "+g))
    B=MB();B.box((X-1.5,5.6,3.4),(10.9,4.75,1.0),'f2ead8',b=.24);B.box((X-5.7,5.6,4.25),(2.1,3.7,.85),'ffffff',b=.32)                            # матрас, подушка
    put(g+"m",obj(B,"Матрас "+g));B=MB();B.box((X+.0,5.6,4.18),(7.7,5.05,.95),qu[0],b=.28)
    for i in range(6):
        for j in range(4):B.box((X-3.25+i*1.28,3.82+j*1.20,4.63),(1.18,1.10,.16),qu[(i*2+j)%len(qu)],b=.05)
    for i in range(6):B.box((X-3.25+i*1.28,3.02,3.55),(1.20,.14,1.75),qu[(i*3+1)%len(qu)],b=.05)                                                    # свисающий край
    put(g+"m",obj(B,"Одеяло "+g))
    rz_=rad(58);fx_,fy_=sin(rz_),-cos(rz_);B=MB();cx,cy=X-4.9+fx_*.80,5.7+fy_*.80;B.box((cx,cy,5.35),(2.75,.42,2.5),qu[1%len(qu)],r=(0,0,rz_),b=.18);B.box((cx-fx_*.02,cy-fy_*.02,6.52),(2.80,.50,.34),'fff6e6',r=(0,0,rz_),b=.13)
    put(g+"q",obj(B,"Одеяло на груди "+g))
    # тумбочка, ночник, окно, шторы, полка
    B=MB();B.box((X-10.2,6.6,1.7),(3.2,3.2,3.4),'c98a52',b=.10);B.box((X-10.2,4.95,2.3),(2.5,.14,1.1),'e0a468',b=.05);B.ball((X-10.2,4.82,2.3),(.14,.12,.14),'fff0c0',sub=2);B.cone((X-10.2,6.3,3.4),(X-10.2,6.3,4.4),.42,.30,'fff6e6',k=14)
    B.box((X-2.4,8.3,11.6),(8.4,1.5,.26),wood,b=.05)
    for i in range(7):B.box((X-5.9+i*.58,8.35,12.5+.08*(i%3)),(.46,1.0,1.6+.16*(i%3)),['e8463c','3f8fd8','ffcf45','4fb56a','8a5ac8','ff8a3a','f2f0e8'][i],b=.03)
    B.ball((X-1.1,8.2,12.35),(.62,.62,.62),'ff6a5a',sub=3);B.cone((X+.7,8.2,11.8),(X+.7,8.2,13.3),.44,.40,'f2f4fa',k=14);B.cone((X+.7,8.2,13.3),(X+.7,8.2,14.1),.42,.03,'e8463c',k=14);[B.cone((X+.7+.4*cos(a),8.2+.4*sin(a),11.8),(X+.7+.75*cos(a),8.2+.75*sin(a),11.75),.16,.10,'e8463c',k=5) for a in(-2.6,-.5,1.6)]
    wx=X+8.9;B.box((wx,8.95,9.3),(6.2,.4,7.4),'fff6e6',b=.08);B.box((wx,8.72,9.3),(5.4,.10,6.6),'1b2a66');B.box((wx,8.60,9.3),(.20,.12,6.6),'fff6e6');B.box((wx,8.60,9.3),(5.4,.12,.20),'fff6e6')
    for sx in(-1,1):[B.box((wx+sx*(3.3+.30*i),8.45-.12*(i%2),9.0),(.40,.34,9.0),qu[2%len(qu)],b=.10) for i in range(4)]
    B.cone((wx-4.9,8.3,13.7),(wx+4.9,8.3,13.7),.13,.13,wood,k=8);put(g,obj(B,"Мебель "+g))
    B=MB();B.ball((X-10.2,6.3,4.75),(1.05,1.05,.62),'ffb84a',sub=3,m=1);B.ball((wx+1.2,8.62,11.0),(.92,.05,.92),'fff4cc',sub=4,m=1);[B.ball((wx+q.uniform(-2.4,2.4),8.64,q.uniform(6.3,12.3)),(.07,.03,.07),'ffffff',sub=1,m=1) for _ in range(16)];put(g,obj(B,"Огни "+g))
    if extra:extra(B)
    lp(g,"warm","POINT","Ночник "+g,(X-9.6,3.6,6.8),620,(1,.74,.42),size=1.4);lp(g,"key","POINT","Тёплый ключ "+g,(X-8,-17,12),5200,(1,.86,.70),size=6.);lp(g,"fill","POINT","Холодная заливка "+g,(X+11,-13,12),3600,(.60,.70,1),size=6.);lp(g,"moon","POINT","Луна из окна "+g,(X+8.4,5.4,10.5),900,(.55,.68,1),size=2.)
    lp(g+"sp","spot","SPOT","Пятно на танцующих "+g,(X-1.5,-19,16),15000,(1,.94,.84),size=1.5,spot=.72,blend=.7,at=(X,-5.4,2.6))
bedroom("rm",RM,'6f86c8','7d94d4',('e8584a','ffcf5a','5fb8a8','f7efe0','5f8fe0'),('f0a848','fff0c8'))
bedroom("r2",R2,'7aa88a','88b698',('3f5fa8','f2f0e8','5f86d0','2f4a86'),('4a6ab8','e8ecf8'),wood='6a4a34')
B=MB();x=R2+3.6;B.box((x,9.0,8.3),(.5,.3,.5),'6a4a34');B.cone((x,8.4,8.05),(x,8.4,8.45),.86,.92,'22357c',k=20);B.cone((x,8.4,8.45),(x,8.4,8.85),1.0,.86,'22357c',k=20);B.box((x,7.55,8.05),(1.2,.5,.12),'14141c',b=.03);B.ball((x,7.62,8.5),(.20,.10,.22),'ffcf45',sub=2);put("r2",obj(B,"Фуражка на крючке"))
# календарь, печенье, глаза под кроватью, продавленный матрас
B=MB();x,z=RM+2.6,8.3;B.box((x,9.0,z),(3.3,.12,3.7),'fffdf4',b=.04);B.box((x,8.9,z+1.45),(3.3,.12,.8),'e8463c',b=.04);[B.box((x-1.05+i*.70,8.92,z+.65-j*.62),(.56,.05,.48),'e6ecf8',b=.02) for i in range(4) for j in range(4)];put("cal",obj(B,"Календарь"),text("НОЧИ",(x,8.82,z+1.45),.58,'ffffff',ex=.01));CRS=[]
for i in range(3):e=empty("Крестик",(x-1.05+i*.70,8.80,z+.65));B=MB();[B.box((0,0,0),(.12,.05,.62),'e8263a',r=(0,sx*pi/4,0),b=.02) for sx in(-1,1)];o=obj(B,"Крест в календаре");o.parent=e;put("cal",o);CRS.append(e)
B=MB();x,y=RM+3.4,-.2;B.cone((x,y,.06),(x,y,.16),1.0,1.25,'ffffff',k=24);[(B.cone((x+.45*cos(a),y+.45*sin(a),.18+.04*i),(x+.45*cos(a),y+.45*sin(a),.34+.04*i),.42,.40,'d89a50',k=12),[B.ball((x+.45*cos(a)+.2*cos(b),y+.45*sin(a)+.2*sin(b),.36+.04*i),(.06,.06,.04),'5a3218',sub=1) for b in(0,2,4)]) for i,a in enumerate((.3,2.2,4.3))];B.cone((x+1.9,y+.2,.05),(x+1.9,y+.2,1.1),.36,.42,'fdfcf6',k=16);put("cookie",obj(B,"Печенье и молоко"))
EYP=[]
for i,(x,y,z,s) in enumerate(((RM-.6,3.9,1.18,.62),)):e=empty("Глаза под кроватью",(x,y,z));B=MB();eyes_(B,0,0,0,s,'fff2a8');o=obj(B,"Глаза под кроватью","Реквизит");o.parent=e;o.visible_shadow=False;put("eyes",o);EYP.append(e)
def sagz(x,y):return 3.9-1.15*math.exp(-((x-RM+1.2)**2/9.+(y-5.4)**2/5.))
B=MB();nx,ny=34,16;V=[(RM-6.9+10.8*i/nx,3.2+4.8*j/ny,sagz(RM-6.9+10.8*i/nx,3.2+4.8*j/ny)) for j in range(ny+1) for i in range(nx+1)];CQ=('e8584a','ffcf5a','5fb8a8','f7efe0','5f8fe0')
for j in range(ny):
    for i in range(nx):a=j*(nx+1)+i;x_=V[a][0];B.add([V[a],V[a+1],V[a+nx+2],V[a+nx+1]],[(0,1,2,3)],'f2ead8' if x_<RM-3.9 else CQ[(int((x_-RM+4)/1.35)*2+int(j/4))%5],sm=True)
for i in range(nx):x0,x1=V[i][0],V[i+1][0];B.add([(x0,3.05,2.55),(x1,3.05,2.55),(x1,3.05,V[i+1][2]+.02),(x0,3.05,V[i][2]+.02)],[(0,1,2,3)],'f2ead8' if x0<RM-3.9 else CQ[(int((x0-RM+4)/1.35)*3+1)%5])
B.box((RM-5.9,6.0,4.2),(1.9,3.4,.85),'ffffff',b=.30,r=(0,.16,0));B.ball((RM-1.2,5.3,2.25),(2.7,1.9,.95),'e6dcc6',sub=4);put("sag",obj(B,"Продавленный матрас"))
# ================================================================ мир под кроватью
X=UB;B=MB()
for i in range(18):B.box((X-15.3+i*1.8,-6,-.13),(1.76,40,.26),['a87446','9c6a3e','b27c4c'][i%3],b=.03)
B.box((X,9.2,4),(34,.6,9),'5f76b8');[B.box((X-15+i*2.6,8.87,4),(1.0,.06,9),'6c83c6') for i in range(12)];B.box((X,8.75,.9),(34,.5,1.8),'f4e6cc',b=.08);B.box((X+11.0,-2,4),(.6,24,9),'566cac');B.box((X+10.6,-2,.9),(.4,24,1.8),'f4e6cc',b=.06)
for x in(X-9.6,X+8.9):
    for y in(1.6,8.0):B.box((x,y,2.9),(1.1,1.1,5.8),'8a5a34',b=.10)
for i in range(14):B.box((X-8.6+i*1.42,4.9,UZ+.16),(1.05,8.0,.30),['c08a52','b47e48','ca945c'][i%3],b=.05)
B.box((X-.3,1.0,UZ+.75),(20.0,.6,1.5),'8a5a34',b=.10);[B.box((X-9.3+i*1.55,.62,UZ+.45),(1.45,.16,2.3),CQ[(i*3+1)%5],b=.07) for i in range(13)]
put("ub",obj(B,"Под кроватью"));B=MB();[B.box((X-9.8+i*.62,4.9,UZ+1.15),(.60,8.2,1.4),'e9eefb' if i%2 else '7f9fe0') for i in range(32)];put("ub",obj(B,"Матрас снизу"))
SPR=[];
for i,(x,y) in enumerate(((X+.9,3.3),(X+2.32,5.4),(X+3.74,3.5),(X+5.2,5.6),(X-1.9,5.2),(X+2.4,2.4))):
    e=empty("Пружина",(x,y,UZ+.5));B=MB();n=46;P=[(.36*cos(i_*.62),.36*sin(i_*.62),-1.55*i_/n) for i_ in range(n+1)];[B.cone(P[k],P[k+1],.055,.055,'b8c0cc',k=5,sm=True) for k in range(n)];B.cone((0,0,-1.55),(0,0,-1.62),.40,.40,'9aa4b4',k=14);o=obj(B,"Пружина");o.parent=e;put("ub",o);SPR.append(e)
BUL=empty("Прогиб матраса",(X+2.6,4.4,UZ+2.5));B=MB();n=36;m=14
V=[(3.3*sin(pi*.5*j/m)*cos(2*pi*i/n),2.7*sin(pi*.5*j/m)*sin(2*pi*i/n),-1.75*cos(pi*.5*j/m)) for j in range(m+1) for i in range(n)]
[B.add([V[j*n+i],V[(j+1)*n+i],V[(j+1)*n+(i+1)%n],V[j*n+(i+1)%n]],[(0,1,2,3)],'e9eefb' if int((V[j*n+i][0]+9)/.62)%2 else '7f9fe0',sm=True) for j in range(m) for i in range(n)];o=obj(B,"Прогиб");o.parent=BUL;put("bul",o)
B=MB()                                                                          # игрушки и пыль
B.ball((X-6.4,6.2,.95),(.95,.95,.95),'e8463c',sub=3);[B.cone((X-6.4+.97*cos(a),6.2+.97*sin(a),.95),(X-6.4+.97*cos(a+.26),6.2+.97*sin(a+.26),.95),.09,.09,'ffffff',k=6) for a in np.arange(0,2*pi,.26)]
B.cone((X-3.0,7.2,.25),(X-1.4,7.5,.25),.30,.30,'4fb56a',k=10);B.ball((X-1.4,7.5,.25),(.34,.34,.30),'4fb56a',sub=2);B.cone((X-3.0,7.2,.25),(X-3.2,6.4,.25),.30,.22,'ffffff',k=10);[B.cone((X-2.8+i*.4,7.24,.25),(X-2.6+i*.4,7.28,.25),.315,.315,'ffcf45',k=10) for i in range(3)]
for x,y,c,rz_ in((X-7.6,3.4,'3f8fd8',.4),(X-7.0,2.6,'ffcf45',-.3),(X+8.0,2.4,'e8463c',.9)):B.box((x,y,.28),(.95,.55,.45),c,r=(0,0,rz_),b=.04);[B.cone((x+(u*cos(rz_)-w*sin(rz_)),y+(u*sin(rz_)+w*cos(rz_)),.5),(x+(u*cos(rz_)-w*sin(rz_)),y+(u*sin(rz_)+w*cos(rz_)),.62),.11,.11,c,k=10) for u in(-.24,.24) for w in(-.13,.13)]
B.cone((X-4.8,3.1,.14),(X-3.2,2.5,.14),.13,.13,'8a5ac8',k=6);B.cone((X-3.2,2.5,.14),(X-2.9,2.38,.14),.12,.01,'f4d8b0',k=6);put("ub",obj(B,"Забытые вещи"));B=MB()
for i,(x,y,s) in enumerate(((X-4.6,6.6,.62),(X+7.7,6.9,.70),(X-8.3,5.6,.50),(X+8.4,4.2,.42),(X-.4,8.0,.55),(X+3.2,8.1,.46))):fluff(B,(x,y,s*.75),s,('9a94a8','b4aec0','c8c2d2','8a8498'),46,.42,i+3);eyes_(B,x,y-s*.86,s*.95,s*.17,'ffffff',(0,0),0)
put("ub",obj(B,"Пыльные клубки"))
B=MB();B.box((X,-24.4,8),(40,.6,20),'6f86c8');[B.box((X-18+i*2.4,-24.05,8),(1.0,.06,20),'7d94d4') for i in range(16)];B.box((X-3,-24.0,9.5),(6.4,.3,7.4),'fff6e6');B.box((X-3,-23.8,9.5),(5.6,.1,6.6),'8fb0ff',m=1);B.box((X-3,-23.7,9.5),(.2,.1,6.6),'fff6e6');B.box((X-3,-23.7,9.5),(5.6,.1,.2),'fff6e6');B.box((X+7,-23,3),(5,2,6),'c98a52',b=.1);put("ub",obj(B,"Комната снаружи"))
lp("ub","moon","POINT","Лунный свет снаружи",(X-7,-13,8.5),2300,(.58,.70,1),size=4.);lp("ub","fill","POINT","Отсвет пола",(X+3,-9,2.6),520,(.80,.80,1),size=4.);lp("ub","in","POINT","Мягко внутри",(X+1.0,-1.8,3.4),190,(1,.86,.72),size=2.)
lp("to1","t","SPOT","Фонарик снаружи",(X-2.6,-4.2,1.5),5200,(1,.92,.74),size=.2,spot=.95,blend=.5,at=(X+3.2,5,2.4));lp("to2","t","SPOT","Фонарик в угол",(X-2.6,-5.0,3.0),5600,(1,.93,.76),size=.25,spot=.78,blend=.55,at=(X+5.0,5.2,2.2));lp("to3","t","POINT","Фонарик на полу",(X+2.75,2.0,1.35),430,(1,.84,.58),size=.35)
B=MB();x,y=X+2.75,2.2;B.cone((x,y,.02),(x,y,.80),.24,.24,'e8463c',k=16);B.cone((x,y,.80),(x,y,1.10),.24,.40,'2a2f45',k=16);B.cone((x,y,1.10),(x,y,1.13),.36,.36,'fff4c0',k=16,m=1);put("to3",obj(B,"Фонарик"))
DST=flakes("dust","conf",60,(X-3,X+9,1.5,8,-3,3),3,5,.09,('d8cfc0','bfb6a8','f0e8da'))
B=MB();x,y=X-2.3,1.4;B.cone((x,y,0),(x,y,2.6),.10,.10,'8a5a34',k=8);B.box((x,y-.12,2.9),(3.3,.16,1.15),'fffaf0',b=.05);B.box((x,y-.20,2.9),(3.05,.10,.90),'e8463c',b=.03);put("busy",obj(B,"Табличка занято"),text("ЗАНЯТО",(x,y-.28,2.9),.62,'ffffff',ex=.012))
# ================================================================ дом в разрезе: 2×3 комнаты
X=DH;B=MB();H3=3*RH
for sx in(-1,1):B.box((X+sx*(RW+.45),3.0,H3/2),(.9,9.0,H3+.8),'b8604a',b=.05)
B.box((X,3.0,H3/2),(.7,9.0,H3),'b8604a');[B.box((X,3.0,j*RH-.15),(2*RW+1.8,9.0,.7),'f2dcc0',b=.05) for j in range(4)]
for i in range(26):
    for sx in(-1,1):B.box((X+sx*(RW+.92),3.,.5+i*.95),(.06,9.,.10),'9a4c38')
for sx in(-1,1):B.box((X+sx*(RW*.52+.4),3.0,H3+4.0),(RW*1.32,10.4,.8),'c8434c',r=(0,sx*.66,0),b=.08);[B.box((X+sx*(RW*.52+.4)+sx*(-5.4+k*1.5)*cos(.66),-2.3,H3+4.0-(-5.4+k*1.5)*sin(.66)),(1.3,.3,1.0),['e05a5a','b83a44'][k%2],r=(0,sx*.66,0),b=.05) for k in range(8)]
B.add([(X-RW-.4,-1.5,H3+.2),(X+RW+.4,-1.5,H3+.2),(X,-1.5,H3+7.6)],[(0,1,2)],'e8c49a');B.cone((X,-1.7,H3+3.0),(X,-1.5,H3+3.0),1.5,1.5,'fff2dc',k=28);B.box((X+6.4,5,H3+6.2),(1.8,1.8,5.0),'b8604a',b=.05);B.box((X+6.4,5,H3+8.8),(2.3,2.3,.5),'f2dcc0',b=.05)
put("dh",obj(B,"Дом в разрезе"));B=MB();B.cone((X,-1.72,H3+3.0),(X,-1.74,H3+3.0),1.25,1.25,'ffe29a',k=28,m=1);put("dh",obj(B,"Чердачное окно"));PEK=[]
RMS=(('8fb0e8','e8584a','f7b91e','hero'),('f2b48e','5fb8a8','1fae93','mama'),('9ad0a8','8a5ac8','c8434c','gran'),('f0d07a','3f8fd8','dd6684','cop'),('c8a8e0','ffcf5a','5b6492','gena'),('8fd0d8','ff8a5a','7450bc','sister'))
HAIR=dict(hero='3a2214',mama='7a3418',gran='d8d8e0',cop='22357c',gena='8a2f1a',sister='d8883a');SKN=dict(hero='e8a87c',mama='e8a87c',gran='e0a080',cop='e2a078',gena='e6a07c',sister='f0b890')
for k,(wl,bl,mc_,who) in enumerate(RMS):
    i,j=k%2,k//2;cx=X+(i-.5)*RW*1.0;z=j*RH+.2;B=MB();B.box((cx,7.2,z+RH/2-.2),(RW-.7,.4,RH-.6),wl);[B.box((cx-4.4+u*1.1,6.96,z+RH/2-.2),(.4,.05,RH-.6),q.choice(['ffffff'])) if False else None for u in range(9)];B.box((cx,2.6,z+.05),(RW-.7,9,.14),['b98252','c49a6a','a8744a'][k%3])
    s=(-1 if i==0 else 1);B.box((cx-3.6,4.6,z+1.9),(.4,3.6,3.4),'8a5a34',b=.08);B.box((cx+3.6,4.6,z+1.5),(.4,3.6,2.2),'8a5a34',b=.08);B.box((cx,2.95,z+2.0),(7.0,.3,.6),'8a5a34',b=.05);B.box((cx,4.6,z+2.35),(6.9,3.4,.7),'f7efe0',b=.15);B.box((cx-2.7,4.6,z+2.95),(1.3,2.6,.55),'ffffff',b=.18);B.box((cx+.75,4.6,z+2.95),(5.2,3.5,.9),bl,b=.25);B.ball((cx+.1,4.6,z+3.25),(2.0,1.3,.62),bl,sub=3)
    B.box((cx-2.65,4.0,z+3.65),(1.15,1.15,1.10),SKN[who],b=.12);B.box((cx-2.65,4.1,z+4.20),(1.25,1.25,.34),HAIR[who],b=.10);[B.box((cx-2.65+sx*.26,3.40,z+3.68),(.26,.05,.06),'2a1a14') for sx in(-1,1)];B.ball((cx-2.60,3.40,z+3.36),(.14,.05,.10),'7a2a2a',sub=2)
    B.box((cx,6.2,z+1.0),(6.9,.1,1.7),'1c1838');B.box((cx+2.6,6.9,z+5.6),(2.2,.2,2.0),'fff6e6',b=.05);B.box((cx+2.6,6.78,z+5.6),(1.8,.1,1.6),'20306c');B.box((cx-.9,6.9,z+5.9),(1.7,.15,1.2),q.choice(['ffd86a','ff9a7a','a8e0b8']),b=.04);put("dh",obj(B,"Квартира %d"%k))
    e=empty("Жилец под кроватью",(cx+.6,3.3,z+.95));B=MB();fluff(B,(0,.35,-.05),.80,(mc_,)*3+('ffffff',),40,.32,k+20);eyes_(B,0,-.42,.10,.24,'fffbe0',(0,.2),1);[B.cone((sx*.40,.2,.55),(sx*.62,.15,.92),.13,.01,'fff0d0',k=7) for sx in(-1,1)];[B.ball((sx*.95,-.35,-.72),(.28,.30,.20),mc_,sub=2) for sx in(-1,1)];o=obj(B,"Жилец","Реквизит");o.parent=e;put("dh",o);PEK.append((e,cx+.6,z+.95))
    lp("dh","key","POINT","Свет квартиры",(cx+2.4,-2.2,z+6.2),330,(1,.84,.62),size=1.2)
B=MB();N=60;B.add([(X+120*cos(2*pi*i/N),20+120*sin(2*pi*i/N),-.5) for i in range(N)],[tuple(range(N))],'3a4a5e');[B.ball((X+sx*(14+u*4.5),-1+q.uniform(-1,3),.6),(1.9,1.6,1.5),'3f6a4a',sub=2) for sx in(-1,1) for u in range(4)];put("dh",obj(B,"Двор"));put("dh",inst(tree,(X-19,8,-.5),0,3.0,n="Дерево"),inst(tree,(X+20,10,-.5),1,3.4,n="Дерево"));[put("dh",inst(hv[i%6],(X-62+i*15.5+(8 if i>3 else -8),38,-.5),0,1.7,n="Дом")) for i in range(9)]
stars("dh",(X,0,0),150,8,300,.06,1.0,(.5,.7,1.0));B=MB();B.ball((X-26,120,72),(9,2,9),'fff2c4',sub=4,m=1);put("dh",obj(B,"Луна"));lp("dh","fill","POINT","Луна на дом",(X-16,-34,30),21000,(.62,.72,1),size=8.);lp("dh","fill","POINT","Луна сбоку",(X+30,-16,18),7000,(.60,.70,1),size=6.)
# ================================================================ роддом
X=RD;B=MB();B.box((X,8.2,9),(34,.5,20),'a8e0d0');[B.box((X-16+i*2.2,7.92,9),(1.0,.05,20),'b6eadb') for i in range(15)];B.box((X,7.8,2.2),(34,.3,4.4),'ffffff');B.box((X,7.6,4.5),(34,.4,.3),'5fc0a8');B.box((X,-2,-.1),(34,22,.2),'d8e8ec');[B.box((X-16+i*4,-6+j*4,.02),(1.95,1.95,.05),'c4dce2') for i in range(9) for j in range(4)]
B.box((X,.0,1.8),(13.0,3.2,3.6),'ffffff',b=.12);B.box((X,-.1,3.56),(13.6,3.7,.22),'5fc0a8',b=.08);[B.ball((X-5+i*2.5,-1.66,1.7),(.42,.05,.42),['ffb0c8','a8d0ff'][i%2],sub=2) for i in range(5)]
B.box((X,7.6,12.4),(11.5,.4,2.6),'ffffff',b=.12);B.box((X,7.42,12.4),(11.0,.3,2.2),'ff8ab0',b=.10)
for sx in(-1,1):
    B.box((X+sx*5.9,6.9,7.6),(5.2,1.6,.2),'c98a52',b=.04);B.box((X+sx*5.9,6.9,10.2),(5.2,1.6,.2),'c98a52',b=.04)
    for i in range(3):
        cx=X+sx*5.9+(i-1)*1.65
        for jz,zz in enumerate((7.7,10.3)):c=['f7b91e','7450bc','1fae93','dd6684','5b6492','ea8428'][(i+jz*3+(sx>0)*2)%6];B.box((cx,6.6,zz+.45),(1.35,1.2,.9),'fffaf0',b=.05);fluff(B,(cx,6.4,zz+1.15),.46,(c,c,'ffffff'),26,.3,i+jz*3+9);eyes_(B,cx,5.98,zz+1.22,.13,'ffffff',(0,0),0);B.box((cx,5.95,zz+.45),(.8,.06,.42),'fff0a8')
x=X+3.4;B.box((x,-.2,4.0),(2.3,1.7,.8),'cfe4ff',b=.14);B.ball((x,-.35,4.55),(.95,.72,.46),'ffffff',sub=3);B.ball((x-.62,-.55,4.75),(.44,.40,.42),'f4b890',sub=3);[B.box((x-.62+sx*.14,-.95,4.80),(.13,.04,.035),'4a2a1c') for sx in(-1,1)];B.ball((x-.62,-.98,4.62),(.12,.08,.10),'5fb8ff',sub=2)
put("rd",obj(B,"Роддом"),text("РОДДОМ",(X,7.2,12.4),1.65,'ffffff',ex=.05),text("ВЫДАЧА",(X,-1.70,2.72),.82,'ff6a94',ex=.02));lp("rd","key","POINT","Свет роддома",(X-8,-14,15),6400,(1,.96,.90),size=6.);lp("rd","fill","POINT","Свет роддома 2",(X+10,-10,9),3200,(.88,.94,1),size=6.);lp("rd","in","POINT","Свет роддома 3",(X,4.5,14),900,(1,1,1),size=3.)
# ================================================================ стол Тимки
X=TK;B=MB();B.box((X,9.0,8),(34,.5,18),'f09a5a');[B.box((X-15+i*3.0,8.72,8),(1.3,.05,18),'f4a76c') for i in range(11)];B.box((X,3.5,-.1),(34,16,.2),'9c6a3e');B.box((X,.2,TZ-.16),(13.0,4.8,.32),'d8a05a',b=.08);[B.box((X-5.6+i*2.8,.2,TZ+.005),(.06,4.7,.02),'c48c48') for i in range(5)];[B.box((X+sx*5.9,sy*2.0+.2,TZ/2-.1),(.5,.5,TZ-.2),'b47e44') for sx in(-1,1) for sy in(-1,1)]
B.cone((X-3.4,.7,TZ),(X-3.4,.7,TZ+1.25),.55,.58,'3f8fd8',k=18);B.box((X-4.1,.7,TZ+.62),(.32,.14,.74),'3f8fd8',b=.05);B.cone((X+4.2,1.2,TZ),(X+4.2,1.2,TZ+1.35),.50,.50,'4fb56a',k=16);[B.cone((X+4.2+.2*cos(a),1.2+.2*sin(a),TZ+.6),(X+4.2+.5*cos(a),1.2+.4*sin(a),TZ+2.4),.09,.09,c,k=6) for a,c in((.3,'e8463c'),(1.8,'ffcf45'),(3.2,'8a5ac8'),(4.8,'3f8fd8'))]
B.box((X+1.1,-.5,TZ+.05),(3.6,2.5,.08),'fffdf4',r=(0,0,.08),b=.02);[B.box((X+1.1,-1.35+.3*i,TZ+.10),(3.0,.03,.01),'a8c8f0',r=(0,0,.08)) for i in range(7)];B.box((X-2.4,-.9,TZ+.12),(1.0,.5,.24),'ff8ab0',b=.06)
for i,(x,z,c) in enumerate(((X-6.6,9.6,'2f3f86'),(X+6.4,9.8,'1c6a5a'))):B.box((x,8.6,z),(4.4,.1,5.4),c,b=.03);B.cone((x,8.45,z-1.2),(x+.5,8.45,z+1.0),.55,.45,'f2f4fa',k=12);B.cone((x+.5,8.45,z+1.0),(x+.75,8.45,z+2.0),.45,.02,'e8463c',k=12);[B.ball((x+q.uniform(-1.8,1.8),8.5,z+q.uniform(-2.3,2.3)),(.08,.03,.08),'ffffff',sub=1) for _ in range(12)]
B.box((X-.3,8.3,12.2),(5.2,1.3,.2),'c98a52');[B.box((X-2.4+i*.55,8.3,13.0),(.45,.9,1.4+.15*(i%3)),['3f8fd8','ffcf45','e8463c','4fb56a','8a5ac8'][i%5],b=.03) for i in range(8)]
put("tk",obj(B,"Стол Тимки"));lp("tk","key","POINT","Лампа на стол",(X-6,-9,10),3000,(1,.86,.66),size=3.);lp("tk","fill","POINT","Синева",(X+9,-6,8),1300,(.62,.72,1),size=4.);lp("tk","in","POINT","Свет на стену",(X+1,5.8,12),700,(1,.86,.70),size=3.);lp("tksp","spot","SPOT","Пятно на столе",(X+1.0,-8,11),2600,(1,.96,.86),size=.8,spot=.42,blend=.6,at=(X+.8,-.8,TZ+.6))
# ================================================================ дом мэра
X=MY;B=MB();N=60;B.add([(X+160*cos(2*pi*i/N),20+160*sin(2*pi*i/N),0) for i in range(N)],[tuple(range(N))],'3f6a52');B.box((X-1.0,-12,.05),(5.4,34,.1),'b8a898');put("my",obj(B,"Лужайка"));HSE=empty("Дом мэра",(X,7.5,0));B=MB();X0,Y0=X,7.5
bx=lambda p,d,c,**k:B.box((p[0]-0,p[1],p[2]),d,c,**k)
bx((0,0,5.6),(13,8.6,11.2),'f2e2c4',b=.06);bx((0,0,.6),(13.6,9.2,1.2),'b8a898',b=.05);bx((0,0,11.5),(14.2,9.8,.8),'ffffff',b=.10);bx((0,0,5.9),(13.4,9.0,.4),'ffffff',b=.05)
for i in range(4):B.cone((-5.4+i*3.6,-5.2,.3),(-5.4+i*3.6,-5.2,10.8),.48,.42,'ffffff',k=16);bx((-5.4+i*3.6,-5.2,.7),(1.2,1.2,.8),'ffffff',b=.05);bx((-5.4+i*3.6,-5.2,10.7),(1.2,1.2,.5),'ffffff',b=.05)
bx((0,-5.0,11.5),(13.4,2.6,.8),'ffffff',b=.06);B.add([(-6.9,-6.2,11.9),(6.9,-6.2,11.9),(0,-6.2,14.6)],[(0,1,2)],'fff6e6');B.add([(-6.9,-6.2,11.9),(0,-6.2,14.6),(0,4.6,14.6),(-6.9,4.6,11.9)],[(0,1,2,3)],'c8434c');B.add([(0,-6.2,14.6),(6.9,-6.2,11.9),(6.9,4.6,11.9),(0,4.6,14.6)],[(0,1,2,3)],'b83a44')
for x in(-3.6,3.6):
    for z in(3.4,8.4):bx((x,-4.34,z),(2.2,.16,2.9),'ffffff',b=.04)
bx((0,-4.4,2.8),(2.6,.24,5.2),'7a3a2a',b=.05);B.ball((.8,-4.6,2.7),(.14,.14,.14),'ffcf45',sub=2);bx((0,-4.34,8.4),(2.2,.16,2.9),'ffffff',b=.04);o=obj(B,"Особняк");o.parent=HSE;put("my",o)
B=MB();[bx((x,-4.46,z),(1.8,.10,2.5),'ffd884',m=1) for x in(-3.6,3.6) for z in(3.4,8.4)];bx((0,-4.46,8.4),(1.8,.10,2.5),'ffd884',m=1);o=obj(B,"Окна особняка");o.parent=HSE;put("my",o);t_=text("МЭР",(0,-6.34,12.75),1.15,'c8303a',ex=.03);t_.parent=HSE;put("my",t_)
for i in range(16):
    x=X-30+i*4.0
    if -11<x-X<7:continue
    B=MB();[B.cone((x+u*.8,-6.5,0),(x+u*.8,-6.5,2.3),.10,.10,'2a3050',k=6) for u in range(5)];B.box((x+1.6,-6.5,1.9),(4.0,.12,.14),'2a3050');B.box((x+1.6,-6.5,.5),(4.0,.12,.14),'2a3050');put("my",obj(B,"Ограда"))
[put("my",inst(q.choice([tree,pine]),(X+sx*q.uniform(13,34),q.uniform(6,30),0),i,q.uniform(1.8,2.8),n="Дерево")) for i in range(9) for sx in(-1,1)];stars("my",(X,0,0),170,9,320,.05,1.1,(.5,.7,1.0));B=MB();B.ball((X-40,150,78),(9,2,9),'fff2c4',sub=4,m=1);put("my",obj(B,"Луна у мэра"))
FNG=empty("Палец",(X-1.7,-3.7,3.6));d_=Vector((.78,.10,.62)).normalized();B=MB();[B.cone(tuple(d_*(1.0+1.5*i)),tuple(d_*(2.5+1.5*i)),.62+.06*i,.70+.06*i,['8a3a1c','7a3218'][i%2],k=16,sm=True) for i in range(8)];[B.ball(tuple(d_*(2.5+3.0*i)),(.78+.1*i,)*3,'8a3a1c',sub=3) for i in range(3)];B.ball(tuple(d_*1.0),(.62,.62,.62),'3c1a10',sub=3);B.cone(tuple(d_*.75),tuple(d_*-.55),.44,.02,'fff1cf',k=12,sm=True)
r_=random.Random(4)
for i in range(150):
    t_=r_.uniform(2.0,12.5);a=r_.uniform(0,2*pi);u=d_.orthogonal().normalized();w=d_.cross(u);n_=(u*cos(a)+w*sin(a));R_=.62+.04*t_;P=d_*t_+n_*R_*.9;B.cone(tuple(P),tuple(P+n_*.42-d_*.40),.16,.005,r_.choice(['8a3a1c','b85a28','e08a44']),k=4)
o=obj(B,"Палец чудища","Реквизит");o.parent=FNG;put("tickle",o)
lp("my","key","POINT","Свет у мэра",(X-14,-24,17),19000,(1,.86,.66),size=6.);lp("my","fill","POINT","Луна у мэра",(X+22,-16,26),16000,(.60,.70,1),size=8.);lp("my","in","POINT","Свет на чудище",(X-12,2,24),9000,(1,.80,.58),size=4.)
# ================================================================ комната бабушки
X=GM;B=MB();B.box((X,9.0,8),(34,.5,18),'8fae7a');[B.box((X-15+i*2.4,8.72,8),(.9,.05,18),'9cba88') for i in range(13)];B.box((X,-3,-.1),(34,26,.2),'8a5a3a')
B.box((X-.6,8.6,9.0),(11.5,.14,7.6),'a82a34',b=.03);B.box((X-.6,8.5,9.0),(10.3,.10,6.4),'d8a85a',b=.03);B.box((X-.6,8.44,9.0),(9.7,.10,5.8),'8c1f2c',b=.03)
for i in range(5):B.box((X-.6-3.8+i*1.9,8.36,9.0),(1.05,.06,1.05),['f2dca0','3f7f8a'][i%2],r=(0,pi/4,0));B.box((X-.6-3.8+i*1.9,8.30,9.0),(.5,.06,.5),'a82a34',r=(0,pi/4,0))
[B.box((X-.6-5.5+i*.42,8.55,5.05),(.12,.05,.5),'f2dca0') for i in range(27)]
cx,cy=X-.4,4.4;B.box((cx,cy-.3,1.0),(5.2,4.0,1.5),'b8703a',b=.25);B.box((cx,cy+1.7,4.2),(5.4,1.2,6.6),'c07a42',b=.35);[B.box((cx+sx*2.75,cy-.5,2.3),(1.0,3.9,2.4),'c07a42',b=.30) for sx in(-1,1)];B.box((cx,cy+1.05,6.9),(3.4,.10,1.5),'fffaf0',b=.05);[B.cone((cx+sx*2.2,cy-2.0,0),(cx+sx*2.2,cy-2.0,.4),.22,.26,'5a3420',k=10) for sx in(-1,1)]
B.cone((X-6.4,4.4,0),(X-6.4,4.4,.3),1.1,.9,'6a4a34',k=16);B.cone((X-6.4,4.4,.3),(X-6.4,4.4,8.2),.12,.12,'d8a85a',k=8);B.cone((X+6.8,6.6,0),(X+6.8,6.6,3.4),1.6,1.6,'a8703a',k=20);B.ball((X+6.8,6.4,4.3),(1.0,.9,.9),'f2f0e8',sub=3);B.cone((X+7.6,6.2,4.4),(X+8.3,6.0,4.9),.16,.12,'f2f0e8',k=8)
x,y=X+2.9,.4;B.cone((x,y,0),(x,y,1.0),.95,1.15,'c8944a',k=18);[B.ball((x+.55*cos(a),y+.5*sin(a),1.15+.1*k),(.52,.52,.52),c,sub=2) for k,(a,c) in enumerate(((0,'e8463c'),(2.1,'ffcf45'),(4.2,'3f8fd8')))];B.ball((X-3.4,-1.4,.5),(.52,.52,.52),'ff8ab0',sub=3);B.ball((X-.4,-3.4,.0),(8.2,4.4,.14),'c8434c',sub=4);B.ball((X-.4,-3.4,.03),(7.0,3.5,.16),'f2dca0',sub=4);put("gr",obj(B,"Комната бабушки"));B=MB();B.cone((X-6.4,4.4,7.6),(X-6.4,4.4,9.4),1.9,1.1,'ffcf7a',k=20,m=1);put("gr",obj(B,"Абажур"))
B=MB();P=[];n=74                                                                # бесконечный шарф
for i in range(n+1):
    t_=i/n
    if t_<.18:u=t_/.18;P.append((X-.4+.1*u,1.75-1.1*u,2.75-2.5*u*u,1.5))
    else:u=(t_-.18)/.82;P.append((X-.4+5.4*sin(u*7.2)*min(1,u*3+.12),.65-5.6*u,.24+.10*sin(u*30),1.5))
for i in range(n):
    a,b=Vector(P[i][:3]),Vector(P[i+1][:3]);d=(b-a);sd=Vector((-d.y,d.x,0)).normalized() if (d.x**2+d.y**2)>1e-4 else Vector((1,0,0));sd=Vector((1,0,0)) if i<13 else sd;w=.72;c=['e8463c','fff6e6','3f8fd8','ffcf45'][(i//4)%4];up=Vector((0,-.10,.0)) if i<13 else Vector((0,0,.12));B.add([tuple(a-sd*w),tuple(a+sd*w),tuple(b+sd*w),tuple(b-sd*w),tuple(a-sd*w+up),tuple(a+sd*w+up),tuple(b+sd*w+up),tuple(b-sd*w+up)],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(2,6,7,3),(1,5,6,2),(3,7,4,0)],c)
put("knit",obj(B,"Шарф"));lp("gr","warm","POINT","Абажур бабушки",(X-5.6,1.8,8.0),1100,(1,.76,.46),size=1.6);lp("gr","key","POINT","Свет у бабушки",(X-6,-14,12),4300,(1,.86,.68),size=5.);lp("gr","fill","POINT","Свет у бабушки 2",(X+11,-9,10),2100,(.74,.80,1),size=5.)
# ================================================================ детство папы
X=FL;B=MB();B.box((X,9.0,8),(34,.5,18),'d8b888');[B.box((X-15+i*2.0,8.72,8),(.7,.05,18),'e2c69a') for i in range(16)];[B.ball((X-14+i*2.0,8.66,3+j*3.0+(i%2)*1.5),(.20,.03,.20),'c8787a',sub=2) for i in range(15) for j in range(5)];B.box((X,8.6,.6),(34,.4,1.2),'fff2dc',b=.05);[B.box((X-15+i*2.0,-4,-.13),(1.95,28,.26),['a06a3c','94602f','ac7646'][i%3],b=.03) for i in range(16)]
cx,cy=X+3.4,6.6;[B.cone((cx+sx*4.0,cy+sy*1.6,0),(cx+sx*4.0,cy+sy*1.6,5.2 if sx<0 else 4.2),.13,.13,'8d95a3',k=8) for sx in(-1,1) for sy in(-1,1)];[B.cone((cx+sx*4.0,cy-1.6+u*.64,2.4),(cx+sx*4.0,cy-1.6+u*.64,5.0 if sx<0 else 4.0),.07,.07,'8d95a3',k=6) for sx in(-1,1) for u in range(6)];[B.ball((cx+sx*4.0,cy+sy*1.6,5.3 if sx<0 else 4.3),(.22,.22,.22),'ffcf45',sub=2) for sx in(-1,1) for sy in(-1,1)];B.box((cx,cy,2.3),(8.0,3.3,.3),'8d95a3',b=.05);B.box((cx,cy,2.8),(7.8,3.2,.8),'e8d8b8',b=.2);B.box((cx+.8,cy,3.4),(5.8,3.4,.6),'7a9ab8',b=.2);B.box((cx-3.0,cy,3.5),(1.5,2.4,.7),'fff6e6',b=.25)
x=X-9.0;B.box((x,8.6,9.3),(5.4,.3,6.4),'fff6e6',b=.06);put("fl",obj(B,"Детская 1988"));B=MB();B.box((x,8.4,9.3),(4.6,.1,5.6),'fff0c0',m=1);put("fl",obj(B,"Окно 1988"));B=MB();B.box((x,8.3,9.3),(.18,.12,5.6),'fff6e6');B.box((x,8.3,9.3),(4.6,.12,.18),'fff6e6');put("fl",obj(B,"Рама 1988"))
x=X+.35;B=MB();B.box((x,3.4,4.6),(1.5,.24,9.2),'ffcf5a',b=.06);B.ball((x,3.4,9.6),(1.0,.30,.80),'ffcf5a',sub=3);[B.cone((x+sx*.35,3.4,10.2),(x+sx*.45,3.4,11.0),.10,.10,'8a5a34',k=7) for sx in(-1,1)];[B.ball((x+sx*.30,3.10,9.75),(.14,.06,.17),'2a1a14',sub=2) for sx in(-1,1)];[B.ball((x+q.uniform(-.55,.55),3.27,.8+i*.75),(.22,.03,.26),'d8883a',sub=2) for i in range(11)];[B.box((x-.55,3.24,z),(.40,.05,.07),'2a1a14') for z in np.arange(.5,9.1,.5)]
L=[]
for z,s in((3.55,"1986"),(4.15,"1987"),(4.75,"1988"),(7.15,"2008")):B.box((x-.1,3.16,z),(1.7,.08,.10),'e8263a');L.append(text(s,(x+1.55,3.2,z+.02),.62,'c8303a',ex=.012));B.box((x+1.55,3.30,z),(1.75,.10,.80),'fffaf0',b=.04)
put("marks",obj(B,"Ростомер"),L)
B=MB();W0=Vector((X+4.6,1.2,8.6))
for k in range(9):a=-.2-1.45*k/8;B.cone(tuple(W0),(W0.x-5.2*cos(a+pi/2)*0-4.6*sin(-a),W0.y,W0.z-4.6*cos(-a)),.022,.022,'f4f4fa',k=4)
for R_ in(1.2,2.1,3.0,3.9):
    P=[(W0.x-R_*sin(.2+1.45*k/8),W0.y,W0.z-R_*cos(.2+1.45*k/8)) for k in range(9)];[B.cone(P[k],P[k+1],.022,.022,'f4f4fa',k=4) for k in range(8)]
B.box((X+4.6,1.4,4.3),(.24,.24,8.8),'8a5a34',b=.04);B.box((X-3.0,1.6,1.2),(3.0,2.4,2.4),'c8a06a',b=.05);B.box((X-3.0,.36,1.5),(2.3,.05,.9),'fffaf0');put("web",obj(B,"Паутина и коробка"),text("ДЕТСТВО",(X-3.0,.30,1.5),.46,'2a2f45',ex=.01))
DSF=flakes("dustf","conf",70,(X-6,X+8,-6,4,-5,5),3,7,.07,('fff2d8','e8dcc4','ffffff'))
lp("fl","key","POINT","Солнце детства",(X-11,-12,14),6400,(1,.84,.58),size=5.);lp("fl","fill","POINT","Отсвет детства",(X+10,-12,9),2300,(1,.86,.74),size=5.);lp("fl","cold","POINT","Холод",(X+6,-14,13),4200,(.52,.64,1),size=6.)
# ================================================================ ночная улица
X=NT;B=MB();N=60;B.add([(X+200*cos(2*pi*i/N),200*sin(2*pi*i/N),-.05) for i in range(N)],[tuple(range(N))],'46507a');[B.box((X-40+i*3.0,-1.0+j*3.0,.02),(2.9,2.9,.10),q.choice(['6a74a0','737dab','626c98']),b=.03) for i in range(28) for j in range(3)];put("nt",obj(B,"Улица ночью"));[put("nt",inst(hn[(i*3+1)%6],(X-40+i*9.2,13.5,0),0,1.12,n="Дом ночью")) for i in range(10)];[put("nt",inst(hn[(i*5+2)%6],(X-52+i*14.5,32,0),0,1.7,n="Дом ночью")) for i in range(9)]
B=MB()
for x in(X-17,X-1.5,X+14):B.cone((x,7.6,0),(x,7.6,.6),.55,.45,'2a3050',k=10);B.cone((x,7.6,.4),(x,7.6,8.8),.20,.15,'2a3050',k=8);B.cone((x,7.6,9.95),(x,7.6,10.6),.75,.06,'2a3050',k=4)
put("nt",obj(B,"Фонари ночью"));B=MB();[B.box((x,7.6,9.4),(.8,.8,1.1),'ffe2a0',b=.1,m=1) for x in(X-17,X-1.5,X+14)];B.ball((X+26,150,70),(9,2,9),'fff2c4',sub=4,m=1);put("nt",obj(B,"Огни улицы"));stars("nt",(X,0,0),170,10,320,.05,1.1,(.5,.7,1.0));lp("nt","key","POINT","Фонарный свет",(X-10,-13,13),7200,(1,.82,.58),size=4.);lp("nt","fill","POINT","Лунный свет улицы",(X+16,-14,18),7600,(.58,.68,1),size=6.);lp("nt","in","POINT","Фонарь у дома",(X-1.5,5.6,9.6),1500,(1,.80,.50),size=1.)
# ================================================================ кровать зрителя
X=YB;B=MB();[B.box((X-16+i*1.95,-12,-.13),(1.91,46,.26),['7a5436','6e4a2e','845c3c'][i%3],b=.03) for i in range(17)];B.box((X,9,1.2),(26,14,2.6),'06040e') if False else None
B.box((X,14.0,2.0),(30,.4,6),'05030a');[B.box((X+sx*10.5,8,1.2),(.4,13,2.6),'07050f') for sx in(-1,1)];[B.box((X+sx*9.6,2.6,1.4),(.9,.9,2.8),'5a3a24',b=.08) for sx in(-1,1)];B.box((X,2.3,3.0),(20,.5,.9),'5a3a24',b=.08);B.box((X,8,2.75),(20,12,.3),'0a0714');B.box((X,8.0,3.9),(20.4,12.0,1.4),'3f7f9a',b=.35)
for i in range(16):B.box((X-9.4+i*1.25,1.86+.10*(i%2),3.35+.12*(i%3)),(1.22,.30,2.1),['3f8fa8','4a9cb4','36829a'][i%3],b=.12)
for i in range(9):
    for j in range(5):B.box((X-8.6+i*2.15,3.4+j*2.1,4.62),(2.0,1.95,.18),['4a9cb4','3f8fa8','5fb0c4','36829a'][(i+j*2)%4],b=.08)
for x,rz_ in((X+2.5,.25),(X+3.9,.05)):B.ball((x,-1.0,.30),(.62,1.25,.26),'8a5ac8',sub=3,r=(0,0,rz_));B.ball((x-.1,-1.7,.48),(.62,.72,.36),'a87ae0',sub=3,r=(0,0,rz_))
B.box((X-3.0,-2.6,.12),(1.2,2.3,.16),'14141c',r=(0,0,.5),b=.05);B.box((X,15.2,9),(36,.5,19),'2c3868');[B.box((X-16+i*2.4,14.9,9),(1.0,.05,19),'33417a') for i in range(14)];B.box((X-5.6,14.8,9.2),(4.6,.16,5.6),'e8dcc8',b=.05);B.box((X-5.6,14.7,9.2),(4.0,.16,5.0),'5a4a8a');B.ball((X-5.2,14.6,9.6),(1.2,.08,1.2),'ffe29a',sub=3);[B.ball((X-5.6+q.uniform(-1.7,1.7),14.6,9.2+q.uniform(-2.2,2.2)),(.08,.04,.08),'ffffff',sub=1) for _ in range(10)];B.box((X+6.2,14.7,8.2),(6.4,.9,.24),'5a3a24');[B.box((X+3.6+i*.62,14.6,9.2+.1*(i%3)),(.5,.8,1.7+.2*(i%3)),['7a3a4a','3a5a8a','8a7a3a','3a6a5a','5a3a7a','8a4a3a','a8a4a0'][i],b=.03) for i in range(7)];put("yb",obj(B,"Кровать зрителя"));B=MB();B.box((X-3.0,-2.6,.21),(1.02,2.0,.02),'9fd0ff',r=(0,0,.5),m=1);put("yb",obj(B,"Экран телефона"))
YE=empty("Глаза в темноте",(X-1.5,5.0,1.45));B=MB();eyes_(B,0,0,0,.50,'fff0a0');o=obj(B,"Глаза в темноте","Реквизит");o.parent=YE;o.visible_shadow=False;put("yeyes",o)
PAWE=empty("Лапа",(X+.75,3.0,0));PAWE.scale=(.80,)*3;B=MB();cc=('3a2a5a','4e3a78','2c2046','6a52a0');r_=random.Random(6)
[B.cone((0,.5+.9*i,1.42+.05*i),(0,1.4+.9*i,1.47+.05*i),.50+.03*i,.53+.03*i,cc[i%2],k=14,sm=True) for i in range(7)]
for i in range(150):t_=r_.uniform(.5,6.2);a=r_.uniform(0,2*pi);R_=.50+.03*t_;P=Vector((R_*cos(a),t_,1.42+.05*t_+R_*sin(a)));n_=Vector((cos(a),0,sin(a)));B.cone(tuple(P-n_*.05),tuple(P+n_*.26+Vector((0,.46,0))),.15,.005,r_.choice(cc),k=4)
B.ball((0,.15,1.50),(.76,.66,.46),'8a6ab8',sub=3)
for i in range(4):u=(i-1.5)*.40;B.cone((u,-.18,1.60),(u*1.15,-.72,1.72),.20,.17,'8a6ab8',k=10,sm=True);B.ball((u*1.15,-.72,1.72),(.175,.175,.175),'8a6ab8',sub=2);B.cone((u*1.15,-.72,1.72),(u*1.18,-1.06,1.50),.17,.13,'8a6ab8',k=10,sm=True);B.cone((u*1.18,-1.04,1.52),(u*1.20,-1.28,1.12),.12,.01,'fff1cf',k=8)
o=obj(B,"Лапа","Реквизит");o.parent=PAWE;put("paw",o);CRD=empty("Бирка зрителя",(0,-1.02,.84));CRD.parent=PAWE;CRD.rotation_euler=(-.42,0,-.03);B=MB();B.box((0,0,0),(2.9,.10,1.75),'fff6da',b=.05);B.box((0,-.02,0),(2.66,.10,1.52),'e8463c',b=.03);B.box((0,-.05,0),(2.50,.10,1.36),'fffaf0',b=.03);B.cone((-1.12,-.07,.0),(-1.12,.07,.0),.13,.13,'2a2f45',k=14);P=[(-1.12,.05,0),(-1.7,.2,.35),(-2.0,.9,.1),(-1.5,1.9,-.4)];[B.cone(P[i],P[i+1],.035,.035,'c8303a',k=6) for i in range(3)];o=obj(B,"Бирка","Реквизит");o.parent=CRD;t_=text("ТЫ",(.14,-.13,-.12),1.14,'2a2f45',"Реквизит",ex=.015);t_.parent=CRD;put("paw",o,t_)
lp("yb","moon","POINT","Луна зрителя",(X-10,-16,14),4600,(.50,.62,1),size=5.);lp("yb","fill","POINT","Свет телефона",(X-2.8,-2.8,1.3),60,(.55,.80,1),size=.6);lp("yb","warm","POINT","Щель двери",(X+13,-20,5),2300,(1,.76,.48),size=2.);lp("yb","key","POINT","Свет на лапу",(X+1.5,-8.5,4.6),420,(.86,.86,1),size=2.)
# ================================================================ бирки и вещи на актёрах
def tag_(w,lines,p,s,neck,rn,W_="chest"):
    """бирка на верёвочке: p — центр карточки, s — (ширина, высота), neck — высота шеи, rn — полуширина петли"""
    if w not in ACT:return
    x,y,z=p;B=MB();B.box(p,(s[0],.08,s[1]),'fff6da',b=.05);B.box((x,y-.03,z),(s[0]-.10,.07,s[1]-.10),'e8463c',b=.03);B.box((x,y-.06,z),(s[0]-.20,.07,s[1]-.20),'fffaf0',b=.02);[B.cone((x+sx*s[0]*.30,y,z+s[1]*.48),(sx*rn,y*.55,neck),.035,.035,'c8303a',k=6) for sx in(-1,1)]
    o=obj(B,"Бирка "+w,"Реквизит");bonechild(o,ACT[w][0],W_);L=[o]
    for t_,dz,h in lines:o=text(t_,(x,y-.115,z+dz),h,'2a2f45',"Реквизит",ex=.01);bonechild(o,ACT[w][0],W_);L.append(o)
    put("tag_"+w,L)
tag_("tap",[("Я",-.01,.66)],(0,-1.36,2.42),(1.20,.86),3.35,.62);tag_("hom",[("ТИМКА",0,.36)],(0,-1.50,2.28),(1.50,.72),3.02,.62);tag_("bor",[("КОЛЯ",.20,.66),("1988",-.36,.40)],(0,-2.02,3.55),(2.15,1.35),5.0,.95);tag_("bob",[("БАБУШКА",0,.40)],(0,-1.66,3.55),(2.35,.80),4.75,.80);tag_("zel",[("СЕРЖАНТ",0,.36)],(0,-1.30,4.35),(2.05,.72),5.6,.62)
if "hom" in ACT:
    D=DIM["hom"];cz=D["hipz"]+D["neck"]+1.0;B=MB();[B.ball((sx*.42,-.30,cz+1.10),(.42,.16,.30),'ff5a94',sub=3,r=(0,sx*.35,0)) for sx in(-1,1)];B.ball((0,-.36,cz+1.08),(.17,.16,.17),'ffcf45',sub=2);o=obj(B,"Бант","Реквизит");bonechild(o,ACT["hom"][0],"head");put("bow_",o)
if "tap" in ACT:
    D=DIM["tap"];R0=M.rest(D);hh=R0["faR"][2]-D["fa"];x=-(D["shx"]+.12);B=MB();B.ball((x,-1.75,hh+.10),(.56,1.55,.13),'f2e6d0',sub=4);B.ball((x,-1.75,hh+.02),(.51,1.45,.12),'8fb4f0',sub=4);B.ball((x,-2.40,hh-.16),(.56,.88,.36),'3f6fc8',sub=4);B.ball((x,-2.25,hh-.56),(.22,.22,.22),'ffffff',sub=2);[B.ball((x+sx*.24,-2.75,hh-.42),(.07,.07,.05),'14141c',sub=1) for sx in(-1,1)];o=obj(B,"Тапок","Реквизит");bonechild(o,ACT["tap"][0],"hdR");put("slp",o)
if "papa" in ACT:
    D=DIM["human"];R0=M.rest(D);hh=R0["faR"][2]-D["fa"];x=-(D["shx"]+.12);B=MB();B.cone((x,-.55,hh-.40),(x,-.55,hh+.32),.30,.33,'ffffff',k=16);B.cone((x,-.55,hh+.28),(x,-.55,hh+.33),.28,.28,'5a3218',k=16);B.box((x+.38,-.55,hh-.02),(.18,.10,.38),'ffffff',b=.04);o=obj(B,"Кружка папы","Реквизит");bonechild(o,ACT["papa"][0],"hdR");put("mug",o)
if "bor" in ACT:
    D=DIM["bor"];R0=M.rest(D);hh=R0["faL"][2]-D["fa"];x=D["shx"]+.12;B=MB();B.box((x+.1,-.1,hh-1.75),(.95,3.0,2.1),'a8683a',b=.12);[B.box((x+.1,-.1+u,hh-1.75),(1.0,.20,2.16),'6a3f20',b=.04) for u in(-.85,.85)];B.cone((x+.1,-.5,hh-.65),(x+.1,-.5,hh-.35),.07,.07,'2a1a14',k=6);B.cone((x+.1,.3,hh-.65),(x+.1,.3,hh-.35),.07,.07,'2a1a14',k=6);B.cone((x+.1,-.5,hh-.35),(x+.1,.3,hh-.35),.07,.07,'2a1a14',k=6);B.box((x+.60,-.5,hh-1.6),(.04,.7,.5),'ffcf45',r=(.3,0,0));B.ball((x+.60,.45,hh-2.0),(.04,.34,.34),'5fc0a8',sub=2);o=obj(B,"Чемодан","Реквизит");bonechild(o,ACT["bor"][0],"hdL");put("case",o)
    cz=D["hipz"]+D["neck"]+1.02;B=MB();[B.ball((sx*.44,-1.18,cz+.32),(.30,.05,.30),'ffe88a',sub=3,m=1) for sx in(-1,1)];[B.ball((sx*.44,-1.24,cz+.32),(.11,.04,.14),'140a10',sub=2) for sx in(-1,1)];o=obj(B,"Глаза в темноте Борька","Реквизит");o.visible_shadow=False;bonechild(o,ACT["bor"][0],"head");put("geyes",o)
if "bob" in ACT:
    D=DIM["bob"];R0=M.rest(D);hh=R0["faR"][2]-D["fa"]
    for n_,sx in(("R",-1),("L",1)):x=sx*(D["shx"]+.12);B=MB();B.cone((x-sx*.05,-.2,hh+.1),(x-sx*1.45,-2.0,hh-1.05),.09,.05,'e8d0a0',k=8);B.ball((x-sx*.02,-.10,hh+.18),(.17,.17,.17),'e8463c',sub=2);o=obj(B,"Спица "+n_,"Реквизит");bonechild(o,ACT["bob"][0],"hd"+n_);put("knit",o)
ZZ=[text("Z",(R2-3.4,3.2,8.6),h,'ffffff',"Реквизит",ex=.03) for h in(1.0,1.35,1.75)];[setattr(o,"visible_shadow",False) for o in ZZ];put("snore",ZZ)
B=MB();B.add([((1.25 if k%2==0 else .17)*cos(k*pi/4),0,(1.25 if k%2==0 else .17)*sin(k*pi/4)) for k in range(8)],[tuple(range(8))],'ffffff',m=1);GL_=obj(B,"Блик","Реквизит");GL_.visible_shadow=False;put("shing",GL_)
noshadow("Блик","Глаза","Надпись Z")
# ================================================================ планы
def bpos(x,who,b,off=(0,0,0)):
    a=x.pres[who];L=np.array(a["loc"],float);rz=np.radians(np.array(a["rz"],float));sc=a["sc"];sc=np.asarray(sc) if not np.isscalar(sc) else sc;P=np.array([np.asarray(p[b][0])+np.asarray(p[b][1])@np.array(off,float) for p in a["poses"]],float);P=P*(sc[:,None] if not np.isscalar(sc) else sc);return np.stack([L[:,0]+P[:,0]*np.cos(rz)-P[:,1]*np.sin(rz),L[:,1]+P[:,0]*np.sin(rz)+P[:,1]*np.cos(rz),L[:,2]+P[:,2]],1)
def hook(q,x):
    f0,n,fr,u,t=x.f0,x.n,x.fr,x.u,x.t;nm=q["name"];g=lambda k,d=None:q.get(k) if q.get(k) is not None else d;st=q["set"];on={st};T=q["t"]+t;W=x.pres
    if st in("rm","r2"):
        on|={st+"m"} if not g("sag") else set()
        if any(a["loc"][0][2]==BZ for a in q["actors"]):on|={st+"q"}
        if g("spot"):on|={st+"sp"}
    if st=="tk" and g("spot"):on|={"tksp"}
    if g("sag"):on|={"sag"}
    if g("torch"):on|={"to%d"%g("torch")}
    for k_ in("cal","cookie","busy","knit","tickle","marks","web","dustf","mug","case","slp","snore","shing","dust","bul","yeyes","paw","eyes","geyes"):
        if g(k_) is not None:on|={k_}
    if g("bow"):on|={"bow_"}
    if g("tags"):on|={"tag_"+w for w in W if "tag_"+w in GR}
    if nm in("Танец: хомяк",):pass
    for k_ in GR:vis(GR[k_],f0,k_ in on)
    # свет набора: темно, включили, тепло/холодно, цветомузыка в танцах
    for g_ in on:
        for o,e,tag in LMP.get(g_,()):
            k=np.ones(n)
            if g("dark"):k*=.10 if tag!="moon" else .8
            if g("reveal") is not None:k*=np.where(t<q["reveal"],.10,np.clip(.25+.75*(t-q["reveal"])/.22,0,1.))
            if st=="fl":k*=(0. if g("cold") and tag!="cold" else 1.) if not(tag=="cold" and not g("cold")) else 0.;k=k+(.16 if g("cold") and tag=="key" else 0)
            if st=="rm" and nm in("Хук","Третья ночь") and tag in("key","fill"):k*=.42 if nm=="Хук" else .62
            if st=="r2" and tag in("key","fill"):k*=.62 if not g("spot") else .40
            if st=="rm" and tag in("key","fill"):k*=.62 if g("spot") else 1.45
            if st=="fl" and tag in("key","fill"):k*=1.25
            if st=="my":k*=1.6 if tag=="in" else 1.35
            if st=="yb":k*=(.5 if g("yeyes") is None else 1.5) if tag=="key" else 1.5
            crv(o.data,"energy",0,fr,e*k)
    # глаза под кроватью
    if g("eyes") is not None:
        w=t-q["eyes"];k=np.where(w<0,.0001,np.clip(w/.12,.0001,1));k=np.where((w>.42)&(w<.54),.08,k);[key(EYP[0],"scale",2,fr,np.maximum(.0001,k)),key(EYP[0],"scale",0,fr,np.where(w<0,.0001,1.)),key(EYP[0],"location",0,fr,RM-.6+.25*np.sin(T*1.7))]
    if g("yeyes") is not None:
        w=t-q["yeyes"];k=np.where(w<0,.0001,np.clip(w/.20,.0001,1));k=np.where((w>.55)&(w<.68),.08,k);key(YE,"scale",2,fr,np.maximum(.0001,k));key(YE,"scale",0,fr,np.where(w<0,.0001,1.));key(YE,"location",2,fr,1.45+.04*np.sin(T*2.))
    if g("paw") is not None:w=np.clip((t-q["paw"])/.95,0,1);k=w*w*(3-2*w);key(PAWE,"location",1,fr,7.4-9.9*k);vis(GR["paw"],f0,False);vis(GR["paw"],f0+int(round(q["paw"]*30)),True);key(PAWE,"rotation_euler",2,fr,.10*np.sin(t*5.)*(1-k));key(PAWE,"location",2,fr,.05*np.abs(np.sin(w*pi*3)))
    if g("geyes") is not None:vis(GR["geyes"],f0,False);vis(GR["geyes"],f0+int(round(q["geyes"]*30)),True);b_=f0+int(round((q["geyes"]+.32)*30));vis(GR["geyes"],b_,False);vis(GR["geyes"],b_+3,True)
    if g("cal"):
        for e,t0 in zip(CRS,q["cal"]):w=(t-t0) if t0>=0 else np.ones(n);k=np.where(w<0,.0001,np.where(w<.12,2.6-1.6*np.clip(w,0,.12)/.12,1.));[key(e,"scale",i,fr,k) for i in(0,2)]
    if st=="dh":
        for i,(e,x_,z_) in enumerate(PEK):key(e,"location",2,fr,z_+.07*np.sin(T*2.3+i*1.4));key(e,"location",0,fr,x_+.45*np.sin(T*.9+i*2.1));k=np.where(((T*.8+i*.37)%1.)<.05,.75,1.);key(e,"scale",2,fr,k)
    if g("shake"):key(HSE,"rotation_euler",1,fr,.012*np.sin(t*24)*np.exp(-1.2*t)+.010*np.sin(t*5));key(HSE,"location",2,fr,.05*np.abs(np.sin(t*12)))
    elif st=="my":key(HSE,"rotation_euler",1,[f0],[0.]);key(HSE,"location",2,[f0],[0.])
    if g("tickle"):key(FNG,"location",0,fr,MY-1.75+.40*np.sin(t*17));key(FNG,"location",1,fr,-3.75+.10*np.sin(t*9));key(FNG,"location",2,fr,3.55+.30*np.cos(t*17));key(FNG,"rotation_euler",1,fr,.10*np.sin(t*17+.6))
    # пружины и прогиб
    if st=="ub":
        b0=0*t;s_=np.ones(n)
        if g("bul") is not None:w=np.maximum(0,t-q["bul"]);b0=np.where(t<q["bul"],0,1.42*(1-np.exp(-6.5*w)*np.cos(w*15)));s_=1-.46*b0/1.42
        if g("bul") is not None:key(BUL,"location",2,fr,UZ+2.5-b0)
        for i,e in enumerate(SPR):key(e,"scale",2,fr,s_ if i in(0,1,2,5) else np.ones(n));key(e,"location",2,fr,UZ+.5-(b0*.42 if i in(0,1,2,5) else 0*t))
    if g("dust"):[ (key(o,"location",2,fr,((j/3*6-(np.maximum(0,t-g("bul",-9)))*2.6*(1+.2*j))%6)+(0 if g("bul") is None else 0)),key(o,"location",0,fr,.3*np.sin(T*1.2+j*2))) for j,o in enumerate(DST)]
    if g("dustf"):[(key(o,"location",2,fr,((j/3*10-T*.5*(1+.2*j))%10)+.5),key(o,"location",0,fr,.8*np.sin(T*.7+j*2))) for j,o in enumerate(DSF)]
    if g("snore"):
        for i,o in enumerate(ZZ):p=((T*.62+i/3.)%1.);key(o,"location",0,fr,R2-3.3+2.0*p+.35*np.sin(p*7+i));key(o,"location",2,fr,8.5+4.2*p);k=np.maximum(.0001,np.sin(pi*p)**.6*(.55+.6*p));[key(o,"scale",j,fr,k) for j in range(3)]
    if g("shing") is not None:w=t-q["shing"];k=np.where((w>0)&(w<.42),np.sin(pi*np.clip(w/.42,0,1))**.7,.0001);P=bpos(x,"tap","hdR",(0,-3.0,-.1));P[:,1]-=.5;key3(GL_,"location",fr,P);[key(GL_,"scale",j,fr,np.maximum(.0001,k*.62)) for j in range(3)];key(GL_,"rotation_euler",1,fr,w*3)
play(hook)
save("Town-E18",12,.5)
