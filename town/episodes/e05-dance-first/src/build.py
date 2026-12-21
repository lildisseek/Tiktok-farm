import bpy,sys,pickle,math,random,numpy as np
sys.path.insert(0,"/home/claude/ep03")
import models as M,anim_io as A
from models import MB
from mathutils import Vector,Matrix,Euler
E=pickle.load(open("ep.pkl","rb"));HX=E["HX"];HALL=E["shots"]
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def coll(n): c=bpy.data.collections.new(n);s.collection.children.link(c);return c
cT=coll("Город");cA=coll("Актёры");cC=coll("Толпа");cP=coll("Реквизит");cH=coll("Дом");r=random.Random(5)
FONT=bpy.data.fonts.load("/home/claude/ep03/banner.ttf")
def text(t,loc,h,c,col,rot=(math.pi/2,0,0),name="Надпись",ex=.03):
    d=bpy.data.curves.new(name,"FONT");d.body=t;d.font=FONT;d.align_x='CENTER';d.align_y='CENTER';d.size=h;d.extrude=ex;d.space_line=.95
    m=bpy.data.materials.get("T"+c) or bpy.data.materials.new("T"+c);m.use_nodes=True;m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=M.lin(c);m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value=.7
    d.materials.append(m);o=bpy.data.objects.new(name,d);o.location=loc;o.rotation_euler=rot;col.objects.link(o);return o
# ---------------------------------------------------------------- город
B=MB();B.box((0,0,-.5),(700,700,1),'8fc46a');B.box((0,-20,-.02),(44,130,.1),'8d8fa3');B.box((0,2,-.0),(46,60,.12),'e9c79a')
for i in range(-12,13):B.box((i*1.9,-26,.06),(.9,3.2,.02),'f2f2f2')
for i in range(26):
    for j in range(16):
        if (i+j)%2 and abs(i-12.5)<13: B.box((-23.4+i*1.8,-26+31-j*1.8+20-1,.062),(1.76,1.76,.01),'e2bb8a')
for rr,c,z in((9.6,'fff1d6',.10),(9.2,'e8463c',.115),(8.9,'f2604c',.12),(4.3,'fff1d6',.122),(4.05,'ffcf4a',.125)):B.cone((0,0,0),(0,0,z),rr,rr,c,k=72)
for i in range(24):
    q=i*math.pi/12;B.box((6.6*math.sin(q),6.6*math.cos(q),.121),(.5,.5,.012),'ffcf4a',r=(0,0,-q+math.pi/4))
B.obj("Площадь",cT)
ARCH=MB()
for x in(-1,1):
    X=x*7.6
    for i in range(9):ARCH.cone((X,11,i*1.35),(X,11,i*1.35+1.33),1.05-.02*i,1.0-.02*i,['b9a58c','a8937c','c7b59b'][i%3],k=9)
    ARCH.box((X,11,12.4),(2.9,2.9,.7),'8f7b68',b=.12);ARCH.cone((X,11,12.7),(X,11,13.7),.75,1.25,'5a4a52',k=10)
    for q in range(5):
        an=q*1.256;ARCH.cone((X+.35*math.cos(an),11+.35*math.sin(an),13.6),(X+.2*math.cos(an),11+.2*math.sin(an),15.4+.4*(q%2)),.42,.01,['ffb02e','ff7a1f','ffd860'][q%3],k=6,m=1)
    for sx in(-1,1):ARCH.cone((X+sx*1.3,11,12.6),(X+sx*2.0,10.8,13.6),.32,.2,'f3bd55',k=7);ARCH.cone((X+sx*2.0,10.8,13.6),(X+sx*1.85,10.6,14.9),.2,.01,'ffe6a8',k=7)
ARCH.box((0,10.6,9.4),(13.6,.22,3.7),'fff6e4',b=.05);ARCH.box((0,10.7,9.4),(14.0,.16,4.1),'d8412f',b=.05)
for x in(-1,1):ARCH.cone((x*6.7,10.7,10.9),(x*7.6,11,11.8),.08,.08,'5a4a52',k=5);ARCH.cone((x*6.7,10.7,7.9),(x*7.6,11,7.3),.08,.08,'5a4a52',k=5)
arch=[ARCH.obj("Арка",cT),text("МОНСТР ТАНЦУЕТ\nПЕРВЫМ",(0,10.44,9.4),1.62,'b32318',cT)]
H=MB();hy=24
for i in range(5):H.box((0,hy-6.5+i*.8,.3+i*.35),(22-i*.6,2.2,.7),['d8cfc0','c9bfae'][i%2],b=.04)
H.box((0,hy+1,6.2),(21,7,8.6),'ffe2ae',b=.1);H.box((0,hy+.6,10.7),(22.4,8.6,.7),'3f8f84',b=.1);H.box((0,hy-2.8,2.0),(21.2,.5,.6),'e8c98e')
for i in range(6):
    X=-8.5+i*3.4;H.cone((X,hy-3.4,2),(X,hy-3.4,10.2),.52,.46,'fff4dc',k=12);H.box((X,hy-3.4,2.1),(1.4,1.4,.4),'fff4dc',b=.06);H.box((X,hy-3.4,10.1),(1.4,1.4,.4),'fff4dc',b=.06)
for i in range(5):
    if i!=2:
        X=-6.8+i*3.4;H.box((X,hy-2.55,5.6),(1.7,.12,3.4),'fff4dc');H.box((X,hy-2.62,5.6),(1.35,.12,3.0),'3f5f9a');H.box((X,hy-2.7,5.6),(.1,.1,3),'fff4dc');H.box((X,hy-2.7,5.8),(1.35,.1,.1),'fff4dc')
H.box((0,hy-2.6,4.6),(2.6,.2,5.2),'8a4a2e',b=.05)
H.box((0,hy+1,14.2),(6.2,5.4,7),'ffd99a',b=.1);H.cone((0,hy+1,17.6),(0,hy+1,22.5),4.6,.05,'3f8f84',k=4);H.cone((0,hy-1.65,14.6),(0,hy-1.85,14.6),1.9,1.9,'5a3a2a',k=28);H.cone((0,hy-1.8,14.6),(0,hy-1.92,14.6),1.65,1.65,'fffaf0',k=28)
H.box((0,hy-1.98,15.1),(.14,.05,1.1),'2a2230');H.box((.4,hy-1.98,14.6),(.9,.05,.14),'2a2230')
hall=[H.obj("Ратуша",cT),text("РАТУША",(0,hy-3.75,10.75),1.0,'fff4dc',cT)]
def house(col,wall,h=11,w=7.6,name="Дом",seed=0,gable=True):
    B=MB();q=random.Random(seed);tr='fff4e0';sh=q.choice(['2f7f9a','3f8f84','b3472f','4b62a8'])
    B.box((0,0,h/2),(w,7,h),wall,b=.05);B.box((0,0,.9),(w+.2,7.2,1.8),'9a8f88',b=.05);B.box((0,0,h),(w+.5,7.5,.4),tr,b=.05)
    if gable:
        for i in range(4):B.box((0,-3.0,h+.7+i*1.05),(w*(.92-.22*i),1.0,1.1),wall,b=.03);B.box((0,-3.05,h+1.28+i*1.05),(w*(.92-.22*i)+.3,1.2,.18),tr,b=.03)
        B.cone((0,-2.6,h+.1),(0,3.4,h+.1),.01,.01,wall,k=3)
        for x in(-1,1):B.box((x*w*.235,.4,h+1.7),(w*.62,6.4,.25),'8a4238',r=(0,x*.72,0))
        B.box((0,-3.55,h+1.5),(1.3,.12,1.4),'ffeeb0')
    fl=int((h-2)/3.1)
    for f in range(fl):
        z=3.6+f*3.1
        for x in(-w*.29,0,w*.29):
            if w<6 and x==0: continue
            B.box((x,-3.54,z),(1.35,.14,1.95),tr);B.box((x,-3.62,z),(1.08,.1,1.65),q.choice(['bfe3f2','ffeeb0','bfe3f2']));B.box((x,-3.68,z),(.08,.06,1.65),tr);B.box((x,-3.68,z+.2),(1.08,.06,.08),tr);B.box((x,-3.7,z-1.08),(1.6,.4,.16),tr)
            for sx in(-1,1):B.box((x+sx*.86,-3.58,z),(.36,.1,1.9),sh)
    B.box((0,-3.58,1.2),(1.5,.16,2.4),q.choice(['b3472f','2f5f8a','5a3a2a']),b=.04);B.box((0,-3.95,2.7),(2.2,.9,.16),sh,r=(.2,0,0))
    return B
hv=[]
for i,(w_,h) in enumerate([('e98a63',10.5),('f2c46b',12),('8fb8c9',9.5),('d9736a',11.5),('b8cf8a',10),('f0a58a',12.5)]):
    o=house(cT,w_,h,seed=i).obj(f"Дом{i}",cT);hv.append(o.data);bpy.data.objects.remove(o)
def inst(me,loc,rz=0,sc=1,col=cT,n="Дом"): o=bpy.data.objects.new(n,me);o.location=loc;o.rotation_euler.z=rz;o.scale=(sc,)*3;col.objects.link(o);return o
sides=[]
for x in(-1,1):
    for j in range(12):sides.append(inst(hv[(j*2+(x>0)*3+j//3)%6],(x*27.5,24-j*8.1,0),x*math.pi/2,1+.12*((j*7)%3-1)))
for x in(-1,1):
    for j in range(3):sides.append(inst(hv[(j+2*(x>0))%6],(x*(18+j*8),35,0),0,1.05))
for x in(-1,1):          # дальние кварталы
    for k_ in range(1,4):
        for j in range(9):
            if r.random()<.9: inst(hv[r.randrange(6)],(x*(37+k_*13)+r.uniform(-1,1),30-j*11+r.uniform(-1,1),0),r.choice([0,math.pi,math.pi/2]),r.uniform(.9,1.2))
tw=[]
for i,(c,g) in enumerate([('e8d5b0','4f7fb8'),('9db7d8','2f5a96'),('f0dcc0','5a8fc0'),('b7c4dc','3a6aa8')]):
    B=MB();h=46+8*i;B.box((0,0,h/2),(13,11,h),c);B.box((0,0,h+.6),(13.6,11.6,1.2),'d8cdbb')
    for z in range(3,h-2,3):
        for x in range(5):
            for y in(-1,):B.box((-5+x*2.5,y*5.55,z),(1.7,.1,1.8),r.choice([g,g,'9fd0ea']))
        for y in range(4):
            for x in(-1,1):B.box((x*6.55,-3.8+y*2.5,z),(.1,1.6,1.8),g)
    o=B.obj(f"Башня{i}",cT);tw.append(o.data);bpy.data.objects.remove(o)
for i in range(16):inst(hv[r.randrange(6)],(-62+i*8.2,-86+r.uniform(-1,1),0),math.pi,1.1)
for i in range(12):inst(tw[r.randrange(4)],(-105+i*19,-140,0),math.pi,r.uniform(.8,1.1),n='Башня')
for i in range(30):
    x=(i%15-7)*19+r.uniform(-3,3);y=78+(i//15)*24+r.uniform(-4,4);inst(tw[r.randrange(4)],(x,y,0),0,r.uniform(.75,1.15),n="Башня")
B=MB()
for i in range(6):B.ball((r.uniform(-2.4,2.4),r.uniform(-1,1),r.uniform(-.5,1.2)),(r.uniform(1.6,2.6),1.5,r.uniform(1.2,1.9)),'ffffff',sub=3)
for x in range(-3,4):B.ball((x*1.25,0,-.6),(1.4,1.3,.9),'ffffff',sub=3)
o=B.obj("Облако",cT);cl=o.data;bpy.data.objects.remove(o)
mcl=bpy.data.materials.new("Облако");mcl.use_nodes=True;b_=mcl.node_tree.nodes["Principled BSDF"];b_.inputs["Base Color"].default_value=(1,1,1,1);b_.inputs["Roughness"].default_value=1;b_.inputs["Emission Color"].default_value=(.75,.87,1,1);b_.inputs["Emission Strength"].default_value=.35
cl.materials.clear();cl.materials.append(mcl)
for i in range(34):
    an=r.uniform(-1.25,1.25);R_=r.uniform(170,290);inst(cl,(math.sin(an)*R_,math.cos(an)*R_,r.uniform(40,150)),r.uniform(-.4,.4),r.uniform(5,11),n="Облако")
B=MB();B.cone((0,0,0),(0,0,2.6),.35,.25,'7a5236',k=7)
for p,d_ in(((0,0,4),(1.9,1.8,1.7)),((.9,.2,3.4),(1.2,1.2,1.1)),((-.9,-.2,3.5),(1.3,1.2,1.2))):B.ball(p,d_,r.choice(['63b04a','7cc458','55a046']),sub=2,sm=False)
o=B.obj("Дерево",cT);tr_=o.data;bpy.data.objects.remove(o)
for x in(-1,1):
    for j in range(8):inst(tr_,(x*21,14-j*10,0),j,1.1,n="Дерево")
L=MB()   # гирлянда
for x in(-1,1):
    for i in range(12):
        t=i/11;X=x*(7.6+13*t);Y=11-14*t;Z=12.5-9*t*(1-t)-0*t;L.ball((X,Y,Z),(.2,.2,.24),['ffd860','ff7a5a','7ad8ff'][i%3],sub=1,m=1)
L.obj("Гирлянда",cT)
# ---------------------------------------------------------------- толпа
def person(seed,mode):
    q=random.Random(seed);B=MB();sk=q.choice(['e8b08a','d99a70','b9764a','8a5636']);t=q.choice(['e0483e','3d6fc0','f2c14b','4f9f5a','8f5ac0','f08a4a','f6f0e6','30b0a8']);p=q.choice(['27375e','3a3a44','5a4636','6a2f3a'])
    hr=q.choice(['2c1c14','17110f','7a4a2c','d8a850','d6d8de','b3472f']);z=2.5
    for x in(-1,1):B.box((x*.49,0,1.3),(.94,.96,2.4),p,b=.06);B.box((x*.49,-.1,.14),(.98,1.2,.28),'26242c')
    B.box((0,0,3.5),(1.96,1.0,2.05),t,b=.08);B.box((0,0,5.12),(1.25,1.2,1.14),sk,b=.14);B.box((0,.06,5.66),(1.36,1.28,.42),hr,b=.1);B.box((0,.6,5.2),(1.3,.2,.8),hr)
    if seed%4==0:B.box((0,-.6,5.75),(1.1,.6,.09),t)
    for x in(-1,1):B.box((x*.29,-.61,5.16),(.24,.05,.28),'ffffff');B.box((x*.29,-.64,5.14),(.12,.05,.16),'15131c')
    B.box((0,-.61,4.82),(.26,.05,.18 if mode else .07),'4a1a20')
    for x in(-1,1):
        if mode==1 or(mode==3 and x<0): e=(x*1.55,-.1,5.9);a=(x*1.3,0,4.3)
        elif mode==2 and x<0: e=(x*.5,-1.45,4.9);a=(x*1.25,0,4.2)
        else: e=(x*1.45,-.1,2.45);a=(x*1.32,0,4.4)
        a,e=Vector(a),Vector(e);u=(e-a);m_=a+u*.72;rot=u.to_track_quat('Z','Y').to_euler()
        B.box(tuple(a+u*.36),(.66,.7,u.length*.78),t,r=rot,b=.05);B.box(tuple(a+u*.86),(.62,.66,u.length*.30),sk,r=rot,b=.05)
        if mode==2 and x<0:B.box(tuple(e+Vector((.1,-.25,.35))),(.55,.09,1.0),'1a1a22',b=.03);B.box(tuple(e+Vector((.1,-.19,.35))),(.46,.03,.86),'8fe0ff',m=1)
    return B
def bank(modes,n0): 
    out=[]
    for m_ in modes:
        for k_ in range(8):o=person(n0+k_+m_*10,m_).obj("Житель",cC);out.append(o.data);bpy.data.objects.remove(o)
    return out
P_up=bank([1,3],0);P_dn=bank([0],50);P_ph=bank([2],90)
acts=[]
for i in range(10):
    a=bpy.data.actions.new(f"Прыжок{i}");f=a.fcurves.new("delta_location",index=2);per=r.choice([14,16,18]);ph=r.randrange(per)
    for k_,(x,v) in enumerate([(0,0),(per/2,r.uniform(.3,.7)),(per,0)]):p=f.keyframe_points.insert(x-ph,v);p.interpolation='SINE' ;p.easing='EASE_OUT' if k_==0 else 'EASE_IN'
    f.modifiers.new('CYCLES');acts.append(a)
def folk(me,x,y,z=0,look=(0,0),bounce=True,sc=1):
    o=inst(me,(x,y,z),math.atan2(look[1]-y,look[0]-x)+math.pi/2+r.uniform(-.25,.25),sc*r.uniform(.9,1.05),cC,"Житель")
    if bounce:o.animation_data_create();a=r.choice(acts);o.animation_data.action=a;o.animation_data.action_slot=a.slots[0]
    return o
side_crowd=[];front=[];aerial=[];phones=[]
for x in(-1,1):
    for i in range(46):side_crowd.append(folk(r.choice(P_up+P_dn),x*r.uniform(11.5,20),r.uniform(-9,17)))
g=[(x*2.7+r.uniform(-.5,.5)+(y%2)*1.3,-13.5-y*2.7+r.uniform(-.4,.4)) for x in range(-6,7) for y in range(9)]
for x,y in g:
    if abs(x)<4.4 and y<-16.5: continue        # проход для камеры
    front.append(folk(r.choice(P_up+P_dn),x,y,bounce=r.random()<.7))
for i in range(520):
    an=r.uniform(0,2*math.pi);R_=r.uniform(11,22) if i<230 else 0;x,y=(math.sin(an)*R_,math.cos(an)*R_) if i<230 else (r.uniform(-17,17),r.uniform(-75,-14))
    aerial.append(folk(r.choice(P_up),x,y))
for x in range(-6,7):
    for y in range(7):phones.append(folk(r.choice(P_ph) if 1 else 0,x*2.5+r.uniform(-.4,.4)+(y%2)*1.2,-11-y*2.6+r.uniform(-.3,.3),bounce=False))
phones_dn=[inst(r.choice(P_dn),o.location,o.rotation_euler.z,o.scale[0],cC,"Житель") for o in phones]
# ---------------------------------------------------------------- дом героя с окном-комнатой
home=[]
B=MB();w=11;wl='6f8fd0';tr='fff4e0'
B.box((HX,3.6,6),(w,7,12),wl,b=.05);B.box((HX,3.6,1),(w+.3,7.3,2),'9a8f88');B.box((HX,3.5,12.3),(w+.6,7.7,.5),tr,b=.05)
for x in(-1,1):B.box((HX+x*4.25,3.6,15.6),(2.5,7,6.4),wl);B.box((HX+x*2.9,.0,15.6),(.35,.5,6.2),tr)
B.box((HX,3.6,20.0),(w,7,2.6),wl);B.box((HX,0,18.75),(6.1,.5,.35),tr);B.box((HX,-.25,12.7),(6.8,1.5,.35),tr,b=.05)
B.box((HX,6.6,15.7),(6.2,.2,6.4),'ffd98a');B.box((HX,3.4,12.75),(6.2,6.4,.2),'c98a5a')
for x in(-1,1):B.box((HX+x*3.05,3.4,15.7),(.1,6.4,6.4),'ffcf7a')
B.box((HX,3.4,18.9),(6.2,6.4,.1),'fff0cc')
for i in range(4):B.box((HX,-.1,21.6+i*1.1),(w*(.84-.2*i),1.4,1.2),wl,b=.03);B.box((HX,-.15,22.25+i*1.1),(w*(.84-.2*i)+.3,1.6,.2),tr,b=.03)
for x in(-1,1):B.box((HX+x*2.7,3.8,23.4),(7.3,7,.3),'8a4238',r=(0,x*.72,0));B.box((HX+x*1.5,-.6,12.95),(.8,.8,.5),'b3603a');B.ball((HX+x*1.5,-.6,13.5),(.65,.6,.55),'5fb04a',sub=1,sm=False)
B.box((HX-1.9,6.4,16.4),(1.5,.1,1.9),'ff7fb8',b=.03);B.box((HX+2.1,6.4,16.8),(1.1,.1,1.4),'55c4c0',b=.03);B.ball((HX+1.7,5.7,13.6),(.8,.7,.8),'b98a5a',sub=2);B.ball((HX+1.7,5.4,14.6),(.55,.5,.5),'b98a5a',sub=2)
for f in range(3):
    z=4.2+f*3.2
    for x in(-3.3,0,3.3):
        if f==0 and x==0: continue
        B.box((HX+x,-.02,z),(1.7,.16,2.2),tr);B.box((HX+x,-.1,z),(1.35,.12,1.85),'bfe3f2');B.box((HX+x,-.18,z),(.1,.06,1.85),tr)
        for sx in(-1,1):B.box((HX+x+sx*1.1,-.06,z),(.42,.12,2.1),'e8604a')
B.box((HX,-.1,1.6),(1.9,.25,3.2),'b3472f',b=.05)
home.append(B.obj("Дом героя",cH))
for i in range(5):
    for x in(-1,1):home.append(inst(hv[(i*2+(x>0))%6],(HX+x*(10.5+i*8.6),3.4,0),0,1.12,cH))
G=MB();G.box((HX,-20,.03),(90,40,.1),'b9a08c');G.box((HX,-7,.05),(90,8,.1),'e9c79a');home.append(G.obj("Улица",cH))
for i in range(5):home.append(inst(tr_,(HX-12+i*7.5,-9.5,0),i,.8,cH))
ST=MB()    # штатив со смартфоном и кольцевой лампой
for q in range(3):ST.cone((HX-1.15+.45*math.cos(q*2.1),-.05+.35*math.sin(q*2.1),12.9),(HX-1.15,-.05,14.6),.05,.05,'22222c',k=5)
ST.cone((HX-1.15,-.05,14.5),(HX-1.15,-.05,16.6),.05,.05,'22222c',k=5);ST.box((HX-1.15,-.05,16.9),(.62,.08,1.15),'15151c',b=.03);ST.box((HX-1.15,.0,16.9),(.52,.05,1.02),'8fe0ff',m=1)
for i in range(24):
    a=i*math.pi/12;b2=(i+1)*math.pi/12;ST.cone((HX-1.15+.85*math.cos(a),-.02,16.9+.85*math.sin(a)),(HX-1.15+.85*math.cos(b2),-.02,16.9+.85*math.sin(b2)),.085,.085,'fff6e0',k=6,m=1)
stream=[ST.obj("Стрим",cH)]
LV=MB();LV.box((HX+1.5,-.62,18.75),(1.55,.1,.6),'e8232f',b=.05);stream+=[LV.obj("LIVE",cH),text("LIVE",(HX+1.5,-.72,18.75),.50,'ffffff',cH)]
# ---------------------------------------------------------------- актёры
who={a["who"] for q in HALL for a in q["actors"]};ACT={}
for n in sorted(who):
    D=E["DIM"].get(n,E["DIM"]["human"])
    ACT[n]=M.dog(n,cA,D) if n=="dog" else M.monster(n,cA,D) if n=="monster" else M.human(n,cA,D,M.SPEC[n])
def bonechild(o,arm,bone):
    pb=arm.data.bones[bone];o.parent=arm;o.parent_type='BONE';o.parent_bone=bone;o.matrix_parent_inverse=(pb.matrix_local@Matrix.Translation((0,pb.length,0))).inverted()
phone={}
for n in("hero","courier"):
    D=E["DIM"]["human"];h=D["hipz"]+D["shz"]-D["ua"]-D["fa"];Q=MB();Q.box((-1.34,-.55,h-.05),(1.15,.62,.12),'15151c',b=.03);Q.box((-1.34,-.55,h-.12),(1.0,.52,.03),'8fe0ff',m=1);o=Q.obj("Телефон",cP);bonechild(o,ACT[n][0],"faR");phone[n]=o
Q=MB();D=E["DIM"]["human"];h=D["hipz"]+D["shz"]-D["ua"]-D["fa"];[Q.box((-.9+x_,-.62+y_,h+.05),d__,'9be02e',r=(.5,0,0),b=.04) for x_,y_,d__ in((0,-.55,(1.5,.12,.2)),(0,.55,(1.5,.12,.2)),(-.7,0,(.12,1.2,.2)),(.7,0,(.12,1.2,.2)))];Q.box((-.9,-1.38,h-.25),(1.25,.6,.08),'8cd024',r=(.5,0,0),b=.03);visor=Q.obj("Козырёк",cP);bonechild(visor,ACT["hero"][0],"faR")
CAP={}
for n in("cop","courier"):
    Q=MB();q=dict(top=0,hd=1.24,hw=1.3)
    if n=="cop":n_='1c2a55';Q.box((0,0,.13),(1.42,1.36,.26),n_,b=.06);Q.box((0,-.02,.37),(1.72,1.62,.22),n_,r=(.1,0,0),b=.09);Q.box((0,-.82,.08),(1.1,.42,.07),'0c0f1c',r=(.2,0,0),b=.03);Q.ball((0,-.72,.3),(.15,.07,.17),'ffcf45',sub=1)
    else:Q.ball((0,0,.03),(.72,.70,.42),'ff5a1f',sub=3);Q.box((0,-.8,.07),(1.0,.5,.09),'e04a12',b=.04);Q.box((0,-.6,.24),(.42,.12,.22),'ffffff',r=(-.3,0,0),b=.04)
    CAP[n]=Q.obj("Шапка "+n,cP)
Q=MB();c_='43206a'      # коготь-указатель: кончик в нуле, рука уходит вверх-назад
Q.cone((0,0,0),(0,.25,2.6),.01,.62,'fff1cf',k=8);Q.cone((0,.22,2.35),(0,.45,4.4),.74,.86,'2a1540',k=9);Q.ball((0,.45,4.4),(.95,.95,.95),'43206a',sub=2,sm=False);Q.cone((0,.45,4.4),(0,1.1,7.0),.86,1.1,'2a1540',k=9);Q.ball((0,1.6,8.0),(2.3,1.9,1.9),c_,sub=2,sm=False)
for i,x in enumerate((-1.7,-.6,1.5)):Q.ball((x,-.1,7.0),(.72,.8,.8),'43206a',sub=1,sm=False);Q.cone((x,-.3,6.8),(x*.9,.9,5.3),.62,.5,'2a1540',k=8);Q.cone((x*.9,.8,5.4),(x*.8,1.9,5.2),.42,.02,'fff1cf',k=7)
Q.cone((0,1.6,8.2),(0,8,22),1.7,2.7,'2a1540',k=12)
for i in range(420):
    t=r.random()**.9;an=r.uniform(0,6.283);R_=1.75+1.0*t;p=Vector((math.cos(an)*R_,1.8+6.4*t+math.sin(an)*R_,8.4+13*t));n_=Vector((math.cos(an),math.sin(an),-.2));L_=r.uniform(1.3,2.4);sd=n_.cross(Vector((0,0,1))).normalized()*.34;tip=p+n_*L_*.5+Vector((0,-.3,-L_))
    o=len(Q.v);Q.v+=[tuple(p+sd),tuple(p-sd),tuple(p+n_*.25-Vector((0,0,.7))),tuple(tip)];cc=r.choice(['43206a','6a35a0','9a5ad0','43206a']);Q.f+=[(o,o+2,o+1),(o,o+3,o+2),(o+1,o+2,o+3)];Q.c+=[cc]*3;Q.m+=[0]*3;Q.s+=[False]*3;Q.w+=[None]*4
claw=Q.obj("Коготь",cP)
# ---------------------------------------------------------------- свет, мир, камера
wd=bpy.data.worlds.new("Небо");s.world=wd;wd.use_nodes=True;nt=wd.node_tree;N=nt.nodes.new;K=nt.links.new
tc=N("ShaderNodeTexCoord");sp=N("ShaderNodeSeparateXYZ");K(tc.outputs["Generated"],sp.inputs[0])
def ramp(cs):
    q=N("ShaderNodeValToRGB");K(sp.outputs[2],q.inputs[0]);q.color_ramp.elements[0].position=0;q.color_ramp.elements[0].color=cs[0];q.color_ramp.elements[1].position=.55;q.color_ramp.elements[1].color=cs[1];return q
day=ramp([(.62,.84,1,1),(.10,.36,.92,1)]);nig=ramp([(.20,.13,.42,1),(.02,.02,.14,1)]);mx=N("ShaderNodeMix");mx.data_type='RGBA';K(day.outputs[0],mx.inputs[6]);K(nig.outputs[0],mx.inputs[7]);mx.inputs[0].default_value=0
bgn=nt.nodes["Background"];K(mx.outputs[2],bgn.inputs[0]);bgn.inputs[1].default_value=.95
def sun(n,rot,e,c,sh=True,ang=.06):
    l=bpy.data.lights.new(n,"SUN");l.energy=e;l.color=c;l.angle=ang;l.use_shadow=sh;o=bpy.data.objects.new(n,l);o.rotation_euler=rot;s.collection.objects.link(o);return l
key_=sun("Солнце",(.78,-.42,.25),3.3,(1,.93,.80));rim=sun("Контровой",(-1.0,.5,0),1.1,(.75,.85,1),False)
cd=bpy.data.cameras.new("Камера");cam=bpy.data.objects.new("Камера",cd);s.collection.objects.link(cam);s.camera=cam;cd.sensor_fit='VERTICAL';cd.sensor_height=32;cd.clip_end=900;cam.rotation_mode='QUATERNION'
# ---------------------------------------------------------------- анимация по планам
def action(o):
    if not o.animation_data:o.animation_data_create()
    if not o.animation_data.action:o.animation_data.action=bpy.data.actions.new(o.name)
    return o.animation_data.action
VIS={}
def vis(objs,f0,on):
    for o in objs:VIS.setdefault(o.name,[]).append((f0,on))
def crv(o,dp,i,fr,v): A.addkeys(action(o),dp,i,fr,v)
rn=random.Random(8)
blink=set()
f=30
while f<E["end"]:blink|={f,f+1,f+2};f+=rn.randrange(55,110)
allA={n:v for n,v in ACT.items()}
for q in HALL:
    f0,n=q["f0"],q["n"];fr=list(range(f0,f0+n));u=np.arange(n)/max(1,n-1);pres={a["who"]:a for a in q["actors"]}
    for w_,(arm,obs) in allA.items():
        a=pres.get(w_);vis(obs,f0,bool(a))
        if not a: continue
        if a.get("hide_at"):vis(obs,f0+int(n*a["hide_at"]),False)
        A.bake(arm,fr,a["poses"],jaw=a["jaw"])
        loc=np.array(a["loc"],float)
        for i in range(3):crv(arm,"location",i,fr,loc[:,i]);crv(arm,"scale",i,[f0],[a["sc"]])
        crv(arm,"rotation_euler",2,fr,np.radians(np.array(a["rz"],float)))
        if len(obs)>1:
            kb=obs[1].data.shape_keys
            if not kb.animation_data:kb.animation_data_create();kb.animation_data.action=bpy.data.actions.new(w_+" мимика")
            fc_=a["face"];act=kb.animation_data.action;speak=fc_.get("op",0)
            for k_ in("angry","sad","smile","wide","lookx","lookz"):A.addkeys(act,f'key_blocks["{k_}"].value',0,[f0],[fc_.get(k_,0)])
            op=np.full(n,speak);
            if speak>.6: op=speak*(.75+.35*np.sin(np.arange(n)*1.3))
            A.addkeys(act,'key_blocks["op"].value',0,fr,op);A.addkeys(act,'key_blocks["blink"].value',0,fr,[1. if x in blink else 0. for x in fr])
    # камера
    c=q["cam"];e=u*u*(3-2*u)*.5+u*.5
    if c.get("ease"):e=np.clip(u/c["ease"],0,1);e=1-(1-e)**2;e=e*.86+.14*u
    p=np.outer(1-e,c["p0"])+np.outer(e,c["p1"]);l=np.outer(1-e,c["l0"])+np.outer(e,c["l1"]);lens=c["f0"]+(c["f1"]-c["f0"])*e
    if q.get("clip"):lens=lens*(1+.035*np.abs(np.sin(np.arange(n)/30*np.pi/.545))**6)
    if q.get("sfx") in("gulp",):p[:,2]+=np.where(u>.6,.35*np.sin(np.arange(n)*2.4)*np.exp(-(u-.6)*9),0)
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
    hm_=bool(q.get("home"));ae=bool(q.get("aerial"));night=bool(q.get("night"))
    vis(home,f0,hm_);vis(stream,f0,bool(q.get("stream")));vis(arch+hall,f0,not ae);vis(aerial,f0,ae)
    cx=[np.array(c['p0'][:2]),np.array(c['p1'][:2])];near=lambda o:min(np.linalg.norm(np.array(o.location[:2])-q_*k_) for q_ in cx for k_ in(1,.85,.72))<3.4
    sc_on=not ae and not hm_ and not night;vis([o for o in side_crowd if not near(o)],f0,sc_on);vis([o for o in side_crowd if near(o)],f0,False);vis([o for o in front if abs(o.location.x)>4.6],f0,q.get('crowd') in(1,3));vis([o for o in front if abs(o.location.x)<=4.6],f0,q.get('crowd')==1)
    up=q.get("crowd")==2;half=f0+int(n*.38);vis(phones,f0,up);vis(phones_dn,f0,False)
    if up:
        for i,(a_,b_) in enumerate(zip(phones,phones_dn)):h_=half+int(rn.uniform(-6,8));vis([a_],h_,False);vis([b_],h_,True)
    for k_,o in phone.items():vis([o],f0,q.get("phone")==k_)
    vis([visor],f0,bool(q.get("visor")))
    cp=q.get("cap")
    for k_,o in CAP.items():
        on=bool(cp and cp[0]==k_);vis([o],f0,on)
        if on:
            t=np.arange(n)/30;z=np.maximum(0,6-32*t*t);b1=.61-.18
            z=np.where(t<.433,np.maximum(0,6-32*t*t),1.0*np.abs(np.sin((t-.433)*9))*np.exp(-(t-.433)*5))
            for i,v in enumerate((np.full(n,.1),np.full(n,.3),z+.13)):crv(o,"location",i,fr,v)
            crv(o,"rotation_euler",2,fr,np.minimum(t,.7)*3-1.2);crv(o,"rotation_euler",0,fr,.7*np.exp(-t*4)*np.cos(t*16))
    cw=q.get("claw");vis([claw],f0,bool(cw))
    if cw:
        t=np.arange(n)/30;k_=np.clip((t-cw["t0"])/(cw["t1"]-cw["t0"]),0,1);k_=1-(1-k_)**3;ov=np.where(t>cw["t1"],.22*np.sin((t-cw["t1"])*17)*np.exp(-(t-cw["t1"])*6),0)
        T_=np.array(cw["tip"]);F_=np.array(cw["frm"]);P_=np.outer(1-k_,F_)+np.outer(k_,T_);P_[:,2]+=ov+.10*np.sin(t*5)*(t>cw["t1"])
        for i in range(3):crv(claw,"location",i,fr,P_[:,i])
        rx_=(-.62 if not q.get("lens") else -1.75);sc=.55 if q.get("lens") else(.9 if hm_ else .8)
        crv(claw,"rotation_euler",0,[f0],[.31 if not q.get("lens") else -1.95]);crv(claw,"rotation_euler",1,[f0],[.22 if not q.get('lens') else 0]);crv(claw,"rotation_euler",2,[f0],[-.45 if q.get('lens') else 0]);[crv(claw,"scale",i,[f0],[sc]) for i in range(3)]
    for l_,d_,n_ in((key_,3.3,1.0),(rim,1.1,1.0)):
        if not l_.animation_data:l_.animation_data_create();l_.animation_data.action=bpy.data.actions.new(l_.name)
        A.addkeys(l_.animation_data.action,"energy",0,[f0],[n_ if night else d_])
        for i,(a_,b_) in enumerate(zip((1,.93,.8) if l_ is key_ else(.75,.85,1),(.55,.6,1))):A.addkeys(l_.animation_data.action,"color",i,[f0],[b_ if night else a_])
    for sock,d_,n_ in((mx.inputs[0],0,1),(bgn.inputs[1],.95,1.25)):
        sock.default_value=n_ if night else d_;sock.keyframe_insert("default_value",frame=f0)
if nt.animation_data:
    for fcv in nt.animation_data.action.fcurves:
        for k_ in fcv.keyframe_points:k_.interpolation='CONSTANT'
for n,ev in VIS.items():
    o=bpy.data.objects[n];cur=None;K_=[]
    for f,on in sorted(ev,key=lambda e:e[0]):
        if K_ and K_[-1][0]==f:K_[-1]=(f,on)
        else:K_.append((f,on))
    K_=[k for i,k in enumerate(K_) if i==0 or k[1]!=K_[i-1][1]]
    if len(K_)==1:o.hide_render=not K_[0][1];continue
    if o.animation_data and o.animation_data.action and o.animation_data.action.users>1:
        o.animation_data.action=o.animation_data.action.copy();o.animation_data.action_slot=o.animation_data.action.slots[0]
    act=action(o);fcv=act.fcurves.new("hide_render");fcv.keyframe_points.add(len(K_))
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
for q in HALL:s.timeline_markers.new(q["name"],frame=q["f0"])
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath="/home/claude/ep03/Town-E05.blend",compress=True)
print("BUILT",len(bpy.data.objects),E["end"])
