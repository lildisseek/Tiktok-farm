"""Новые персонажи серии 06: Тимка, Дед Мороз, мэр и двойник; кирпичи-лица; монстр-ключник."""
import bpy,math,random,sys
from mathutils import Vector,Matrix,Euler
import models as M
from models import MB,SPEC,hair_tufts
def ex_timka(B,q):
    r=random.Random(7);t=q["top"];hw,hd=q["hw"],q["hd"];c='6b3a22'
    B.box((0,.06,t-.02),(hw+.12,hd+.04,.34),c,"head",b=.1);B.box((0,hd/2,q["c"].z+.12),(hw+.1,.22,q["hh"]*.8),c,"head",b=.08)
    for x in(-1,1):B.box((x*(hw/2+.02),.16,t-.34),(.12,hd*.62,.46),c,"head",b=.05)
    for i in range(26):
        x,y=r.uniform(-.58,.58),r.uniform(-.6,.5);B.cone((x,y,t+.02),(x*1.15+r.uniform(-.08,.08),y-.10+r.uniform(-.12,.08),t+.55+r.uniform(0,.35)-.25*abs(x)),.22,.015,r.choice([c,'7d4629']),{"head":.45,"head.lag":.55},k=5)
    B.box((0,-.01,t-.16),(hw+.18,hd+.16,.20),'e8362e',"head",b=.05);B.box((0,-.01,t-.16),(hw+.20,hd+.18,.06),'fff6e8',"head",b=.02)
    B.box((.55,hd/2+.16,t-.28),(.16,.10,.52),'e8362e',{"head":.3,"head.lag":.7},(.25,0,-.2));B.box((.33,hd/2+.18,t-.32),(.16,.10,.60),'fff6e8',{"head":.3,"head.lag":.7},(.3,0,.15))
    z=q["hz"];y=-q["td"]/2;B.box((0,.36,z+.02),(1.5,.62,.34),'1b9c93',"chest",b=.14);B.box((0,y-.02,z-1.45),(1.1,.10,.52),'ff8a3a',{"chest":.6,"hips":.4},b=.05)
    for x in(-1,1):B.box((x*.22,y-.05,z-.40),(.06,.05,.56),'fff6e2',"chest")
    k=q["R"]["shR"][2];B.box((-.5,-.50,k+.02),(.52,.06,.46),'e8a87c',{"thR":.5,"shR":.5});
    for i in(-1,1):B.box((-.5,-.53,k+.02+i*.24),(.60,.05,.07),'f4efe4',{"thR":.5,"shR":.5})
def ex_moroz(B,q):
    t=q["top"];hw,hd=q["hw"],q["hd"];w='fbfaf6';rd='d8262b'
    B.box((0,.02,t-.02),(hw+.26,hd+.24,.30),w,"head",b=.12);B.cone((0,.04,t+.06),(.10,.12,t+.72),.72,.42,rd,{"head":.7,"head.lag":.3},k=12);B.cone((.10,.12,t+.70),(.62,.24,t+1.02),.40,.13,rd,{"head":.25,"head.lag":.75},k=10);B.ball((.74,.26,t+.96),(.22,.22,.22),w,{"head.lag":1},2)
    y=-hd/2;cz=q["c"].z
    B.box((0,y-.09,cz-.62),(1.12,.34,.44),w,"head",b=.12);B.box((0,y-.13,cz-.98),(.86,.34,.52),w,{"head":.6,"head.lag":.4},b=.14);B.box((0,y-.13,cz-1.36),(.50,.28,.42),w,{"head":.3,"head.lag":.7},b=.12)
    for x in(-1,1):B.box((x*(hw/2+.03),-.28,cz-.40),(.16,.62,.72),w,"head",b=.07);B.box((x*.26,y-.13,cz-.16),(.50,.16,.17),w,"head",(0,x*.22,0),b=.06)
    B.ball((0,y-.12,cz-.03),(.15,.14,.13),'e8705a',"head",2)
    z=q["hz"];yb=-q["td"]/2;B.box((0,yb-.03,q["z"]+1.02),(.34,.10,2.10),w,{"chest":.6,"hips":.4},b=.05);B.box((0,0,q["z"]+.02),(2.22,1.24,.36),w,"hips",b=.12);B.box((0,0,z-.03),(1.55,1.18,.26),w,"chest",b=.10)
    B.box((0,0,q["z"]+.72),(2.10,1.12,.26),'2a1a14',{"chest":.35,"hips":.65},b=.03);B.box((0,yb-.10,q["z"]+.72),(.46,.10,.36),'ffcf45',{"chest":.35,"hips":.65},b=.04)
def ex_mayor(fake):
    def f(B,q):
        t=q["top"];hw,hd=q["hw"],q["hd"];y=-hd/2;cz=q["c"].z;bk='17171f';tl=.16 if fake else 0
        hair_tufts(B,q,'8d8f98',5,False)
        B.cone((0,.02,t+.02),(0,.02,t+.10),.98,.98,bk,"head",k=24);B.cone((0,.02,t+.08),(.10*fake,.02,t+1.02),.62,.68,bk,"head",k=24);B.cone((0,.02,t+.12),(0,.02,t+.32),.645,.655,'c9202a',"head",k=24)
        for x in(-1,1):B.cone((x*.02,y-.13,cz-.17+x*tl*.3),(x*.44,y-.10,cz-.12+x*tl),.12,.02,'6d6f78' if not fake else '3a2418',"head",k=7)
        z=q["hz"];yb=-q["td"]/2
        B.cone((0,yb-.02,z-.02),(0,yb-.02,z-1.05),.52,.01,'fbfaf6',"chest",k=3);B.box((0,yb-.06,z-.12),(.26,.07,.18),'c9202a',"chest",b=.03);B.cone((0,yb-.05,z-.18),(0,yb-.05,z-.98),.13,.07,'c9202a',{"chest":.8,"hips":.2},k=4)
        for x in(-1,1):B.box((x*.40,yb-.03,z-.50),(.16,.05,1.05),'2a2a36',"chest",(0,x*.42,0));B.ball((x*.62,yb-.03,z-1.25),(.05,.04,.05),'ffcf45',{"chest":.6,"hips":.4},1)
        for i in range(13):
            a=math.pi*(1.08+.84*i/12);B.ball((.86*math.cos(a),yb-.10,z-.18+.95*math.sin(a)),(.10,.05,.10),'ffcf45',{"chest":.75,"hips":.25},1)
        B.ball((0,yb-.13,z-1.16),(.22,.06,.22),'ffcf45',{"chest":.6,"hips":.4},2)
        if fake:B.box((.98,yb-.02,z-.95),(.34,.04,.24),'fffdf2',"chest",(0,.25,0));B.box((.98,yb-.05,z-.95),(.22,.03,.05),'c9202a',"chest",(0,.25,0))
    return f
SPEC.update(
 timka=dict(skin='d99468',top='22b5a8',pants='4a78b8',shoe='e8362e',sole='fff6e8',brow='4a2416',extra=ex_timka),
 moroz=dict(skin='eeb492',top='d8262b',pants='b81d24',shoe='1c1614',sole='2a2a2a',glove='fbfaf6',cuff=.40,brow='f4f2ec',extra=ex_moroz),
 mayor=dict(skin='e6ac84',top='20202b',pants='1a1a24',shoe='0e0e14',sole='2a2a34',brow='6d6f78',extra=ex_mayor(0)),
 mayor2=dict(skin='dca070',top='20202b',pants='1a1a24',shoe='0e0e14',sole='2a2a34',brow='3a2418',extra=ex_mayor(1)))
# ------------------------------------------------ кирпичи-люди
BR=[('e8b08a','7a4a2c','plain'),('d99a70','d8a850','plain'),('b9764a','17110f','glasses'),('e8b08a','b3472f','band'),('8a5636','17110f','plain'),('e2a67c','d6d8de','old'),('d99a70','3d6fc0','cap'),('e8b08a','4f9f5a','cap'),('b9764a','8f5ac0','band'),('e8b08a','2c1c14','stache')]
def brick(k,mood,w=3.1,h=1.62,d=1.5,sp=None):
    """кирпич с лицом; mood: ok|sad|scared|happy|side. Лицо смотрит в -Y, центр в нуле"""
    B=MB();sk,hr,kind=BR[k%len(BR)]
    if sp=="moroz":sk='eeb492'
    if sp in("mayor","mayor2"):sk='e6ac84'
    B.box((0,0,0),(w,d,h),sk,b=.10);y=-d/2
    if sp=="moroz":
        B.box((0,-.03,h/2-.17),(w+.06,d+.08,.40),'fbfaf6',b=.08);B.box((0,-.02,h/2+.02),(w-.1,d,.16),'d8262b',b=.05);B.box((0,y-.05,-h/2+.20),(w*.80,.22,.46),'fbfaf6',b=.10);B.ball((0,y-.12,-.02),(.18,.14,.15),'e8705a',sub=2)
        for x in(-1,1):B.box((x*.30,y-.10,-.20),(.56,.14,.16),'fbfaf6',r=(0,x*.2,0),b=.05)
    elif sp in("mayor","mayor2"):
        B.box((0,-.03,h/2-.12),(w+.08,d+.10,.30),'17171f',b=.05);B.box((0,-.05,h/2-.29),(w+.06,d+.08,.09),'c9202a')
        tl=.10 if sp=="mayor2" else 0
        for x in(-1,1):B.cone((x*.03,y-.10,-.20),(x*.62,y-.06,-.12+x*tl),.15,.02,'6d6f78' if sp=="mayor" else '3a2418',k=7)
    elif kind=="cap":B.box((0,-.02,h/2-.13),(w+.05,d+.06,.30),hr,b=.05);B.box((0,y-.22,h/2-.24),(w*.55,.5,.08),hr,b=.03)
    elif kind=="band":B.box((0,0,h/2-.10),(w+.02,d+.02,.22),'2c1c14',b=.04);B.box((0,-.01,h/2-.26),(w+.05,d+.05,.12),hr)
    else:B.box((0,.01,h/2-.13),(w+.04,d+.04,.28),hr,b=.05)
    if kind=="glasses" and not sp:
        for x in(-1,1):B.cone((x*.62,y-.08,.10),(x*.62,y-.13,.10),.40,.40,'1a1a22',k=20)
        B.box((0,y-.10,.10),(.5,.06,.07),'1a1a22')
    if kind=="stache" and not sp:B.box((0,y-.06,-.24),(.9,.14,.16),hr,b=.05)
    lx,lz={"side":(.10,-.02),"sad":(0,.06),"scared":(0,0),"happy":(0,.02)}.get(mood,(0,0));wd=1.18 if mood=="scared" else 1
    for x in(-1,1):
        ez=.12;B.cone((x*.62,y-.05,ez),(x*.62,y-.09,ez),.31*wd,.31*wd,'2a1c18',k=20);B.cone((x*.62,y-.08,ez),(x*.62,y-.13,ez),.275*wd,.275*wd,'ffffff',k=20)
        B.cone((x*.62+lx,y-.12,ez+lz),(x*.62+lx,y-.165,ez+lz),.13,.13,'15131c',k=14);B.ball((x*.62+lx-.05,y-.17,ez+lz+.05),(.04,.02,.04),'ffffff',sub=1)
        if mood in("ok","side"):B.box((x*.62,y-.14,ez+.22),(.72,.12,.17),sk)
        B.box((x*.62,y-.15,ez+.40+(.06 if mood=="scared" else 0)),(.52,.09,.10),'2c1c14' if not sp else('f4f2ec' if sp=="moroz" else '3a2a22'),r=(0,x*{"sad":.34,"scared":.30,"happy":-.05}.get(mood,-.10),0))
        B.box((x*1.05,y-.02,-.20),(.30,.05,.13),'f08a86',b=.02)
    mz=-.40
    if mood=="happy":
        for i in range(7):
            u=-1+i/3;B.box((u*.38,y-.05,mz+.16*u*u-.02),(.16,.08,.09),'5a1c24',r=(0,-u*.55,0))
    elif mood=="scared":B.ball((0,y-.02,mz),(.20,.08,.17),'5a1c24',sub=2)
    elif mood=="sad":
        for i in range(7):
            u=-1+i/3;B.box((u*.32,y-.05,mz-.13*u*u+.05),(.13,.08,.08),'5a1c24',r=(0,u*.5,0))
    else:B.box((.05,y-.04,mz),(.56,.07,.08),'5a1c24',r=(0,.10*(k%3-1),0))
    return B

def ex_vrat(B,q):
    """ключник: ошейник, навесной замок на груди, связка ключей на поясе, золотые кольца на рогах"""
    z,zt,cz,D=q["z"],q["zt"],q["cz"],q["D"];g,gd,ir='ffc83d','c98f1c','3a3f4a'
    for i in range(18):
        a=i*math.pi/9;B.box((1.02*math.cos(a),.05+.78*math.sin(a),zt+.02),(.40,.16,.22),ir,"chest",(0,0,a+math.pi/2),b=.04)
    y=-1.02;c=(0,y,zt-1.02)
    for x in(-1,1):
        for i in range(5):t=i/4;B.ball((x*(.80-.52*t),y+.10+.10*(1-t),zt-.12-.42*t),(.11,.07,.09),ir,"chest",1,sm=False)
    for i in range(12):
        a=math.pi*i/11;b=math.pi*(i+1)/11;R_=.30;B.cone((R_*math.cos(a),y-.02,c[2]+.40+R_*math.sin(a)),(R_*math.cos(b),y-.02,c[2]+.40+R_*math.sin(b)),.075,.075,'aeb6c2',"chest",k=8)
    B.box(c,(.98,.34,.84),g,"chest",b=.12,seg=3);B.box((0,y-.10,c[2]),(.80,.20,.66),gd,"chest",b=.08);B.cone((0,y-.19,c[2]+.09),(0,y-.24,c[2]+.09),.14,.14,'1a1208',"chest",k=16);B.box((0,y-.22,c[2]-.12),(.13,.05,.30),'1a1208',"chest")
    def key(x,yy,zz,L,s,rot):
        for i in range(12):
            a=i*math.pi/6;b=a+math.pi/6;B.cone((x+.20*s*math.cos(a),yy,zz+.20*s*math.sin(a)),(x+.20*s*math.cos(b),yy,zz+.20*s*math.sin(b)),.055*s,.055*s,g,{"hips":.4,"hips.lag":.6},k=6)
        dx=math.sin(rot);B.cone((x+dx*.2*s,yy,zz-.2*s),(x+dx*L,yy,zz-L),.06*s,.06*s,g,{"hips":.25,"hips.lag":.75},k=7)
        for u in(.82,.98):B.box((x+dx*L*u+.10*s,yy,zz-L*u),(.22*s,.08*s,.09*s),g,{"hips":.2,"hips.lag":.8})
    B.box((0,0,z+.10),(2.35,1.72,.24),'5a3a22',{"hips":1},b=.05)
    for i in range(14):
        a=i*math.pi/7;b=a+math.pi/7;B.cone((1.02+.0*math.cos(a),-.98+.34*math.cos(a)*.3,z-.05+.34*math.sin(a)),(1.02,-.98+.34*math.cos(b)*.3,z-.05+.34*math.sin(b)),.05,.05,'aeb6c2',"hips",k=6)
    key(.80,-1.05,z-.40,1.15,1.15,-.22);key(1.05,-1.12,z-.44,1.35,1.3,.02);key(1.32,-1.02,z-.38,1.05,1.05,.28)
    for x in(-1,1):
        for u in(.35,.7):B.cone((x*(1.25+.37*u),.02-.04*u,cz+.52+.40*u-.05),(x*(1.25+.37*u+.07),.02,cz+.52+.40*u+.07),.30-.06*u,.29-.06*u,g,"head",k=12)

# ================================================================ серии 07+: семья и горожане
def ex_mama(B,q):
    t=q["top"];hw,hd=q["hw"],q["hd"];c='8a3f22';cz=q["c"].z;r=random.Random(5)
    B.box((0,.06,t-.06),(hw+.16,hd+.10,.36),c,"head",b=.12);B.box((0,hd/2+.02,cz+.02),(hw+.16,.26,q["hh"]*.95),c,"head",b=.10)
    for x in(-1,1):B.box((x*(hw/2+.05),.10,cz+.02),(.16,hd*.72,.86),c,"head",b=.07);B.box((x*(hw/2+.10),.16,cz-.50),(.20,.40,.40),c,{"head":.6,"head.lag":.4},b=.08)
    for i in range(6):x=-hw/2+.12+i*(hw-.24)/5;B.cone((x,-hd/2+.06,t+.02),(x+.16,-hd/2-.09,t-.24),.15,.03,c,"head",k=6)
    B.ball((0,hd/2+.12,t+.10),(.40,.36,.36),'9c4a2a',{"head":.5,"head.lag":.5},2);B.box((0,hd/2+.10,t-.14),(.44,.20,.10),'ffd24a',"head",b=.03)
    y=-q["td"]/2;z=q["hz"];w='fbf6ea'
    B.box((0,y-.04,z-1.02),(1.24,.08,1.10),w,{"chest":.55,"hips":.45},b=.03);B.box((0,y-.07,q["z"]-.32),(1.60,.10,1.06),w,"hips",b=.04);B.box((0,0,q["z"]+.16),(2.12,1.12,.16),w,"hips",b=.03)
    for x in(-1,1):B.box((x*.46,y-.03,z-.24),(.14,.06,.58),w,"chest");B.ball((x*.10,y-.11,z-1.0),(.13,.05,.13),'e8433c',"chest",2)
    B.cone((0,y-.10,z-1.02),(0,y-.10,z-1.28),.20,.01,'e8433c',"chest",k=4)
def ex_gena(B,q):
    """дядя Гена: лысина, усы, красный нос, галстук на голове"""
    t=q["top"];hw,hd=q["hw"],q["hd"];y=-hd/2;cz=q["c"].z;c='6b4a2a'
    for x in(-1,1):B.box((x*(hw/2+.03),.12,cz+.06),(.15,hd*.70,.50),c,"head",b=.06)
    B.box((0,hd/2+.02,cz-.02),(hw+.08,.18,.62),c,"head",b=.07)
    for x in(-1,1):B.cone((x*.02,y-.12,cz-.18),(x*.46,y-.10,cz-.26),.13,.03,c,"head",k=7)
    B.ball((0,y-.12,cz-.03),(.17,.15,.15),'e8604a',"head",2)
    B.box((0,-.01,t-.16),(hw+.12,hd+.12,.17),'c8242e',"head",b=.05);B.box((.62,y-.02,t-.30),(.17,.12,.62),'c8242e',{"head":.4,"head.lag":.6},(0,.35,0),b=.04);B.box((.76,y-.04,t-.72),(.30,.12,.46),'c8242e',{"head":.2,"head.lag":.8},(0,.35,0),b=.05)
    for i in range(4):B.box((-.45+i*.30,y-.065,t-.16),(.07,.02,.17),'ffd24a',"head",(0,.5,0))
    z=q["hz"];yb=-q["td"]/2;v='6a4326'
    B.ball((0,yb+.10,q["z"]+.72),(.86,.52,.72),'fbfaf4',{"chest":.35,"hips":.65},3)
    for x in(-1,1):B.box((x*.66,yb-.02,z-1.0),(.56,.18,1.72),v,lambda p:(lambda t_:{"chest":t_,"hips":1-t_})(M.smooth(q["z"]+.2,q["z"]+1.2,p[2])),(0,x*.10,0),b=.07)
    B.cone((0,yb-.02,z-.02),(0,yb-.02,z-.52),.40,.01,'f2f0e8',"chest",k=3)
    for i in range(3):B.ball((0,yb-.42+.05*i*i,z-.72-i*.34),(.05,.04,.05),'d8c890',{"chest":.6,"hips":.4},1)
def ex_groom(B,q):
    hair_tufts(B,q,'17110f',9);t=q["top"];z=q["hz"];y=-q["td"]/2;B.cone((0,y-.02,z-.02),(0,y-.02,z-1.0),.50,.01,'fbfaf6',"chest",k=3)
    for x in(-1,1):B.box((x*.16,y-.07,z-.12),(.28,.08,.20),'c9202a',"chest",(0,x*.35,0),b=.04)
    B.ball((-.62,y-.05,z-.55),(.16,.10,.16),'ff6f9a',"chest",1,sm=False)
def ex_bride(B,q):
    t=q["top"];hw,hd=q["hw"],q["hd"];c='d8a850';cz=q["c"].z;w='fdfbf6'
    hair_tufts(B,q,c,4);[B.box((x*(hw/2+.05),.10,cz-.10),(.17,hd*.7,1.05),c,{"head":.8,"head.lag":.2},b=.07) for x in(-1,1)]
    B.box((0,hd/2+.10,cz-.35),(hw+.35,.08,2.2),w,{"head":.35,"head.lag":.65},(.10,0,0),b=.04)
    for i in range(7):a=pi_*(i/6);B.ball((.62*math.cos(a),-.30,t+.10+.10*math.sin(a)),(.13,.13,.12),['ffffff','ffb8d0'][i%2],"head",1,sm=False)
    B.cone((0,0,q["z"]+.35),(0,0,.55),.98,1.72,w,lambda p:(lambda t_:{"hips":1-.55*t_,"thR":.275*t_,"thL":.275*t_})(M.smooth(q["z"],.6,p[2])),k=18)
    B.box((0,0,q["z"]+.36),(2.08,1.10,.18),'ffd8e4',"hips",b=.04)
pi_=math.pi
SPEC.update(
 mama=dict(skin='e8a87c',top='e8604a',pants='3f5f9a',shoe='c8743a',sole='fff2dc',brow='6a2f1a',extra=ex_mama),
 gena=dict(skin='e6a07c',top='f4f1e6',pants='4a4a58',shoe='2a201a',sole='7a5a3a',tw=2.2,td=1.16,brow='5a3a20',extra=ex_gena),
 groom=dict(skin='d99a70',top='1c1c26',pants='1c1c26',shoe='0e0e14',brow='17110f',extra=ex_groom),
 bride=dict(skin='eab690',top='fdfbf6',pants='fdfbf6',shoe='fdfbf6',brow='8a6a30',extra=ex_bride))
def visor(B,q,c='2f8f5a',c2='ffffff'):
    """козырёк «до носа»: обруч и длинный козырёк, наклонённый вниз. q: dict(top,hw,hd) головы"""
    t,hw,hd=q["top"],q["hw"],q["hd"];B.box((0,.0,t-.10),(hw+.30,hd+.28,.26),c,b=.08);B.box((0,-hd/2-.62,t-.30),(hw+.44,1.40,.10),c,r=(.34,0,0),b=.05);B.box((0,-hd/2-1.24,t-.53),(hw+.46,.14,.14),c2,r=(.34,0,0),b=.04);return B
def laces(B,x,y,z,kind,c='fff6e6',s=1.):
    """шнурки на ботинке (середина языка x,y,z): kind tied|double|loose"""
    for i in range(2):B.box((x,y+.10+i*.13*s,z+.012),(.50*s,.06,.05),c,r=(0,0,.28*(-1)**i),b=.02)
    if kind=="loose":
        for sx in(-1,1):
            P=[(x,y,z+.05),(x+sx*.40*s,y-.22,z-.02),(x+sx*.62*s,y-.10,z-.24),(x+sx*.98*s,y-.34,z-.32),(x+sx*1.25*s,y-.10,z-.33),(x+sx*1.55*s,y-.26,z-.33)]
            for a,b in zip(P,P[1:]):B.cone(a,b,.048*s,.048*s,c,k=6);B.ball(b,(.050*s,)*3,c,sub=1)
        return B
    for k in range(2 if kind=="double" else 1):
        q=1-.18*k;cz=z+.10+.10*k;yy=y-.10-.09*k
        for sx in(-1,1):
            # петля-капля: от узла вбок и вниз
            f=lambda a:(x+sx*(.05+.40*(.5-.5*math.cos(a)))*s*q,yy-.05*math.sin(a),cz+(.10*math.sin(a)*(1.25 if a<pi_ else 1.0)+.07*(.5-.5*math.cos(a))-.10*k*(.5-.5*math.cos(a)))*s*q)
            for i in range(14):B.cone(f(2*pi_*i/14),f(2*pi_*(i+1)/14),.042*s,.042*s,c,k=6);B.ball(f(2*pi_*i/14),(.042*s,)*3,c,sub=1)
            if k==0:
                P=[(x,yy,cz),(x+sx*.12*s,yy-.12,cz-.06),(x+sx*.22*s,yy-.24,cz-.20)]
                for a_,b_ in zip(P,P[1:]):B.cone(a_,b_,.040*s,.040*s,c,k=6);B.ball(b_,(.045*s,)*3,c,sub=1)
        B.box((x,yy-.03,cz+.01),(.15*s,.13*s,.14*s),c,b=.05)
    return B
# ================================================================ серия 08: маленькие пришелец и монстрик (на человеческом скелете)
def ex_zs(B,q):
    t=q["top"];hw,hd=q["hw"],q["hd"];c='6fe0a0';y=-hd/2;cz=q["c"].z
    for x in(-1,1):
        P=[(x*.34,.0,t-.04),(x*.44,.02,t+.34),(x*.66,.0,t+.60)]
        for i in range(2):B.cone(P[i],P[i+1],.07-.015*i,.055-.015*i,c,{"head":.6-.2*i,"head.lag":.4+.2*i},k=7,sm=True)
        B.ball(P[2],(.15,.15,.15),'c8fff0',{"head.lag":1},2,m=1);B.cone((x*hw*.48,.08,cz+.05),(x*(hw*.5+.52),.12,cz+.30),.20,.02,c,"head",k=7,sm=True)
    B.box((0,.0,t-.20),(hw+.14,hd+.12,.22),'14323e',"head",b=.06)
    for x in(-1,1):B.box((x*.30,y-.10,t-.18),(.52,.16,.34),'0a1a22',"head",b=.07);B.box((x*.30,y-.18,t-.18),(.40,.04,.22),'2fe0c0',"head",b=.03,m=1)
    z=q["hz"];yb=-q["td"]/2
    for k in range(3):
        for x in(-1,1):B.box((x*.42,yb-.03,z-.62-k*.42),(.92,.05,.13),'c8ff3c',{"chest":.8-.2*k,"hips":.2+.2*k},(0,x*.42,0),b=.02)
    B.ball((0,yb-.12,z-.95),(.26,.07,.26),'ffd24a',"chest",3);B.box((0,yb-.05,z-.45),(.09,.04,.75),'2fe0c0',"chest")
    B.box((0,0,q["z"]+.06),(2.06,1.10,.20),'ff8a1f',"hips",b=.04);B.box((0,0,z-.04),(1.5,1.12,.22),'2fe0c0',"chest",b=.07)
def ex_ms(B,q):
    t=q["top"];hw,hd=q["hw"],q["hd"];y=-hd/2;cz=q["c"].z;r=random.Random(4);sk='e8702a'
    for x in(-1,1):
        P=[(x*.46,.0,t-.12),(x*.74,.0,t+.18),(x*.80,-.02,t+.62)]
        B.cone(P[0],P[1],.20,.15,'fff6dc',"head",k=9,sm=True);B.cone(P[1],P[2],.15,.015,'efdcb0',"head",k=9,sm=True);B.ball(P[1],(.15,.15,.15),'fff6dc',"head",1)
        B.cone((x*.26,y-.07,cz-.36),(x*.26,y-.10,cz-.12),.075,.008,'fffdf0',"head",k=6);B.cone((x*hw*.48,.08,cz+.0),(x*(hw*.5+.38),.16,cz+.22),.18,.02,sk,"head",k=6)
    for i in range(14):a=r.uniform(-.6,.6);B.cone((a,r.uniform(-.5,.5),t-.04),(a*1.15,r.uniform(-.5,.5),t+.32),.18,.01,r.choice(['8a3418','a8481a']),{"head":.5,"head.lag":.5},k=5)
    z=q["hz"]
    for k in range(2):
        for i in range(18):a=2*pi_*(i+.5*k)/18;B.cone((1.02*math.cos(a),.62*math.sin(a),z-.02-.30*k),(1.40*math.cos(a),.92*math.sin(a),z-.62-.36*k),.24,.01,['f59a3c','c8641e','8a3418'][(i+k)%3],{"chest":1},k=5)
    yb=-q["td"]/2;B.box((0,yb-.05,z-1.45),(1.0,.10,.62),'ffe2b0',{"chest":.6,"hips":.4},b=.05)
    T=[(0,.45,q["z"]+.1),(0,.95,q["z"]-.25),(0,1.4,q["z"]-.05),(0,1.62,q["z"]+.42)]
    for i in range(3):B.cone(T[i],T[i+1],.18-.04*i,.14-.04*i,sk,{"hips":.6-.2*i,"hips.lag":.4+.2*i} if 0 else "hips",k=8,sm=True)
    B.cone(T[3],(0,1.60,q["z"]+.85),.24,.01,'8a3418',"hips",k=5)
SPEC.update(
 zs=dict(skin='6fe0a0',top='12405a',pants='0f3048',shoe='f2fff8',sole='2fe0c0',glove='f2fff8',cuff=.42,stripe='3cf0c8',brow='14604a',extra=ex_zs),
 ms=dict(skin='e8702a',top='a8481a',pants='7a2e16',shoe='4a1c10',sole='f4e2b8',brow='4a1a0c',extra=ex_ms),
 baba=dict(skin='e6b08c',top='ff9a3c',pants='8a5a3a',shoe='f7f3ea',brow='b9bcc6',extra=SPEC["gran"]["extra"]))
def critter(kind,seed,mode=0):
    """житель толпы одним мешем: kind 'a' пришелец, 'm' монстр; mode 0 руки вниз, 1 обе вверх, 3 одна вверх"""
    q=random.Random(seed*7+(1 if kind=="a" else 2));B=MB();al=kind=="a"
    sk=q.choice(['5fd690','3fc48c','7fe8b8','8fe05a'] if al else ['e8702a','c8501e','f08a34','a83a1a']);t=q.choice(['12405a','dfe8ee','2a5a6a','8fa3b0'] if al else ['8a3418','a8481a','5a2414','c8641e']);p=q.choice(['0f3048','5a6a78','c8d4dc'] if al else ['6a2814','4a1c10','8a3a1c'])
    big=1.0
    for x in(-1,1):B.box((x*.49,0,1.3),(.94,.96,2.4),p,b=.06);B.box((x*.49,-.1,.16),(1.02,1.3,.32),'eafff8' if al else '3c1a10',b=.05)
    B.box((0,0,3.5),(2.0,1.05,2.1),t,b=.10)
    if al:B.ball((0,-.54,3.75),(.34,.08,.34),'0b2f3a',sub=2);B.ball((0,-.60,3.75),(.22,.06,.22),'5effd8',sub=2,m=1);B.ball((0,0,5.22),(.80,.72,.74),sk,sub=2)
    else:
        B.box((0,0,5.15),(1.34,1.24,1.18),sk,b=.16)
        for i in range(12):a=2*pi_*i/12;B.cone((1.0*math.cos(a),.6*math.sin(a),4.62),(1.36*math.cos(a),.9*math.sin(a),3.95),.24,.01,q.choice(['f59a3c','c8641e','8a3418']),k=5)
    for x in(-1,1):
        if al:B.cone((x*.30,0,5.80),(x*.55,0,6.35),.06,.04,sk,k=6);B.ball((x*.57,0,6.42),(.14,.14,.14),'c8fff0',sub=1,m=1);B.ball((x*.30,-.62,5.28),(.25,.14,.29),'06161c',sub=2);B.ball((x*.27,-.745,5.32),(.07,.04,.08),'7dffe0',sub=1)
        else:B.cone((x*.50,0,5.6),(x*.86,0,5.95),.19,.13,'fff6dc',k=7);B.cone((x*.86,0,5.95),(x*.88,0,6.45),.13,.01,'efdcb0',k=7);B.box((x*.30,-.63,5.24),(.30,.06,.32),'fff2b0');B.box((x*.29,-.67,5.22),(.12,.05,.20),'15131c')
    if al:B.box((0,-.70,4.86),(.34,.06,.12 if mode else .06),'0a3f3a')
    else:
        B.box((0,-.62,4.82),(.74,.06,.24),'2a0a0e')
        for i in range(5):B.cone((-.28+i*.14,-.66,4.95),(-.28+i*.14,-.66,4.76),.06,.004,'fffbe8',k=4)
    for x in(-1,1):
        if mode==1 or(mode==3 and x<0): e=(x*1.6,-.1,5.9);a=(x*1.3,0,4.3)
        else: e=(x*1.5,-.1,2.35);a=(x*1.34,0,4.4)
        a,e=Vector(a),Vector(e);u=(e-a);rot=u.to_track_quat('Z','Y').to_euler();B.box(tuple(a+u*.36),(.70,.74,u.length*.78),t if al else sk,r=rot,b=.06);B.box(tuple(a+u*.88),(.66,.70,u.length*.30),'eafff8' if al else '5a2414',r=rot,b=.08)
    return B
# ================================================================ серия 17: женщина «мне только спросить» и бабушка с фотографии
def ex_dama(B,q):
    """огромная меховая шапка, воротник, шуба, серьги"""
    t=q["top"];hw,hd=q["hw"],q["hd"];cz=q["c"].z;z=q["z"];hz=q["hz"];r=random.Random(17);C=['5a321c','6e4024','84502e','9a6238']
    B.ball((0,.06,t+.86),(1.42,1.34,1.12),C[1],"head",3)
    for i in range(300):
        a=r.uniform(0,2*math.pi);e=r.uniform(-.75,1.45);d=Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)));p=Vector((0,.06,t+.86))+Vector((d.x*1.36,d.y*1.28,d.z*1.06));L=r.uniform(.24,.46);B.cone(tuple(p),tuple(p+d*L+Vector((0,0,-.10))),.13,.01,r.choice(C),{"head":.7,"head.lag":.3},k=4)
    for x in(-1,1):
        B.box((x*(hw/2+.03),.05,cz-.05),(.20,hd*.75,.95),'b8622c',"head",b=.08);[B.ball((x*(hw/2+.05),-.42,cz+.18-.24*i),(.17,.19,.16),'c87034',"head",2) for i in range(4)];B.ball((x*(hw/2+.12),-.30,cz-.56),(.11,.11,.15),'ffcf45',"head",2)
    for i in range(150):
        a=2*math.pi*i/150;p=Vector((1.02*math.cos(a),.02+.80*math.sin(a),hz-.02+.10*math.sin(i*2.4)));d=Vector((math.cos(a),math.sin(a),r.uniform(-.5,.7)));B.cone(tuple(p),tuple(p+d*r.uniform(.28,.48)),.15,.01,r.choice(C),"chest",k=4)
    w=lambda p:(lambda t_:{"hips":1-.5*t_,"thR":.25*t_,"thL":.25*t_})(M.smooth(z,.8,p[2]));B.cone((0,0,z+.50),(0,0,.95),1.32,1.62,q.get("coat",'7a4a2c'),w,k=20);[B.cone((1.62*math.cos(2*math.pi*i/26),1.62*math.sin(2*math.pi*i/26),1.0),(1.80*math.cos(2*math.pi*i/26),1.80*math.sin(2*math.pi*i/26),.62),.26,.04,r.choice(C),w,k=5) for i in range(26)]
    y=-q["td"]/2;[B.ball((0,y-.12-.10*(2-i)*(i<2),hz-.70-.62*i),(.15,.09,.15),'ffcf45',{"chest":1-.3*i,"hips":.3*i},2) for i in range(3)]
def ex_yng(B,q):
    """кокошник, коса, вышивка — всё в тонах старой фотографии"""
    t=q["top"];hw,hd=q["hw"],q["hd"];cz=q["c"].z;z=q["z"];hz=q["hz"];y=-q["td"]/2;B.box((0,.08,t-.04),(hw+.12,hd+.06,.30),'5a4028',"head",b=.10);B.box((0,hd/2+.02,cz),(hw+.10,.22,1.0),'5a4028',"head",b=.08)
    n=22;P=[(0,-.30,t-.20)]+[(1.12*math.cos(math.pi*i/n),-.30,t-.20+1.30*math.sin(math.pi*i/n)**.9) for i in range(n+1)];B.add(P+[(x,-.14,zz) for x,_,zz in P],[(0,i+1,i+2) for i in range(n)]+[(n+2,n+4+i,n+3+i) for i in range(n)]+[(i+1,n+3+i,n+4+i,i+2) for i in range(n)],'b08a58',"head")
    for i in range(n+1):B.ball((1.10*math.cos(math.pi*i/n),-.34,t-.20+1.28*math.sin(math.pi*i/n)**.9),(.10,.08,.10),'f4e6c8',"head",2)
    [B.ball((.62*math.cos(math.pi*i/8),-.36,t-.12+.72*math.sin(math.pi*i/8)),(.11,.06,.11),'f4e6c8',"head",2) for i in range(9)]
    for i in range(7):B.ball((.55,.30,hz-.1-.30*i),(.20,.18,.20),'6a4a2c',{"chest":1-i*.1,"hips":i*.1},2)
    [B.box((0,y-.03,hz-.30-.34*i),(1.3-.2*i,.05,.12),'f4e6c8',{"chest":1-.25*i,"hips":.25*i}) for i in range(4)];B.box((0,0,z+.55),(2.12,1.12,.20),'6a4a2c',{"chest":.3,"hips":.7},b=.03)
SPEC.update(
 dama=dict(skin='f0b898',top='7a4a2c',pants='4a2a3a',shoe='7a2a34',sole='2a1a1a',tw=2.5,td=1.46,aw=.80,brow='6a2f1a',face=dict(lip='d8203a',blush='ff8a9a'),extra=ex_dama),
 yng=dict(skin='dcbf96',top='e2caa0',pants='8a6a44',shoe='5a4028',sole='4a3420',brow='4a3420',face=dict(lip='7a4c34',blush='c89c70'),extra=ex_yng))

# ---------------------------------------------------------------- серия 18: папа и папа в детстве
def pajama(B,q,c2,pocket=True):
    """пижама: полоски, пуговицы, воротник"""
    z=q["hz"];y=-q["td"]/2;zb=q["z"];hw_=1.0
    for i in range(-3,4):
        if i:B.box((i*.28,y-.012,(z+zb)/2-.05),(.085,.05,z-zb-.55),c2,{"chest":.6,"hips":.4})
    [B.ball((0,y-.05,zb+.62+.42*i),(.075,.05,.075),'ffffff',{"chest":.6,"hips":.4},1) for i in range(4)]
    for sx in(-1,1):B.box((sx*.30,y-.05,z-.10),(.52,.10,.24),c2,"chest",(0,sx*.42,0),b=.04)
    if pocket:B.box((.52,y-.05,z-.78),(.46,.07,.46),c2,"chest",b=.03)
def specs_(B,q,c='2a2f45',s=.33):
    y=-q["hd"]/2-.14;cz=q["c"].z+.12
    for sx in(-1,1):
        for i in range(16):a,b=2*math.pi*i/16,2*math.pi*(i+1)/16;B.cone((sx*.34+s*math.cos(a),y,cz+s*.92*math.sin(a)),(sx*.34+s*math.cos(b),y,cz+s*.92*math.sin(b)),.036,.036,c,"head",k=6)
        B.cone((sx*(.34+s),y,cz+.03),(sx*(q["hw"]/2+.05),.05,cz+.06),.032,.032,c,"head",k=5)
    B.cone((-.05,y,cz+.03),(.05,y,cz+.03),.036,.036,c,"head",k=5)
def ex_papa(B,q):
    hair_tufts(B,q,'5a3820',21);pajama(B,q,'dbe8fb');specs_(B,q);y=-q["hd"]/2;cz=q["c"].z;r=random.Random(3)
    for i in range(46):x=r.uniform(-.62,.62);zz=cz-.36-r.uniform(0,.34);B.box((x,y-.012,zz),(.035,.02,.05),'7a5a48',"head")          # щетина
    B.box((0,.02,q["top"]+.02),(q["hw"]*.5,q["hd"]*.4,.16),'5a3820',"head",b=.05)
def ex_kolya(B,q):
    hair_tufts(B,q,'5a3820',33);pajama(B,q,'fff0c0',False);specs_(B,q,'c8566a',.36);y=-q["hd"]/2-.17;cz=q["c"].z+.12;B.box((0,y,cz+.03),(.18,.05,.13),'ffffff',"head",(0,.2,0))   # очки на пластыре
SPEC.update(papa=dict(skin='e2a078',top='6f9fd8',pants='6f9fd8',shoe='9a5a34',sole='f0dcb8',brow='4a2c18',tw=2.12,extra=ex_papa),kolya=dict(skin='e8a87c',top='e0885a',pants='e0885a',shoe='5fa8c8',sole='ffffff',brow='4a2c18',extra=ex_kolya))
