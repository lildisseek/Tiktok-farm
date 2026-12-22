"""«В этом городе» 11 «Не трогай музыку»: океан с великаном-моряком, город на макушке, лицо, ухо с радио, вторая макушка, под водой → Town-E11.blend"""
import sys
sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep11")
from kit import *
from kidface import *
from world import *
import models as M
SH=init("/home/claude/ep11",11);r=random.Random(11);q=random.Random(5);X=TWN[0]
hv,hn=houses();tree,pine,GRS,FLW=greens();P_up,P_dn=people()
WALL=['e98a63','f2c46b','8fb8c9','d9736a','b8cf8a','f0a58a','f6e2b8'];ROOF=['8a4238','b3553c','2f7f9a','6a4a8a']
# ================================================================ маленький город на голове
def mh(B,x,y,z,a,w,d,h,wl,rf,W=None,lit=True):
    c,s=cos(a),sin(a);T=lambda p:(x+p[0]*c-p[1]*s,y+p[0]*s+p[1]*c,z+p[2]);B.box((x,y,z+h/2),(w,d,h),wl,W,(0,0,a));e=.07*w
    v=[(-w/2-e,-d/2-e,h),(w/2+e,-d/2-e,h),(w/2+e,d/2+e,h),(-w/2-e,d/2+e,h),(0,-d/2-e,h+.64*w),(0,d/2+e,h+.64*w)];B.add([T(p) for p in v],[(0,1,4),(2,3,5),(1,2,5,4),(3,0,4,5),(0,3,2,1)],[wl,wl,rf,rf,rf],W)
    for i in(-1,1):
        for j in range(4):
            zz=h*.26+j*w*.60
            if zz<h*.92:B.box(T((i*w*.23,-d/2-.01,zz)),(w*.20,w*.05,w*.30),'ffe9a0' if lit else 'bfe3f2',W,(0,0,a),m=1 if lit else 0)
def minitown(B,z,W,R=1.3,seed=3,lit=True):
    q_=random.Random(seed);k=R/1.3
    B.cone((0,0,z-.20*k),(0,0,z),R*.74,R*.98,'8a5a34',W,k=36);B.cone((0,0,z),(0,0,z+.08*k),R*1.0,R*.97,'74c456',W,k=36);B.cone((0,0,z+.08*k),(0,0,z+.092*k),.40*R,.40*R,'dfcfa4',W,k=26)
    for i in range(54):a=2*pi*i/54+q_.uniform(-.04,.04);l=q_.uniform(.10,.30)*k;B.cone((R*.98*cos(a),R*.98*sin(a),z+.06*k),(R*(1.03+.06*q_.random())*cos(a),R*(1.03+.06*q_.random())*sin(a),z+.02*k-l),.062*k,.006,q_.choice(['5fae45','74c456','8ad468','4f9a3a']),W,k=4)
    z+=.08*k
    for rr,n,s in((.56,9,.30),(.80,16,.25)):
        for i in range(n):
            a=2*pi*(i+.5*(n>10))/n+q_.uniform(-.06,.06);h=s*q_.uniform(1.05,1.9)*k;w=s*.80*k;mh(B,rr*R*cos(a),rr*R*sin(a),z,a+pi/2,w,w*.9,h,q_.choice(WALL),q_.choice(ROOF),W,lit)
    for i in range(16):
        a=q_.uniform(0,2*pi);rr=q_.uniform(.66,.70) if i%2 else q_.uniform(.91,.95);p=(rr*R*cos(a),rr*R*sin(a),z+.11*k);B.ball(p,(.075*k,.075*k,.10*k),q_.choice(['3f8f3a','57a846','2f7a3e']),W,1,sm=False)
    x,y=-.20*R,.16*R                                              # маяк
    for i in range(5):B.cone((x,y,z+i*.17*k),(x,y,z+(i+1)*.17*k),(.125-.010*i)*k,(.115-.010*i)*k,['f6f4ee','e23b32'][i%2],W,k=14)
    B.cone((x,y,z+.85*k),(x,y,z+.89*k),.13*k,.13*k,'2a2f45',W,k=14);B.cone((x,y,z+.89*k),(x,y,z+1.02*k),.075*k,.075*k,'fff0a0',W,k=12,m=1);B.cone((x,y,z+1.02*k),(x,y,z+1.16*k),.11*k,.01,'e23b32',W,k=12)
    x,y=.27*R,.10*R;B.box((x,y,z+.30*k),(.26*k,.26*k,.60*k),'c9705a',W);B.box((x,y-.135*k,z+.47*k),(.17*k,.02*k,.17*k),'fffaf0',W);B.cone((x,y,z+.60*k),(x,y,z+.92*k),.21*k,.01,'2f7f9a',W,k=4)     # ратуша
# ================================================================ великан-моряк
def ex_mor(beard=('3f9a5a','2f7f4a','57b56a'),stripe='2f5fb8',nose='d98f66',seed=3,skin='e6a67c'):
    def f(B,q_):
        t=q_["top"];hw,hd=q_["hw"],q_["hd"];R=q_["R"];D=q_["D"];tw,td=q_["tw"],q_["td"];y=-hd/2;cz=q_["c"].z;z=q_["z"];hz=q_["hz"];rr=random.Random(seed);aw,lw=.80,1.04
        minitown(B,t+.10,"head",1.36,seed);B.box((0,.03,t+.0),(hw+.10,hd+.08,.20),'6fbf55',"head",b=.06)
        B.ball((0,y-.12,cz-.05),(.20,.19,.16),nose,"head",sub=3)
        for i in range(19):
            x=-.62+i*1.24/18;L=.34+.62*(1-abs(x)/.70)**.8+rr.uniform(-.07,.09);B.cone((x,y+.02-.07*(1-abs(x)),cz-.43),(x*1.06+rr.uniform(-.06,.06),y-.14-.05*(1-abs(x)),cz-.43-L),.095,.012,rr.choice(beard),{"head":.65,"head.lag":.35},k=6)
        for sx in(-1,1):
            B.cone((sx*.03,y-.18,cz-.19),(sx*.46,y-.08,cz-.33),.075,.012,beard[0],"head",k=6)
            for i in range(6):B.cone((sx*(hw/2+.02),-.50+i*.13,cz+.02),(sx*(hw/2+.09),-.52+i*.13,cz-.70-rr.uniform(0,.2)),.085,.012,rr.choice(beard),{"head":.7,"head.lag":.3},k=5)
            for i in range(5):B.cone((sx*.45*cos(i*.9),.55+.05*i%2,t-.05),(sx*(.70+.05*i),.62,t-.75-rr.uniform(0,.3)),.12,.012,rr.choice(['5fae45','74c456','4f9a3a']),{"head":.6,"head.lag":.4},k=5)
        for i in range(12):a,b=2*pi*i/12,2*pi*(i+1)/12;B.cone((hw/2+.12,.06+.10*cos(a),cz-.30+.10*sin(a)),(hw/2+.12,.06+.10*cos(b),cz-.30+.10*sin(b)),.026,.026,'ffcf45',"head",k=5)
        wt=lambda p:(lambda u:{"chest":u,"hips":1-u})(M.smooth(z+D["waist"]-.62,z+D["waist"]+.62,p[2]))
        for i in range(6):
            zz=z+.40+i*.30
            if zz+.15<hz-.02:B.limb(0,0,zz+.15,zz,tw+.03,td+.03,lambda _:stripe,wt,ch=.13,step=.2)
        for n,sx in(("R",-1),("L",1)):
            s=R["ua"+n];e=R["fa"+n][2];h=e-D["fa"];off=sx*(tw/2+aw/2)
            for i in range(5):
                zz=s[2]+.14-i*.30
                if zz-.15>h+.80:B.limb(off,0,zz,zz-.15,aw+.03,aw+.09,lambda _:stripe,M.armw(n,e,h),ch=.13,step=.2)
            lx=sx*(lw/2+.01);[B.box((lx+(-.38+i*.19)*1.,-.80,.11),(.165,.22,.20),skin,"ft"+n,b=.05) for i in range(5)]
        B.box((0,0,z+.10),(tw+.06,td+.06,.22),'5a3a22',{"hips":1},b=.03);B.box((0,-td/2-.05,z+.10),(.44,.08,.34),'ffcf45',"hips",b=.04)
        k_=R["faL"][2];ox=(tw/2+aw/2);yy=-aw/2-.045                                       # якорь на предплечье
        for p,d_ in(((ox,yy,k_-.62),(.06,.03,.40)),((ox,yy,k_-.50),(.26,.03,.06)),((ox-.12,yy,k_-.78),(.18,.03,.06)),((ox+.12,yy,k_-.78),(.18,.03,.06))):B.box(p,d_,'2f4f9a',{"faL":.6,"hdL":.4})
    return f
BASE_=dict(skin='e6a67c',top='f6f4ee',pants='2f4f9a',shoe='e6a67c',sole='c98a62',leg2='e6a67c',sock='e6a67c',short=1.30,tw=2.3,td=1.2,lw=1.04,aw=.80,cuff=.75,brow='2f7f4a')
M.SPEC["mor"]=dict(BASE_,extra=ex_mor());M.SPEC["mor2"]=dict(BASE_,skin='c9d8c4',shoe='c9d8c4',sole='a0b4a4',leg2='c9d8c4',sock='c9d8c4',pants='6a3f5a',brow='e6ece6',extra=ex_mor(('e6ece6','cfdad4','f6faf6'),'8a4a6a','aebfa8',8,'c9d8c4'))
def ex_pek(B,q_):
    t=q_["top"];M.hair_tufts(B,q_,'b3472f',6,False);B.cone((0,.02,t-.02),(0,.02,t+.34),.70,.70,'fbfaf6',"head",k=20);[B.ball((.42*cos(a),.02+.42*sin(a),t+.52),(.36,.36,.32),'fbfaf6',{"head":.6,"head.lag":.4},2) for a in np.linspace(0,2*pi,7)[:-1]];B.ball((0,.02,t+.66),(.42,.42,.34),'fbfaf6',{"head":.5,"head.lag":.5},2)
    y=-q_["td"]/2;z=q_["hz"];B.box((0,y-.03,z-1.15),(1.45,.07,1.9),'fbfaf6',{"chest":.5,"hips":.5},b=.03);B.box((0,y-.08,z-1.35),(.8,.05,.42),'e9dcc0',{"chest":.4,"hips":.6},b=.02)
    for sx in(-1,1):B.cone((sx*.02,-q_["hd"]/2-.12,q_["c"].z-.17),(sx*.40,-q_["hd"]/2-.08,q_["c"].z-.14),.10,.02,'8a3520',"head",k=6)
def ex_apt(B,q_):
    t=q_["top"];M.hair_tufts(B,q_,'4a3a30',12,True);y=-q_["hd"]/2;ez=q_["c"].z+.085
    for sx in(-1,1):
        for i in range(14):a,b=2*pi*i/14,2*pi*(i+1)/14;B.cone((sx*.295+.235*cos(a),y-.09,ez+.255*sin(a)),(sx*.295+.235*cos(b),y-.09,ez+.255*sin(b)),.028,.028,'2a2f45',"head",k=5)
    B.box((0,y-.09,ez),(.14,.04,.05),'2a2f45',"head");y=-q_["td"]/2;z=q_["hz"]
    for sx in(-1,1):B.box((sx*.52,y-.03,z-1.2),(.92,.07,2.2),'fdfdfb',{"chest":.5,"hips":.5},b=.03)
    B.box((.52,y-.09,z-.55),(.44,.05,.15),'2fae5a',"chest");B.box((.52,y-.09,z-.55),(.15,.05,.44),'2fae5a',"chest");B.box((0,y-.02,z-.5),(.18,.06,.8),'2fae5a',"chest")
M.SPEC["pek"]=dict(skin='e8b08a',top='f6f0e6',pants='5a4636',shoe='2c2622',brow='8a3520',extra=ex_pek);M.SPEC["apt"]=dict(skin='e2a67c',top='fdfdfb',pants='3a4a5a',shoe='2c2622',brow='4a3a30',extra=ex_apt)
ACT=cast_all({});MO=ACT.get("mor");camera();G.cam.data.clip_end=9800;sky(("day","night","dawn","glass"));G.beat=dict(just=(60/81.5,.34),grid=(60/79.1,.15))
# ================================================================ океан
SEAE=empty("Океан");RR=[0,90]+[90*(9200/90)**(k/22) for k in range(1,23)];hx=lambda c:np.array([int(c[i:i+2],16) for i in(0,2,4)],float);CK=[(0,'2878d8'),(200,'2a7bda'),(600,'3a8ce2'),(1500,'5ea6e8'),(3500,'88c0ee'),(9200,'a6d2f2')]
def seac(r_):
    for (a,ca),(b_,cb) in zip(CK,CK[1:]):
        if r_<=b_:u=(r_-a)/(b_-a);return '%02x%02x%02x'%tuple(int(round(v)) for v in hx(ca)*(1-u)+hx(cb)*u)
    return CK[-1][1]
CC=[seac(.5*(a+b_)) for a,b_ in zip(RR,RR[1:])];B=MB();N=80
for j in range(len(CC)):
    v=[(RR[j]*cos(2*pi*i/N),RR[j]*sin(2*pi*i/N),0) for i in range(N)]+[(RR[j+1]*cos(2*pi*i/N),RR[j+1]*sin(2*pi*i/N),0) for i in range(N)];B.add(v,[(i,i+N,(i+1)%N+N,(i+1)%N) for i in range(N)],CC[j])
o=obj(B,"Море");o.parent=SEAE;o.visible_shadow=False;put("seaw",o);DSH=[]
for g_ in range(3):
    B=MB()
    for i in range(210):
        a=q.uniform(0,2*pi);R_=26+620*q.random()**1.7;L=q.uniform(1.6,5.2)*(1+R_/260);w=L*q.uniform(.07,.13);x,y=R_*cos(a),R_*sin(a);z=.14+R_*.0016
        B.add([(x+L*cx,y+w*cy,z) for cx,cy in((-1,0),(-.6,-.75),(0,-1),(.6,-.75),(1,0),(.6,.75),(0,1),(-.6,.75))],[tuple(range(8))],q.choice(['dff2ff','a9d8f8','62a8ee','ffffff','8cc6f4']))
    o=obj(B,f"Блики{g_}");o.parent=SEAE;o.visible_shadow=False;DSH.append(o);put("seaw",o)
def ann(B,r0,r1,z,c,n=44,wob=.0,m=0):
    v=[(r0*(1+wob*sin(7*2*pi*i/n))*cos(2*pi*i/n),r0*(1+wob*sin(7*2*pi*i/n))*sin(2*pi*i/n),z) for i in range(n)]+[(r1*(1+wob*sin(5*2*pi*i/n+1))*cos(2*pi*i/n),r1*(1+wob*sin(5*2*pi*i/n+1))*sin(2*pi*i/n),z) for i in range(n)];B.add(v,[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],c,m=m)
FO=[]
for k in range(2):B=MB();ann(B,0,1.,.0,'ffffff',36,.05);ann(B,1.10,1.34,.0,'d8f0ff',36,.05);o=obj(B,f"Пена{k}");o.visible_shadow=False;FO.append(o)
put("foam",FO);RPL=[]
for k in range(3):B=MB();ann(B,.90,1.,.0,'e8f7ff',48,.02);o=obj(B,f"Круг{k}");o.visible_shadow=False;RPL.append(o)
put("rpl",RPL);B=MB()
for i in range(18):a=2*pi*i/18;l=q.uniform(9,17);B.cone((3*cos(a),3*sin(a),0),((7+l*.35)*cos(a),(7+l*.35)*sin(a),l),q.uniform(1.4,2.4),.2,q.choice(['bfe6ff','ffffff','9fd6fa']),k=7,sm=True)
SPL=obj(B,"Всплеск","Реквизит");put("splash",SPL);B=MB();B.ball((0,0,0),(.8,.8,1.),'d8f2ff',sub=2);dm=mesh(B,"Капля");DRP=[]
for i in range(30):o=inst(dm,(0,0,0),0,.0001,"Реквизит","Капля");o["a"]=q.uniform(0,2*pi);o["v"]=q.uniform(9,26);o["up"]=q.uniform(24,52);o["s"]=q.uniform(.8,2.0);DRP.append(o)
put("splash",DRP);GUL=[]
for k in range(4):
    B=MB();B.ball((0,0,0),(.34,1.0,.30),'ffffff',sub=2);B.cone((0,-.9,.05),(0,-1.4,0),.12,.02,'ffb02e',k=5)
    for sx in(-1,1):B.add([(0,-.35,.1),(0,.45,.1),(sx*1.7,.30,.75),(sx*1.9,-.15,.80)],[(0,1,2,3)],'f4f8fc');B.add([(sx*1.9,-.15,.80),(sx*1.7,.30,.75),(sx*3.3,.55,.30)],[(0,1,2)],'aab6c6')
    GUL.append(obj(B,f"Чайка{k}"))
put("gulls",GUL)
CL=clouds(34,(0,40),(250,380),(48,190),(7,14));put("cls",CL);[put("cls",inst(G.cloudmesh,(q.uniform(-1,1)*900,q.uniform(700,1300),q.uniform(40,220)),0,q.uniform(16,30),"Небо","Облако")) for _ in range(12)]
CT=[inst(G.cloudmesh,(X+R_*sin(a),R_*cos(a),z),-a,s,"Небо","Облако") for a,R_,z,s in [(q.uniform(-1.5,1.5),q.uniform(190,360),q.uniform(-46,110),q.uniform(6,12)) for _ in range(30)]];put("clt",CT)
CF=[inst(G.cloudmesh,(FC[0]+R_*sin(a),R_*cos(a),z),-a,s,"Небо","Облако") for a,R_,z,s in [(q.choice([-1,1])*q.uniform(.35,1.5),q.uniform(190,360),q.uniform(-30,130),q.uniform(6,12)) for _ in range(26)]];put("clf",CF)
[setattr(o,"visible_shadow",False) for k in("cls","clt","clf") for o in GR[k]]
WF=[]                                                               # вода стекает с великана
if MO:
    for i,(b,x,y,z,l) in enumerate((("chest",-1.0,-.62,4.4,2.6),("chest",-.35,-.66,4.2,3.0),("chest",.45,-.66,4.3,2.8),("chest",1.05,-.60,4.4,2.4),("faR",-1.55,-.35,3.6,2.4),("faL",1.55,-.35,3.6,2.4),("head",-1.15,-.70,6.0,3.2),("head",1.15,-.62,6.0,3.4),("head",-.70,-1.10,6.0,2.2),("head",.75,-1.12,6.0,2.4))):
        B=MB();B.cone((x,y,z),(x*1.03,y-.10,z-l),.075,.035,'d8f2ff',k=7,sm=True);B.cone((x+.13,y,z-.1),(x*1.03+.13,y-.10,z-l*.7),.045,.02,'ffffff',k=6,sm=True);o=obj(B,f"Струя{i}","Реквизит");o.visible_shadow=False;bonechild(o,MO[0],b);WF.append(o)
put("falls",WF)
# ================================================================ город на макушке
B=MB();B.cone((X,0,-12),(X,0,-.8),TR*.86,TR*.99,'8a5a34',k=72);B.cone((X,0,-.8),(X,0,0),TR*1.005,TR,'74c456',k=72)
for i in range(190):a=2*pi*i/190;l=q.uniform(2.5,8);B.cone((X+TR*.99*cos(a),TR*.99*sin(a),-.1),(X+(TR+q.uniform(1,3.4))*cos(a),(TR+q.uniform(1,3.4))*sin(a),-l),1.25,.06,q.choice(['5fae45','74c456','8ad468','4f9a3a']),k=5)
put("town",obj(B,"Макушка"));B=MB();B.box((X,-6,.03),(62,46,.06),'cdbb92')
for i in range(25):
    for j in range(18):
        if q.random()<.72:B.box((X-30+i*2.5+q.uniform(-.06,.06),-28+j*2.5,.07),(2.34,2.34,.05),q.choice(['e2d3ac','d8c79c','eadcb8','d2c096']),b=.0)
put("town",obj(B,"Площадь"))
for i in range(40):
    a=q.uniform(0,2*pi);R_=q.uniform(47,56);x,y=R_*cos(a),R_*sin(a)
    if (y>-20 or abs(x)>26) and not(-22<x<34 and y>26):put("town",inst(tree if i%3 else pine,(X+x,y,0),q.uniform(0,6),q.uniform(.9,1.5),n="Дерево"))
for i in range(60):
    a=q.uniform(0,2*pi);R_=q.uniform(46,57);put("town",inst((GRS+FLW)[i%7],(X+R_*cos(a),R_*sin(a),0),q.uniform(0,6),q.uniform(.7,1.2),n="Трава"))
HS=empty("Дома едут");HB=empty("Дома второй ряд едут");PS=empty("Толпа едет")
def hrow(k,par,me,x,y,rz,sc=1.):o=inst(me,(X+x,y,0),rz,sc,n="Дом");o.parent=par;put(k,o)
for i in range(9):hrow("rows",HS,hv[(i*2+1)%6],-34+i*8.5,22,0)
for i in range(8):hrow("rows",HB,hv[(i*5+2)%6],-34+i*9.6,34,0,1.32)
for sx in(-1,1):
    for j in range(4):hrow("rows",HS,hv[(j*2+(sx>0))%6],sx*28.5,-11+j*8.4,-sx*pi/2)
B=MB()
for x,y in((-8.6,-13),(8.6,-13),(-15.5,5),(15.5,5)):B.cone((X+x,y,0),(X+x,y,.5),.50,.42,'2f3448',k=10);B.cone((X+x,y,.4),(X+x,y,8.6),.19,.14,'2f3448',k=8);B.box((X+x,y,8.7),(1.0,1.0,.16),'2f3448');B.box((X+x,y,9.2),(.62,.62,.85),'fff0b8',b=.08,m=1);B.cone((X+x,y,9.6),(X+x,y,10.1),.58,.05,'2f3448',k=4)
put("lamps",obj(B,"Фонари"));put("lamps",garland("lamps",(X-15.5,5,9.0),(X+15.5,5,9.0),2.2,31,1.2))
crowd("cr",P_dn,17,(X-20,X+20,1.5,14),lambda x,y:(x,-60),False,3,ex=lambda x,y:abs(x-X)<2.2 and y<6,md=3.0)
for o in GR["cr"]:o.parent=PS
# ---------------------------------------------------------------- пекарня и аптека
def shop(n,wall,trim,sign,sc_,icon):
    e=empty(n);B=MB();B.box((0,0,4.4),(10.4,8,8.8),wall,b=.10);B.box((0,0,.5),(10.7,8.3,1.),'9a8f88',b=.05);B.box((0,0,8.95),(11.2,8.8,.5),trim,b=.08);B.box((-1.7,-4.06,3.6),(5.6,.16,3.6),trim,b=.05);B.box((-1.7,-4.16,3.6),(5.0,.14,3.0),'cfeefa' if icon=="x" else 'ffe6b0',b=.03);B.box((3.2,-4.08,2.7),(2.4,.2,5.0),trim,b=.05);B.box((3.2,-4.20,2.6),(1.9,.14,4.5),sc_,b=.04);B.ball((3.9,-4.32,2.6),(.13,.10,.13),'ffcf45',sub=1)
    for i in range(9):B.add([(-4.9+i*.75,-4.1,6.3),(-4.15+i*.75,-4.1,6.3),(-4.15+i*.75,-5.7,5.4),(-4.9+i*.75,-5.7,5.4)],[(0,1,2,3)],[sc_,'fffaf0'][i%2]);B.add([(-4.9+i*.75,-5.7,5.4),(-4.15+i*.75,-5.7,5.4),(-4.15+i*.75,-5.72,5.0),(-4.52+i*.75,-5.72,4.8),(-4.9+i*.75,-5.72,5.0)],[(0,1,2,3,4)],[sc_,'fffaf0'][i%2])
    B.box((0,-4.3,7.5),(9.6,.35,1.75),sc_,b=.08)
    if icon=="x":B.box((0,-3.9,11.2),(1.1,.6,3.4),'2fc05f',b=.08,m=1);B.box((0,-3.9,11.2),(3.4,.6,1.1),'2fc05f',b=.08,m=1);[B.cone((-3.6+i*.95,-4.4,2.2),(-3.6+i*.95,-4.4,3.0+.3*(i%2)),.26,.26,['5a9fe0','e8705a','8ad468','ffd23c'][i%4],k=10) for i in range(5)]
    else:
        P=[(1.35*sin(2*pi*u)*(1.),1.0*cos(2*pi*u)-.45*cos(4*pi*u)) for u in np.linspace(0,1,25)];[B.cone((a[0]*1.3,-3.9,11.0+a[1]*1.2),(b[0]*1.3,-3.9,11.0+b[1]*1.2),.34,.34,'c97a2c',k=8,sm=True) for a,b in zip(P,P[1:])];[B.ball((-3.7+(i%5)*1.0,-4.36,2.55+.55*(i//5)),(.44,.30,.30),'d9963f',sub=2) for i in range(10)]
    o=obj(B,n);o.parent=e;t_=text(sign,(0,-4.52,7.12),1.12,'ffffff',ex=.05);t_.parent=e;put("shops",o,t_);return e
BKE=shop("Пекарня",'f6d58a','fff4e0',"ПЕКАРНЯ",'c9502e',"b");APE=shop("Аптека",'eaf4f0','ffffff',"АПТЕКА",'2f9f5a',"x");B=MB();B.ball((0,0,0),(.85,.60,.52),'d9963f',sub=3);[B.box((x,-.30,.36),(.10,.50,.10),'b8702a',r=(0,0,.5),b=.03) for x in(-.35,0,.35)];bm_=mesh(B,"Булка");BUN=[inst(bm_,(0,0,0),0,1.,"Реквизит","Булка") for _ in range(12)];put("buns",BUN)
# ---------------------------------------------------------------- прилавок с рецептом
B=MB();B.box((X,2.4,5.4),(17,.6,10.8),'f4e6c8');B.box((X-4.25,2.05,5.4),(8.5,.1,10.8),'e4f2ea')
for z in(3.4,6.4,9.0):B.box((X,1.6,z),(15.6,1.3,.22),'a8703c',b=.04)
for z in(3.4,6.4,9.0):
    for i in range(6):x=X+1.0+i*1.12;B.ball((x,1.45,z+.42),(.50,.42,.34),q.choice(['d9963f','c97f30','e6ab58']),sub=2)
    for i in range(8):x=X-6.9+i*.86;h=q.uniform(.7,1.25);B.cone((x,1.45,z+.1),(x,1.45,z+.1+h),.28,.28,q.choice(['5a9fe0','e8705a','8ad468','ffd23c','b98ae0']),k=12);B.cone((x,1.45,z+.1+h),(x,1.45,z+.32+h),.20,.20,'ffffff',k=10)
B.box((X,-3.4,1.25),(12.5,1.5,2.5),'b9783f',b=.06);B.box((X,-3.45,2.58),(13.1,2.0,.22),'d9a05c',b=.05);[B.box((X-5+i*2.5,-4.18,1.2),(1.9,.10,1.7),'a5672f',b=.05) for i in range(5)]
for i in range(3):B.ball((X+2.6+i*1.15,-3.5,3.02),(.60,.44,.38),'d9963f',sub=3)
B.box((X+3.7,-3.5,2.74),(4.0,1.4,.10),'dfe6ee',b=.04);B.box((X,-6,-.3),(40,24,.6),'c9a878');put("counter",obj(B,"Прилавок"));B=MB();B.box((0,0,0),(3.05,.05,3.7),'fffdf4',b=.0);B.box((0,-.04,1.38),(.62,.03,.18),'2fae5a');B.box((0,-.04,1.38),(.18,.03,.62),'2fae5a');RCP=obj(B,"Рецепт","Реквизит")
for s_,z,h,c in(("РЕЦЕПТ",.62,.44,'2f9f5a'),("БУЛОЧКА",.02,.42,'2a2f45'),("3 РАЗА",-.62,.42,'c9302a'),("В ДЕНЬ",-1.20,.42,'c9302a')):t_=text(s_,(0,-.045,z),h,c,"Реквизит",ex=.01);t_.parent=RCP;put("counter",t_)
RCP.location=(X-3.30,-3.05,4.35);RCP.rotation_euler=(-.12,.05,.10);put("counter",RCP)
# ---------------------------------------------------------------- дом 7, письмо, суп, урок
H7=empty("Дом 7");o=inst(hv[1],(0,0,0),0,1.05,n="Дом 7");o.parent=H7;B=MB();B.box((0,-4.05,9.6),(3.4,.25,1.9),'2f5fb8',b=.10);b_=obj(B,"Номер");b_.parent=H7;t_=text("№ 7",(0,-4.22,9.12),1.15,'ffffff',ex=.03);t_.parent=H7;put("h7",o,b_,t_)
if "courier" in ACT:
    B=MB();B.box((-1.34,-.85,1.98),(1.5,.08,1.0),'fffdf4',b=.02);B.add([(-2.05,-.90,2.46),(-.63,-.90,2.46),(-1.34,-.905,1.95)],[(0,1,2)],'e9dcc0');B.box((-.92,-.91,2.24),(.26,.03,.30),'e23b32');o=obj(B,"Письмо","Реквизит");bonechild(o,ACT["courier"][0],"hdR");put("letter",o)
def tube(B,P,rd,c,k=8):[B.cone(tuple(a),tuple(b),rd,rd,c,k=k,sm=True) for a,b in zip(P,P[1:])]
bez=lambda a,b,c,d_,n=16:[Vector(a)*(1-u)**3+Vector(b)*3*u*(1-u)**2+Vector(c)*3*u*u*(1-u)+Vector(d_)*u**3 for u in np.linspace(0,1,n)]
B=MB()
for x,y in((-6.6,3),(6.6,3),(0,6)):B.cone((X+x,y,0),(X+x*.06,1.8+(y-1.8)*.06,12.6),.26,.18,'8a5a34',k=8)
B.cone((X,1.8,12.4),(X,1.8,10.7),.07,.07,'4a4038',k=6);B.cone((X,1.8,8.0),(X,1.8,10.4),1.75,2.05,'c4ccd6',k=26);B.cone((X,1.8,10.35),(X,1.8,10.55),2.2,2.2,'dfe6ee',k=26);[B.box((X+sx*2.35,1.8,9.7),(.5,.35,.35),'8d95a3',b=.08) for sx in(-1,1)];B.box((X,-.22,9.1),(2.7,.14,1.1),'c9302a',b=.05)
for (mx,my,mz),c in(((-4.4,-.80,5.02),'e8463c'),((0,-.80,5.02),'ffd23c'),((4.3,-.52,5.02),'3f8fd8')):tube(B,bez((X+mx*.22,.35,8.25),(X+(mx*.35 if mx else 3.0),-1.9,7.2),(X+(mx*.9 if mx else 2.6),-3.6,3.0),(X+mx,my,mz)),.17,c)
B.cone((X+4.3,0,0),(X+4.3,0,1.95),.95,.85,'b9783f',k=16);put("soup",obj(B,"Суп"),text("СУП",(X,-.32,8.72),.78,'ffffff',ex=.02))
o=inst(mesh(school(),"Школа"),(X+1,24,0),0,1.15,n="Школа");put("klass",o,text("ШКОЛА",(X+1,18.6,14.0),1.7,'ffffff',ex=.05));B=MB();B.box((X+1.2,7.4,12.4),(14.6,.4,7.4),'8a5a34',b=.08);B.box((X+1.2,7.15,12.4),(13.6,.2,6.4),'2a5a44');[B.box((X+1.2+sx*5.2,7.6,4.7),(.5,.5,9.6),'6a4526') for sx in(-1,1)]
for x,y in((-3.4,0),(3.0,-3.2),(7.2,-6.5)):B.cone((X+x,y,0),(X+x,y,.4),.9,.8,'4a5266',k=16);B.cone((X+x,y,.3),(X+x,y,6.2),.17,.17,'e8463c',k=10);B.ball((X+x,y,6.3),(.30,.30,.30),'ffd23c',sub=2)
put("klass",obj(B,"Доска"),text("УРОК 1:",(X+1.2,7.0,13.3),1.5,'fffdf4',ex=.02),text("ДЕРЖАТЬСЯ",(X+1.2,7.0,10.7),1.8,'ffe14a',ex=.02))
# ---------------------------------------------------------------- коврик, стол, миска
B=MB();B.box((X+1.,-7,.09),(8.6,6.6,.10),'e8463c',b=.03);B.box((X+1.,-7,.12),(7.4,5.4,.08),'fff3da');B.box((X+1.,-7,.14),(6.2,4.2,.08),'3f8fd8')
for x,y,z,c,a in((4.1,-5.2,.75,'ffd23c',.3),(5.5,-4.6,.75,'4fb56a',-.2),(4.8,-5.0,2.0,'e8463c',.7),(-2.8,-4.9,.75,'8f5ac0',.5)):B.box((X+x,y,z),(1.2,1.2,1.2),c,r=(0,0,a),b=.08);B.box((X+x-.0,y-.0,z),(1.24,.5,.5),'ffffff',r=(0,0,a),b=.04)
put("rug",obj(B,"Коврик"));TY=-8.0;B=MB();B.box((X,TY,2.55),(14.4,3.2,.30),'d9a05c',b=.05);[B.box((X+sx*6.5,TY+sy*1.2,1.25),(.45,.45,2.5),'a8703c') for sx in(-1,1) for sy in(-1,1)];B.box((X,TY-1.62,2.1),(14.4,.06,.7),'c98a48');put("tbl",obj(B,"Стол"));B=MB()
B.cone((0,0,0),(0,0,.16),.42,.42,'e8463c',k=20);B.cone((0,0,.14),(0,0,.86),.46,.95,'f6f0e6',k=22,sm=True);B.cone((0,0,.62),(0,0,.74),.83,.90,'e8463c',k=22);B.cone((0,0,.85),(0,0,.862),.93,.93,'d98a3a',k=22);bw=mesh(B,"Миска");BWL=[inst(bw,(0,0,0),0,1.,"Реквизит","Миска") for _ in range(3)];BWT=[inst(bw,(X-4+i*4.,TY,2.7),0,1.15,"Реквизит","Миска") for i in range(3)];put("bwl",BWL);put("bwt",BWT)
B=MB();B.ball((0,0,0),(1.5,1.5,1.5),'e8463c',sub=3);[B.ball((1.5*sin(a)*.74,1.5*cos(a)*.74,.0),(.62,.62,1.06),'fffaf0',sub=3) for a in np.linspace(0,2*pi,4)[:-1]];BAL_=obj(B,"Мяч","Реквизит");put("ball",BAL_)
B=MB();yb=-140;B.box((X,yb,-.3),(26,26,.6),'c98a48');[B.box((X-12+i*3,yb,.01),(.08,26,.03),'a8703c') for i in range(9)];n=48
RZ=((2.30,.42,'fff8ea'),(2.55,.62,'fff8ea'),(3.05,1.35,'fbf2e0'),(3.55,2.20,'e8463c'),(3.68,2.55,'fbf2e0'),(3.80,2.80,'ffffff'),(3.98,2.80,'ffffff'),(3.9,2.4,'e9dcc0'),(3.2,1.0,'e9dcc0'),(2.4,.0,'e9dcc0'))
for (r0,z0,c0),(r1,z1,c1) in zip(RZ,RZ[1:]):v=[(X+r0*cos(2*pi*i/n),yb+r0*sin(2*pi*i/n),z0) for i in range(n)]+[(X+r1*cos(2*pi*i/n),yb+r1*sin(2*pi*i/n),z1) for i in range(n)];B.add(v,[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],c0,sm=True)
B.add([(X+2.3*cos(2*pi*i/n),yb+2.3*sin(2*pi*i/n),.42) for i in range(n)],[tuple(range(n))],'fff8ea');[B.ball((X+x,yb+y,z),(s,s*.8,.07),'d98a3a',sub=2) for x,y,z,s in((1.7,-1.0,.44,.30),(-1.9,.9,.46,.20),(2.6,.8,.78,.16))]
B.box((X+4.6,yb-1.2,.35),(.42,5.2,.16),'c4ccd6',r=(0,0,-.35),b=.06);B.ball((X+5.55,yb+1.55,.42),(.82,1.15,.26),'c4ccd6',sub=3,r=(0,0,-.35));put("bot",obj(B,"Дно миски"),text("ЭТО",(X,yb+.16,.47),.95,'2f5fb8',rot=(0,0,0),ex=.02),text("ДНО",(X,yb-1.12,.47),1.15,'c9302a',rot=(0,0,0),ex=.02))
# ================================================================ лицо
K=kid("мор",'e6a67c','cf8a62','2f7f4a','2f7f4a','2f6fb0','f6f4ee',"mor");e=K["root"];rr=random.Random(4)
def kp(B,n,k="face"):o=obj(B,n,"Небо");o.parent=e;o.visible_shadow=False;put(k,o);return o
B=MB();sup(B,(0,-1.04,-.35),(.30,.36,.25),'d98f66',2.6,5);[B.ball((sx*.115,-1.30,-.52),(.055,.05,.045),'8a4a34',sub=2) for sx in(-1,1)]
for i in range(27):
    x=-.92+i*1.84/26;L=.40+.75*(1-abs(x)/1.0)**.8+rr.uniform(-.08,.10);B.cone((x,-.84-.12*(1-x*x),-.90+.16*abs(x)),(x*1.08+rr.uniform(-.08,.08),-1.02-.10*(1-x*x),-.92-L),.092,.014,rr.choice(('3f9a5a','2f7f4a','57b56a')),k=8,sm=True)
for sx in(-1,1):
    for i in range(3):B.cone((sx*.10,-1.06,-.58-.035*i),(sx*(.60+.05*i),-.95,-.70-.07*i),.062,.012,['3f9a5a','57b56a','2f7f4a'][i],k=8,sm=True)
    for i in range(13):B.cone((sx*(.94+.05*rr.random()),-.70+i*.036,rr.uniform(-.02,.16)),(sx*(1.02+.06*rr.random()),-.76+i*.036,-.60-rr.uniform(0,.45)),.042,.008,rr.choice(('3f9a5a','2f7f4a','57b56a')),k=7,sm=True)
    sup(B,(sx*1.07,.08,-.05),(.13,.25,.37),'dd9a70',2.6,4);sup(B,(sx*1.15,.05,-.04),(.075,.175,.28),'c97f5c',2.6,4);B.ball((sx*1.20,.01,-.05),(.045,.085,.13),'4a2018',sub=3)
kp(B,"Нос и борода");B=MB();minitown(B,.98,None,1.50,3,True);kp(B,"Город на лбу");B=MB();[B.limb(0,.22,-1.36-i*.30,-1.50-i*.30,3.92,2.06,lambda _:'2f5fb8',None,ch=.3,step=.3) for i in range(5)];kp(B,"Полоски")
for o in K["mouths"]:o.location.z-=.20
def recolor(o,c):
    a=o.data.color_attributes["Col"];n_=len(a.data);arr=np.tile(np.array(lin(c),np.float32),(n_,1));a.data.foreach_set("color",arr.ravel())
for s_ in "RL":
    recolor(K["lid"+s_],'c27d58');B=MB();[B.cone((x,-.03,.0),(x*1.35,-.17,-.10-.05*(1-abs(x)/.22)),.017,.004,'2a1610',k=6,sm=True) for x in np.linspace(-.21,.21,8)];o=obj(B,"Ресницы "+s_,"Небо");o.parent=K["lash"+s_];o.visible_shadow=False;put("face",o)
B=MB();rx=FC[0]+FS*1.17+4.6;B.cone((rx,FC[1]-1.9,60),(rx,FC[1]-1.9,-7),.15,.15,'c9a45c',k=8);[B.ball((rx,FC[1]-1.9,-6+i*3.2),(.32,.32,.30),'b58c44',sub=2) for i in range(21)];put("rope",obj(B,"Верёвка"))
SCD=empty("Смены");B=MB();B.box((0,0,3.2),(5.6,.3,5.4),'8a5a34',b=.08);B.box((0,-.18,3.2),(5.1,.12,4.9),'fffaf0',b=.03);[B.box((sx*2.2,.1,.4),(.35,.35,1.4),'6a4526') for sx in(-1,1)];o=obj(B,"Доска смен");o.parent=SCD;put("sched",o)
for i,(s_,c) in enumerate((("СМЕНЫ",'c9302a'),("ПН МЭР",'2a2f45'),("ВТ ТИМКА",'2a2f45'),("СР БАБУШКА",'2a2f45'),("ЧТ Я",'2a2f45'))):t_=text(s_,(0,-.27,4.85-i*.92),.66 if i==0 else .54,c,ex=.01);t_.parent=SCD;put("sched",t_)
# ================================================================ ухо внутри
ex_,ey_=ER[0],ER[1];CR=(ex_+1.6,ey_+2.0,2.62);B=MB();B.ball((ex_,ey_+1,4),(20,20,13),'e39a84',sub=4);put("ear",obj(B,"Пещера"));B=MB();sup(B,(ex_,ey_,-3.0),(24,24,3.0),'cf7f6a',5,4)
for x,y,s in((-7,6,2.6),(-9.5,3.5,1.9),(8.5,6,2.8),(10.5,2.5,2.0),(9.2,-4,1.4),(-10.5,-3,1.6)):B.ball((ex_+x,ey_+y,s*.25),(s,s*.95,s*.85),q.choice(['f2c14b','e6b03a','f7d06a']),sub=2,sm=False)
for i in range(9):a=q.uniform(.2,2.9);B.cone((ex_+13*cos(a),ey_+13*sin(a),12.5),(ex_+13*cos(a),ey_+13*sin(a),12.5-q.uniform(2,5)),.9,.1,'f2c14b',k=8,sm=True)
B.box((CR[0],CR[1],1.31),(4.6,3.2,2.62),'a8703c',b=.06)
for i in range(4):B.box((CR[0],CR[1]-1.64,.40+i*.62),(4.7,.10,.48),['b9783f','a5672f'][i%2],b=.03)
[B.box((CR[0]+sx*2.15,CR[1]-1.70,1.3),(.32,.12,2.6),'8a5a34') for sx in(-1,1)];B.box((ex_+2.0,ey_+10.6,7.0),(12.6,.4,6.6),'9a6a3c',b=.08);[B.box((ex_+2.0,ey_+10.35,4.6+i*1.6),(12.4,.08,.08),'7a5230') for i in range(4)]
for j in range(5):
    for i in range(9):
        x=ex_-3.3+i*1.28;z=9.4-j*1.16;[B.box((x+k*.17,ey_+10.28,z),(.07,.05,.74),'fff8ea',r=(0,.05*(k-1),0)) for k in range(4)];B.box((x+.25,ey_+10.24,z),(.86,.05,.08),'fff8ea',r=(0,.5,0))
B.ball((ex_-12.5,ey_+13.0,6.5),(4.4,1.0,4.9),'bfe6ff',sub=3,m=1);put("ear",obj(B,"Ухо внутри"));lamp("ear","POINT","Свет уха",(ex_-9,ey_+3,8),900,(.80,.92,1),size=2.);lamp("ear","POINT","Свет уха 2",(ex_-3,ey_-8,9),1100,(1,.86,.74),size=2.5)
RDE=empty("Радио");RDE.location=CR;B=MB();B.box((0,0,1.12),(3.9,1.8,2.24),'9a5a30',b=.16,seg=3);B.box((0,-.90,1.18),(3.56,.12,1.84),'f4e4c2',b=.06);[B.box((-.92,-.985,.72+i*.17),(1.42,.05,.075),'8a5a34') for i in range(7)];B.box((.98,-.97,1.60),(1.42,.06,.66),'3a2a20',b=.03);B.box((0,0,2.32),(2.2,.30,.16),'6a3f22',b=.06);[B.box((sx*1.0,0,2.26),(.22,.32,.30),'6a3f22',b=.05) for sx in(-1,1)];B.cone((1.55,.45,2.2),(2.75,.55,5.1),.05,.03,'c4ccd6',k=6);B.ball((2.75,.55,5.1),(.10,.10,.10),'e8463c',sub=2);B.cone((.52,-1.0,1.0),(.52,-1.12,1.0),.17,.17,'5a3a22',k=14);[B.box((sx*1.4,0,.05),(.4,1.5,.16),'4a2a1a') for sx in(-1,1)]
o=obj(B,"Радио корпус","Реквизит");o.parent=RDE;put("rad",o);B=MB();B.box((.98,-1.0,1.60),(1.28,.03,.54),'ffcf6a',m=1);[B.box((.45+i*.13,-1.025,1.74),(.03,.02,.10+.06*(i%3==0)),'7a3a1a') for i in range(9)];B.box((1.05,-1.03,1.60),(.05,.02,.50),'e23b32');RON=obj(B,"Шкала горит","Реквизит");RON.parent=RDE;put("ron",RON);EQ=[]
for i in range(9):B=MB();B.box((0,0,.5),(.075,.02,1.),'ff7a2a',m=1);o=obj(B,f"Полоска{i}","Реквизит");o.parent=RDE;o.location=(.45+i*.13,-1.03,1.36);EQ.append(o)
put("ron",EQ);B=MB();B.cone((0,0,0),(0,-.24,0),.30,.27,'c97a2c',k=22);B.box((0,-.25,.13),(.06,.04,.24),'fff8ea');KNO=obj(B,"Ручка","Реквизит");KNO.parent=RDE;KNO.location=(1.28,-.98,1.0);put("rad",KNO)
B=MB();B.box((-.05,-.985,.30),(2.75,.05,.50),'d9a53a',b=.04);o=obj(B,"Табличка","Реквизит");o.parent=RDE;t_=text("БУДИЛЬНИК",(-.05,-1.02,.155),.33,'3a1a10',"Реквизит",ex=.01);t_.parent=RDE;put("rad",o,t_);B=MB();B.box((0,0,0),(2.95,.05,.62),'a5937c',b=.02);[B.ball((q.uniform(-1.4,1.4),-.03,q.uniform(-.26,.26)),(.10,.03,.08),'93826c',sub=1) for _ in range(26)];DST=obj(B,"Пыль","Реквизит");DST.parent=RDE;DST.location=(-.05,-1.05,.30);put("dustp",DST);RLT=light("POINT","Свет шкалы",(CR[0]+1.0,CR[1]-2.4,CR[2]+1.9),160,(1,.72,.36),size=.5);put("ron",RLT);NTS=[]
for k in range(5):
    B=MB();c=['ffd23c','ff7a5a','7fd0ff','8ae07a','ff9ae0'][k];B.ball((0,0,0),(.26,.10,.19),c,sub=2,m=1,r=(0,-.4,0));B.box((.22,0,.48),(.06,.08,.98),c,m=1);B.box((.40,0,.88),(.40,.08,.13),c,r=(0,.45,0),m=1)
    if k%2:B.ball((.78,0,-.10),(.26,.10,.19),c,sub=2,m=1,r=(0,-.4,0));B.box((1.0,0,.36),(.06,.08,.94),c,m=1);B.box((.62,0,.90),(.82,.08,.13),c,r=(0,.12,0),m=1)
    NTS.append(obj(B,f"Нота{k}","Реквизит"))
put("notes",NTS);B=MB();B.ball((0,0,0),(.6,.6,.6),'8d95a3',sub=2);sm_=mesh(B,"Дымок");SMK=[inst(sm_,(0,0,0),0,.0001,"Реквизит","Дымок") for _ in range(7)];put("smoke",SMK)
# ================================================================ вторая макушка: крыши над водой
qq=random.Random(21);HP_=[10.5,12,9.5,11.5,10,12.5]
for i in range(19):
    a=2*pi*i/19*2.4;R_=8+42*(i/18)**.8;k=i%6;x,y=R_*cos(a),R_*sin(a)*.9;o=inst(hv[k],(FAR[0]+x,FAR[1]+y,FAR[2]-7.6),qq.uniform(-.35,.35),1.,n="Дом под водой");put("far",o)
    if i%2==0:zr=FAR[2]-7.6+HP_[k]+4.35;put("far",folk(P_up[qq.randrange(8)],FAR[0]+x,FAR[1]+y-1.4,zr,(FAR[0],-400),True));put("far",folk((P_up+P_dn)[qq.randrange(24)],FAR[0]+x+.2,FAR[1]+y+1.5,zr,(FAR[0],-400),False))
B=MB();x,y=FAR[0]-6,FAR[1]+20
for i in range(6):B.cone((x,y,FAR[2]-6+i*5),(x,y,FAR[2]-1+i*5),4.2-.35*i,3.9-.35*i,['f6f4ee','8a4a6a'][i%2],k=20)
B.cone((x,y,FAR[2]+24),(x,y,FAR[2]+25),3.4,3.4,'2a2f45',k=20);B.cone((x,y,FAR[2]+25),(x,y,FAR[2]+28.4),1.7,1.7,'5a6478',k=16);B.cone((x,y,FAR[2]+28.4),(x,y,FAR[2]+32),2.6,.1,'8a4a6a',k=16)
for i in range(9):a=qq.uniform(0,6.28);R_=qq.uniform(30,54);B.ball((FAR[0]+R_*cos(a),FAR[1]+R_*sin(a),FAR[2]+.4),(2.6,2.4,2.2),qq.choice(['3f8f3a','57a846','2f7a3e']),sub=2,sm=False)
for i in range(16):a=2*pi*i/16;ann_=(FAR[0]+57*cos(a),FAR[1]+55*sin(a));B.box((ann_[0],ann_[1],FAR[2]+.1),(qq.uniform(3,7),1.,.12),'ffffff',r=(0,0,a+pi/2))
put("far",obj(B,"Маяк вдали"))
if "hero" in ACT:
    B=MB();y0=-.72;[B.cone((-.29,y0-a,5.50),(-.29,y0-b,5.50),ra,rb,c,k=16) for a,b,ra,rb,c in((0,.16,.24,.24,'2a2f45'),(.14,1.5,.20,.22,'c9973a'),(1.45,1.62,.27,.27,'8a5a1a'),(1.6,3.0,.25,.28,'e0b050'),(2.95,3.2,.34,.34,'8a5a1a'))];o=obj(B,"Подзорная труба","Реквизит");bonechild(o,ACT["hero"][0],"head");put("scope",o)
B=MB();ann(B,.345,3.2,0,'07070c',64);ann(B,.325,.348,.001,'c9973a',64);MSK=obj(B,"Круг трубы","Реквизит");mb=bpy.data.materials.new("Чёрное");mb.use_nodes=True;nt=mb.node_tree;nt.nodes.clear();e1=nt.nodes.new("ShaderNodeEmission");e1.inputs[0].default_value=(0,0,0,1);o1=nt.nodes.new("ShaderNodeOutputMaterial");nt.links.new(e1.outputs[0],o1.inputs[0]);MSK.data.materials.append(mb);[setattr(p_,"material_index",len(MSK.data.materials)-1) for p_ in MSK.data.polygons if p_.center.length>.36];MSK.parent=G.cam;MSK.location=(0,0,-2.);MSK.visible_shadow=False;put("round",MSK)
# ================================================================ под водой
ux,uy,uz=UN;B=MB();US=46.;ann(B,0,260,US+.10,'62b8e4',48,m=1);o=obj(B,"Поверхность снизу");o.visible_shadow=False;put("uw",o);B=MB();ann(B,0,420,US+.34,'2a7bda',48);o=obj(B,"Поверхность сверху");o.location=(ux,uy,0);o.visible_shadow=False;put("uw",o);B=MB()
for i in range(70):a=qq.uniform(0,6.28);R_=qq.uniform(16,150);L=qq.uniform(2,7);B.add([(ux+R_*cos(a)+L*cx,uy+R_*sin(a)+L*.09*cy,US+.46+R_*.002) for cx,cy in((-1,0),(-.6,-.75),(0,-1),(.6,-.75),(1,0),(.6,.75),(0,1),(-.6,.75))],[tuple(range(8))],qq.choice(['dff2ff','a9d8f8','62a8ee']))
o=obj(B,"Блики сверху");o.visible_shadow=False;put("uw",o);B=MB()
for i in range(90):a=qq.uniform(0,6.28);R_=qq.uniform(3,170);L=qq.uniform(2,8);B.add([(ux+R_*cos(a)+L*cx,uy+R_*sin(a)+L*.28*cy,US-.05) for cx,cy in((-1,0),(-.6,-.75),(0,-1),(.6,-.75),(1,0),(.6,.75),(0,1),(-.6,.75))],[tuple(range(8))],qq.choice(['ffffff','d8f6ff']),m=1)
o=GR["uw"][0];o.location=(ux,uy,0);o=obj(B,"Блики снизу");o.visible_shadow=False;put("uw",o);B=MB();B.box((ux,uy+40,uz-1.2),(700,500,2),'6a8f9a')
for i in range(26):a=qq.uniform(-1.5,1.5);R_=qq.uniform(24,120);sx_,sy_=ux+R_*sin(a),uy+R_*cos(a);h=qq.uniform(6,20);[B.cone((sx_+qq.uniform(-2,2),sy_,uz),(sx_+qq.uniform(-4,4),sy_,uz+h*qq.uniform(.6,1)),.7,.05,qq.choice(['2f8f6a','3fa57a','1f6f5a']),k=6) for _ in range(4)]
for i in range(12):a=qq.uniform(-1.5,1.5);R_=qq.uniform(20,90);B.ball((ux+R_*sin(a),uy+R_*cos(a),uz),(qq.uniform(3,9),qq.uniform(3,8),qq.uniform(2,6)),'4f7484',sub=2,sm=False)
put("uw",obj(B,"Дно"));[put("uw",beamcone(f"Луч{i}",(ux+x,uy+y,US-.2),(ux+x+9,uy+y-4,uz+4),2.2,9.,'8fd8ff',.10,1.2)) for i,(x,y) in enumerate(((-26,16),(-6,30),(18,12),(34,34)))];BUB=[];B=MB();B.ball((0,0,0),(1,1,1),'d8f8ff',sub=2,m=1);bb=mesh(B,"Пузырь");BUB=[inst(bb,(0,0,0),0,.0001,"Реквизит","Пузырь") for _ in range(16)];put("bub",BUB);FSH=[]
for i in range(9):
    B=MB();c=['ffb02e','ff7a5a','ffe14a'][i%3];B.ball((0,0,0),(1.0,.34,.55),c,sub=2);B.add([(-.85,0,0),(-1.7,0,.6),(-1.7,0,-.6)],[(0,1,2)],c);B.ball((.62,-.30,.12),(.12,.06,.12),'15131c',sub=1);FSH.append(obj(B,f"Рыба{i}"))
put("uw",FSH);lamp("uw","POINT","Свет лица",(ux-6,uy-30,uz+40),5200,(.75,.95,1),size=4.);lamp("uw","POINT","Свет лица 2",(ux+10,uy-26,uz+30),2600,(.65,.9,1),size=4.);noshadow("Пузырь","Дымок","Нота","Луч","Блики","Круг","Капля","Всплеск","Пена")
# ================================================================ планы
ALL=[k for k in GR]
def bpos(x,who,b):
    a=x.pres[who];L=np.array(a["loc"],float);rz=np.radians(np.array(a["rz"],float));P=np.array([p[b][0] for p in a["poses"]],float)*(a["sc"] if np.isscalar(a["sc"]) else 1);return np.stack([L[:,0]+P[:,0]*np.cos(rz)-P[:,1]*np.sin(rz),L[:,1]+P[:,0]*np.sin(rz)+P[:,1]*np.cos(rz),L[:,2]+P[:,2]],1)
def hook(q,x):
    f0,n,fr,u,t=x.f0,x.n,x.fr,x.u,x.t;st=q["set"];D=q["dur"];nm=q["name"];g=lambda k,d=None:q.get(k) if q.get(k) is not None else d;T=q["t"]+t;ar=lambda v:np.array(v,float) if isinstance(v,(list,tuple)) else np.full(n,float(v))
    on=set();sea=st in("sea","town","face")
    if sea:on|={"seaw"}
    if st=="sea":on|={"foam","rpl"}|({"cls"} if g("clouds",1) else set())
    if st=="town":
        on|={"town","clt"}
        if g("counter") or g("bot"):on-={"town"}
        if g("rows",1)!=0 and not(g("klass") or g("counter") or g("bot")):on|={"rows"}
        if not(g("counter") or g("bot") or g("shops") or g("klass") or g("far")):on|={"lamps"}
        if g("crowd")=="cr":on|={"cr"}
    if st=="face":on|={"face","clf"}
    if st=="ear":on|={"ear","rad"}|({"dustp"} if not g("plate") else set())
    if st=="uw":on|={"uw","bub"}
    for k in("shops","counter","h7","letter","soup","klass","rug","tbl","bot","rope","notes","smoke","sched","scope","far","round","gulls","splash","falls"):
        if g(k) is not None:on|={k}
    if g("buns") or g("shops"):on|={"buns"}
    if g("bowls"):on|={"bwl"}
    if g("spill") is not None:on|={"bwt","ball"}
    if g("bubbles"):on|={"bub"}
    for k in ALL:vis(GR[k],f0,k in on)
    # океан
    if sea:
        c=dict(sea=(0,0,WL),town=(X,0,HIGH),face=(FC[0],0,HIGH))[st];z=ar(g("seaz",c[2]));key3(SEAE,"location",fr,np.stack([np.full(n,FAR[0] if g("far") else c[0]),np.full(n,FAR[1] if g("far") else c[1]),z],1))
        for i,o in enumerate(DSH):key(o,"location",0,fr,1.6*np.sin(T*.8+i*2.1));key(o,"location",1,fr,1.0*np.cos(T*.6+i*1.7))
    if st=="sea":
        a=x.pres["mor"]
        for o,b in zip(FO,("ftR","ftL")):
            P=bpos(x,"mor",b);h=P[:,2];k=np.clip(1.25-np.maximum(0,h-1.5)/11,.0001,1.25)*(7.4+.5*np.sin(T*7));lo=np.array(a["loc"],float)[:,2]
            if g("bubbles") or g("falls") is not None:k=np.where(lo<-3,.0001,k)
            key3(o,"location",fr,np.stack([P[:,0],P[:,1]-1.5,np.full(n,WL+.22)],1));[key(o,"scale",i,fr,k) for i in(0,1)];key(o,"rotation_euler",2,fr,T*.5)
        for i,o in enumerate(RPL):
            p=(T*.55+i/3)%1;s=13+26*p;w=1+.9*np.clip(-np.array(a["loc"],float)[:,2]/22,0,1);key3(o,"location",fr,np.stack([0*t,0*t,np.full(n,WL+.18+.02*i)],1));[key(o,"scale",j,fr,s*w) for j in(0,1)];key(o,"scale",2,[f0],[1.])
    if g("gulls"):
        for i,o in enumerate(GUL):a=T*(.55+.08*i)+i*1.7;R_=25+5*i;key3(o,"location",fr,np.stack([R_*np.cos(a),R_*np.sin(a)*.8,56+6*i+2.5*np.sin(T*1.3+i)-(6 if i==2 else 0)],1));key(o,"rotation_euler",2,fr,a+pi);key(o,"rotation_euler",1,[f0],[.22]);[key(o,"scale",j,[f0],[1.5]) for j in(0,1)];key(o,"scale",2,fr,1.5*(.35+1.0*np.sin(T*11+i*2)))
    if g("splash") is not None:
        t0=q["splash"];w=np.maximum(0,t-t0);k=np.where(t<t0,.0001,np.sin(np.clip(w/.75,0,1)*pi)**.7);key3(SPL,"location",[f0],np.array([[0,0,WL-1.]]));[key(SPL,"scale",i,fr,np.maximum(.0001,1.4+1.3*np.clip(w/.75,0,1))*(k>.001)+.0001) for i in(0,1)];key(SPL,"scale",2,fr,np.maximum(.0001,2.0*k))
        for o in DRP:a,v,up,s0=o["a"],o["v"],o["up"],o["s"];z=WL+up*w-46*w*w;key3(o,"location",fr,np.stack([(9+v*w)*np.cos(a),(9+v*w)*np.sin(a),z],1));s_=np.where((t<t0)|(z<WL-1),.0001,s0);[key(o,"scale",j,fr,s_) for j in range(3)]
    if g("falls") is not None:
        for i,o in enumerate(WF):w=np.clip((t-q["falls"]-.05*(i%4))/(D-q["falls"]),0,1);k=np.maximum(.0001,(1-w)**1.4*np.where(t<q["falls"],0,1));[key(o,"scale",j,fr,np.maximum(.0001,np.minimum(1,1.2*k))) for j in(0,1)]
    if g("bubbles"):
        for i,o in enumerate(BUB):p=(T*.9+i/16)%1;a=i*2.4;key3(o,"location",fr,np.stack([(5+i%5*1.5)*np.cos(a)+0*t,-6+(4+i%4)*np.sin(a)+0*t,WL-1+3.2*p],1));s_=np.maximum(.0001,(.5+.12*(i%4))*np.sin(p*pi));[key(o,"scale",j,fr,s_) for j in range(3)]
    # город едет
    if st=="town":
        s_=ar(g("slide",0.));hp=q.get("hop") or 0;z=hp*np.abs(np.sin(t*6.6+.7));key(HS,"location",0,fr,s_);key(HS,"location",2,fr,.55*z);key(HB,"location",0,fr,np.interp(t-.16,t,s_)*1.55);key(HB,"location",2,fr,.8*np.interp(t-.1,t,z));key(PS,"location",0,fr,np.interp(t-.06,t,s_)*1.15);key(PS,"location",2,fr,1.25*np.interp(t-.05,t,z))
    if g("shops"):
        t0=q["shops"][0]
        if t0>=0:
            w=np.maximum(0,t-t0);ax=np.where(t<t0,30-24.6*np.clip(t/t0,0,1)**1.7,5.4)+.7*np.exp(-6*w)*np.sin(w*30)*(t>=t0);bx=-6.0-1.5*(1-np.exp(-9*w));tb=.07*np.exp(-4*w)*np.sin(w*26)*(t>=t0);ta=np.where(t<t0,-.05*np.clip(t/t0,0,1),.06*np.exp(-4*w)*np.cos(w*24))
            key3(APE,"location",fr,np.stack([X+ax,12+0*t,0*t],1));key3(BKE,"location",fr,np.stack([X+bx,12+0*t,0*t],1));key(APE,"rotation_euler",1,fr,ta);key(BKE,"rotation_euler",1,fr,-tb)
            for i,o in enumerate(BUN):a=i*1.9;w2=np.maximum(0,t-t0-.02*(i%4));P=np.stack([X-4+(-3+i*.75)+w2*(7*np.sin(a)-2),7.4-w2*(7+4*np.cos(a)),np.maximum(.55,3.4+w2*(11+3*(i%3))-24*w2**2)],1);key3(o,"location",fr,P);key(o,"rotation_euler",0,fr,w2*7);key(o,"rotation_euler",2,[f0],[a]);s_=np.where(t<t0,.0001,1.25);[key(o,"scale",j,fr,s_) for j in range(3)]
        else:
            key3(APE,"location",[f0],np.array([[X+5.4,12,0]]));key3(BKE,"location",[f0],np.array([[X-7.5,12,0]]));key(APE,"rotation_euler",1,[f0],[.02]);key(BKE,"rotation_euler",1,[f0],[-.02]);z=ar(g("seaz",0))
            for i,o in enumerate(BUN):a=i*2.4;key3(o,"location",fr,np.stack([X-12+i*1.9+1.2*np.sin(T+i),1.5-3.4*(i%3)+.6*np.cos(T*1.2+i),z+.25+.18*np.sin(T*3+i)],1));key(o,"rotation_euler",0,fr,.25*np.sin(T*2.6+i));key(o,"rotation_euler",2,[f0],[a]);[key(o,"scale",j,[f0],[1.25]) for j in range(3)]
    if g("h7") is not None:key3(H7,"location",fr,np.stack([X+ar(q["h7"]),7+0*t,0*t],1))
    if g("bowls"):
        for o,w_ in zip(BWL,q["bowls"]):P=.5*(bpos(x,w_,"hdR")+bpos(x,w_,"hdL"));key3(o,"location",fr,P+np.array([0,-.42,-.30]));key(o,"rotation_euler",0,fr,np.interp(t,[0,.9],[-.45,-1.05]));[key(o,"scale",j,[f0],[1.12]) for j in range(3)]
    if g("spill") is not None:
        for i,o in enumerate(BWT):t0=q["spill"]+.13*(2-i);w=np.maximum(0,t-t0);dx=2.2*w+9.5*w*w;x0=-4+i*4.;fall=np.maximum(0,w-np.sqrt(max(.01,(7.4-x0)/9.5))+.10);key3(o,"location",fr,np.stack([X+x0+dx,TY+0*t,np.maximum(.1,2.7-20*fall**2)],1));key(o,"rotation_euler",1,fr,np.minimum(2.4,5*fall))
        w=np.maximum(0,t-.12);dx=3.2*w+5.5*w*w;key3(BAL_,"location",fr,np.stack([X-11+dx,-13.5+0*t,1.5+0*t],1));key(BAL_,"rotation_euler",1,fr,dx/1.5)
    # лицо
    if st=="face":
        lid=g("lid",.12);kidanim(K,f0,fr,t,D,dict(loc=FC,sway=0.,sc=FS,lid=lid,blink=0,lx=g("lx",0.),lz=g("lz",-.2),br=g("br",0.),m=g("mouth","flat")),True)
        key3(SCD,"location",[f0],np.array([[FC[0]-3.4,-38.4,1.3]]));key(SCD,"rotation_euler",2,[f0],[-.12])
    else:kidanim(K,f0,fr,t,D,None,False)
    # радио
    if st=="ear":
        off=q.get("rad") if q.get("rad") is not None else 1;t1=99. if off==1 else float(off);vis(GR["ron"],f0,t1>0)
        if 0<t1<D:vis(GR["ron"],f0+int(round(t1*30)),False)
        for i,o in enumerate(EQ):key(o,"scale",2,fr,.10+.36*np.abs(np.sin(T*(7+1.3*i)+i*1.9))*(.55+.45*np.sin(T*13.6+i)))
        w=np.clip((t-t1+.16)/.16,0,1) if t1<90 and t1>0 else np.ones(n)*(t1<=0);kr=-.9+2.4*w
        if g("smoke") is not None:kr=kr+1.1*np.sin(t*30)*(t<.62)
        key(KNO,"rotation_euler",1,fr,kr);hit=g("radhit");j=np.zeros(n)
        if hit is not None:
            for k in range(3):w=np.maximum(0,t-hit-.21-.42*k);j+=(t>=hit+.21+.42*k)*np.exp(-9*w)*np.sin(w*50)
        key(RDE,"rotation_euler",1,fr,.10*j+(.012*np.sin(T*13) if t1>90 else 0*t));key(RDE,"location",2,fr,CR[2]+.10*np.abs(j))
        if g("dust") is not None:w=sm((t-q["dust"]+.34)/.36);key(DST,"scale",0,fr,np.maximum(.0001,1-w));key(DST,"location",0,fr,-.05+1.4*w)
        else:key(DST,"scale",0,[f0],[1.]);key(DST,"location",0,[f0],[-.05])
        if g("notes"):
            for i,o in enumerate(NTS):p=(T*.42+i/5)%1;key3(o,"location",fr,np.stack([CR[0]-1.6+i*.75+.4*np.sin(T*2+i),CR[1]-1.6-.5*p,CR[2]+1.9+3.0*p],1));s_=np.maximum(.0001,.85*np.sin(p*pi)**.6);[key(o,"scale",j,fr,s_) for j in range(3)];key(o,"rotation_euler",1,fr,.3*np.sin(T*3+i))
        if g("smoke") is not None:
            for i,o in enumerate(SMK):w=np.maximum(0,t-q["smoke"]-.09*i);key3(o,"location",fr,np.stack([CR[0]+.5+.35*np.sin(i*2+w*2),CR[1]-.6-.2*w,CR[2]+2.2+2.4*w],1));s_=np.where(w>0,np.sin(np.clip(w/.95,0,1)*pi)*(.7+.1*i),0)+.0001;[key(o,"scale",j,fr,s_) for j in range(3)]
    # под водой
    if st=="uw":
        H=bpos(x,"mor2","head")
        for i,o in enumerate(BUB):p=(T*.30+i/16)%1;key3(o,"location",fr,np.stack([H[:,0]+1.8+1.6*np.sin(p*9+i)+.5*(i%3),H[:,1]-9.+.6*np.cos(p*7+i),H[:,2]+1+(US-1.5-H[:,2])*p],1));s_=np.maximum(.0001,(.35+.18*(i%4))*(p>.01)*(1+1.2*p));[key(o,"scale",j,fr,s_) for j in range(3)]
        for i,o in enumerate(FSH):d_=1 if i%2 else -1;p=((T*.05+i*.13)%1)*2-1;key3(o,"location",fr,np.stack([ux+d_*46*p,uy-12+i*5+0*t,uz+11+i*3.0+1.0*np.sin(T+i)],1));key(o,"rotation_euler",2,[f0],[0 if d_>0 else pi]);[key(o,"scale",j,[f0],[1.7]) for j in range(3)]
play(hook)
save("Town-E11",12,.5)
