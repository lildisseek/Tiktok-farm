"""«В этом городе» 12 «Соседний робот»: площадь двух городов, монстр и робот-телевизор, памятник, мэрия, поликлиника, стена городов в груди, тьма на горизонте → Town-E12.blend"""
import sys
sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep12")
from kit import *
from world import *
import models as M,robot as RBT,faces
SH=init("/home/claude/ep12",12);r=random.Random(12);q=random.Random(7)
hv,hn=houses();tree,pine,GRS,FLW=greens();P_up,P_dn=people()
# ================================================================ персонажи
def ex_pam(B,q_):
    t=q_["top"];hw,hd=q_["hw"],q_["hd"];y=-hd/2;cz=q_["c"].z;c='5f9480';c2='4f8370';rr=random.Random(3)
    for sx in(-1,1):
        B.box((sx*(hw/2+.05),.02,cz+.02),(.18,.62,.72),c2,"head",b=.07);B.cone((sx*.02,y-.12,cz-.18),(sx*.46,y-.07,cz-.10),.12,.03,c2,"head",k=7)
    for i in range(9):B.ball((-.52+i*.13,.05+rr.uniform(-.2,.3),t-.02),(.22,.34,.16),c2,"head",2,sm=False)
    z=q_["hz"];yb=-q_["td"]/2;B.box((0,.30,z-.02),(1.75,.75,.36),c2,"chest",b=.12)
    for sx in(-1,1):B.box((sx*.34,yb-.05,z-.62),(.42,.08,1.05),c,"chest",(0,sx*.34,0),b=.03);B.box((sx*.52,yb-.02,q_["z"]-.32),(.92,.10,1.10),c2,{"hips":.8,"chest":.2},(0,-sx*.06,0),b=.04)
    B.box((0,q_["td"]/2+.02,q_["z"]-.35),(1.9,.12,1.3),c2,{"hips":.8,"chest":.2},b=.04);B.box((0,yb-.10,z-.20),(.46,.12,.22),c,"chest",b=.05)
    for i in range(4):B.ball((0,yb-.07,z-.62-i*.30),(.07,.05,.07),'8fc0aa',{"chest":.7,"hips":.3},1)
def ex_med(B,q_):
    t=q_["top"];M.hair_tufts(B,q_,'8a3520',8,True);hw,hd=q_["hw"],q_["hd"];B.box((0,-.02,t+.10),(hw+.10,hd*.72,.42),'fdfdfb',"head",b=.10);B.box((0,-hd*.36-.05,t+.14),(.34,.04,.10),'e23b32',"head");B.box((0,-hd*.36-.05,t+.14),(.10,.04,.34),'e23b32',"head")
    y=-q_["td"]/2;z=q_["hz"]
    for sx in(-1,1):B.box((sx*.50,y-.03,z-1.2),(.90,.07,2.3),'fdfdfb',{"chest":.5,"hips":.5},b=.03)
    B.box((.52,y-.09,z-.55),(.34,.05,.11),'e23b32',"chest");B.box((.52,y-.09,z-.55),(.11,.05,.34),'e23b32',"chest");B.box((0,-hd/2-.03,q_["c"].z-.29),(.44,.04,.09),'d8263a',"head",b=.02)
def helmet(B,t,c='ffb02e'):
    B.ball((0,.0,t-.02),(.80,.80,.52),c,"head",3);B.box((0,-.10,t-.06),(1.62,1.74,.09),c,"head",b=.04);B.box((0,0,t+.30),(.22,1.20,.30),c,"head",b=.08)
def ex_rab(B,q_):
    M.hair_tufts(B,q_,'3a2a22',4,False);helmet(B,q_["top"]);y=-q_["td"]/2;z=q_["hz"]
    for sx in(-1,1):B.box((sx*.55,y-.03,z-.78),(.62,.07,1.45),'ff8a2a',{"chest":.7,"hips":.3},b=.03);B.box((sx*.55,y-.07,z-.95),(.62,.04,.16),'f4f8a0',{"chest":.7,"hips":.3})
    B.box((0,q_["td"]/2+.02,z-.78),(1.8,.07,1.45),'ff8a2a',{"chest":.7,"hips":.3},b=.03);B.cone((0,-q_["hd"]/2-.10,q_["c"].z-.16),(0,-q_["hd"]/2-.10,q_["c"].z-.15),.01,.01,'3a2a22',"head");[B.cone((sx*.02,-q_["hd"]/2-.11,q_["c"].z-.17),(sx*.36,-q_["hd"]/2-.08,q_["c"].z-.24),.10,.02,'3a2a22',"head",k=6) for sx in(-1,1)]
def ex_hol(k):
    def f(B,q_):
        t=q_["top"];hw,hd=q_["hw"],q_["hd"]
        if k==1:M.hair_tufts(B,q_,'ffffff',5,True);B.cone((0,0,t-.05),(0,0,t+.75),1.05,.06,'ffffff',"head",k=16);B.cone((0,0,t-.08),(0,0,t),1.5,1.4,'ffffff',"head",k=20)
        if k==2:
            B.ball((0,.1,t-.1),(.80,.78,.42),'ffffff',"head",3);[B.cone((sx*.66,.2,t-.2),(sx*.92,.25,t-1.7),.24,.10,'ffffff',{"head":.4,"head.lag":.6},k=8) for sx in(-1,1)];z=q_["z"];B.cone((0,0,z-1.15),(0,0,z+.35),1.55,1.0,'ffffff',"hips",k=18)
        if k==3:B.cone((0,.02,t),(0,.02,t+.08),1.0,1.0,'ffffff',"head",k=20);B.cone((0,.02,t+.06),(0,.02,t+1.0),.62,.66,'ffffff',"head",k=20)
    return f
G_='6a9f8a'
M.SPEC["pam"]=dict(skin=G_,top='5f9480',pants='4f8370',shoe='3f6e5c',sole='35604f',belt='4f8370',brow='3f6e5c',face=dict(lip='2f5a4a',blush=G_),extra=ex_pam)
M.SPEC["med"]=dict(skin='e8b08a',top='fdfdfb',pants='cfe3ea',shoe='fdfdfb',sole='d8dee2',brow='6a2a1a',extra=ex_med)
M.SPEC["rab"]=dict(skin='d99a70',top='5f7a9a',pants='4a6078',shoe='2c2622',brow='3a2a22',extra=ex_rab)
for k in(1,2,3):M.SPEC[f"hol{k}"]=dict(skin='c8f6ff',top='7fe4ff',pants='5fcaf0',shoe='a8f0ff',sole='7fe4ff',brow='2a7fa8',face=dict(lip='2a7fa8',blush='a8f0ff'),extra=ex_hol(k))
ACT=cast_all(dict(monster=M.monster,rob=RBT.robot));camera();G.cam.data.clip_end=4200;sky(("day","dawn","void"));RO=ACT["rob"][0];DR=G.E["DIM"]["rob"];SC_=G.SH
G.beat=dict(kaka=(.5,.038),say=(.540,.17),flo=(.5,.15),gang=(60/133.9,.031),sav=(60/167.9*2,.183))
def tint(o,f):
    a=o.data.color_attributes["Col"].data;n=len(a);v=np.empty(n*4,np.float32);a.foreach_get("color",v);v=v.reshape(-1,4);v[:,:3]=f(v[:,:3]);a.foreach_set("color",v.ravel())
if "pam" in ACT:
    w_=np.array(lin('cfe6da')[:3]);tint(ACT["pam"][1][1],lambda c:np.where((c.min(1)>.7)[:,None],w_,c))
    B=MB();c,c2='8f9aa8','6a7584';B.ball((0,0,.30),(.30,.52,.30),c,sub=3);B.ball((0,-.46,.66),(.20,.22,.20),c2,sub=3);B.cone((0,-.36,.38),(0,-.46,.64),.20,.15,'5fae8a',k=10,sm=True);B.cone((0,-.64,.64),(0,-.84,.60),.05,.01,'ffb02e',k=6);[B.ball((sx*.15,-.56,.70),(.05,.05,.05),'ff7a2a',sub=1) for sx in(-1,1)];B.cone((0,.40,.32),(0,1.0,.26),.17,.24,c2,k=8);[B.ball((sx*.26,.08,.32),(.10,.44,.20),c2,sub=2) for sx in(-1,1)];[B.cone((sx*.12,0,.06),(sx*.12,0,-.10),.03,.03,'ff7a5a',k=5) for sx in(-1,1)]
    o=obj(B,"Голубь","Реквизит");D_=G.E["DIM"]["human"];o.location=(0,.05,D_["hipz"]+D_["neck"]+1.16+.22);bonechild(o,ACT["pam"][0],"head");put("pig",o)
if "med" in ACT:
    B=MB();x,y0,z0=-1.34,-.42,2.62;P=lambda t:(x,y0,z0-t)                # вдоль предплечья: рука вверх — шприц вверх
    for a,b_,ra,rb,c in((-.1,2.9,.34,.34,'dff4ff'),(.35,2.3,.26,.26,'5fd08a'),(2.9,3.15,.40,.40,'8d95a3'),(3.15,4.9,.05,.01,'c4ccd6'),(-1.3,-.1,.08,.08,'8d95a3'),(-1.4,-1.28,.34,.34,'8d95a3'),(-.16,-.06,.48,.48,'8d95a3')):B.cone(P(a),P(b_),ra,rb,c,k=18)
    [B.box((x,y0-.34,z0-.5-i*.42),(.30,.05,.06),'2a5f8a') for i in range(5)];o=obj(B,"Шприц","Реквизит");bonechild(o,ACT["med"][0],"hdR");put("syr",o)
if "mayor" in ACT:
    D_=G.E["DIM"]["human"];cz=D_["hipz"]+D_["neck"]+.58+.085;B=MB()
    for sx in(-1,1):B.box((sx*.30,-.74,cz),(.50,.08,.34),'101018',b=.05,seg=3);B.box((sx*.30-.10,-.785,cz+.07),(.16,.02,.05),'5a6a8a',r=(0,.5,0));B.box((sx*.66,-.38,cz+.06),(.05,.74,.07),'101018')
    B.box((0,-.74,cz+.05),(.16,.06,.07),'101018');o=obj(B,"Тёмные очки","Реквизит");bonechild(o,ACT["mayor"][0],"head");put("shades",o)
if "hero" in ACT:
    B=MB();P=[(-.50,-.70,.36),(-.20,-1.05,.30),(-.60,-1.35,.16),(-.25,-1.75,.06),(-.65,-2.1,.05)];P2=[(-.50,-.70,.36),(-.85,-1.0,.28),(-.80,-1.45,.10),(-1.15,-1.8,.05)]
    for L in(P,P2):[B.cone(a,b,.055,.055,'ffffff',k=6,sm=True) for a,b in zip(L,L[1:])]
    [B.ball((-.5+sx*.2,-.62,.44),(.20,.10,.09),'ffffff',sub=2) for sx in(-1,1)];o=obj(B,"Шнурок","Реквизит");bonechild(o,ACT["hero"][0],"ftR");put("laces",o)
HOL=bpy.data.materials.new("Голограмма");HOL.use_nodes=True;nt=HOL.node_tree;nt.nodes.clear();N=nt.nodes.new;K=nt.links.new;o1=N("ShaderNodeOutputMaterial");mx=N("ShaderNodeMixShader");tr=N("ShaderNodeBsdfTransparent");em=N("ShaderNodeEmission");vc=N("ShaderNodeVertexColor");vc.layer_name="Col";lw_=N("ShaderNodeLayerWeight");lw_.inputs[0].default_value=.45;ma=N("ShaderNodeMath");ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=.55;ma.inputs[2].default_value=.42
K(lw_.outputs[1],ma.inputs[0]);K(ma.outputs[0],mx.inputs[0]);K(vc.outputs[0],em.inputs[0]);em.inputs[1].default_value=1.15;K(tr.outputs[0],mx.inputs[1]);K(em.outputs[0],mx.inputs[2]);K(mx.outputs[0],o1.inputs[0])
try:HOL.surface_render_method='DITHERED'
except Exception:pass
for k in(1,2,3):
    if f"hol{k}" in ACT:[(paint(o,HOL),setattr(o,"visible_shadow",False)) for o in ACT[f"hol{k}"][1]]
# ---------------------------------------------------------------- экраны и дверца
C1,Y1,R1='8ff8ff','ffe14a','ff6a5a'
TX={"off":[],"rec":[("REC",.40,-.02,'ffffff')],"play":[("ПОВТОР",.33,-.30,C1)],"s1":[("ПОИСК",.40,.10,C1),(".",.60,-.20,Y1)],"s2":[("ПОИСК",.40,.10,C1),("..",.60,-.20,Y1)],"s3":[("ПОИСК",.40,.10,C1),("...",.60,-.20,Y1)],"none":[("НЕ",.42,.20,R1),("НАЙДЕНО",.34,-.18,R1)],"err":[("ОШИБКА",.40,.10,R1),("ЭТО НЕ ТАНЕЦ",.185,-.27,'ffffff')],"again":[("ЕЩЁ",.48,.21,C1),("РАЗ?",.48,-.22,Y1)],"n0":[("4000",.68,.10,C1),("ГОРОДОВ",.32,-.32,Y1)],"n1":[("4001",.68,.10,R1),("ГОРОДОВ",.32,-.32,Y1)]}
for k in("1000","2000","3000","4000"):TX[k]=[(k,.68,.10,C1),("ТАНЦЕВ",.36,-.32,Y1)]
SCR=RBT.screens(RO,DR,TX,put,text,obj,bonechild);cz=DR["hipz"]+DR["neck"]+.97;cx=-.20
def scrshape(k,pts,c):B=MB();faces.poly(B,pts,-.713,c,1);o=obj(B,"Значок "+k,"Реквизит");bonechild(o,RO,"head");o.visible_shadow=False;SCR[k].append(o);put("scr:"+k,o)
scrshape("rec",faces.oval(cx-.50,cz-.02,.12,.12,20,1),'ff4040');scrshape("play",[(cx-.20,cz+.36),(cx-.20,cz-.10),(cx+.24,cz+.13)],Y1)
DOOR,do_=RBT.door(RO,DR,obj,bonechild,empty,text)
G.ACT["rob"]=(RO,list(ACT["rob"][1])+do_);RFACE=ACT["rob"][1][1]
# ================================================================ земля, площадь, дома
B=MB();B.box((-600,260,-.10),(1200,1500,.10),'7cc458');B.box((600,260,-.10),(1200,1500,.10),'a7a99c');put("ar",obj(B,"Земля"));B=MB()
for i in range(44):
    for j in range(31):
        x,y=-107.5+i*5,-134+j*5;B.box((x,y,-.02),(4.86,4.86,.06),q.choice(['e2d3ac','d8c79c','eadcb8','d2c096']) if x<0 else q.choice(['c2c6cc','b6bcc4','ccd0d6','aeb4bc']))
for j in range(16):B.box((0,-132+j*10,.03),(.9,6,.05),'ffffff')
put("ar",obj(B,"Площадь"))
HS=empty("Дома наши");HT=empty("Дома соседей")
def ho(par,me,x,y,rz,sc=1.,n="Дом"):o=inst(me,(x,y,0),rz,sc,n=n);o.parent=par;put("ar",o)
for i in range(12):ho(HS,hv[(i*2+1)%6],-104+i*8.6,32,0)
for i in range(9):ho(HS,hv[(i*5+2)%6],-104+i*11.6,47,0,1.35)
for i in range(7):ho(HS,hv[(i*3+4)%6],-108+i*15.5,66,0,1.8)
def panelka(k,w=15.,d=9.,h=22.,c='9aa6b4'):
    B=MB();qq=random.Random(k);B.box((0,0,h/2),(w,d,h),c,b=.05);B.box((0,0,h+.35),(w+.4,d+.4,.7),'6f7a88');fl=int((h-2)/3.0)
    for f in range(fl+1):
        B.box((0,-d/2-.02,1.4+f*3.0),(w,.06,.10),'7f8a98')
        for i in range(5):
            x=-w/2+1.5+i*(w-3)/4;z=2.9+f*3.0
            if f==0 and i==2:continue
            if z+1>h:continue
            B.box((x,-d/2-.06,z),(1.6,.12,1.6),'e4e8ec');B.box((x,-d/2-.13,z),(1.36,.10,1.36),qq.choice(['5a7290','6f88a6','4a6078','ffe6a0','7f96b0']))
            if i in(1,3) and f and qq.random()<.6:B.box((x,-d/2-.55,z-.75),(2.0,1.0,.85),qq.choice(['b8c0c8','8d99a8','c9a48a','a8b89a']),b=.04)
    B.box((0,-d/2-.5,2.0),(2.6,1.0,.2),'6f7a88');B.box((0,-d/2-.08,1.0),(1.9,.16,2.0),'5a4a3a');[B.cone((x,0,h+.7),(x,0,h+2.6),.05,.04,'5a6472',k=5) for x in(-4,3)];return mesh(B,f"Панелька{k}")
PN=[panelka(i,15,9,h,c) for i,(h,c) in enumerate(((17,'9aa6b4'),(23,'a8b0ba'),(20,'8d99a8'),(26,'b2b4b8'),(20,'a3aab0')))]
for i in range(6):ho(HT,PN[(i*2)%5],13+i*17,34,0,n="Панелька")
for i in range(6):ho(HT,PN[(i*3+1)%5],8+i*20,54,0,1.25,"Панелька")
B=MB()
for x,y,h in((26,78,62),(58,84,74),(92,76,58)):
    for i in range(8):B.cone((x,y,i*h/8),(x,y,(i+1)*h/8),3.6-.16*i,3.44-.16*i,['e6e8ea','d2463c'][i%2],k=18)
o=obj(B,"Трубы");o.parent=HT;put("ar",o)
for i in range(46):
    x=q.uniform(-150,-6);y=q.uniform(80,190) if q.random()<.6 else q.uniform(-60,24)
    if y<80 and x>-112:continue
    put("ar",inst(tree if i%3 else pine,(x,y,0),q.uniform(0,6),q.uniform(1.1,2.2),n="Дерево"))
B=MB()
for x,y,sx,sy,sz,c in((-190,300,140,60,34,'6fb84e'),(-60,360,150,60,26,'83c866'),(60,350,140,60,24,'9aa08e'),(200,300,150,70,36,'8c9384')):B.ball((x,y,-4),(sx,sy,sz),c,sub=4)
put("ar",obj(B,"Холмы"));CL_=clouds(44,(0,0),(330,520),(70,250),(8,17));put("cls",CL_);[setattr(o,"visible_shadow",False) for o in CL_]
# ================================================================ толпы
def npc(seed,mode):
    q_=random.Random(seed);B=person(seed,mode);y_=5.74;c='ffb02e' if q_.random()<.75 else 'ffffff';B.ball((0,.03,y_),(.80,.80,.46),c,sub=2);B.box((0,-.08,y_-.02),(1.6,1.72,.09),c);B.box((0,-.52,3.7),(1.98,.10,1.3),'ff8a2a');B.box((0,.52,3.7),(1.98,.10,1.3),'ff8a2a');B.box((0,-.58,3.5),(1.98,.04,.16),'f4f8a0');return mesh(B,"Рабочий")
W_up=[npc(s,1) for s in(1,4,6)]+[npc(s,3) for s in(2,7)];W_dn=[npc(s,0) for s in(3,5,8)]
CPA=empty("Толпы");nogo=lambda *C_:(lambda x,y:any(abs(x-a)<w and y0<y<y1 for a,w,y0,y1 in C_))
def cr(k,me,N,box,look,ex=None,seed=1,bounce=True):
    n0=len(GR.get(k,[]));crowd(k,me,N,box,look,bounce,seed,ex=ex,md=2.6)
    for o in GR[k][n0:]:o.parent=CPA
cr("ours",P_up,58,(-104,-9,-34,25),lambda x,y:(-55,0),nogo((-55,14,-60,26),(-30,17,-60,26)),3);cr("ours2",P_up+P_dn,16,(-46,-14,-30,25),lambda x,y:(-55,0),None,8)
cr("theirs",W_up+W_dn,58,(12,102,-32,25),lambda x,y:(55,0),nogo((55,14,-60,26)),4)
cr("both",P_up,34,(-52,-2,-34,25),lambda x,y:(0,0),nogo((-19,13,-60,40)),5);cr("both",W_up+W_dn,34,(2,52,-34,25),lambda x,y:(0,0),nogo((19,13,-60,40)),6)
cr("sqc",P_up+W_up,30,(-17,17,-79,-64),lambda x,y:(0,-120),None,7)
# ================================================================ баннер, место для монстра, леса, кран, искры
B=MB()
for sx in(-1,1):B.cone((sx*47,15,0),(sx*47,15,92),1.0,.7,'d9dde4',k=12);B.ball((sx*47,15,93),(1.8,1.8,1.8),'ffcf45',sub=2)
B.box((0,15,79),(92,.5,15),'e8463c',b=.1);B.box((0,14.7,79),(89,.4,12.4),'fffaf0');put("banner",obj(B,"Баннер"),text("ТАНЦЫ ГОРОДОВ",(0,14.4,78.6),8.6,'2a4fa8',ex=.05));garland("banner",(-47,14.5,71),(47,14.5,71),6.,41,3.6)
B=MB();x,y=55,-49
for i,(w,d_,z) in enumerate(((17,12,.5),(14.6,9.8,1.4),(12.4,7.8,2.4))):B.box((x,y,z-.0),(w,d_,1.0),['a8aeb6','bcc2ca','ccd2d8'][i],b=.05)
B.box((x,y-5.2,1.6),(11.4,.3,2.2),'ffffff',b=.04);B.box((x,y+1.4,8.2),(.3,.3,9),'8a5a34');P=[(-3.6,0),(-3.9,4.5),(-3.0,7.6),(-4.4,10.2),(-2.0,8.8),(2.0,8.8),(4.4,10.2),(3.0,7.6),(3.9,4.5),(3.6,0)];B.add([(x+a,y+1.0,2.9+b) for a,b in P]+[(x+a,y+1.25,2.9+b) for a,b in P],[tuple(range(10)),tuple(range(19,9,-1))]+[(i,i+10,(i+1)%10+10,(i+1)%10) for i in range(10)],'8a5ac8')
for sx in(-1,1):B.ball((x+sx*1.35,y+.9,2.9+6.0),(.95,.10,1.05),'ffffff',sub=3);B.ball((x+sx*1.35+.2,y+.8,2.9+5.8),(.34,.08,.40),'15131c',sub=2);B.box((x+sx*1.4,y+.85,2.9+7.35),(1.7,.10,.30),'3a2060',r=(0,-sx*.30,0))
B.box((x,y+.9,2.9+3.4),(3.6,.10,.9),'2a1040',b=.03);[B.add([(x-1.6+i*.8,y+.82,2.9+3.8),(x-.95+i*.8,y+.82,2.9+3.8),(x-1.27+i*.8,y+.82,2.9+3.15)],[(0,2,1)],'ffffff') for i in range(4)]
put("place",obj(B,"Место для монстра"),text("МЕСТО ДЛЯ МОНСТРА",(x,y-5.4,1.58),1.02,'c9302a',ex=.02))
B=MB();x0=55
for sx in(-1,1):
    for yy in(-9,9):B.cone((x0+sx*17,yy,0),(x0+sx*17,yy,62),.34,.34,'c9a45c',k=8)
    for z in(14,28,42,56):B.box((x0+sx*17,0,z),(5.4,20,.5),'a8703c',b=.04);[B.cone((x0+sx*14.5,-9,z+zz),(x0+sx*14.5,9,z+zz),.12,.12,'ffb02e',k=5) for zz in(1.6,3.0)]
    for z in range(0,56,14):B.cone((x0+sx*17,-9,z),(x0+sx*17,9,z+14),.18,.18,'8d95a3',k=6)
put("scaf",obj(B,"Леса"));[put("scaf",folk((W_up+W_dn)[i%8],x0+sx*(17+.4*(i%2)),-5+4*(i%3),z+.25,(x0,0),bool(i%2))) for i,(sx,z) in enumerate(((-1,14),(1,28),(-1,42),(1,56),(1,14),(-1,28)))]
B=MB();cx_=88
for z in range(0,92,4):
    for a,b in(((-2,-2),(2,2)),((2,-2),(-2,2))):B.cone((cx_+a[0],12+a[1],z),(cx_+b[0],12+b[1],z+4),.16,.16,'ffb02e',k=5)
for a in(-2,2):
    for b in(-2,2):B.cone((cx_+a,12+b,0),(cx_+a,12+b,94),.34,.34,'ffb02e',k=6)
B.box((cx_-20,12,95),(56,2.4,2.4),'ffb02e',b=.1);B.box((cx_+4,12,92),(7,5,5),'d9dde4',b=.2);B.box((cx_+14,12,94),(6,5,5),'8d95a3',b=.2);put("crane",obj(B,"Кран"));B=MB();B.cone((0,0,0),(0,0,34),.16,.16,'3a3f4a',k=6);B.box((0,0,-.8),(2.0,1.4,1.8),'3a3f4a',b=.2);[B.cone((1.1*cos(1.+i*.5),0,-2.6+1.1*sin(1.+i*.5)),(1.1*cos(1.5+i*.5),0,-2.6+1.1*sin(1.5+i*.5)),.24,.24,'3a3f4a',k=6) for i in range(8)];HK_=obj(B,"Крюк","Реквизит");put("crane",HK_)
q2=random.Random(5);SPK=[]
for b_ in range(4):SPK.append(pixels("sparks",[(55+q2.uniform(-1,1)*[10,9,11,6][b_],-8,[34,16,44,52][b_]+q2.uniform(-1.5,1.5)) for _ in range(6)],2.6,20+b_,['ffffff','ffe98a','ffc02e']))
# ================================================================ дорога проигравших
rx=RD[0];B=MB();B.box((rx,120,-.1),(700,460,.1),'8ccc62');B.box((rx,5,.02),(700,17,.06),'5a6070');[B.box((rx-120+i*12,-1.6,.07),(5.4,.5,.04),'f4f0e2') for i in range(22)]
for x,y,sx,sy,sz,c in((-70,150,90,40,26,'7cc05a'),(40,180,110,40,32,'6fb350'),(120,140,80,40,22,'88cc66')):B.ball((rx+x,y,-3),(sx,sy,sz),c,sub=4)
put("road",obj(B,"Дорога"));[put("road",inst(tree if i%2 else pine,(rx-80+i*9.5+q.uniform(-3,3),q.uniform(26,70),0),q.uniform(0,6),q.uniform(1.2,2.),n="Дерево")) for i in range(18)];[put("road",inst(o.data,(rx+(i-7)*34,300,70+(i*37)%90),0,q.uniform(10,17),"Небо","Облако")) for i,o in enumerate(CL_[:15])]
B=MB();sx_=rx-4.2;sy_=-9.0;[B.cone((sx_+a,sy_,0),(sx_+a,sy_,3.),.13,.13,'8d95a3',k=8) for a in(-2.2,2.2)];B.box((sx_,sy_-.1,3.2),(6.7,.2,2.6),'2a2f45',b=.05);B.box((sx_,sy_-.18,3.2),(6.4,.2,2.3),'ffffff',b=.04);put("road",obj(B,"Знак"),text("ЗАРЕЧЬЕ",(sx_,sy_-.32,3.16),1.20,'15131c',ex=.02));B=MB();B.box((sx_,sy_-.42,3.2),(6.7,.08,.32),'e23b32',r=(0,-.34,0));put("road",obj(B,"Перечёркнуто"));CNV=[];WHL=[];B=MB();B.cone((0,-.4,0),(0,.4,0),1.5,1.5,'2a2a32',k=22);B.cone((0,-.46,0),(0,.46,0),.75,.75,'c4ccd6',k=16);[B.box((0,-.48,0),(.18,.06,2.2),'8d95a3',r=(0,a,0)) for a in(0,pi/3,-pi/3)];wm=mesh(B,"Колесо")
for i in range(5):
    e=empty(f"Дом уезжает{i}");o=inst(hv[(i*2+3)%6],(0,0,2.0),0,.94,n="Дом");o.parent=e;put("road",o);B=MB();h=HP[(i*2+3)%6][1]*.94+2;B.box((0,0,1.75),(8.4,7.4,.6),'6a4526',b=.05)
    for k in range(3):B.box((q.uniform(-2.6,2.6),-3.9-.3*k*.0,h*.0+3.0),(.01,.01,.01),'6a4526')
    B.box((-1.6,-1.,h+1.1),(2.2,1.6,1.5),q.choice(['b8502e','3f7fb8','8a5ac8']),b=.1);B.box((1.4,-1.2,h+.9),(1.8,1.4,1.1),q.choice(['d9a53a','4f9f5a']),b=.1);B.cone((-2.4,-2.4,h+2.4),(2.4,-2.4,h+2.1),.5,.5,'e8705a',k=12);[B.cone((sx*2.0,-3.2,h+.4),(sx*1.2,-.6,h+3.2),.06,.06,'e9dcc0',k=5) for sx in(-1,1)];o=obj(B,"Вещи");o.parent=e;put("road",o);W=[]
    for sx in(-1,1):o=inst(wm,(sx*2.6,-3.9,1.5),0,1.,n="Колесо");o.parent=e;put("road",o);W.append(o)
    CNV.append(e);WHL.append(W)
[put("road",folk(P_dn[i%8],0,0,0,(-100,0),False)) for i in range(4)];WLK=GR["road"][-4:]
# ================================================================ площадь людей: постамент, мэрия, поликлиника
x,y=PM[0],PM[1];B=MB();B.box((x,y,.25),(7.6,6.4,.5),'9aa0a8',b=.05);B.box((x,y,.70),(6.2,5.2,.5),'aeb4bc',b=.05);B.box((x,y,1.65),(4.9,4.0,1.5),'c2c6cc',b=.06);B.box((x,y,2.42),(5.3,4.4,.16),'aeb4bc',b=.05);B.box((x,y-2.05,1.65),(3.7,.12,1.1),'6a4a2a',b=.03)
put("ped",obj(B,"Постамент"),text("СТОИТ",(x,y-2.14,1.90),.52,'ffd98a',ex=.01),text("С 1703 ГОДА",(x,y-2.14,1.42),.44,'ffd98a',ex=.01))
for sx in(-1,1):put("ped",inst(tree,(x+sx*15,y+20,0),1.,1.5,n="Дерево"))
x,y=HL[0],-77.;B=MB();B.box((x,y,8),(30,8,16),'f6e2b8',b=.06);B.box((x,y,.6),(32,10,1.2),'cfc2ae',b=.06);B.box((x,y-2,16.4),(32,12,.9),'fff8ea',b=.06);B.add([(x-15.5,y-7,16.9),(x+15.5,y-7,16.9),(x,y-7,22.4),(x-15.5,y+3,16.9),(x+15.5,y+3,16.9),(x,y+3,22.4)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],['fff8ea','fff8ea','b3553c','b3553c']);[B.box((HL[0],HL[1]+3.0-i*.0,1.2/2),(18,12,1.2),'d8cdb8',b=.05)];[B.box((HL[0],HL[1]-3.4-i*.8,.9-.3*i-.1),(19+i*.8,.9,.3),'cbbfa8',b=.03) for i in range(3)]
for i in range(6):
    a=x-13+i*5.2;B.cone((a,y-6,1.2),(a,y-6,15.6),.86,.74,'fffaf0',k=18,sm=True);B.box((a,y-6,1.45),(2.1,2.1,.5),'fff8ea',b=.05);B.box((a,y-6,15.7),(2.1,2.1,.6),'fff8ea',b=.05)
for a in(-10.4,-5.2,5.2,10.4):B.box((x+a,y-4.05,8),(2.4,.14,5.2),'fffaf0');B.box((x+a,y-4.14,8),(2.0,.12,4.8),'8fd0ea')
B.box((x,y-4.1,4.4),(4.2,.2,6.4),'8a4a34',b=.05);B.box((HL[0],HL[1]-1.,1.225),(4.4,10,.05),'c9302a');put("hall",obj(B,"Мэрия"),text("МЭРИЯ",(x,y-7.2,18.4),2.5,'c9302a',ex=.05))
bx,by=HL[0]+5.6,HL[1]+1.4;B=MB();[B.cone((bx+sx*1.7,by+.3,1.2),(bx+sx*1.5,by+.1,8.6),.13,.13,'8a5a34',k=6) for sx in(-1,1)];B.box((bx,by,6.4),(5.4,.25,5.2),'2a5a44',b=.06);B.box((bx,by-.02,6.4),(5.8,.18,5.6),'8a5a34',b=.06);B.box((bx,by-.14,6.4),(5.1,.1,4.9),'2a5a44');put("hall",obj(B,"Доска мэра"),text("ПОЛЕЗНЫХ",(bx,by-.24,8.1),.82,'ffffff',ex=.01),text("ДЕЛ",(bx,by-.24,7.15),.82,'ffffff',ex=.01));N0=text("0",(bx,by-.24,5.2),2.6,'ff8a7a',ex=.02);N1=text("1",(bx,by-.24,5.2),2.6,'8af09a',ex=.02);put("dn0",N0);put("dn1",N1)
x,y=CL[0],-76.;B=MB();B.box((x,y,9),(30,8,18),'eaf2f4',b=.06);B.box((x,y,.7),(30.4,8.4,1.4),'8fb0b8',b=.05);B.box((x,y,18.3),(31,9,.7),'8fb0b8',b=.05);B.box((x+3.4,-82.6,.6),(8.4,6.4,1.2),'c4ccd2',b=.05);[B.box((x+3.4,-86.2-i*.8,.85-.35*i),(8.4,.9,.35),'b4bcc4',b=.03) for i in range(2)]
B.box((x+3.4,y-4.1,4.4),(5.4,.2,6.6),'ffffff',b=.05);B.box((x+3.4,y-4.2,4.2),(4.4,.16,6.0),'5a8a9a',b=.03);B.box((x+3.4,-82.0,8.4),(9.2,5.4,.4),'e23b32',b=.08);[B.cone((x+3.4+sx*4,-84.2,1.2),(x+3.4+sx*4,-84.2,8.3),.18,.18,'ffffff',k=8) for sx in(-1,1)]
for a in(-11,-6.4,11.4):
    for z in(5.0,13.2):B.box((x+a,y-4.05,z),(3.0,.14,3.6),'ffffff');B.box((x+a,y-4.14,z),(2.6,.12,3.2),'9fd6ea')
for a in(1.,5.8):B.box((x+a,y-4.05,13.2),(3.0,.14,3.6),'ffffff');B.box((x+a,y-4.14,13.2),(2.6,.12,3.2),'9fd6ea')
B.box((x-2.6,y-4.2,9.2),(1.0,.2,3.2),'e23b32',m=1);B.box((x-2.6,y-4.2,9.2),(3.2,.2,1.0),'e23b32',m=1);B.box((x,-85,19.8),(20,.5,2.8),'ffffff',b=.1);put("clin",obj(B,"Поликлиника"),text("ПОЛИКЛИНИКА",(x,-85.35,19.7),1.9,'2f7f9a',ex=.04))
IVE=empty("Капельница");B=MB();[B.cone((0,0,.35),(1.1*cos(a),1.1*sin(a),.25),.07,.07,'8d95a3',k=6) for a in np.linspace(0,2*pi,6)[:-1]];[B.ball((1.1*cos(a),1.1*sin(a),.16),(.16,.16,.16),'2a2a32',sub=1) for a in np.linspace(0,2*pi,6)[:-1]];B.cone((0,0,.3),(0,0,7.0),.08,.08,'c4ccd6',k=8);B.cone((-.7,0,7.0),(.7,0,7.0),.06,.06,'c4ccd6',k=6);B.box((.55,0,6.2),(.80,.34,1.3),'cfeefa',b=.12);B.box((.55,-.02,5.95),(.70,.36,.74),'ff9ac8',b=.10);P=[(.55,0,5.55),(.62,-.1,4.6),(.2,-.3,3.6),(-.4,-.4,3.4)];[B.cone(a,b,.045,.045,'ffc0dc',k=6,sm=True) for a,b in zip(P,P[1:])];o=obj(B,"Капельница","Реквизит");o.parent=IVE;put("iv",o)
# ================================================================ внутри груди: стена городов
ix,iy=IN[0],IN[1];CW,CHH=7.2,9.0;Z0=17.35;NMS=["ЗАРЕЧЬЕ","СНЕЖНОЕ","КОТОГРАД","МАЯК","ТИХИЙ","ВЕТРЕНЫЙ","ПОЛЯНА","БЕРЁЗКИ","ОЗЁРСК","ГОРКА","ЛУГОВОЙ","ПРИЧАЛ","ГРОМОВО","РОМАШКИ","ЛЕДОВЫЙ","СВЕТЛЫЙ","КРУГЛОЕ","ДАЛЁКИЙ","МЕДВЕЖЬЕ","ЛИПКИ","ЗВОНКИЙ","ПЕСОЧНЫЙ","ДОЖДЛИВЫЙ","КРУТОЙ","ЮЖНЫЙ"];NC=[(0,0),(-1,0),(1,0),(0,1),(0,-1),(-1,1),(-1,-1),(1,-1)]+[(c,k) for k in range(-1,3) for c in(-2,2)]+[(c,2) for c in(-1,0,1)]
B=MB();B.box((ix,iy+.6,56),(17*CW+4,1.,16*CHH+10),'3a2618')
for k in range(-2,14):B.box((ix,iy-2.6,Z0+k*CHH-.28),(17*CW+2,6.0,.5),'6a4526',b=.04)
for c in range(-9,9):B.box((ix+(c+.5)*CW,iy-1.6,56),(.32,3.6,16*CHH+6),'523420')
put("in",obj(B,"Полки"));BD={};q3=random.Random(3)
def cell(B,B2,x,z,name):
    B.box((x,iy-.55,z+6.35),(5.9,.22,1.95),'2a2f45',b=.03);B.box((x,iy-.68,z+6.35),(5.6,.10,1.66),'fffdf4',m=1);B.cone((x,iy-1.2,z+8.0),(x,iy-1.2,z+7.75),.12,.55,'ffcf45',k=12);B.ball((x,iy-1.2,z+7.66),(.26,.26,.20),'fff2b0',sub=2,m=1);B2.box((x,iy-.55,z+6.35),(5.9,.22,1.95),'12131c',b=.03);B2.box((x,iy-.68,z+6.35),(5.6,.10,1.66),'1c1d28');B2.cone((x,iy-1.2,z+8.0),(x,iy-1.2,z+7.75),.12,.55,'2a2618',k=12)
    if not name:
        w=q3.uniform(2.4,4.4);B.box((x,iy-.75,z+6.35),(w,.04,.55),'2a2f45');B2.box((x,iy-.75,z+6.35),(w,.04,.55),'15161f')
HM_=[person(s,m) for s,m in((3,1),(11,3),(14,1),(17,3),(22,0))];hme=[]
for i,b_ in enumerate(HM_):b_.c=['7fe4ff' if j%3 else 'a8f0ff' for j in range(len(b_.c))];me=mesh(b_,f"Призрак{i}");me.materials.clear();me.materials.append(HOL);hme.append(me)
for k in range(-2,13):
    for c in range(-8,9):
        b=max(abs(c),abs(k)) if (c,k) not in((-1,0),(0,0),(1,0)) else {-1:"h1",0:"h2",1:"h3"}[c]
        if (c,k)==(1,1):b="new"
        BD.setdefault(b,[MB(),MB(),[]]);x,z=ix+c*CW,Z0+k*CHH;nm=NMS[NC.index((c,k))] if (c,k) in NC and NC.index((c,k))<len(NMS) else None;cell(BD[b][0],BD[b][1],x,z,nm)
        if nm:BD[b][2].append(text(nm,(x,iy-.78,z+6.33),1.12,'15131c',ex=.01))
        if isinstance(b,int):o=folk(hme[q3.randrange(5)],x,iy-3.0,z,(x,iy-100),True,.62,jump=(.3,.8),per=(12,13,16));o.visible_shadow=False;BD[b][2].append(o)
for b,(B1,B2,L) in BD.items():put(f"on{b}",obj(B1,f"Горит {b}"),*L);put(f"of{b}",obj(B2,f"Погасло {b}"))
B=MB();xn,zn=ix+CW,Z0+CHH;B.box((0,0,0),(5.9,.22,2.7),'2a2f45',b=.03);B.box((0,-.13,0),(5.6,.10,2.4),'fffdf4',m=1);NPL=empty("Новая табличка",(xn,iy-.85,zn+7.2));o=obj(B,"Новая табличка");o.parent=NPL;o.location=(0,0,-1.45);put("newp",o)
for s_,h,z,c in(("НАШ ГОРОД",1.02,-1.05,'c9302a'),("№ 4001",.80,-2.05,'15131c')):t_=text(s_,(0,-.24,z),h,c,ex=.01);t_.parent=NPL;put("newp",t_)
B=MB();B.cone((0,-.1,.0),(0,-.45,.05),.10,.16,'c4ccd6',k=10);o=obj(B,"Гвоздь");o.parent=NPL;put("newp",o);INL=lamp("in","POINT","Свет стены",(ix,iy-15,24),2600,(1,.88,.70),size=3.);INL2=lamp("in","POINT","Свет стены 2",(ix-4,iy-34,46),5200,(.72,.90,1),size=5.);NWL=lamp("newp","POINT","Свет новой",(xn-1.5,iy-8,zn+6),900,(1,.90,.74),size=1.)
# ================================================================ тьма на горизонте
DW=empty("Тьма");dcl=tintcloud("тьма",'171026','07040f',.02);q4=random.Random(9);B=MB();B.box((0,60,40),(1500,60,150),'0a0714');o=obj(B,"Стена тьмы");o.parent=DW;put("wall",o)
for i in range(120):x=q4.uniform(-560,560);z=q4.uniform(0,150)*(1-abs(x)/900);s_=q4.uniform(14,34)*(1.2-z/260);o=inst(dcl,(x,q4.uniform(6,34)-z*.06,z),q4.uniform(-.5,.5),s_,"Небо","Тучи");o.parent=DW;o.visible_shadow=False;put("wall",o)
# ================================================================ мелочи
CFL=flakes("conf","conf",60,(-15,15,-97,-62,-13,13),3,2,.42);DS=MB();[DS.ball((.9*cos(i*.63),.9*sin(i*.63),0),(.42,.42,.30),'dcc79a',sub=2) for i in range(10)];dme=mesh(DS,"Пыль");DU=[inst(dme,(0,0,0),i,1,"Реквизит","Пыль") for i in range(20)];put("dust",DU);B=MB();B.ball((0,0,0),(1,1,1),'8d95a3',sub=2);sm_=mesh(B,"Дымок");PUF=[inst(sm_,(0,0,0),0,.0001,"Реквизит","Дымок") for _ in range(9)];put("puff",PUF);DLT=light("POINT","Свет из груди",(0,0,0),1,(1,.80,.46),size=1.5);put("dlt",DLT);VLT=light("POINT","Свет экрана",(RB[0]-2,-20,54),1500,(.55,.90,1),size=3.);put("dark",VLT);noshadow("Дымок","Тучи")
# ================================================================ планы
ALL=[k for k in GR]
def bpos(x,who,b):
    a=x.pres[who];L=np.array(a["loc"],float);rz=np.radians(np.array(a["rz"],float));P=np.array([p[b][0] for p in a["poses"]],float)*(a["sc"] if np.isscalar(a["sc"]) else 1);return np.stack([L[:,0]+P[:,0]*np.cos(rz)-P[:,1]*np.sin(rz),L[:,1]+P[:,0]*np.sin(rz)+P[:,1]*np.cos(rz),L[:,2]+P[:,2]],1)
BNDS=[b for b in BD if isinstance(b,int)];BMAX=max(BNDS)
def hook(q,x):
    f0,n,fr,u,t=x.f0,x.n,x.fr,x.u,x.t;st=q["set"];D=q["dur"];nm=q["name"];g=lambda k,d=None:q.get(k) if q.get(k) is not None else d;T=q["t"]+t;ar=lambda v:np.array(v,float) if isinstance(v,(list,tuple)) else np.full(n,float(v))
    on=set()
    if st in("ar","sq") and not g("dark"):on|={"ar"}|({"cls"} if g("wall") is None else set())
    if st=="road":on|={"road"}
    if st=="in":on|={"in"}
    if g("crowd"):on|={q["crowd"]}|({"ours2"} if q["crowd"]=="ours" and nm!="Монстр следом" else set())
    for k in("banner","ped","hall","clin","iv","place","scaf","crane","sparks","shades","laces","conf","dust","puff","newp","wall","dark"):
        if g(k) is not None:on|={k}
    if "pam" in x.pres:on|={"pig"}
    if "med" in x.pres:on|={"syr"}
    for k in ALL:
        if k[:2] in("on","of") or k.startswith("scr:"):continue
        vis(GR[k],f0,k in on)
    # экран робота
    if "rob" in x.pres:
        ev=list(g("scr",((0,"face"),)))
        for k in SCR:vis(SCR[k],f0,False)
        for i,(t0,k) in enumerate(ev):
            f=f0+int(round(t0*30));vis([RFACE],f,k=="face");[vis(SCR[j],f,j==k) for j in SCR]
    else:[vis(SCR[k],f0,False) for k in SCR]
    # дверца
    dv=ar(g("door",0.));key(DOOR,"rotation_euler",2,fr,-1.95*dv);vis(GR["dlt"],f0,g("door") is not None)
    if g("door") is not None:
        C_=bpos(x,"rob","chest");key3(DLT,"location",fr,C_+np.array([2.5,-19,0]));crv(DLT.data,"energy",0,fr,2+15000*dv)
    # дома и толпа подпрыгивают
    if g("hop") is not None:
        w=np.maximum(0,t-q["hop"]);z=np.where(t<q["hop"],0,np.exp(-3.2*w)*np.abs(np.sin(w*15)));key(HS,"location",2,fr,2.4*z);key(HT,"location",2,fr,1.6*z);key(CPA,"location",2,fr,3.4*np.interp(t-.03,t,z))
    else:[key(e,"location",2,[f0],[0.]) for e in(HS,HT,CPA)]
    if g("crane") is not None:v=ar(q["crane"]);key3(HK_,"location",fr,np.stack([55+.5*np.sin(T*1.7),-1+0*t,71+9*v],1))
    if g("sparks") is not None:[pixanim(L,fr,t,[t0]*len(L),6.,.55,2.4,3+i) for i,(L,t0) in enumerate(zip(SPK,q["sparks"]))]
    if g("convoy"):
        for i,(e,W) in enumerate(zip(CNV,WHL)):
            X_=RD[0]-8+i*13.5-7.4*t;key3(e,"location",fr,np.stack([X_,7+0*t,.16*np.abs(np.sin(T*7+i*1.3))],1));key(e,"rotation_euler",1,fr,.035*np.sin(T*6+i*2));[key(o,"rotation_euler",1,fr,-7.4*t/1.5) for o in W]
        for i,o in enumerate(WLK):X_=RD[0]-1.5+i*13.5-7.4*t;key3(o,"location",fr,np.stack([X_,-1.5+0*t,.35*np.abs(np.sin(T*8+i))],1));key(o,"rotation_euler",2,[f0],[-pi/2+.2]);key(o,"rotation_euler",0,fr,.12*np.sin(T*8+i))
    if g("hall") is not None:
        h=float(q["hall"]);one=h>=1;vis([N0],f0,not one);vis([N1],f0,one)
        if 0<h<1:f=f0+int(round(h*30));vis([N0],f,False);vis([N1],f,True)
    else:vis([N0,N1],f0,False)
    if g("shades"):vis(GR["shades"],f0,False);vis(GR["shades"],f0+int(round(q["shades"]*30)),True)
    if g("iv") is not None:v=np.array(q["iv"],float);key3(IVE,"location",fr,np.stack([CL[0]+v[:,0],CL[1]+v[:,1],0*t],1));key(IVE,"rotation_euler",1,fr,.05*np.sin(T*5))
    # стена городов
    if st=="in":
        L=int(q["lit"]);hb=("h1","h2","h3")
        for b in BD:
            new=b=="new";o1=L==9 or (L==-1);vis(GR[f"on{b}"],f0,o1);vis(GR[f"of{b}"],f0,not o1)
            if new and g("newp"):vis(GR[f"of{b}"],f0,False)
            if L==-1:
                t0=(q["holoff"][hb.index(b)] if b in hb else (.16+1.25*(BMAX-(1 if new else b))/BMAX));f=f0+int(round(t0*30));vis(GR[f"on{b}"],f,False);vis(GR[f"of{b}"],f,True)
                if b in hb:vis(ACT["hol"+b[1]][1],f,False)
        k_=np.ones(n) if L==9 else (1-.86*sm(t/1.5))*np.where(t>(q["holoff"][2] if g("holoff") else 99),.0,1) if L==-1 else np.zeros(n)+.02;crv(INL.data,"energy",0,fr,2600*k_+1);crv(INL2.data,"energy",0,fr,5200*k_+1)
    if g("newp"):key(NPL,"rotation_euler",1,fr,.24*np.exp(-2.6*t)*np.cos(t*9))
    if g("wall") is not None:a,b=q["wall"];key(DW,"location",1,fr,a+(b-a)*u);key(DW,"location",0,fr,4*np.sin(T*.9));key(DW,"scale",2,fr,1+.03*np.sin(T*1.7))
    if g("conf"):flakesanim(CFL,fr,t,q["t"],6.,26.);[key(o,"location",2,fr,((j/3*26-(T)*6*(1+.12*j))%26)-0) for j,o in enumerate(CFL)]
    if g("dust"):
        x0,y0,T0,sz=q["dust"]
        for i,o in enumerate(DU):a=2*pi*i/len(DU);tt=np.maximum(0,t-T0-.015*(i%3));R_=sz*(3.4+7.*(1-np.exp(-2.8*tt)));k=np.where(t<T0,.0001,sz*(.8+1.7*np.minimum(1,tt*2.6))*np.clip(1.4-tt*.95,.0001,1));key3(o,"location",fr,np.stack([x0+R_*cos(a),y0+R_*.8*sin(a),sz*(.35+1.1*tt)],1));[key(o,"scale",j,fr,k*(1,1,.8)[j]) for j in range(3)]
    if g("puff") is not None:
        P=bpos(x,"rob","head")
        for i,o in enumerate(PUF):p=((t-q["puff"])*1.1-.11*i);w=np.clip(p,0,1);k=np.where((p>0)&(p<1),(1.2+3.6*w)*(1-w**3),.0001);key3(o,"location",fr,P+np.stack([-8-3*w+1.2*np.sin(i*2.1),5+0*t,7+17*w],1));[key(o,"scale",j,fr,k) for j in range(3)]
play(hook)
save("Town-E12",12,.5)
