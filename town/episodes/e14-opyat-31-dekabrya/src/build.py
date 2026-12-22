"""«В этом городе» 14 «Опять 31 декабря»: ночная площадь в снегу, великан Старый год с часами на животе, отдельно стоящая дверь, маленький Новый год → Town-E14.blend"""
import sys
sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep14")
from kit import *
from world import *
import models as M,beasts as X_
SH=init("/home/claude/ep14",14);r=random.Random(14);q=random.Random(7)
hv,hn=houses();tree,pine,GRS,FLW=greens();P_up,P_dn=people();DIM=G.E["DIM"]
# ================================================================ персонажи
def ex_sneg(B,q_):
    t=q_["top"];hw,hd=q_["hw"],q_["hd"];z=q_["z"];hz=q_["hz"];M.hair_tufts(B,q_,'f2cf78',5,True);w='ffffff';b='6fc0f4';n=24
    B.cone((0,0,z-1.02),(0,0,z+.40),1.55,1.02,b,"hips",k=26,sm=True);X_.ring_(B,1.55,1.55,0,z-1.0,.17,w,"hips",24);X_.ring_(B,.86,.74,0,hz-.02,.17,w,"chest",20);[B.ball((0,-q_["td"]/2-.02-.26*max(0,.4-.2*i),z-.75+i*.33),(.15,.12,.19),w,{"hips":.6,"chest":.4} if i<4 else "chest",1) for i in range(8)]
    for sx in(-1,1):
        P=[(sx*.70,.05,t-.62),(sx*.94,-.30,t-1.15),(sx*.92,-.74,t-1.75),(sx*.84,-.86,t-2.45),(sx*.80,-.86,t-3.05)]
        for i in range(4):W={"head":max(0,.75-.3*i),"chest":min(.7,.15+.2*i),"chest.lag":.1+.05*i};W={k:v/sum(W.values()) for k,v in W.items()};[B.ball(tuple(Vector(P[i]).lerp(Vector(P[i+1]),u)),(.21-.02*i,.19-.02*i,.17),['f2cf78','e6ba58'][j%2],W,2) for j,u in enumerate((0,.33,.66))]
        B.ball(P[4],(.20,.18,.12),'e8463c',{"chest":.7,"chest.lag":.3},2);B.cone((sx*.80,-.86,t-3.12),(sx*.80,-.86,t-3.5),.13,.03,'f2cf78',{"chest":.6,"chest.lag":.4},k=7)
    A_=[(1.02*cos(a)*(1.+.0*a),t-.22+1.12*max(0,sin(a))**.8) for a in np.linspace(0,pi,15)];m_=len(A_);v=[(x,-.20,zz) for x,zz in A_]+[(x,-.04,zz) for x,zz in A_];B.add(v,[tuple(range(m_)),tuple(range(2*m_-1,m_-1,-1))]+[(i,i+m_,(i+1)%m_+m_,(i+1)%m_) for i in range(m_)],'3f9ae6',"head")
    [B.ball((x*.97,-.22,zz-.03),(.095,.075,.095),w,"head",2) for x,zz in A_];X_.star5(B,(0,-.25,t+.42),.30,'dff2ff',"head",.03,m=1);[B.ball((sx*.42,-.24,t+.22),(.10,.06,.10),'dff2ff',"head",2,m=1) for sx in(-1,1)]
def ex_elka(B,q_):
    t=q_["top"];z=q_["z"];hz=q_["hz"];rr=random.Random(6);GR3=['2f7a3e','3a8c48','2a6e38','4a9c54']
    def tier(z0,z1,r0,r1,W,n,L,W2=None):
        B.cone((0,.02,z0),(0,.02,z1),r0,r1,GR3[0],W,k=20)
        for j in range(3):
            zz=z0+(z1-z0)*(.02+.27*j);rj=r0+(r1-r0)*(.02+.27*j)
            for i in range(n):a=2*pi*(i+.5*(j%2))/n;B.cone((rj*.80*cos(a),.02+rj*.80*sin(a),zz+.22),((rj+L)*cos(a),.02+(rj+L)*sin(a),zz-.24-rr.uniform(0,.12)),.30,.02,rr.choice(GR3),W,k=5)
        for i in range(9):a=rr.uniform(0,2*pi);u=rr.uniform(.05,.75);rj=(r0+(r1-r0)*u)*1.10+.12;B.ball((rj*cos(a),.02+rj*sin(a),z0+(z1-z0)*u),(.15,.15,.15),rr.choice(['e8463c','ffcf45','3f8fd8','ff8ac0','ffffff']),W,2,m=rr.choice([0,1]))
    tier(z-1.10,z+1.05,1.75,.80,"hips",15,.42);tier(z+.70,hz-.10,1.40,.56,"chest",13,.32);tier(t-.22,t+1.75,1.02,.04,{"head":.75,"head.lag":.25},11,.34);X_.star5(B,(0,-.10,t+2.05),.46,'ffd23c',{"head":.45,"head.lag":.55},.08,m=1);B.ball((0,.02,t+.0),(.76,.72,.34),GR3[0],"head",2)
M.SPEC["sneg"]=dict(skin='ffd9bd',top='6fc0f4',pants='6fc0f4',shoe='ffffff',sole='d8e6f4',glove='ffffff',cuff=.42,brow='c99a4a',face=dict(lip='c8304a',blush='ff8a9a'),extra=ex_sneg)
M.SPEC["elka"]=dict(skin='b7dd8c',top='3a8c48',pants='7a5236',shoe='6a4526',sole='4a2f1a',glove='7a5236',cuff=.3,brow='2a5a30',face=dict(lip='2a4a24',blush='f0a07a'),extra=ex_elka)
K_=lambda P:(lambda n,c,D:X_.beast(n,c,D,P))
ACT=cast_all(dict(god=K_(X_.GOD),nov=K_(X_.NOV)));camera();G.cam.data.clip_end=2400;sky(("night","day"))
G.beat=dict(skib=(60/126.,.130),jbr=(60/124.6,.004),tree=(60/115.4,.395),beast=(60/141.8,.29),last=(60/105.6,.04))
# колпаки, стрелки часов
HT,HANDS={},{}
def rof(S,D,zz):z=D["hipz"];top=z+D["neck"]+.15;return X_.prof([(z-.55+(top-z+.55)*u,k) for u,k in S["torso"]])(zz)*S.get("asp",.8)
for w,S,num,c,hx,dz,h in(("god",X_.GOD,"2026",'2f50c8',1.06,0.,1.55),("nov",X_.NOV,"2027",'e8463c',1.06,.58,1.75)):
    if w not in ACT:continue
    D_=DIM[w];cz=D_["hipz"]+D_["neck"]+S["face_up"]+dz;B=MB();X_.hat_(B,D_,cz,hx,c,'ffffff',h,None,.25 if w=="nov" else .1);o=obj(B,"Колпак "+num,"Реквизит");t_=text(num,(0,-hx*1.02,cz+.86),.50 if w=="god" else .56,'ffcf45',"Реквизит",ex=.03);[(bonechild(x_,ACT[w][0],"head"),put("hat_"+w,x_)) for x_ in(o,t_)];HT[w]=(o.data,t_.data,cz)
    zc=D_["hipz"]+S["clock"][0];Rc=S["clock"][1];y0=-rof(S,D_,zc);HANDS[w]=[]
    for L,wd,c_ in((.50,.13,'2a2f45'),(.80,.085,'c9302a')):
        e=empty("Стрелка",(0,y0-.27,zc),"Реквизит");bonechild(e,ACT[w][0],"chest");B=MB();B.box((0,0,Rc*L/2-.04),(Rc*wd,.05,Rc*L),c_,b=.01);B.cone((0,.03,0),(0,-.05,0),Rc*.10,Rc*.10,c_,k=14);o=obj(B,"Стрелка часов","Реквизит");o.parent=e;HANDS[w].append(e);put("hands_"+w,o)
def clockhands(w,fr,h,m):
    H=HANDS[w];a=2*pi*((h%12)+m/60)/12;b=2*pi*m/60;key(H[0],"rotation_euler",1,fr,a);key(H[1],"rotation_euler",1,fr,b)
def hatinst(num,loc,s,rz=0.,k="pegs"):
    w="god";me,_,cz=HT[w];e=empty("Колпак на колышке",loc);o=bpy.data.objects.new("Колпак",me);coll("Реквизит").objects.link(o);o.parent=e;t_=text(num,(0,-1.09,cz+.86),.50,'ffcf45',"Реквизит",ex=.03);t_.parent=e
    for x_ in(o,t_):x_.location.z-=cz+.44;put(k,x_)
    e.scale=(s,)*3;e.rotation_euler=(0,0,rz);return e
# ================================================================ зимняя площадь
B=MB();N=60;B.add([(900*cos(2*pi*i/N),900*sin(2*pi*i/N),0) for i in range(N)],[tuple(range(N))],'d4e0f2')
for i in range(70):x,y=q.uniform(-170,170),q.uniform(-150,70);s_=q.uniform(4,13);B.ball((x,y,-.1),(s_,s_*.6,.32),q.choice(['e6eefa','dfe9f8','c6d4ea']),sub=2)
for i in range(46):
    x=q.choice([-1,1])*q.uniform(30,170);y=q.choice([q.uniform(-52,-48),q.uniform(34,40)]);s_=q.uniform(2.4,6.5);B.ball((x,y,0),(s_*1.4,s_,s_*.62),q.choice(['f2f7ff','e6eefa','ffffff']),sub=3)
put("sq",obj(B,"Снег"));B=MB()
for i in range(22):
    for j in range(16):
        x,y=-42+i*4,-116+j*7.6
        if q.random()<.55:B.box((x+q.uniform(-.3,.3),y,.02),(3.7,7.2,.06),q.choice(['bccbe4','c6d4ea','b2c2de','cfdcf0']),b=.0)
put("sq",obj(B,"Утоптанный снег"));HP6=[p[1] for p in HP]
def snowcap(h,w=7.6):
    B=MB();s='f7fbff'
    for x in(-1,1):B.box((x*w*.235,.4,h+1.95),(w*.64,6.7,.34),s,r=(0,x*.72,0),b=.10)
    B.ball((0,.4,h+4.35),(.8,3.4,.45),s,sub=3)
    for i in range(4):B.box((0,-3.1,h+1.50+i*1.05),(w*(.92-.22*i)+.24,1.35,.34),s,b=.12)
    B.box((0,-3.75,h+.36),(w+.6,.55,.34),s,b=.12)
    for f in range(int((h-2)/3.1)):
        for x in(-w*.29,0,w*.29):B.box((x,-3.80,3.6+f*3.1-.90),(1.55,.5,.20),s,b=.07)
    for i in range(8):B.cone((-w/2+.5+i*(w-1)/7,-4.0,h+.25),(-w/2+.5+i*(w-1)/7,-4.0,h-.5-.5*(i*7%3)),.10,.01,'cfe8ff',k=5)
    return mesh(B,"Снежная шапка")
CAP=[snowcap(h) for h in HP6]
def hou(x,y,rz=0,s_=1.,k=0,g="sq"):put(g,inst(hn[k%6],(x,y,0),rz,s_,n="Дом"),inst(CAP[k%6],(x,y,0),rz,s_,n="Снег на крыше"))
for i in range(17):hou(-94+i*11.7,46,0,1.25,i*2+1)
for i in range(13):hou(-104+i*17.4,66,0,1.75,i*5+2)
for sx in(-1,1):
    for i in range(13):hou(sx*(40+i*9.6),-56,0,1.,i*3+(sx>0))
    for i in range(5):hou(sx*(96-2*i),-34+i*15,-sx*.5*pi,1.35,i*2+(sx>0)*3)
for i in range(16):x=q.choice([-1,1])*q.uniform(62,150);y=q.uniform(-44,30);s_=q.uniform(1.6,2.8);put("sq",inst(pine,(x,y,0),i,s_,n="Ель"))
B=MB();TX,TY_=-50,26                                                              # большая ёлка
for i in range(7):z0=6+i*8.2;r0=21-2.6*i;B.cone((TX,TY_,z0),(TX,TY_,z0+13),r0,.6,['225f30','2a6e38','2f7a3e'][i%3],k=22);[B.cone((TX+r0*.86*cos(a),TY_+r0*.86*sin(a),z0+1.2),(TX+(r0+2.4)*cos(a),TY_+(r0+2.4)*sin(a),z0-1.5),1.9,.1,q.choice(['2a6e38','3a8c48','f2f7ff']),k=5) for a in np.linspace(0,2*pi,19)[:-1]+.2*i]
B.cone((TX,TY_,0),(TX,TY_,7),2.6,2.4,'5a3a22',k=14)
for i in range(120):u=i/120;a=u*2*pi*7.5;rr=21.5*(1-u)**.95+.8;B.ball((TX+rr*cos(a),TY_+rr*sin(a),7+u*52),(.62,.62,.62),['ff5a5a','ffd23c','5fd0ff','8af07a','ff8ae0'][i%5],sub=1,m=1)
X_.star5(B,(TX,TY_-.6,67),5.,'ffe14a',None,.7,m=1);put("sq",obj(B,"Большая ёлка"));lamp("sq","POINT","Свет ёлки",(TX+4,TY_-26,36),26000,(1,.72,.42),size=9.)
for i,(p0,p1) in enumerate((((-92,38,33),(-20,38,36)),((-20,38,36),(56,38,34)),((56,38,34),(110,38,30)))):garland("sq",p0,p1,7,37,2.3,wire='2a3050')
for sx in(-1,1):[garland("sq",(sx*(38+i*24),-61,10.6),(sx*(62+i*24),-61,10.6),1.9,27,1.,wire='2a3050') for i in range(4)]
B=MB()
for x in(-140,-112,-86,-62,-38,38,62,86,112,140):
    x_,y=x+4,-64;B.cone((x_,y,0),(x_,y,.6),.55,.45,'2a3050',k=10);B.cone((x_,y,.4),(x_,y,8.8),.20,.15,'2a3050',k=8);B.box((x_,y,9.4),(.8,.8,1.1),'ffe2a0',b=.1,m=1);B.cone((x_,y,9.95),(x_,y,10.6),.75,.06,'2a3050',k=4);B.ball((x_,y,10.15),(.72,.72,.30),'f7fbff',sub=2)
put("sq",obj(B,"Фонари"))
lamp("sq","POINT","Тёплый ключ",(-36,-62,72),84000,(1,.88,.72),size=11.,sh=False);lamp("sq","POINT","Контровой",(-30,52,74),120000,(.70,.82,1),size=9.,sh=False);lamp("sq","POINT","Тёплый люди",(14,-122,26),31000,(1,.86,.68),size=6.);lamp("sq","POINT","Холодный сбоку",(66,-40,56),42000,(.62,.76,1),size=9.)
for x in(MD,OL,SK,PD):lamp("sq","POINT","Свет сценки",(x+4,HY-22,19),9500,(1,.84,.64),size=4.)
CL=clouds(1);[bpy.data.objects.remove(o) for o in CL];ncl=tintcloud("ночь",'8ea2d0','5a6aa8',.12);cloudring("sq",ncl,26,5,(420,620),(90,280),(13,26));stars("sq",(0,0,0),260,8,900,.10,1.5,(1.0,1.3,1.8,2.6))
# ---------------------------------------------------------------- толпа в шапках
def wn(seed,mode):
    q_=random.Random(seed*3+1);B=person(seed,mode);c=q_.choice(['e8463c','3f8fd8','4fb56a','ffcf45','8a5ac8','ff8ac0','ffffff']);c2=q_.choice(['ffffff','ffcf45','2a2f45']);y_=5.72
    if c==c2:c2='2a2f45'
    B.ball((0,.03,y_+.05),(.76,.74,.62),c,sub=2);B.box((0,.02,y_-.02),(1.46,1.40,.34),c2,b=.08);B.ball((0,.03,y_+.78),(.24,.24,.24),c2,sub=2);[B.cone((.74*cos(a),.70*sin(a),4.52),(.74*cos(a+.6),.70*sin(a+.6),4.52),.17,.17,c,k=6) for a in np.linspace(0,2*pi,11)[:-1]];B.box((.42,-.62,4.05),(.32,.14,.95),c,r=(0,-.1,0),b=.03);return mesh(B,"Зимний житель")
W_up=[wn(s,1) for s in(1,4,6,11)]+[wn(s,3) for s in(2,7,12,14)];W_dn=[wn(s,0) for s in(3,5,8,9,13,16)];HOPC=empty("Толпа прыгает");HOP2=empty("Люди сзади")
def cr(k,me,N,box,look,ex=None,seed=1,par=HOPC,b=True,md=2.6):n0=len(GR.get(k,[]));crowd(k,me,N,box,look,b,seed,ex=ex,md=md);[setattr(o,"parent",par) for o in GR[k][n0:]]
cr("crowd",W_up+W_dn,46,(-46,46,-45,-24),lambda x,y:(0,0),lambda x,y:abs(x)<21 or(x>30 and y>-28),3);cr("crowd",W_dn+W_up,26,(-44,30,-22,14),lambda x,y:(0,0),lambda x,y:abs(x)<25,4);cr("crowd",W_up,14,(-21,21,24,34),lambda x,y:(0,0),None,5)
cr("crowd2",W_dn,14,(-17,17,-79,-70),lambda x,y:(x*.4,-130),lambda x,y:abs(x)<2,6,HOP2,False);cr("crowd2",W_dn,12,(PD-13,PD+13,-82,-72),lambda x,y:(PD,-130),lambda x,y:abs(x-PD)<4.5,7,HOP2,False)
# ================================================================ дверь, куда уходят годы
dx,dy=DR[0],DR[1];WD,HD_=28.,60.;B=MB()
for sx in(-1,1):B.box((dx+sx*(WD/2+2.2),dy,HD_/2+1),(4.4,5.4,HD_+2),'7a4a2a',b=.3);B.box((dx+sx*(WD/2+2.2),dy-2.9,HD_/2+1),(2.2,.6,HD_-4),'a8703c',b=.2);B.box((dx+sx*(WD/2+2.2),dy,1.6),(6.2,7.4,3.2),'5a3420',b=.3)
B.box((dx,dy,HD_+3.2),(WD+13,6.4,5.2),'7a4a2a',b=.3);B.box((dx,dy-.2,HD_+8.8),(WD+6,5.0,7.0),'a8703c',b=.4);B.box((dx,dy-2.9,HD_+8.8),(WD+3.4,.6,5.4),'fff4d8',b=.2);B.box((dx,dy-.4,.5),(WD+4,8,1.),'5a3420',b=.2);B.box((dx,dy,HD_+12.7),(WD+7,6.4,1.3),'f7fbff',b=.5);[B.cone((dx-WD/2-3+i*2.6,dy-3.4,HD_+1.0),(dx-WD/2-3+i*2.6,dy-3.4,HD_-1.2-1.7*(i*5%3)),.42,.03,'cfe8ff',k=6) for i in range(14)]
put("sq",obj(B,"Дверная рама"),text("ВЫХОД",(dx,dy-3.35,HD_+8.8),4.3,'c9302a',ex=.12));HNG=empty("Петля двери",(dx+WD/2,dy-.4,0));B=MB();B.box((-WD/2,0,HD_/2+1),(WD-.5,1.5,HD_-1),'8a3a2a',b=.25)
for zz,hh in((14.5,21),(44,28)):
    for sx in(-1,1):B.box((-WD/2+sx*6.4,-.85,zz),(9.6,.5,hh),'a64a34',b=.25);B.box((-WD/2+sx*6.4,-1.1,zz),(7.4,.4,hh-3),'8a3a2a',b=.2)
B.ball((-(WD-3.4),-2.2,28.5),(1.5,1.5,1.5),'ffcf45',sub=3);B.cone((-(WD-3.4),-.6,28.5),(-(WD-3.4),-2.,28.5),.6,.6,'c98a1e',k=12);[B.ball((-WD/2+7.2*cos(a),-1.9,45+7.2*sin(a)),(2.3,1.1,2.3),q.choice(['2a6e38','3a8c48','2f7a3e']),sub=2,sm=False) for a in np.linspace(0,2*pi,17)[:-1]];[B.ball((-WD/2+7.2*cos(a),-3.0,45+7.2*sin(a)),(.75,.6,.75),'e8463c',sub=2) for a in np.linspace(.2,2*pi+.2,8)[:-1]]
for sx in(-1,1):B.box((-WD/2+sx*1.5,-3.1,38),(1.4,.4,5.4),'e8463c',r=(0,sx*.35,0),b=.1);B.ball((-WD/2+sx*1.7,-3.2,40.6),(1.8,.7,1.2),'e8463c',sub=2)
o=obj(B,"Створка");o.parent=HNG;put("sq",o)
for k,c1,c2 in(("dark",'0a1030','05081c'),("warm",'c8803a','e0a050')):
    B=MB();B.box((dx,dy+2.0,HD_/2+.6),(WD+.6,.3,HD_+.4),c1,m=1 if k=="warm" else 0)
    if k=="dark":[B.ball((dx+q.uniform(-WD/2,WD/2),dy+1.7,q.uniform(2,HD_)),(q.uniform(.12,.34),)*3,q.choice(['ffffff','cfe0ff','fff0c0']),sub=1,m=1) for _ in range(90)]
    else:
        B=MB();nx,nz=64,132;hx_=lambda c:np.array([int(c[i:i+2],16) for i in(0,2,4)],float);ca,cb,cc=hx_('d29a4e'),hx_('b06a2c'),hx_('74361a')
        for i in range(nx):
            for j in range(nz):
                x0,x1=dx-WD/2-.3+(WD+.6)*i/nx,dx-WD/2-.3+(WD+.6)*(i+1)/nx;z0,z1=.4+(HD_+.4)*j/nz,.4+(HD_+.4)*(j+1)/nz;d_=min(1,math.hypot((x0+x1)/2-dx-1,((z0+z1)/2-15)*.62)/27);c_=ca*(1-2*d_)+cb*2*d_ if d_<.5 else cb*(2-2*d_)+cc*(2*d_-1);B.add([(x0,dy+2,z0),(x1,dy+2,z0),(x1,dy+2,z1),(x0,dy+2,z1)],[(0,1,2,3)],'%02x%02x%02x'%tuple(int(v) for v in c_),m=1)
    put("by_"+k,obj(B,"За дверью "+k))
lamp("wfar","POINT","Тёплый из двери",(dx,dy-7,20),30000,(1,.80,.48),size=6.);lamp("wfar","SPOT","Свет из двери",(dx,dy+1,40),90000,(1,.84,.55),spot=1.5,blend=.8,size=4.,at=(dx-14,-70,0));lamp("wnear","POINT","Свет порога сзади",(dx+2,dy-1.5,17),2600,(1,.80,.48),size=4.);lamp("wnear","POINT","Свет порога спереди",(dx-7,dy-27,12),3000,(1,.88,.74),size=4.);lamp("cold","POINT","Холод из двери",(dx,dy-8,24),36000,(.45,.62,1),size=6.)
B=MB();PX=dx-WD/2-2.2;PZ=(44.,35.,26.,17.)
for z_ in PZ:B.cone((PX,dy-2.6,z_+5.6),(PX,dy-6.2,z_+7.0),.55,.45,'c98a48',k=8);B.ball((PX,dy-6.3,z_+7.05),(.75,.75,.75),'ffcf45',sub=2)
put("sq",obj(B,"Крючки"));PEG=[hatinst(n_,(PX,dy-6.2,z_),3.4,0,f"peg{i}") for i,(n_,z_) in enumerate(zip(("2023","2024","2025","2026"),PZ))]
B=MB()
for i in range(9):u=i/8;x,y=-6+(dx+8)*u,-34+(dy+28)*u;a=-.9;s_=1 if i%2 else -1;xx,yy=x+s_*3.8*sin(.9),y+s_*3.8*cos(.9)*-1;B.ball((xx,yy,.06),(2.6,4.6,.14),'9fb2d4',sub=3,r=(0,0,-.88))
put("tracks",obj(B,"Следы"))
# ================================================================ сценки
def boxm(B,x,y,z,w,d_,h,c,c2):[B.box((x,y+sy*d_/2,z+h*(.17+.33*j)),(w,.18,h*.26),[c,c2][j%2],b=.03) for sy in(-1,1) for j in range(3)];[B.box((x+sx*w/2,y,z+h*(.17+.33*j)),(.18,d_,h*.26),[c,c2][j%2],b=.03) for sx in(-1,1) for j in range(3)];B.box((x,y,z+.1),(w,d_,.2),c2)
B=MB();x,y=MD,HY;boxm(B,x,y,0,5.6,3.4,2.7,'c98a48','b9783f');[B.box((x+sx*2.7,y+sy*1.6,1.4),(.34,.34,2.8),'8a5a34') for sx in(-1,1) for sy in(-1,1)]
for i in range(26):a=q.uniform(0,2*pi);xx,yy=x+q.uniform(-6.5,6.5),y-2.6-q.uniform(0,3.4);B.add([(xx+.42*cos(a+k*1.25),yy+.42*sin(a+k*1.25),.05+.20*(k%2)) for k in range(5)]+[(xx,yy,.10)],[(k,(k+1)%5,5) for k in range(5)],q.choice(['ff8a1f','ffa040','f07a10']))
put("mand",obj(B,"Ящик"),text("МАНДАРИНЫ",(x,y-1.86,1.02),.80,'fff4e0',ex=.02));B=MB();x,y=OL+.4,HY-.2
B.cone((x,y,0),(x,y,2.2),3.0,3.4,'8d95a3',k=34);B.cone((x,y,2.1),(x,y,2.35),3.55,3.55,'c4ccd6',k=34);[B.box((x+sx*3.7,y,1.7),(.7,.5,.4),'5a6472',b=.1) for sx in(-1,1)];B.ball((x,y,2.1),(3.3,3.3,2.7),'fbf3d6',sub=4)
for i in range(330):
    a=q.uniform(0,2*pi);e=q.uniform(.05,1.5);p=(x+3.3*cos(e)*cos(a),y+3.3*cos(e)*sin(a),2.1+2.7*sin(e));c=q.choice(['7cc84a','7cc84a','ff9a3c','ff9a3c','fffaf0','f0d890','ffb0a0'])
    if c=='7cc84a':B.ball(p,(.17,.17,.17),c,sub=1)
    else:B.box(p,(.32,.32,.32),c,r=(q.uniform(0,3),q.uniform(0,3),q.uniform(0,3)),b=.04)
put("oli",obj(B,"Оливье"),text("ОЛИВЬЕ",(x,y-3.52,.85),.95,'ffffff',ex=.02))
if "mama" in ACT:B=MB();x_,y0,z0=-1.34,-.2,2.62;B.cone((x_,y0+1.3,z0+1.9),(x_,y0-1.6,z0-2.0),.10,.10,'c98a48',k=8);B.box((x_,y0-2.1,z0-2.75),(1.15,.14,1.45),'8d95a3',r=(.62,0,0),b=.05);B.ball((x_,y0-2.25,z0-2.55),(.55,.35,.50),'fbf3d6',sub=2);o=obj(B,"Лопата","Реквизит");bonechild(o,ACT["mama"][0],"hdR");put("shov",o)
def sock(B,p,s,c,c2,rz=0.):
    x,y,z=p;B.cone((x,y,z),(x,y,z-1.5*s),.34*s,.32*s,c,k=12,sm=True);B.ball((x,y,z-1.55*s),(.34*s,.34*s,.34*s),c,sub=2);B.cone((x,y,z-1.60*s),(x+.75*s,y,z-1.78*s),.33*s,.28*s,c,k=12,sm=True);B.ball((x+.78*s,y,z-1.78*s),(.30*s,.28*s,.27*s),c2,sub=2);B.cone((x,y,z+.02*s),(x,y,z-.34*s),.37*s,.37*s,c2,k=12);[B.box((x,y-.31*s,z-.62*s-.30*s*j),(.50*s,.10*s,.12*s),c2) for j in range(3)]
B=MB();x=SK;B.cone((x-9,HY+5,9.4),(x+9,HY+5,9.4),.06,.06,'fff4e0',k=5);[B.cone((x+sx*9,HY+5,0),(x+sx*9,HY+5,9.8),.18,.18,'8a5a34',k=8) for sx in(-1,1)]
for i in range(8):c,c2=[('e8463c','ffffff'),('3f8fd8','ffcf45'),('4fb56a','ffffff'),('8a5ac8','ff8ac0')][i%4];[sock(B,(x-7.6+i*2.15+j*.55,HY+5-.1*j,9.2),.95,c,c2) for j in(0,1)];B.box((x-7.3+i*2.15,HY+4.9,9.4),(.16,.3,.5),'c98a48')
put("sock",obj(B,"Верёвка с носками"));B=MB();x,y=SK,HY-1.5;B.box((x,y,1.25),(2.6,2.0,1.5),'3f8fd8',b=.05);B.box((x,y,1.25),(.42,2.06,1.54),'ffcf45');B.box((x,y,1.25),(2.66,.42,1.54),'ffcf45');B.box((x,y,.25),(3.6,2.6,.5),'8a5a34',b=.05);put("sock",obj(B,"Коробка"));B=MB();B.box((0,0,.16),(2.9,2.3,.40),'5aa8ec',b=.05);B.box((0,0,.18),(.46,2.34,.42),'ffcf45');[B.ball((sx*.45,0,.62),(.46,.20,.30),'ffcf45',sub=2,r=(0,sx*.5,0)) for sx in(-1,1)];LID=obj(B,"Крышка","Реквизит");put("sock",LID)
if "gran" in ACT:B=MB();[sock(B,(-1.34-.20+.42*j,-.35,2.95),1.05,'e8463c','ffffff') for j in(0,1)];o=obj(B,"Носки в руке","Реквизит");bonechild(o,ACT["gran"][0],"hdR");put("sokh",o)
B=MB();x,y=PD,HY;B.box((x,y+1.6,.6),(9,5.6,1.2),'8a5a34',b=.06);B.box((x,y-1.25,.62),(9.2,.2,1.1),'c9302a',b=.03);B.box((x+.2,y-.1,2.9),(3.6,1.6,3.4),'a8703c',b=.08);B.box((x+.2,y-.3,4.65),(4.0,2.1,.22),'c98a48',b=.05);B.box((x+.2,y-.95,3.0),(2.6,.12,2.2),'fff4e0',b=.05);B.cone((x+1.3,y-.5,4.7),(x+.75,y-.35,6.2),.05,.05,'2a2f45',k=6);B.ball((x+.70,y-.30,6.35),(.20,.20,.28),'2a2f45',sub=2);P=[(x-1.1,y-1.35,4.6),(x-1.1,y-1.7,3.4),(x-1.15,y-1.75,1.6),(x-1.3,y-2.4,.35),(x-1.9,y-4.0,.12),(x-3.4,y-5.6,.10),(x-5.8,y-6.2,.10)]
for a,b_ in zip(P,P[1:]):a,b_=Vector(a),Vector(b_);d_=(b_-a);s_=Vector((1,0,0)) if abs(d_.x)<abs(d_.y)+abs(d_.z) else Vector((0,1,0));s_=(s_-d_.normalized()*s_.dot(d_.normalized())).normalized()*.62;B.add([tuple(a-s_),tuple(a+s_),tuple(b_+s_),tuple(b_-s_)],[(0,1,2,3),(3,2,1,0)],'fffdf4');[B.add([tuple(a+d_*u-s_*.75+Vector((0,-.03,.03))),tuple(a+d_*u+s_*.75+Vector((0,-.03,.03))),tuple(a+d_*(u+.05)+s_*.75+Vector((0,-.03,.03))),tuple(a+d_*(u+.05)-s_*.75+Vector((0,-.03,.03)))],[(0,1,2,3),(3,2,1,0)],'8d95a3') for u in np.arange(.08,.95,.16)]
put("pod",obj(B,"Трибуна"),text("ДОРОГИЕ",(x+.2,y-1.04,3.35),.50,'c9302a',ex=.01),text("ГОРОЖАНЕ",(x+.2,y-1.04,2.65),.44,'c9302a',ex=.01),text("РЕЧЬ № 9",(x+.2,y-1.04,2.05),.36,'2a2f45',ex=.01))
if "mayor" in ACT:
    B=MB();B.box((-1.0,-.42,2.55),(1.5,.05,1.9),'fffdf4',r=(.5,0,0));[B.box((-1.0,-.47-.01*j,3.15-j*.24),(1.1,.03,.07),'8d95a3',r=(.5,0,0)) for j in range(6)];o=obj(B,"Листок","Реквизит");bonechild(o,ACT["mayor"][0],"hdR");put("leaf",o);D_=DIM["human"];cz=D_["hipz"]+D_["neck"]+.58;B=MB()
    for sx in(-1,1):B.cone((sx*.40,-.66,cz-.02),(sx*.44,-.66,cz-.56),.055,.075,'8fd6ff',k=8,sm=True);B.ball((sx*.44,-.68,cz-.58),(.10,.08,.12),'8fd6ff',sub=2);B.ball((sx*.62,-.72,cz-.30),(.07,.06,.09),'8fd6ff',sub=2)
    o=obj(B,"Слёзы","Реквизит");bonechild(o,ACT["mayor"][0],"head");put("tears",o)
if "moroz" in ACT:B=MB();x_=1.34;B.cone((x_,-.18,-.0),(x_,-.18,7.2),.13,.13,'ffffff',k=10);[B.cone((x_,-.18,.6+i*.9),(x_,-.18,1.05+i*.9),.145,.145,'e8463c',k=10) for i in range(7)];X_.star5(B,(x_,-.18,7.7),.62,'8fe0ff',None,.10,m=1);o=obj(B,"Посох","Реквизит");bonechild(o,ACT["moroz"][0],"hdL");put("staff",o)
B=MB();x,y=2.9,HY+.4                                                              # велосипед боком
for wx in(-1.75,1.75):
    for i in range(24):a,b=2*pi*i/24,2*pi*(i+1)/24;B.cone((x+wx+1.25*cos(a),y,1.32+1.25*sin(a)),(x+wx+1.25*cos(b),y,1.32+1.25*sin(b)),.12,.12,'2a2a32',k=7,sm=True)
    for i in range(8):a=pi*i/8;B.cone((x+wx+1.2*cos(a),y,1.32+1.2*sin(a)),(x+wx-1.2*cos(a),y,1.32-1.2*sin(a)),.022,.022,'c4ccd6',k=4)
F_=dict(b=(x-1.75,1.32),s=(x-.62,3.1),h=(x+1.22,3.25),p=(x-.05,1.25),f=(x+1.75,1.32));T_=lambda a,b,c='e8463c',w=.12:B.cone((F_[a][0],y,F_[a][1]),(F_[b][0],y,F_[b][1]),w,w,c,k=9,sm=True);[T_(a,b) for a,b in(("b","s"),("b","p"),("p","s"),("p","h"),("s","h"),("h","f"))];B.box((x-.72,y,3.36),(.95,.42,.20),'2a2a32',b=.08);B.cone((x+1.22,y,3.2),(x+1.12,y,3.95),.08,.08,'c4ccd6',k=8);B.cone((x+1.05,y-.85,3.95),(x+1.05,y+.85,3.95),.075,.075,'c4ccd6',k=8);[B.cone((x+1.05,y+sy*.6,3.95),(x+1.05,y+sy*1.0,3.95),.12,.12,'ffcf45',k=8) for sy in(-1,1)];[B.ball((x+1.5+.24*sx,y-.35,4.0),(.30,.12,.22),'ffcf45',sub=2,r=(0,sx*.5,0)) for sx in(-1,1)];put("bike",obj(B,"Велосипед"))
if "timka" in ACT:
    B=MB();D_=DIM["human"];z=D_["hipz"]+.15;n=28
    for i in range(n):a,b=2*pi*i/n,2*pi*(i+1)/n;B.cone((1.42*cos(a),1.06*sin(a),z),(1.42*cos(b),1.06*sin(b),z),.42,.42,['e8463c','ffffff','3f8fd8','ffffff'][(i//2)%4],k=12,sm=True)
    B.cone((-1.2,-.95,z+.25),(-1.25,-1.45,z+1.2),.20,.20,'ffd23c',k=10,sm=True);B.ball((-1.25,-1.55,z+1.35),(.32,.36,.30),'ffd23c',sub=3);B.cone((-1.25,-1.85,z+1.32),(-1.25,-2.15,z+1.26),.14,.05,'ff8a1f',k=8);[B.ball((-1.25+sx*.18,-1.78,z+1.46),(.05,.05,.06),'15131c',sub=1) for sx in(-1,1)];o=obj(B,"Круг с уткой","Реквизит");bonechild(o,ACT["timka"][0],"hips");put("swim",o)
if "nov" in ACT:
    B=MB();D_=DIM["nov"]
    for w,sx in(("R",-1),("L",1)):B=MB();x_=sx*D_["hipw"];[B.cone((x_,0,.42+.16*j),(x_,0,.58+.16*j),.47,.47,['e8463c','ffffff'][j%2],k=16) for j in range(7)];B.ball((x_,-.24,.30),(.52,.74,.36),'e8463c',sub=3);B.ball((x_,-.72,.30),(.42,.34,.31),'ffffff',sub=2);o=obj(B,"Носок "+w,"Реквизит");bonechild(o,ACT["nov"][0],"sh"+w);put("nsock",o)
SCF=dict(hero='e8463c',timka='4fb56a',sister='ff8ac0',mama='ffffff',courier='3f8fd8',cop='ffcf45',gran='4fb56a')
for w,c in SCF.items():
    if w in ACT:D_=DIM["human"];z=D_["hipz"]+D_["neck"]-.06;B=MB();X_.ring_(B,.82,.68,0,z,.20,c,None,20);B.box((.45,-.72,z-.55),(.38,.16,1.0),c,r=(0,-.12,0),b=.05);B.box((.48,-.74,z-.92),(.40,.17,.12),'ffffff' if c!='ffffff' else 'e8463c',r=(0,-.12,0));o=obj(B,"Шарф "+w,"Реквизит");bonechild(o,ACT[w][0],"chest");put("scf_"+w,o)
# ================================================================ календарь
def page(par,sc=1.,shade='fffdf6'):
    e=empty("Листок");B=MB();B.box((0,0,0),(6.4*sc,.06,7.2*sc),shade,b=.02);B.box((0,-.02,2.95*sc),(6.4*sc,.06,1.3*sc),'c9302a',b=.02);[B.cone((sx*1.7*sc,-.1,3.35*sc),(sx*1.7*sc,.05,3.35*sc),.20*sc,.20*sc,'2a2f45',k=12) for sx in(-1,1)];o=obj(B,"Листок календаря");o.parent=e;T=[o]
    for s_,z,h,c in(("31",-.35,3.7,'c9302a'),("ДЕКАБРЯ",-2.65,.98,'2a2f45'),("2026",2.72,.80,'ffffff')):t_=text(s_,(0,-.08*sc-.02,z*sc),h*sc,c,ex=.01);t_.parent=e;T.append(t_)
    put(par,T);return e
B=MB();B.box((CA,2,12),(60,1,30),'c98a5a');[B.box((CA-28+i*3.5,1.45,12),(.12,.1,30),'a8703c') for i in range(17)];B.box((CA,0,-.3),(70,60,.6),'a8703c');B.box((CA,1.1,8.2),(8.2,.5,9.4),'7a4a2a',b=.12)
for i in range(9):B.box((CA,.78-.03*i,8.05+.0*i),(6.5,.05,7.3),'f0e8d4')
[B.ball((CA+sx*7.4,1.2,15.2),(.7,.4,.7),'ffe2a0',sub=2,m=1) for sx in(-1,1)];put("cal",obj(B,"Стена"));garland("cal",(CA-16,1.0,17.2),(CA+16,1.0,17.2),2.0,33,1.1,wire='2a3050');BASEP=page("cal");BASEP.location=(CA,.42,8.0);PGS=[page("cal") for _ in range(2)];lamp("cal","POINT","Свет у календаря",(CA+7,-15,17),3200,(1,.86,.66),size=3.);lamp("cal","POINT","Свет у календаря 2",(CA-12,-16,8),1300,(.75,.85,1),size=3.)
B=MB();B.box((NI,2,12),(60,1,30),'8fa8d0');[B.box((NI-28+i*7,1.45,12),(.12,.1,30),'7a94c0') for i in range(9)];B.box((NI,0,-.3),(70,60,.6),'a8703c');put("cal9",obj(B,"Стена с листками"));N9=[]
for i in range(9):e=page("cal9" if i<8 else "p9",.46);e.location=(NI-3.4+(i%3)*3.6,1.35,12.6-(i//3)*4.0);e.rotation_euler=(0,q.uniform(-.09,.09),0);N9.append(e)
garland("cal9",(NI-14,1.0,17.0),(NI+14,1.0,17.0),1.7,31,1.0,wire='2a3050');lamp("cal9","POINT","Свет у стены",(NI+6,-16,16),3400,(1,.86,.66),size=3.)
# ================================================================ снег, салют, иголки, слеза, огни
SNE=empty("Снег у людей");SNA=flakes("snow","conf",110,(-30,30,-116,-62,-13,13),3,3,.16,('ffffff','e6f0ff','f4f8ff'));SNB=flakes("snow","conf",190,(-74,74,-84,30,-36,36),3,4,.42,('ffffff','e6f0ff','f4f8ff'));[setattr(o,"parent",SNE) for o in SNA]
SAL=[];q5=random.Random(9);B=MB();B.ball((0,0,0),(1,1,1),'ffffff',sub=1,m=1)
for i,c in enumerate(('ff5a5a','ffd23c','5fd0ff','8af07a','ff8ae0','ffffff')):
    B=MB();B.ball((0,0,0),(1,1,1),c,sub=1,m=1);me=mesh(B,"Искра");L=[]
    for j in range(30):v=Vector((q5.gauss(0,1),q5.gauss(0,1)*.6,q5.gauss(0,1))).normalized();o=inst(me,(0,0,0),0,.0001,"Реквизит","Искра");o["d"]=list(v);o.visible_shadow=False;L.append(o)
    SAL.append((((-62,120,112),(30,130,128),(-18,140,150),(70,120,104),(-88,130,138),(4,120,100))[i],.02+.21*i,L));put("salut",L)
NDL=pixels("needles",[(q.uniform(-2.6,2.6),HY+q.uniform(-2,2),q.uniform(2.5,8.5)) for _ in range(46)],.5,60,['3a8c48','4a9c54','2f7a3e','6fb048']);B=MB();B.ball((0,0,-.1),(.95,.7,1.1),'8fd6ff',sub=3,m=0);B.cone((0,0,.7),(0,0,2.1),.62,.05,'8fd6ff',k=14,sm=True);TRD=obj(B,"Слеза","Реквизит");put("teard",TRD);DSC=[]
for i,(c,p) in enumerate((((1,.2,.2),(-44,-40,50)),((.2,.5,1),(44,-42,54)),((1,.8,.1),(12,-70,62)),((.8,.2,1),(-26,-24,72)))):DSC.append(lamp("disco","POINT",f"Диско{i}",p,1,c,size=5.))
me,tme,czh=HT["god"];HHE=empty("Колпак в руке");HHE.scale=(GG,)*3;o=bpy.data.objects.new("Колпак снятый",me);coll("Реквизит").objects.link(o);o.parent=HHE;o.location.z-=czh+.44;t_=text("2026",(0,-1.09,czh+.86-czh-.44),.50,'ffcf45',"Реквизит",ex=.03);t_.parent=HHE;put("hathand",o,t_);noshadow("Искра","Снег у")
# ================================================================ планы
def brot(x,who,b,off):
    a=x.pres[who];L=np.array(a["loc"],float);rz=np.radians(np.array(a["rz"],float));sc=a["sc"] if np.isscalar(a["sc"]) else 1;of=np.asarray(off,float);of=np.tile(of,(len(L),1)) if of.ndim==1 else of;P=np.array([p[b][0]+np.asarray(p[b][1])@o_ for p,o_ in zip(a["poses"],of)],float)*sc;return np.stack([L[:,0]+P[:,0]*np.cos(rz)-P[:,1]*np.sin(rz),L[:,1]+P[:,0]*np.sin(rz)+P[:,1]*np.cos(rz),L[:,2]+P[:,2]],1)
def bpos(x,who,b):
    a=x.pres[who];L=np.array(a["loc"],float);rz=np.radians(np.array(a["rz"],float));P=np.array([p[b][0] for p in a["poses"]],float)*(a["sc"] if np.isscalar(a["sc"]) else 1);return np.stack([L[:,0]+P[:,0]*np.cos(rz)-P[:,1]*np.sin(rz),L[:,1]+P[:,0]*np.sin(rz)+P[:,1]*np.cos(rz),L[:,2]+P[:,2]],1)
SPC=("hathand","sokh","p9","shov","leaf","cold")
def hook(q,x):
    f0,n,fr,u,t=x.f0,x.n,x.fr,x.u,x.t;st=q["set"];D=q["dur"];nm=q["name"];g=lambda k,d=None:q.get(k) if q.get(k) is not None else d;T=q["t"]+t;ar=lambda v:np.array(v,float) if isinstance(v,(list,tuple)) else np.full(n,float(v));on=set()
    if st=="sq":on|={"sq","snow"}
    if st=="cal":on|={"cal9"} if g("nine") is not None else {"cal"}
    for k in("crowd","crowd2","mand","oli","sock","pod","tears","staff","tracks","bike","swim","salut","disco","nsock","needles","teard"):
        if g(k) is not None:on|={k}
    if g("beyond"):on|={"by_"+q["beyond"]}
    if "mama" in x.pres and g("oli"):on|={"shov"}
    if "mayor" in x.pres and g("pod"):on|={"leaf"}
    if g("cold"):on|={"cold"}
    if q.get("beyond")=="warm":on|={"wfar"} if "god" in x.pres else {"wnear"}
    if g("sokh"):on|={"sokh"}
    for w in SCF:
        if w in x.pres:on|={"scf_"+w}
    for i in range(4):
        if st=="sq" and (i<3 or g("pegs",0)>=4 or nm in("Мне по колено","Через год поговорим")):on|={f"peg{i}"}
    if "god" in x.pres:on|={"hands_god"}|({"hat_god"} if not g("bald") else set())
    if "nov" in x.pres:on|={"hat_nov","hands_nov"}
    for k in GR:vis(GR[k],f0,k in on)
    # часы
    for w,k in(("god","clk"),("nov","nclk")):
        if w in x.pres:
            c=g(k,(23,59));a=c[0]*60+c[1];b=(c[2]*60+c[3]) if len(c)>3 else a;b=b+1440 if b<a else b;m=a+(b-a)*u+(.04*np.sin(np.floor(t*2)*9) if w=="god" else 0);clockhands(w,fr,(m//60)%24,m%60) if len(set(np.floor(m/60)))==1 else clockhands(w,fr,np.floor(m/60)%24,m%60)
    key(HNG,"rotation_euler",2,fr,np.radians(ar(g("dopen",0.))))
    # снег: у людей — вокруг цели камеры
    key(SNE,"location",0,[f0],[float(np.round(np.mean(x.l[:,0]))) if st=="sq" and np.mean(x.l[:,1])<-60 else 0.]);flakesanim(SNA,fr,t,q["t"],3.2,26.,.5);[key(o,"location",2,fr,((j/3*26-T*3.2*(1+.12*j))%26)-0.) for j,o in enumerate(SNA)];[(key(o,"location",2,fr,((j/3*72-T*8.5*(1+.12*j))%72)+0.),key(o,"location",0,fr,1.6*np.sin(T*.9+j*2))) for j,o in enumerate(SNB)]
    key(HOPC,"location",2,fr,1.5*np.abs(np.sin(pi*t/.476)) if g("jumps") else 0*t)
    if g("disco"):[crv(o.data,"energy",0,fr,62000*np.clip(np.sin(t*2*pi/.476*(.5+.25*(i%3))+i*1.7),0,1)) for i,o in enumerate(DSC)]
    if g("salut"):
        for c,t0,L in SAL:
            tt=np.maximum(0,t-t0)
            for o in L:d_=np.array(o["d"]);R_=30*(1-np.exp(-3.4*tt));P=np.array(c)+np.outer(R_,d_)-np.outer(9*tt**2,(0,0,1));k=np.where(t<t0,.0001,1.15*np.clip(1.25-tt*.95,.0001,1));key3(o,"location",fr,P);[key(o,"scale",i,fr,k) for i in range(3)]
    if g("needles") is not None:pixanim(NDL,fr,t,[q["needles"]+.05*(i%30)*(1 if q["needles"]==0 else .1) for i in range(len(NDL))],-5.,.9,1.6,5)
    if g("teard") is not None:
        t0=q["teard"];tt=np.maximum(0,t-t0);k=np.where(t<t0,.0001,np.minimum(1.25,.3+tt*3));v=np.clip(tt/.62,0,1)**1.7;key3(TRD,"location",fr,brot(x,"god","head",np.stack([.50+.08*v,-1.02-.22*v,1.02-1.05*v],1)));[key(TRD,"scale",i,fr,k) for i in range(3)]
    # календарь
    if g("tear"):
        for i,(e,t0) in enumerate(zip(PGS,q["tear"])):w=np.maximum(0,t-t0);v=np.clip(w/.75,0,1);key3(e,"location",fr,np.stack([CA+0*t-5.*v**1.6+1.2*np.sin(w*5)*v,.30-.06*(1-i)-7.*v**1.1,8.0+1.2*np.sin(v*pi)-9.5*v**2],1));key(e,"rotation_euler",0,fr,-1.9*v);key(e,"rotation_euler",1,fr,.9*v*np.sin(w*4+1))
    if g("nine") is not None:f=f0+int(round(q["nine"]*30));vis(GR["p9"],f0,False);vis(GR["p9"],f,True);w=np.maximum(0,t-q["nine"]);[key(N9[8],"scale",i,fr,1+.7*np.exp(-16*w)*np.cos(w*30)) for i in range(3)]
    if g("sock") is not None:
        t0=q["sock"];vis(GR["sokh"],f0,False);vis(GR["sokh"],f0+int(round(t0*30)),True);v=sm((t-t0+.32)/.30);key3(LID,"location",fr,np.stack([SK+3.4*v,HY-1.5+0*t,2.0+1.6*np.sin(v*pi)-1.75*v],1));key(LID,"rotation_euler",1,fr,.9*v)
    if g("hatoff") is not None:
        t0=q["hatoff"];f=f0+int(round(t0*30));vis(GR["hat_god"],f,False);vis(GR["hathand"],f0,False);vis(GR["hathand"],f,True);H=bpos(x,"god","hdR");v=sm((t-t0)/.5);key3(HHE,"location",fr,H+np.stack([4.*(1-v)+1.5*v,-1.+0*t,-4.6+0*t-1.*v],1));key(HHE,"rotation_euler",1,fr,-.35*v)
    elif g("bald") and "god" in x.pres:
        vis(GR["hathand"],f0,True);H=bpos(x,"god","hdL");key3(HHE,"location",fr,H+np.array([-1.,-2.,-6.2]));key(HHE,"rotation_euler",1,fr,.25+.12*np.sin(t*6))
play(hook)
save("Town-E14",12,.5)
