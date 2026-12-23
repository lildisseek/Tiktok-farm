"""Персонажи «Свидетеля»: сборка, кости, лицо точками."""
import numpy as np
from mesh import *
PN=["pel","tor","neck","head","uaL","faL","haL","uaR","faR","haR","thL","shL","ftL","thR","shR","ftR","brL","brR","skirt","haL1","haR1","haL2","haR2","xL","xR","xH","xT"]
PI_={k:i for i,k in enumerate(PN)};NP_=len(PN)
SK="#e8bd9b"
# ---------- размеры: рост стоя, таз, корпус, плечи, рука, голова
DIM=dict(vasya=dict(hip=.70,thi=.31,shi=.30,ank=.09,tor=.56,tw=.48,td=.28,sh=.275,ua=.235,fa=.235,hw=.43,hh=.53,sc=1.,leg=.115),
 masha=dict(hip=.45,thi=.19,shi=.185,ank=.075,tor=.47,tw=.36,td=.25,sh=.205,ua=.17,fa=.175,hw=.39,hh=.485,sc=.80,leg=.085),
 papa=dict(hip=.74,thi=.33,shi=.32,ank=.09,tor=.60,tw=.55,td=.31,sh=.315,ua=.25,fa=.25,hw=.45,hh=.55,sc=1.08,leg=.125),
 cop=dict(hip=.76,thi=.34,shi=.33,ank=.09,tor=.60,tw=.53,td=.32,sh=.305,ua=.255,fa=.255,hw=.43,hh=.54,sc=1.06,leg=.12),
 killer=dict(hip=.76,thi=.34,shi=.33,ank=.09,tor=.60,tw=.54,td=.33,sh=.31,ua=.255,fa=.255,hw=.43,hh=.54,sc=1.06,leg=.12),
 lida=dict(hip=.68,thi=.30,shi=.30,ank=.08,tor=.54,tw=.50,td=.31,sh=.28,ua=.225,fa=.225,hw=.42,hh=.52,sc=.96,leg=.115),
 orlova=dict(hip=.72,thi=.32,shi=.31,ank=.09,tor=.56,tw=.45,td=.27,sh=.265,ua=.24,fa=.235,hw=.41,hh=.53,sc=.98,leg=.11),
 grisha=dict(hip=.68,thi=.30,shi=.30,ank=.08,tor=.56,tw=.54,td=.34,sh=.295,ua=.235,fa=.235,hw=.43,hh=.52,sc=1.,leg=.115))
for _d in DIM.values():_d["ua"]*=1.22;_d["fa"]*=1.17
FACEH=.70 # доля высоты головы от подбородка до линии волос
def head_poly(w,k=1.,dz=0.):
    """сечение головы: спереди четыре узкие панели, по бокам и сзади срезы; обход против часовой сверху"""
    a=w/.43;x=np.array([-.185,-.095,0,.095,.185,.215,.215,.13,-.13,-.215,-.215])*a*k;z=np.array([.190,.207,.212,.207,.190,.10,-.10,-.20,-.20,-.10,.10])*a*k+dz;return x,z
def head_ring(w,y,k=1.,dz=0.,tilt=0.):
    x,z=head_poly(w,k,dz);yy=np.full(len(x),float(y));yy+=tilt*(z-z.max())/(z.max()-z.min());return np.c_[x,yy,z]
def head_mesh(D,skin,slot,topk=.10):
    """голова без волос: передние панели несут текстуру лица"""
    w,h=D["hw"],D["hh"];H=h*FACEH;ys=[0,.05*h,.40*h,H,H+topk*h];ks=[.955,.985,1.,.995,.96];R_=[head_ring(w,y,k) for y,k in zip(ys,ks)];F=[];C=[];U=[];xm=.185*w/.43
    for i in range(4):
        a,b=R_[i],R_[i+1];n=len(a)
        for j in range(n):
            e=(j+1)%n;q=[a[j],a[e],b[e],b[j]]
            if j<4 and i<3:F.append(q);U.append([((p[0]/(ks[i] if t<2 else ks[i+1])+xm)/(2*xm),p[1]/H) for t,p in enumerate(q)])
            else:F.append(q);U.append(None)
    A=[];B=[]
    for f,u in zip(F,U):(A if u is not None else B).append((f,u))
    m=faces([f for f,u in A],"#ffffff",[u for f,u in A],layer=100+slot);b=faces([f for f,u in B]+[R_[0][::-1],R_[-1]],skin);return m+b
def cap_mesh(D,col,back=.06,top=1.,grow=.006):
    w,h=D["hw"],D["hh"];H=h*FACEH;L=[];z0=-.004
    for y,k in ((H-.010,1.0),(H+.05*h,1.022),(H+.14*h,1.015),(H+.235*h,.93),(H+.305*h,.72),(H+.335*h,.40)):
        r=head_ring(w,0,k*(1+grow/.2),z0);r[:,1]=H-.010+(y-(H-.010))*top;t=(r[:,2]-r[:,2].max())/(r[:,2].max()-r[:,2].min());r[:,1]+=back*t*(1-(y-H)/(.30*h))**1.;L.append(r)
    return loft(L,col).jit(.07,3)
def hand_mesh(kind,sc,skin,side):
    """кисть вниз по −Y; side=+1 левая (большой палец внутрь, к −X·side)"""
    P=[loft([ring_rect(.082,.034,.008,-.088),ring_rect(.092,.040,.010,-.045),ring_rect(.062,.044,.012,.004)],skin)]
    for i in range(4):
        x=(-.033+i*.022);l=[.058,.068,.064,.050][i if side>0 else 3-i]
        if kind=="open":P.append(box(.018,l,.022,skin,x,-.088-l/2,.002).jit(.04,i))
        elif kind=="fist":
            P+=[box(.018,.030,.024,skin,x,-.098,.006),box(.018,.024,.040,skin,x,-.110,.026),box(.018,.036,.020,skin,x,-.092,.044)]
        else: # указывает: вытянут второй палец
            if i==(1 if side>0 else 2):P.append(box(.018,.075,.022,skin,x,-.088-.037,.002))
            else:P+=[box(.018,.024,.040,skin,x,-.102,.022),box(.018,.034,.020,skin,x,-.086,.042)]
    th=box(.022,.058,.024,skin,0,-.029,0).rot(z=-38*side) if kind=="open" else box(.022,.052,.024,skin,0,-.026,0).rot(x=-40,z=-10*side)
    P.append(th.at(-.046*side,-.032,.008 if kind=="open" else .020));return join(P).scl(sc*1.12)
def shoe(D,col,sole,lace=None,boot=0,scr=0):
    s=D["sc"];w,l=.118*s,.255*s;a=D["ank"];z=.045*s
    P=[loft([ring_rect(w,l,.018,-a,0,z),ring_rect(w,l,.018,-a+.026*s,0,z)],sole),loft([ring_rect(w*.96,l*.97,.02,-a+.026*s,0,z),ring_rect(w*.92,l*.86,.025,-a+.068*s,0,z-.004),ring_rect(w*.88,l*.52,.02,-a+.105*s,0,z-.040*s)],col)]
    if boot:P.append(loft([ring_rect(w*.98,.125*s,.02,-a+.09*s,0,-.008),ring_rect(w*.94,.115*s,.02,-a+.175*s,0,-.008)],col))
    if lace:P+=[box(w*.62,.010*s,.014*s,lace,0,-a+(.074+.022*i)*s,z+(.052-.026*i)*s).rot(x=0) for i in range(3)]
    if scr:P+=[box(.007,.004,.052,"#ffffff",.012+i*.026,0,0,em=.25).rot(y=-20,x=22).at(0,-a+.078*s,z+.062*s) for i in range(2)]
    return join(P)
def slipper(D):
    s=D["sc"];a=D["ank"];p="#f07fb0";w=.135*s
    P=[loft([ring_rect(w,.27*s,.03,-a,0,.05*s),ring_rect(w,.27*s,.03,-a+.022*s,0,.05*s)],"#f7c6da"),ball(w*.60,.075*s,.105*s,8,5,p).at(0,-a+.040*s,.115*s)]
    for q in (-1,1):P+=[loft([ring_ell(.016*s,.010*s,0,6),ring_ell(.026*s,.012*s,.05*s,6),ring_ell(.012*s,.008*s,.105*s,6)],p).rot(z=-16*q,x=-28).at(.030*s*q,-a+.10*s,.105*s),ball(.010*s,col="#1a1020",nu=6,nv=4).at(.030*s*q,-a+.075*s,.205*s)]
    P.append(ball(.013*s,col="#ffffff",nu=6,nv=4).at(0,-a+.055*s,.222*s));return join(P)
def limb(r0,r1,l,col,n=8,k=.92,bulge=1.05,top=1):
    """отрезок вниз по −Y с закруглённым верхом"""
    return loft([ring_ell(r1*.95,r1*.95*k,-l,n),ring_ell(r1*bulge,r1*bulge*k,-l*.72,n),ring_ell(r0,r0*k,-l*.18,n),ring_ell(r0*.96,r0*.96*k,r0*.30,n),ring_ell(r0*.55,r0*.55*k,r0*.78,n)],col)
def mask_mesh(D,slot):
    """маска: гладкое яйцо спереди головы, рисунок — слой лица"""
    w,h=D["hw"],D["hh"];nu,nv=16,12;F=[];U=[];rx,ry,rz=w*.53,h*.50,w*.30;cy=h*.47
    f=lambda i,j:(np.radians(-90+180*i/nu),np.radians(-88+176*j/nv))
    P=lambda i,j:(lambda a,b:np.array([rx*np.sin(a)*np.cos(b)*(1-.10*max(0,-np.sin(b))),ry*np.sin(b)+cy,rz*np.cos(a)*np.cos(b)+w*.31]))(*f(i,j))
    for i in range(nu):
        for j in range(nv):
            q=[P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)];F.append(q);U.append([(p[0]/(2*rx)+.5,(p[1]-cy)/(2*ry)+.5) for p in q])
    return faces(F,"#ffffff",U,layer=100+slot)
def hood_mesh(D,col="#27324e"):
    w,h=D["hw"],D["hh"];P=[];nu,nv=14,9;rx,ry,rz=w*.66,h*.66,w*.66;cy=h*.52;cz=-w*.05
    V=lambda i,j:np.array([rx*np.sin(2*PI*i/nu)*np.cos(-PI/2+PI*j/nv),ry*np.sin(-PI/2+PI*j/nv)+cy,rz*np.cos(2*PI*i/nu)*np.cos(-PI/2+PI*j/nv)+cz]);F=[];G=[]
    for i in range(nu):
        for j in range(nv):
            q=[V(i,j),V(i+1,j),V(i+1,j+1),V(i,j+1)];c=np.mean(q,0)
            if c[2]>w*.26 and c[1]<h*.94:continue
            q=[v for t,v in enumerate(q) if np.linalg.norm(v-q[t-1])>1e-6]
            if len(q)>2:F.append(q);G.append([v*np.array([.93,.93,.93])+np.array([0,cy*.07,0]) for v in q][::-1])
    P.append(faces(F,col).jit(.08,5));P.append(faces(G,"#0b0f1c"))
    a=np.linspace(-.72*PI,.72*PI,15);rim=[(w*.555*np.sin(t),cy+h*.575*np.cos(t),w*.29+.02*np.cos(t)) for t in a];P.append(tube(rim,w*.062,6,col))
    for q in (-1,1):P.append(loft([ring_ell(.012,.012,-.20,7,.155*q,.10),ring_ell(.058,.045,-.12,7,.185*q,.09),ring_ell(.070,.055,.02,7,.215*q,.06),ring_ell(.055,.05,.18,7,.228*q,.05),ring_ell(.02,.02,.30,7,.225*q,.04)],col).jit(.08,7))
    return join(P)
def slab(pts,z,d,col):
    """плоская фигура толщиной d лицом в +Z (точки x,y в любом порядке обхода, выпуклая или почти)"""
    p=np.array(pts,float);a=np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1])
    if a<0:p=p[::-1]
    f=np.c_[p,np.full(len(p),z+d)];b=np.c_[p,np.full(len(p),z-d)];n=len(p);c=np.r_[p.mean(0),z+d];F=[[c,f[i],f[(i+1)%n]] for i in range(n)]+[[b[i],b[(i+1)%n],f[(i+1)%n],f[i]] for i in range(n)];return faces(F,col)
def build(kind,slot,**o):
    """→ (сетка с номерами частей, размеры)"""
    D=dict(DIM["killer" if kind=="mask" else kind]);s=D["sc"];Q={};L=D["leg"]
    def add(p,*m):Q.setdefault(p,[]).extend(m)
    skin=dict(vasya=SK,masha="#ecc0a4",papa="#e2b08a",cop="#ddab88",killer="#1d2436",lida="#e6b795",orlova="#e5bfa6",grisha="#dcab8b").get(kind,SK) if not(kind=="killer" and o.get("unmask")) else "#ddab88";um=bool(o.get("unmask"));tw,td,th=D["tw"],D["td"],D["tor"];hl=[]
    top,sleeve,pants,sho,sole,cuff={"vasya":("#3f73c4","#3f73c4","#28324f","#26324e","#c9d2dc",None),"masha":("#e3b021","#e3b021","#2f3354","#b3232b","#cfd3da","#c25a1c"),"papa":("#7c2440","#7c2440","#3c5f9e","#9a5a30","#5b3520","#651c34"),
      "cop":("#30509a","#30509a","#22335f","#1a2238","#3a4662","#30509a"),"killer":("#27324e","#27324e","#1a2136","#141a2a","#3a4662","#1c2438"),"lida":("#27324e","#27324e","#d9a78b","#f07fb0","#f7c6da","#1c2438"),
      "orlova":("#d9cfae","#d9cfae","#2b2f3c","#20242e","#3b404c","#c8bd98"),"grisha":("#24452f","#24452f","#1f2a26","#191512","#2c2622","#b98a2c")}[kind]
    if kind=="lida" and o.get("robe"):top=sleeve="#c65f86";cuff="#f3d3df"
    shirt=kind=="masha" and o.get("shirt")
    if shirt:top=sleeve="#dfe3ee";cuff="#d8574a"
    # ноги
    pl=[loft([ring_rect(tw*.86,td*.86,.04,-.10*s),ring_rect(tw*.94,td*.92,.05,.02*s),ring_rect(tw*.90,td*.88,.05,.10*s)],pants)]
    add("pel",*pl)
    for q in "LR":
        add("th"+q,limb(L,L*.80,D["thi"],pants));add("sh"+q,ball(L*.84,L*.84,L*.84,8,5,pants).at(0,-.01,.012),limb(L*.80,L*.64,D["shi"]-.02,pants))
        f=slipper(D) if kind=="lida" else shoe(D,sho,sole,lace={"papa":"#d8a35e","cop":"#2a3450","killer":None}.get(kind),boot=kind in("papa","cop","killer","orlova"),scr=(kind=="papa" and q=="L"))
        if o.get("barefoot"):f=join([loft([ring_rect(.10*s,.22*s,.02,-D["ank"],0,.04*s),ring_rect(.09*s,.17*s,.02,-D["ank"]+.05*s,0,.03*s),ring_rect(.07*s,.09*s,.02,-D["ank"]+.10*s,0,-.01)],skin)]+[box(.016*s,.02*s,.03*s,skin,(-.036+.018*i)*s,-D["ank"]+.012*s,.155*s) for i in range(5)])
        add("ft"+q,f)
    # корпус
    R4=lambda k:[ring_rect(tw*1.04,td*1.05,.045,-.075*s),ring_rect(tw*1.02,td*1.02,.05,.10*th),ring_rect(tw*.985,td*.98,.05,.80*th),ring_rect(tw*.965,td*.95,.05,.955*th),ring_rect(tw*.86,td*.78,.05,1.0*th)]
    add("tor",loft(R4(1),top).jit(.035,2));zf=td*.5;nz=lambda y:zf*(1.02 if y<.5*th else .99)
    ny=th+.012
    if kind=="vasya":add("tor",cyl(.118,.098,.045,9,"#31599c").at(0,th-.028,.005))
    if shirt:
        add("tor",cyl(.100,.084,.045,9,"#d8574a").at(0,th-.028,.004),*[loft([ring_rect(tw*1.035,td*1.045,.05,y*th),ring_rect(tw*1.03,td*1.04,.05,(y+.055)*th)],"#d8574a") for y in (.22,.45,.68)])
    if kind=="masha" and not shirt:
        add("tor",loft([ring_rect(tw*1.06,td*1.07,.045,-.085*s),ring_rect(tw*1.06,td*1.07,.045,-.045*s)],"#c25a1c"),cyl(.105,.088,.05,9,"#c25a1c").at(0,th-.03,.004),box(.020,th*.80,.012,"#b5531b",0,th*.42,zf*1.03),box(.018,.055,.014,"#dfe6ee",0,th*.77,zf*1.05))
        for q in (-1,1):add("tor",box(.075,.012,.012,"#b5531b",0,0,0).rot(z=-32*q).at(.095*q,th*.13,zf*1.03))
        if not o.get("noflower"):
            fl=[box(.024,.024,.010,"#ffffff",x*.024,y*.024,0,em=.12) for x,y in ((1,0),(-1,0),(0,1),(0,-1))]+[box(.026,.026,.014,"#d3222a",em=.12)];add("tor",join(fl).at(.092,th*.60,zf*1.03))
    if kind=="papa":
        add("tor",cyl(.12,.105,.05,9,"#2b3360").at(0,th-.025,.0),box(.018,th*.66,.010,"#511428",0,th*.36,zf*1.03))
        for q in (-1,1):
            z=zf*1.03;add("tor",slab([(0,th*.60),(.105*q,th*.80),(.150*q,th*.985),(.085*q,th*1.0),(.0*q,th*.74)],z,.014,"#a0405a"),box(.10,.014,.012,"#5c182e").rot(z=-24*q).at(.15*q,th*.16,zf*1.03))
        nb=o.get("buttons",4);add("tor",*[ball(.0135,col="#e8bf3a",nu=7,nv=4,em=.12).at(.022,th*(.52-.125*i),zf*1.05) for i in range(nb)])
    if kind=="cop":
        v="#1b2338";z=zf*1.06
        add("tor",loft([ring_rect(tw*.99,td*1.14,.05,.10*th),ring_rect(tw*.95,td*1.12,.05,.84*th)],v),cyl(.115,.10,.075,9,"#1b2338").at(0,th-.05,0),*[box(.055,.18*th,td*1.10,v,.125*q,.90*th,0) for q in (-1,1)])
        zz=td*.575
        add("tor",box(.075,.022,.010,"#c9d6ef",-.085,.60*th,zz),box(.115,.022,.010,"#c9d6ef",.105,.60*th,zz),box(.060,.040,.010,"#2c3654",-.150,.70*th,zz),*[box(.045,.006,.012,"#8d9cc0",-.150,(.69+.018*i)*th,zz+.002) for i in range(3)],ball(.027,.036,.012,8,5,"#e8bf3a",em=.1).at(.135,.61*th,zz+.004),*[box(.125,.075,.014,"#2a3553",.095*q,.42*th,zz) for q in (-1,1)],*[box(.125,.075,.014,"#2a3553",.095*q,.24*th,zz) for q in (-1,1)],box(tw*1.05,.045,td*1.07,"#141a2c",0,-.045,0),box(.06,.05,.012,"#c9d6ef",0,-.045,td*.545))
    if kind in("killer","lida"):
        if o.get("robe"):
            add("tor",box(tw*1.05,.035,td*1.07,"#8f3458",0,.18*th,0),*[box(.03,.03,.008,"#ffe3ee",x,y*th,zf*1.03,em=.05).rot(z=45) for x,y in ((-.15,.35),(.12,.45),(-.06,.62),(.16,.72),(-.17,.70),(.05,.28))])
        else:
            add("tor",box(.013,th*.80,.012,"#8b98b4",0,th*.42,zf*1.03),*[box(.085,.012,.012,"#9aa8c4").rot(z=22*q).at(.13*q,th*.18,zf*1.03) for q in (-1,1)],loft([ring_rect(.30,.24,.05,.93*th),ring_rect(.26,.21,.05,1.06*th)],"#202a44"))
        add("skirt",loft([ring_rect(tw*1.12,td*1.22,.05,-.30*s),ring_rect(tw*1.04,td*1.08,.05,.02)],top))
        if kind=="lida" and not o.get("robe"):add("skirt",loft([ring_rect(tw*1.05,td*1.13,.05,-.375*s),ring_rect(tw*1.04,td*1.12,.05,-.30*s)],"#d9698f"))
    if kind=="orlova":
        add("tor",box(.012,th*.8,.010,"#a59b78",0,th*.42,zf*1.03),cyl(.12,.10,.05,9,"#39404f").at(0,th-.03,0),*[ball(.011,col="#6b5a34",nu=6,nv=4).at(.05,th*(.62-.16*i),zf*1.04) for i in range(4)],box(tw*1.06,.032,td*1.08,"#b7ab85",0,.14*th,0))
        for q in (-1,1):z=zf*1.03;add("tor",slab([(0,th*.64),(.095*q,th*.80),(.135*q,th*.985),(.075*q,th*1.0),(.0*q,th*.76)],z,.014,"#efe6c6"))
        add("skirt",loft([ring_rect(tw*1.20,td*1.32,.05,-.34*s),ring_rect(tw*1.04,td*1.08,.05,.02)],top))
        if o.get("vest"):
            z=zf*1.045;add("tor",box(.21,th*.74,.014,"#1b2338",0,th*.50,z),*[box(.19,.034,.012,"#2c3654",0,th*(.24+.14*i),z+.008) for i in range(5)],box(.17,.055,.010,"#dfe6ee",0,th*.80,z+.010),box(.12,.010,.012,"#c9d2dc",.012,th*.455,z+.014).rot(),box(.115,.022,.008,"#0a0d14",0,0,0).rot(z=24).at(.012,th*.45,z+.012),*[box(.004,.026,.004,"#c9b98a").rot(z=a).at(.012+x,th*.45+y,z+.017) for a,x,y in ((20,-.040,-.012),(-14,-.015,.008),(32,.012,-.004),(-28,.038,.020))])
            for q in (-1,1):add("tor",box(.030,th*.80,.030,"#e8dfc2",.120*q,th*.46,zf*1.06).rot())
    if kind=="grisha":
        g="#e8bf3a";add("tor",cyl(.125,.11,.06,9,"#1b3524").at(0,th-.03,0),box(.016,th*.72,.010,"#16301f",0,th*.40,zf*1.03),*[ball(.0145,col=g,nu=7,nv=4,em=.12).at(q*.055,th*(.66-.15*i),zf*1.05) for i in range(4) for q in (-1,1)],*[box(.115,.022,.13,g).at(q*(tw*.5-.02),th*.945,0) for q in (-1,1)],box(tw*1.06,.030,td*1.08,"#14281b",0,.06*th,0))
        add("skirt",loft([ring_rect(tw*1.10,td*1.16,.05,-.16*s),ring_rect(tw*1.04,td*1.08,.05,.02)],top))
    # руки
    ar=.082*s
    for q,sg in (("L",1),("R",-1)):
        lng=kind!="vasya"
        add("ua"+q,loft([ring_ell(ar*.86,ar*.82,-D["ua"]*(.72 if not lng else 1.0),8),ring_ell(ar*1.04,ar*1.0,-D["ua"]*.45,8),ring_ell(ar*1.08,ar*1.04,-.02,8),ring_ell(ar*.90,ar*.90,ar*.52,8),ring_ell(ar*.42,ar*.42,ar*.92,8)],sleeve).jit(.04,4))
        if not lng:add("ua"+q,cyl(.052*s,.058*s,D["ua"]*.36,8,skin).at(0,-D["ua"],0));add("fa"+q,ball(.054*s,nu=8,nv=5,col=skin),loft([ring_ell(.036*s,.033*s,-D["fa"],8),ring_ell(.052*s,.050*s,-D["fa"]*.30,8),ring_ell(.052*s,.050*s,0,8)],skin))
        else:add("fa"+q,ball(ar*.84,nu=8,nv=5,col=sleeve),loft([ring_ell(ar*.66,ar*.63,-D["fa"]*.94,8),ring_ell(ar*.82,ar*.80,-D["fa"]*.35,8),ring_ell(ar*.84,ar*.80,0,8)],sleeve).jit(.04,6),cyl(ar*.70,ar*.70,.032*s,8,cuff).at(0,-D["fa"]*.99,0))
        gl="#141a2a" if kind in("killer","lida") and not o.get("robe") else skin
        for i,kd in enumerate(("open","fist","point")):add("ha"+q+("" if i==0 else str(i)),hand_mesh(kd,s,gl,sg))
        if kind=="cop":add("ua"+q,box(.075,.085,.012,"#101728").rot(y=90).at(sg*ar*1.06,-.055,0),*[box(.034,.010,.014,c).rot(z=a).at(0,0,0).rot(y=90).at(sg*ar*1.10,-.045-.022*k,z*.0+.014*u) for k,c in enumerate(("#e8bf3a","#e6ecf8")) for a,u in ((32,-1),(-32,1)) for z in (1,)])
        if kind=="grisha":
            nb=o.get("cuffL",3) if q=="L" else 3;add("fa"+q,cyl(ar*.86,ar*.86,.075*s,8,"#1b3524").at(0,-D["fa"]*.98,0))
            for i in range(3):
                y=-D["fa"]*(.60+.13*i)
                if i<nb:add("fa"+q,ball(.0145,col=g,nu=7,nv=4,em=.12).at(sg*ar*.93,y,0))
                else:add("fa"+q,box(.004,.026,.004,"#d8d0b0").rot(z=30).at(sg*ar*.93,y-.008,0),box(.004,.018,.004,"#d8d0b0").rot(x=40).at(sg*ar*.93,y-.004,.006))
    # шея и голова
    w,h=D["hw"],D["hh"];H=h*FACEH
    if kind in("killer","lida") and not o.get("robe") and not um:add("head",mask_mesh(D,slot),hood_mesh(D));add("neck",cyl(.10,.10,.10,8,"#1a2136").at(0,-.05,0))
    else:
        add("neck",cyl(.078*s,.072*s,.10,8,skin).at(0,-.045,0));add("head",head_mesh(D,skin,slot,.10 if kind not in("cop","grisha") else .004))
        hc=dict(vasya="#5b4336",masha="#a34a2e",papa="#54392b",cop="#2e2528",lida="#7a3b22",orlova="#33241f",grisha="#b9b7b0",killer="#2e2528")[kind]
        if kind in("vasya","papa","cop","grisha","killer"):add("head",cap_mesh(D,hc,back=.075,top=1 if kind in("vasya","papa","killer") else .30))
        if um:add("neck",loft([ring_ell(.17,.15,-.06,10),ring_ell(.23,.20,.0,10),ring_ell(.25,.23,.06,10),ring_ell(.19,.17,.10,10)],"#202a44",(0,0)).jit(.08,3))
        if kind in("papa","cop","grisha","killer"):
            for q in (-1,1):add("head",ball(.030,.045,.03,7,5,skin).at(q*(w*.5+.008),H*.50,-.015),box(.022,H*(.62 if kind=="papa" else .30),.10,hc,q*(w*.5-.002),H*(.66 if kind=="papa" else .86),.030))
        if kind=="papa":
            r0=[head_ring(w,y,k,.004) for y,k in ((-.012,.93),(.075,1.018))];add("head",loft(r0,hc).jit(.05,1).tf(np.diag([1,1,1,1.]))) if 0 else None
        if kind=="cop":
            b="#2b4a94";y=H+.012;n=14
            add("head",loft([ring_ell(w*.545,w*.56,y,n),ring_ell(w*.545,w*.56,y+.032,n)],"#22397a"),loft([ring_ell(w*.55,w*.565,y+.032,n),ring_ell(w*.55,w*.565,y+.046,n)],"#c23a48"),loft([ring_ell(w*.545,w*.56,y+.046,n),ring_ell(w*.56,w*.575,y+.075,n),ring_ell(w*.70,w*.70,y+.135,n),ring_ell(w*.66,w*.66,y+.155,n),ring_ell(w*.3,w*.3,y+.165,n)],b).jit(.04,2))
            vz=[(w*.60*np.sin(a),y+.004-.016*np.cos(a)*1.4,w*.40+w*.36*np.cos(a)) for a in np.linspace(-1.35,1.35,9)];vi=[(p[0]*.92,y+.022,w*.40+(p[2]-w*.40)*.35) for p in vz];add("head",faces([[vz[i],vz[i+1],vi[i+1],vi[i]] for i in range(8)]+[[vi[i],vi[i+1],vz[i+1],vz[i]] for i in range(8)],"#1b2f66"))
            add("head",loft([ring_ell(.036,.012,0,8),ring_ell(.044,.014,.035,8),ring_ell(.030,.010,.075,8)],"#e8bf3a",em=.1).at(0,y+.040,w*.615),box(.026,.026,.012,"#1f3f9a").rot(z=45).at(0,y+.078,w*.645))
        if kind=="grisha":
            y=H+.015;n=12;add("head",loft([ring_ell(w*.535,w*.55,y,n),ring_ell(w*.535,w*.55,y+.085,n),ring_ell(w*.50,w*.51,y+.10,n)],"#1b3524"),loft([ring_ell(w*.542,w*.557,y+.004,n),ring_ell(w*.542,w*.557,y+.026,n)],"#e8bf3a"))
            vz=[(w*.50*np.sin(a),y-.006,w*.42+w*.32*np.cos(a)) for a in np.linspace(-1.35,1.35,7)];vi=[(p[0]*.95,y+.016,w*.42+(p[2]-w*.42)*.3) for p in vz];add("head",faces([[vz[i],vz[i+1],vi[i+1],vi[i]] for i in range(6)]+[[vi[i],vi[i+1],vz[i+1],vz[i]] for i in range(6)],"#12251a"))
        if kind in("masha","lida","orlova"):
            add("head",cap_mesh(D,hc,back=.03));a=w/.43;lo={"masha":-.03,"lida":.0,"orlova":-.12}[kind]
            bx=np.array([.232,.232,.145,-.145,-.232,-.232])*a;bz=np.array([.075,-.115,-.222,-.222,-.115,.075])*a
            rr=lambda y,k,dz=0:np.c_[bx*k,np.full(6,y),bz*k+dz];add("head",loft([rr(lo*h,.86,.0),rr((lo+.10)*h,.98),rr(.62*h,1.0),rr(.80*h,.97)],hc).jit(.06,9))
            for q in (-1,1):add("head",loft([ring_ell(.012*a,.022*a,(.20 if kind=="masha" else .05)*h,6,q*.214*a,.105*a),ring_ell(.026*a,.050*a,.36*h,6,q*.217*a,.100*a),ring_ell(.028*a,.060*a,.60*h,6,q*.215*a,.090*a),ring_ell(.02*a,.05*a,.78*h,6,q*.20*a,.07*a)],hc).jit(.05,4))
        if kind=="masha":
            for q,n_ in ((1,"brL"),(-1,"brR")):
                br=[ball(.058,.050,.055,8,5,hc).at(q*.012,-.045,0),ball(.054,.048,.052,8,5,hc).at(q*.020,-.115,.004),ball(.046,.044,.046,8,5,hc).at(q*.022,-.180,.004),ball(.030,.050,.030,7,5,hc).at(q*.020,-.245,.002)];bw=[box(.050,.046,.050,"#d8232b").rot(z=32*q,y=20).at(q*.012,.030,.018),box(.050,.044,.046,"#d8232b").rot(z=-22*q,y=-10).at(q*.052,-.004,.020),box(.030,.030,.034,"#b81a22").at(q*.030,.012,.032)]
                add(n_,join([join(br).jit(.07,2).scl(1.18,1.06,1.18),join(bw).scl(1.25)]))
        if kind=="lida":
            for i,(x,y,z) in enumerate([(-.13,.40,.10),(0,.43,.115),(.13,.40,.10),(-.17,.36,-.02),(.17,.36,-.02),(-.07,.46,0),(.07,.46,0),(0,.42,-.12)]):add("head",cyl(.034,.034,.085,8,["#e879a7","#7fc4e8","#f2c14e"][i%3]).at(0,-.042,0).rot(z=90).at(x,y+.10*h,z))
    for k,ms in (o.get("extra") or {}).items():add(k,*ms)
    M_=join([join(v).part(PI_[k]) for k,v in Q.items()])
    if o.get("black"):M_.c[:]=.0035;M_.m[:,1]=-1;M_.m[:,2:]=0 # чёрный силуэт
    return M_,D
# ---------- лицо 64×64 (x вправо у зрителя = левая сторона персонажа), alpha .8 — светится в темноте
def rgb(s):return np.array([int(s[1:][i:i+2],16) for i in (0,2,4)],np.uint8)
def face_img(kind,f):
    """f: lid 0..1 (1 — открыт), px,py −1..1 зрачки, br — подъём внутреннего края брови (грусть +, злость −), bh — высота, mouth, sweat, tape"""
    A=np.zeros((64,64,4),np.uint8);Y,X=np.mgrid[0:64,0:64]+.0;kd=kind
    sk=rgb(dict(vasya=SK,masha="#ecc0a4",papa="#e2b08a",cop="#ddab88",lida="#e6b795",orlova="#e5bfa6",grisha="#dcab8b").get(kd,SK)).astype(float);A[...,:3]=sk;A[...,3]=255
    hc=rgb(dict(vasya="#4a352b",masha="#6d2f1d",papa="#3d2a21",cop="#261f22",lida="#5e2c19",orlova="#2a1d1a",grisha="#8f8d88").get(kd,"#4a352b"));dk=np.array([36,20,24],np.uint8);brc=np.array(dict(masha=[62,24,18],lida=[84,38,26],orlova=[38,26,24]).get(kd,[42,27,24]),np.uint8);sh=(sk*.72).astype(np.uint8);sh2=(sk*.86).astype(np.uint8)
    def put(m,c,a=255):A[m,:3]=c;A[m,3]=a
    # гребёнка волос
    if kd in("vasya","masha","papa","cop","lida","orlova"):
        put(Y<2,hc)
        for i in range(0,64,3):
            l=5 if (i<8 or i>55) else 4;put((X==i)&(Y<l+((i*7)%3==0)),hc)
    ex,ey=18.4,25.;rx,ry=(8.5,9.2) if kd not in("cop","grisha","orlova") else (8.0,8.0);lid=float(np.clip(f.get("lid",1.),0,1));br=f.get("br",1.);bh=f.get("bh",0.);px,py=f.get("px",0.),f.get("py",0.)
    if kd in("masha","lida","orlova"):rx*=.97
    for q in (-1,1):
        cx=32+q*(32-ex);E=((X-cx)/rx)**2+((Y-ey)/ry)**2<=1;top=ey-ry+(1-lid)*ry*1.7
        # верхнее веко идёт под наклоном брови
        tl=top+br*1.3*((X-cx)*q/rx)*-1*0+(X-cx)*q*(-.10*br)
        op=E&(Y>=tl)
        if lid<.12:put(E&(np.abs(Y-(ey+ry*.45+((X-cx)/rx)**2*-1.2))<.9),dk)
        else:
            put(E&~op,sh2);put(op,np.array([236,244,252]),205);put(op&((X-cx)*1.>rx*.35)&(E),np.array([214,228,246]),205)
            x0=cx+px*4.2+q*(-.6);y0=ey+1+py*4.0;s=1.6 if kd!="cop" else 2.1;P=(np.abs(X-x0)<=s)&(np.abs(Y-y0)<=s)&op;put(P,np.array([16,14,24]))
            put((np.abs(X-x0-s-1)<.6)&(np.abs(Y-y0)<.6)&op,np.array([16,14,24]))
            put((np.abs(Y-tl+.6)<1.0)&(np.abs(X-cx)<rx*.98),dk)
        # брови: толстая черта, внутренний конец выше при грусти
        ix,ox=cx-q*7.5,cx+q*9.5;yb=11.2-bh*2.6;yi,yo=yb-br*2.9,yb+br*2.6;t=(X-ix)/(ox-ix);yy=yi+(yo-yi)*t;th=2.35 if kd not in("grisha","orlova","lida") else (3.0 if kd=="grisha" else 1.4)
        put((t>=0)&(t<=1)&(np.abs(Y-yy-.6*np.sin(t*PI)*-1)<th*(1-.35*np.abs(t-.35))),brc if kd!="grisha" else np.array([205,203,196]))
        if br>.4 and kd in("vasya","masha","papa"):
            for k in (0,1):
                y1=yb-br*3.2-3.6-k*2.2;t=(X-(cx-q*5))/(q*(9.5-3*k));put((t>=0)&(t<=1)&(np.abs(Y-(y1+t*3.2))<.62),sh)
        if kd in("lida","orlova") and lid>.12:put((np.abs(X-(cx+q*(rx+1)))<1.1)&(np.abs(Y-(tl.min()+2))<1.6),dk)
        if kd=="grisha":put(E&(np.abs(Y-(ey+ry+1.2))<.6),sh)
    # нос
    t=(Y-25)/14.;put((t>=0)&(t<=1)&(np.abs(X-(31.2+t*2.6))<1.9),sh);put((Y>=38)&(Y<40)&(X>=26.5)&(X<35.5),sh)
    if kd=="grisha":put(((X-31.5)/5.2)**2+((Y-37)/3.6)**2<=1,(sk*np.array([1.0,.80,.76])).clip(0,255).astype(np.uint8))
    # борода и усы
    if kd=="papa":
        bd=rgb("#4b3226");n=np.random.RandomState(3).rand(64,64)>.90;m=(X<3.5+np.clip((Y-24)*.10,0,4))&(Y>18)|(X>60.5-np.clip((Y-24)*.10,0,4)-1)&(Y>18)|(Y>56.5-3*(np.abs(X-32)>19))|((np.abs(X-32)>17)&(Y>49));put(m,bd);put(m&n,(bd*1.35).astype(np.uint8))
        w_=np.abs(X-32);put((w_<11.5)&(np.abs(Y-(44.2+(w_/11.5)**2*3.2))<1.9-(w_/11.5)*.6),bd)
    if kd=="grisha":w_=np.abs(X-32);put((w_<15)&(np.abs(Y-(44.4+(w_/15)**1.6*5.2))<3.4-(w_/15)*2.2),np.array([222,220,212]))
    # рот
    mo=f.get("mouth","rest");my=50. if kd!="papa" else 51.;w_=np.abs(X-32);md=np.array([74,22,26]);tg=np.array([176,60,62])
    if kd in("lida","orlova"):md=np.array([150,34,48]) if kd=="lida" else np.array([110,52,52])
    if f.get("tape"):
        m=(Y>41)&(Y<56);put(m,np.array([128,150,190]));put(m&((X+Y*.6)%19<4),np.array([158,180,216]));put(m&((Y<42.5)|(Y>54.5)),np.array([98,118,158]))
    elif mo=="rest":put((w_<7.2)&(Y>=my-1)&(Y<my+1),md);put((w_<4.2)&(Y>=my+1)&(Y<my+2.4),md)
    elif mo=="flat":put((w_<6.5)&(np.abs(Y-my)<.9),md)
    elif mo=="smile":put((w_<9.5)&(np.abs(Y-(my+1.8-(w_/9.5)**2*3.6))<.95),md)
    elif mo=="grin":m=(w_<11)&(Y>my-2.2-(w_/11)**2*0)&(Y<my+4.2-(w_/11)**2*5.2);put(m,md);put(m&(Y<my+.8),np.array([238,238,230]));put(m&(X%4<.6)&(Y<my+.8),np.array([170,165,165]))
    elif mo=="sad":put((w_<7)&(np.abs(Y-(my-.4+(w_/7)**2*2.4))<.95),md)
    elif mo=="s":m=(w_<4.6)&(np.abs(Y-my)<2.0);put(m,md);put(m&(Y<my-.6),np.array([232,232,226]))
    elif mo=="o":m=(w_/4.2)**2+((Y-my)/4.6)**2<=1;put(m,md);put(m&(Y>my+2.2),tg)
    elif mo=="a":m=(w_/6.6)**2+((Y-my)/4.4)**2<=1;put(m,md);put(m&(Y>my+1.8),tg);put(m&(Y<my-2.6),np.array([236,236,230]))
    elif mo=="A":m=(w_/7.4)**2+((Y-my)/6.8)**2<=1;put(m,md);put(m&(Y>my+3.0),tg);put(m&(Y<my-4.4),np.array([236,236,230]))
    if f.get("sweat",kd in("vasya","masha","papa")):
        k=f.get("sw",0.);c=np.array([176,222,255])
        for x,y in ((6.5,15+k*6),(56.5,36+k*8)):put(((np.abs(X-x)<1.1)&(np.abs(Y-y)<2.6))|((np.abs(X-x)<2.1)&(np.abs(Y-y-.5)<1.1)),c,205)
    if f.get("blush"):
        for q in (-1,1):put((((X-(32+q*19))/5)**2+((Y-40)/2.6)**2<=1)&((X+Y)%2<1),(sk*np.array([1,.72,.70])).clip(0,255).astype(np.uint8))
    return A
def mask_img(flip=False,crack=0):
    """маска: белая, красная полоса сверху справа вниз влево (как в 1–3 сериях); flip — вторая маска, полоса в другую сторону"""
    A=np.zeros((64,64,4),np.uint8);Y,X=np.mgrid[0:64,0:64]+.0;A[...,:3]=(232,238,246);A[...,3]=205
    for q in (-1,1):
        cx=32+q*14.5;y=Y-(27.5-q*0-((X-cx)*q)*-.06);e=((X-cx)/8.6)**2+(y/4.6)**2;A[e<=1.25,:3]=(150,156,170);A[e<=.74]=(8,8,14,255);A[(e>.74)&(e<=1.25)&((X*3+Y*5)%7<2),:3]=(196,202,214)
    t=Y/63.;c=43.5-20*t+3.2*np.sin(t*PI*1.15);w=2.3+.9*np.sin(t*9.7)+.5*np.sin(t*23.);m=np.abs(X-c)<w;A[m]=(214,20,26,205)
    if flip:A=A[:,::-1].copy()
    return A
