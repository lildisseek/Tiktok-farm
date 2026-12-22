"""«В этом городе» 06 «Ворота»: город у ворот, стена из живых кирпичей, комната, дом, праздник, луг и гора с глазом → Town-E06.blend"""
import bpy,sys,pickle,math,random,numpy as np
sys.path.insert(0,"/home/claude/ep06")
import models as M,anim_io as A,cast
from models import MB
from world import *
from mathutils import Vector,Matrix,Euler
E=pickle.load(open("/home/claude/ep06/ep.pkl","rb"));SH=E["shots"]
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def coll(n): c=bpy.data.collections.new(n);s.collection.children.link(c);return c
cT=coll("Город");cW=coll("Стена лиц");cA=coll("Актёры");cC=coll("Толпа");cP=coll("Реквизит");cR=coll("Комната");cH=coll("Дом Тимки");cF=coll("Праздник");cO=coll("Луг и гора");r=random.Random(6)
FONT=bpy.data.fonts.load("/home/claude/ep03/banner.ttf")
def text(t,loc,h,c,col,rot=(math.pi/2,0,0),name="Надпись",ex=.03,sp=.95):
    d=bpy.data.curves.new(name,"FONT");d.body=t;d.font=FONT;d.align_x='CENTER';d.align_y='CENTER';d.size=h;d.extrude=ex;d.space_line=sp
    m=bpy.data.materials.get("T"+c) or bpy.data.materials.new("T"+c);m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=M.lin(c);b.inputs["Roughness"].default_value=.7
    d.materials.append(m);o=bpy.data.objects.new(name,d);o.location=loc;o.rotation_euler=rot;col.objects.link(o);return o
def inst(me,loc,rz=0,sc=1,col=cT,n="Дом",rot=None):
    o=bpy.data.objects.new(n,me);o.location=loc;o.rotation_euler=rot or (0,0,rz);o.scale=(sc,)*3 if not isinstance(sc,tuple) else sc;col.objects.link(o);return o
def mesh(B,n): o=B.obj(n,cT);me=o.data;bpy.data.objects.remove(o);return me
# ================================================================ площадь и ворота
gate=[];G0=MB()
G0.box((0,-198,-.5),(700,404,1),'86bd5f');G0.box((0,-26,-.03),(62,60,.12),'cdb592');G0.box((0,-120,-.03),(24,140,.12),'bda88c');G0.box((54,-24,-.02),(60,50,.10),'b9a184')
for i in range(30):
    for j in range(27):
        if (i+j)%2:G0.box((-29.5+i*2.05,2-j*2.05-1.5,.034),(1.98,1.98,.01),'c2a884')
for i in range(12):
    for j in range(64):
        if (i+j)%2:G0.box((-11+i*2.0,-56-j*2.0,.034),(1.92,1.92,.01),'b09a7e')
for rr,c,z in((9.7,'efe2c6',.10),(9.3,'5a4a42',.13),(9.0,'d8bf92',.16),(4.5,'efe2c6',.165),(4.2,'c98f1c',.17),(3.9,'d8bf92',.175)):G0.cone((0,-18,0),(0,-18,z+.045),rr,rr,c,k=72)
for i in range(20):
    q=i*math.pi/10;G0.box((6.8*math.sin(q),-18+6.8*math.cos(q),.21),(.5,1.3,.012),'c98f1c',r=(0,0,-q))
gate.append(G0.obj("Площадь",cT))
W_=MB();BC=['c4946a','b5835a','cfa277','aa7850','c08c60'];H_=29
W_.box((-17.4,2,H_/2),(17.8,4,H_),'a8764c');W_.box((17.4,2,H_/2),(17.8,4,H_),'a8764c');W_.box((-56,2.36,H_/2),(60,3.28,H_),'8f6240');W_.box((56,2.36,H_/2),(60,3.28,H_),'8f6240')
for sx in(-1,1):
    for row in range(17):
        for k in range(6):
            x=9.9+k*3.1+(1.5 if row%2 else 0)
            if x<26:W_.box((sx*x,-.05+r.uniform(-.06,.06),.95+row*1.70),(2.95,.5,1.58),r.choice(BC),b=.07)
for i in range(28):       # над аркой
    x=-8.5+17*(i+.5)/28;za=13+math.sqrt(max(0,8.5**2-x*x));W_.box((x,2,(za+H_)/2),(17/28+.01,4,H_-za),'a8764c')
for row in range(12):
    for k in range(6):
        x=-7.8+k*3.1+(1.5 if row%2 else 0);z=.95+(row+7)*1.70
        if x*x+(z-13)**2>10.9**2 and abs(x)<8.8 and z<28.6:W_.box((x,-.05,z),(2.95,.5,1.58),r.choice(BC),b=.07)
for i in range(17):
    a=math.pi*(i+.5)/17;W_.box((9.35*math.cos(a),1.7,13+9.35*math.sin(a)),(1.78,5.2,2.0),['ecd0a0','d9b680'][i%2],r=(0,math.pi/2-a,0),b=.08)
for sx in(-1,1):
    for i in range(7):W_.box((sx*9.35,1.7,.95+i*1.86),(2.0,5.2,1.78),['d9b680','ecd0a0'][i%2],b=.08)
for i in range(38):
    x=-78+i*4.2
    if abs(x)>10:W_.box((x,2,H_+1.4),(2.5,4.4,2.8),BC[i%5],b=.10)
W_.box((0,2,H_+.2),(170,4.8,.5),'d9b680',b=.05)
for sx in(-1,1):          # башни
    X=sx*21.4;W_.cone((X,3.2,0),(X,3.2,39),5.6,5.2,'bd8a5e',k=14);W_.cone((X,3.2,38.6),(X,3.2,41.4),5.9,6.3,'d9b680',k=14)
    for q in range(12):
        a=q*math.pi/6;W_.box((X+5.7*math.cos(a),3.2+5.7*math.sin(a),42.2),(1.5,1.5,1.7),'c4946a',r=(0,0,a),b=.06)
    W_.cone((X,3.2,41.4),(X,3.2,55),6.6,.05,'2f5a96',k=14);W_.cone((X,3.2,54.5),(X,3.2,58),.09,.09,'5a4a42',k=5);W_.box((X+1.2,3.2,57.2),(2.3,.06,1.3),'ffcf4a')
    for z in(14,24,33):W_.box((X,-2.35,z),(1.3,.5,2.5),'ecd0a0',b=.08);W_.box((X,-2.56,z),(.85,.2,2.0),'2a2230')
    for row in range(8):
        a=-math.pi/2+r.uniform(-.9,.9);W_.box((X+5.45*math.cos(a),3.2+5.45*math.sin(a),3+row*4.4+r.uniform(-1,1)),(1.6,.5,.85),r.choice(BC),r=(0,0,a+math.pi/2),b=.05)
    # знамёна
    x=sx*13.4;W_.box((x,-.62,20),(3.4,.10,9.6),'c0262c',b=.02);W_.box((x,-.68,20),(2.9,.06,9.1),'d8343a');W_.cone((x,-.72,15.2),(x,-.72,13.7),1.9,.02,'c0262c',k=3);W_.box((x,-.7,25),(3.9,.3,.35),'ffcf4a',b=.05)
    W_.cone((x,-.74,21.3),(x,-.80,21.3),.95,.95,'ffcf4a',k=22);W_.cone((x,-.78,21.3),(x,-.84,21.3),.50,.50,'d8343a',k=18);W_.box((x,-.76,19.0),(.46,.08,3.4),'ffcf4a');W_.box((x+.55,-.76,17.9),(.9,.08,.42),'ffcf4a');W_.box((x+.55,-.76,18.8),(.7,.08,.42),'ffcf4a')
W_.box((0,1.5,31.6),(19,1.2,4.6),'5a3a22',b=.12);W_.box((0,.82,31.6),(18,.16,3.7),'fff3da',b=.05)
gate.append(W_.obj("Стена и башни",cT));gate.append(text("ВЫХОДА НЕТ",(0,.70,31.55),2.75,'b32318',cT))
FL=MB()
for sx in(-1,1):          # факелы
    X=sx*12.2;FL.cone((X,-1.0,6.2),(X,-1.7,8.6),.20,.34,'3a2a22',k=8);FL.cone((X,-1.7,8.5),(X,-1.75,9.3),.62,.80,'3a3f4a',k=9)
    for q in range(5):a=q*1.256;FL.cone((X+.25*math.cos(a),-1.75+.25*math.sin(a),9.2),(X+.12*math.cos(a),-1.75+.12*math.sin(a),11.0+.5*(q%2)),.36,.01,['ffb02e','ff7a1f','ffd860'][q%3],k=6,m=1)
gate.append(FL.obj("Факелы",cT))
def leaf(sx):
    B=MB()
    for i in range(8):
        x=.52+i*1.05;za=13+math.sqrt(max(0,8.4**2-(8.45-x)**2));B.box((sx*x,0,za/2),(1.0,.62,za-.05),['8a5a34','7a4c2a','95643c'][i%3],b=.05)
    for z in(3.2,9.4,15.4):
        w=8.2 if z<14 else 7.4;B.box((sx*(8.45-w/2),-.36,z),(w,.12,.8),'3a3f4a',b=.03);B.box((sx*(8.45-w/2),.36,z),(w,.12,.8),'3a3f4a',b=.03)
        for i in range(6):
            for y in(-.44,.44):B.ball((sx*(8.45-w+.6+i*w/6),y,z),(.17,.10,.17),'8d95a3',sub=1,sm=False)
    for i in range(14):a=i*math.pi/7;b=a+math.pi/7;B.cone((sx*(7.3+.62*math.cos(a)),-.55,8+.62*math.sin(a)),(sx*(7.3+.62*math.cos(b)),-.55,8+.62*math.sin(b)),.11,.11,'ffc83d',k=6)
    o=B.obj("Створка"+("Л" if sx>0 else "П"),cT);o.location=(-sx*8.45,2,0);return o
door=[leaf(1),leaf(-1)]
B=MB()                    # щит со счётом
for x in(-1,1):B.box((17+x*3.6,-8.7,5),(.7,.7,10),'6a4526',b=.06)
B.box((17,-9,6.6),(9.4,.5,7.4),'5a3a22',b=.12);B.box((17,-9.3,6.6),(8.6,.2,6.6),'23423a',b=.06);B.box((17,-9.2,10.8),(10,1.4,.3),'c0262c',b=.05)
gate+=[B.obj("Щит",cT),text("ПОБЕДИЛИ",(17,-9.46,8.75),1.28,'fff3da',cT),text("0",(17,-9.46,6.5),3.2,'ffcf4a',cT),text("ЗА 100 ЛЕТ",(17,-9.46,4.35),1.05,'fff3da',cT)]
# ================================================================ дома и небо
def house(wall,h=11,w=7.6,seed=0,lit=False):
    B=MB();q=random.Random(seed);tr='fff4e0';sh=q.choice(['2f7f9a','3f8f84','b3472f','4b62a8'])
    B.box((0,0,h/2),(w,7,h),wall,b=.05);B.box((0,0,.9),(w+.2,7.2,1.8),'9a8f88',b=.05);B.box((0,0,h),(w+.5,7.5,.4),tr,b=.05)
    for i in range(4):B.box((0,-3.0,h+.7+i*1.05),(w*(.92-.22*i),1.0,1.1),wall,b=.03);B.box((0,-3.05,h+1.28+i*1.05),(w*(.92-.22*i)+.3,1.2,.18),tr,b=.03)
    for x in(-1,1):B.box((x*w*.235,.4,h+1.7),(w*.62,6.4,.25),'8a4238',r=(0,x*.72,0))
    B.box((0,-3.55,h+1.5),(1.3,.12,1.4),'ffeeb0',m=1 if lit else 0);fl=int((h-2)/3.1)
    for f in range(fl):
        z=3.6+f*3.1
        for x in(-w*.29,0,w*.29):
            on=lit and q.random()<.62
            B.box((x,-3.54,z),(1.35,.14,1.95),tr);B.box((x,-3.62,z),(1.08,.1,1.65),'ffd884' if on else('35507e' if lit else q.choice(['bfe3f2','ffeeb0','bfe3f2'])),m=1 if on else 0);B.box((x,-3.68,z),(.08,.06,1.65),tr);B.box((x,-3.68,z+.2),(1.08,.06,.08),tr);B.box((x,-3.7,z-1.08),(1.6,.4,.16),tr)
            for sx in(-1,1):B.box((x+sx*.86,-3.58,z),(.36,.1,1.9),sh)
    B.box((0,-3.58,1.2),(1.5,.16,2.4),q.choice(['b3472f','2f5f8a','5a3a2a']),b=.04);B.box((0,-3.95,2.7),(2.2,.9,.16),sh,r=(.2,0,0));return B
HP=[('e98a63',10.5),('f2c46b',12),('8fb8c9',9.5),('d9736a',11.5),('b8cf8a',10),('f0a58a',12.5)]
hv=[mesh(house(w,h,seed=i),f"Дом{i}") for i,(w,h) in enumerate(HP)];hn=[mesh(house(w,h,seed=i,lit=True),f"ДомН{i}") for i,(w,h) in enumerate(HP)]
hday=[];hnig=[]
def hpair(i,loc,rz,sc=1.):hday.append(inst(hv[i%6],loc,rz,sc));hnig.append(inst(hn[i%6],loc,rz,sc))
for x in(-1,1):
    for j in range(17):hpair(j*2+(x>0)*3+j//3,(x*16.2,-50-j*8.2,0),x*math.pi/2,1+.12*((j*7)%3-1))
for x in(-1,1):
    for j in range(8):hpair(j+2*(x>0),(x*(24.5+j*8.6),-58,0),math.pi,1.05)
for j in range(5):hpair(j,(-35,-46+j*8.4,0),-math.pi/2,1.05)
for x in(-1,1):
    for k_ in range(1,4):
        for j in range(12):
            if r.random()<.9:hpair(r.randrange(6),(x*(26+k_*14)+r.uniform(-1,1),-72-j*10.5+r.uniform(-1,1),0),r.choice([0,math.pi,math.pi/2]),r.uniform(.9,1.2))
tw=[]
for i,(c,g) in enumerate([('e8d5b0','4f7fb8'),('9db7d8','2f5a96'),('f0dcc0','5a8fc0'),('b7c4dc','3a6aa8')]):
    B=MB();h=46+8*i;B.box((0,0,h/2),(13,11,h),c);B.box((0,0,h+.6),(13.6,11.6,1.2),'d8cdbb')
    for z in range(3,h-2,3):
        for x in range(5):B.box((-5+x*2.5,-5.55,z),(1.7,.1,1.8),r.choice([g,g,'9fd0ea']))
    tw.append(mesh(B,f"Башня{i}"))
for i in range(14):gate.append(inst(tw[r.randrange(4)],(-130+i*20,-205,0),math.pi,r.uniform(.6,.9),n="Высотка"))
B=MB()
for i in range(6):B.ball((r.uniform(-2.4,2.4),r.uniform(-1,1),r.uniform(-.5,1.2)),(r.uniform(1.6,2.6),1.5,r.uniform(1.2,1.9)),'ffffff',sub=3)
for x in range(-3,4):B.ball((x*1.25,0,-.6),(1.4,1.3,.9),'ffffff',sub=3)
cl=mesh(B,"Облако");mcl=bpy.data.materials.new("Облако");mcl.use_nodes=True;b_=mcl.node_tree.nodes["Principled BSDF"];b_.inputs["Base Color"].default_value=(1,1,1,1);b_.inputs["Roughness"].default_value=1;b_.inputs["Emission Color"].default_value=(.75,.87,1,1);b_.inputs["Emission Strength"].default_value=.35;cl.materials.clear();cl.materials.append(mcl)
clouds=[]
for i in range(40):
    an=r.uniform(-math.pi,math.pi);R_=r.uniform(230,340);clouds.append(inst(cl,(math.sin(an)*R_,40+math.cos(an)*R_,r.uniform(60,170)),-an+r.uniform(-.4,.4),r.uniform(6,12),n="Облако"))
B=MB();B.cone((0,0,0),(0,0,2.6),.35,.25,'7a5236',k=7)
for p,d_ in(((0,0,4),(1.9,1.8,1.7)),((.9,.2,3.4),(1.2,1.2,1.1)),((-.9,-.2,3.5),(1.3,1.2,1.2))):B.ball(p,d_,r.choice(['63b04a','7cc458','55a046']),sub=2,sm=False)
tree=mesh(B,"Дерево");B=MB();B.cone((0,0,0),(0,0,1.4),.3,.25,'6a4526',k=6)
for i,(z,rr) in enumerate(((1.0,1.7),(2.4,1.35),(3.7,.95))):B.cone((0,0,z),(0,0,z+2.1),rr,.03,['2f7a3e','3a8c48','4a9c54'][i],k=8)
pine=mesh(B,"Ель")
for x in(-1,1):
    for j in range(5):gate.append(inst(tree,(x*(24+j*.3),-10-j*6.5,0) if x<0 else (x*(27+j*13),-45,0),j,1.1,n="Дерево"))
fc_=['e8463c','ffcf4a','3f8fd8','fff6e8'];garl=[]
for k in range(12):       # гирлянды с флажками и лампами поперёк улицы: рядами, ближние к камере прячем
    GL=MB();y=-37.5-k*7.5;zt=11.5+(k%2)*.8;w=11.6
    for i in range(27):
        t=i/26;x=-w+2*w*t;z=zt-3.0*4*t*(1-t)
        if i%2:GL.add([(x-.42,y,z),(x+.42,y,z),(x,y,z-.95)],[(0,1,2)],fc_[(i//2+k)%4])
        else:GL.ball((x,y,z-.12),(.16,.16,.19),'ffe9a8',sub=1,m=1)
    for i in range(13):t=i/13;t2=(i+1)/13;GL.cone((-w+2*w*t,y,zt-12*t*(1-t)),(-w+2*w*t2,y,zt-12*t2*(1-t2)),.03,.03,'4a4038',k=4)
    if k%2==0:
        for x in(-1,1):GL.cone((x*11.6,y,0),(x*11.6,y,12.6),.17,.12,'4a4038',k=6)
    garl.append((y,GL.obj("Гирлянда",cT)))
LM=MB();lampp=[(x*10.6,y,0) for x in(-1,1) for y in(-26,-38,-52,-68)]
for x,y,_ in lampp:
    LM.cone((x,y,0),(x,y,5.6),.16,.11,'3a3f4a',k=7);LM.box((x,y,6.0),(.75,.75,.95),'ffe08a',m=1,b=.05);LM.cone((x,y,6.45),(x,y,7.0),.62,.03,'3a3f4a',k=4)
gate.append(LM.obj("Фонари",cT))
# ================================================================ стена лиц
MOOD=dict(ok=['ok','ok','sad','side','ok','side'],happy=['happy'],scared=['scared']);BM={}
for md in("ok","sad","side","happy","scared"):
    for k in range(10):BM[md,k]=mesh(cast.brick(k,md),f"Кирпич {md}{k}")
walls={m:[] for m in MOOD};left=[];hole={v for v in SLOT.values()};rr=random.Random(12)
for row in range(NR):
    for c in range(NC):
        x,z=bp(row,c);k=rr.randrange(10);u=rr.random();dy=rr.uniform(-.07,.07)
        if (row,c) not in hole:
            for m,L in MOOD.items():walls[m].append(inst(BM[L[int(u*len(L))],k],(x,dy,z),0,1,cW,"Кирпич"))
        left.append(inst(BM[MOOD["ok"][int(u*6)],(k+3)%10],(-x,dy,z),0,1,cW,"Кирпич"))
        if (row,c) in hole:continue
slotb={n:cast.brick(4,"scared",sp=None if n=="local" else n).obj("Кирпич "+n,cW) for n in SLOT}
for n,o in slotb.items():x,z=bp(*SLOT[n]);o.location=(x,0,z)
for n,(tx,c) in dict(mayor=("МЭР",'ffcf4a'),mayor2=("ДВОЙНИК",'ffcf4a')).items():
    x,z=bp(*SLOT[n]);B=MB();B.box((0,-.98,-1.02),(1.9 if n=="mayor" else 2.5,.10,.46),'5a3a22',b=.04);o=B.obj("Табличка "+n,cW);t=text(tx,(0,-1.05,-1.02),.34,c,cW,ex=.01);o.parent=slotb[n];t.parent=slotb[n];slotb[n+"_"]=[o,t]
# стремянка и фонарь
WX=bp(4,9)[0];lx,ly=WX+1.2,-3.0;B=MB()
for sx in(-1,1):B.cone((lx+sx*.95,-5.2,0),(lx+sx*.95,-.95,25),.13,.13,'b98a4a',k=6)
for i in range(24):t=(i+.6)/25;B.cone((lx-.95,-5.2+4.25*t,25*t),(lx+.95,-5.2+4.25*t,25*t),.10,.10,'d0a05a',k=6)
ladder=[B.obj("Лестница",cP)]
# ================================================================ комната братьев
room=[];B=MB();X=RX
for i in range(18):B.box((X-8.5+i,.5,-.1),(.97,20,.2),['b0713e','a3663a','bb7d48'][i%3])
B.box((X,8.2,5),(17.4,.4,10),'e6bf84');[B.box((X+sx*8.7,.5,5),(.4,20,10),'dcb378') for sx in(-1,1)]
for i in range(6):B.box((X,8.2,10.4+i*.9),(17.4-2.7*(i+.5),.4,.92),'e6bf84')
for sx in(-1,1):B.box((X+sx*4.4,.5,12.7),(10.6,20,.3),'8a5a34',r=(0,sx*.56,0))
for k in range(4):
    for sx in(-1,1):B.box((X+sx*4.35,-7+k*5,12.35),(10.4,.5,.5),'6a4224',r=(0,sx*.56,0),b=.05)
for i in range(60):
    x=r.uniform(-8,8);z=r.uniform(1.8,13);
    if z<10+(8.7-abs(x))*.6:B.box((X+x,7.98,z),(.24,.04,.24),'f6dba0',r=(0,.785,0))
B.box((X,7.9,.4),(17.2,.2,.8),'8a5a34')
for rr_,c in((4.4,'d8343a'),(3.7,'fff3da'),(3.0,'2f6fc0'),(2.3,'fff3da'),(1.6,'d8343a')):B.cone((X+2.2,1.2,0),(X+2.2,1.2,.05+.012*(4.6-rr_)),rr_,rr_,c,k=48)
bx,by=X-4.6,3.6           # кровать
for sx in(-1,1):
    for yy in(-1,1):B.box((bx+sx*2.9,by+yy*3.6,1.5),(.5,.5,3.0 if yy<0 else 4.6),'8a5228',b=.06)
B.box((bx,by,.95),(5.8,7.2,.5),'9c6234',b=.05);B.box((bx,by+3.6,2.7),(5.4,.3,2.6),'a86c3a',b=.05);B.box((bx,by-3.6,1.7),(5.4,.3,1.4),'a86c3a',b=.05);B.box((bx,by,1.42),(5.3,6.9,.62),'fbf4e6',b=.12);B.box((bx,by+2.5,1.92),(3.2,1.5,.5),'ffffff',b=.20)
B.ball((bx,by+2.45,2.16),(.62,.42,.10),'e2dccf',sub=2)
sx_=X+6.4;B.box((sx_,7.4,5.2),(3.2,1.1,.18),'8a5228');B.box((sx_,7.4,7.4),(3.2,1.1,.18),'8a5228')     # полки
for i in range(8):B.box((sx_-1.3+i*.34,7.35,5.85+.1*(i%3)),(.27,.8,1.1+.2*(i%3)),['d8343a','2f6fc0','ffcf4a','3f8f4a','8f5ac0'][i%5])
B.box((sx_-.5,7.3,8.0),(.7,.5,.9),'5a6a80',b=.06);B.box((sx_-.5,7.3,8.72),(.56,.46,.46),'7d8ea6',b=.05);B.ball((sx_+.7,7.3,7.95),(.5,.5,.5),'ff8a3a',sub=2)
B.box((X+1.6,7.95,8.4),(3.2,.14,2.5),'8a5228',b=.05);B.box((X+1.6,7.86,8.4),(2.8,.05,2.1),'9fd8ee')
for dx,c,sk,hr in((-.62,'22b5a8','d99468','6b3a22'),(.62,'ffb52e','e8a87c','2f6fd6')):B.box((X+1.6+dx,7.82,7.95),(1.0,.05,.95),c);B.box((X+1.6+dx,7.79,8.72),(.72,.05,.66),sk);B.box((X+1.6+dx,7.76,9.08),(.78,.05,.22),hr);[B.box((X+1.6+dx+e_*.17,7.755,8.78),(.10,.02,.14),'1a1420') for e_ in(-1,1)];B.box((X+1.6+dx,7.755,8.52),(.30,.02,.07),'7a2430')
B.box((X+7.0,3.4,1.0),(2.0,2.0,2.0),'9c6234',b=.06);B.cone((X+7.0,3.4,2.0),(X+7.0,3.4,3.4),.14,.10,'c98f1c',k=8);B.cone((X+7.0,3.4,3.2),(X+7.0,3.4,4.6),1.0,.62,'ffe6a0',k=16,m=1)
for i in range(26):       # лампочки по скату
    t=i/25;x=-8+16*t;B.ball((X+x,7.5,10.0+(8-abs(x))*.60-.25*(i%2)),(.15,.15,.18),['ffe9a8','ffd070'][i%2],sub=1,m=1)
B.box((X-1.4,7.9,6.6),(.01,.01,.01),'ffffff')
room.append(B.obj("Комната",cR))
Q=MB();n_=7                # лоскутное одеяло, ось у дальнего края
for i in range(n_):
    for j in range(8):Q.box((-2.65+(i+.5)*5.3/n_,-(j+.5)*.78,.10+.05*math.sin(i*1.7+j)),(5.3/n_+.02,.80,.22),['d8343a','f6e7c8','2f6fc0','f6e7c8','ffcf4a','f6e7c8','3f8f4a'][(i*2+j*3)%7],b=.05)
quilt=Q.obj("Одеяло",cR);quilt.location=(bx,by+2.6,1.76);room.append(quilt)
# ================================================================ дом Тимки (ночь)
hset=[];B=MB();X=HX;wl='5f7fb8';tr='fff4e0'
B.box((X,3.5,7.5),(13,7,15),wl,b=.05);B.box((X,3.5,1),(13.3,7.3,2),'8a8088')
for i in range(5):B.box((X,-.1,15.6+i*1.25),(13*(.92-.19*i),1.2,1.3),wl,b=.03);B.box((X,-.18,16.3+i*1.25),(13*(.92-.19*i)+.35,1.4,.22),tr,b=.03)
B.box((X,-.06,12.4),(4.2,.2,4.0),tr,b=.05);B.box((X,-.14,12.4),(3.6,.16,3.4),'ffd884',m=1);B.box((X,-.6,10.35),(4.8,1.3,.3),tr,b=.04)
for sx in(-1,1):B.box((X+sx*2.75,-.75,12.4),(.18,1.7,3.6),'e8604a',r=(0,0,sx*.5),b=.03)
for x in(-4.2,4.2):
    for z in(5.2,11.6):B.box((X+x,-.05,z),(2.0,.16,2.6),tr);B.box((X+x,-.12,z),(1.6,.12,2.2),'2c4068');B.box((X+x,-.2,z),(.1,.06,2.2),tr);B.box((X+x,-.4,z-1.4),(2.3,.8,.2),tr)
B.box((X-1.2,-.1,2.0),(2.3,.25,4.0),'b3472f',b=.05)
for i in range(10):        # верёвка из простыней
    z0=10.3-i*.92;xx=X+.18*math.sin(i*1.3);x1=X+.18*math.sin((i+1)*1.3);B.cone((xx,-1.45,z0),(x1,-1.45,z0-.92),.23,.23,['f6efe0','d8343a','6fa0d8'][i%3],k=7);B.ball((x1,-1.45,z0-.92),(.34,.34,.27),['f6efe0','d8343a','6fa0d8'][i%3],sub=1,sm=False)
B.box((X,-22,.0),(110,46,.1),'8f8478')
for i in range(26):
    for j in range(16):
        if (i+j)%2:B.box((X-32+i*2.5,-1-j*2.5,.055),(2.42,2.42,.01),'857a6e')
hset.append(B.obj("Дом Тимки",cH))
for i in range(4):
    for x in(-1,1):hset.append(inst(hn[(i*2+(x>0))%6],(X+x*(11.5+i*8.6),3.4,0),0,1.12,cH))
for i,x in enumerate((-9,-6.6,7.5,10)):hset.append(inst(tree,(X+x,-3.6-.8*(i%2),0),i,.62,cH))
# ================================================================ праздник в мечтах
party=[];B=MB();X=PX
for i in range(28):
    a=2*math.pi*i/28;b=2*math.pi*(i+1)/28;R_=60;B.add([(X,14,9),(X+R_*math.cos(a),14,9+R_*math.sin(a)),(X+R_*math.cos(b),14,9+R_*math.sin(b))],[(0,2,1)],['ffb52e','ff8f1f'][i%2],m=0)
B.box((X,-2,-.1),(70,40,.2),'d9964e');B.box((X,12.6,24.6),(17,.5,4.6),'c0262c',b=.12);B.box((X,12.3,24.6),(16.2,.2,3.9),'d8343a',b=.05)
for i in range(24):
    x=r.choice([-1,1])*r.uniform(7.5,14);z=r.uniform(8,17);c=r.choice(['e8463c','3f8fd8','ffe14a','4fb56a','c86ad8']);B.ball((X+x,r.uniform(6,11),z),(1.1,1.1,1.32),c,sub=3);B.cone((X+x,8,z-1.3),(X+x*.9,8,z-6),.03,.03,'fff3da',k=4)
party+= [B.obj("Праздник",cF),text("ДЕНЬ 3",(X,12.12,24.6),2.9,'fff3da',cF)]
conf=[]
for k in range(3):
    B=MB();q=random.Random(k)
    for i in range(110):
        p=(q.uniform(-10,10),q.uniform(-6,9),q.uniform(-14,14));B.box(p,(.34,.05,.24),q.choice(['e8463c','3f8fd8','ffe14a','4fb56a','ffffff','c86ad8']),r=(q.uniform(0,3),q.uniform(0,3),q.uniform(0,3)))
    o=B.obj(f"Конфетти{k}",cF);o.location=(X,0,12);conf.append(o);party.append(o)
# ================================================================ луг и гора
out=[];B=MB();B.box((0,304,-.55),(900,600,1),'74b14a');B.box((0,13,-.03),(11,19,.10),'b98a58')
for i in range(9):B.box((r.uniform(-.8,.8),22+i*1.4,-.02),(6.4-.35*i,1.7,.10),'a87a4c',r=(0,0,r.uniform(-.2,.2)))
for rr_,c,z in((7.4,'6a4426',.06),(6.7,'7d5230',.10),(5.6,'6f482a',.13),(4.4,'82582f',.15),(3.1,'6f482a',.17),(1.9,'855a34',.18)):B.cone((0,38,-.1),(0,38,z),rr_,rr_*.985,c,k=40)
for i in range(110):
    a=i*.42;R_=.9+i*.052;B.box((R_*math.cos(a),38+R_*math.sin(a),.17),(.85,.34,.16),r.choice(['8f6238','5f3d22','9a6c40']),r=(0,r.uniform(-.1,.1),a+math.pi/2),b=.05)
out.append(B.obj("Луг",cO))
Hc=Vector((0,165,-4));Hr=Vector((125,80,86));N1,N2=96,44;q=random.Random(3)
def hpt(a,e,k=1.):return Vector((Hc.x+Hr.x*math.cos(e)*math.sin(a)*k,Hc.y-Hr.y*math.cos(e)*math.cos(a)*k,Hc.z+Hr.z*math.sin(e)*k))
GR=['5f9f45','69aa4c','579640','72b455']
def hillmesh(name,eyed):
    q=random.Random(3);v=[];f=[];cc=[]
    for j in range(N2+1):
        e=j/N2*math.pi/2
        for i in range(N1):
            a=2*math.pi*i/N1;k=1+.030*math.sin(5*a+3*e)+.022*math.sin(11*a-7*e)+.012*q.uniform(-1,1);p=hpt(a,e,k);de=(Vector((p.x,p.y,p.z))-Vector(EYE)).length
            if eyed and de<19:p=p+Vector((0,7.0*(1-de/19),0))
            v.append(tuple(p))
    for j in range(N2):
        for i in range(N1):
            i2=(i+1)%N1;f.append((j*N1+i,j*N1+i2,(j+1)*N1+i2,(j+1)*N1+i));p=Vector(v[j*N1+i]);cc.append(q.choice(GR) if not eyed or (p-Vector(EYE)).length>12.5 else q.choice(['7a5632','6a4a2a','86603a']))
    B=MB();B.add(v,f,cc);return B.obj(name,cO)
hill=hillmesh("Гора с глазом",True);hill0=hillmesh("Гора",False)
trees=[];plain=[hill0]
for i in range(620):
    a=q.uniform(-1.45,1.45);e=q.uniform(.03,1.35);p=hpt(a,e,1.005);d_=(p-Vector(EYE)).length
    (plain if d_<18.5 else trees).append(inst(pine if q.random()<.7 else tree,tuple(p),q.uniform(0,6),q.uniform(.75,1.5),cO,"Дерево"))
for i in range(26):       # чаща, которая прячет глаз
    a=q.uniform(-.13,.13);e=q.uniform(.34,.60);plain.append(inst(pine if q.random()<.6 else tree,tuple(hpt(a,e,1.005)),q.uniform(0,6),q.uniform(1.1,1.8),cO,"Дерево"))
out+=trees
EB=MB();EB.ball((0,0,0),(ER,ER,ER),'fbf7ea',sub=5)
q2=random.Random(5)
for i in range(16):       # прожилки
    a=q2.uniform(0,6.283);P_=[]
    for k in range(7):
        t=.60+k*.085;b=a+.10*math.sin(k*2+i);yy=-math.cos(t);P_.append(Vector((math.sin(t)*math.cos(b),yy,math.sin(t)*math.sin(b)))*ER*1.004)
    for k in range(6):EB.cone(P_[k],P_[k+1],.05+.018*k,.07+.018*k,'d86a5a',k=5)
ball=EB.obj("Глаз",cO);ball.location=EYE
IR=MB();IR.ball((0,-ER*.925,0),(5.3,1.35,5.3),'12463c',sub=4);IR.ball((0,-ER*.945,0),(4.8,1.42,4.8),'2fae8c',sub=4)
for i in range(34):
    a=i*2*math.pi/34;p0,p1=2.0,4.4;yy=-ER*.945-1.42*math.sqrt(1-(3.2/4.8)**2)-.03;IR.cone((p0*math.cos(a),-ER*.945-1.30,p0*math.sin(a)),(p1*math.cos(a),-ER*.945-.60,p1*math.sin(a)),.13,.04,['8ff0c8','ffe27a','1c7a62'][i%3],k=5)
iris=IR.obj("Радужка",cO);iris.parent=ball
PU=MB();PU.ball((0,0,0),(2.35,.40,3.0),'050a0c',sub=4);pup=PU.obj("Зрачок",cO);pup.parent=ball;pup.location=(0,-ER*.945-1.18,0)
HL=MB();HL.ball((-1.7,-ER*.945-1.50,2.1),(.75,.20,.75),'ffffff',sub=3,m=1);HL.ball((1.5,-ER*.945-1.48,-1.7),(.32,.12,.32),'ffffff',sub=2,m=1);hl=HL.obj("Блик",cO);hl.parent=ball
def lid(up):
    B=MB();R0=ER+1.95;n1,n2=40,16;v=[];f=[];cc=[];q=random.Random(up+9)
    for j in range(n2+1):
        e=j/n2*math.pi/2
        for i in range(n1+1):
            a=math.pi*(i/n1)*1.10-math.pi*.05;k=1+.018*q.uniform(-1,1)
            v.append((R0*math.cos(e)*math.cos(a)*k,-R0*math.cos(e)*math.sin(a)*k,(1 if up else -1)*R0*math.sin(e)*k))
    for j in range(n2):
        for i in range(n1):o=j*(n1+1)+i;w=(o,o+1,o+n1+2,o+n1+1);f.append(w if not up else w[::-1]);cc.append(q.choice(['6a4a2a','7a5632']) if j<2 else q.choice(GR))
    B.add(v,f,cc)
    for i in range(46):   # кромка земли
        a=math.pi*(i+.5)/46;B.box((R0*math.cos(a),-R0*math.sin(a),0),(.95,.95,.80),q.choice(['5a3d22','6a4a2a','4c3219']),r=(0,0,a),b=.12)
    o=B.obj("Веко"+("В" if up else "Н"),cO);o.location=EYE;L=[o]
    for i in range(15 if up else 9):     # ресницы-ёлки
        a=math.pi*(.12+.76*(i/(14 if up else 8)));t=inst(pine,(R0*1.02*math.cos(a),-R0*1.02*math.sin(a),.3 if up else -.4),0,(.62,.62,.95) if up else (.4,.4,.5),cO,"Ресница",rot=(1.05+.0*a if up else 2.2,0,a-math.pi/2 if 0 else math.pi/2-a if 0 else (math.pi/2-a)*-1));t.parent=o;L.append(t)
    return L
lidU,lidD=lid(1),lid(0);rim=MB();rq=random.Random(44);e0=math.asin((EYE[2]-Hc.z)/Hr.z);bush=[]      # рваный край земли там, где веки входят в гору
def onhill(th,dist):
    t=.02
    while t<.6:
        p=hpt(t*math.cos(th)*.62,e0+t*math.sin(th),1.004)
        if (p-Vector(EYE)).length>=dist:return p
        t+=.004
    return p
for i in range(96):
    th=2*math.pi*(i+rq.uniform(-.3,.3))/96;p=onhill(th,13.1+rq.uniform(-.5,.7));sz=rq.uniform(1.3,2.6);rim.box(tuple(p+Vector((0,-.2,0))),(sz,sz*.9,sz*rq.uniform(.6,1.)),rq.choice(['5a3d22','6a4a2a','4c3219','7a5632','8d8478']),r=(rq.uniform(-.6,.6),rq.uniform(0,3),rq.uniform(-.6,.6)),b=.18)
for i in range(70):
    th=2*math.pi*rq.random();p=onhill(th,14.6+rq.uniform(0,4.));bush.append(inst(rq.choice([tree,pine,tree]),tuple(p-Vector((0,0,.8))),rq.uniform(0,6),rq.uniform(.7,1.25),cO,"Куст"))
eye=[hill,ball,iris,pup,hl,rim.obj("Край",cO)]+bush+lidU+lidD
GRS=[]
for k in range(3):
    B=MB();q=random.Random(k+30)
    for i in range(16):
        x,y=q.uniform(-.8,.8),q.uniform(-.8,.8);h=q.uniform(.7,1.7);B.cone((x,y,0),(x+q.uniform(-.35,.35),y+q.uniform(-.3,.3),h),.10,.005,q.choice(['5fa83c','6fbb48','4f9434','82c858']),k=4)
    GRS.append(mesh(B,f"Трава{k}"))
FLW=[]
for c in('e8463c','ffd23c','ffffff','ff8ac0'):
    B=MB();B.cone((0,0,0),(0,0,1.25),.05,.04,'4f9434',k=5)
    for i in range(6):a=i*math.pi/3;B.ball((.26*math.cos(a),.26*math.sin(a),1.3),(.22,.22,.08),c,sub=1)
    B.ball((0,0,1.36),(.17,.17,.10),'ffb02e' if c!='ffd23c' else 'b8641c',sub=1);FLW.append(mesh(B,"Цветок"))
gq=random.Random(21)
for i in range(1500):
    x,y=gq.uniform(-34,34),gq.uniform(6,82)
    if (x*x+(y-38)**2)<7.9**2 or (abs(x)<5.6 and y<23) or (abs(x)<3.4 and y<33):continue
    out.append(inst(GRS[gq.randrange(3)],(x,y,0),gq.uniform(0,6),gq.uniform(.7,1.25),cO,"Трава"))
for i in range(190):
    x,y=gq.uniform(-26,26),gq.uniform(8,66)
    if (x*x+(y-38)**2)<8.3**2 or (abs(x)<6 and y<33):continue
    out.append(inst(FLW[gq.randrange(4)],(x,y,0),gq.uniform(0,6),gq.uniform(.8,1.3),cO,"Цветок"))
RK=[]
for i in range(26):
    B=MB();B.ball((0,0,0),(gq.uniform(.4,1.2),)*3,gq.choice(['6a4a2a','7a5632','8d8478']),sub=1,sm=False);o=B.obj("Камень",cO);RK.append(o);a=gq.uniform(-1.3,1.3);o["p"]=(EYE[0]+12.5*math.sin(a),EYE[1]-9-gq.uniform(0,3),EYE[2]+gq.choice([-1,1,1])*gq.uniform(1,10));o["d"]=gq.uniform(0,.5)
# ================================================================ толпа
def person(seed,mode):
    q=random.Random(seed);B=MB();sk=q.choice(['e8b08a','d99a70','b9764a','8a5636']);t=q.choice(['e0483e','3d6fc0','f2c14b','4f9f5a','8f5ac0','f08a4a','f6f0e6','30b0a8']);p=q.choice(['27375e','3a3a44','5a4636','6a2f3a']);hr=q.choice(['2c1c14','17110f','7a4a2c','d8a850','d6d8de','b3472f'])
    for x in(-1,1):B.box((x*.49,0,1.3),(.94,.96,2.4),p,b=.06);B.box((x*.49,-.1,.14),(.98,1.2,.28),'26242c')
    B.box((0,0,3.5),(1.96,1.0,2.05),t,b=.08);B.box((0,0,5.12),(1.25,1.2,1.14),sk,b=.14);B.box((0,.06,5.66),(1.36,1.28,.42),hr,b=.1);B.box((0,.6,5.2),(1.3,.2,.8),hr)
    if seed%4==0:B.box((0,-.6,5.75),(1.1,.6,.09),t)
    for x in(-1,1):B.box((x*.29,-.61,5.16),(.24,.05,.28),'ffffff');B.box((x*.29,-.64,5.14),(.12,.05,.16),'15131c')
    B.box((0,-.61,4.82),(.26,.05,.18 if mode else .07),'4a1a20')
    for x in(-1,1):
        if mode==1 or(mode==3 and x<0): e=(x*1.55,-.1,5.9);a=(x*1.3,0,4.3)
        else: e=(x*1.45,-.1,2.45);a=(x*1.32,0,4.4)
        a,e=Vector(a),Vector(e);u=(e-a);rot=u.to_track_quat('Z','Y').to_euler();B.box(tuple(a+u*.36),(.66,.7,u.length*.78),t,r=rot,b=.05);B.box(tuple(a+u*.86),(.62,.66,u.length*.30),sk,r=rot,b=.05)
    return B
P_up=[mesh(person(k+10*m,m),"Житель") for m in(1,3) for k in range(8)];P_dn=[mesh(person(50+k,0),"Житель") for k in range(8)]
acts=[]
for i in range(10):
    a=bpy.data.actions.new(f"Прыжок{i}");f=a.fcurves.new("delta_location",index=2);per=r.choice([13,14,16]);ph=r.randrange(per)
    for k_,(x,v) in enumerate([(0,0),(per/2,r.uniform(.3,.7)),(per,0)]):p=f.keyframe_points.insert(x-ph,v);p.interpolation='SINE';p.easing='EASE_OUT' if k_==0 else 'EASE_IN'
    f.modifiers.new('CYCLES');acts.append(a)
def folk(me,x,y,z=0,look=(0,0),bounce=True,sc=1,col=cC):
    o=inst(me,(x,y,z),math.atan2(look[1]-y,look[0]-x)+math.pi/2+r.uniform(-.25,.25),sc*r.uniform(.9,1.05),col,"Житель")
    if bounce:o.animation_data_create();a=r.choice(acts);o.animation_data.action=a;o.animation_data.action_slot=a.slots[0]
    return o
ring=[];mass=[]
for i in range(46):       # кольцо вокруг круга (не перед камерой)
    a=r.uniform(-.62,math.pi+.62);R_=r.uniform(11.5,17.5);x,y=R_*math.cos(a),-18+R_*math.sin(a)
    if y>-3.5 or(abs(x)<8.5 and y>-12) or (x>8.5 and x<24):continue
    ring.append(folk(r.choice(P_up+P_dn),x,y,look=(0,-14)))
for i in range(250):      # толпа перед площадью: видна в хуке и сверху
    x,y=r.uniform(-24,24),r.uniform(-49,-29.5)
    if abs(x)>11.5 and y<-44:continue
    mass.append(folk(r.choice(P_up+P_up+P_dn),x,y,look=(0,-6)))
for i in range(14):a=2*math.pi*i/14;R_=r.uniform(3.4,5.6);party.append(folk(P_up[i%16],PX+R_*math.cos(a),1.5+R_*math.sin(a)*.8,look=(PX,1.5),col=cF))
for i in range(16):party.append(folk(P_up[(i*3+1)%16],PX+r.choice([-1,1])*r.uniform(7,14),r.uniform(1,9),look=(PX,-10),col=cF))
# ================================================================ актёры и их вещи
who={a["who"] for q in SH for a in q["actors"]};ACT={}
for n in sorted(who):
    D=E["DIM"].get(n,E["DIM"]["human"]);ACT[n]=M.monster(n,cA,D,"vrat",cast.ex_vrat) if n=="monster" else M.human(n,cA,D,M.SPEC[n])
def bonechild(o,arm,bone):
    pb=arm.data.bones[bone];o.parent=arm;o.parent_type='BONE';o.parent_bone=bone;o.matrix_parent_inverse=(pb.matrix_local@Matrix.Translation((0,pb.length,0))).inverted()
D=E["DIM"]["human"];hz_=D["hipz"]+D["neck"];hh_=D["hipz"]+D["shz"]-D["ua"]-D["fa"]
B=MB();B.box((0,.95,hz_-1.05),(1.55,.85,1.75),'d8432f',b=.16);B.box((0,1.42,hz_-1.35),(1.1,.22,.85),'c0341f',b=.08);B.box((0,.95,hz_-.14),(1.3,.7,.24),'a82c1a',b=.06);B.cone((-.25,.9,hz_),(.25,.9,hz_),.10,.10,'5a3a22',k=6)
for x in(-1,1):B.box((x*.62,-.55,hz_-.75),(.20,.07,1.5),'a82c1a');B.box((x*.62,.0,hz_+.02),(.20,1.15,.07),'a82c1a')
bag=B.obj("Рюкзак",cP);bonechild(bag,ACT["hero"][0],"chest")
B=MB();x=-1.34;B.cone((x,-.1,hh_-.05),(x,-.1,hh_-.75),.03,.03,'3a3f4a',k=5);B.cone((x,-.1,hh_-.70),(x,-.1,hh_-.92),.10,.36,'3a3f4a',k=8);B.cone((x,-.1,hh_-.92),(x,-.1,hh_-1.55),.30,.34,'ffdf7a',k=8,m=1);B.cone((x,-.1,hh_-1.55),(x,-.1,hh_-1.68),.40,.36,'3a3f4a',k=8)
lampo=B.obj("Фонарик",cP);bonechild(lampo,ACT["hero"][0],"hdR")
def drops(n,arm,N,c,tear):
    L=[];cz=hz_+.58;q=random.Random(4)
    for i in range(N):
        B=MB();k=(.085 if tear else .105)*q.uniform(.85,1.2);B.ball((0,0,0),(k,k*.7,k*1.35),c,sub=2);B.cone((0,0,k*.7),(0,0,k*2.5),k*.72,.004,c,k=7);o=B.obj(n,cP);bonechild(o,arm,"head");L.append(o)
        if tear:sx=-1 if i%2 else 1;o["a"]=(sx*(.295+.02*(i//2)),-.70,cz-.08);o["ph"]=(i*.37)%1
        else:a=q.uniform(-2.7,2.7);o["a"]=(.74*math.sin(a),-.70*math.cos(a),cz+q.uniform(-.1,.55));o["ph"]=q.random()
    return L
tears=drops("Слеза",ACT["hero"][0],6,'7fd4ff',True);sweat=drops("Пот",ACT["timka"][0],14,'c8f0ff',False)
LEF=MB();LEF.add([(0,-.7,0),(.42,0,.08),(0,.75,0),(-.42,0,.08)],[(0,1,2),(0,2,3)],['e0762a','c85a1e']);leafo=LEF.obj("Лист",cP)
fallen=[]
for i in range(70):a=r.uniform(0,6.283);R_=r.uniform(5,11);x,y=R_*math.cos(a)*1.25,-10+R_*math.sin(a)*.75;fallen.append(inst(leafo.data,(x,y if y<-4 else -4-r.random(),.10+.03*r.random()),r.uniform(0,6),r.uniform(.6,1.1),cP,"Лист"))
DS=MB()
for i in range(10):a=i*.63;DS.ball((.9*math.cos(a),.9*math.sin(a),0),(.42,.42,.30),'b58a5e',sub=2)
dustm=DS.obj("Пыль",cP);dust=[dustm]+[inst(dustm.data,(0,0,0),1,1,cP,"Пыль") for _ in range(5)]
# ================================================================ свет, небо, камера
wd=bpy.data.worlds.new("Небо");s.world=wd;wd.use_nodes=True;nt=wd.node_tree;Nn=nt.nodes.new;K=nt.links.new
tc=Nn("ShaderNodeTexCoord");sp=Nn("ShaderNodeSeparateXYZ");K(tc.outputs["Generated"],sp.inputs[0])
def ramp(cs):
    q=Nn("ShaderNodeValToRGB");K(sp.outputs[2],q.inputs[0]);e=q.color_ramp.elements;e[0].position=cs[0][0];e[0].color=cs[0][1]+(1,);e[1].position=cs[-1][0];e[1].color=cs[-1][1]+(1,)
    for p,c in cs[1:-1]:n=e.new(p);n.color=c+(1,)
    return q
day=ramp([(0,(.62,.84,1)),(.55,(.10,.36,.92))]);nig=ramp([(0,(.16,.17,.46)),(.5,(.02,.03,.16))]);dwn=ramp([(0,(1,.56,.26)),(.16,(1,.70,.46)),(.42,(.62,.66,.92)),(.8,(.26,.40,.80))])
def mixn(a,b):m=Nn("ShaderNodeMix");m.data_type='RGBA';K(a,m.inputs[6]);K(b,m.inputs[7]);m.inputs[0].default_value=0;return m
m1=mixn(day.outputs[0],nig.outputs[0]);m2=mixn(m1.outputs[2],dwn.outputs[0]);bgn=nt.nodes["Background"];K(m2.outputs[2],bgn.inputs[0])
def light(kind,n,loc,e,c,rot=(0,0,0),sh=False,size=.3,spot=1.2,blend=.6):
    l=bpy.data.lights.new(n,kind);l.energy=e;l.color=c;l.use_shadow=sh
    if kind=="SUN":l.angle=size
    else:l.shadow_soft_size=size
    if kind=="SPOT":l.spot_size=spot;l.spot_blend=blend
    o=bpy.data.objects.new(n,l);o.location=loc;o.rotation_euler=rot;s.collection.objects.link(o);return o
key_=light("SUN","Солнце",(0,0,0),3.3,(1,.93,.8),(.78,-.42,.25),True,.06);rim=light("SUN","Контровой",(0,0,0),1.1,(.75,.85,1),(-1.0,.5,0))
nl=[light("POINT","Фонарь",(x*.93,y,6.4),420,(1,.72,.38),size=.5) for x,y,_ in lampp]+[light("POINT","Факел",(x*11.6,-3.6,10.6),900,(1,.58,.24),size=.7) for x in(-1,1)]
wallL=[light("POINT","Свет стены",(WX-9,-13,8),1100,(1,.74,.44),size=1.5),light("POINT","Свет стены",(WX+8,-15,12),900,(.55,.66,1),size=2)]
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
spotl=light("SPOT","Софит",(-7,-3,15),9000,(1,.86,.62),sh=True,size=.5,spot=.95);aim(spotl,(0,-18,2.5));spot2=light("SPOT","Софит 2",(9,-33,13),3800,(.55,.70,1),size=.6,spot=1.1);aim(spot2,(0,-18,3))
monL=[light("POINT","Свет монстра",(6,-22,9),1500,(1,.80,.55),size=1.5),light("POINT","Свет монстра 2",(-9,-20,14),1000,(.5,.68,1),size=2)]
roomL=[light("POINT","Лампа",(RX+6.4,2.0,4.6),900,(1,.72,.40),sh=True,size=.5),light("POINT","Общий",(RX-.5,-9.5,8.6),2300,(1,.84,.64),size=2.5)]
shadL=[light("SPOT","Тень",(RX+1.4,-31.5,.75),42000,(1,.74,.40),sh=True,size=.10,spot=.62,blend=.30)];aim(shadL[0],(RX+.6,4,5.2));shad2=[light("POINT","Подсветка",(RX-3.4,-3,6),260,(1,.8,.6),size=1.5)]
houL=[light("POINT","Окно",(HX,-3.2,12.2),700,(1,.74,.38),size=.8),light("POINT","Луна",(HX-9,-14,14),1500,(.55,.66,1),size=2),light("POINT","Фонарь у дома",(HX+4,-12,6),500,(1,.75,.45),size=.6)]
dawnL=[light("SPOT","Рассвет",(0,46,20),90000,(1,.72,.38),sh=True,size=2,spot=.75,blend=.5)];aim(dawnL[0],(0,-10,2))
cd=bpy.data.cameras.new("Камера");cam=bpy.data.objects.new("Камера",cd);s.collection.objects.link(cam);s.camera=cam;cd.sensor_fit='VERTICAL';cd.sensor_height=32;cd.clip_end=1200;cam.rotation_mode='QUATERNION'
# ================================================================ анимация
def action(o):
    if not o.animation_data:o.animation_data_create()
    if not o.animation_data.action:o.animation_data.action=bpy.data.actions.new(o.name)
    return o.animation_data.action
VIS={};BEAT=dict(huss=(.4293,.1845),jingle=(.3744,.287),evan=(.4908,.047),dougie=(.353,.07),dougie2=(.353,.217))
def vis(objs,f0,on):
    for o in objs:VIS.setdefault(o.name,[]).append((f0,on))
def crv(o,dp,i,fr,v): A.addkeys(action(o),dp,i,fr,v)
def key(o,dp,i,fr,v): crv(o,dp,i,fr,np.asarray(v,float))
sm=lambda u:u*u*(3-2*u)
allday=hday;seen=set()
for q in SH:
    f0,n=q["f0"],q["n"];fr=list(range(f0,f0+n));u=np.arange(n)/max(1,n-1);t=np.arange(n)/30;pres={a["who"]:a for a in q["actors"]};st=q["set"];night=bool(q.get("night"));dawn=bool(q.get("dawn"))
    for w_,(arm,obs) in ACT.items():
        a=pres.get(w_);vis(obs,f0,bool(a))
        if not a: continue
        loc=np.array(a["loc"],float);rz=np.radians(np.array(a["rz"],float));sc=a["sc"]
        if a.get("eyepos"):      # отражение в глазу монстра: перед левым большим глазом
            mo=pres["monster"];D_=E["DIM"]["monster"];loc=np.zeros((n,3));czm=D_["hipz"]+D_["neck"]+1.02
            for i in range(n):
                P,R_,k_=mo["poses"][i]["head"];e=np.array([.40,-1.16,czm+.18])-np.array([0,0,D_["hipz"]+D_["neck"]]);w=(np.array(P)+np.array(R_)@e)*mo["sc"]+np.array(mo["loc"][i]);loc[i]=w-np.array([0,0,3.35*sc])
            eyec=loc+np.array([0,0,3.35*sc])
        A.bake(arm,fr,a["poses"],jaw=a["jaw"] or [0.]*n)
        for i in range(3):crv(arm,"location",i,fr,loc[:,i]);crv(arm,"scale",i,[f0],[sc])
        crv(arm,"rotation_euler",2,fr,rz);kb=obs[1].data.shape_keys
        if not kb.animation_data:kb.animation_data_create();kb.animation_data.action=bpy.data.actions.new(w_+" мимика")
        act=kb.animation_data.action
        for k_,v_ in a["face"].items():
            if k_ in kb.key_blocks:A.addkeys(act,f'key_blocks["{k_}"].value',0,fr,v_)
    # камера
    c=q["cam"];e=sm(u)*.5+u*.5;p=np.outer(1-e,c["p0"])+np.outer(e,c["p1"]);l=np.outer(1-e,c["l0"])+np.outer(e,c["l1"]);lens=c["f0"]+(c["f1"]-c["f0"])*e
    if q.get("eyecam"):l=eyec+np.array([0,0,.0]);p=l+np.array([.25,-4.6,-.15])+np.outer(u,[-.1,.7,.05]);lens=np.full(n,46.)
    if q.get("dance"):Pb,ph=BEAT[q["dance"][0]];lens=lens*(1+.026*np.exp(-5.5*(((t+q["dance"][1]-ph)/Pb)%1)))
    if q.get("thump"):
        for x in q["thump"]:k=np.where(t>x,np.exp(-(t-x)*11),0);p[:,2]+=.22*np.sin((t-x)*46)*k
    if q.get("quake"):g=q["quake"]*np.minimum(1,t*3);p[:,0]+=.16*g*np.sin(t*41);p[:,2]+=.13*g*np.sin(t*53+1);l[:,0]+=.22*g*np.sin(t*37+2)
    if q.get("flash"):lens=lens*(1+.10*np.exp(-t*9))
    Qs=[];last=None
    for i in range(n):
        z_=(Vector(l[i])-Vector(p[i])).to_track_quat('-Z','Y')
        if last and last.dot(z_)<0:z_.negate()
        last=z_.copy();Qs.append(z_[:])
    Qs=np.array(Qs)
    for i in range(3):crv(cam,"location",i,fr,p[:,i])
    for i in range(4):crv(cam,"rotation_quaternion",i,fr,Qs[:,i])
    if not cd.animation_data:cd.animation_data_create();cd.animation_data.action=bpy.data.actions.new("Объектив")
    A.addkeys(cd.animation_data.action,"lens",0,fr,lens)
    # наборы
    tg=st in("gate","out");air=bool(q.get("air"));back=bool(q.get("back"))
    vis(gate+door,f0,tg);vis(hday,f0,tg and not night and (air or st=="gate" or back or q["name"] in("Танец: Тимка на лугу","Не праздновал","Ноги")));vis(hnig,f0,tg and night and st=="gate");vis(clouds,f0,(tg and not night))
    for y_,o_ in garl:vis([o_],f0,tg and (abs(p[:,1].mean()-y_)>25 or air or p[:,1].mean()<-85))
    facing_wall=st=="gate" and p[:,0].mean()>20 or air or (st=="gate" and p[:,1].mean()<-45)
    md=q.get("mood","ok")
    for m_,L in walls.items():vis(L,f0,bool(facing_wall) and m_==md)
    vis(left,f0,st=="gate" and (air or p[:,1].mean()<-45))
    for nm in SLOT:
        o=slotb[nm];ex_=slotb.get(nm+"_",[]);new=[x for x in(q.get("slot"),q.get("slot2")) if x and x[0]==nm];on=bool(facing_wall) and (nm in seen or bool(new));vis([o]+ex_,f0,on)
        if new:
            t0=new[0][1];x,z=bp(*SLOT[nm]);k=np.clip((t-t0)/.24,0,1);y=-13*(1-k)**1.4+np.where(t>t0+.24,-.55*np.sin((t-t0-.24)*26)*np.exp(-(t-t0-.24)*13),0)
            key(o,"location",0,fr,np.full(n,x));key(o,"location",1,fr,y);key(o,"location",2,fr,z+3.2*(1-k)**2);key(o,"rotation_euler",1,fr,2.2*(1-k)**2);key(o,"rotation_euler",0,fr,.5*(1-k));seen.add(nm)
            sq_=1+np.where(t>t0+.24,.20*np.exp(-(t-t0-.24)*12)*np.cos((t-t0-.24)*30),0);key(o,"scale",0,fr,sq_);key(o,"scale",2,fr,2-sq_)
    vis(ladder,f0,bool(q.get("ladder")));vis([lampo],f0,bool(q.get("lamp")));vis([bag],f0,bool(q.get("bag")));vis(fallen,f0,st=="gate" and night and "monster" in pres and q["f0"]>1300)
    vis(ring,f0,st=="gate" and not night and q.get("crowd") in(1,2));vis(mass,f0,q.get("crowd")==1)
    vis(room,f0,st=="room");vis(hset,f0,st=="house");vis(party,f0,st=="party")
    if st=="room":
        q0=q.get("quilt");ang=np.zeros(n) if q0 is None else -np.where(t<q0,0,1.75*(1-np.exp(-(t-q0)*7)*np.cos((t-q0)*6)))
        key(quilt,"rotation_euler",0,fr,ang if q0 is not None else np.full(n,0.))
    if st=="party":
        for i,o in enumerate(conf):key(o,"location",2,fr,12+6*(1-((t*(.9+.2*i)*.55+i*.33)%1)*2));key(o,"rotation_euler",2,fr,t*(.5+.3*i))
    ol=st=="out" or air or bool(q.get("door"));vis(out,f0,ol);pl=ol and q["name"] in("Выйти","Открыл ворота","Прямо там");sw=q.get("rocks");vis(plain,f0,ol and(pl or sw is not None));vis(eye,f0,ol and not pl and sw is None);vis(RK,f0,False)
    if sw is not None:fs=f0+int(round(sw*30));vis(plain,fs,False);vis(eye,fs,True);vis(RK,fs,True)
    if q.get("rocks") is not None:
        for o in RK:
            x=np.maximum(0,t-q["rocks"]-.08-o["d"]*.5);p_=o["p"];z=np.maximum(.4,p_[2]-22*x*x);key(o,"location",0,fr,p_[0]+x*2*(1 if p_[0]>0 else -1));key(o,"location",1,fr,p_[1]-x*7);key(o,"location",2,fr,z);key(o,"rotation_euler",0,fr,x*7)
    # глаз горы
    L_=q.get("lid") or [(0,0)];a_=np.interp(t,[x[0] for x in L_],[x[1] for x in L_]);a_=np.radians(a_);tw_=.012*np.sin(t*5)*(a_>.05)
    key(lidU[0],"rotation_euler",0,fr,-(a_*1.12+tw_));key(lidD[0],"rotation_euler",0,fr,a_*.72)
    Ek=q.get("eyek") or [(0,0,-10,1)];ex=[x[0] for x in Ek];key(ball,"rotation_euler",2,fr,np.radians(np.interp(t,ex,[x[1] for x in Ek])));key(ball,"rotation_euler",0,fr,-np.radians(np.interp(t,ex,[x[2] for x in Ek])));ps=np.interp(t,ex,[x[3] for x in Ek]);key(pup,"scale",0,fr,ps);key(pup,"scale",2,fr,np.minimum(1.25,ps*.6+.5))
    dr=q.get("door")
    if dr:a0,a1,t0,t1=dr;k=np.clip((t-t0)/(t1-t0),0,1);ang=np.radians(a0+(a1-a0)*(1-(1-k)**2.2))
    else:ang=np.full(1,math.radians(104 if st=="out" else 0))
    fk=fr if dr else [f0]
    key(door[0],"rotation_euler",2,fk,ang);key(door[1],"rotation_euler",2,fk,-ang)
    # слёзы, пот, пыль, лист
    vis(tears,f0,bool(q.get("tears")));vis(sweat,f0,bool(q.get("sweat")));vis(dust,f0,bool(q.get("dust")));vis([leafo],f0,bool(q.get("leaf")))
    if q.get("tears"):
        for o in tears:
            a=o["a"];x=(t*.85+o["ph"])%1;key(o,"location",0,fr,a[0]*(1+.10*x));key(o,"location",1,fr,np.full(n,a[1]));key(o,"location",2,fr,a[2]-.78*x*x);[key(o,"scale",i,fr,np.clip(x*6,0,1)) for i in range(3)]
    if q.get("sweat"):
        for o in sweat:
            a=o["a"];x=(t*1.35+o["ph"])%1;key(o,"location",0,fr,a[0]*(1+.95*x));key(o,"location",1,fr,a[1]*(1+.55*x));key(o,"location",2,fr,a[2]+.75*x-1.7*x*x);[key(o,"scale",i,fr,np.clip((1-x)*3,0,1)*np.clip(x*8,0,1)*1.25) for i in range(3)]
    if q.get("dust"):
        for i,o in enumerate(dust):
            x=(t/.349*.5+i/6)%1;sx=-1 if i%2 else 1;key(o,"location",0,fr,np.full(n,sx*(.9+.25*(i//2))));key(o,"location",1,fr,np.full(n,38-.5+.4*(i//2)));key(o,"location",2,fr,.25+.9*x);k=.16+.42*x;[key(o,"scale",j,fr,k*np.clip((1-x)*2.2,0,1)) for j in range(3)]
    if q.get("leaf"):
        k=np.clip(t/1.15,0,1);key(leafo,"location",0,fr,1.2+1.1*np.sin(t*5)*(1-k));key(leafo,"location",1,fr,np.full(n,-17.2));key(leafo,"location",2,fr,20.5-7.0*k);key(leafo,"rotation_euler",0,fr,.6*np.sin(t*6)*(1-k)+.2);key(leafo,"rotation_euler",1,fr,.8*np.sin(t*5+1)*(1-k));[key(leafo,"scale",i,[f0],[1.3]) for i in range(3)]
    # свет
    wl_=night and st=="gate" and p[:,0].mean()>20;front=st=="gate" and night and not wl_
    vis(nl,f0,front);vis(wallL,f0,wl_);vis([spotl,spot2],f0,bool(q.get("spot")));vis(monL,f0,front and "monster" in pres and not q.get("spot"));vis(roomL,f0,st=="room" and not q.get("shadow"));vis(shadL+shad2,f0,bool(q.get("shadow")));vis(houL,f0,st=="house");vis(dawnL,f0,bool(q.get("dawnlight")))
    mode="room" if st=="room" else "night" if night else "dawn" if dawn else "day"
    P_=dict(day=(3.3,(1,.93,.8),(.78,-.42,.25),1.1,(.75,.85,1),.95,0,0),night=(1.0,(.50,.60,1),(.70,-.50,.35),.9,(.55,.62,1),1.15,1,0),dawn=(3.5,(1,.74,.46),(1.02,-.30,.55),1.3,(.70,.76,1),.95,0,1),room=(.0,(1,.9,.8),(.78,-.42,.25),.12,(1,.85,.7),.55,1,0))[mode]
    if q.get("back"):P_=P_[:2]+((-1.0,.30,.0),)+P_[3:]
    if q["name"] in("Танец: Тимка на лугу","Не праздновал"):P_=P_[:2]+((-.95,-.45,.0),)+P_[3:]
    A.addkeys(action(key_.data),"energy",0,[f0],[P_[0]*(.45 if q.get("shade") else 1)]);A.addkeys(action(rim.data),"energy",0,[f0],[P_[3]])
    for i in range(3):A.addkeys(action(key_.data),"color",i,[f0],[P_[1][i]]);A.addkeys(action(rim.data),"color",i,[f0],[P_[4][i]]);crv(key_,"rotation_euler",i,[f0],[P_[2][i]])
    for sock,v_ in((m1.inputs[0],P_[6]),(m2.inputs[0],P_[7]),(bgn.inputs[1],P_[5])):sock.default_value=v_;sock.keyframe_insert("default_value",frame=f0)
for fcv in nt.animation_data.action.fcurves:
    for k_ in fcv.keyframe_points:k_.interpolation='CONSTANT'
for n,ev in VIS.items():
    o=bpy.data.objects[n];K_=[]
    for f,on in sorted(ev,key=lambda e:e[0]):
        if K_ and K_[-1][0]==f:K_[-1]=(f,on)
        else:K_.append((f,on))
    K_=[k for i,k in enumerate(K_) if i==0 or k[1]!=K_[i-1][1]]
    if len(K_)==1:o.hide_render=not K_[0][1];continue
    if o.animation_data and o.animation_data.action and o.animation_data.action.users>1:o.animation_data.action=o.animation_data.action.copy();o.animation_data.action_slot=o.animation_data.action.slots[0]
    fcv=action(o).fcurves.new("hide_render");fcv.keyframe_points.add(len(K_))
    for p,(f,on) in zip(fcv.keyframe_points,K_):p.co=(f,0 if on else 1);p.interpolation='CONSTANT'
def fixslot(x):
    if x and x.animation_data and x.animation_data.action and x.animation_data.action_slot is None and x.animation_data.action.slots:x.animation_data.action_slot=x.animation_data.action.slots[0]
for o in bpy.data.objects:
    fixslot(o);fixslot(o.data)
    if o.type=='MESH':fixslot(o.data.shape_keys)
s.render.engine='BLENDER_EEVEE_NEXT';ev=s.eevee;ev.taa_render_samples=12;ev.shadow_resolution_scale=.5;ev.use_shadows=True;ev.shadow_ray_count=1;ev.shadow_step_count=4;ev.use_raytracing=False
try: ev.use_fast_gi=True;ev.fast_gi_method='AMBIENT_OCCLUSION_ONLY';ev.fast_gi_distance=3
except Exception as x: print(x)
s.render.use_motion_blur=True;s.render.motion_blur_shutter=.4;s.render.motion_blur_position='START';ev.motion_blur_steps=1
s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=.0
s.render.resolution_x,s.render.resolution_y=1080,1920;s.render.fps=30;s.frame_start=1;s.frame_end=E["end"];s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.use_sequencer=False
for q in SH:s.timeline_markers.new(q["name"],frame=q["f0"])
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath="/home/claude/ep06/Town-E06.blend",compress=True)
print("BUILT",len(bpy.data.objects),E["end"])
