"""Огромные лица за стеклом и большой палец. kid(имя, …) → словарь объектов; kidanim(K,f0,fr,t,p); thumb(имя, …); всё в единицах «полширины головы»."""
import bpy,math,random,numpy as np
from stage import *
import bmesh
def sup(B,p,d,c,e=3.6,sub=4,m=0,r=(0,0,0)):
    """сглаженный куб (суперэллипсоид)"""
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1)
    for v in bm.verts:k=(abs(v.co.x)**e+abs(v.co.y)**e+abs(v.co.z)**e)**(1/e);v.co=v.co/k
    bmesh.ops.scale(bm,vec=d,verts=bm.verts);B.bm(bm,c,None,m,True,Matrix.Translation(p)@Euler(r).to_matrix().to_4x4())
def flat(B,pts,y,c):
    v=[(x,y,z) for x,z in pts];B.add(v,[tuple(range(len(v)))],c)
ell=lambda rx,rz,n=24,cx=0,cz=0:[(cx+rx*math.cos(2*pi*i/n),cz+rz*math.sin(2*pi*i/n)) for i in range(n)]
EY=(.43,.13);TOP=.29                       # глаз: центр (x,z) и верх над центром
def kid(n,skin='f2bf96',skin2='e2a27a',hair='d9692c',hair2='c2551c',iris='5a3a22',body='3f86d8',style="boy",col="Небо"):
    K={};e=bpy.data.objects.new("Голова "+n,None);coll(col).objects.link(e);K["root"]=e;L=[]
    def fin(B,k,loc=(0,0,0),show=True):
        o=obj(B,f"{k} {n}",col);o.parent=e;o.location=loc;o.visible_shadow=False;K[k]=o
        if show:L.append(o)
        return o
    B=MB();sup(B,(0,0,0),(1.0,.92,1.04),skin,3.4,5)
    for sx in(-1,1):B.ball((sx*1.0,.08,-.06),(.17,.13,.27),skin2,sub=3);B.ball((sx*1.05,.0,-.06),(.09,.07,.17),skin,sub=3);B.ball((sx*.64,-.835,-.27),(.17,.05,.11),'f59a8c' if style!="girl" else 'ff8f98',sub=3)
    B.ball((0,-.93,-.13),(.115,.11,.09),skin2,sub=3);sup(B,(0,.22,-2.02),(1.95,1.0,.92),body,3.,4);B.cone((0,.10,-1.02),(0,.10,-1.30),.62,.70,skin2,k=28,sm=True)
    for sx in(-1,1):B.ball((sx*EY[0],-.875,EY[1]),(.225,.075,.265),'ffffff',sub=4);B.box((sx*.42,-.70,-1.30),(.62,.16,.26),'ffffff',r=(.5,0,sx*.30),b=.05)
    if style=="boy":
        rnd=random.Random(3);[B.ball((sx*(.50+.10*(i%3)-.02*i),-.905,-.10-.055*(i//3)-.02*(i%2)),(.022,.02,.022),'c97a4a',sub=1) for sx in(-1,1) for i in range(5)]
        sup(B,(0,.16,.62),(1.05,.90,.60),hair,2.8,4)
        for i,(x,z,s,a) in enumerate(((-.80,.62,.34,.5),(-.46,.78,.36,.2),(-.10,.84,.38,-.1),(.28,.80,.36,-.35),(.64,.72,.36,-.2),(.88,.50,.28,.1))):B.ball((x,-.74+.08*abs(x),z),(s,.26,s*.72),[hair,hair2][i%2],sub=3,r=(0,a,0))
        for i,(x,y,z) in enumerate(((-.35,.1,1.18),(.08,.0,1.26),(.42,.15,1.16),(.0,.5,1.16),(-.65,.3,1.02),(.7,.3,1.0))):B.ball((x,y,z),(.30,.28,.26),[hair2,hair][i%2],sub=3)
        for i in range(5):B.box((-1.5+i*.75,-.80+.05*abs(i-2),-1.95),(.16,.10,1.5),'ffd24a',b=.04)
    if style=="friend":
        sup(B,(0,.16,.56),(1.07,.93,.66),hair,3.,4);B.box((0,-.84,.62),(1.72,.24,.40),hair,b=.12,seg=4)
        for sx in(-1,1):
            for i in range(28):a,b=2*pi*i/28,2*pi*(i+1)/28;B.cone((sx*EY[0]+.335*math.cos(a),-1.01,EY[1]-.02+.335*math.sin(a)),(sx*EY[0]+.335*math.cos(b),-1.01,EY[1]-.02+.335*math.sin(b)),.040,.040,'22242e',k=6)
            B.box((sx*.90,-.72,EY[1]+.04),(.06,.62,.06),'22242e')
        B.box((0,-1.01,EY[1]+.02),(.20,.05,.06),'22242e');[B.box((0,-.80,-1.62-i*.30),(3.2,.10,.13),'ffffff',b=.03) for i in range(3)]
    if style=="girl":
        sup(B,(0,.18,.58),(1.06,.92,.64),hair,3.,4)
        for i in range(7):x=-.84+i*.28;B.ball((x,-.80+.06*abs(x),.66-.05*abs(i-3)),(.19,.17,.26),[hair,hair2][i%2],sub=3)
        for sx in(-1,1):
            for j,(x,z,s) in enumerate(((1.22,.62,.34),(1.42,.28,.36),(1.48,-.12,.33),(1.40,-.48,.26))):B.ball((sx*x,.25,z),(s,.30,s*1.05),[hair2,hair][j%2],sub=3)
            B.ball((sx*1.06,.10,.80),(.15,.15,.15),'ff5a8a',sub=3);[B.ball((sx*(1.06)+k*.20,.02,.90),(.17,.09,.13),'ff5a8a',sub=3,r=(0,-k*.5,0)) for k in(-1,1)]
    fin(B,"base")
    for sx,k in((-1,"R"),(1,"L")):
        B=MB();B.ball((0,0,0),(.128,.05,.158),iris,sub=4);B.ball((0,-.022,0),(.082,.045,.104),'15101a',sub=3);B.ball((-.045,-.060,.055),(.036,.016,.042),'ffffff',sub=2,m=1);B.ball((.045,-.058,-.06),(.018,.010,.02),'ffffff',sub=2,m=1);fin(B,"pup"+k,(sx*EY[0],-.930,EY[1]))
        B=MB();sup(B,(0,0,-.5),(.255,.115,.5),skin2 if style!="friend" else skin,3.2,4);fin(B,"lid"+k,(sx*EY[0],-.895,EY[1]+TOP))
        B=MB();B.box((0,0,0),(.47,.10,.034),'3a2018',b=.015);fin(B,"lash"+k,(sx*EY[0],-.985,EY[1]+TOP))
        B=MB();B.box((0,0,0),(.46,.13,.115),hair2 if style!="friend" else hair,b=.05,seg=3);fin(B,"brow"+k,(sx*EY[0],-.93,.56))
    ym=-.955;arc=lambda w,h,t,n=16:[(-w+2*w*i/n,h*((2*i/n-1)**2)) for i in range(n+1)]+[(w-2*w*i/n,h*((1-2*i/n)**2)-t*(1-.55*abs(1-2*i/n))) for i in range(n+1)]
    B=MB();flat(B,arc(.20,-.03,.050),ym,'4a1c20');fin(B,"m_flat",(0,0,-.50),False)
    B=MB();flat(B,arc(.30,.13,.062),ym,'4a1c20');fin(B,"m_smile",(0,0,-.56),False)
    B=MB();flat(B,arc(.20,-.10,.055),ym,'4a1c20');fin(B,"m_sad",(0,0,-.48),False)
    B=MB();U_=[(-.36,.05),(.36,.05)]+[(.36*math.cos(a),.05-.40*math.sin(a)) for a in np.linspace(.06,pi-.06,18)];flat(B,U_,ym,'5a1a22');flat(B,[(-.31,.05),(.31,.05),(.29,-.055),(-.29,-.055)],ym-.012,'ffffff');flat(B,[(.21*math.cos(a),-.22-.115*math.sin(a)+.06) for a in np.linspace(0,2*pi,20)],ym-.012,'f0707e');fin(B,"m_laugh",(0,0,-.45),False)
    B=MB();flat(B,ell(.27,.34),ym,'4a141c');flat(B,ell(.225,.29),ym-.008,'2a0a12');flat(B,ell(.16,.13,20,0,-.17),ym-.016,'e8606e');flat(B,[(-.13,.262),(.13,.262),(.11,.19),(-.11,.19)],ym-.016,'ffffff');fin(B,"m_yawn",(0,0,-.50),False)
    K["all"]=L;K["mouths"]=[K[k] for k in("m_flat","m_smile","m_sad","m_laugh","m_yawn")];K["n"]=n;return K
arrt=lambda v,t,D:np.array([float(v(x,D)) for x in t]) if callable(v) else np.full(len(t),float(v))
def kidanim(K,f0,fr,t,D,p=None,on=True):
    """p: loc,rot,sc; lid 0..1 (число или f(t,D)), lx,lz взгляд −1..1, m рот (или [(t,рот)…]), mo раскрытие, br брови вверх, ang сердитые"""
    vis(K["all"]+K["mouths"],f0,False)
    if not on:return
    p=p or {};vis(K["all"],f0,True);e=K["root"];lc=p.get("loc",(0,250,92));L=np.array([lc(x,D) for x in t],float) if callable(lc) else np.tile(np.array(lc,float),(len(t),1));L[:,2]+=p.get("sway",.6)*np.sin(t*1.1)
    key3(e,"location",fr,L);ro=p.get("rot",(0,0,0));Rr=np.array([ro(x,D) for x in t],float) if callable(ro) else np.tile(np.array(ro,float),(len(t),1));Rr[:,1]+=.012*np.sin(t*.9+1);key3(e,"rotation_euler",fr,Rr);[key(e,"scale",i,[f0],[p.get("sc",60.)]) for i in range(3)]
    lid=arrt(p.get("lid",.10),t,D)
    if p.get("blink",1):
        for b in np.arange(.55+(f0%17)*.05,D,2.1):lid=np.maximum(lid,np.clip(1-np.abs(t-b)/.10,0,1))
    lid=np.clip(lid,.03,1.);lx,lz=arrt(p.get("lx",0),t,D),arrt(p.get("lz",-.6),t,D);br,an=arrt(p.get("br",0),t,D),arrt(p.get("ang",0),t,D)
    for sx,k in((-1,"R"),(1,"L")):
        q=np.clip(lid+(p.get("wink",0) if k=="R" else 0),.03,1.);key(K["lid"+k],"scale",2,fr,.565*q);key(K["lash"+k],"location",2,fr,EY[1]+TOP-.56*q)
        key(K["pup"+k],"location",0,fr,sx*EY[0]+.085*lx);key(K["pup"+k],"location",2,fr,EY[1]+.10*lz-.03*q);key(K["pup"+k],"location",1,fr,np.where(q>.93,-.80,-.930))
        key(K["brow"+k],"location",2,fr,.56+.13*br-.05*an-.05*q);key(K["brow"+k],"rotation_euler",1,fr,sx*(-.42*an+.18*br))
    m=p.get("m","flat");m=[(0,m)] if isinstance(m,str) else m
    for i,(a,k) in enumerate(m):
        b=m[i+1][0] if i+1<len(m) else 99;o=K["m_"+k];fa,fb=f0+int(round(a*30)),f0+int(round(b*30));vis([o],fa,True)
        if fb<f0+len(t):vis([o],fb,False)
    mo=arrt(p.get("mo",1),t,D)
    for o in K["mouths"]:key(o,"scale",2,fr,mo);key(o,"scale",0,fr,.55+.45*mo)
def thumb(n,skin='f2bf96',skin2='dd9f78',nail='ffe0d0',ridges=True,col="Небо",cuff=None):
    """большой палец: кончик в начале координат, палец уходит вверх (+z), подушечка к −y, ноготь к +y; полуширина 1"""
    B=MB();N=40;rows=[];w=lambda z:(1-max(0,1-z/1.15)**2.3)**.5*(1+.07*math.exp(-((z-1.15)/.6)**2)-.10*math.exp(-((z-2.55)/.45)**2)+.06*math.exp(-((z-3.7)/.8)**2));Z=[.0]+[.02,.06,.13,.24,.40,.60,.85,1.1,1.4,1.7,2.0,2.25,2.45,2.6,2.75,3.0,3.4,3.9,4.5,5.2,6.2];v=[];f=[]
    dep=lambda z:.80*w(z)*(1+.06*math.exp(-((z-1.0)/.7)**2));se=lambda c,p=.86:math.copysign(abs(c)**p,c)
    for z in Z:
        for i in range(N):a=2*pi*i/N;v.append((w(max(z,.002))*se(math.cos(a)),dep(max(z,.002))*se(math.sin(a)),z))
    for j in range(len(Z)-1):
        for i in range(N):f.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    B.add(v,f,skin,sm=True)
    if ridges:
        def P(x,z):q=min(.999,abs(x)/max(w(max(z,.03)),.02));return Vector((x,-dep(max(z,.03))*(1-q**2.33)**(1/2.33)-.004,z))
        for k in range(1,8):
            r_=.125*k;pts=[(r_*.86*math.cos(a),1.02+(r_*1.12*math.sin(a) if math.sin(a)<0 else r_*.95*math.sin(a))) for a in np.linspace(-pi*.98,pi*.10 if k%2 else pi*.02,34)]
            pts=[(x,z) for x,z in pts if z>.05 and abs(x)<w(max(z,.03))*.93]
            for a,b in zip(pts,pts[1:]):B.cone(P(*a),P(*b),.022,.022,skin2,k=5)
        for z,d in((2.52,.0),(2.64,.03)):
            q=[(x,z+.05*math.cos(x*2)+d*x) for x in np.linspace(-.72,.72,14)]
            for a,b in zip(q,q[1:]):B.cone(P(*a),P(*b),.018,.018,skin2,k=5)
    else:
        for z in(2.40,2.55,2.70):
            q=[(x,z+.04*math.cos(x*2.4)) for x in np.linspace(-.66,.66,12)]
            for a,b in zip(q,q[1:]):B.cone((a[0],dep(a[1])*(1-abs(a[0]/w(a[1]))**2.33)**(1/2.33)+.003,a[1]),(b[0],dep(b[1])*(1-abs(b[0]/w(b[1]))**2.33)**(1/2.33)+.003,b[1]),.018,.018,skin2,k=5)
    def nl(z0,z1,wx,off,c,n1=18,n2=12):
        vv=[];ff=[]
        for j in range(n1+1):
            u=j/n1;z=z0+(z1-z0)*u;ww=wx*(1-max(0,1-u/.22)**2.4)**.45*(1-max(0,(u-.80)/.20)**2.2*.42)
            for i in range(n2+1):x=ww*(2*i/n2-1);q=min(.98,abs(x)/max(.05,w(max(.05,z))));vv.append((x,dep(max(.05,z))*(1-q**2.33)**(1/2.33)+off,z))
        for j in range(n1):
            for i in range(n2):a=j*(n2+1)+i;ff.append((a,a+n2+1,a+n2+2,a+1))
        B.add(vv,ff,c,sm=True)
    nl(.02,1.22,.70,.018,'fffaf4');nl(.10,1.20,.685,.030,nail)
    if cuff:B.cone((0,0,4.3),(0,0,6.3),1.34,1.55,cuff,k=32,sm=True);B.cone((0,0,4.2),(0,0,4.55),1.40,1.42,'ffffff',k=32,sm=True)
    o=obj(B,"Палец "+n,col);o.visible_shadow=False;return o
