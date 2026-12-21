"""Модели: человечки, пёс, монстр, город. Всё геометрией, цвет — атрибут вершин, один материал + светящийся."""
import bpy,bmesh,math,random,numpy as np
from mathutils import Vector,Matrix,Euler
BONES=["hips","chest","head","uaR","faR","uaL","faL","thR","shR","ftR","thL","shL","ftL"]
def rest(D):
    z=D["hipz"];s=z+D["shz"];r={"hips":(0,0,z),"chest":(0,0,z+D["waist"]),"head":(0,0,z+D["neck"])}
    for n,x in(("R",-1),("L",1)):
        r["ua"+n]=(x*D["shx"],0,s);r["fa"+n]=(x*D["shx"],0,s-D["ua"]);r["th"+n]=(x*D["hipw"],0,z);r["sh"+n]=(x*D["hipw"],0,z-D["th"]);r["ft"+n]=(x*D["hipw"],0,D["ank"])
    return r
def lin(h): return tuple(((int(h[i:i+2],16)/255)+.0)**2.2 for i in(0,2,4))+(1,)
MATS=[]
def materials():
    if MATS: return MATS
    for n,em in(("Цвет",0),("Свет",1)):
        m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;b=nt.nodes["Principled BSDF"];a=nt.nodes.new("ShaderNodeVertexColor");a.layer_name="Col"
        nt.links.new(a.outputs[0],b.inputs["Base Color"]);b.inputs["Roughness"].default_value=.62;b.inputs["Specular IOR Level"].default_value=.28
        if em: nt.links.new(a.outputs[0],b.inputs["Emission Color"]);b.inputs["Emission Strength"].default_value=1.6
        MATS.append(m)
    return MATS
def smooth(a,b,x): t=min(1,max(0,(x-a)/(b-a)));return t*t*(3-2*t)
class MB:
    def __init__(s): s.v=[];s.f=[];s.c=[];s.m=[];s.s=[];s.w=[]
    def add(s,v,f,c,w=None,m=0,sm=False):
        o=len(s.v);s.v+=[tuple(p) for p in v];s.f+=[tuple(i+o for i in q) for q in f];cc=c if isinstance(c,list) else [c]*len(f);s.c+=cc;s.m+=[m]*len(f);s.s+=[sm]*len(f)
        s.w+=[(w(p) if callable(w) else w) for p in v]
    def bm(s,bm,c,w=None,m=0,sm=False,M=None):
        if M is not None: bm.transform(M)
        bm.verts.index_update();s.add([v.co[:] for v in bm.verts],[[v.index for v in f.verts] for f in bm.faces],c,w,m,sm);bm.free()
    def box(s,p,d,c,w=None,r=(0,0,0),b=0,m=0,seg=2):
        bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=d,verts=bm.verts)
        if b: bmesh.ops.bevel(bm,geom=bm.edges[:]+bm.verts[:],offset=b,segments=seg,affect='EDGES',profile=.5)
        s.bm(bm,c,w,m,False,Matrix.Translation(p)@Euler(r).to_matrix().to_4x4())
    def ball(s,p,d,c,w=None,sub=2,m=0,sm=True,r=(0,0,0)):
        bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1);bmesh.ops.scale(bm,vec=d,verts=bm.verts);s.bm(bm,c,w,m,sm,Matrix.Translation(p)@Euler(r).to_matrix().to_4x4())
    def cone(s,a,b,r0,r1,c,w=None,k=10,m=0,sm=False):
        a,b=Vector(a),Vector(b);q=(b-a).to_track_quat('Z','Y');v=[];n=k
        for P,r in((a,r0),(b,max(r1,1e-4))):
            for i in range(n):v.append(P+q@Vector((math.cos(2*math.pi*i/n)*r,math.sin(2*math.pi*i/n)*r,0)))
        s.add(v,[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],c,w,m,sm)
    def limb(s,x,y,z0,z1,wx,wy,cf,wf,ch=.10,step=.1,taper=None):
        """гнущаяся конечность: кольца вдоль z, скруглённые углы; cf(z) — цвет"""
        n=max(2,int(abs(z0-z1)/step));Z=[z0+(z1-z0)*i/n for i in range(n+1)];v=[];f=[];c=[]
        Z=[z0]+Z+[z1]
        for i,z in enumerate(Z):
            k=taper(z) if taper else 1
            e=.86 if i in(0,len(Z)-1) else 1
            a,b=wx/2*k*e,wy/2*k*e;h=ch
            v+=[(x+px,y+py,z) for px,py in((-a+h,-b),(a-h,-b),(a,-b+h),(a,b-h),(a-h,b),(-a+h,b),(-a,b-h),(-a,-b+h))]
        for i in range(len(Z)-1):
            for j in range(8):
                q=(i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j);f.append(q if z1>z0 else q[::-1]);c.append(cf((Z[i]+Z[i+1])/2))
        cap=tuple(range(8));e=(len(Z)-1)*8
        f+=[cap[::-1] if z1>z0 else cap,tuple(range(e,e+8)) if z1>z0 else tuple(range(e,e+8))[::-1]];c+=[cf(z0),cf(z1)]
        s.add(v,f,c,wf)
    def obj(s,name,col,arm=None):
        me=bpy.data.meshes.new(name);me.from_pydata(s.v,[],s.f);
        for m in materials(): me.materials.append(m)
        me.polygons.foreach_set("material_index",s.m);me.polygons.foreach_set("use_smooth",s.s)
        ca=me.color_attributes.new("Col","FLOAT_COLOR","CORNER");arr=np.zeros((len(me.loops),4),np.float32);cache={}
        L=np.zeros(len(me.polygons),int);me.polygons.foreach_get("loop_total",L);cl=np.array([cache.setdefault(c,lin(c)) for c in s.c],np.float32)
        ca.data.foreach_set("color",np.repeat(cl,L,axis=0).ravel());me.update()
        o=bpy.data.objects.new(name,me);col.objects.link(o)
        if arm:
            G={}
            for i,w in enumerate(s.w):
                for b,k in(w if isinstance(w,dict) else {w:1}).items():
                    if k>.002: G.setdefault(b,{}).setdefault(round(k,3),[]).append(i)
            for b,q in G.items():
                g=o.vertex_groups.new(name=b)
                for k,ix in q.items(): g.add(ix,k,'REPLACE')
            o.parent=arm;md=o.modifiers.new("Риг","ARMATURE");md.object=arm;md.use_deform_preserve_volume=True
        return o
def armature(name,D,col,extra=()):
    a=bpy.data.armatures.new(name);o=bpy.data.objects.new(name,a);col.objects.link(o);bpy.context.view_layer.objects.active=o;bpy.ops.object.mode_set(mode='EDIT')
    R=rest(D)
    for b in BONES:
        e=a.edit_bones.new(b);e.head=R[b];e.tail=Vector(R[b])+Vector((0,0,.4))
        for x in extra:
            if x[1]==b: e2=a.edit_bones.new(x[0]);e2.head=R[b];e2.tail=e.tail
    bpy.ops.object.mode_set(mode='OBJECT')
    for p in o.pose.bones:p.rotation_mode='QUATERNION'
    return o
def lerpw(a,b,z0,z1): # вес: выше z0 → a, ниже z1 → b
    def f(p): t=smooth(z1,z0,p[2]);return {a:t,b:1-t}
    return f
def human(name,col,D,o):
    """o: цвета и детали"""
    R=rest(D);arm=armature(name+" риг",D,col,[("head.lag","head")]);B=MB();g=o.get
    skin,top,pants,shoe=o["skin"],o["top"],o["pants"],o["shoe"];sleeve=g("sleeve",top);z=D["hipz"]
    # торс
    tw,td=g("tw",2.0),g("td",1.02);zt=z+D["neck"];wz=z+D["waist"]
    B.limb(0,0,z-.12,zt,tw,td,(lambda q:g("belt",pants) if q<z+.10 else top),lambda p:(lambda t:{"chest":t,"hips":1-t})(smooth(wz-.38,wz+.34,p[2])),ch=.12,taper=g("torso_taper"))
    # руки
    aw=g("aw",.68);cuff=g("cuff",.52)
    for n,x in(("R",-1),("L",1)):
        s=R["ua"+n];e=R["fa"+n][2];h=e-D["fa"];xx=x*(tw/2+aw/2+.0)
        def cf(q,h=h): return g("glove",skin) if q<h+cuff else sleeve
        off=xx
        B.limb(off,0,s[2]+.30,h-.04,aw,aw+.06,cf,lerpw("ua"+n,"fa"+n,e+.26,e-.26),ch=.12,taper=g("arm_taper"))
        hw=aw*.98;B.box((off,-.10,h+.10),(hw,.80*hw,.34),g("glove",skin),"fa"+n,b=.08)           # кисть
        B.box((off-x*hw*.30,-hw*.52,h+.22),(.20,.22,.30),g("glove",skin),"fa"+n,(.5,0,0),b=.06)      # большой палец
        if g("stripe"):
            for i in(-1,0,1):B.box((off+x*(aw/2+.012),i*.14,(s[2]+h+cuff)/2+.12),(.02,.05,s[2]-h-cuff+.2),g("stripe"),lerpw("ua"+n,"fa"+n,e+.26,e-.26))
        if g("delts"):
            B.ball((off,0,s[2]+.02),(aw*.62,aw*.66,.48),skin,"ua"+n,sm=False);B.ball((off,-.12,s[2]-.55),(aw*.50,aw*.62,.40),skin,"ua"+n,sm=False);B.ball((off,.02,e-.42),(aw*.52,aw*.52,.42),skin,"fa"+n,sm=False)
    # ноги
    lw=g("lw",.96)
    for n,x in(("R",-1),("L",1)):
        k=R["sh"+n][2];ft=D["ank"];lx=x*(lw/2+.01)
        def cl(q,ft=ft): return g("sock",pants) if q<ft+.16 else (g("leg2",pants) if q<g("short",-9) else pants)
        B.limb(lx,0,z+.16,ft-.04,lw,lw+.02,cl,lerpw("th"+n,"sh"+n,k+.28,k-.28),ch=.10)
        B.box((lx,-.12,.17),(lw+.05,1.24,.34),shoe,"ft"+n,b=.09);B.box((lx,-.12,.045),(lw+.09,1.30,.09),g("sole",'f4efe4'),"ft"+n,b=.03)
        if g("stripe"):
            for i in(-1,0,1):B.box((lx+x*(lw/2+.012),i*.16,(z+ft)/2+.05),(.02,.06,z-ft-.1),g("stripe"),lerpw("th"+n,"sh"+n,k+.28,k-.28))
    # голова
    hz=zt;hw,hd,hh=1.30,1.24,1.16;c=(0,0,hz+hh/2);H="head"
    B.box((0,0,hz-.02),(.62,.60,.2),skin,H,b=.05);B.box(c,(hw,hd,hh),g("headc",skin),H,b=.17,seg=3)
    for x in(-1,1):B.box((x*(hw/2+.02),.05,c[2]-.05),(.12,.28,.32),skin,H,b=.05)
    if o.get("extra"): o["extra"](B,dict(c=Vector(c),hz=hz,z=z,hw=hw,hd=hd,hh=hh,top=hz+hh,R=R,tw=tw,td=td,D=D))
    ob=B.obj(name,col,arm);face=make_face(name,col,arm,Vector(c),hd/2,g("brow",'3a2418'),g("face",{}))
    return arm,[ob,face]
def make_face(name,col,arm,c,yf,brow,opt):
    """лицо с формами: blink, angry, sad, open, smile, wide, lookL/R"""
    def build(blink=0,angry=0,sad=0,op=0,smile=0,wide=0,look=0,lookz=0):
        B=MB();y=c.y-yf-.012;ex,ez=.30,c.z+.08
        for x in(-1,1):
            h=(.34+.10*wide)*(1-.92*blink);B.box((x*ex,y,ez),(.30+.03*wide,.05,h),'fdfdf8',"head",b=0)
            B.box((x*ex+look*.07,y-.03,ez+lookz*.07),(.145-.02*wide,.04,min(h*.98,.20)),'15131c',"head");B.box((x*ex+look*.07-.03,y-.052,ez+lookz*.07+.045*(1-blink)),(.045,.02,.05*(1-blink)+.001),'ffffff',"head")
            B.box((x*ex,y-.035,ez+.27+.09*wide+.05*sad-.05*angry-.06*blink),(.34,.07,.085),brow,"head",(0,x*(.32*sad-.40*angry),0))
        mz=c.z-.33;w=.30+.10*smile+.02*op;hh=.055+.28*op
        B.box((0,y-.004,mz),(w,.05,hh),opt.get("lip",'4a1a20'),"head");B.box((0,y-.022,mz+hh*.5-.045*min(1,op*3)),(w*.82,.03,.07*min(1,op*3)+.001),'ffffff',"head");B.box((0,y-.022,mz-hh*.5+.05*min(1,op*3)),(w*.6,.03,.08*min(1,op*2.5)+.001),'e0606a',"head")
        for x in(-1,1):B.box((x*(w/2+.02),y-.004,mz+.045*smile-.045*sad),(.07,.05,.06),opt.get("lip",'4a1a20'),"head",(0,-x*(.6*smile-.6*sad),0))
        return B
    B=build();o=B.obj(name+" лицо",col,arm);o.shape_key_add(name="Basis")
    for k in("blink","angry","sad","op","smile","wide"):
        s=o.shape_key_add(name=k);s.data.foreach_set("co",np.array(build(**{k:1}).v,np.float32).ravel());s.slider_max=1.5
    for n,a in(("lookx",dict(look=1)),("lookz",dict(lookz=1))):
        s=o.shape_key_add(name=n);s.slider_min=-1.5;s.slider_max=1.5;s.data.foreach_set("co",np.array(build(**a).v,np.float32).ravel())
    return o
# ------------------------------------------------ детали персонажей
def hair_tufts(B,q,c,seed=1,front=True):
    r=random.Random(seed);t=q["top"];hw,hd=q["hw"],q["hd"]
    B.box((0,.06,t-.02),(hw+.12,hd+.02,.30),c,"head",b=.1);B.box((0,hd/2+.0,q["c"].z+.12),(hw+.1,.2,q["hh"]*.8),c,"head",b=.08)
    for x in(-1,1):B.box((x*(hw/2+.02),.16,t-.32),(.12,hd*.62,.46),c,"head",b=.05)
    if front:
        for i in range(8):
            x=-hw/2+.06+i*(hw-.12)/7;B.cone((x,-hd/2+.04,t+.06),(x+r.uniform(-.09,.09),-hd/2-.12,t-.26-r.uniform(0,.14)),.15,.02,c,"head",k=5)
        for i in range(12):
            x,y=r.uniform(-.5,.5),r.uniform(-.5,.5);B.cone((x,y,t+.05),(x+r.uniform(-.2,.2),y+r.uniform(-.25,.1),t+.28+r.uniform(0,.1)),.2,.02,c,{"head":.5,"head.lag":.5},k=5)
def ex_hero(B,q):
    hair_tufts(B,q,'5a3020',3);t=q["top"]
    B.ball((0,.04,t-.02),(.74,.72,.40),'2f6fd6',"head",3);B.box((0,-.78,t+.02),(1.05,.52,.09),'2a5fc0',"head",(.12,0,0),b=.04);B.box((0,-.655,t+.20),(.20,.04,.20),'ffd76a',"head",(0,.785,0))
    z=q["hz"];B.box((0,.36,z+.02),(1.5,.62,.34),'f0a51e',"chest",b=.14)
    y=-q["td"]/2
    B.box((0,y-.02,z-1.45),(1.1,.10,.52),'e8981a',{"chest":.6,"hips":.4},b=.05)
    for x in(-1,1):B.box((x*.22,y-.05,z-.42),(.06,.05,.62),'fff6e2',"chest");B.box((x*.22,y-.05,z-.76),(.09,.07,.09),'d8d2c4',"chest")
def ex_surgeon(B,q):
    t=q["top"];y=-q["hd"]/2;c='1f9e8f'
    B.box((0,.03,t+.02),(1.40,1.34,.40),c,"head",b=.12);B.box((0,-.02,t-.17),(1.44,1.38,.10),'178476',"head",b=.04)
    B.box((0,y-.05,q["c"].z-.30),(1.06,.14,.50),'f6fbfb',"head",b=.05)
    for x in(-1,1):B.box((x*(q["hw"]/2+.03),-.1,q["c"].z-.20),(.05,1.0,.05),'e8f0f0',"head")
    z=q["hz"];B.cone((0,-q["td"]/2-.02,z-.02),(0,-q["td"]/2-.02,z-.48),.36,.01,'e2a67c',"chest",k=3)
    B.box((.45,-q["td"]/2-.02,z-.85),(.46,.05,.42),'188a7c',"chest",b=.02);B.box((.38,-q["td"]/2-.05,z-.62),(.05,.04,.3),'f4f4f4',"chest")
def ex_cop(B,q):
    t=q["top"];n='1c2a55'
    hair_tufts(B,q,'3a2a22',5,False);B.box((0,.0,t+.10),(1.42,1.36,.26),n,"head",b=.06);B.box((0,-.02,t+.32),(1.72,1.62,.22),n,"head",(.10,0,0),b=.09);B.box((0,-.82,t+.04),(1.1,.42,.07),'0c0f1c',"head",(.2,0,0),b=.03);B.ball((0,-.72,t+.26),(.15,.07,.17),'ffcf45',"head",1,sm=False)
    y=-q["td"]/2;z=q["hz"];B.ball((.45,y-.04,z-.55),(.17,.05,.19),'ffcf45',"chest",1,sm=False);B.box((0,y-.03,z-.62),(.24,.05,1.0),'0f1838',"chest",b=.02);B.box((0,y-.02,q["z"]+.08),(.34,.08,.24),'ffcf45',"hips",b=.03)
    B.box((0,-q["hd"]/2-.05,q["c"].z-.20),(.62,.10,.14),'3a2a22',"head",b=.04)
def ex_body(B,q):
    hair_tufts(B,q,'17110f',7,False);t=q["top"]
    r=random.Random(4)
    for i in range(26):
        x,y=r.uniform(-.6,.6),r.uniform(-.6,.5);B.ball((x,y,t+.10+.10*(1-abs(x))),(.19,.19,.17),'17110f',"head",1,sm=False)
    B.box((0,-.02,t-.20),(1.42,1.34,.15),'ff3d3d',"head",b=.04)
    y=-q["td"]/2;z=q["hz"];s='c9824f'
    for x in(-1,1):
        B.box((x*.56,y-.06,z-.50),(1.02,.30,.72),s,"chest",b=.13)
        for i in range(3):B.box((x*.28,y-.05,z-1.12-i*.30),(.46,.16,.25),s,{"chest":1-.3*i,"hips":.3*i},b=.06)
def ex_gran(B,q):
    t=q["top"];hw,hd=q["hw"],q["hd"];h='d6d8de';r=random.Random(2)
    B.box((0,.1,t-.04),(hw+.14,hd+.06,.32),h,"head",b=.12);B.box((0,hd/2,q["c"].z+.1),(hw+.1,.24,.85),h,"head",b=.1)
    for i in range(9):B.ball((r.uniform(-.2,.2),.12+r.uniform(-.2,.2),t+.36+r.uniform(-.12,.16)),(.22,.22,.20),h,{"head":.6,"head.lag":.4},1,sm=False)
    B.box((0,0,t-.14),(hw+.2,hd+.16,.17),'9be02e',"head",b=.05);B.box((0,-hd/2-.32,t-.17),(1.25,.62,.08),'8cd024',"head",(.12,0,0),b=.035)
    y=-hd/2-.06;ez=q["c"].z+.08
    for x in(-1,1):
        for a,b in(((0,.21),(.44,.05)),((0,-.21),(.44,.05)),((.21,0),(.05,.44)),((-.21,0),(.05,.44))):B.box((x*.30+a[0],y-.03,ez+a[1]),(b[0],.05,b[1]),'e84a8a',"head")
    B.box((0,y-.03,ez),(.14,.05,.05),'e84a8a',"head")
    y=-q["td"]/2;B.box((0,y-.02,q["z"]+1.0),(.05,.05,1.9),'fff7ff',{"chest":.6,"hips":.4});B.box((0,0,q["hz"]-.02),(1.0,.9,.22),'6a35b8',"chest",b=.07)
def ex_courier(B,q):
    hair_tufts(B,q,'1b1414',9,False);t=q["top"];B.ball((0,.04,t-.02),(.72,.70,.38),'ff5a1f',"head",3);B.box((0,-.78,t+.02),(1.0,.5,.09),'e04a12',"head",(.12,0,0),b=.04);B.box((0,-.60,t+.18),(.42,.12,.22),'ffffff',"head",(-.3,0,0),b=.04)
    y=q["td"]/2;z=q["hz"];B.box((0,y+.52,z-.75),(1.75,1.0,1.75),'ffb21f',"chest",b=.07);B.box((0,y+.52,z+.14),(1.8,1.05,.1),'e8940c',"chest",b=.03)
    for x in(-1,1):B.box((x*.62,-q["td"]/2-.03,z-.6),(.2,.06,1.2),'e8940c',"chest")
def ex_sister(B,q):
    hair_tufts(B,q,'4a2516',11);t=q["top"];hw=q["hw"]
    for x in(-1,1):
        B.ball((x*(hw/2+.16),.1,t-.02),(.18,.18,.18),'ff5aa8',"head",2);B.ball((x*(hw/2+.36),.14,t-.10),(.30,.28,.34),'4a2516',{"head":.4,"head.lag":.6},2,sm=False);B.cone((x*(hw/2+.38),.14,t-.2),(x*(hw/2+.62),.2,t-1.05),.27,.05,'4a2516',{"head.lag":1},k=7)
    y=-q["td"]/2;B.ball((0,y-.02,q["hz"]-.9),(.34,.06,.32),'ffe04a',"chest",1,sm=False)
def ex_plain(hair,seed):
    return lambda B,q:hair_tufts(B,q,hair,seed)
SPEC=dict(
 hero=dict(skin='e8a87c',top='ffb52e',pants='27375e',shoe='f7f3ea',sole='d8412f',brow='4a2818',extra=ex_hero),
 surgeon=dict(skin='e2a67c',top='22a898',pants='1f9e8f',shoe='26303a',glove='f4f8f8',cuff=.42,brow='5a4030',extra=ex_surgeon),
 cop=dict(skin='d99a70',top='3d5fb0',pants='1c2a55',shoe='14161f',belt='14161f',brow='3a2a22',extra=ex_cop),
 body=dict(skin='c9824f',top='c9824f',pants='c9824f',shoe='f7f3ea',sole='2a2a30',belt='ff3d3d',leg2='c9824f',sock='ffffff',aw=.98,tw=2.5,td=1.2,lw=1.08,delts=1,brow='17110f',extra=ex_body),
 gran=dict(skin='e6b08c',top='7a42cc',pants='6a35b8',shoe='f7f3ea',stripe='fff7ff',brow='b9bcc6',extra=ex_gran),
 courier=dict(skin='b9764a',top='ff7a2a',pants='33384a',shoe='f2f2f2',sole='ff5a1f',brow='1b1414',extra=ex_courier),
 sister=dict(skin='e8a87c',top='ff7fb8',pants='55c4c0',shoe='ffffff',sole='ff5aa8',brow='4a2516',extra=ex_sister),
 local=dict(skin='e2a67c',top='4f8f4a',pants='5a4636',shoe='2c2622',brow='2c1c14',extra=ex_plain('2c1c14',21)))
def shorts(B): pass
def dog(name,col,D):
    R=rest(D);arm=armature(name+" риг",D,col,[("head.lag","head"),("hips.lag","hips")]);B=MB();c,wt,br='e0ae6c','fbf8f0','7a4a2c';z=D["hipz"];zt=z+D["neck"];wz=z+D["waist"]
    B.limb(0,0,z-.15,zt,1.9,1.25,lambda q:c,lambda p:(lambda t:{"chest":t,"hips":1-t})(smooth(wz-.38,wz+.34,p[2])),ch=.14)
    B.box((0,-.635,z+.85),(1.1,.08,1.45),wt,lambda p:(lambda t:{"chest":t,"hips":1-t})(smooth(wz-.38,wz+.34,p[2])),b=.03);B.box((0,0,zt-.06),(2.0,1.35,.24),'e23b3b',"chest",b=.07);B.ball((0,-.74,zt-.2),(.17,.07,.17),'ffd04a',"chest",2)
    for n,x in(("R",-1),("L",1)):
        s=R["ua"+n];e=R["fa"+n][2];h=e-D["fa"];X=x*1.28
        B.limb(X,0,s[2]+.26,h,.66,.72,lambda q,h=h:wt if q<h+.62 else c,lerpw("ua"+n,"fa"+n,e+.26,e-.26),ch=.12)
        for i in(-1,0,1):B.ball((X+i*.2,-.16,h+.03),(.14,.26,.17),wt,"fa"+n,2)
        k=R["sh"+n][2];lx=x*.48;B.limb(lx,0,z+.1,.22,.84,.88,lambda q:c,lerpw("th"+n,"sh"+n,k+.2,k-.2),ch=.1);B.box((lx,-.18,.17),(.92,1.3,.34),wt,"ft"+n,b=.12)
    hz=zt;H="head";w,d,h=2.0,1.7,1.75;cz=hz+h/2-.02;B.box((0,0,cz),(w,d,h),c,H,b=.18,seg=3);B.box((0,-d/2-.42,cz-.36),(1.25,.95,.80),wt,H,b=.13,seg=3);B.box((0,-d/2-.92,cz-.03),(.52,.28,.34),'221c22',H,b=.09)
    B.box((0,-d/2-.91,cz-.45),(.05,.03,.42),'221c22',H)
    for x in(-1,1):
        B.box((x*.24,-d/2-.91,cz-.62),(.44,.03,.05),'221c22',H,(0,-x*.35,0));B.ball((x*.52,-d/2-.03,cz+.40),(.36,.10,.36),br if x>0 else c,H,3);B.ball((x*.52,-d/2-.08,cz+.40),(.28,.10,.28),'ffffff',H,3);B.ball((x*.48,-d/2-.16,cz+.40),(.16,.07,.17),'17131a',H,3);B.ball((x*.48-.05,-d/2-.22,cz+.47),(.05,.03,.05),'ffffff',H,2)
        B.box((x*.52,-d/2-.05,cz+.84),(.40,.10,.09),br,H,(0,x*.18,0))
        def ew(p,top=cz+.75): t=smooth(top,top-1.2,p[2]);return {"head":1-t,"head.lag":t}
        B.limb(x*(w/2+.17),0,cz+.86,cz-.95,.32,1.0,lambda q:br,ew,ch=.1)
    B.box((.08,-d/2-.80,cz-1.0),(.32,.14,.62),'ff7f98',{"head":.5,"head.lag":.5},(.1,0,0),b=.06)
    for i in range(5):B.ball((0,.7+.16*i,z+.25+.24*i),(.17,.17,.2),c if i<4 else wt,{"hips":1-i*.22,"hips.lag":i*.22},2)
    return arm,[B.obj(name,col,arm)]
def monster(name,col,D):
    """мохнатый монстр: своё лицо, янтарные рога, четыре глаза; шерсть с отставанием"""
    ex=[(b+".lag",b) for b in BONES]+[("jaw","head")]
    arm=armature(name+" риг",D,col,ex);R=rest(D);B=MB();r=random.Random(12);z=D["hipz"];zt=z+D["neck"];wz=z+D["waist"]
    dk,md,lt,hi='2a1540','43206a','6a35a0','9a5ad0'
    cw=lambda p:(lambda t:{"chest":t,"hips":1-t})(smooth(wz-.45,wz+.4,p[2]))
    B.limb(0,0,z-.35,zt+.1,2.15,1.5,lambda q:dk,cw,ch=.4,taper=lambda q:.92+.16*smooth(z,zt,q))
    parts=[]
    for n,x in(("R",-1),("L",1)):
        s=R["ua"+n];e=R["fa"+n][2];h=e-D["fa"];X=x*1.32;wa=lerpw("ua"+n,"fa"+n,e+.35,e-.35);B.limb(X,0,s[2]+.32,h,.72,.76,lambda q:dk,wa,ch=.18,taper=lambda q,e=e:1.05-.25*smooth(s[2],h,q))
        parts.append((X,0,s[2]+.3,h+.25,.38,wa,150))
        B.box((X,-.05,h-.08),(.74,.6,.5),md,"fa"+n,b=.15)
        for i in range(4):
            fx=X+(i-1.5)*.21;B.cone((fx,-.12,h-.25),(fx+(i-1.5)*.05,-.22,h-.55),.12,.09,md,"fa"+n,k=6);B.cone((fx+(i-1.5)*.05,-.22,h-.52),(fx+(i-1.5)*.08,-.42,h-1.05),.10,.005,'fff1cf',"fa"+n,k=6)
        k=R["sh"+n][2];lx=x*.55;wl=lerpw("th"+n,"sh"+n,k+.3,k-.3);B.limb(lx,0,z+.1,.25,.86,.9,lambda q:dk,wl,ch=.2);parts.append((lx,0,z+.1,.55,.44,wl,150))
        B.box((lx,-.2,.2),(.95,1.35,.4),md,"ft"+n,b=.15)
        for i in range(3):B.cone((lx+(i-1)*.29,-.78,.2),(lx+(i-1)*.31,-1.2,.05),.13,.01,'fff1cf',"ft"+n,k=6)
    parts.append((0,0,zt+.25,z-.45,1.0,cw,620))
    for x in(-1,1):   # наплечная шерсть
        for i in range(70):
            t=r.uniform(0,2*math.pi);rr=r.uniform(.05,.42);p=Vector((x*1.30+math.cos(t)*rr,math.sin(t)*rr,zt-.02+.10*(1-rr)));o_=Vector((math.cos(t)+x*.6,math.sin(t),.25)).normalized();L=r.uniform(.35,.6);sd=o_.cross(Vector((0,0,1))).normalized()*.10;b_="ua"+("R" if x<0 else "L");tip=p+o_*L*.8-Vector((0,0,L*.7))
            o=len(B.v);B.v+=[tuple(p+sd),tuple(p-sd),tuple(p+o_*.1+Vector((0,0,.08))),tuple(tip)];cc=r.choice([md,lt,hi]);B.f+=[(o,o+2,o+1),(o,o+3,o+2),(o+1,o+2,o+3)];B.c+=[cc]*3;B.m+=[0]*3;B.s+=[False]*3;B.w+=[{b_:.7,"chest":.3}]*3+[{b_:.2,"chest":.2,b_+".lag":.6}]
    def lagged(w,k): return {**{b:v*(1-k) for b,v in w.items()},**{b+".lag":v*k for b,v in w.items()}}
    for X,Y,a,b,rad,wf,N in parts:
        big=rad>.8
        for i in range(N):
            q=a+(b-a)*((i+.5)/N);t=r.uniform(0,2*math.pi);ry_=rad*(.74 if big else 1);rr=1.0
            p=Vector((X+math.cos(t)*rad*rr,Y+math.sin(t)*ry_*rr,q));nrm=Vector((math.cos(t),math.sin(t)*1.1,0)).normalized();L=(r.uniform(.42,.72) if big else r.uniform(.26,.44))
            tip=p+nrm*L*.42+Vector((r.uniform(-.06,.06),r.uniform(-.06,.06),-L));side=nrm.cross(Vector((0,0,1))).normalized()*(.13 if big else .085);w=wf(p)
            v=[p+side-nrm*.06+Vector((0,0,.05)),p-side-nrm*.06+Vector((0,0,.05)),p+nrm*.07-Vector((0,0,L*.35)),tip];cc=r.choice([md,md,lt,lt,hi] if q>z+.3 else [dk,md,md,lt])
            B.v+=[tuple(x) for x in v];o=len(B.v)-4;B.f+=[(o,o+2,o+1),(o,o+3,o+2),(o+1,o+2,o+3)];B.c+=[cc]*3;B.m+=[0]*3;B.s+=[False]*3;B.w+=[w,w,lagged(w,.3),lagged(w,.75)]
    # голова
    H="head";cz=zt+1.02;B.box((0,-.12,cz+.08),(1.75,1.45,1.14),'1c0f2c',H,b=.30,seg=3);B.limb(0,.42,zt-.2,cz-.2,1.2,.9,lambda q:dk,lambda p:(lambda t:{'head':t,'chest':1-t})(smooth(zt,zt+.6,p[2])),ch=.3)
    for i in range(170):
        t=r.uniform(-.25,math.pi+.25);u=r.uniform(-.5,.72);p=Vector((math.cos(t)*.84,-.12+math.sin(t)*.72,cz+u));n_=Vector((math.cos(t),math.sin(t),.45)).normalized();L=r.uniform(.28,.5);s_=n_.cross(Vector((0,0,1))).normalized()*.10;tip=p+n_*L*.6-Vector((0,0,L*.55))
        B.v+=[tuple(p+s_),tuple(p-s_),tuple(p+n_*.09-Vector((0,0,.12))),tuple(tip)];o=len(B.v)-4;cc=r.choice([md,lt,hi]);B.f+=[(o,o+2,o+1),(o,o+3,o+2),(o+1,o+2,o+3)];B.c+=[cc]*3;B.m+=[0]*3;B.s+=[False]*3;B.w+=[{H:1}]*3+[{H:.3,"head.lag":.7}]
    for i in range(16):
        x=-.6+i*.08;B.cone((x,-.1,cz+.55),(x*1.35,.25,cz+1.0+r.uniform(0,.3)),.13,.005,r.choice([lt,hi]),{H:.5,"head.lag":.5},k=4)
    for x in(-1,1):
        P=[(.72,0,.42),(1.25,.02,.52),(1.62,-.02,.92),(1.62,-.10,1.45),(1.42,-.2,1.85)];Q=[.27,.23,.17,.10,.01]
        for i in range(4):
            A,C=P[i],P[i+1];B.cone((x*A[0],A[1],cz+A[2]),(x*C[0],C[1],cz+C[2]),Q[i],Q[i+1],['c9781f','e09a2c','f3bd55','ffe6a8'][i],H,k=9,sm=False);B.ball((x*A[0],A[1],cz+A[2]),(Q[i]*1.05,)*3,'b56a1a',H,1,sm=False)
        for ex_,ez,s in((.40,.18,.27),(.74,.42,.15)):
            y=-.86 if s>.2 else -.72;B.ball((x*ex_,y+.03,cz+ez),(s*1.18,.12,s*1.12),'0a0610',H,2);B.ball((x*ex_,y-.03,cz+ez),(s,.12,s*.92),'ffc02e',H,3,m=1);B.ball((x*ex_*.96,y-.135,cz+ez),(s*.22,.05,s*.62),'1a0800',H,2)
        B.box((x*.42,-.95,cz+.47),(.66,.18,.17),'120a1c',H,(0,-x*.40,0),b=.04)
    # пасть
    B.box((0,-.80,cz-.42),(1.30,.30,.36),'14060f',H,b=.08)
    J="jaw"
    v_=[(-.66,-.90,cz-.46),(.66,-.90,cz-.46),(.66,-.10,cz-.46),(-.66,-.10,cz-.46),(-.66,-.92,cz-.62),(.66,-.92,cz-.62),(.66,-.10,cz-.62),(-.66,-.10,cz-.62)]
    B.add(v_,[(0,4,7,3),(1,2,6,5),(2,3,7,6),(3,2,1,0)],'6a1024');B.w[-8:]=[{H:1}]*4+[{J:1}]*4
    B.box((0,-.52,cz-.72),(1.42,1.0,.30),'1c0f2c',J,b=.12);B.box((0,-.62,cz-.60),(1.1,.75,.12),'c23a56',J,b=.05);B.box((0,-.86,cz-.53),(.55,.42,.12),'ff6f86',J,b=.05)
    for i in range(9):
        x=-.6+i*.15;l=.30+.12*(i%2);B.cone((x,-.96+.25*x*x,cz-.28),(x,-1.0+.25*x*x,cz-.28-l),.085,.004,'fffbe8',H,k=6);
        if i%2 or 1:B.cone((x+.07,-.95+.25*x*x,cz-.62),(x+.07,-1.0+.25*x*x,cz-.62+l*.8),.08,.004,'fffbe8',J,k=6)
    return arm,[B.obj(name,col,arm)]
