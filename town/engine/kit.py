"""Общий реквизит серий: наборы GR/put, гирлянды, толпы, звёзды, ночные облака, падающие хлопья, пиксели, растворение, огонь, звёздочки, пыль."""
from stage import *
import stage as ST
sin,cos=math.sin,math.cos;sm=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1))
GR={}                                   # наборы: имя → объекты
def put(k,*o):
    for x in o:(GR.setdefault(k,[]).extend(x) if isinstance(x,(list,tuple)) else GR.setdefault(k,[]).append(x))
    return o[0]
def empty(n,loc=(0,0,0),col="Город"):e=bpy.data.objects.new(n,None);e.location=loc;coll(col).objects.link(e);return e
def lamp(k,*a,**kw):return put(k,light(*a,**kw))
FLG=['e8463c','ffd23c','3f8fd8','4fb56a']
def garland(k,p0,p1,sag=3.,n=27,s=1.,flags=True,wire='4a4038',cols=None):
    B=MB();p0,p1=Vector(p0),Vector(p1);P=lambda t:p0.lerp(p1,t)-Vector((0,0,sag*4*t*(1-t)));d=(p1-p0).normalized();cols=cols or FLG
    for i in range(n):
        p=P(i/(n-1))
        if i%2 and flags:B.add([tuple(p-d*.42*s),tuple(p+d*.42*s),tuple(p-Vector((0,0,.95*s)))],[(0,1,2)],cols[(i//2)%len(cols)])
        else:B.ball(tuple(p-Vector((0,0,.12*s))),(.17*s,.17*s,.20*s),'ffe9a8',sub=1,m=1)
    for i in range(13):B.cone(tuple(P(i/13)),tuple(P((i+1)/13)),.03*s,.03*s,wire,k=4)
    return put(k,obj(B,"Гирлянда"))
def crowd(k,me,N,box,look,bounce=False,seed=1,ex=None,sc=1.,md=1.75,z=0):
    q=random.Random(seed);P=[];x0,x1,y0,y1=box;tr=0
    while len(P)<N and tr<N*40:
        tr+=1;x,y=q.uniform(x0,x1),q.uniform(y0,y1)
        if ex and ex(x,y):continue
        if any((x-a)**2+(y-b)**2<(md*sc)**2 for a,b in P[-220:]):continue
        P.append((x,y));lk=look(x,y) if callable(look) else look;put(k,folk(me[q.randrange(len(me))],x,y,z(x,y) if callable(z) else z,lk,bounce,sc))
    return P
near=lambda c,R_:(lambda x,y:(x-c[0])**2+(y-c[1])**2<R_*R_)
def stars(k,c,N,seed,R_=420,zmin=.05,wide=1.5,s=(.5,.6,.8,1.25)):
    q=random.Random(seed);B=MB()
    for i in range(N):
        a=q.uniform(-wide,wide);e=q.uniform(zmin,1.35);d=Vector((sin(a)*cos(e),cos(a)*cos(e),sin(e)));p=Vector(c)+d*R_;s_=q.choice(s);B.ball(tuple(p),(s_,)*3,q.choice(['ffffff','fff0c0','cfe0ff']),sub=1,m=1,sm=False)
    o=put(k,obj(B,"Звёзды","Небо"));o.visible_shadow=False;return o
def tintcloud(n,base,em,e=.16):
    if not hasattr(G,"cloudmesh"):o=clouds(1);[bpy.data.objects.remove(x) for x in o]
    m=bpy.data.materials.new("Облако "+n);m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=lin(base);b.inputs["Roughness"].default_value=1;b.inputs["Emission Color"].default_value=lin(em);b.inputs["Emission Strength"].default_value=e;me=G.cloudmesh.copy();me.materials.clear();me.materials.append(m);return me
def cloudring(k,me,N,seed,R0=(230,330),z=(56,170),sc=(5.5,10.5),arc=(-1.5,1.5)):
    q=random.Random(seed)
    for i in range(N):a=q.uniform(*arc);R_=q.uniform(*R0);o=inst(me,(R_*sin(a),R_*cos(a),q.uniform(*z)),-a,q.uniform(*sc),"Небо","Облако");o.visible_shadow=False;put(k,o)
# ------------------------------------------------ хлопья: конфетти, сердечки
def heartmesh(B,p,s,c,r=(0,0,0),m=1):
    P=[];n=22
    for i in range(n):a=2*pi*i/n;P.append((16*sin(a)**3/16,(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a))/16))
    R_=Euler(r).to_matrix();v=[tuple(Vector(p)+R_@Vector((x*s,-.14*s,z*s))) for x,z in P]+[tuple(Vector(p)+R_@Vector((x*s,.14*s,z*s))) for x,z in P];B.add(v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],c,m=m)
def flakes(k,kind,N,box,K=3,seed=0,size=.34,cols=('e8463c','3f8fd8','ffe14a','4fb56a','ffffff','c86ad8')):
    """K облачков хлопьев в коробке (x0,x1,y0,y1,z0,z1), двигать: flakesanim"""
    L=[];x0,x1,y0,y1,z0,z1=box
    for j in range(K):
        B=MB();q=random.Random(seed*10+j)
        for i in range(N):
            p=(q.uniform(x0,x1),q.uniform(y0,y1),q.uniform(z0,z1))
            if kind=="heart":heartmesh(B,p,size*q.uniform(.7,1.5),q.choice(['ff4f7a','ff7aa0','ff3f5f','ffa0bc']),(q.uniform(-.4,.4),q.uniform(-.5,.5),q.uniform(-.6,.6)))
            else:B.box(p,(size,.05,size*.7),q.choice(cols),r=(q.uniform(0,3),q.uniform(0,3),q.uniform(0,3)))
        o=obj(B,("Сердечки" if kind=="heart" else "Конфетти")+str(j),"Реквизит");o.visible_shadow=False;L.append(o)
    put(k,L);return L
def flakesanim(L,fr,t,T0=0.,v=4.,H=24.,sway=.6):
    for j,o in enumerate(L):z=((j/len(L)*H-(t+T0)*v*(1+.12*j))%H)-H*.5;key(o,"location",2,fr,z);key(o,"location",0,fr,sway*np.sin((t+T0)*1.3+j*2));o["fl"]=1
# ------------------------------------------------ пиксели
def pixmesh(seed=0,N=16,R_=1.,s=.24,cols=('7ff4ff','ffffff','5fd0ff','ff9ae0')):
    q=random.Random(seed);B=MB()
    for i in range(N):k=s*q.choice([.6,1,1,1.6]);B.box((q.uniform(-R_,R_),q.uniform(-R_,R_),q.uniform(-R_,R_)),(k,k,k),q.choice(cols),m=1)
    return mesh(B,"Пиксели")
def pixels(k,pts,sc=1.,seed=0,cols=None):
    me=[pixmesh(seed+i,cols=cols) if cols else pixmesh(seed+i) for i in range(4)];L=[]
    for i,p in enumerate(pts):o=inst(me[i%4],p,0,.0001,"Реквизит","Пиксели");o.visible_shadow=False;o["h"]=list(p);o["s"]=float(sc);L.append(o)
    put(k,L);return L
def pixanim(L,fr,t,starts,up=9.,life=.8,spread=1.,seed=3):
    q=np.random.default_rng(seed)
    for o,a in zip(L,starts):
        h,s=o["h"],o["s"];w=t-a;u=np.clip(w/life,0,1);dx,dy,k=q.uniform(-1,1,3);on=(w>=0)&(u<1);sc=np.where(on,s*(np.minimum(1,w*14+.2)*(1-u**2.2)),.0001);z=h[2]+up*(1+.4*k)*u**1.3;key3(o,"location",fr,np.stack([h[0]+spread*dx*3*u,h[1]+spread*dy*3*u,z],1));[key(o,"scale",i,fr,sc) for i in range(3)];key(o,"rotation_euler",2,fr,k*2*w)
# ------------------------------------------------ растворение кубиками
def dissolve(n,cell=.8,z0=0.,z1=10.,bias=.55,edge='7ff4ff',top=True):
    """материал «Цвет», который исчезает кубиками; сила — disanim(m,кадры,0…1)"""
    m=bpy.data.materials.new("Растворение "+n);m.use_nodes=True;nt=m.node_tree;N=nt.nodes.new;K=nt.links.new;b=nt.nodes["Principled BSDF"];out=nt.nodes["Material Output"];a=N("ShaderNodeVertexColor");a.layer_name="Col";K(a.outputs[0],b.inputs["Base Color"]);b.inputs["Roughness"].default_value=.62
    g=N("ShaderNodeNewGeometry");d=N("ShaderNodeVectorMath");d.operation='SCALE';d.inputs["Scale"].default_value=1/cell;K(g.outputs["Position"],d.inputs[0]);ad=N("ShaderNodeVectorMath");ad.operation='ADD';ad.inputs[1].default_value=(.013,.017,.011);K(d.outputs[0],ad.inputs[0]);fl=N("ShaderNodeVectorMath");fl.operation='FLOOR';K(ad.outputs[0],fl.inputs[0]);wn=N("ShaderNodeTexWhiteNoise");wn.noise_dimensions='3D';K(fl.outputs[0],wn.inputs["Vector"])
    sp=N("ShaderNodeSeparateXYZ");K(fl.outputs[0],sp.inputs[0]);mr=N("ShaderNodeMapRange");mr.inputs[1].default_value=(z1 if top else z0)/cell;mr.inputs[2].default_value=(z0 if top else z1)/cell;K(sp.outputs[2],mr.inputs[0])
    def M_(op,x,y):q=N("ShaderNodeMath");q.operation=op;(K(x,q.inputs[0]) if not isinstance(x,(int,float)) else setattr(q.inputs[0],"default_value",x));(K(y,q.inputs[1]) if not isinstance(y,(int,float)) else setattr(q.inputs[1],"default_value",y));return q.outputs[0]
    v=M_('ADD',M_('MULTIPLY',wn.outputs["Value"],1-bias),M_('MULTIPLY',mr.outputs[0],bias));th=N("ShaderNodeValue");th.name="Порог";th.outputs[0].default_value=-.05;vs=M_('GREATER_THAN',v,th.outputs[0]);eg=M_('LESS_THAN',v,M_('ADD',th.outputs[0],.07));K(M_('MULTIPLY',eg,3.5),b.inputs["Emission Strength"]);b.inputs["Emission Color"].default_value=lin(edge)
    tr=N("ShaderNodeBsdfTransparent");mx=N("ShaderNodeMixShader");K(vs,mx.inputs[0]);K(tr.outputs[0],mx.inputs[1]);K(b.outputs[0],mx.inputs[2]);K(mx.outputs[0],out.inputs[0])
    try:m.surface_render_method='DITHERED'
    except Exception:pass
    return m
def disanim(m,fr,v):
    """v 0 — целое, 1 — исчезло"""
    s=m.node_tree.nodes["Порог"].outputs[0]
    for f,x in zip(fr,np.asarray(v,float)*np.ones(len(fr))):s.default_value=-.08+1.16*float(x);s.keyframe_insert("default_value",frame=f)
# ------------------------------------------------ огонь
def flames(k,n=34,seed=5):
    q=random.Random(seed);me=[]
    for c in('fff2a8','ffd23c','ff9a1f','ff5a1a'):
        B=MB();[B.ball((q.uniform(-.35,.35),q.uniform(-.35,.35),q.uniform(-.35,.35)),(q.uniform(.5,.9),)*3,c,sub=2,m=1) for _ in range(4)];me.append(mesh(B,"Пламя"))
    L=[]
    for i in range(n):o=inst(me[i%4],(0,0,0),q.uniform(0,6),.0001,"Реквизит","Огонь");o.visible_shadow=False;o["ph"]=q.random();o["a"]=[q.uniform(-1,1),q.uniform(-1,1),q.uniform(.8,1.2),i%4];L.append(o)
    put(k,L);return L
def flamesanim(L,fr,t,org,dr,length=9.,size=1.3,rate=2.1,on=None,spread=.30):
    """струя: org — функция(t)→точка или точка; on — множитель 0…1"""
    d=Vector(dr).normalized();a=d.cross(Vector((0,0,1))).normalized();b=a.cross(d);O=np.array([org(x) for x in t],float) if callable(org) else np.tile(np.array(org,float),(len(t),1));on=np.ones(len(t)) if on is None else np.asarray(on,float)
    for o in L:
        p=((t*rate*o["a"][2]+o["ph"])%1);r_=p*length;c=o["a"][3];w=spread*r_;P=O+np.outer(r_,d)+np.outer(w*o["a"][0]+.2*np.sin(t*17+o["ph"]*9),a)+np.outer(w*o["a"][1]+.10*r_*p,b);s=size*(.25+1.25*p)*(1-p**3.2)*(1.15-.12*c)*on;key3(o,"location",fr,P);[key(o,"scale",i,fr,np.maximum(.0001,s)) for i in range(3)];key(o,"rotation_euler",2,fr,t*7*o["a"][0])
def noshadow(*w):
    for o in bpy.data.objects:
        if o.name.startswith(("Стекло","Облако","Луч","Конфетти","Сердечки","Пиксели","Огонь","Звёзды","Звёздочка",*w)):o.visible_shadow=False
