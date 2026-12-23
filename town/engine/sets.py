"""Общие наборы серий 19+: улица, площадь, башня, комната, горы, мебель, машины, лампы, прыгающая толпа и общий проигрыватель планов.
Серия (build.py): from sets import *; begin(19,{монстры},("day","night")); …наборы…; roll(своё) ; save("Town-E19")
В плане (timeline.py): set="имя набора", on=("ещё","наборы"), mv=dict(предмет=dict(x=,y=,z=,rx=,ry=,rz=,s=,sx=,sy=,sz=)) — числа или функции времени,
hop=амплитуда прыжков толпы, lk=dict(метка=множитель) — лампы. Предметы — pr(набор, имя, что, где)."""
from kit import *
import kit as KT,models as M,beasts as X_
EM={};EK={};LMP={};HOP={};rad=math.radians
K_=lambda S:(lambda n,c,D:X_.beast(n,c,D,S))
def begin(n,make=None,modes=("day","night"),clip=.2):
    SH=init(f"/home/claude/ep{n:02d}",n);G.hs=houses();G.gn=greens();ACT=cast_all(make or {});camera();G.cam.data.clip_end=2800;G.cam.data.clip_start=clip;sky(modes);G.DIM=G.E["DIM"];return SH
# ================================================================ предметы, лампы, толпа
def pr(k,n,B,loc=(0,0,0),rz=0,sc=1.,shadow=True,par=None,col="Реквизит"):
    """предмет на своей пустышке: B — MB, меш или список объектов; двигать через mv в плане"""
    if n in EM:e=EM[n][0]
    else:
        e=empty(n,loc,col);e.rotation_euler=(0,0,rad(rz));e.scale=(sc,)*3 if np.isscalar(sc) else sc;EM[n]=(e,tuple(loc),(0,0,rad(rz)),tuple(e.scale));EK[n]=set()
        if par:e.parent=EM[par][0]
    EK[n].add(k);L=B if isinstance(B,(list,tuple)) else [B.obj(n,coll(col)) if isinstance(B,MB) else inst(B,(0,0,0),0,1,col,n)]
    for o in L:
        o.parent=e
        if not shadow:o.visible_shadow=False
        put(k,o)
    return e
def pm(k,n,B,loc=(0,0,0),**kw):
    """то же, но меш уже построен в мировых координатах: ось предмета — в loc"""
    e=pr(k,n,[],loc,**kw);o=B.obj(n,coll("Реквизит"));o.location=(-loc[0],-loc[1],-loc[2]);o.parent=e;put(k,o);return o
def lp(g,tag,kind,n,loc,e,c,**k):o=light(kind,n,loc,e,c,**k);put(g,o);LMP.setdefault(g,[]).append((o,e,tag));return o
def tri(g,X,Y=0.,e=1.,warm=(1,.86,.70),cold=(.64,.74,1),z=12.,back=None):
    """комнатный свет: тёплый ключ слева, холодная заливка справа, свет на заднюю стену"""
    lp(g,"key","POINT","Ключ "+g,(X-8,Y-16,z),5600*e,warm,size=6.);lp(g,"fill","POINT","Заливка "+g,(X+11,Y-12,z-1),2900*e,cold,size=6.);lp(g,"back","POINT","Свет стены "+g,(X+1,Y+4.6,z+1),760*e if back is None else back,warm,size=3.)
def spot(g,n,loc,at,e=15000,c=(1,.95,.84),a=.62,size=1.2,blend=.6,tag="spot"):return lp(g,tag,"SPOT",n,loc,e,c,size=size,spot=a,blend=blend,at=at)
def hops(k):
    if k not in HOP:HOP[k]=empty("Прыгают "+k)
    return HOP[k]
def cr(k,N,box,look,ex=None,seed=1,md=2.6,up=.5,sc=1.,z=0):
    """толпа горожан, которая прыгает по команде hop; up — доля с поднятыми руками"""
    U,D=people();a=int(round(up*8));me=U[:a]+U[8:8+a//2]+D[:max(1,8-a)];n0=len(GR.get(k,[]));P=crowd(k,me,N,box,look,False,seed,ex=ex,md=md,sc=sc,z=z)
    for o in GR[k][n0:]:o.parent=hops(k)
    return P
def row(k,xs,y,look=None,seed=1,up=.4,z=0,sc=1.,jit=.25):
    U,D=people();q=random.Random(seed);L=[]
    for x in xs:me=q.choice(U if q.random()<up else D);X=x+q.uniform(-jit,jit);Y=y+q.uniform(-jit,jit);lk=look(X,Y) if callable(look) else look or (X*.8,Y-30);o=inst(me,(X,Y,z),math.atan2(lk[1]-Y,lk[0]-X)+pi/2+q.uniform(-.2,.2),sc*q.uniform(.92,1.05),"Толпа","Житель");o.parent=hops(k);L.append(o)
    put(k,L);return L
def frozen(n,S,D,faces=None,hat=None):
    """монстр массовки: позы из frozen.pkl (tl.still) → [[меш тела, меш лица(, шапка)], …] — ставить через stand_"""
    import pickle;P=pickle.load(open(G.ep+"/frozen.pkl","rb"))[n];arm,ob=X_.beast("Массовка "+n,coll("Город"),D,S);fit=headfit(None,ob[0],D) if hat else None;F_=list(range(1,len(P)+1));A.bake(arm,F_,P,jaw=[.12+.2*(i%2) for i in F_]);an=arm.animation_data
    if an.action and an.action_slot is None:an.action_slot=an.action.slots[0]
    kb=ob[1].data.shape_keys;R_=[]
    for f in F_:
        for k,v in dict(dict(smile=.9,up=.5) if not faces else faces[(f-1)%len(faces)]).items():
            if k in kb.key_blocks:kb.key_blocks[k].value=v
        G.s.frame_set(f);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();R_.append([bpy.data.meshes.new_from_object(o.evaluated_get(dg)) for o in ob])
        if hat:
            B=MB();khat(B,fit,*hat[(f-1)%len(hat)]);m=mesh(B,"Шапка массовки");h_=P[f-1]["head"];T_=Matrix(np.asarray(h_[1]).tolist()).to_4x4();T_.translation=Vector(np.asarray(h_[0]).tolist());m.transform(T_);R_[-1].append(m)
    for o in list(ob)+[arm]:bpy.data.objects.remove(o)
    G.s.frame_set(1);return R_
def recolor(me,n,f):
    """копия меша с перекрашенными вершинами: f([k,3] линейных цветов) → [k,3]"""
    m=me.copy();m.name=n;ca=m.color_attributes["Col"];a_=np.zeros(len(ca.data)*4,np.float32);ca.data.foreach_get("color",a_);a_=a_.reshape(-1,4);a_[:,:3]=np.clip(f(a_[:,:3]),0,1);ca.data.foreach_set("color",a_.ravel());return m
def autumn(me,n,c=(1.25,.42,.06)):
    """зелёное — в рыжее, кора остаётся"""
    def f(a):g=(a[:,1]>a[:,0]*1.05)[:,None];L=a[:,1:2];return np.where(g,L*np.array([c])*1.5,a)
    return recolor(me,n,f)
def headfit(who=None,ob=None,D=None):
    """макушка и ширина головы в покое, от основания шеи: (высота, полуширина x, полуширина y)"""
    if who and who not in G.DIM:return (2.36,.74,.72) if who=="mayor" else (1.36,.76,.74)          # человек: голова-коробка; у мэра шапка поверх цилиндра
    if who:ob=G.ACT[who][1][0];D=G.DIM.get(who,G.DIM["human"])
    n0=D["hipz"]+D["neck"];V_=np.array([v.co[:] for v in ob.data.vertices])*1.;z=V_[:,2]-n0;m=(np.abs(V_[:,0])<.30)&(np.abs(V_[:,1])<.40)&(z>0);top=float(np.percentile(z[m],97));m=(np.abs(z-(top-.42))<.14)&(np.abs(V_[:,0])<1.75)&(np.abs(V_[:,1])<1.5);return top,float(np.percentile(np.abs(V_[m,0]),86)),float(np.percentile(np.abs(V_[m,1]),86))
def khat(B,fit,c='e8463c',c2='fff6e6',n0=0.,big=1.,ears=False,tilt=0.,lift=0.):
    """вязаная шапка с помпоном под голову fit=headfit(…); n0 — высота шеи"""
    top,rx,ry=fit;rx,ry=rx*1.10*big,ry*1.10*big;z0=n0+top-.40+lift;h=.36+.62*min(rx,1.2)*big;m=26;K=7
    for j in range(K):
        a0,a1=.5*pi*j/K,.5*pi*(j+1)/K
        for i in range(m):
            P=lambda i_,a:(rx*cos(a)**.8*(1+.025*(i_%2))*cos(2*pi*i_/m)+tilt*h*sin(a),ry*cos(a)**.8*(1+.025*(i_%2))*sin(2*pi*i_/m),z0+h*sin(a));B.add([P(i,a0),P(i+1,a0),P(i+1,min(a1,1.56)),P(i,min(a1,1.56))],[(0,1,2,3)],[c,c2][1 if j in(2,4) else 0],sm=True)
    for i in range(m):
        a,b=2*pi*i/m,2*pi*(i+1)/m;B.cone((rx*1.03*cos(a),ry*1.03*sin(a),z0+.02),(rx*1.03*cos(b),ry*1.03*sin(b),z0+.02),.17*max(.8,rx),.17*max(.8,rx),c2 if i%2 else 'ffffff' if c2!='ffffff' else 'e8ecf4',k=8,sm=True)
    r=.27*max(.85,rx);q_=random.Random(3);p=(tilt*h,0,z0+h+r*.55);B.ball(p,(r*.8,)*3,c2,sub=2)
    for i in range(20):a=q_.uniform(0,2*pi);u=q_.uniform(-1,1);k=math.sqrt(1-u*u);B.ball((p[0]+r*.7*k*cos(a),p[1]+r*.7*k*sin(a),p[2]+r*.7*u),(r*.36,)*3,c2,sub=1)
    if ears:
        for sx in(-1,1):B.box((sx*rx*1.02,.0,z0-.42),(.16,.62,.80),c,b=.07);[B.cone((sx*rx*1.04,0,z0-.8),(sx*rx*(1.08+.04*i),-.1*i,z0-1.7),.06,.05,c2,k=6) for i in range(2)]
def hat_on(k,who,c='e8463c',c2='fff6e6',**kw):
    """надеть вязаную шапку на актёра (группа k)"""
    D=G.DIM.get(who,G.DIM["human"]);B=MB();khat(B,headfit(who),c,c2,D["hipz"]+D["neck"],**kw);return on_(k,who,obj(B,"Шапка "+who,"Реквизит"),"head")
def follow(x,who,b="head",off=(0,0,0),up=0.):
    """канал mv: предмет едет за костью вместе с её поворотом (off — в осях кости, up — прибавка по высоте)"""
    a=x.pres[who];n=x.n;P=bpos(x,who,b,off);sc=np.asarray(a["sc"],float)*np.ones(n);E=[];last=None
    for i in range(n):
        R=Matrix(np.asarray(a["poses"][i][b][1]).tolist()).to_4x4();q_=(Matrix.Rotation(rad(a["rz"][i]),4,'Z')@R).to_3x3();e=q_.to_euler('XYZ',last) if last else q_.to_euler('XYZ');last=e;E.append(e[:])
    E=np.degrees(np.array(E));return dict(x=P[:,0],y=P[:,1],z=P[:,2]+up,rx=E[:,0],ry=E[:,1],rz=E[:,2],s=sc)
def stand_(k,fig,x,y,z=0.,look=(0,0),sc=1.,jump=True):
    """поставить застывшую фигуру лицом к точке look; прыгает вместе с толпой набора"""
    rz=math.atan2(look[1]-y,look[0]-x)+pi/2;L=[inst(m,(x,y,z),rz,sc,"Толпа","Монстр в толпе") for m in fig]
    if jump:
        for o in L:o.parent=hops(k)
    put(k,L);return L
def leash(k,n,c='e8463c',r=.07,N=22,m=8):
    """поводок: труба от нуля вверх на 1, провисает в +X; тянуть между точками — leashmv"""
    B=MB();V_=[(4*(i/N)*(1-i/N)+r*1.2*cos(2*pi*j/m),r*sin(2*pi*j/m),i/N) for i in range(N+1) for j in range(m)];B.add(V_,[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(N) for j in range(m)],c,sm=True);return pr(k,n,B,shadow=False)
def leashmv(mv,n,P,Q,sag=.8):
    """натянуть поводок n от точек P к точкам Q ([кадры,3])"""
    d=np.asarray(Q,float)-np.asarray(P,float);L_=np.linalg.norm(d,axis=1)+1e-6;b=np.arccos(np.clip(d[:,2]/L_,-1,1));c=np.unwrap(np.arctan2(d[:,1],d[:,0]));mv[n]=dict(x=P[:,0],y=P[:,1],z=P[:,2],ry=np.degrees(b),rz=np.degrees(c),sx=arr(sag,len(L_)),sy=np.ones(len(L_)),sz=L_)
def ring3(B,r0,r1,z,w,c,n=30,y0=0.,m=0):
    """обод: эллипс r0×r1 на высоте z, толщина w (ошейник, венок, пояс)"""
    [B.cone((r0*cos(2*pi*i/n),y0+r1*sin(2*pi*i/n),z),(r0*cos(2*pi*(i+1)/n),y0+r1*sin(2*pi*(i+1)/n),z),w,w,c if isinstance(c,str) else c[i%len(c)],k=8,sm=True,m=m) for i in range(n)]
# ================================================================ материалы
def liquid(n,ramp,scale=.22,e=1.6,det=2.4,rough=.35,base=.22):
    """живая жидкость: шум по мировым координатам, время — LQ[n](кадры, время); второй вход — «застыла» 0…1"""
    m=bpy.data.materials.new("Жидкость "+n);m.use_nodes=True;nt=m.node_tree;N=nt.nodes.new;K=nt.links.new;b=nt.nodes["Principled BSDF"];g=N("ShaderNodeNewGeometry");t=N("ShaderNodeTexNoise");t.noise_dimensions='4D';t.inputs["Scale"].default_value=scale;t.inputs["Detail"].default_value=det;t.inputs["Distortion"].default_value=.8;K(g.outputs["Position"],t.inputs["Vector"])
    w=N("ShaderNodeValue");w.name="Время";K(w.outputs[0],t.inputs["W"]);h=N("ShaderNodeValue");h.name="Корка";h.outputs[0].default_value=0.
    def rp(cs):
        q=N("ShaderNodeValToRGB");K(t.outputs[0],q.inputs[0]);el=q.color_ramp.elements;el[0].position=cs[0][0];el[0].color=lin(cs[0][1]);el[1].position=cs[-1][0];el[1].color=lin(cs[-1][1]);[setattr(el.new(p),"color",lin(c)) for p,c in cs[1:-1]];return q
    a,c=rp(ramp[0]),rp(ramp[1]);x=N("ShaderNodeMix");x.data_type='RGBA';K(h.outputs[0],x.inputs[0]);K(a.outputs[0],x.inputs[6]);K(c.outputs[0],x.inputs[7]);hv_=N("ShaderNodeHueSaturation");hv_.inputs["Value"].default_value=base;K(x.outputs[2],hv_.inputs["Color"]);K(hv_.outputs[0],b.inputs["Base Color"]);K(x.outputs[2],b.inputs["Emission Color"]);b.inputs["Emission Strength"].default_value=e;b.inputs["Roughness"].default_value=rough;return m
def liqanim(m,fr,T,crust=0.,sp=.35):
    s=m.node_tree.nodes["Время"].outputs[0]
    for f,v in((fr[0],T*sp),(fr[-1],(T+len(fr)/30)*sp)):s.default_value=v;s.keyframe_insert("default_value",frame=f)
    s=m.node_tree.nodes["Корка"].outputs[0];cr_=np.asarray(crust,float)*np.ones(len(fr))
    for f,v in((fr[0],cr_[0]),(fr[-1],cr_[-1])) if np.ptp(cr_)<1e-6 else zip(fr,cr_):s.default_value=float(v);s.keyframe_insert("default_value",frame=f)
def flatmat(n,c,rough=.12,e=0.,metal=0.,a=1.):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=lin(c);b.inputs["Roughness"].default_value=rough;b.inputs["Metallic"].default_value=metal
    if e:b.inputs["Emission Color"].default_value=lin(c);b.inputs["Emission Strength"].default_value=e
    if a<1:
        b.inputs["Alpha"].default_value=a
        try:m.surface_render_method='BLENDED'
        except Exception:pass
    return m
# ================================================================ земля, небо, дома
def disc(c,R_=900,z=-.16,x=0,y=0,n=60):B=MB();B.add([(x+R_*cos(2*pi*i/n),y+R_*sin(2*pi*i/n),z) for i in range(n)],[tuple(range(n))],c);return B
def sky_day(k="sky",c=(0,40),n=26,R0=(300,460),z=(70,190),sc=(8,16)):put(k,clouds(n,c,R0,z,sc))
def sky_night(k="nsky",c=(0,0),n=190,moon=(-60,230,120),R_=430,clouds_=9):
    stars(k,(c[0],c[1],0),n,8,R_,.05,1.4,(.6,.8,1.2));B=MB();m=Vector((c[0]+moon[0],c[1]+moon[1],moon[2]));B.ball(tuple(m),(13,2.6,13),'fff2c4',sub=4,m=1);[B.ball(tuple(m+Vector((dx,-2.5,dz))),(s,.5,s),'f0dda0',sub=2,m=1) for dx,dz,s in((-4,3,2.4),(3.6,-2.6,1.8),(2.2,5.4,1.3))];o=put(k,obj(B,"Луна","Небо"));o.visible_shadow=False
    if clouds_:cloudring(k,tintcloud("ночное","28325e","3a4a8a",.20),clouds_,5,(260,360),(60,150),(7,12),(-1.2,1.2))
def hrow(k,X0,X1,y,s_=1.12,step=9.0,ex=(),seed=1,rz=0,night=False,sm_=None):
    hv,hn=G.hs;L=hn if night else hv;i=seed;x=X0
    while x<=X1:
        if not any(a-step*.5<x<b+step*.5 for a,b in ex):put(k,inst(L[(i*5+seed)%6],(x,y,0),rz,s_,n="Дом"))
        x+=step*s_;i+=1
def tiles(B,x0,x1,y0,y1,s,cols,z=0.,seed=1,g=.08):
    q=random.Random(seed)
    for i in range(int(round((x1-x0)/s))):
        for j in range(int(round((y1-y0)/s))):B.box((x0+(i+.5)*s,y0+(j+.5)*s,z-.15),(s-g,s-g,.36),q.choice(cols),b=.04)
STREET=dict(road='5d6474',line='f2f0e4',curb='c8bda8',walk=('dcc79c','d2bb8c','e4d2aa','cdb486'),grass='7fb45a',pole='3a4a68',glass='fff0c0')
def street(k,X=0.,L=130,y=13.,s_=1.12,ex=(),seed=1,night=False,lamps=True,trees=True,flags=True,second=True,c=None,yard=True,dash=True,kh=None):
    """улица вдоль X: дорога y −17…−3, тротуар −3…8, дома на y"""
    c=dict(STREET,**(c or {}));q=random.Random(seed*7);x0,x1=X-L/2,X+L/2;put(k,obj(disc(c["grass"],900,-.18,X),"Земля "+k));B=MB();B.box((X,-10,-.14),(L,14,.24),c["road"])
    if dash:[B.box((x0+3+i*6,-10,-.005),(2.8,.34,.03),c["line"]) for i in range(int(L/6))]
    for yy in(-3.1,-17.1):[B.box((x0+1.5+i*3,yy,.06),(2.92,.5,.36),c["curb"],b=.05) for i in range(int(L/3))]
    put(k,obj(B,"Дорога "+k));B=MB();tiles(B,x0,x1,-2.8,8.2,2.2,c["walk"],.04,seed);put(k,obj(B,"Тротуар "+k))
    for k1,nt_ in(((kh[0],False),(kh[1],True)) if kh else ((k,night),)):
        hrow(k1,x0+4,x1-4,y,s_,9.0,ex,seed,0,nt_)
        if second:hrow(k1,x0,x1,y+22,1.9,8.6,(),seed+2,0,nt_)
    tree,pine,GRS,FLW=G.gn
    if trees:
        for i in range(int(L/11)):
            x=x0+5+i*11+q.uniform(-1.5,1.5)
            if any(a-2<x<b+2 for a,b in ex):continue
            put(k,inst(tree,(x,7.2,0),i,q.uniform(.95,1.35),n="Дерево"))
        for i in range(int(L/16)):put(k,inst(q.choice([tree,pine]),(x0+i*16+q.uniform(-3,3),y+10,0),i,q.uniform(1.6,2.3),n="Дерево"))
    if lamps:
        B=MB();P=[x for x in np.arange(x0+8,x1,22) if not any(a<x<b for a,b in ex)]
        for x in P:B.cone((x,-1.9,0),(x,-1.9,.6),.50,.40,c["pole"],k=10);B.cone((x,-1.9,.4),(x,-1.9,8.4),.17,.13,c["pole"],k=8);B.box((x,-1.9,8.95),(.78,.78,1.05),c["glass"],b=.1,m=1 if night else 0);B.cone((x,-1.9,9.45),(x,-1.9,10.0),.72,.06,c["pole"],k=4)
        put(k,obj(B,"Фонари "+k))
        if flags:[garland(k,(a,-1.9,8.8),(b,-1.9,8.8),2.2,25,1.1) for a,b in zip(P,P[1:]) if b-a<23]
        if night or kh:[lp(kh[1] if kh else k,"lamp","POINT","Фонарь "+k,(x,-3.4,8.2),620,(1,.78,.46),size=.8) for x in P if abs(x-X)<34]
def plaza(k,X=0.,Y=0.,W_=96,H_=64,ring=30.,seed=2,night=False,cols=('dcb67c','d2a96e','e2bf88','cba065','d8b075'),grass='86b052',ex=(),s_=1.2,trees=True,sides=True,kh=None,step=9.0):
    """площадь в плитке; дома полукругом сзади (y=Y+ring) и по бокам. kh=("дом днём","дом ночью") — дома в отдельных наборах: днём и с горящими окнами"""
    q=random.Random(seed);put(k,obj(disc(grass,900,-.20,X,Y),"Земля "+k));B=MB();B.box((X,Y-6,-.12),(W_+2,H_+2,.2),'a88456');tiles(B,X-W_/2,X+W_/2,Y-6-H_/2,Y-6+H_/2,4.,cols,0.,seed,.10);put(k,obj(B,"Площадь "+k))
    for k1,nt_ in(((kh[0],False),(kh[1],True)) if kh else ((k,night),)):
        hrow(k1,X-W_/2-4,X+W_/2+4,Y+ring,s_,step,ex,seed,0,nt_);hrow(k1,X-W_/2-20,X+W_/2+20,Y+ring+20,1.8,8.6,(),seed+3,0,nt_)
        if sides:
            hv,hn=G.hs;L=hn if nt_ else hv
            for i in range(4):
                for sx in(-1,1):put(k1,inst(L[(i*3+(sx>0))%6],(X+sx*(W_/2+4),Y-8+i*10.5,0),-sx*.5*pi,s_,n="Дом"))
    tree,pine,GRS,FLW=G.gn
    if trees:
        for i in range(14):
            x=X+(-1)**i*q.uniform(14,W_/2-2);y=Y+ring-q.uniform(7,11)
            if any(a-3<x<b+3 for a,b in ex):continue
            put(k,inst(tree if i%3 else pine,(x,y,0),i,q.uniform(1.1,1.6),n="Дерево"))
def tower(k,TX=0.,TY=34.,hands=(.02,-.02),name="ПОЛДЕНЬ",w1='f0b68a',w2='e8a878',lit=False):
    """башня с часами лицом к −Y, циферблат на высоте 30.6; возвращает пустышки стрелок (час, минута)"""
    B=MB();B.box((TX,TY+4,16),(13,10,32),w2,b=.1);B.box((TX,TY+3.6,1.2),(14,11,2.4),'b08a80',b=.1);B.box((TX,TY+3.6,24),(14,11,.7),'fff6e2',b=.1);B.box((TX,TY+3.6,37),(14.4,11.4,.9),'fff6e2',b=.1);B.box((TX,TY+4,30.5),(12.6,9.6,13),w1,b=.1)
    for sx in(-1,1):
        for sy in(-1,1):B.box((TX+sx*4.8,TY+4+sy*3.6,42.4),(1.5,1.5,10),w1,b=.08)
    B.box((TX,TY+4,47.6),(12.6,9.8,1.0),'fff6e2',b=.1);B.cone((TX,TY+4,48),(TX,TY+4,58),9.2,.2,'d85a48',k=4);B.ball((TX,TY+4,59),(.8,.8,.8),'ffcf45',sub=2);B.cone((TX,TY+4,46.8),(TX,TY+4,41.6),1.6,2.9,'ffcf45',k=24,sm=True);B.ball((TX,TY+4,41.2),(.7,.7,.7),'8a5a1e',sub=2)
    for z in(8,15):
        for x in(-3.6,0,3.6):B.box((TX+x,TY-1.05,z),(1.9,.2,3.2),'fff6e2',b=.03);B.box((TX+x,TY-1.16,z),(1.5,.16,2.7),'ffd884' if lit else '8fd0ea',m=1 if lit else 0)
    B.box((TX,TY-1.1,2.8),(4.2,.4,5.6),'8a4a34',b=.06);CZ,CR,CY=30.6,5.3,TY-1.0;B.cone((TX,CY+.2,CZ),(TX,CY-.5,CZ),CR*1.10,CR*1.06,'c98a1e',k=48);[B.cone((TX+CR*1.02*cos(2*pi*i/48),CY-.55,CZ+CR*1.02*sin(2*pi*i/48)),(TX+CR*1.02*cos(2*pi*(i+1)/48),CY-.55,CZ+CR*1.02*sin(2*pi*(i+1)/48)),.30,.30,'ffcf45',k=8,sm=True) for i in range(48)];B.cone((TX,CY-.42,CZ),(TX,CY-.62,CZ),CR*.98,CR*.98,'fffaf0',k=48,m=1 if lit else 0)
    for i in range(12):a=pi/2-2*pi*i/12;k_=1.35 if i%3==0 else .8;B.box((TX+CR*.82*cos(a),CY-.70,CZ+CR*.82*sin(a)),(.34*k_,.12,.80*k_),'c9302a' if i==0 else '2a2f45',r=(0,pi/2-a,0))
    B.cone((TX,CY-.7,CZ),(TX,CY-1.0,CZ),CR*.09,CR*.09,'2a2f45',k=16);put(k,obj(B,"Башня "+k));E_=[]
    for n,L_,wd,c_,a in(("час "+k,.52,.13,'2a2f45',hands[0]),("минута "+k,.80,.085,'c9302a',hands[1])):
        B=MB();B.box((0,0,CR*L_/2-.2),(CR*wd,.16,CR*L_),c_,b=.03);e=pr(k,n,B,(TX,CY-.86,CZ));e.rotation_euler=(0,a,0);EM[n]=(e,EM[n][1],(0,a,0),EM[n][3]);E_.append(e)
    if name:put(k,text(name,(TX,CY-.35,21.8),1.7 if len(name)<9 else 13./len(name),'8a3a2a',ex=.05))
    return E_
def mountain(B,x,y,h,r,c=('7a8a78','6c7c6e','889a84'),snow='f4f8ff',seed=1,k=9,cap=.30):
    """гора-конус с гранями и снежной шапкой"""
    q=random.Random(seed);n=5;V=[]
    for j in range(n+1):
        u=j/n;R_=r*(1-u)**.9+.02;V.append([(x+R_*(1+q.uniform(-.13,.13))*cos(2*pi*(i+.5*(j%2))/k),y+R_*(1+q.uniform(-.13,.13))*sin(2*pi*(i+.5*(j%2))/k),h*u+(q.uniform(-.03,.03)*h if 0<j<n else 0)) for i in range(k)])
    for j in range(n):
        for i in range(k):
            a,b,c_,d=V[j][i],V[j][(i+1)%k],V[j+1][(i+1)%k],V[j+1][i];col=snow if (j+.5)/n>1-cap else q.choice(c);B.add([a,b,c_,d],[(0,1,2,3)],col)
# ================================================================ комната
def rm(k,X,Y=0.,wl='8fb0e0',st='9dbce8',fl=('b98252','ad7848','c18a5a'),W_=31,h=17,back=9.,win=None,winz=9.3,sky_='bfe3f2',rug=None,rugp=(0,-3.6),skirt='fff2dc',lamp=True,e=1.,ceil=False,stp=2.2,curt='e8604a',light_=True):
    """комната шириной W_, открыта к −Y: стены, полоски, плинтус, доски, ковёр, окно (x окна от центра)"""
    B=MB();y=Y+back;B.box((X,y+.4,h/2),(W_,.6,h),wl);n=int(W_/stp);[B.box((X-W_/2+(i+.5)*stp,y+.07,h/2),(stp*.42,.06,h),st) for i in range(n)];B.box((X,y-.05,.6),(W_,.5,1.2),skirt,b=.05)
    for sx in(-1,1):B.box((X+sx*(W_/2-.2),y-11,h/2),(.6,23,h),st);B.box((X+sx*(W_/2-.6),y-11,.6),(.4,23,1.2),skirt,b=.04)
    m=int(W_/1.92);[B.box((X-W_/2+.96+i*1.92,y-16,-.13),(1.88,34,.26),fl[i%len(fl)],b=.03) for i in range(m+1)]
    if rug:[B.ball((X+rugp[0],Y+rugp[1],.03*i),(8.2-1.5*i,4.8-1.0*i,.16),c,sub=4) for i,c in enumerate(rug)]
    if ceil:B.box((X,y-11,h+.2),(W_,24,.5),ceil)
    if win is not None:
        wx=X+win;B.box((wx,y-.1,winz),(6.2,.4,7.4),'fff6e6',b=.08)
        for sx in(-1,1):[B.box((wx+sx*(3.3+.30*i),y-.58-.12*(i%2),winz-.3),(.40,.34,9.0),curt,b=.10) for i in range(4)]
        B.cone((wx-4.9,y-.7,winz+4.4),(wx+4.9,y-.7,winz+4.4),.13,.13,'8a5a34',k=8)
    put(k,obj(B,"Комната "+k))
    if win is not None:
        B=MB();B.box((wx,y-.32,winz),(5.4,.10,6.6),sky_,m=1);o=put(k,obj(B,"Окно "+k));B=MB();B.box((wx,y-.42,winz),(.20,.12,6.6),'fff6e6');B.box((wx,y-.42,winz),(5.4,.12,.20),'fff6e6');put(k,obj(B,"Рама "+k))
    if light_:tri(k,X,Y,e)
def shelf(B,x,y,z,w=7.,seed=1,n=8,wood='8a5a34'):
    q=random.Random(seed);B.box((x,y,z),(w,1.4,.24),wood,b=.05)
    for i in range(n):B.box((x-w/2+.6+i*(w-1.2)/max(1,n-1)*.62,y,z+.75+.08*(i%3)),(.44,1.0,1.4+.16*(i%3)),q.choice(['e8463c','3f8fd8','ffcf45','4fb56a','8a5ac8','ff8a3a','f2f0e8']),b=.03)
    B.ball((x+w*.30,y,z+.62),(.52,.52,.52),q.choice(['ff6a5a','5fc8e8','ffcf45']),sub=3);B.cone((x+w*.43,y,z+.1),(x+w*.43,y,z+1.0),.24,.34,'fff2dc',k=12)
def frame_(B,x,y,z,w,h,c='8a5a34',c2='fff2dc',pic=None):
    B.box((x,y,z),(w,.18,h),c,b=.06);B.box((x,y-.10,z),(w-.4,.12,h-.4),c2)
    if pic:B.box((x,y-.17,z-h*.12),(w-.5,.05,h*.5),pic[0]);B.ball((x+w*.18,y-.20,z+h*.14),(w*.10,.04,w*.10),pic[1],sub=2)
# ================================================================ мебель и вещи: всё стоит в нуле, лицом к −Y
_ME={}
def me(n,f,*a,**k):
    """меш вещи один раз: me("диван красный",sofa,"e8463c")"""
    if n not in _ME:B=f(*a,**k);_ME[n]=mesh(B,n)
    return _ME[n]
def sofa(c='e8604a',w=7.2,c2=None,leg='6a4526',back=True):
    """диван: сиденье на z=1.75, спинка сзади"""
    B=MB();c2=c2 or c
    for sx in(-1,1):
        for sy in(-1,1):B.cone((sx*(w/2-.6),sy*1.1,0),(sx*(w/2-.5),sy*1.1,.5),.12,.18,leg,k=8)
    B.box((0,0,.85),(w,3.1,.9),c,b=.18);n=max(1,int(round((w-1.6)/2.7)));u=(w-1.7)/n
    for i in range(n):x=-(w-1.7)/2+(i+.5)*u;B.box((x,-.30 if back else 0,1.48),(u-.08,2.5 if back else 2.9,.62),c2,b=.20);(B.box((x,.72,2.65),(u-.10,.55,1.7),c2,b=.22) if back else None)
    if back:B.box((0,1.25,2.5),(w,.95,2.9),c,b=.30)
    for sx in(-1,1):B.box((sx*(w/2-.42),-.1,1.55),(.86,3.0,1.6),c,b=.28)
    return B
def wardrobe(c='a8683c',c2='c08450',w=5.2,h=8.6):
    B=MB();B.box((0,0,h/2+.2),(w,2.6,h),c,b=.08);B.box((0,-.05,h+.3),(w+.5,3.0,.4),c2,b=.06);B.box((0,-.05,.25),(w+.3,2.8,.5),c2,b=.05)
    for sx in(-1,1):B.box((sx*w*.245,-1.36,h/2+.35),(w*.44,.12,h-1.0),c2,b=.05);B.box((sx*w*.245,-1.43,h/2+.35),(w*.33,.06,h-1.9),c,b=.04);B.ball((sx*.28,-1.55,h/2+.2),(.12,.12,.12),'ffcf45',sub=2)
    return B
def table(w=6.,d=3.4,h=2.9,c='c98a48',leg='8a5630'):
    B=MB();B.box((0,0,h-.15),(w,d,.30),c,b=.08);[B.box((sx*(w/2-.4),sy*(d/2-.4),(h-.3)/2),(.36,.36,h-.3),leg,b=.04) for sx in(-1,1) for sy in(-1,1)];return B
def chair(c='d8806a',leg='8a5630',back=True):
    B=MB();B.box((0,0,1.55),(1.7,1.6,.26),c,b=.08);[B.box((sx*.66,sy*.6,.72),(.18,.18,1.45),leg) for sx in(-1,1) for sy in(-1,1)]
    if back:[B.box((sx*.66,.66,2.7),(.18,.18,2.2),leg) for sx in(-1,1)];B.box((0,.68,3.2),(1.6,.16,1.1),c,b=.08)
    return B
def bench(w=6.,c='a8683c',leg='3a4a68'):
    B=MB();[B.box((0,-.5+i*.5,1.5),(w,.42,.16),c,b=.04) for i in range(3)];[B.box((0,.95,2.2+i*.55),(w,.14,.42),c,b=.04) for i in range(3)]
    for sx in(-1,1):B.box((sx*(w/2-.6),0,.75),(.2,1.6,1.5),leg,b=.04);B.box((sx*(w/2-.6),.98,2.2),(.2,.16,2.4),leg,b=.03)
    return B
def boombox(c='e8463c',w=3.4,h=1.9):
    B=MB();B.box((0,0,h/2),(w,.95,h),c,b=.10);B.box((0,-.5,h*.86),(w*.92,.06,.20),'2a2f45',b=.02)
    for sx in(-1,1):B.cone((sx*w*.29,-.46,h*.42),(sx*w*.29,-.56,h*.42),h*.36,h*.36,'2a2f45',k=26);B.cone((sx*w*.29,-.55,h*.42),(sx*w*.29,-.62,h*.42),h*.27,h*.24,'8d95a3',k=26);B.ball((sx*w*.29,-.60,h*.42),(h*.11,.08,h*.11),'2a2f45',sub=2)
    B.box((0,-.50,h*.46),(w*.17,.08,h*.42),'ffcf45',b=.03);[B.box((-.12+i*.12,-.56,h*.40),(.07,.05,h*.24),'2a2f45') for i in range(3)];[B.cone((sx*w*.40,0,h),(sx*w*.36,0,h+.55),.07,.07,'8d95a3',k=6) for sx in(-1,1)];B.cone((-w*.36,0,h+.55),(w*.36,0,h+.55),.10,.10,'2a2f45',k=8);B.cone((w*.36,.2,h),(w*.62,.2,h+1.5),.03,.02,'c8d0dc',k=5);return B
def signpost(lines,c='c8303a',bg='fffaf0',w=4.4,h=2.2,z=4.4,pole='8a5a34',size=.62,tc=None,k_=1):
    """(меш, [надписи]) — табличка на столбе; надписи отдельно: положить в pr списком"""
    B=MB();B.cone((0,.1,0),(0,.1,z+h*.5),.14,.12,pole,k=8);B.box((0,-.08,z),(w,.22,h),c,b=.08);B.box((0,-.18,z),(w-.4,.14,h-.4),bg,b=.05);n=len(lines);return B,[text(t,(0,-.28,z+(n-1)*size*.56-i*size*1.12),size,tc or c,"Реквизит",ex=.015) for i,t in enumerate(lines)]
def car(c='e8463c',glass_='9fd0ea'):
    """машина вдоль X, 8.4 длиной, колёса на земле"""
    B=MB();B.box((0,0,1.45),(8.4,3.5,1.45),c,b=.32,seg=3);B.box((-.35,0,2.75),(4.7,3.1,1.5),c,b=.42,seg=3);B.box((-.35,0,2.72),(4.1,3.18,1.0),glass_,b=.10);[B.box((x,0,2.74),(.22,3.24,1.1),c) for x in(-.35,)]
    B.box((1.92,0,2.65),(.12,2.6,.9),glass_,r=(0,-.35,0));[B.box((sx*4.22,0,1.05),(.24,3.3,.42),'d8dde6',b=.08) for sx in(-1,1)];[B.ball((4.18,sy*1.15,1.65),(.16,.34,.30),'fff6c8',sub=2) for sy in(-1,1)];[B.ball((-4.18,sy*1.2,1.65),(.12,.32,.24),'c8202a',sub=2) for sy in(-1,1)]
    for x in(-2.6,2.6):
        for sy in(-1,1):B.cone((x,sy*1.35,.82),(x,sy*1.86,.82),.86,.86,'22242c',k=20);B.cone((x,sy*1.80,.82),(x,sy*1.92,.82),.48,.44,'d8dde6',k=14)
    return B
def bus(c='ffcf2e',L_=16.,h=5.6,driver=True):
    """жёлтый автобус вдоль X"""
    B=MB();B.box((0,0,h/2+1.0),(L_,4.6,h),c,b=.42,seg=3);B.box((0,0,1.9),(L_+.05,4.7,.36),'2a2f45');n=int((L_-3)/2.3)
    for sy in(-1,1):
        for i in range(n):B.box((-L_/2+2.4+i*2.3,sy*2.32,h*.72+.8),(1.8,.08,1.9),'8fd0ea',b=.05)
    B.box((L_/2-.02,0,h*.72+.8),(.10,3.8,2.1),'8fd0ea',b=.05);[B.ball((L_/2,sy*1.5,2.3),(.14,.34,.30),'fff6c8',sub=2) for sy in(-1,1)]
    for x in(-L_*.30,L_*.30):
        for sy in(-1,1):B.cone((x,sy*1.9,1.05),(x,sy*2.42,1.05),1.05,1.05,'22242c',k=20);B.cone((x,sy*2.36,1.05),(x,sy*2.50,1.05),.55,.50,'d8dde6',k=14)
    return B
def fridge(c='bfe8f8',w=3.8,h=8.2):
    B=MB();B.box((0,0,h/2),(w,2.8,h),c,b=.22);B.box((0,-1.42,h*.70),(w-.3,.16,h*.50),'d8f2fc',b=.12);B.box((0,-1.42,h*.22),(w-.3,.16,h*.36),'d8f2fc',b=.12);[B.box((w*.36,-1.60,z),(.16,.18,1.2),'8d95a3',b=.04) for z in(h*.62,h*.30)];return B
def stove(c='fbfaf4'):
    B=MB();B.box((0,0,1.7),(3.8,3.0,3.4),c,b=.10);B.box((0,-1.52,1.45),(3.0,.10,1.9),'2a2f45',b=.08);B.box((0,-1.60,2.50),(2.6,.10,.14),'8d95a3');B.box((0,.0,3.46),(3.8,3.0,.12),'2f3440',b=.04)
    for x in(-.9,.9):
        for y in(-.7,.7):B.cone((x,y,3.5),(x,y,3.60),.62,.62,'14161c',k=20);B.cone((x,y,3.59),(x,y,3.62),.34,.34,'8d95a3',k=16)
    [B.ball((-1.4+i*.7,-1.56,3.02),(.16,.12,.16),'e8463c',sub=2) for i in range(5)];return B
def lampf(c='ffcf7a',h=8.):
    B=MB();B.cone((0,0,0),(0,0,.3),1.1,.9,'6a4a34',k=16);B.cone((0,0,.3),(0,0,h),.12,.12,'d8a85a',k=8);B.cone((0,0,h-.6),(0,0,h+1.2),1.7,1.0,c,k=20,m=1);return B
def ladle(B,p,c='c8d0dc'):B.cone(p,(p[0],p[1],p[2]+2.2),.08,.08,c,k=7);B.ball((p[0],p[1]-.1,p[2]-.1),(.36,.36,.26),c,sub=2)
def cake(r=1.3,h=1.0,c='ffb8d0',c2='fff6ea',n=1,candle='5fc8e8'):
    B=MB();B.cone((0,0,-.10),(0,0,0),r*1.35,r*1.4,'ffffff',k=30);B.cone((0,0,0),(0,0,h),r,r,c,k=30);B.cone((0,0,h),(0,0,h+.14),r*1.04,r*.98,c2,k=30)
    for i in range(14):a=2*pi*i/14;B.ball((r*1.0*cos(a),r*1.0*sin(a),h+.06),(.20,.20,.20),c2,sub=2);B.ball((r*1.0*cos(a),r*1.0*sin(a),.08),(.16,.16,.16),'ff7aa0',sub=1)
    for i in range(6):a=2*pi*(i+.5)/6;B.ball((r*.62*cos(a),r*.62*sin(a),h+.26),(.17,.17,.17),'e8263a',sub=2)
    for i in range(n):x=(i-(n-1)/2)*.4;B.cone((x,0,h+.1),(x,0,h+1.0),.08,.08,candle,k=8);B.ball((x,0,h+1.18),(.10,.10,.20),'ffe27a',sub=2,m=1)
    return B
def umbrella(c='3f5fa8',c2='6f8fd8',r=2.6):
    """раскрытый зонт: ручка в нуле, купол над z=3.2"""
    B=MB();B.cone((0,0,0),(0,0,3.6),.06,.06,'3a2a20',k=7);n=10;m=5
    for i in range(n):
        for j in range(m):
            p=lambda i_,j_:(r*sin(.5*pi*j_/m)*cos(2*pi*i_/n),r*sin(.5*pi*j_/m)*sin(2*pi*i_/n),2.5+1.25*cos(.5*pi*j_/m)-(.16 if j_==m and i_%1 else 0));B.add([p(i,j),p(i+1,j),p(i+1,j+1),p(i,j+1)],[(0,1,2,3),(3,2,1,0)],c if i%2 else c2)
    B.cone((0,0,3.7),(0,0,4.1),.06,.02,'3a2a20',k=6);return B
def phone(k,n,loc,rz=0,w=5.2,h=9.6,bg='fff6ec',bz='1c1e28'):
    """большой телефон лицом к −Y; содержимое класть в pr(k,n,…) с y≈−.32"""
    B=MB();B.box((0,0,0),(w+.5,.42,h+.5),bz,b=.30,seg=3);B.box((0,-.20,0),(w,.08,h),bg,b=.03,m=1 if bg in("0c1020",) else 0);B.box((0,-.25,h/2-.28),(1.3,.06,.24),bz,b=.08);return pr(k,n,B,loc,rz)
def puddle(c='7fc4ee',r=1.,seed=1,n=40,z=.05):
    q=random.Random(seed);A=[q.uniform(.0,2*pi) for _ in range(4)];R_=lambda a:r*(1+.14*sin(2*a+A[0])+.09*sin(3*a+A[1])+.06*sin(5*a+A[2]));B=MB();v=[(R_(2*pi*i/n)*cos(2*pi*i/n),R_(2*pi*i/n)*sin(2*pi*i/n)*.72,z) for i in range(n)];B.add(v,[tuple(range(n))],c);B.add([(x*.80-.05*r,y*.80+.04*r,z+.012) for x,y,_ in v],[tuple(range(n))],'b4e2fb');B.add([(x*.30-.38*r,y*.26+.26*r,z+.02) for x,y,_ in v],[tuple(range(n))],'ffffff');return B
def drops(k,N=26,c='8fd4f8',s=.10):
    """капли: K отдельных шариков, двигать dropanim"""
    B=MB();B.ball((0,0,0),(s,s,s*1.5),c,sub=2);m=mesh(B,"Капля "+k);L=[inst(m,(0,0,-9),0,.0001,"Реквизит","Капля") for _ in range(N)]
    for i,o in enumerate(L):o.visible_shadow=False
    put(k,L);return L
def dropanim(L,fr,t,src,per=.8,g=14.,spread=.7,on=1.,seed=3,z0=0.,v0=0.,sc=1.,vs=1.):
    """src: [n,3] или точка; капли срываются по очереди и падают на z0"""
    q=np.random.default_rng(seed);S_=np.asarray(src,float);S_=S_ if S_.ndim==2 else np.tile(S_,(len(t),1));on=np.asarray(on,float)*np.ones(len(t))
    for i,o in enumerate(L):
        ph=i/len(L);dx,dy=q.uniform(-1,1,2)*spread;p=((t/per+ph)%1.);w=p*per;ix_=np.clip(np.arange(len(t))-(w*30).astype(int),0,len(t)-1);P=S_[ix_].copy();P[:,0]+=dx*(1+vs*w);P[:,1]+=dy*(1+vs*w);P[:,2]+=v0*w-.5*g*w*w;k=np.where((P[:,2]>z0)&(on>.02),sc*np.clip(w*20,0,1)*on,.0001);key3(o,"location",fr,P);[key(o,"scale",j,fr,k) for j in range(3)]
def burst(L,fr,t,t0,src,up=9.,sp=4.,g=18.,life=1.3,sc=1.,seed=5,z0=None,on=True):
    """брызги/искры веером из точки src в момент t0 (t0 — число или список: капли делятся поровну)"""
    q=np.random.default_rng(seed);T0=list(t0) if isinstance(t0,(list,tuple)) else [t0];S_=np.asarray(src,float);S_=S_ if S_.ndim==2 else np.tile(S_,(len(T0),1))
    for i,o in enumerate(L):
        j=i%len(T0);a=q.uniform(0,2*pi);v=q.uniform(.35,1.)*sp;u=q.uniform(.45,1.)*up;w=t-T0[j];k_=(w>=0)&(w<life);z=S_[j][2]+u*w-.5*g*w*w;P=np.stack([S_[j][0]+cos(a)*v*w,S_[j][1]+sin(a)*v*w*.7,z],1);k_&=(z>(S_[j][2]-3 if z0 is None else z0));k=np.where(k_&bool(on),sc*q.uniform(.6,1.3)*np.clip(1.15-w/life,0,1),.0001);key3(o,"location",fr,P);[key(o,"scale",m,fr,k) for m in range(3)]
def balls(k,N=26,c='ffa024',s=.16,m=1,n="Брызги"):
    """набор светящихся шариков для burst/dropanim"""
    B=MB();B.ball((0,0,0),(s,)*3,c,sub=2,m=m);me_=mesh(B,n+k);L=[inst(me_,(0,0,-30),0,.0001,"Реквизит",n) for _ in range(N)]
    for o in L:o.visible_shadow=False
    put(k,L);return L
def puffs(k,N=12,c='8a8490',s=1.,n="Клуб"):
    """клубы дыма/пара: двигать puffanim"""
    B=MB();q=random.Random(3);[B.ball((q.uniform(-.5,.5),q.uniform(-.4,.4),q.uniform(-.4,.4)),(q.uniform(.45,.75),)*3,c,sub=2) for _ in range(5)];me_=mesh(B,n+k);L=[inst(me_,(0,0,-30),q.uniform(0,6),.0001,"Реквизит",n) for _ in range(N)]
    for o in L:o.visible_shadow=False;o["s"]=s
    put(k,L);return L
def puffanim(L,fr,t,src,t0=-9.,per=1.1,vz=2.6,spread=.6,sc=1.,seed=4,wind=(0,0),t1=99.):
    """дым идёт из src с момента t0 до t1; src — точка или [n,3]"""
    q=np.random.default_rng(seed);S_=np.asarray(src,float);S_=S_ if S_.ndim==2 else np.tile(S_,(len(t),1))
    for i,o in enumerate(L):
        a,b=q.uniform(-1,1,2);p=((t/per+i/len(L))%1.);born=t-p*per;ix_=np.clip(np.arange(len(t))-(p*per*30).astype(int),0,len(t)-1);P=S_[ix_].copy();P[:,0]+=(a*spread+wind[0])*p*per*1.2;P[:,1]+=(b*spread+wind[1])*p*per*1.2;P[:,2]+=vz*p*per;k=np.where((born>=t0)&(born<t1),o["s"]*sc*(.30+1.0*p)*np.clip((1-p)*2.8,0,1),.0001);key3(o,"location",fr,P);[key(o,"scale",m,fr,np.maximum(k,.0001)) for m in range(3)]
def sparks(k,box,N=26,K=3,s=.09,c=('ffb02a','ffe27a','ff7a1a'),n="Искры"):
    """облачка светящихся точек; двигать flakesanim (v<0 — вверх)"""
    L=[];x0,x1,y0,y1,z0,z1=box
    for j in range(K):B=MB();q=random.Random(40+j);[B.ball((q.uniform(x0,x1),q.uniform(y0,y1),q.uniform(z0,z1)),(s*q.uniform(.6,1.5),)*3,q.choice(c),sub=1,m=1) for _ in range(N)];o=obj(B,n+str(j),"Реквизит");o.visible_shadow=False;L.append(o)
    put(k,L);return L
def zzz(k,n,loc,s=1.):
    """«Z» спящего: три буквы на пустышке"""
    return pr(k,n,[text("Z",(i*.9*s,0,i*1.15*s),(.8+.35*i)*s,'ffffff',"Реквизит",ex=.03,emit=.6) for i in range(3)],loc,shadow=False)
def calendar_(k,n,loc,word,sub_,c='e8463c',s=1.):
    """отрывной листок: слово крупно"""
    B=MB();B.box((0,0,0),(3.4*s,.16,3.8*s),'fffdf4',b=.05);B.box((0,-.08,1.45*s),(3.4*s,.16,.9*s),c,b=.05);[B.cone((x*s,-.10,1.95*s),(x*s,-.10,2.15*s),.07,.07,'8d95a3',k=6) for x in(-.9,.9)];return pr(k,n,[B.obj(n,coll("Реквизит")),text(word,(0,-.12,-.35*s),1.5*s if len(word)<4 else 4.6*s/len(word),'2a2f45',"Реквизит",ex=.01),text(sub_,(0,-.19,1.45*s),.52*s,'ffffff',"Реквизит",ex=.01)],loc)
# ================================================================ проигрыватель
arr=lambda v,n:np.asarray(v,float) if isinstance(v,(list,np.ndarray)) and len(v)==n else np.full(n,float(v))
def bpos(x,who,b,off=(0,0,0)):
    """точка кости актёра в мире (+ сдвиг в осях кости)"""
    a=x.pres[who];L=np.array(a["loc"],float);rz=np.radians(np.array(a["rz"],float));sc=np.asarray(a["sc"],float)*np.ones(len(L));P=np.array([np.asarray(p[b][0])+np.asarray(p[b][1])@np.array(off,float) for p in a["poses"]],float)*sc[:,None];return np.stack([L[:,0]+P[:,0]*np.cos(rz)-P[:,1]*np.sin(rz),L[:,1]+P[:,0]*np.sin(rz)+P[:,1]*np.cos(rz),L[:,2]+P[:,2]],1)
CH_=dict(x=("location",0),y=("location",1),z=("location",2),rx=("rotation_euler",0),ry=("rotation_euler",1),rz=("rotation_euler",2),sx=("scale",0),sy=("scale",1),sz=("scale",2))
def move(n_,m,f0,fr):
    """m: каналы предмета; чего нет — стоит на месте"""
    e,b0,r0,s0=EM[n_];n=len(fr);m=dict(m or {})
    if "s" in m:
        for i,c in enumerate(("sx","sy","sz")):m.setdefault(c,np.asarray(arr(m["s"],n))*s0[i]/(s0[0] or 1))
        m.pop("s")
    if "at" in m:P=np.asarray(m.pop("at"),float);P=P if P.shape==(n,3) else np.tile(P,(n,1));[m.setdefault(c,P[:,i]) for i,c in enumerate("xyz")]
    for c,(dp,i) in CH_.items():
        d=(b0 if dp=="location" else r0 if dp[0]=="r" else s0)[i]
        if c in m:
            v=arr(m[c],n);v=np.radians(v) if dp[0]=="r" else v if dp[0]=="l" else np.where(np.abs(v)<1e-4,1e-4,v);key(e,dp,i,fr if np.ptp(v)>1e-9 else [f0],v if np.ptp(v)>1e-9 else [v[0]])
        else:key(e,dp,i,[f0],[d])
def roll(extra=None,base=None):
    """проигрывает все планы; extra(q,x,on,mv) — своё: может менять on (множество наборов) и mv (движение предметов)"""
    base=base or {}
    def hook(q,x):
        f0,n,fr,t=x.f0,x.n,x.fr,x.t;S_=q["set"].split();on=set(S_)|set(q.get("on") or ());[on.update(base.get(s,())) for s in S_];mv={k:dict(v) for k,v in (q.get("mv") or {}).items()};x.T=q["t"]+t
        for w in x.pres:
            if "a_"+w in GR:on.add("a_"+w)
        on-=set(q.get("off") or ())
        if extra:extra(q,x,on,mv)
        see={o.name for k in on for o in GR.get(k,())};done=set()
        for k in GR:
            for o in GR[k]:
                if o.name not in done:done.add(o.name);vis([o],f0,o.name in see and o.get("who",None) in(None,*x.pres))          # предмет может входить в несколько наборов; вещь без хозяина в кадре не видна
        for n_ in EM:
            if EK[n_]&on:move(n_,mv.get(n_),f0,fr)
            elif n_ in mv:print("  ! двигаю невидимое:",q["name"],n_)
        for n_ in mv:
            if n_ not in EM:print("  ! нет предмета:",q["name"],n_)
        h=q.get("hop")
        for k,e in HOP.items():
            if k not in on:continue
            if h:
                a=h if np.isscalar(h) else h.get(k,0)
                if q.get("dance") and q["dance"][0] in G.beat:Pb,ph=G.beat[q["dance"][0]];v=a*np.abs(np.sin(pi*((t+q["dance"][1]-ph)/Pb)))
                else:v=a*np.abs(np.sin(pi*t/.42))
                key(e,"location",2,fr,v)
            else:key(e,"location",2,[f0],[0.])
        lk=q.get("lk") or {}
        for g in on:
            for l,e,tag in LMP.get(g,()):
                k=lk.get(tag,lk.get(g,1.));v=arr(k,n);crv(l.data,"energy",0,fr if np.ptp(v)>1e-9 else [f0],e*(v if np.ptp(v)>1e-9 else v[:1]))
    play(hook)
def on_(k,w,o,b="head"):
    """вещь на кости актёра; группа a_<кто> видна сама, другие имена — через on"""
    bonechild(o,ACT_()[w][0],b);o.visible_shadow=False;o["who"]=w;put(k,o);return o
ACT_=lambda:G.ACT
def beats(*ids,**alias):
    """ритм для «толчка» камеры и прыжков толпы: beats(toc="toctoc")"""
    import lib
    for a,i in alias.items():d=lib.item(i);s=lib._j()["songs"][d["song"]];P=60/s["bpm"];G.beat[a]=(P,(s["beat0"]-d["off"])%P)
