"""Сцена серий «В этом городе» (Blender): реквизит, дома, толпа, небо, свет, актёры, камера, видимость, сохранение.
Серия: from stage import *; init(папка); …строит наборы…; play(hook); save(имя)"""
import bpy,sys,pickle,math,random,numpy as np
sys.path.insert(0,"/home/claude/town")
import models as M,anim_io as A,cast
from models import MB,lin
from mathutils import Vector,Matrix,Euler
class _G:pass
G=_G();pi=math.pi
FPATH="/home/claude/town/banner.ttf"
def init(ep,seed=6):
    G.ep=ep;G.E=pickle.load(open(ep+"/ep.pkl","rb"));G.SH=G.E["shots"];bpy.ops.wm.read_factory_settings(use_empty=True);G.s=bpy.context.scene;G.C={};G.r=random.Random(seed);G.VIS={};G.font=bpy.data.fonts.load(FPATH);G.ACT={};G.beat={};G.L={}
    return G.SH
def coll(n):
    if n not in G.C:c=bpy.data.collections.new(n);G.s.collection.children.link(c);G.C[n]=c
    return G.C[n]
def text(t,loc,h,c,col="Надписи",rot=(pi/2,0,0),ex=.03,sp=.95,emit=0,align='CENTER'):
    d=bpy.data.curves.new("Надпись","FONT");d.body=t;d.font=G.font;d.align_x=align;d.align_y='CENTER';d.size=h;d.extrude=ex;d.space_line=sp;n="T"+c+("e" if emit else "")
    m=bpy.data.materials.get(n)
    if not m:
        m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=lin(c);b.inputs["Roughness"].default_value=.7
        if emit:b.inputs["Emission Color"].default_value=lin(c);b.inputs["Emission Strength"].default_value=emit
    d.materials.append(m);o=bpy.data.objects.new("Надпись",d);o.location=loc;o.rotation_euler=rot;coll(col).objects.link(o);return o
def inst(me,loc,rz=0,sc=1,col="Город",n="Копия",rot=None):
    o=bpy.data.objects.new(n,me);o.location=loc;o.rotation_euler=rot or (0,0,rz);o.scale=(sc,)*3 if not isinstance(sc,tuple) else sc;coll(col).objects.link(o);return o
def obj(B,n,col="Город"):return B.obj(n,coll(col))
def mesh(B,n):o=B.obj(n,coll("Город"));me=o.data;bpy.data.objects.remove(o);return me
def glow(c,e,n=None):
    n=n or f"Свечение{c}{e}";m=bpy.data.materials.get(n)
    if not m:m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=lin(c);b.inputs["Emission Color"].default_value=lin(c);b.inputs["Emission Strength"].default_value=e
    return m
def glass(c,a=.3,e=0.):
    n=f"Стекло{c}{a}{e}";m=bpy.data.materials.get(n)
    if not m:
        m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=lin(c);b.inputs["Alpha"].default_value=a;b.inputs["Roughness"].default_value=.1
        if e:b.inputs["Emission Color"].default_value=lin(c);b.inputs["Emission Strength"].default_value=e
        try:m.surface_render_method='BLENDED'
        except Exception:pass
    return m
def ray(c,a=.08,e=1.):
    """материал луча света: прозрачность × свечение, сила берётся из цвета вершин (ярче у источника)"""
    n=f"ЛучМат{c}{a}{e}";m=bpy.data.materials.get(n)
    if not m:
        m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();N=nt.nodes.new;K=nt.links.new;o=N("ShaderNodeOutputMaterial");x=N("ShaderNodeMixShader");t=N("ShaderNodeBsdfTransparent");g=N("ShaderNodeEmission");g.inputs[0].default_value=lin(c);g.inputs[1].default_value=e;v=N("ShaderNodeVertexColor");v.layer_name="Col";k=N("ShaderNodeMath");k.operation='MULTIPLY';k.inputs[1].default_value=a;K(v.outputs[0],k.inputs[0]);K(k.outputs[0],x.inputs[0]);K(t.outputs[0],x.inputs[1]);K(g.outputs[0],x.inputs[2]);K(x.outputs[0],o.inputs[0])
        try:m.surface_render_method='BLENDED'
        except Exception:pass
    return m
def beamcone(n,top,bot,r0,r1,c,a,e=1.,k=40,fade=.75,cuts=10):
    """луч света: конус без крышек, гаснет к земле"""
    B=MB();t_,b_=Vector(top),Vector(bot);qv=(b_-t_).to_track_quat('Z','Y');v=[];f=[];cc=[]
    for j in range(cuts+1):
        u=j/cuts;P=t_.lerp(b_,u);rr=r0+(r1-r0)*u
        for i in range(k):v.append(tuple(P+qv@Vector((rr*math.cos(2*pi*i/k),rr*math.sin(2*pi*i/k),0))))
    for j in range(cuts):
        g=f"{int(255*(1-fade*(j+.5)/cuts)**(1/2.2)):02x}"
        for i in range(k):f.append((j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i));cc.append(g*3)
    B.add(v,f,cc,sm=True);o=paint(B.obj("Луч "+n,coll("Город")),ray(c,a,e));o.visible_shadow=False;return o
def paint(o,m):o.data.materials.clear();o.data.materials.append(m);return o
# ================================================================ готовые вещи
def house(wall,h=11,w=7.6,seed=0,lit=False):
    """дом с фронтоном, лицом к −Y"""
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
def houses():
    """(дневные, ночные) меши домов"""
    if not hasattr(G,"hv"):G.hv=[mesh(house(w,h,seed=i),f"Дом{i}") for i,(w,h) in enumerate(HP)];G.hn=[mesh(house(w,h,seed=i,lit=True),f"ДомН{i}") for i,(w,h) in enumerate(HP)]
    return G.hv,G.hn
def school(w='f0c878'):
    """школа 27×8×11, лицом к −Y, вывеску ставить на (0,-4.62,12.65)"""
    B=MB();B.box((0,0,5.5),(27,8,11),w,b=.05);B.box((0,0,.8),(27.3,8.3,1.6),'a8584a',b=.05);B.box((0,0,11.2),(27.8,8.8,.6),'fff4e0',b=.06);B.box((0,-3.3,12.6),(9.4,2.4,3.4),w,b=.05);B.box((0,-3.4,14.4),(10,2.8,.4),'fff4e0',b=.05)
    for f in range(2):
        for i in range(8):
            x=-11.8+i*3.37
            if abs(x)<2.6 and f==0:continue
            z=3.9+f*4.2;B.box((x,-4.04,z),(2.3,.12,2.7),'fff4e0');B.box((x,-4.12,z),(1.95,.1,2.35),'8fd0ea');B.box((x,-4.18,z),(.10,.06,2.35),'fff4e0');B.box((x,-4.18,z+.3),(1.95,.06,.10),'fff4e0')
    B.box((0,-4.1,2.4),(3.8,.3,4.6),'fff4e0',b=.05);B.box((0,-4.3,2.2),(3.1,.12,4.1),'8a4a34');B.box((0,-4.38,2.2),(.10,.06,4.1),'5a2f22');[B.box((0,-5.2-i*.7,.55-.2*i),(5.6,.75,.3),'cfc2ae') for i in range(3)];B.cone((0,-3.3,14.4),(0,-3.3,19),.10,.08,'8d95a3',k=6);B.box((1.3,-3.3,18.2),(2.6,.06,1.5),'e8463c');return B
def towers():
    """меши высоток"""
    if hasattr(G,"tw"):return G.tw
    G.tw=[];r=random.Random(8)
    for i,(c,g) in enumerate([('e8d5b0','4f7fb8'),('9db7d8','2f5a96'),('f0dcc0','5a8fc0'),('b7c4dc','3a6aa8')]):
        B=MB();h=46+8*i;B.box((0,0,h/2),(13,11,h),c);B.box((0,0,h+.6),(13.6,11.6,1.2),'d8cdbb')
        for z in range(3,h-2,3):
            for x in range(5):B.box((-5+x*2.5,-5.55,z),(1.7,.1,1.8),r.choice([g,g,'9fd0ea']))
        G.tw.append(mesh(B,f"Высотка{i}"))
    return G.tw
def greens():
    """(лиственное, ель, [трава], [цветы])"""
    if hasattr(G,"gr"):return G.gr
    r=random.Random(9);B=MB();B.cone((0,0,0),(0,0,2.6),.35,.25,'7a5236',k=7)
    for p,d_ in(((0,0,4),(1.9,1.8,1.7)),((.9,.2,3.4),(1.2,1.2,1.1)),((-.9,-.2,3.5),(1.3,1.2,1.2))):B.ball(p,d_,r.choice(['63b04a','7cc458','55a046']),sub=2,sm=False)
    tree=mesh(B,"Дерево");B=MB();B.cone((0,0,0),(0,0,1.4),.3,.25,'6a4526',k=6)
    for i,(z,rr) in enumerate(((1.0,1.7),(2.4,1.35),(3.7,.95))):B.cone((0,0,z),(0,0,z+2.1),rr,.03,['2f7a3e','3a8c48','4a9c54'][i],k=8)
    pine=mesh(B,"Ель");g=[]
    for k in range(3):
        B=MB();q=random.Random(k+30)
        for i in range(16):x,y=q.uniform(-.8,.8),q.uniform(-.8,.8);h=q.uniform(.7,1.7);B.cone((x,y,0),(x+q.uniform(-.35,.35),y+q.uniform(-.3,.3),h),.10,.005,q.choice(['5fa83c','6fbb48','4f9434','82c858']),k=4)
        g.append(mesh(B,f"Трава{k}"))
    fl=[]
    for c in('e8463c','ffd23c','ffffff','ff8ac0'):
        B=MB();B.cone((0,0,0),(0,0,1.25),.05,.04,'4f9434',k=5)
        for i in range(6):a=i*pi/3;B.ball((.26*math.cos(a),.26*math.sin(a),1.3),(.22,.22,.08),c,sub=1)
        B.ball((0,0,1.36),(.17,.17,.10),'ffb02e' if c!='ffd23c' else 'b8641c',sub=1);fl.append(mesh(B,"Цветок"))
    G.gr=(tree,pine,g,fl);return G.gr
def clouds(n=40,c=(0,40),R0=(230,340),z=(60,170),sc=(6,12),col="Небо",tint=(.75,.87,1,1)):
    r=random.Random(12);B=MB()
    for i in range(6):B.ball((r.uniform(-2.4,2.4),r.uniform(-1,1),r.uniform(-.5,1.2)),(r.uniform(1.6,2.6),1.5,r.uniform(1.2,1.9)),'ffffff',sub=3)
    for x in range(-3,4):B.ball((x*1.25,0,-.6),(1.4,1.3,.9),'ffffff',sub=3)
    cl=mesh(B,"Облако");m=bpy.data.materials.new("Облако");m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=(1,1,1,1);b.inputs["Roughness"].default_value=1;b.inputs["Emission Color"].default_value=tint;b.inputs["Emission Strength"].default_value=.35;cl.materials.clear();cl.materials.append(m);G.cloudmesh=cl;o=[]
    for i in range(n):an=r.uniform(-pi,pi);R_=r.uniform(*R0);o.append(inst(cl,(c[0]+math.sin(an)*R_,c[1]+math.cos(an)*R_,r.uniform(*z)),-an+r.uniform(-.4,.4),r.uniform(*sc),col,"Облако"));o[-1].visible_shadow=False
    return o
def person(seed,mode,visor=None):
    """житель толпы (один меш): mode 0 руки вниз, 1 обе вверх, 3 одна вверх"""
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
    if visor:cast.visor(B,dict(top=5.70,hw=1.30,hd=1.24),visor)
    return B
def people():
    """([руки вверх]*16, [руки вниз]*8)"""
    if not hasattr(G,"pp"):G.pp=([mesh(person(k+10*m,m),"Житель") for m in(1,3) for k in range(8)],[mesh(person(50+k,0),"Житель") for k in range(8)])
    return G.pp
def folk(me,x,y,z=0,look=(0,0),bounce=True,sc=1,col="Толпа",jump=(.3,.7),per=(13,14,16)):
    r=G.r
    if not hasattr(G,"jumps"):
        G.jumps=[]
        for i in range(10):
            a=bpy.data.actions.new(f"Прыжок{i}");f=a.fcurves.new("delta_location",index=2);pr=r.choice(per);ph=r.randrange(pr)
            for k_,(xx,v) in enumerate([(0,0),(pr/2,r.uniform(*jump)),(pr,0)]):p=f.keyframe_points.insert(xx-ph,v);p.interpolation='SINE';p.easing='EASE_OUT' if k_==0 else 'EASE_IN'
            f.modifiers.new('CYCLES');G.jumps.append(a)
    o=inst(me,(x,y,z),math.atan2(look[1]-y,look[0]-x)+pi/2+r.uniform(-.25,.25),sc*r.uniform(.9,1.05),col,"Житель")
    if bounce:o.animation_data_create();a=r.choice(G.jumps);o.animation_data.action=a;o.animation_data.action_slot=a.slots[0]
    return o
def room(X,Y=0,wall='e6bf84',side='dcb378',floor=('b0713e','a3663a','bb7d48'),dot='f6dba0',w=17.4,h=10,rug=('d8343a','fff3da','2f6fc0','fff3da','d8343a'),rugc=(2.2,1.2),gable=True,seed=5,col="Комната",beam='8a5a34'):
    """комната-диорама, открыта к −Y: задняя стена y=Y+8"""
    r=random.Random(seed);B=MB()
    for i in range(18):B.box((X-8.5+i,Y+.5,-.1),(.97,20,.2),floor[i%3])
    B.box((X,Y+8.2,h/2),(w,.4,h),wall);[B.box((X+sx*w/2,Y+.5,h/2),(.4,20,h),side) for sx in(-1,1)]
    if gable:
        for i in range(6):B.box((X,Y+8.2,h+.4+i*.9),(w-2.7*(i+.5),.4,.92),wall)
        for sx in(-1,1):B.box((X+sx*4.4,Y+.5,h+2.7),(10.6,20,.3),beam,r=(0,sx*.56,0))
        for k in range(4):
            for sx in(-1,1):B.box((X+sx*4.35,Y-7+k*5,h+2.35),(10.4,.5,.5),'6a4224',r=(0,sx*.56,0),b=.05)
    else:B.box((X,Y+.5,h+.2),(w,20,.4),beam)
    for i in range(60):
        x=r.uniform(-8,8);z=r.uniform(1.8,h+(3 if gable else -.5))
        if z<h+((w/2-abs(x))*.6 if gable else 0):B.box((X+x,Y+7.98,z),(.24,.04,.24),dot,r=(0,.785,0))
    B.box((X,Y+7.9,.4),(w-.2,.2,.8),beam)
    for k,c in enumerate(rug or []):rr=4.4-k*.7;B.cone((X+rugc[0],Y+rugc[1],0),(X+rugc[0],Y+rugc[1],.05+.012*(k*.7+.2)),rr,rr,c,k=48)
    return B
def bed(B,bx,by,quilt=True,cols=('d8343a','f6e7c8','2f6fc0','f6e7c8','ffcf4a','f6e7c8','3f8f4a'),col="Комната"):
    """кровать в меше B; возвращает одеяло отдельным объектом (ось у изголовья)"""
    for sx in(-1,1):
        for yy in(-1,1):B.box((bx+sx*2.9,by+yy*3.6,1.5),(.5,.5,3.0 if yy<0 else 4.6),'8a5228',b=.06)
    B.box((bx,by,.95),(5.8,7.2,.5),'9c6234',b=.05);B.box((bx,by+3.6,2.7),(5.4,.3,2.6),'a86c3a',b=.05);B.box((bx,by-3.6,1.7),(5.4,.3,1.4),'a86c3a',b=.05);B.box((bx,by,1.42),(5.3,6.9,.62),'fbf4e6',b=.12);B.box((bx,by+2.5,1.92),(3.2,1.5,.5),'ffffff',b=.20)
    if not quilt:return None
    Q=MB();n_=7
    for i in range(n_):
        for j in range(8):Q.box((-2.65+(i+.5)*5.3/n_,-(j+.5)*.78,.10+.05*math.sin(i*1.7+j)),(5.3/n_+.02,.80,.22),cols[(i*2+j*3)%7],b=.05)
    q=Q.obj("Одеяло",coll(col));q.location=(bx,by+2.6,1.76);return q
# ================================================================ небо и свет
RAMP=dict(day=[(0,(.62,.84,1)),(.55,(.10,.36,.92))],night=[(0,(.16,.17,.46)),(.5,(.02,.03,.16))],dawn=[(0,(1,.56,.26)),(.16,(1,.70,.46)),(.42,(.62,.66,.92)),(.8,(.26,.40,.80))],
 toxic=[(0,(.55,.95,.35)),(.5,(.10,.35,.12))],red=[(0,(.95,.30,.16)),(.5,(.25,.03,.10))],violet=[(0,(.62,.40,.95)),(.5,(.12,.05,.35))],
 glass=[(0,(.13,.34,.62)),(.18,(.07,.17,.44)),(.55,(.02,.05,.20))],
 teal=[(0,(.16,.62,.62)),(.45,(.02,.17,.25))],rust=[(0,(1,.52,.16)),(.45,(.62,.20,.04))],void=[(0,(.012,.014,.03)),(.5,(.002,.002,.008))])
# режим: солнце (сила, цвет, поворот), контровой (сила, цвет), яркость неба
MODE=dict(day=(3.3,(1,.93,.8),(.78,-.42,.25),1.1,(.75,.85,1),.95),night=(1.0,(.50,.60,1),(.70,-.50,.35),.9,(.55,.62,1),1.15),dawn=(3.5,(1,.74,.46),(1.02,-.30,.55),1.3,(.70,.76,1),.95),room=(.0,(1,.9,.8),(.78,-.42,.25),.12,(1,.85,.7),.55),
 toxic=(1.6,(.70,1,.55),(.78,-.42,.25),1.2,(.5,1,.6),.8),red=(1.5,(1,.55,.40),(.78,-.42,.25),1.3,(1,.4,.35),.8),violet=(1.3,(.80,.65,1),(.78,-.42,.25),1.2,(.7,.5,1),.9),
 den=(1.75,(1,.92,.80),(.78,-.42,.25),.8,(1,.86,.72),.75),dusk=(.50,(1,.72,.52),(.90,-.50,.30),.75,(.52,.60,1),.42),
 glass=(2.35,(.93,.97,1),(.70,-.34,.12),1.15,(.45,.62,1),1.05),
 split=(2.7,(1,.95,.88),(.82,-.10,.06),.7,(.9,.9,1),.80),void=(.10,(.6,.7,1),(.78,-.42,.25),.16,(.6,.7,1),.6))
def sky(modes=("day","night","dawn")):
    """небо с переключением режимов; sky_set(mode, кадр)"""
    wd=bpy.data.worlds.new("Небо");G.s.world=wd;wd.use_nodes=True;nt=wd.node_tree;Nn=nt.nodes.new;K=nt.links.new;tc=Nn("ShaderNodeTexCoord");sp=Nn("ShaderNodeSeparateXYZ");K(tc.outputs["Generated"],sp.inputs[0]);G.nt=nt;last=None;G.mixers={}
    for m in modes:
        def ramp(cs):
            q=Nn("ShaderNodeValToRGB");K(sp.outputs[2],q.inputs[0]);e=q.color_ramp.elements;e[0].position=cs[0][0];e[0].color=cs[0][1]+(1,);e[1].position=cs[-1][0];e[1].color=cs[-1][1]+(1,)
            for p,c in cs[1:-1]:n=e.new(p);n.color=c+(1,)
            return q
        if m=="split":            # небо двух цветов: x<0 и x>0
            g_=Nn("ShaderNodeMath");g_.operation='GREATER_THAN';K(sp.outputs[0],g_.inputs[0]);g_.inputs[1].default_value=0.;qa,qb=ramp(RAMP["teal"]),ramp(RAMP["rust"]);q=Nn("ShaderNodeMix");q.data_type='RGBA';K(g_.outputs[0],q.inputs[0]);K(qa.outputs[0],q.inputs[6]);K(qb.outputs[0],q.inputs[7]);out=q.outputs[2]
        else:q=ramp(RAMP[m]);out=q.outputs[0]
        if last is None:last=out
        else:x=Nn("ShaderNodeMix");x.data_type='RGBA';K(last,x.inputs[6]);K(out,x.inputs[7]);x.inputs[0].default_value=0;G.mixers[m]=x;last=x.outputs[2]
    G.bg=nt.nodes["Background"];K(last,G.bg.inputs[0]);G.modes=modes
    G.sun=light("SUN","Солнце",(0,0,0),3.3,(1,.93,.8),(.78,-.42,.25),True,.06);G.rim=light("SUN","Контровой",(0,0,0),1.1,(.75,.85,1),(-1.0,.5,0))
def light(kind,n,loc,e,c,rot=(0,0,0),sh=False,size=.3,spot=1.2,blend=.6,at=None):
    l=bpy.data.lights.new(n,kind);l.energy=e;l.color=c;l.use_shadow=sh
    if kind=="SUN":l.angle=size
    else:l.shadow_soft_size=size
    if kind=="SPOT":l.spot_size=spot;l.spot_blend=blend
    o=bpy.data.objects.new(n,l);o.location=loc;o.rotation_euler=rot;G.s.collection.objects.link(o)
    if at is not None:aim(o,at)
    return o
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler();return o
def sky_set(q,f0):
    """режим света на план: q['light'] или по set/night/dawn; q['sunk'] множитель солнца, q['sunrot'] поворот, q['amb'] множитель неба"""
    m=q.get("light") or("room" if q.get("indoor") else "night" if q.get("night") else "dawn" if q.get("dawn") else "day");P=MODE[m];sk=q.get("sky") or("night" if m=="room" and "night" in G.modes else m if m in G.modes else G.modes[0])
    sk_=q.get("sunk",1);sk_=sk_ if isinstance(sk_,(list,tuple)) else [sk_];A.addkeys(action(G.sun.data),"energy",0,list(range(f0,f0+len(sk_))),[P[0]*v for v in sk_]);A.addkeys(action(G.rim.data),"energy",0,[f0],[P[3]*q.get("rimk",1)]);rot=q.get("sunrot") or P[2]
    for i in range(3):A.addkeys(action(G.sun.data),"color",i,[f0],[P[1][i]]);A.addkeys(action(G.rim.data),"color",i,[f0],[P[4][i]]);crv(G.sun,"rotation_euler",i,[f0],[rot[i]])
    on=True
    for n in reversed(G.modes[1:]):x=G.mixers[n];v=1 if(n==sk) else 0;x.inputs[0].default_value=v;x.inputs[0].keyframe_insert("default_value",frame=f0)
    G.bg.inputs[1].default_value=P[5]*q.get("amb",1);G.bg.inputs[1].keyframe_insert("default_value",frame=f0)
def sunto(n,d,e,c,sh=False,ang=.06):
    """солнце, светящее вдоль вектора d"""
    o=light("SUN",n,(0,0,0),e,c,(0,0,0),sh,ang);o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler();return o
# ================================================================ анимация
def action(o):
    if not o.animation_data:o.animation_data_create()
    if not o.animation_data.action:o.animation_data.action=bpy.data.actions.new(o.name)
    return o.animation_data.action
def vis(objs,f0,on):
    for o in objs:G.VIS.setdefault(o.name,[]).append((f0,bool(on)))
def crv(o,dp,i,fr,v):A.addkeys(action(o),dp,i,fr,v)
def key(o,dp,i,fr,v):
    v=np.asarray(v,float);crv(o,dp,i,fr,np.full(len(fr),v) if v.ndim==0 else v)
def key3(o,dp,fr,v):
    """v: [n,3] или 3 массива"""
    v=np.asarray(v,float);v=v if v.shape==(len(fr),3) else v.T
    for i in range(3):crv(o,dp,i,fr,v[:,i])
def bonechild(o,arm,bone):
    pb=arm.data.bones[bone];o.parent=arm;o.parent_type='BONE';o.parent_bone=bone;o.matrix_parent_inverse=(pb.matrix_local@Matrix.Translation((0,pb.length,0))).inverted();return o
def cast_all(make):
    """make: {имя: функция(имя, коллекция, размеры) → (арматура, [тело, лицо])}; прочие — люди из SPEC"""
    cA=coll("Актёры");E=G.E
    for n in sorted({a["who"] for q in G.SH for a in q["actors"]}):
        D=E["DIM"].get(n,E["DIM"]["human"]);G.ACT[n]=make[n](n,cA,D) if n in make else M.human(n,cA,D,M.SPEC[n])
    return G.ACT
def camera():
    cd=bpy.data.cameras.new("Камера");cam=bpy.data.objects.new("Камера",cd);G.s.collection.objects.link(cam);G.s.camera=cam;cd.sensor_fit='VERTICAL';cd.sensor_height=32;cd.clip_end=1500;cam.rotation_mode='QUATERNION';G.cam=cam;return cam
def play(hook,pre=None):
    """проигрывает планы: актёры → камера → свет → hook(q,x), где x: f0,n,fr,u,t,p(камера),l(цель),pres(актёры)"""
    sm=lambda u:u*u*(3-2*u);cam=G.cam;cd=cam.data
    for q in G.SH:
        x=_G();x.f0=f0=q["f0"];x.n=n=q["n"];x.fr=fr=list(range(f0,f0+n));x.u=u=np.arange(n)/max(1,n-1);x.t=t=np.arange(n)/30;x.pres=pres={a["who"]:a for a in q["actors"]}
        if pre:pre(q,x)
        for w_,(arm,obs) in G.ACT.items():
            a=pres.get(w_);vis(obs,f0,bool(a))
            if not a:continue
            loc=np.array(a["loc"],float);rz=np.radians(np.array(a["rz"],float));sc=a["sc"];A.bake(arm,fr,a["poses"],jaw=a["jaw"] or [0.]*n)
            for i in range(3):crv(arm,"location",i,fr,loc[:,i]);crv(arm,"scale",i,[f0] if np.isscalar(sc) else fr,[sc] if np.isscalar(sc) else sc)
            crv(arm,"rotation_euler",2,fr,rz);kb=obs[1].data.shape_keys
            if any(q2.get("rx") for s2 in G.SH for q2 in s2["actors"] if q2["who"]==w_):crv(arm,"rotation_euler",0,fr,np.radians(np.array(a["rx"],float)) if a.get("rx") else np.zeros(n))
            if not kb.animation_data:kb.animation_data_create();kb.animation_data.action=bpy.data.actions.new(w_+" мимика")
            act=kb.animation_data.action
            for k_,v_ in a["face"].items():
                if k_ in kb.key_blocks:A.addkeys(act,f'key_blocks["{k_}"].value',0,fr,v_)
        c=q["cam"];e=sm(u)*.5+u*.5;ez=c.get("ease");e=(1-(1-u)**3) if ez=="out" else u**2 if ez=="in" else e;p=np.outer(1-e,c["p0"])+np.outer(e,c["p1"]);l=np.outer(1-e,c["l0"])+np.outer(e,c["l1"]);lens=c["f0"]+(c["f1"]-c["f0"])*e
        if c.get("follow"):      # камера едет за актёром: follow=(кто, dx,dy,dz камеры, высота взгляда)
            w,dx,dy,dz,hz=c["follow"];L=np.array(pres[w]["loc"],float);m_=int(c.get("fsm",9));k=np.ones(m_)/m_;L=np.stack([np.convolve(np.pad(L[:,i],m_//2,mode="edge"),k,"valid") for i in range(3)],1);p=L+np.array([dx,dy,dz])+np.outer(e,np.array(c["p1"])-np.array(c["p0"]));l=L+np.array([0,0,hz])
        if q.get("dance") and q["dance"][0] in G.beat:Pb,ph=G.beat[q["dance"][0]];lens=lens*(1+.026*np.exp(-5.5*(((t+q["dance"][1]-ph)/Pb)%1)))
        for z in q.get("thump") or []:k=np.where(t>z,np.exp(-(t-z)*11),0);p[:,2]+=.22*q.get("thumpk",1)*np.sin((t-z)*46)*k
        if q.get("quake"):g=q["quake"]*np.minimum(1,t*3);p[:,0]+=.16*g*np.sin(t*41);p[:,2]+=.13*g*np.sin(t*53+1);l[:,0]+=.22*g*np.sin(t*37+2)
        if q.get("flash"):lens=lens*(1+.10*np.exp(-t*9))
        x.p,x.l,x.lens=p,l,np.asarray(lens,float)*np.ones(n);hook(q,x);p,l,lens=x.p,x.l,x.lens
        Qs=[];last=None
        for i in range(n):
            z_=(Vector(l[i])-Vector(p[i])).to_track_quat('-Z','Y')
            if q.get("roll"):z_=z_@Euler((0,0,math.radians(q["roll"][i] if isinstance(q["roll"],(list,tuple)) else q["roll"]))).to_quaternion()
            if last and last.dot(z_)<0:z_.negate()
            last=z_.copy();Qs.append(z_[:])
        Qs=np.array(Qs)
        for i in range(3):crv(cam,"location",i,fr,p[:,i])
        for i in range(4):crv(cam,"rotation_quaternion",i,fr,Qs[:,i])
        if not cd.animation_data:cd.animation_data_create();cd.animation_data.action=bpy.data.actions.new("Объектив")
        A.addkeys(cd.animation_data.action,"lens",0,fr,lens);sky_set(q,f0)
def _fix(x):
    if x and x.animation_data and x.animation_data.action and x.animation_data.action_slot is None and x.animation_data.action.slots:x.animation_data.action_slot=x.animation_data.action.slots[0]
def save(name,samples=12,shadow=.5):
    s=G.s
    if G.nt.animation_data:
        for f in G.nt.animation_data.action.fcurves:
            for k in f.keyframe_points:k.interpolation='CONSTANT'
    for n,ev in G.VIS.items():
        o=bpy.data.objects[n];K_=[]
        for f,on in sorted(ev,key=lambda e:e[0]):
            if K_ and K_[-1][0]==f:K_[-1]=(f,on)
            else:K_.append((f,on))
        K_=[k for i,k in enumerate(K_) if i==0 or k[1]!=K_[i-1][1]]
        if len(K_)==1:o.hide_render=not K_[0][1];continue
        if o.animation_data and o.animation_data.action and o.animation_data.action.users>1:o.animation_data.action=o.animation_data.action.copy();o.animation_data.action_slot=o.animation_data.action.slots[0]
        fc=action(o).fcurves.new("hide_render");fc.keyframe_points.add(len(K_))
        for p,(f,on) in zip(fc.keyframe_points,K_):p.co=(f,0 if on else 1);p.interpolation='CONSTANT'
    for o in bpy.data.objects:
        _fix(o);_fix(o.data)
        if o.type=='MESH':_fix(o.data.shape_keys)
    s.render.engine='BLENDER_EEVEE_NEXT';ev=s.eevee;ev.taa_render_samples=samples;ev.shadow_resolution_scale=shadow;ev.use_shadows=True;ev.shadow_ray_count=1;ev.shadow_step_count=4;ev.use_raytracing=False
    try:ev.use_fast_gi=True;ev.fast_gi_method='AMBIENT_OCCLUSION_ONLY';ev.fast_gi_distance=3
    except Exception as x:print(x)
    s.render.use_motion_blur=True;s.render.motion_blur_shutter=.4;s.render.motion_blur_position='START';ev.motion_blur_steps=1
    s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=.0
    s.render.resolution_x,s.render.resolution_y=1080,1920;s.render.fps=30;s.frame_start=1;s.frame_end=G.E["end"];s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.use_sequencer=False
    for q in G.SH:s.timeline_markers.new(q["name"],frame=q["f0"])
    bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=f"{G.ep}/{name}.blend",compress=True);print("BUILT",len(bpy.data.objects),G.E["end"])
