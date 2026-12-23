"""Персонажи серий 19+: старик с кнопкой, Вова из 1987-го, учительница, горожане j1…j12, снеговик, пар-облако, лавёнок, лифт, новенький.
Люди добавляются в SPEC (достаточно упомянуть имя в плане), монстры — паспорта для K_(...)."""
import math,random,bpy
from mathutils import Vector
import models as M,beasts as X_,cast
from models import MB,SPEC,hair_tufts
from cast import specs_
cos,sin,pi=math.cos,math.sin,math.pi
def beard_(B,q,cols,n=26,L=(.9,1.5),w=.16,seed=3,lagk=.5,wide=.62,chest=False):
    r=random.Random(seed);y=-q["hd"]/2;cz=q["c"].z
    for i in range(n):
        x=-wide+2*wide*i/(n-1);l=r.uniform(*L)*(1-.45*(abs(x)/wide)**2);e=(x*.72+r.uniform(-.06,.06),y-.30-.08*r.random(),cz-.42-l);B.cone((x,y-.02,cz-.34-.06*r.random()),e,w,.03,r.choice(cols),{"head":1-lagk,"head.lag":lagk} if not chest else {"head":.45,"head.lag":.25,"chest":.30},k=6)
    for sx in(-1,1):B.cone((sx*.03,y-.12,cz-.20),(sx*.46,y-.10,cz-.31),.12,.03,cols[0],"head",k=7);B.box((sx*(q["hw"]/2+.02),-.20,cz-.28),(.14,.55,.62),cols[1],"head",b=.06)
def ex_ded(B,q):
    """сто лет держит кнопку: ушанка, борода с паутиной, тулуп, валенки, мох на плечах"""
    t=q["top"];hw,hd=q["hw"],q["hd"];w=['f2f0ea','dcdad6','c8c6c4'];cz=q["c"].z;z=q["hz"];r=random.Random(5)
    B.box((0,.02,t-.04),(hw+.30,hd+.28,.44),'6a4a30',"head",b=.12);B.ball((0,.04,t+.14),(.80,.76,.48),'7a5638',"head",3);B.box((0,-hd/2-.12,t+.04),(hw+.24,.24,.52),'8a6444',"head",b=.10)
    for sx in(-1,1):B.box((sx*(hw/2+.14),.02,cz+.02),(.20,.74,.92),'8a6444',"head",b=.09)
    beard_(B,q,w,30,(1.5,2.2),.17,4,.4,.66,True);[B.box((x*.26,-hd/2-.07,cz+.36),(.50,.14,.15),w[0],"head",(0,x*.18,0),b=.05) for x in(-1,1)];B.ball((0,-hd/2-.12,cz-.05),(.16,.15,.14),'e0806a',"head",2)
    y=-q["td"]/2;B.box((0,y-.03,z-1.1),(.20,.08,2.1),'e8dcc4',{"chest":.6,"hips":.4},b=.04);B.box((0,0,z-.04),(1.62,1.22,.34),'e8dcc4',"chest",b=.12);B.box((0,0,q["z"]+.66),(2.12,1.14,.24),'5a3a22',{"chest":.35,"hips":.65},b=.03)
    for sx in(-1,1):
        for i in range(9):B.ball((sx*(1.0+r.uniform(-.35,.55)),r.uniform(-.35,.4),z+.02+r.uniform(-.04,.12)),(r.uniform(.14,.26),)*3,r.choice(['5f9a44','74b454','4f8438']),"chest" if i%2 else "ua"+("R" if sx<0 else "L"),1,sm=False)      # мох
def ex_vova(B,q):
    """прячется с 1987-го: пионерский галстук, полосатая футболка, лохмы, борода до пояса"""
    hw,hd,t=q["hw"],q["hd"],q["top"];cz=q["c"].z;z=q["hz"];y=-q["td"]/2;r=random.Random(8);C=['8a6a48','a07c56','6f5338']
    hair_tufts(B,q,'7a5a3a',14);[B.cone((r.uniform(-.6,.6),r.uniform(-.1,.6),t+.02),(r.uniform(-1.0,1.0),r.uniform(.0,.9),t+r.uniform(-.2,.5)),.20,.02,r.choice(C),{"head":.5,"head.lag":.5},k=5) for _ in range(20)]
    for sx in(-1,1):[B.cone((sx*(hw/2+.02),-.3+.2*i,cz+.2),(sx*(hw/2+.20),-.25+.22*i,cz-.95),.16,.03,r.choice(C),{"head":.6,"head.lag":.4},k=5) for i in range(5)]
    beard_(B,q,C,30,(2.0,2.75),.17,9,.35,.62,True);B.ball((0,-hd/2-.07,cz-.04),(.13,.12,.12),'e89a7a',"head",2)
    for i in range(5):B.limb(0,0,z-.20-i*.36,z-.36-i*.36,q["tw"]+.03,q["td"]+.03,lambda _:'f6f2e6',lambda p:(lambda u:{"chest":u,"hips":1-u})(M.smooth(q["z"]+.0,q["z"]+1.2,p[2])),ch=.12,step=.2)
    for sx in(-1,1):B.cone((sx*.10,y-.10,z-.10),(sx*.50,y-.12,z-.75),.17,.05,'e8202a',"chest",k=6)
    B.box((0,y-.13,z-.10),(.30,.14,.24),'c8101a',"chest",b=.05);B.box((0,.42,z+.03),(1.35,.24,.24),'e8202a',"chest",b=.06);k=q["R"]["shR"][2]
    for x,s in((-.5,1),(.46,-1)):B.box((x,-.50,k+.06),(.42,.05,.30),'e8c8a8',{"thR" if x<0 else "thL":.5,"shR" if x<0 else "shL":.5},(0,s*.5,0),b=.02);B.box((x,-.53,k+.06),(.14,.04,.14),'d8a888',{"thR" if x<0 else "thL":.5,"shR" if x<0 else "shL":.5})      # пластырь
def ex_uchi(B,q):
    """учительница: пучок с карандашом, очки, блузка с бантом, юбка"""
    t=q["top"];hw,hd=q["hw"],q["hd"];cz=q["c"].z;c='5a3424';z=q["hz"];y=-q["td"]/2
    B.box((0,.06,t-.05),(hw+.14,hd+.08,.36),c,"head",b=.12);B.box((0,hd/2+.02,cz+.04),(hw+.12,.24,.95),c,"head",b=.09);[B.box((x*(hw/2+.04),.14,cz+.12),(.14,hd*.7,.62),c,"head",b=.06) for x in(-1,1)];B.ball((0,.20,t+.40),(.48,.46,.44),'6a4030',{"head":.6,"head.lag":.4},3);B.cone((-.75,.10,t+.62),(.72,.32,t+.24),.05,.05,'ffcf2e',{"head":.6,"head.lag":.4},k=6)
    for i in range(6):x=-hw/2+.14+i*(hw-.28)/5;B.cone((x,-hd/2+.06,t+.0),(x-.14,-hd/2-.08,t-.22),.15,.03,c,"head",k=6)
    specs_(B,q,'c8303a',.32);[B.ball((x*(hw/2+.10),-.1,cz-.34),(.08,.08,.10),'ffcf45',"head",2) for x in(-1,1)]
    for sx in(-1,1):B.ball((sx*.24,y-.10,z-.16),(.26,.10,.17),'e8463c',"chest",2,r=(0,sx*.3,0));B.cone((sx*.06,y-.10,z-.2),(sx*.18,y-.12,z-.75),.08,.10,'e8463c',"chest",k=6)
    [B.ball((0,y-.05,z-.55-.36*i),(.06,.04,.06),'ffcf45',{"chest":1-.3*i,"hips":.3*i},1) for i in range(3)]
    w=lambda p:(lambda u:{"hips":1-.5*u,"thR":.25*u,"thL":.25*u})(M.smooth(q["z"],1.0,p[2]));B.cone((0,0,q["z"]+.42),(0,0,1.15),1.06,1.36,'2f6a5a',w,k=20);B.box((0,0,q["z"]+.44),(2.06,1.10,.20),'24544a',"hips",b=.03)
SPEC.update(
 ded=dict(skin='e0a88a',top='a07a52',pants='6a5a4a',shoe='8a8a90',sole='6a6a70',sock='8a8a90',glove='c86a3a',cuff=.30,sleeve='94704a',tw=2.2,td=1.16,aw=.76,brow='f2f0ea',extra=ex_ded),
 vova=dict(skin='e2a67c',top='3f7fd0',pants='e2a67c',leg2='e2a67c',sock='f4f0e4',short=.0,shoe='b8403a',sole='f4efe4',brow='6f5338',extra=ex_vova),
 uchi=dict(skin='eab690',top='fbf8f0',pants='e8b898',shoe='c8303a',sole='8a1a24',brow='5a3424',face=dict(lip='c8303a',blush='ff9a9a'),extra=ex_uchi))
SPEC["vova"].update(pants='2f4fa0',short=1.86,leg2='e2a67c',belt='2f4fa0')
def ex_heron(B,q):
    """герой без кепки: вихры, красные уши"""
    t=q["top"];hw,hd=q["hw"],q["hd"];c='5a3020';r=random.Random(3);B.box((0,.05,t-.03),(hw+.12,hd+.08,.34),c,"head",b=.12);B.box((0,hd/2,q["c"].z+.10),(hw+.1,.2,q["hh"]*.76),c,"head",b=.08)
    for x in(-1,1):B.box((x*(hw/2+.02),.16,t-.36),(.12,hd*.62,.46),c,"head",b=.05);B.ball((x*(hw/2+.10),.0,q["c"].z-.02),(.14,.20,.26),'f0644a',"head",3);B.ball((x*(hw/2+.16),-.05,q["c"].z-.02),(.09,.12,.16),'c83a30',"head",2)
    for i in range(30):
        x,y=r.uniform(-.60,.60),r.uniform(-.62,.55);a=r.uniform(-.5,.5);B.cone((x,y,t+.02),(x*1.25+a*.5,y*1.1-.12,t+.42+r.uniform(0,.34)-.18*abs(x)),.21,.015,r.choice([c,'6b3a26','4a2618']),{"head":.45,"head.lag":.55},k=5)
    for i in range(8):
        x=-hw/2+.06+i*(hw-.12)/7;B.cone((x,-hd/2+.06,t-.06),(x+r.uniform(-.09,.09),-hd/2-.10,t-.32-r.uniform(0,.12)),.14,.02,c,"head",k=5)
    z=q["hz"];y=-q["td"]/2;B.box((0,.36,z+.02),(1.5,.62,.34),'f0a51e',"chest",b=.14);B.box((0,y-.02,z-1.45),(1.1,.10,.52),'e8981a',{"chest":.6,"hips":.4},b=.05)
    for x in(-1,1):B.box((x*.22,y-.05,z-.42),(.06,.05,.62),'fff6e2',"chest");B.box((x*.22,y-.05,z-.76),(.09,.07,.09),'d8d2c4',"chest")
SPEC["heron"]=dict(SPEC["hero"],extra=ex_heron)
# ---------------------------------------------------------------- горожане с настоящим скелетом: j1…j12
_SK=['e8b08a','d99a70','b9764a','8a5636','eab690','c98a5c'];_TP=['e0483e','3d6fc0','f2c14b','4f9f5a','8f5ac0','f08a4a','30b0a8','ff7fb8','5f8fe0','c8d84a','e86aa0','7a8aa8'];_PT=['27375e','3a3a44','5a4636','6a2f3a','2f5a4a','44507a'];_HR=['2c1c14','17110f','7a4a2c','d8a850','d6d8de','b3472f','4a2a5a','1f3a5a']
def _city(i):
    r=random.Random(100+i);hr=_HR[(i*3+1)%8];st=i%6
    def f(B,q):
        t=q["top"];hw,hd=q["hw"],q["hd"];cz=q["c"].z;y=-q["td"]/2;z=q["hz"];hair_tufts(B,q,hr,i+30,st!=1);c=_TP[(i*5+3)%12]
        if st==0:B.box((0,.02,t-.02),(hw+.2,hd+.18,.26),c,"head",b=.09);B.ball((0,.02,t+.06),(.75,.71,.40),c,"head",3);B.box((0,-.78,t+.02),(1.05,.5,.09),c,"head",(.12,0,0),b=.04)
        if st==1:B.box((0,.02,t-.10),(hw+.18,hd+.16,.34),c,"head",b=.10);B.ball((0,.04,t+.10),(.74,.70,.46),c,"head",3);B.ball((0,.04,t+.60),(.22,.22,.22),'ffffff',"head",2)
        if st==2:[B.ball((x*(hw/2+.30),.14,t-.12),(.30,.28,.34),hr,{"head":.5,"head.lag":.5},2,sm=False) for x in(-1,1)]
        if st==3:specs_(B,q,'2a2f45',.32)
        if st==4:B.ball((0,.30,t+.34),(.46,.44,.42),hr,{"head":.6,"head.lag":.4},2);B.box((0,-hd/2-.01,t-.16),(hw+.10,.12,.16),c,"head",b=.04)
        if st==5:beard_(B,q,[hr,hr],20,(.35,.7),.13,i,.3,.60)
        if i%3==0:[B.limb(0,0,z-.35-k*.55,z-.58-k*.55,q["tw"]+.03,q["td"]+.03,lambda _:'fff6e6',lambda p:(lambda u:{"chest":u,"hips":1-u})(M.smooth(q["z"]+.0,q["z"]+1.2,p[2])),ch=.12,step=.2) for k in range(3)]
        elif i%3==1:B.ball((0,y-.02,z-.95),(.36,.06,.34),['ffffff','ffcf45','2a2f45'][i%3],"chest",2)
        else:B.box((0,y-.02,z-1.35),(1.05,.10,.50),_TP[(i*7+1)%12],{"chest":.6,"hips":.4},b=.05);B.box((0,.34,z+.02),(1.45,.58,.32),_TP[(i*7+1)%12],"chest",b=.13)
    return dict(skin=_SK[i%6],top=_TP[i%12],pants=_PT[(i*5)%6],shoe=['f7f3ea','26242c','e8463c'][i%3],sole=['d8412f','f4efe4','ffffff'][i%3],brow=hr if hr!='d6d8de' else 'b9bcc6',extra=f)
SPEC.update({f"j{i}":_city(i) for i in range(1,13)})
# ================================================================ снеговик и пар
def snow_(hat=True,scarf='e8363c',kid=False,twig='6a4526'):
    def f(B,q):
        cz,zt,z,r=q["cz"],q["zt"],q["z"],q["r"];H="head";rx,ry=q["rx"],q["ry"]
        B.cone((0,-.86,cz-.10),(.06,-1.95,cz-.20),.20,.03,'ff8a2a',H,k=10,sm=True);[B.cone((.012*i,-1.0-.24*i,cz-.115-.02*i),(.012*i,-1.03-.24*i,cz-.115-.02*i),.185-.035*i,.185-.035*i,'e8701a',H,k=10) for i in range(4)]
        for i in range(3):zz=z+.50+i*.62;B.ball((0,-ry(zz)*1.0,zz),(.13,.09,.13),'22242e',q["cw"]((0,0,zz)),2)
        if scarf:
            for k in range(24):a,b=2*pi*k/24,2*pi*(k+1)/24;B.cone((.84*cos(a),.76*sin(a),zt+.16),(.84*cos(b),.76*sin(b),zt+.16),.24,.24,scarf if (k//2)%2 else 'fff4e0',{"chest":.5,"head":.5},k=8,sm=True)
            for j in range(5):B.box((.52+.03*j,-.98-.02*j,zt-.12-.27*j),(.42,.16,.28),scarf if j%2==0 else 'fff4e0',{"chest":.7,"chest.lag":.3},(0,-.10,0),b=.04)
        if hat:
            t=cz+.66;c='4a6ab8';B.cone((0,.0,t),(.16,.04,t+.95),.80,.56,c,{H:.8,"head.lag":.2},k=20);B.cone((.16,.04,t+.95),(.165,.04,t+1.0),.60,.60,'3a559a',{H:.8,"head.lag":.2},k=20);B.cone((0,.0,t-.02),(0,.0,t+.08),.90,.88,'3a559a',H,k=20)
        for sx in(-1,1):                                  # веточки на руках
            R=q["R"];n="R" if sx<0 else "L";e=R["fa"+n];x=sx*(q["D"]["shx"]+q["S"].get("arm_out",.12));B.cone((x,0,e[2]-.30),(x+sx*.42,-.12,e[2]+.08),.05,.02,twig,"fa"+n,k=5)
    return f
SNOW=dict(col=dict(dk='c4d6ee',md='f0f5ff',lt='ffffff',hi='ffffff',hand='7a5230',claw=None,head='f5f8ff',foot='e4edfb'),torso=[(0,.70),(.10,1.18),(.26,1.46),(.42,1.30),(.53,.98),(.60,1.02),(.74,1.16),(.90,.94),(1.,.50)],skin="smooth",asp=.96,sq=1.,head=(1.02,.98,.94),head_sq=1.,face_up=.98,eyes=[],arm=(.12,.10),arm_out=.18,glove=9.,hand_size=.20,fingers=3,leg=(.50,.46),foot=(1.05,1.25,.52),mouth=None,hface=(1.42,.06),face=dict(lip='3a3040',blush='ffb8c4'),brow='3a2a20',extra=snow_(),seed=5)
def puffs_(N=150,s=(.20,.46),seed=3,col=('ffffff','f2f7ff','e4eefc')):
    def f(B,q):
        r=random.Random(seed);z,top=q["z"],q["top"];rx,ry=q["rx"],q["ry"]
        for i in range(N):
            zz=r.uniform(z-.45,top-.2);a=r.uniform(0,2*pi);k=r.uniform(*s)
            if sin(a)<-.55 and zz>q["zt"]-.1:continue
            B.ball((rx(zz)*.94*cos(a),ry(zz)*.94*sin(a),zz),(k,k,k*.9),r.choice(col),q["cw"]((0,0,zz)),2)
        for i in range(34):
            a=r.uniform(-.35,pi+.35);u=r.uniform(-.55,.95);k=r.uniform(.22,.42);B.ball((.92*cos(a),.10+.80*sin(a),q["cz"]+.62*u),(k,k,k*.9),r.choice(col),{"head":.7,"head.lag":.3},2)
        for i in range(9):B.ball((r.uniform(-.7,.7),r.uniform(-.3,.4),q["cz"]+.86+r.uniform(-.05,.3)),(.36,.34,.32),r.choice(col),{"head":.6,"head.lag":.4},2)
    return f
STEAM=dict(SNOW,col=dict(dk='dfeafa',md='f6faff',lt='ffffff',hi='ffffff',hand='f6faff',claw=None,head='fbfdff',foot='eef5ff'),arm=(.34,.28),arm_out=.10,hand_size=.36,leg=(.52,.40),foot=(.9,1.0,.5),extra=puffs_(),seed=6)
def softmat(o,c=(1,1,1,1),e=.40,tint=(.82,.90,1,1)):
    """матовое облачное вещество вместо краски (пар, облако); лицо не трогать"""
    m=bpy.data.materials.new("Пар "+o.name);m.use_nodes=True;nt=m.node_tree;b=nt.nodes["Principled BSDF"];a=nt.nodes.new("ShaderNodeVertexColor");a.layer_name="Col";nt.links.new(a.outputs[0],b.inputs["Base Color"]);b.inputs["Roughness"].default_value=1.;b.inputs["Emission Color"].default_value=tint;b.inputs["Emission Strength"].default_value=e;o.data.materials.clear();o.data.materials.append(m);o.data.polygons.foreach_set("material_index",[0]*len(o.data.polygons));o.data.update();return m
def allglow(o,keep=()):
    """тело светится целиком (лавёнок)"""
    o.data.polygons.foreach_set("material_index",[1]*len(o.data.polygons));o.data.update()
# ================================================================ лавёнок
def ex_lav(B,q):
    cz,zt,z,r=q["cz"],q["zt"],q["z"],q["r"];top=q["top"]
    for i in range(9):a=2*pi*i/9;h=r.uniform(.45,.85);B.cone((.42*cos(a),.36*sin(a),top-.42),(.62*cos(a)+r.uniform(-.1,.1),.50*sin(a),top-.10+h),.26,.02,r.choice(['ffb02a','ffd23c','ff8a1a']),{"head":.45,"head.lag":.55},k=6)
    B.cone((0,0,top-.35),(.05,.05,top+.95),.38,.02,'ffd84a',{"head":.4,"head.lag":.6},k=7);[B.ball((sx*.72,-1.0,cz-.02),(.20,.10,.13),'ff5a2a',"head",2) for sx in(-1,1)]
    for i in range(16):
        zz=r.uniform(z-.2,zt+.9);a=r.uniform(.15,pi-.15);k=r.uniform(.10,.22);B.ball((q["rx"](zz)*.98*cos(a),q["ry"](zz)*.98*sin(a),zz),(k,k*.6,k),'8a2408',q["cw"],1,sm=False)
LAV=dict(col=dict(dk='c83c08',md='f06a10',lt='ff9a22',hi='ffc83a',belly='ff9a2a',hand='e85a0c',claw=None,head='f06a10',jaw='e05a0c',teeth='fff2c0'),torso=[(0,.74),(.15,1.14),(.38,1.26),(.62,1.14),(.82,.90),(.94,.60),(1.,.14)],onebody=True,asp=.90,sq=.98,skin="smooth",eyes=[(.44,.34,.40)],ey=-.98,eyec='fffdf0',iris='c82a0a',brow='8a2408',rim='b83808',arm=(.32,.27),hand_size=.38,fingers=3,leg=(.44,.36),foot=(.98,1.3,.42),my=-.16,mw=.86,mouth="square",nt=2,tspan=.22,tl=.7,low=0,extra=ex_lav,seed=51)
D_LAV=X_.D_HOM
# ================================================================ лифт: сорок лет держит верёвку
def ex_lift(B,q):
    """фуражка лифтёра, усы, пуговицы на шерсти, цифры этажей на пузе, канат-пояс"""
    cz,zt,z,r=q["cz"],q["zt"],q["z"],q["r"];C=q["C"];H="head";t=cz+.60
    B.ball((0,-.80,z+.85),(1.12,.72,1.18),'e8d6b4',q["cw"],4)
    B.cone((0,.0,t),(0,.0,t+.42),.98,1.02,'b8303a',H,k=26);B.cone((0,.0,t+.42),(0,.0,t+.60),1.30,1.22,'c83a44',H,k=26);B.box((0,-1.02,t+.02),(1.30,.62,.10),'1c1c28',H,(.18,0,0),b=.04);X_.star5(B,(0,-1.12,t+.30),.24,'ffcf45',H,.05)
    for sx in(-1,1):
        P=[(sx*.08,-1.10,cz-.14),(sx*.52,-1.16,cz-.30),(sx*.98,-1.02,cz-.20),(sx*1.24,-.88,cz+.10)];w=(.15,.20,.14,.03);[B.cone(P[i],P[i+1],w[i],w[i+1],'f4ead4',{H:.75,"head.lag":.25},k=9,sm=True) for i in range(3)]
        X_.ear_(B,sx,cz,[(sx*.96,.10,cz+.30),(sx*1.42,.10,cz+.30),(sx*1.66,.02,cz-.10),(sx*1.62,-.04,cz-.62)],(.24,.30,.30,.16),C["md"],'e8b0a0')
    B.ball((0,-1.12,cz-.02),(.28,.22,.20),'c86a5a',H,3);X_.ring_(B,q["rx"](z+.25)*1.04,q["ry"](z+.25)*1.04,0,z+.25,.12,'d8b070',q["cw"]((0,0,z+.25)),26,.05)
LIFT=dict(X_.BOR,col=dict(dk='24504e',md='3f8480',lt='63b0a6',hi='a0dcd0',hand='c8a890',claw='f4e6c8',head='4a9088',jaw='3a746e',teeth='fbf2dc'),arm=(.58,.54),hand_size=.66,extra=ex_lift,brow='f0e8d4',rim='2a5a56',iris='8a5a2a',seed=93,fur_len=.95)
# ================================================================ новенький и его мама
def ex_nvk(B,q):
    """школьный воротник с бантом, хохолок, рожки-пеньки, веснушки"""
    cz,zt,z,r=q["cz"],q["zt"],q["z"],q["r"];C=q["C"];H="head";y=-q["ry"](zt-.3)
    B.ball((0,-.62,z+.82),(1.04,.74,1.12),'cfeaff',q["cw"],4)
    for sx in(-1,1):
        B.cone((sx*.58,-.10,cz+.66),(sx*.76,-.14,cz+1.10),.22,.13,'fff2dc',H,k=10,sm=True);B.ball((sx*.76,-.14,cz+1.10),(.14,.14,.12),'fff2dc',H,2);B.ball((sx*1.10,.06,cz+.10),(.28,.18,.34),C["md"],H,3);B.ball((sx*1.15,-.06,cz+.08),(.15,.10,.20),'ffb8c8',H,2)
        B.box((sx*.50,y-.24,zt-.12),(.92,.12,.50),'ffffff',"chest",(0,sx*.34,0),b=.04);[B.ball((sx*(.62+.12*(i%2)),-1.0+.03*i,cz-.10-.09*i),(.05,.03,.05),'3f78b0',H,1) for i in range(3)]
        B.ball((sx*.30,y-.36,zt-.32),(.32,.14,.22),'e8363c',"chest",2,r=(0,sx*.3,0))
    B.ball((0,y-.40,zt-.32),(.14,.13,.14),'c8202a',"chest",2)
    for i in range(9):B.cone((r.uniform(-.25,.25),r.uniform(-.2,.2),cz+.80),(r.uniform(-.7,.7),r.uniform(-.4,.3),cz+1.5+r.uniform(-.1,.3)),.16,.01,r.choice(['2f5f9a','3f78b8','5a96d8']),{H:.5,"head.lag":.5},k=5)
    B.ball((0,-1.06,cz-.02),(.20,.16,.14),'e8708a',H,3)
NVK=dict(col=dict(dk='2a5a9a',md='4684c8',lt='70acec',hi='acd4ff',hand='e8d0b8',claw=None,head='5896dc',jaw='4680c4',teeth='ffffff'),torso=[(0,1.02),(.2,1.34),(.45,1.42),(.7,1.24),(.9,.94),(1.,.42)],skin="fur",asp=.86,head=(1.14,1.0,.94),head_sq=.94,eyes=[(.45,.32,.42)],eyec='fffdf8',iris='4a8a3a',brow='1f4478',rim='2f62a4',ey=-.92,arm=(.44,.39),hand_size=.50,fingers=3,leg=(.60,.50),foot=(1.25,1.65,.52),mouth="square",nt=3,tspan=.30,tl=.7,low=0,mw=.76,my=-.10,mz=-.12,extra=ex_nvk,seed=97,fur_len=.8)
def ex_nmom(B,q):
    """мама новенького: кудри с бантом, бусы, серьги, помада"""
    cz,zt,z,r=q["cz"],q["zt"],q["z"],q["r"];C=q["C"];H="head";B.ball((0,-.62,z+.82),(1.04,.74,1.12),'e0d4ff',q["cw"],4)
    for i in range(30):a=r.uniform(-.3,pi+.3);u=r.uniform(.1,1.);B.ball((1.02*cos(a),.12+.78*sin(a)*r.uniform(.6,1),cz+.30+.85*u*(1-.3*abs(cos(a)))),(.32,.30,.30),r.choice(['c8407a','d85a90','b03468']),{H:.7,"head.lag":.3},2)
    for sx in(-1,1):B.ball((sx*.34,-.55,cz+1.32),(.36,.14,.26),'ffcf2e',H,2,r=(0,sx*.4,0));B.ball((sx*1.22,-.30,cz-.42),(.15,.15,.22),'ffcf45',H,2)
    B.ball((0,-.62,cz+1.32),(.15,.14,.15),'e8a010',H,2);B.ball((0,-1.06,cz-.02),(.20,.16,.14),'e8708a',H,3)
    for i in range(17):a=-pi/2+(i-8)*.19;B.ball((1.22*cos(a),1.08*sin(a),zt-.10-.30*cos((i-8)*.19)),(.17,.17,.17),'ffffff',"chest",2)
NMOM=dict(NVK,col=dict(dk='5a3a9a',md='8458c8',lt='a884e8',hi='d4bcff',hand='f0d4c4',claw='ff5a8a',head='9468d4',jaw='c8305a',teeth='ffffff'),brow='3a1f6a',rim='5f3ca4',iris='3f8a5a',claw_len=.45,extra=ex_nmom,lip='d8305a',seed=99)

# ================================================================ море: водяной великан с волной вместо причёски
def ex_sea(B,q):
    """волна-чуб с пеной, пенный воротник и пояс, рыбка в животе, морская звезда на щеке, водоросли на плече"""
    cz,zt,z,r=q["cz"],q["zt"],q["z"],q["r"];C=q["C"];H="head";rx,ry=q["rx"],q["ry"]
    B.ball((0,-.84,z+.85),(1.20,.76,1.26),'9fe2fa',q["cw"],4)
    y=-1.56;W=q["cw"]((0,0,z+.8));B.ball((-.10,y,z+.86),(.40,.10,.24),'ff9a2a',W,3);B.cone((.24,y,z+.86),(.62,y,z+.86),.03,.26,'ff7a1a',W,k=8);B.ball((-.30,y-.09,z+.92),(.07,.05,.07),'ffffff',W,2);B.ball((-.32,y-.13,z+.92),(.035,.03,.035),'14141c',W,1);[B.ball((x,y-.02,zz),(k,.05,k),'e4f8ff',W,1) for x,zz,k in((.05,z+1.35,.08),(.20,z+1.55,.06),(-.45,z+1.30,.06))]
    P=[(-1.12,cz+.18,.40),(-1.22,cz+.72,.50),(-.92,cz+1.26,.58),(-.34,cz+1.62,.60),(.36,cz+1.70,.54),(.94,cz+1.46,.44),(1.22,cz+1.04,.32),(1.10,cz+.74,.20),(.86,cz+.72,.10)]
    for i in range(len(P)-1):
        (x0,z0,a),(x1,z1,b)=P[i],P[i+1];w={H:max(.35,1-.09*i),"head.lag":min(.65,.09*i)}
        for yy,k in((.32,1.),(-.12,.96)):B.cone((x0,yy,z0),(x1,yy,z1),a*k,b*k,[C["md"],C["lt"],C["lt"],C["hi"]][min(3,i//2)],w,k=14,sm=True);B.ball((x1,yy,z1),(b*k,)*3,[C["md"],C["lt"],C["lt"],C["hi"]][min(3,i//2)],w,2)
    for i in range(34):
        u=i/33*7.6;j=min(7,int(u));f=u-j;(x0,z0,a),(x1,z1,b)=P[j],P[j+1];X=x0+(x1-x0)*f;Z=z0+(z1-z0)*f;k=a+(b-a)*f;nx,nz=X*.55,Z-(cz+.75);l=math.hypot(nx,nz) or 1;w={H:max(.35,1-.09*j),"head.lag":min(.65,.09*j)};s_=r.uniform(.17,.30);B.ball((X+nx/l*k*.86,r.uniform(-.45,.55),Z+nz/l*k*.86),(s_,s_,s_*.85),r.choice(['ffffff','f0faff','ffffff']),w,2)
    for zz,k,n in((zt-.02,.30,24),(z-.35,.32,28)):
        for i in range(n):a=2*pi*i/n;kk=k*r.uniform(.8,1.2);B.ball((rx(zz)*1.04*cos(a),ry(zz)*1.04*sin(a),zz+r.uniform(-.06,.08)),(kk,kk*.9,kk*.85),r.choice(['ffffff','eaf8ff']),q["cw"]((0,0,zz)),2)
    X_.star5(B,(-.98,-.98,cz-.30),.30,'ff7a5a',H,.07,.3);X_.star5(B,(.62,-1.30,zt-.95),.26,'ffcf45',q["cw"]((0,0,zt-.9)),.07,.1)
    sx=q["D"]["shx"]
    for i in range(6):x=sx*(.62+.10*i);B.cone((x,-.55-.06*i,zt-.05-.10*i),(x+r.uniform(-.1,.1),-.98-.05*i,zt-1.5-.12*(i%3)),.11,.03,r.choice(['2f8a4a','3fa85a','257a3e']),{"chest":.6,"chest.lag":.4},k=5)
    for s_ in(-1,1):B.ball((s_*1.12,.05,cz-.02),(.20,.16,.30),C["md"],H,2)
SEA=dict(col=dict(dk='1c66ac',md='2f92d8',lt='56b8ee',hi='aee8ff',hand='56b8ee',claw=None,head='3d9fe2',jaw='2c80c4',teeth='ffffff',foot='2f92d8'),torso=[(0,1.24),(.2,1.60),(.45,1.70),(.70,1.50),(.90,1.10),(1.,.54)],skin="smooth",asp=.88,sq=.98,head=(1.18,1.04,.94),head_sq=.96,face_up=1.02,eyes=[(.44,.34,.42)],eyec='fffdf6',iris='1f8a6e',brow='ffffff',rim='1f6cb2',ey=-.94,arm=(.52,.46),hand_size=.60,fingers=4,leg=(.70,.60),foot=(1.40,1.85,.60),mouth="square",nt=3,tspan=.34,tl=.7,low=0,mw=.84,my=-.14,mz=-.14,extra=ex_sea,seed=71)

# ================================================================ вежливый курьер: фуражка, бабочка, лямки и короб на спине
def ex_cour(B,q):
    """кепка с козырьком, ушки, бабочка, лямки, большой термокороб за спиной, веснушки"""
    cz,zt,z,r=q["cz"],q["zt"],q["z"],q["r"];C=q["C"];H="head";t=cz+.46;P1,P2='6a3fc0','ff8a2a'
    B.ball((0,.02,t+.10),(1.08,.98,.56),P1,H,4);B.cone((0,.02,t-.06),(0,.02,t+.10),1.10,1.10,'55309e',H,k=28);B.box((0,-1.12,t+.02),(1.50,.80,.12),P2,H,(.16,0,0),b=.05);B.ball((0,.02,t+.68),(.16,.16,.12),P2,H,2)
    B.box((0,-.92,t+.34),(.62,.12,.44),'ffffff',H,(-.30,0,0),b=.06);[B.cone((sx*.16,-1.02,t+.28),(sx*.16,-1.03,t+.10),.11,.02,'ffffff',H,k=6) for sx in(-1,1)]
    for sx in(-1,1):
        X_.ear_(B,sx,cz,[(sx*.92,.10,cz+.26),(sx*1.32,.10,cz+.40),(sx*1.62,.02,cz+.20),(sx*1.74,-.04,cz-.16)],(.22,.27,.24,.10),C["md"],'f4f0b8')
        [B.ball((sx*(.60+.13*(i%2)),-.90+.02*i,cz-.16-.10*i),(.05,.03,.05),'6f8a24',H,1) for i in range(3)]
        y0=-q["ry"](zt-.6);P=[(sx*.62,.55,zt+.10),(sx*.70,-.55,zt+.12),(sx*.74,y0-.10,zt-.55),(sx*.80,-q["ry"](z+1.0)-.10,z+1.0),(sx*1.05,.2,z+.55)];W=["chest","chest","chest",{"chest":.5,"hips":.5},{"hips":.8,"chest":.2}];[B.cone(P[i],P[i+1],.15,.15,P1,W[i],k=8,sm=True) for i in range(4)]
        B.ball((sx*.34,-q["ry"](zt-.2)-.14,zt-.22),(.36,.15,.24),P2,"chest",2,r=(0,sx*.3,0))
    B.ball((0,-q["ry"](zt-.2)-.18,zt-.22),(.14,.13,.14),'d86a14',"chest",2)
    W={"chest":.92,"chest.lag":.08};B.box((0,2.02,zt-1.05),(3.5,2.3,3.7),P1,W,b=.16);B.box((0,2.02,zt+.92),(3.7,2.5,.42),P2,W,b=.12);B.box((0,3.20,zt-1.05),(2.5,.10,2.3),'ffffff',W,b=.05);B.ball((0,3.28,zt-1.0),(.70,.06,.62),P2,W,3);[B.box((sx*1.78,2.02,zt-1.05),(.10,1.7,.5),'ffd23f',W,b=.03) for sx in(-1,1)]
    B.ball((0,-1.02,cz-.02),(.20,.16,.15),'e8603a',H,3)
COUR=dict(X_.NASH,col=dict(dk='6f9a24',md='98c43a',lt='c0e268',hi='e4f8a4',belly=None,hand='f0f0c0',claw=None,head='a6d048',jaw='88b434',teeth='ffffff'),iris='7a4a2a',brow='45620f',rim='5f8420',extra=ex_cour,seed=63,nt=4,tl=.6,mw=.82,arm=(.42,.36),hand_size=.50,foot=(1.15,1.8,.50))
