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
