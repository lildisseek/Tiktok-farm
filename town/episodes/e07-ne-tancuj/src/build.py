"""«В этом городе» 07 «Не танцуй в ответ»: площадь с банкой, подоконник, свадьба, щит, водонапорная башня, школа, облака с Луной, ночной город → Town-E07.blend"""
import sys
sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep07")
from stage import *
import stage as ST,beasts as X
from world import *
SH=init("/home/claude/ep07",7);r=random.Random(7);sm=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1));sin,cos=math.sin,math.cos
GR={}                                   # наборы: имя → объекты
def put(k,*o):
    for x in o:(GR.setdefault(k,[]).extend(x) if isinstance(x,(list,tuple)) else GR.setdefault(k,[]).append(x))
    return o[0]
def lamp(k,*a,**kw):return put(k,light(*a,**kw))
VC='2f8f5a'                             # цвет козырьков
# ================================================================ A. площадь
B=MB();B.box((0,-60,-.5),(760,560,1),'86bd5f');B.cone((0,0,-.1),(0,0,.03),62,62,'cdb592',k=90);B.box((0,-150,-.03),(30,200,.12),'bda88c');B.box((0,-61,-.025),(150,16,.11),'bda88c')
for i in range(46):
    for j in range(46):
        x,y=-56+i*2.5,-56+j*2.5
        if (i+j)%2 and x*x+y*y<60**2:B.box((x,y,.036),(2.42,2.42,.012),'c2a884')
for i in range(12):
    for j in range(60):
        if (i+j)%2:B.box((-13.7+i*2.5,-62-j*2.5,.036),(2.42,2.42,.012),'b09a7e')
put("sq",obj(B,"Площадь"))
B=MB()
for k,(rr,c) in enumerate(((22.4,'d9c7a2'),(21.4,'cbb78e'),(20.4,'e2d3b0'))):B.cone((0,0,k*1.0),(0,0,k*1.0+1.0),rr,rr,c,k=72);B.cone((0,0,k+.92),(0,0,k+1.02),rr+.12,rr+.12,'efe2c6',k=72)
for i in range(36):a=2*pi*i/36;B.box((22.4*sin(a),22.4*cos(a),.5),(.16,.16,.9),'a8946c',r=(0,0,-a))
put("ped",obj(B,"Постамент"))
B=MB();B.box((0,-22.6,1.62),(23.5,.5,3.0),'7a1f1f',b=.10);B.box((0,-22.9,1.62),(22.7,.12,2.4),'c9262c',b=.05)
for x in(-10.9,10.9):
    for z in(.8,2.44):B.ball((x,-22.98,z),(.18,.10,.18),'ffcf4a',sub=1)
put("ped",obj(B,"Доска"),text("НЕ ТАНЦУЙ В ОТВЕТ",(0,-23.0,1.60),1.95,'fff3da',ex=.04))
# банка
def cyl(R_,z0,z1,n=72,prof=None):
    """боковая поверхность (только лицевые грани наружу)"""
    B=MB();v=[];f=[];Z=prof or [(z0,R_),(z1,R_)]
    for z,rr in Z:
        for i in range(n):a=2*pi*i/n;v.append((rr*sin(a),-rr*cos(a),z))
    for j in range(len(Z)-1):
        for i in range(n):f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    B.add(v,f,'ffffff',sm=True);return B
def ring(B,z,R_,h,w,c,k=72,m=0):
    v=[];f=[]
    for zz,rr in((z,R_),(z,R_+w),(z+h,R_+w),(z+h,R_)):
        for i in range(k):a=2*pi*i/k;v.append((rr*cos(a),rr*sin(a),zz))
    for j in range(4):
        for i in range(k):f.append((j*k+i,j*k+(i+1)%k,((j+1)%4)*k+(i+1)%k,((j+1)%4)*k+i))
    B.add(v,f,c,m=m,sm=False)
JP=[(.0,.985),(.03,1.),(.80,1.),(.88,.97),(.93,.88),(.965,.80),(1.,.79)]      # профиль банки: доля высоты, доля радиуса
def jar(k,c,R_,H_,big=True,lid='d8b23a',tag=None,glassc='bfeade',a=.075):
    """банка с крышкой; k — набор. Возвращает (пустышка, стекло, крышка)"""
    e=bpy.data.objects.new("Банка "+k,None);e.location=c;coll("Город").objects.link(e);n=72 if big else 40
    g=paint(cyl(R_,0,H_,n,[(z*H_,q*R_) for z,q in JP]).obj("Стекло "+k,coll("Город")),glass(glassc,a));g.parent=e
    B=MB();ring(B,0,R_*.90,H_*.014,R_*.10,'a9d9cc',n);ring(B,H_*.985,R_*.74,H_*.02,R_*.075,'a9d9cc',n);rim_=paint(B.obj("Ободки "+k,coll("Город")),glass('d8fff4',.55));rim_.parent=e
    B=MB()
    for an,w,z0,z1 in((-.62,.050,.10,.80),(-.50,.016,.16,.72),(.70,.022,.30,.78),(1.05,.05,.12,.66),(-1.25,.03,.2,.7)):       # блики
        v=[];m_=14
        for j in range(m_+1):
            t=j/m_;z=(z0+(z1-z0)*t)*H_;ww=w*min(1,4*t,4*(1-t))+.002
            for s_ in(-1,1):q=an+s_*ww;v.append((R_*1.004*sin(q),-R_*1.004*cos(q),z))
        B.add(v,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(m_)],'ffffff')
    hl=paint(B.obj("Блики "+k,coll("Город")),glass('ffffff',.30,.6));hl.parent=e
    B=MB();rl=R_*.90;B.cone((0,0,0),(0,0,H_*.062),rl,rl,lid,k=n);B.cone((0,0,H_*.062),(0,0,H_*.078),rl,rl*.93,lid,k=n);B.cone((0,0,H_*.078),(0,0,H_*.082),rl*.74,rl*.72,'c79a26',k=n)
    for i in range(44 if big else 24):q=2*pi*i/(44 if big else 24);B.box((rl*sin(q),rl*cos(q),H_*.030),(R_*.035,R_*.03,H_*.052),'f2d566',r=(0,0,-q))
    ld=B.obj("Крышка "+k,coll("Город"));ld.parent=e;ld.location=(0,0,H_*.975);return e,[g,rim_,hl],ld
JE,JG,JL=jar("sq",(0,0,PZ),JR,JH);put("jar",JG);put("lid",JL)
B=MB();B.box((0,-JR*.90-.35,JH*1.03),(17.5,.6,4.0),'245c34',b=.18);B.box((0,-JR*.90-.70,JH*1.03),(16.7,.14,3.3),'f4f0dc',b=.08);sg=obj(B,"Вывеска");sg.parent=JE;tx=text("ОГУРЦЫ",(0,-JR*.90-.80,JH*1.03),2.9,'2f7a3a',ex=.05);tx.parent=JE;put("lid",sg,tx)
B=MB()                                  # на дне: чеснок, перец горошком, укроп
q_=random.Random(3)
for i in range(9):a=q_.uniform(0,2*pi);R_=q_.uniform(9,14.5);x,y=R_*sin(a),R_*cos(a);B.ball((x,y,.9),(1.0,1.0,1.05),'f7f1e2',sub=3);B.cone((x,y,1.6),(x+.2,y,2.7),.28,.10,'e7dcc4',k=7)
for i in range(46):a=q_.uniform(0,2*pi);R_=q_.uniform(6,15.4);B.ball((R_*sin(a),R_*cos(a),.36),(.36,.36,.36),q_.choice(['2a221e','3a2c22','8a3a22']),sub=1)
for i in range(7):
    a=i*.9+.3;x,y=14.6*sin(a),14.6*cos(a)
    if y<-6:continue
    H_=9+3*(i%3);B.cone((x,y,.3),(x*.95,y*.95,H_),.30,.14,'4c8a34',k=6)
    for j in range(34):
        t=.25+.75*j/34;p=Vector((x*(1-.05*t),y*(1-.05*t),.3+H_*t));b=j*2.4;e=p+Vector((2.0*cos(b),2.0*sin(b),1.6))*(1.15-.55*t);B.cone(tuple(p),tuple(e),.12,.05,'4fa03c',k=4)
        for m_ in range(5):d_=b+(m_-2)*.55;B.cone(tuple(p+(e-p)*.75),(e.x+.7*cos(d_),e.y+.7*sin(d_),e.z+.35+.2*(m_%2)),.09,.03,['63b848','7ed05c'][m_%2],k=4)
o=obj(B,"Дно банки");o.parent=JE;o.location=(0,0,JH*.012);put("jar",o)
def crackmesh(seed,c,R_,scale,n=7,wd=.05):
    """трещина на цилиндре: лучи от точки (угол, высота)"""
    q=random.Random(seed);B=MB();a0,z0=c
    P=lambda a,z:(R_*1.007*sin(a),-R_*1.007*cos(a),z)
    for i in range(n):
        th=2*pi*i/n+q.uniform(-.3,.3);a,z=a0,z0;L=scale*q.uniform(.55,1.15);k=6
        for j in range(k):
            th+=q.uniform(-.55,.55);a2,z2=a+L/k*cos(th)/R_,z+L/k*sin(th);w=wd*scale*(1-j/k)*.5+.0045*scale;B.cone(P(a,z),P(a2,z2),w,w*.8,'ffffff',k=4)
            if q.random()<.45:t2=th+q.choice([-1,1])*q.uniform(.6,1.2);B.cone(P(a2,z2),P(a2+L/k*1.1*cos(t2)/R_,z2+L/k*1.1*sin(t2)),w*.6,.002*scale,'e8fffa',k=4)
            a,z=a2,z2
    return B
cr1=paint(crackmesh(2,(.21,25.6),JR,4.2,8,.02).obj("Трещина",coll("Город")),glow('f4fffc',1.0));cr1.parent=JE;cr2=paint(crackmesh(5,(-.35,17),JR,15,9,.012).obj("Трещина большая",coll("Город")),glow('f4fffc',1.0));cr2.parent=JE;cr3=paint(crackmesh(8,(.55,29),JR,13,8,.012).obj("Трещина большая 2",coll("Город")),glow('f4fffc',1.0));cr3.parent=JE
# осколки
def shards(k,c,R_,H_,N,sz,seed=1):
    q=random.Random(seed);L=[]
    for i in range(N):
        a=q.uniform(0,2*pi);z=q.uniform(.03,.95)*H_;s_=sz*q.uniform(.5,1.5);B=MB();P=[(s_*cos(t+q.uniform(-.4,.4)),0,s_*sin(t+q.uniform(-.4,.4))) for t in(0,2.1,4.2)]+[(p*.0,.0,0) for p in()]
        v=[(x,-.05*sz,zz) for x,_,zz in P]+[(x*.96,.05*sz,zz*.96) for x,_,zz in P];B.add(v,[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)],'ffffff');o=paint(B.obj("Осколок "+k,coll("Город")),glass(['d8fff6','eafffb','bfeee2'][i%3],.62,.35));o["p"]=(c[0]+R_*sin(a),c[1]-R_*cos(a),c[2]+z);o["a"]=a;o["z"]=z/H_;o["q"]=(q.random(),q.random(),q.random());L.append(o)
    return L
SHB=shards("sq",(0,0,PZ),JR,JH,190,2.1,4);SHW=shards("wed",JTAB,1.35,3.4,70,.30,6)
def fly(L,fr,t,v0,up,g,T0=0.,floor=.1,spin=7):
    """баллистика осколков: разлёт наружу"""
    tt=np.maximum(0,t-T0)
    for o in L:
        p=np.array(o["p"]);a=o["a"];q=o["q"];vh=v0*(.45+1.1*q[0]);vz=up*(q[1]*1.3-.15+.5*o["z"]);x=p[0]+sin(a)*vh*tt;y=p[1]-cos(a)*vh*tt;z=p[2]+vz*tt-.5*g*tt**2;hit=np.where(z<floor)[0]
        if len(hit):i=hit[0];x[i:]=x[i];y[i:]=y[i];z[i:]=floor
        m=(z>floor);sp=np.cumsum(m)/30*spin
        key3(o,"location",fr,np.stack([x,y,z],1));key3(o,"rotation_euler",fr,np.stack([sp*(q[1]-.5)*2+(~m)*(pi/2-0*sp),sp*(q[2]-.5)*2*m,-a+sp*(q[0]-.5)*2*m],1))
B=MB();q_=random.Random(9);n_=72         # после взрыва: рваный край и осколки на земле
hh=[1.2+3.4*q_.random()*(1 if i%2 else .4) for i in range(n_)]
v=[];f=[]
for i in range(n_):
    a=2*pi*i/n_;v+=[(JR*sin(a),-JR*cos(a),PZ),(JR*sin(a),-JR*cos(a),PZ+hh[i])]
for i in range(n_):j=(i+1)%n_;f.append((2*i,2*j,2*j+1,2*i+1))
B.add(v,f,'ffffff');put("piece",paint(B.obj("Рваный край",coll("Город")),glass('c4ece2',.40,.15)))
B=MB()
for i in range(420):
    a=q_.uniform(0,2*pi);R_=q_.uniform(17.5,44);s_=q_.uniform(.3,1.4)*(1.5-R_/60);x,y=R_*sin(a),-R_*cos(a);z=.10 if R_>22.6 else PZ+.06
    if abs(x)<3 and y<-40:continue
    t=q_.uniform(0,6);B.add([(x+s_*cos(t+k_*2.1+q_.uniform(-.3,.3)),y+s_*sin(t+k_*2.1),z+.05*k_) for k_ in range(3)],[(0,1,2)],'ffffff')
put("piece",paint(B.obj("Осколки на земле",coll("Город")),glass('dffff8',.6,.3)))
o=inst(JL.data,(31,-38,2.0),0,1,rot=(1.15,.3,.6),n="Крышка на земле");put("piece",o)
# дома вокруг площади: полукругом сзади, вдоль улицы и поперёк
hv,hn=houses();DAYH=[];NIGH=[];HOUT=[]
def hp(i,loc,rz,sc=1.):a=inst(hv[i%6],loc,rz,sc);b=inst(hn[i%6],loc,rz,sc);DAYH.append(a);NIGH.append(b);return a,b
for i in range(17):
    a=-1.95+3.9*i/16;R_=58;hp(i*2+i//3,(R_*sin(a),R_*cos(a),0),pi-a+pi if 0 else -a,1.15+.12*((i*5)%3))
for i in range(23):a=-2.0+4.0*i/22;R_=76;hp(i*5+1,(R_*sin(a),R_*cos(a),0),-a,1.45+.2*((i*7)%3))
for x in(-1,1):
    for j in range(15):hp(j*2+(x>0)*3+j//3,(x*20.5,-76-j*9.2,0),x*pi/2,1.1+.12*((j*7)%3-1))
    for j in range(7):hp(j+2*(x>0),(x*(29+j*9.0),-74,0),pi,1.1)
    for k_ in range(1,4):
        for j in range(12):
            if r.random()<.9:hp(r.randrange(6),(x*(30+k_*15)+r.uniform(-1,1),-90-j*11+r.uniform(-1,1),0),r.choice([0,pi,pi/2]),r.uniform(.95,1.25))
tw=towers();TWR=[]
for i in range(18):a=-1.5+3.0*i/17;R_=150+18*(i%2);TWR.append(inst(tw[(i*3)%4],(R_*sin(a),R_*cos(a),0),-a,r.uniform(.85,1.25),n="Высотка"))
put("sq",TWR);tree,pine,GRS,FLW=greens()
for x in(-1,1):
    for j in range(6):put("sq",inst(tree,(x*(38+3*(j%2)),-34+j*11,0),j,1.35,n="Дерево"))
put("skyD",clouds(40,(0,40)))
B=MB();LP=[(x*16.2,y,0) for x in(-1,1) for y in(-60,-78,-98)]+[(x*30,y,0) for x in(-1,1) for y in(-22,10)]
for x,y,_ in LP:B.cone((x,y,0),(x,y,6.6),.20,.13,'3a3f4a',k=7);B.box((x,y,7.1),(.9,.9,1.1),'ffe08a',m=1,b=.05);B.cone((x,y,7.65),(x,y,8.3),.74,.03,'3a3f4a',k=4)
put("sq",obj(B,"Фонари"))
FLG=['e8463c','ffcf4a','3f8fd8','fff6e8']
def garland(k,p0,p1,sag=3.,n=27,s=1.,flags=True,wire='4a4038'):
    B=MB();p0,p1=Vector(p0),Vector(p1);P=lambda t:p0.lerp(p1,t)-Vector((0,0,sag*4*t*(1-t)));d=(p1-p0).normalized()
    for i in range(n):
        p=P(i/(n-1))
        if i%2 and flags:B.add([tuple(p-d*.42*s),tuple(p+d*.42*s),tuple(p-Vector((0,0,.95*s)))],[(0,1,2)],FLG[(i//2)%4])
        else:B.ball(tuple(p-Vector((0,0,.12*s))),(.17*s,.17*s,.20*s),'ffe9a8',sub=1,m=1)
    for i in range(13):B.cone(tuple(P(i/13)),tuple(P((i+1)/13)),.03*s,.03*s,wire,k=4)
    return put(k,obj(B,"Гирлянда"))
STG=[]
for j in range(5):o=garland("stg",(-17,-84-j*13,13.5),(17,-84-j*13,13.5),3.2,31,1.25);STG.append((-84-j*13,o))
# упавшая башня в глубине площади
def barrel(k,col="Город",word="ВОДА"):
    """бак на боку, ось вдоль X, центр в нуле"""
    B=MB();n=40;v=[];f=[];c=[];Z=[(-TL/2,TR*.93),(-TL/2+.5,TR),(TL/2-.5,TR),(TL/2,TR*.93)]
    for x,rr in Z:
        for i in range(n):a=2*pi*i/n;v.append((x,rr*cos(a),rr*sin(a)))
    for j in range(3):
        for i in range(n):f.append((j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n));c.append(['8fb3c9','86a9bf'][i%2])
    f+=[tuple(range(n)),tuple(range(3*n,4*n))[::-1]];c+=['7797ac','7797ac'];B.add(v,f,c)
    for x in(-TL/2+.8,-TL/6,TL/6,TL/2-.8):
        for i in range(n):a=2*pi*i/n;b=2*pi*(i+1)/n;B.cone((x,(TR+.05)*cos(a),(TR+.05)*sin(a)),(x,(TR+.05)*cos(b),(TR+.05)*sin(b)),.17,.17,'56738a',k=5)
        for i in range(20):a=2*pi*i/20;B.ball((x,(TR+.18)*cos(a),(TR+.18)*sin(a)),(.12,.12,.12),'d5e2ea',sub=1,sm=False)
    for x in(-1,1):B.cone((x*TL/2,0,0),(x*(TL/2+1.6),0,0),TR*.93,.5,'b3472f',k=n)
    B.cone((TL*.25,0,TR-.1),(TL*.25,0,TR+.9),.9,.9,'56738a',k=14)
    o=B.obj("Бак "+k,coll(col));t=text(word,(0,-TR-.34,.2),3.0,'fff6e8',ex=.12);t.parent=o;me=t;return o,[o,t]
def frame(k,H_=19.):
    """вышка: четыре ноги с раскосами, основание в нуле, вверх по z"""
    B=MB();c='6f4a34';w0,w1=4.6,3.4;L=[]
    for sx in(-1,1):
        for sy in(-1,1):B.cone((sx*w0,sy*w0*.8,0),(sx*w1,sy*w1*.8,H_-TR+.6),.34,.30,c,k=8)
    for j in range(4):
        z0,z1=(H_-TR)*j/4,(H_-TR)*(j+1)/4;a,b=w0+(w1-w0)*j/4,w0+(w1-w0)*(j+1)/4
        for sy in(-1,1):B.cone((-a,sy*a*.8,z0),(b,sy*b*.8,z1),.14,.14,'8a6248',k=6);B.cone((a,sy*a*.8,z0),(-b,sy*b*.8,z1),.14,.14,'8a6248',k=6);B.cone((-b,sy*b*.8,z1),(b,sy*b*.8,z1),.20,.20,c,k=6)
        for sx in(-1,1):B.cone((sx*a,-a*.8,z0),(sx*b,b*.8,z1),.14,.14,'8a6248',k=6);B.cone((sx*b,-b*.8,z1),(sx*b,b*.8,z1),.20,.20,c,k=6)
    B.box((0,0,H_-TR+.3),(9.4,8.4,.5),'9a6c4c',b=.05);o=B.obj("Вышка "+k,coll("Город"));return o
o,L=barrel("площадь");o.location=(-15.5,-29,TR);o.rotation_euler=(0,0,.10);put("tank2",L);fr_=frame("площадь");fr_.location=(-30,-14,2.6);fr_.rotation_euler=(1.5,0,1.1);put("tank2",fr_)
# ================================================================ толпа
P_up,P_dn=people();P_vis=[mesh(person(80+k,0,VC if k%3 else ['c8442f','2f5fa8','e0a82e'][k//3%3]),"Житель в козырьке") for k in range(10)]
def crowd(k,me,N,box,look,bounce=False,seed=1,ex=None,sc=1.,md=1.75,rzr=.25):
    q=random.Random(seed);P=[];x0,x1,y0,y1=box;tr=0
    while len(P)<N and tr<N*40:
        tr+=1;x,y=q.uniform(x0,x1),q.uniform(y0,y1)
        if ex and ex(x,y):continue
        if any((x-a)**2+(y-b)**2<(md*sc)**2 for a,b in P[-220:]):continue
        P.append((x,y));lk=look(x,y) if callable(look) else look;put(k,folk(me[q.randrange(len(me))],x,y,0,lk,bounce,sc))
    return P
rnd=lambda x,y:(x+r.uniform(-9,9),y+r.uniform(-9,9))
ped=lambda x,y:x*x+y*y<24.5**2
crowd("down",P_vis,66,(-34,34,-62,-22),rnd,seed=3,ex=lambda x,y:ped(x,y) or (abs(x)<3.4 and -56<y<-36) or (abs(x)<12.5 and y>-38) or (abs(x)>17 and y<-58))
crowd("downS",P_vis,40,(-15,15,-108,-64),rnd,seed=5,ex=lambda x,y:abs(x)<2.6)      # улица за спиной у площади
WALK=[]                                 # идут мимо и не смотрят
for i in range(34):
    s_=1 if i%2 else -1;y=-26.5-(i%9)*3.4-r.uniform(0,1.2);x=r.uniform(-34,34);o=inst(P_vis[i%10],(x,y,0),pi/2*(-s_) if 0 else (pi/2 if s_>0 else -pi/2),r.uniform(.93,1.05),"Толпа","Прохожий");o["x"]=x;o["s"]=s_;o["v"]=r.uniform(2.6,3.8);o["ph"]=r.random();WALK.append(o)
put("walk",WALK)
crowd("up",P_up+P_up+P_dn[:4],190,(-36,36,-72,-24),(0,0),True,seed=7,ex=lambda x,y:ped(x,y) or (abs(x)<6.2 and -61<y<-34) or (abs(x)>15 and y<-60))
crowd("upS",P_up,60,(-15,15,-128,-73),(0,0),True,seed=8,ex=lambda x,y:abs(x)<3.2)
crowd("many",P_up+P_up+P_dn[:4],820,(-54,54,-140,34),(0,0),True,seed=9,md=1.5,ex=lambda x,y:ped(x,y) or (abs(x)<37 and -73<y<-23) or (y<-66 and abs(x)>15.5) or x*x+y*y>57**2 and y>-66)
crowd("kids",P_up,44,(-15,15,-43,-27),(0,-80),True,seed=11,sc=.80,md=2.0,ex=lambda x,y:ped(x,y))
# летающие и упавшие козырьки
B=MB();cast.visor(B,dict(top=.1,hw=1.30,hd=1.24),VC);VM=[mesh(B,"Козырёк")]
for c in('c8442f','2f5fa8','e0a82e'):B=MB();cast.visor(B,dict(top=.1,hw=1.30,hd=1.24),c);VM.append(mesh(B,"Козырёк"))
def vfly(k,N,box,z0,seed):
    q=random.Random(seed);L=[]
    for i in range(N):o=inst(VM[q.choice([0,0,1,2,3])],(0,0,0),0,1,"Толпа","Козырёк в воздухе");o["p"]=(q.uniform(*box[:2]),q.uniform(*box[2:]),z0);o["q"]=[q.random() for _ in range(5)];L.append(o)
    put(k,L);return L
VF1=vfly("visfly",46,(-9,9,-60,-37),6.0,2);VF2=vfly("air",90,(-34,34,-70,-24),6.5,3);VF3=vfly("visfall",26,(-5.5,5.5,-57.5,-44),0,4)
VOWN=[inst(VM[0],(0,0,0),0,1,"Толпа","Козырёк") for _ in range(4)];put("vown",VOWN)       # козырьки, которые надевают и сбрасывают актёры
# ================================================================ B. подоконник
Y0=.9;B=MB();X=HX;wl='6f9fc4';tr='fff4e0'
for x0,x1,z0,z1 in((-14,-5.2,-2,20),(5.2,14,-2,20),(-5.2,5.2,-2,4.5),(-5.2,5.2,12.6,20)):B.box((X+(x0+x1)/2,Y0+.6,(z0+z1)/2),(x1-x0,1.0,z1-z0),wl,b=.03)
for i in range(14):
    for sx in(-1,1):B.box((X+sx*(9.6),Y0+.05,-1.4+i*1.5),(8.8,.10,.10),'5f8db2')
for sx in(-1,1):B.box((X+sx*5.35,Y0-.05,8.5),(.75,.5,8.9),tr,b=.05);B.box((X+sx*7.1,Y0-.15,8.4),(2.7,.35,8.6),'d9604a',b=.06);[B.box((X+sx*7.1,Y0-.36,5.0+j*.85),(2.1,.08,.55),'c24f3b') for j in range(9)]
B.box((X,Y0-.05,12.85),(12.2,.6,.9),tr,b=.06);B.box((X,Y0-.35,13.45),(12.8,1.2,.3),tr,b=.05);B.box((X,-.35,4.78),(12.6,3.0,.44),tr,b=.07);B.box((X,-.3,4.35),(12.0,2.6,.5),'e6d8bd',b=.05)
B.box((X,9,8),(24,.4,20),'e9c58c');B.box((X-11,5,8),(.4,9,20),'d8b276');B.box((X+11,5,8),(.4,9,20),'d8b276');B.box((X,5,-.1),(24,9,.2),'a3663a');B.box((X,5,16),(24,9,.3),'f2dcb0')
B.box((X-2.6,8.7,9.2),(4.4,.2,3.2),'8a5228',b=.06);B.box((X-2.6,8.58,9.2),(3.9,.05,2.7),'9fd8ee');B.ball((X-3.2,8.54,8.7),(1.0,.05,.8),'5fae4a',sub=2);B.box((X+6.0,8.2,7.2),(4.6,1.6,.2),'8a5228')
for i in range(7):B.box((X+4.3+i*.52,8.0,7.95+.12*(i%3)),(.42,1.1,1.4+.24*(i%3)),['d8343a','2f6fc0','ffcf4a','3f8f4a','8f5ac0'][i%5])
B.cone((X-4.0,-.3,5.0),(X-4.0,-.3,6.1),.62,.86,'c8643a',k=16);B.cone((X-4.0,-.3,6.05),(X-4.0,-.3,6.3),.95,.95,'d9764a',k=16)      # герань
for i in range(16):a=i*2.4;R_=.25+.045*i;B.ball((X-4.0+R_*cos(a),-.3+R_*.7*sin(a),6.7+.08*(i%5)),(.36,.30,.24),['4f9434','63b04a'][i%2],sub=1,sm=False)
for i in range(7):a=i*.9;B.cone((X-4.0,-.3,6.5),(X-4.0+.7*cos(a),-.3+.4*sin(a),7.8+.2*(i%2)),.04,.03,'4f9434',k=4);B.ball((X-4.0+.7*cos(a),-.3+.4*sin(a),7.9+.2*(i%2)),(.33,.30,.28),['ff4f5a','ff8aa0'][i%2],sub=1,sm=False)
put("home",obj(B,"Окно"))
je,jg,jl=jar("подоконник",(SILL[0],SILL[1],5.0),1.62,3.95,False);put("home",jg,jl)
B=MB();B.box((X+.95,-2.02,3.35),(3.3,.14,1.35),'fff8e4',b=.06);[B.cone((X+.95+sx*1.2,-1.95,4.0),(X+.95+sx*1.2,-1.85,4.7),.03,.03,'5a4a3a',k=4) for sx in(-1,1)];put("home",obj(B,"Табличка"),text("ДЕНЬ 1",(X+.95,-2.12,3.35),.82,'c0262c',ex=.01))
for i in range(9):put("home",inst(tree,(X-16+i*4.1,-1.5-.6*(i%2),-6.5),i,1.25,n="Куст"))
lamp("home","POINT","Комната",(X+1,4.5,12),240,(1,.86,.64),size=2);lamp("home","POINT","Лицо",(X+2.6,-5.0,8.0),60,(1,.86,.66),size=1.5)
# ================================================================ C. свадьба
X=WX;B=MB();B.box((X,0,-.5),(120,90,1),'5f8a4a');B.box((X,-6,.05),(26,24,.24),'c48a52')
for i in range(22):B.box((X-12.4+i*1.18,-6,.18),(1.12,23.8,.05),['b87c46','c89258','ae7440'][i%3])
B.box((X,4,1.75),(18,2.9,3.1),'fbf7ee',b=.10);B.box((X,4,3.28),(18.6,3.3,.14),'ffffff',b=.05)
for i in range(19):B.ball((X-9+i,2.32,2.75-.32*abs(sin(i*pi/3))),(.55,.12,.34),['ffb8d0','ffffff'][i%2],sub=2)
for i,x in enumerate((-7.6,-5.0,-2.6,2.6,5.0,7.6)):
    B.cone((X+x,3.3,3.36),(X+x,3.3,3.44),.62,.70,'ffffff',k=20);B.ball((X+x,3.3,3.6),(.42,.42,.24),['e0913a','c8402a','8fbf4a'][i%3],sub=2)
    B.cone((X+x+.75,4.2,3.36),(X+x+.75,4.2,4.5),.16,.16,['2f7a3a','7a1f2a'][i%2],k=10);B.cone((X+x+.75,4.2,4.5),(X+x+.75,4.2,5.0),.16,.07,['2f7a3a','7a1f2a'][i%2],k=10)
for k_,(rr,c) in enumerate(((1.25,'fff6f0'),(.95,'ffd8e4'),(.62,'fff6f0'))):B.cone((X-8.0+.0,4.6,3.35+k_*.72),(X-8.0,4.6,4.05+k_*.72),rr,rr,c,k=24)
for sx in(-1,1):B.cone((X+sx*8.6,8.6,0),(X+sx*8.6,8.6,12.6),.22,.20,'f4ead4',k=8)
for i in range(44):
    a=pi*i/43;x,z=8.6*cos(a),12.4+2.9*sin(a);B.ball((X+x,8.5+r.uniform(-.2,.2),z),(.62,.55,.60),r.choice(['ffffff','ffb8d0','ff8ab0','fff2c8']),sub=1,sm=False)
    if i%2:B.ball((X+(1 if x>0 else -1)*8.6,8.4,.6+i*.27),(.5,.46,.5),r.choice(['ffffff','ffb8d0','ff8ab0']),sub=1,sm=False)
B.box((X,8.9,11.0),(12.4,.24,2.5),'fff6ee',b=.12);put("wed",obj(B,"Свадьба"),text("ГОРЬКО!",(X,8.72,11.0),1.75,'d8344a',ex=.05))
je,WG,wl_=jar("свадьба",(JTAB[0],JTAB[1],3.35),1.35,3.4,False);put("wjar",WG,wl_)
wcr=paint(crackmesh(3,(-2.55,1.9),1.35,1.1,8,.022).obj("Трещина свадебная",coll("Город")),glow('f4fffc',1.2));wcr.parent=je
for j,(y0,y1) in enumerate(((8.6,-17),(8.6,-17))):garland("wed",(X-(1 if j else -1)*13,y0,13.2),(X+(1 if j else -1)*13,y1,11.6),2.6,37,1.05,False)
for y in(-17.5,-9):garland("wgar",(X-13,y,14.6),(X+13,y,14.6),2.4,31,1.1,True)
B=MB();[B.cone((X+sx*13,y,0),(X+sx*13,y,14.8),.18,.14,'6a4a34',k=7) for sx in(-1,1) for y in(-17.5,-9,1,8.6)];put("wed",obj(B,"Столбы"))
for i in range(13):put("wed",inst(hn[(i*2)%6],(X-54+i*9,-42,0),pi,1.15),inst(hn[(i*2+1)%6],(X-54+i*9,34,0),0,1.2))
gq=random.Random(5)
for i in range(34):
    sx=1 if i%2 else -1;x,y=X+sx*gq.uniform(9.5,15),gq.uniform(-20,1.5);put("wed",folk(gq.choice(P_up+P_dn),x,y,0,(X,-6),True))
for i in range(20):x=X-14+i*1.5;put("wback",folk(gq.choice(P_up),x+gq.uniform(-.3,.3),-20-gq.uniform(0,3),0,(X,4),True))
put("wed",light("SPOT","Свадебный софит",(X-9,-20,15),7000,(1,.84,.60),sh=True,size=.6,spot=1.1,at=(X,-3,3)),light("SPOT","Свадебный софит 2",(X+11,-18,13),2600,(1,.62,.80),size=.8,spot=1.2,at=(X,0,4)),light("POINT","Стол",(X,.5,9),900,(1,.80,.50),size=1.2),light("POINT","Стол сзади",(X,12,9),700,(1,.72,.60),size=1.2),light("POINT","Гости",(X-12,-8,9),500,(1,.75,.45),size=1),light("POINT","Гости 2",(X+12,-8,9),500,(1,.75,.45),size=1))
put("wburst",light("SPOT","Свет на монстра",(X+7,-24,7),16000,(1,.86,.62),sh=True,size=.8,spot=.95,at=(X,4,11)),light("POINT","Контур монстра",(X-9,12,15),2600,(.70,.75,1),size=1.5))
# ================================================================ D. щит с огурцами
X=BX;B=MB();B.box((X,30,-1),(200,90,2),'86bd5f')
for sx in(-1,1):B.box((X+sx*4.6,.6,3),(.6,.6,12),'6a4526',b=.06)
B.box((X,.35,9.4),(13.2,.5,16.4),'5a3a22',b=.16);B.box((X,.05,9.4),(12.4,.16,15.6),'23423a',b=.08)
for i in range(26):B.box((X+r.uniform(-5.8,5.8),-.04,r.uniform(2.2,16.8)),(r.uniform(.6,2.2),.01,.03),'2f5248',r=(0,r.uniform(-.2,.2),0))
B.box((X,-.35,1.75),(12.8,.9,.22),'7a5232',b=.05);B.box((X-3.4,-.55,1.93),(1.0,.24,.2),'ffffff',b=.04);B.box((X-1.8,-.6,1.93),(.8,.24,.2),'ffd24a',b=.04)
put("board",obj(B,"Щит"),text("1 ОТВЕТ =",(X-1.9,-.10,15.9),1.35,'fff3da',ex=.02),text("ВДВОЕ",(X+3.9,-.10,15.9),1.35,'ffcf4a',ex=.02))
def pick2d(h):
    """огурец-монстрик на доске, высота h, стоит на нуле"""
    B=MB();k=h/8.;B.ball((0,-.18,4*k),(1.62*k,.34*min(1,k*2),4*k),'4f9c33',sub=3);B.ball((0,-.30,3.4*k),(1.05*k,.30*min(1,k*2),2.9*k),'8fd05c',sub=3)
    for sx in(-1,1):
        B.ball((sx*.62*k,-.62*max(.55,k),6.0*k),(.52*k,.16*k+.05,.52*k),'fffdf6',sub=2);B.ball((sx*.62*k,-.62*max(.55,k)-.16*k-.05,6.0*k),(.21*k,.05,.21*k),'140a10',sub=2);B.box((sx*.62*k,-.66*max(.55,k),6.66*k),(1.0*k,.12,.17*k),'24521a',r=(0,-sx*.3,0))
        B.cone((sx*1.45*k,-.2,4.6*k),(sx*2.35*k,-.2,6.1*k),.26*k,.22*k,'3f8429',k=8);B.ball((sx*2.4*k,-.2,6.25*k),(.36*k,.28*k,.36*k),'3f8429',sub=2)
    B.box((0,-.62*max(.55,k),4.75*k),(1.5*k,.14,.46*k),'14060f',b=.02)
    for i in range(6):B.cone(((-.62+i*.25)*k,-.72*max(.55,k)-.03,4.98*k),((-.62+i*.25)*k,-.74*max(.55,k)-.03,4.66*k),.11*k,.004,'fffbe8',k=5)
    for i in range(5):a=-.8+i*.4;B.cone((0,-.18,7.8*k),(1.0*k*sin(a),-.18,8.7*k),.07*k,.02*k,'63b848',k=4)
    return B
PK=[]
for i,(h,x,lb) in enumerate(((1.35,-5.35,"1"),(2.7,-3.95,"×2"),(5.4,-1.35,"×4"),(10.6,3.25,"×8"))):
    o=pick2d(h).obj("Огурец на щите",coll("Город"));o.location=(X+x,-.1,3.05);t=text(lb,(X+x,-.12,2.48),.80,'ffcf4a',ex=.02);PK.append((o,t));put("pk",o,t)
for i in range(9):put("board",inst(tree,(X-34+i*8.5,22+4*(i%2),0),i,1.8,n="Дерево"))
# ================================================================ E. башня
X=TX;B=MB();B.box((X,40,-.5),(260,260,1),'86bd5f');B.box((X,-6,-.03),(64,46,.12),'cdb592')
for i in range(26):
    for j in range(18):
        if (i+j)%2:B.box((X-31+i*2.5,-28+j*2.5,.036),(2.42,2.42,.012),'c2a884')
for sx in(-1,1):
    for sy in(-1,1):B.box((X+sx*4.6,TB[1]+sy*3.7,.3),(1.6,1.6,.7),'9a9088',b=.06)
put("tower",obj(B,"Двор"))
TE=bpy.data.objects.new("Башня",None);TE.location=TB;coll("Город").objects.link(TE);tf=frame("двор");tf.parent=TE;tk,tkL=barrel("двор");tk.parent=TE;tk.location=(0,0,19.);put("tower",tf);put("tstand",tkL)
bk,bkL=barrel("упавший");put("tfall",bkL)              # отдельный бак: лежит, поднимается
hq=random.Random(8)
for i in range(11):put("tower",inst(hv[(i*2+1)%6],(X-46+i*9.2,31+hq.uniform(-1,1),0),0,1.15+.12*(i%3)))
for i in range(10):put("tower",inst(hv[(i*5)%6],(X-48+i*10.5,46,0),0,1.6))
for x in(-1,1):
    for j in range(5):put("tower",inst(hv[(j*3+(x>0))%6],(X+x*30,-20+j*9,0),x*pi/2,1.1))
for i in range(8):put("tower",inst(tree,(X-27+i*7.6+(8 if i>3 else 0),23,0),i,1.2,n="Дерево"))
for i in range(6):put("tower",inst(tw[i%4],(X-90+i*36,110,0),0,1.0))
cb=random.Random(4)
for i in range(16):put("tower",inst(G.cloudmesh,(X-190+i*26,260+cb.uniform(-20,40),cb.uniform(70,150)),cb.uniform(-.3,.3),cb.uniform(7,12),"Небо","Облако"))
# кран: башня, стрела на оси, трос
B=MB();CX_,CY_=X+15.5,9.
for z in range(12):
    for sx in(-1,1):
        for sy in(-1,1):B.cone((CX_+sx*.9,CY_+sy*.9,z*2),(CX_+sx*.9,CY_+sy*.9,z*2+2),.14,.14,'f2b21c',k=5)
    B.cone((CX_-.9,CY_-.9,z*2),(CX_+.9,CY_-.9,z*2+2),.09,.09,'d99a12',k=4);B.cone((CX_+.9,CY_-.9,z*2),(CX_-.9,CY_-.9,z*2+2),.09,.09,'d99a12',k=4)
B.box((CX_,CY_,.4),(4.6,4.6,.8),'8d8478',b=.06);B.box((CX_,CY_-.4,24.6),(2.6,2.8,2.2),'f2b21c',b=.10);B.box((CX_-.3,CY_-1.85,24.8),(1.7,.12,1.3),'9fd8ee',b=.03);put("crane",obj(B,"Кран"))
B=MB()
for i in range(12):
    x0,x1=-i*1.75,-(i+1)*1.75
    for y,z in((-.55,0),(.55,0),(0,1.0)):B.cone((x0,y,z),(x1,y,z),.12,.12,'f2b21c',k=5)
    B.cone((x0,-.55,0),((x0+x1)/2,0,1.0),.07,.07,'d99a12',k=4);B.cone(((x0+x1)/2,0,1.0),(x1,-.55,0),.07,.07,'d99a12',k=4)
B.box((-10.5,-.62,.35),(6.6,.10,1.0),'c0262c',b=.02);boom=obj(B,"Стрела");boom.location=(CX_-1.0,CY_,25.6);tt=text("НАДЁЖНО",(-10.5,-.70,.35),.80,'fff3da',ex=.02);tt.parent=boom;put("crane",boom,tt)
B=MB();B.cone((0,0,0),(0,0,-12.6),.07,.07,'3a3f4a',k=5);B.box((0,0,-12.9),(1.0,.8,.8),'3a3f4a',b=.08);[B.cone((.45*cos(1.0+i*.5),0,-13.7+.45*sin(1.0+i*.5)),(.45*cos(1.5+i*.5),0,-13.7+.45*sin(1.5+i*.5)),.13,.13,'c9ced6',k=6) for i in range(9)];cable=obj(B,"Трос");put("crane",cable)
PSH=[]                                  # сорок человек
for i in range(27):
    row=i//9;x=X-3.4+(i%9)*2.35+(row%2)*1.1;y=-10.5-row*2.0;o=inst(P_up[(i*5)%16],(x,y,0),pi,hq.uniform(.93,1.05),"Толпа","Толкает",rot=(-.30,0,pi));o["ph"]=hq.random();PSH.append(o)
put("push",PSH)
B=MB();B.box((X+3.6,-5.8,.07),(9.4,.16,.03),'ffffff');B.box((X+3.6,-6.25,.07),(9.4,.16,.03),'ffd24a')          # мел: было и стало
for i in range(3):B.cone((X+.2+i*3.4,-6.95,.10),(X+.2+i*3.4,-6.35,.10),.22,.01,'ffffff',k=3)
put("line",obj(B,"Мел"));put("line",text("БЫЛО",(X+6.4,-5.35,.10),.72,'ffffff',rot=(0,0,0),ex=.01),text("СТАЛО",(X+6.4,-6.85,.10),.72,'ffd24a',rot=(0,0,0),ex=.01))
B=MB();cr_=random.Random(3)             # вмятина и пыль на месте бака
B.cone((X,-2,-.02),(X,-2,.05),8.6,8.6,'a5906c',k=40);B.cone((X,-2,.04),(X,-2,.07),7.2,7.2,'8f7b5a',k=40)
for i in range(46):a=cr_.uniform(0,6.28);R_=cr_.uniform(6.2,9.4);k=cr_.uniform(.25,.85);B.box((X+R_*cos(a),-2+R_*sin(a)*.8,k*.3),(k*1.3,k,k*.8),cr_.choice(['c2a884','a5906c','8d8478']),r=(cr_.uniform(-.4,.4),cr_.uniform(-.4,.4),cr_.uniform(0,3)),b=.06)
put("crater",obj(B,"Вмятина"))
DS=MB()
for i in range(10):a=i*.63;DS.ball((.9*cos(a),.9*sin(a),0),(.42,.42,.30),'d8c09a',sub=2)
dm=mesh(DS,"Пыль");DUST=[inst(dm,(0,0,0),i,1,"Толпа","Пыль") for i in range(14)];put("dust",DUST)
NUM={}
for w in("41","42","43","99"):
    h_=1.5 if w!="99" else 1.9;NUM[w]=text(w,(0,0,0),h_,'ffd24a',ex=.05);b_=text(w,(.0,-.0,-.10),h_,'3a1c10',rot=(0,0,0),ex=.10);b_.data.offset=.055;b_.parent=NUM[w];put("num",NUM[w],b_)
# ================================================================ F. школа
X=SX;B=MB();B.box((X,0,-.5),(300,300,1),'86bd5f');B.box((X,-62,-.03),(90,74,.12),'cdb592')
for i in range(30):
    for j in range(28):
        if (i+j)%2:B.box((X-36+i*2.5,-96+j*2.5,.036),(2.42,2.42,.012),'c2a884')
put("school",obj(B,"Двор школы"))
def school():
    B=MB();w='f0c878';B.box((0,0,5.5),(27,8,11),w,b=.05);B.box((0,0,.8),(27.3,8.3,1.6),'a8584a',b=.05);B.box((0,0,11.2),(27.8,8.8,.6),'fff4e0',b=.06);B.box((0,-3.3,12.6),(9.4,2.4,3.4),w,b=.05);B.box((0,-3.4,14.4),(10,2.8,.4),'fff4e0',b=.05)
    for f in range(2):
        for i in range(8):
            x=-11.8+i*3.37
            if abs(x)<2.6 and f==0:continue
            z=3.9+f*4.2;B.box((x,-4.04,z),(2.3,.12,2.7),'fff4e0');B.box((x,-4.12,z),(1.95,.1,2.35),'8fd0ea');B.box((x,-4.18,z),(.10,.06,2.35),'fff4e0');B.box((x,-4.18,z+.3),(1.95,.06,.10),'fff4e0')
    B.box((0,-4.1,2.4),(3.8,.3,4.6),'fff4e0',b=.05);B.box((0,-4.3,2.2),(3.1,.12,4.1),'8a4a34');B.box((0,-4.38,2.2),(.10,.06,4.1),'5a2f22');[B.box((0,-5.2-i*.7,.55-.2*i),(5.6,.75,.3),'cfc2ae') for i in range(3)];B.cone((0,-3.3,14.4),(0,-3.3,19),.10,.08,'8d95a3',k=6);B.box((1.3,-3.3,18.2),(2.6,.06,1.5),'e8463c');return B
so=school().obj("Школа",coll("Город"));so.location=(X-4.5,-21,0);put("school",so);t=text("ШКОЛА",(X-4.5,-21-4.62,12.65),2.0,'b3472f',ex=.05);put("school",t)
for i in range(14):put("school",inst(hv[(i*5+2)%6],(X-74+i*11.5,36+3*(i%2),0),0,1.45))
for i in range(12):put("school",inst(tw[(i*3)%4],(X-150+i*28,150,0),0,1.0))
for i in range(12):
    x=X-44+i*8.0
    if abs(x-X+2)>17:put("school",inst(tree,(x,-24-3*(i%2),0),i,1.3,n="Дерево"))
for i in range(16):put("school",inst(G.cloudmesh,(X-190+i*26,280+cb.uniform(-20,40),cb.uniform(70,190)),cb.uniform(-.3,.3),cb.uniform(7,12),"Небо","Облако"))
for i in range(22):x,y=X-14+cb.uniform(0,30),-62+cb.uniform(0,18);put("school",folk(cb.choice(P_up),x,y,0,(X,0),True,.9))
# ================================================================ G. над облаками
def nightcloud():
    m=bpy.data.materials.new("Облако ночь");m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=lin('8f98cc');b.inputs["Roughness"].default_value=1;b.inputs["Emission Color"].default_value=lin('5a64a8');b.inputs["Emission Strength"].default_value=.16;me=G.cloudmesh.copy();me.materials.clear();me.materials.append(m);return me
NCL=nightcloud();cq=random.Random(14);X=CX
for i in range(150):
    x,y=X+cq.uniform(-120,120),cq.uniform(-34,190);k=cq.uniform(3.2,6.2)*(1+max(0,y)/160)
    if abs(x-X)<15 and -20<y<16:k=cq.uniform(2.0,2.7)
    put("cloud",inst(NCL,(x,y,cq.uniform(-7,-2.2)-k*.55),cq.uniform(-.5,.5),(k*1.25,k*1.1,k*.85),"Небо","Облако ночное"))
B=MB();B.box((X,120,-14),(520,460,1),'5a639c');put("cloud",obj(B,"Дно облаков"))
def stars(k,c,N,seed,R_=420,zmin=.05):
    q=random.Random(seed);B=MB()
    for i in range(N):
        a=q.uniform(-1.5,1.5);e=q.uniform(zmin,1.35);d=Vector((sin(a)*cos(e),cos(a)*cos(e),sin(e)));p=Vector(c)+d*R_;s_=q.choice([.5,.6,.8,1.25]);B.ball(tuple(p),(s_,)*3,q.choice(['ffffff','fff0c0','cfe0ff']),sub=1,m=1,sm=False)
    return put(k,obj(B,"Звёзды","Небо"))
stars("cloud",(CX,0,0),260,3)
MSH=light("SPOT","Луна светит",(CX-34,-40,70),60000,(1,.93,.74),sh=True,size=3,spot=.9,at=(MOONP[0],64,24));put("cloud",MSH,light("POINT","Лунный свет на монстра",(CX+15,34,30),26000,(1,.90,.66),size=6),light("POINT","Синий свет",(CX-22,-26,24),7000,(.45,.58,1),size=5),light("POINT","Лицо монстра",(CX+10,-34,20),5200,(.80,.84,1),size=4))
# ================================================================ H. финал: ночной город
X=NX;B=MB();B.box((X,-4,-.6),(26,14,1.2),'4f7a44',b=.2);B.box((X,150,-34),(900,420,2),'2f3f56');put("final",obj(B,"Холм"))
for i in range(60):put("final",inst(GRS[i%3],(X-12+cq.uniform(0,24),-4+cq.uniform(-5,5.8),0),cq.uniform(0,6),cq.uniform(.5,.9),n="Трава"))
for j in range(8):
    for i in range(13+j):
        put("final",inst(hn[(i*7+j*3)%6],(X-(12+j)*6.2+i*12.4+cq.uniform(-1.5,1.5),24+j*15+cq.uniform(-2,2),-33+j*.6),cq.choice([0,0,pi/2,-pi/2]),1.35+.1*(j%3),n="Дом ночной"))
stars("final",(NX,0,40),200,6,700,.02)
B=MB()
for i in range(90):x,y=X+cq.uniform(-90,90),cq.uniform(22,140);B.ball((x,y,-33+cq.uniform(16,24)*0+8.5),(.30,.30,.36),'ffd98a',sub=1,m=1,sm=False)
put("final",obj(B,"Огни"));put("final",light("SPOT","Лунища",(NX+10,-60,120),900000,(1,.93,.74),size=8,spot=1.6,at=(NX+6,330,165)),light("POINT","Контур героев",(NX+3,8,12),1500,(1,.90,.62),size=2),light("POINT","Синий на героев",(NX-6,-16,9),520,(.55,.66,1),size=2),light("POINT","Свет на крыши",(NX,60,60),52000,(1,.90,.64),size=12))
# ночная площадь
put("sqN",light("SPOT","Прожектор",(-40,-120,60),90000,(.70,.78,1),sh=True,size=2,spot=.9,at=(0,20,12)),*[light("POINT","Фонарь",(x*.94,y,7.6),900,(1,.72,.38),size=.6) for x,y,_ in LP])
# ================================================================ актёры
FACES={"monster":lambda n,c,D:X_.beast(n,c,D,X_.PICKLE),"moon":lambda n,c,D:X_.ball_man(n,c,D,2.35,3.6,dict(X_.MOON,glow=0))}
X_=sys.modules["beasts"];ACT=cast_all(FACES);cP=coll("Реквизит");HT=dict(top=5.98,hw=1.30,hd=1.24)
VIS_={};LAC={}
for n in ACT:
    if n in("monster","moon"):continue
    B=MB();k=.12 if n in("hero","cop","courier","surgeon") else .06;cast.visor(B,dict(HT,top=5.98+k,hw=1.30+(.22 if n in("hero","cop","surgeon","mama") else .10),hd=1.24+(.22 if n in("hero","cop","surgeon","mama") else .10)),VC if n not in("courier","gran") else {'courier':'c8442f','gran':'2f5fa8'}[n]);o=B.obj("Козырёк "+n,cP);bonechild(o,ACT[n][0],"head");VIS_[n]=o
    for kd in("double","loose"):
        L=[]
        for x,b in((-.49,"ftR"),(.49,"ftL")):B=MB();cast.laces(B,x,-.55,.36,kd,'ff4f3a' if n!="gran" else 'ffd24a',1.05);o=B.obj("Шнурки "+n,cP);bonechild(o,ACT[n][0],b);L.append(o)
        LAC[n,kd]=L
cam=camera();sky(("day","night","dawn"));G.beat=dict(brk=(60/98,.0),shoot=(60/98,.0),bobo=(.46,.0),zany=(.5,.0),dfresh=(.5,.0))
SPK=[]                                  # искры сварки
B=MB();[B.cone((0,0,0),(cos(i*1.05)*1.0,-.2,sin(i*1.05)*1.0),.06,.004,'fff2b0',k=4,m=1) for i in range(6)];B.ball((0,0,0),(.18,.18,.18),'ffffff',sub=1,m=1);sp_=mesh(B,"Искра");SPK=[inst(sp_,(0,0,0),0,1,"Реквизит","Искра") for _ in range(6)]
WLD=[light("POINT","Сварка",(0,0,0),0,(.75,.86,1),size=.3) for _ in range(3)];WP=[(-5.2,-23.0,1.6),(1.0,-23.6,1.6),(7.0,-22.9,1.6)]
B=MB();[B.ball((cos(i*2.4)*.3*i**.5,sin(i*2.4)*.2,.12*i),(.13,.13,.13),'fff2b0',sub=1,m=1) for i in range(2)]
# ================================================================ проигрыватель
def hook(q,x):
    f0,n,fr,u,t=x.f0,x.n,x.fr,x.u,x.t;st=q["set"];g=lambda k,d=0:q.get(k) if q.get(k) is not None else d;ni=bool(q.get("night"));sq=st=="sq";cw=g("crowd")
    for k in("home","wed","board","tower","school","cloud","final"):vis(GR[k],f0,st==k)
    vis(GR["sq"]+GR["ped"],f0,sq);vis(DAYH,f0,sq and not ni);vis(NIGH,f0,sq and ni);vis(GR["skyD"],f0,sq and not ni);vis(GR["sqN"],f0,sq and ni);jr=sq and bool(g("jar"));vis(GR["jar"],f0,jr);vis(GR["lid"],f0,jr or "shards" in q)
    vis(GR["piece"],f0,sq and bool(g("pieces")) and "shards" not in q);vis(SHB,f0,"shards" in q);vis(GR["tank2"],f0,bool(g("tank2")));vis(GR["wback"],f0,st=="wed" and x.p[0][1]>0);vis(GR["pk"],f0,False)
    vis(GR["down"],f0,sq and cw=="down");vis(GR["downS"],f0,sq and cw in("down","walk"));vis(WALK,f0,sq and cw=="walk");vis(GR["up"],f0,sq and cw=="up");vis(GR["upS"],f0,sq and cw=="up");vis(GR["many"],f0,bool(g("many")));vis(GR["kids"],f0,bool(g("kids")))
    y0,y1=x.p[:,1].min(),x.p[:,1].max();fw=x.l[0][1]>x.p[0][1]
    for y,o in STG:vis([o],f0,sq and ((y>y1+17) if fw else (y<y0-17) or y>y1+3))      # гирлянда не пролетает сквозь камеру
    if q["name"]=="Танцует сильнее":vis([o for o in WALK if o.location.y<-38],f0,False)
    if q["name"]=="Новую банку":vis([o for o in GR["sq"] if o.name.startswith("Фонари")],f0,False)
    if cw=="walk":
        for o in WALK:X0=((o["x"]+q["t"]*o["s"]*o["v"]+40)%80)-40;xx=X0+o["s"]*o["v"]*t;key(o,"location",0,fr,xx);key(o,"location",2,fr,.12*np.abs(np.sin(2*pi*(t*1.7+o["ph"]))));key(o,"rotation_euler",1,fr,.06*np.sin(2*pi*(t*1.7+o["ph"])))
    # крышка опускается, банка пухнет
    lz=np.array(q["lidz"]) if q.get("lidz") else np.zeros(n)
    if jr:
        bz=(1+.035*np.sin(t*34)*np.minimum(1,t*4)) if g("bulge") else np.ones(n)
        for i in(0,1):crv(JE,"scale",i,fr,bz)
    if jr or "shards" in q:
        for o in GR["lid"]:
            if "z0" not in o:o["z0"]=o.location.z
            key(o,"location",2,fr,o["z0"]+lz)
    # трещины
    ck=q.get("crack");seen=q["t"]>=G.T_crack;vis([cr1],f0,jr and (seen or q["name"]=="И она лопнет"));vis([cr2,cr3],f0,q["name"]=="Вдвое");vis([wcr],f0,st=="wed" and q.get("crack") is not None)
    for c_ in([cr1] if q["name"]=="И она лопнет" else [cr2,cr3] if q["name"]=="Вдвое" else [wcr] if st=="wed" and ck is not None else []):hide=np.where(t>=(ck or 0),1.,.0001);[key(c_,"scale",i,fr,hide) for i in range(3)]
    if jr and seen and q["name"]!="И она лопнет":[key(cr1,"scale",i,[f0],[1.]) for i in range(3)]
    if "shards" in q:fly(SHB,fr,t,46,34,42,0.,.12,8)
    if st=="wed":vis([o for o in GR["wed"] if o.type=="LIGHT" and o.name.startswith("Стол")],f0,q.get("burst1") is None)
    vis(GR["wburst"],f0,q.get("burst1") is not None);vis(GR["wgar"],f0,st=="wed" and q.get("burst1") is None)
    # свадебная банка
    b1=q.get("burst1");vis(GR["wjar"],f0,st=="wed" and b1 is None);vis(SHW,f0,b1 is not None)
    if b1 is not None:fly(SHW,fr,t,13,11,16,b1,.3,9)
    # козырьки и шнурки
    for w_,o in VIS_.items():
        sn=(q.get("snapv") or {}).get(w_);tv=q.get("tossv") if w_=="hero" else None;on=w_ in x.pres and (bool(g("visors")) or sn is not None);vis([o],f0,on)
        if not on:continue
        if sn is not None:
            e=np.clip((t-sn)/.09,0,1);dz=1.9*(1-e)+.10*np.exp(-9*np.maximum(0,t-sn))*np.sin(40*np.maximum(0,t-sn))*(t>sn+.09)
        elif tv is not None:dz=np.where(t<tv,0,-60)
        else:dz=np.zeros(n)
        if "r0" not in o:o["r0"]=list(o.location)
        key(o,"location",2 if 0 else 1,fr,o["r0"][1]+0*t);key(o,"location",2,fr,o["r0"][2]+dz)
    lk=q.get("laces")
    for(w_,kd),L in LAC.items():
        on=w_ in x.pres and lk is not None and (kd==lk or(lk=="untie"));vis(L,f0,on)
        if on and lk=="untie":
            z=np.where(t<q["unt"],1.,.0001) if kd=="double" else np.where(t>=q["unt"],1.,.0001)
            for o in L:[key(o,"scale",i,fr,z) for i in range(3)]
        elif on:
            for o in L:[key(o,"scale",i,[f0],[1.]) for i in range(3)]
    # козырёк героя улетает
    vis(VOWN,f0,False)
    if q.get("tossv") is not None:
        o=VOWN[0];vis([o],f0,True);a=x.pres["hero"];L_=np.array(a["loc"][0]);tt=np.maximum(0,t-q["tossv"]);s0=np.array([L_[0]-.1,L_[1]-.2,6.35]);key3(o,"location",fr,np.stack([s0[0]-7.5*tt,s0[1]-2.5*tt,s0[2]+7.5*tt-13*tt**2],1));key3(o,"rotation_euler",fr,np.stack([-3.2*tt,-5*tt,2*tt],1));z=np.where(t<q["tossv"],.0001,1.);[key(o,"scale",i,fr,z) for i in range(3)]
    for k,L,on,vu,gg in(("visfly",VF1,q.get("visfly") is not None,13,17),("air",VF2,bool(g("air")),17,15)):
        vis(L,f0,on)
        if on:
            T0=q.get("visfly") or 0.
            for o in L:p=o["p"];c=o["q"];tt=np.maximum(0,t+(.35 if k=="air" else 0)-T0-.25*c[0]*(k!="air"));v=vu*(.65+.6*c[1]);key3(o,"location",fr,np.stack([p[0]+4*(c[2]-.5)*tt,p[1]+4*(c[3]-.5)*tt,p[2]+v*tt-.5*gg*tt**2-(tt<=0)*30],1));key3(o,"rotation_euler",fr,np.stack([9*(c[2]-.5)*tt,9*(c[3]-.5)*tt,6*c[4]*tt+c[0]*6],1))
    on=bool(g("visfall"));vis(VF3,f0,on)
    if on:
        for o in VF3:
            p=o["p"];c=o["q"];ta=.05+.85*c[0]*q["dur"];z=np.where(t<ta,.30+16*(ta-t),0);tb=np.maximum(0,t-ta);z=np.where(t>=ta,.30+np.maximum(0,2.8*tb-11*tb**2),z);w=np.clip((ta+.25-t),0,9);key3(o,"location",fr,np.stack([p[0]+0*t,p[1]+0*t,z],1));key3(o,"rotation_euler",fr,np.stack([(.12 if c[1]>.4 else pi-.1)+5*(c[2]-.5)*w,5*(c[3]-.5)*w,c[4]*6+3*w],1))
    # щит: огурцы выскакивают
    if q.get("pops"):
        for(o,tx_),tp in zip(PK,q["pops"]):
            vis([o,tx_],f0,True);k=np.where(t<tp,.0001,1+.32*np.exp(-9*np.maximum(0,t-tp))*np.cos(24*np.maximum(0,t-tp))-.0*t);k=np.where((t>=tp)&(t<tp+.07),.35+.65*(t-tp)/.07+.2,k)
            for i in range(3):key(o,"scale",i,fr,k);key(tx_,"scale",i,fr,k)
            key(o,"rotation_euler",1,fr,.05*np.sin(t*9+tp*7))
    # башня падает, лежит, поднимается
    tw_=st=="tower";fl=q.get("fall");up=bool(g("lift"));cz=bool(g("crater"));vis(GR["tstand"],f0,tw_ and fl is not None);vis(bkL,f0,tw_ and fl is None and not cz);vis(GR["crater"],f0,tw_ and (cz or up));vis(GR["line"],f0,bool(g("line")));vis(PSH,f0,bool(g("pushers")))
    cn=q.get("crane");vis(GR["crane"],f0,tw_ and (cn is not None or q["name"] in("Сорок человек","На палец")))
    if tw_:
        if fl is not None:a=np.radians(fl);key(TE,"rotation_euler",0,fr,a)
        else:key(TE,"rotation_euler",0,[f0],[pi/2-.03])
        if up:
            hb="hdR";po=x.pres["monster"];arm=ACT["monster"][0];i0=int(.40*30);H=[]
            for i in range(n):
                P_=np.array(po["poses"][i][hb][0])*(po["sc"] if np.isscalar(po["sc"]) else po["sc"][i]);H.append(P_+np.array(po["loc"][i]))
            H=np.array(H);d=np.where(np.arange(n)[:,None]<i0,0,H-H[i0]);sw=np.maximum(0,t-.40);key3(bk,"location",fr,np.array(TC)+d);key(bk,"rotation_euler",1,fr,.10*np.sin(sw*5)*np.minimum(1,sw*3));key(bk,"rotation_euler",0,fr,0*t)
        elif q.get("pushers"):key3(bk,"location",fr,np.stack([TC[0]+.03*np.sin(t*31),TC[1]+.05*np.sin(t*23),TC[2]+0*t],1));key3(bk,"rotation_euler",[f0],np.zeros((1,3)))
        elif not cz:key3(bk,"location",[f0],np.array([TC]));key3(bk,"rotation_euler",[f0],np.zeros((1,3)))
        for o in PSH if q.get("pushers") else []:ph=o["ph"]*6;key(o,"rotation_euler",0,fr,-.30+.06*np.sin(t*9+ph));key(o,"location",2,fr,.05*np.abs(np.sin(t*8+ph)))
        a=np.radians(cn) if cn is not None else np.zeros(n)
        key(boom,"rotation_euler",1,fr,-a);L_=17.5;tip=np.stack([boom.location.x-L_*np.cos(a),0*t+CY_,25.6-L_*np.sin(a)],1);key3(cable,"location",fr,tip);key(cable,"rotation_euler",1,fr,.10*np.sin(t*3)+a*.0)
    # пыль: падение башни, взрыв, шаги гиганта
    dz={"На маму":None,"Банка лопнула":((0,-20,3),0.,3.2),"Топнул":((0,-20,1),None,1.6),"Перешагнул школу":((SX+0,-36,.6),1.30,2.6),"Двумя пальцами":((TX,0,.6),.42,1.3),"Лопнула первая":((WX,4,3.6),.12,.8)}.get(q["name"]);vis(DUST,f0,bool(dz))
    if dz:
        c,T0,sz=dz;T0=(q.get("thump") or [0])[0] if T0 is None else T0
        for i,o in enumerate(DUST):a=2*pi*i/len(DUST);tt=np.maximum(0,t-T0-.02*(i%3));R_=sz*(2.6+5.5*(1-np.exp(-2.6*tt)));k=np.where(t<T0,.0001,sz*(.7+1.5*np.minimum(1,tt*2.4))*np.clip(1.35-tt*.95,.0001,1));key3(o,"location",fr,np.stack([c[0]+R_*1.25*cos(a),c[1]+R_*.7*sin(a),c[2]+sz*1.2*tt],1));[key(o,"scale",j,fr,k*(1,1,.75)[j]) for j in range(3)]
    # цифры из-под бака
    vis(GR["num"],f0,False)
    for j,(w,tn) in enumerate(q.get("nums") or ()):
        o=NUM[w];vis([o,*o.children],f0,True);tt=np.maximum(0,t-tn);k=np.where(t<tn,.0001,np.minimum(1,tt/.10)*(1+.3*np.exp(-9*tt)*np.sin(20*tt)))
        if w=="99":p=np.stack([TX-.1+0*t,-7.2+0*t,5.35+.5*tt],1);k=k*1.
        else:p=np.stack([TX+.80+.22*(j-1)-.1*tt,-9.4+0*t,1.9+2.5*tt],1);k=k*np.clip(1.6-tt*1.15,.0001,1)
        key3(o,"location",fr,p);[key(o,"scale",i,fr,k) for i in range(3)]
    # сварка
    we=bool(g("weld"));vis(SPK,f0,we);vis(WLD,f0,we)
    if we:
        rq=np.random.RandomState(4)
        for i,o in enumerate(SPK):c=WP[i%3];k=np.where(rq.rand(n)>.35,rq.uniform(.5,1.5,n),.0001);key3(o,"location",fr,np.stack([c[0]+rq.uniform(-.3,.3,n)*(i>2),c[1]-.2+0*t,c[2]+rq.uniform(-.2,.5,n)*(i>2)],1));[key(o,"scale",j,fr,k) for j in range(3)];key(o,"rotation_euler",1,fr,rq.uniform(0,6,n))
        for i,o in enumerate(WLD):o.location=(WP[i][0],WP[i][1]-1.2,WP[i][2]+.6);crv(o.data,"energy",0,fr,np.where(rq.rand(n)>.4,rq.uniform(200,900,n),30))
    # вода из упавшего бака не нужна: он пустой
for o in bpy.data.objects:            # облака и стекло тени не дают
    if o.name.startswith(("Облако","Стекло","Блики","Ободки","Трещина","Дно облаков","Звёзды","Рваный","Осколки","Осколок","Искра")):o.visible_shadow=False
G.T_crack=[q["t"] for q in SH if q["name"]=="И она лопнет"][0]+1.
play(hook);save("Town-E07")
