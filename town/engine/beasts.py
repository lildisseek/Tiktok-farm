"""Существа серий «В этом городе»: конструктор монстров на общем скелете.
beast(имя, коллекция, D, S) → (арматура, [тело, лицо]); S — паспорт: цвета, профиль тела, кожа, глаза, пасть, руки, ноги, добавки."""
import bpy,math,random,numpy as np
from mathutils import Vector,Matrix,Euler
import models as M,faces as F
from models import MB,BONES,rest,armature,smooth,lerpw,armw
pi=math.pi;cos=math.cos;sin=math.sin
def prof(P):
    """P: [(z,r)…] → плавная функция радиуса"""
    from bisect import bisect_right
    Z=[p[0] for p in P];R_=[p[1] for p in P]
    def f(z):
        if z<=Z[0]:return R_[0]
        if z>=Z[-1]:return R_[-1]
        i=bisect_right(Z,z)-1;t=(z-Z[i])/(Z[i+1]-Z[i]);h=lambda k:((R_[min(k+1,len(R_)-1)]-R_[max(k-1,0)])/(Z[min(k+1,len(Z)-1)]-Z[max(k-1,0)]+1e-9))
        d=Z[i+1]-Z[i];a,b,m0,m1=R_[i],R_[i+1],h(i)*d,h(i+1)*d;return max(.004,(2*t**3-3*t**2+1)*a+(t**3-2*t**2+t)*m0+(-2*t**3+3*t**2)*b+(t**3-t**2)*m1)
    return f
def tube(B,x,y,z0,z1,rx,ry,cf,wf,n=20,step=.12,oy=None,sm=True,m=0,sq=1.):
    """гладкая труба вдоль z; rx, ry — функции радиуса; cf(z,угол) — цвет; sq<1 — ближе к квадрату"""
    k=max(3,int(abs(z1-z0)/step));Z=[z0+(z1-z0)*i/k for i in range(k+1)];v=[];f=[];c=[];S_=lambda q:math.copysign(abs(q)**sq,q)
    for z in Z:
        a_,b_,o_=rx(z),ry(z),(oy(z) if oy else 0)
        for i in range(n):a=2*pi*i/n;v.append((x+a_*S_(cos(a)),y+o_+b_*S_(sin(a)),z))
    up=z1>z0
    for j in range(k):
        for i in range(n):q=(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i);f.append(q if up else q[::-1]);c.append(cf((Z[j]+Z[j+1])/2,2*pi*(i+.5)/n) if callable(cf) else cf)
    f+=[tuple(range(n))[::-1] if up else tuple(range(n)),tuple(range(k*n,k*n+n)) if up else tuple(range(k*n,k*n+n))[::-1]];c+=[c[0],c[-1]];B.add(v,f,c,wf,m,sm)
def fur(B,parts,cols,D,z,seed=12,dens=1.,ln=1.):
    """parts: [(x,y,z0,z1,радиус,вес,штук)]; cols=(dk,md,lt,hi)"""
    r=random.Random(seed);dk,md,lt,hi=cols
    def lagged(w,k):return {**{b:v*(1-k) for b,v in w.items()},**{b+".lag":v*k for b,v in w.items()}}
    for X,Y,a,b,rad,wf,N in parts:
        big=(rad(0) if callable(rad) else rad)>.8;N=int(N*dens)
        for i in range(N):
            q=a+(b-a)*((i+.5)/N);t=r.uniform(0,2*pi);rr=rad(q) if callable(rad) else rad;ry_=rr*(.80 if big else 1);p=Vector((X+cos(t)*rr,Y+sin(t)*ry_,q));nr=Vector((cos(t),sin(t)*1.1,0)).normalized();L=(r.uniform(.42,.72) if big else r.uniform(.26,.44))*ln
            tip=p+nr*L*.42+Vector((r.uniform(-.06,.06),r.uniform(-.06,.06),-L));sd=nr.cross(Vector((0,0,1))).normalized()*(.13 if big else .085);w=wf(p) if callable(wf) else {wf:1}
            v=[p+sd-nr*.06+Vector((0,0,.05)),p-sd-nr*.06+Vector((0,0,.05)),p+nr*.07-Vector((0,0,L*.35)),tip];cc=r.choice([md,md,lt,lt,hi] if q>z+.3 else [dk,md,md,lt]);o=len(B.v);B.v+=[tuple(x) for x in v];B.f+=[(o,o+2,o+1),(o,o+3,o+2),(o+1,o+2,o+3)];B.c+=[cc]*3;B.m+=[0]*3;B.s+=[False]*3;B.w+=[w,w,lagged(w,.3),lagged(w,.75)]
def beast(name,col,D,S):
    g=S.get;ex=[(b+".lag",b) for b in BONES]+[("jaw","head")];arm=armature(name+" риг",D,col,ex);R=rest(D);B=MB();r=random.Random(g("seed",12));z=D["hipz"];zt=z+D["neck"];wz=z+D["waist"];cz=zt+g("face_up",1.02)
    C=S["col"];dk,md,lt,hi=C["dk"],C["md"],C["lt"],C.get("hi",C["lt"]);bel=C.get("belly");hc=C.get("head",dk);hand=C.get("hand",md);claw=C.get("claw",'fff1cf');one=g("onebody",False)
    cw=lambda p:(lambda t,h:{"hips":(1-t),"chest":t*(1-h),"head":t*h})(smooth(wz-.55,wz+.55,p[2]),smooth(zt-.35,zt+.75,p[2]) if one else 0.)
    skin=g("skin","smooth");top=cz+1.0 if one else zt+.15;P=S["torso"];Zp=[(z-.55+(top-z+.55)*u,k) for u,k in P];rx=prof(Zp);asp=g("asp",.80);ry=lambda q:rx(q)*asp
    def cb(q,a):
        if bel and sin(a)<-.42 and q<zt+(.0 if not one else -.3) and q>z-.2:return bel
        return md if skin!="fur" else dk
    tube(B,0,0,z-.55,top,rx,ry,cb,cw,n=g("n",22),sq=g("sq",.86));parts=[(0,0,zt+.2,z-.45,rx,cw,int(720*g("fur_body",1)))]
    # руки
    ar=g("arm",(.40,.30));hs=g("hand_size",.42);nf=g("fingers",4)
    for n,x in(("R",-1),("L",1)):
        s=R["ua"+n];e=R["fa"+n][2];h=e-D["fa"];X=x*(D["shx"]+g("arm_out",.12));wa=armw(n,e,h,.55);a0,a1=ar;ra=prof([(h-.1,a1*.95),(h+.3,a1),((e+h)/2,a1*1.12),(e,a1*1.04),((s[2]+e)/2,a0*.98),(s[2]+.1,a0),(s[2]+.40,a0*.55)]);tube(B,X,0,s[2]+.42,h-.05,ra,ra,lambda q,a,h=h:(hand if q<h+g("glove",.55) else (md if skin!="fur" else dk)),wa,n=12,sq=.92);parts.append((X,0,s[2]+.3,h+.25,ra,wa,190))
        B.ball((X,-.03,h-.10),(hs*.92,hs*.78,hs*.82),hand,"hd"+n,2)
        for i in range(nf):
            u=(i-(nf-1)/2);fx=X+u*hs*.46;B.cone((fx,-.10,h-.10-hs*.45),(fx+u*.05,-.20,h-.10-hs*1.25),hs*.25,hs*.20,hand,"hd"+n,k=8,sm=True)
            if claw:B.cone((fx+u*.05,-.20,h-.10-hs*1.15),(fx+u*.08,-.34,h-.10-hs*(1.15+g("claw_len",.95))),hs*.19,.005,claw,"hd"+n,k=7)
            else:B.ball((fx+u*.05,-.20,h-.10-hs*1.25),(hs*.21,)*3,hand,"hd"+n,2)
        B.cone((X-x*hs*.55,-.22,h+.02),(X-x*hs*.75,-.55,h-.25),hs*.24,hs*.17,hand,"hd"+n,k=8,sm=True)
        # ноги
        k=R["sh"+n][2];lx=x*D["hipw"];lr=g("leg",(.52,.40));wl=lerpw("th"+n,"sh"+n,k+.6,k-.6);rl=prof([(.18,lr[1]*1.05),(k-.3,lr[1]),(k+.1,lr[1]*1.08),(z-.2,lr[0]),(z+.35,lr[0]*.7)]);tube(B,lx,0,z+.35,.18,rl,rl,lambda q,a:(C.get("boot",md) if q<g("boot",.0)+.3 and "boot" in C else (md if skin!="fur" else dk)),wl,n=14,sq=.92);parts.append((lx,0,z+.1,.55,rl,wl,200))
        fs=g("foot",(.95,1.4,.44));fc=C.get("foot",hand);B.ball((lx,-.22,fs[2]*.55),(fs[0]*.55,fs[1]*.52,fs[2]*.62),fc,"ft"+n,3);B.box((lx,-.18,fs[2]*.22),(fs[0]*.96,fs[1]*.92,fs[2]*.44),fc,"ft"+n,b=.12)
        if claw:
            for i in range(3):B.cone((lx+(i-1)*fs[0]*.31,-.22-fs[1]*.42,fs[2]*.42),(lx+(i-1)*fs[0]*.34,-.22-fs[1]*.80,.04),fs[2]*.30,.01,claw,"ft"+n,k=7)
        else:
            for i in range(3):B.ball((lx+(i-1)*fs[0]*.31,-.22-fs[1]*.46,fs[2]*.40),(fs[0]*.18,fs[0]*.18,fs[2]*.36),fc,"ft"+n,2)
    H="head"
    if not one:
        hx,hy,hzz=g("head",(1.02,.86,.78));hf=g("head_sq",.80);hr=prof([(cz-.62*hzz/.78,hx*.80),(cz-.2,hx),(cz+.35,hx*.97),(cz+.62*hzz/.78,hx*.72),(cz+hzz,hx*.10)]);tube(B,0,-.08,cz-.66*hzz/.78,cz+hzz,hr,lambda q:hr(q)*hy/hx,lambda q,a:hc,H,n=22,step=.10,sq=hf);tube(B,0,.25,zt-.3,cz-.1,lambda q:.62*hx,lambda q:.52*hx,lambda q,a:hc,lambda p:(lambda t:{'head':t,'chest':1-t})(smooth(zt-.1,zt+.6,p[2])),n=14)
    # кожа
    if skin=="fur":
        fur(B,parts,(dk,md,lt,hi),D,z,g("seed",12),g("dens",1.),g("fur_len",1.))
        for x in(-1,1):
            for i in range(60):
                t=r.uniform(0,2*pi);q_=r.uniform(.05,.42);p=Vector((x*(D["shx"]+.12)+cos(t)*q_,sin(t)*q_,zt-.02+.10*(1-q_)));o_=Vector((cos(t)+x*.6,sin(t),.25)).normalized();L=r.uniform(.35,.6);sd=o_.cross(Vector((0,0,1))).normalized()*.10;b_="ua"+("R" if x<0 else "L");tip=p+o_*L*.8-Vector((0,0,L*.7));o=len(B.v);B.v+=[tuple(p+sd),tuple(p-sd),tuple(p+o_*.1+Vector((0,0,.08))),tuple(tip)];cc=r.choice([md,lt,hi]);B.f+=[(o,o+2,o+1),(o,o+3,o+2),(o+1,o+2,o+3)];B.c+=[cc]*3;B.m+=[0]*3;B.s+=[False]*3;B.w+=[{b_:.7,"chest":.3}]*3+[{b_:.2,"chest":.2,b_+".lag":.6}]
        if not one:
            for i in range(170):
                t=r.uniform(-.25,pi+.25);u=r.uniform(-.5,.72);p=Vector((cos(t)*hx*.90,-.08+sin(t)*hy*.92,cz+u*hzz));n_=Vector((cos(t),sin(t),.45)).normalized();L=r.uniform(.28,.5)*g("fur_len",1.);s_=n_.cross(Vector((0,0,1))).normalized()*.10;tip=p+n_*L*.6-Vector((0,0,L*.55));B.v+=[tuple(p+s_),tuple(p-s_),tuple(p+n_*.09-Vector((0,0,.12))),tuple(tip)];o=len(B.v)-4;cc=r.choice([md,lt,hi]);B.f+=[(o,o+2,o+1),(o,o+3,o+2),(o+1,o+2,o+3)];B.c+=[cc]*3;B.m+=[0]*3;B.s+=[False]*3;B.w+=[{H:1}]*3+[{H:.3,"head.lag":.7}]
    elif skin in("bumps","spots"):
        for i in range(g("nb",120)):
            q=r.uniform(z-.35,top-.35);a=r.uniform(0,2*pi);p=(rx(q)*math.copysign(abs(cos(a))**.86,cos(a)),ry(q)*math.copysign(abs(sin(a))**.86,sin(a)),q)
            if q>zt+.1 and sin(a)<-.25 and one:continue
            if skin=="spots" and bel and sin(a)<-.30:continue
            k=r.uniform(.05,.12) if skin=="bumps" else r.uniform(.10,.30);n_=Vector((cos(a),sin(a),0));f_=.55 if skin=="bumps" else .10;e=math.atan2(sin(a),cos(a));B.ball(p,(k*f_ if skin!="bumps" else k*.8,k,k*(1. if skin=="bumps" else r.uniform(.7,1.2))),r.choice([lt,hi,lt]) if skin=="bumps" else r.choice([dk,dk,hi]),cw,1 if skin=="bumps" else 2,r=(0,0,e))
        for n,x in(("R",-1),("L",1)):
            for i in range(g("nb",120)//10):
                q=r.uniform(.8,z-.3);a=r.uniform(0,2*pi);k=r.uniform(.05,.10);w=lerpw("th"+n,"sh"+n,R["sh"+n][2]+.6,R["sh"+n][2]-.6);B.ball((x*D["hipw"]+rl(q)*cos(a),rl(q)*sin(a),q),(k,)*3,lt if skin=="bumps" else dk,w,1)
    # пасть
    if g("mouth","teeth"):
        J="jaw";mw=g("mw",1.);my=g("my",0.);tc=C.get("teeth",'fffbe8');jy=my-.0;mz=g("mz",0.);nt=g("nt",9);Q=cz+mz
        B.box((0,my-.78,Q-.42),(1.30*mw,.30,.36),'14060f',H,b=.08);v_=[(-.66*mw,my-.90,Q-.46),(.66*mw,my-.90,Q-.46),(.66*mw,my-.10,Q-.46),(-.66*mw,my-.10,Q-.46),(-.66*mw,my-.92,Q-.62),(.66*mw,my-.92,Q-.62),(.66*mw,my-.10,Q-.62),(-.66*mw,my-.10,Q-.62)]
        B.add(v_,[(0,4,7,3),(1,2,6,5),(2,3,7,6),(3,2,1,0)],'6a1024');B.w[-8:]=[{H:1}]*4+[{J:1}]*4
        jc=C.get("jaw",hc if not one else md);B.ball((0,my-.50,Q-.76),(.78*mw,.56,.20),jc,J,3);B.box((0,my-.52,Q-.74),(1.38*mw,.92,.22),jc,J,b=.10);B.box((0,my-.62,Q-.60),(1.1*mw,.75,.12),'c23a56',J,b=.05);B.box((0,my-.86,Q-.53),(.55*mw,.42,.12),'ff6f86',J,b=.05)
        for i in range(nt):
            x=(-.6+i*1.2/(nt-1))*mw;l=(.30+.12*(i%2))*g("tl",1.);w_=.085*g("tw",1.)
            if g("mouth","teeth")=="square":B.box((x,my-.97+.25*x*x,Q-.30-l*.36),(1.1*mw/nt*.92,.10,l*.8),tc,H,b=.03);B.box((x+.06,my-.94+.25*x*x,Q-.62+l*.26),(1.1*mw/nt*.9,.10,l*.55),tc,J,b=.03)
            else:B.cone((x,my-.96+.25*x*x,Q-.28),(x,my-1.0+.25*x*x,Q-.28-l),w_,.004,tc,H,k=6);B.cone((x+.07,my-.95+.25*x*x,Q-.62),(x+.07,my-1.0+.25*x*x,Q-.62+l*.8),w_*.95,.004,tc,J,k=6)
        if g("lip"):B.box((0,my-.90,Q-.24),(1.42*mw,.16,.13),g("lip"),H,b=.05)
    if g("extra"):g("extra")(B,dict(D=D,R=R,z=z,zt=zt,cz=cz,wz=wz,rx=rx,ry=ry,cw=cw,r=r,top=top,S=S,C=C))
    return arm,[B.obj(name,col,arm),beast_face(name,col,arm,cz,S)]
def beast_face(name,col,arm,cz,S):
    g_=S.get;E=g_("eyes",[(.42,.26,.33)]);W=g_("face_w","head");ew=g_("eyec",'fffdf6');ir=g_("iris");pc=g_("pupc",'140a10');rim=g_("rim",S["col"]["dk"]);br=g_("brow",'120a1c');y0=g_("ey",-.84);pk=g_("pupil","round");em=g_("eye_glow",0);ce=g_("eye1")
    def build(**k):
        g=lambda n:k.get(n,0);B=MB();L=[(x*ex_,ez,s,n) for x,n in((-1,"R"),(1,"L")) for ex_,ez,s in E]+([(0,ce[0],ce[1],"C")] if ce else [])
        for e,ez,s,n in L:
            shut=min(1,g("blink")+(g("wink"+n) if n!="C" else 0));zf=(1-.94*shut)*(1-.46*g("squint"));wd=1+.16*g("wide");y=y0+(.30*max(0,abs(e)-.42)**1.2)+(.14 if s<.2 else 0);d=.16*s/.33 if s>.2 else .10
            B.ball((e,y+.04,cz+ez),(s*1.14*wd,d,s*1.10*wd),rim,W,3);B.ball((e,y-.03,cz+ez),(s*wd,d,s*.96*zf*wd),ew,W,3,m=em)
            px,pz,k_=e*.96+g("lookx")*s*.42,cz+ez+g("lookz")*s*.34*zf,1+.75*g("pup")-.18*g("wide");dy=d*.92
            if ir:B.ball((px,y-.03-dy,pz),(s*.56,.05*s/.33,s*.56*zf),ir,W,3,m=em);dy+=.045*s/.33
            if pk=="slit":B.ball((px,y-.03-dy,pz),(s*(.13+.30*g("pup")),.04*s/.33,s*.50*zf),pc,W,2)
            else:B.ball((px,y-.03-dy,pz),(s*.34*k_,.04*s/.33,s*.34*k_*zf),pc,W,3)
            B.ball((px-s*.14,y-.05-dy-.02*s/.33,pz+s*.17*zf),(s*.11,.03*s/.33,s*.11*zf),'ffffff',W,2)
            if br and s>.2:
                x=-1 if e<0 else 1
                if n=="C":B.box((0,y-.10,cz+ez+s*1.18+.15*g("up")+.05*g("wide")-.12*g("angry")),(s*2.0,.20,.17),br,W,(0,.10*g("sad"),0),b=.05)
                else:B.box((e-x*.02*g("angry"),y-.10,cz+ez+s*1.12+.15*g("up")+.16*g("br"+n)+.05*g("wide")-.09*g("angry")),(s*1.9,.19,.16),br,W,(0,-x*(.16+.36*g("angry")-.70*g("sad")-.16*g("up")),0),b=.05)
        return B
    return F.finish(M,name,col,arm,build,F.KEYS)
def ball_man(name,col,D,R0,cb,S):
    """круглое существо (Луна, солнце, мяч): шар с человеческой мимикой, тонкие руки и ноги в перчатках и ботинках. R0 радиус, cb центр по z"""
    g=S.get;arm=armature(name+" риг",D,col,[("head.lag","head")]);R=rest(D);B=MB();C=S["col"];W={"chest":.55,"head":.45};r=random.Random(g("seed",3));em=g("glow",0)
    B.ball((0,0,cb),(R0,R0,R0),C["md"],W,4,m=em)
    for i in range(g("spots",16)):
        a=r.uniform(-pi,pi);e=r.uniform(-1.1,1.2);d=Vector((sin(a)*cos(e),-cos(a)*cos(e),sin(e)))
        if d.y<-.55 and abs(d.x)<.62 and -.62<d.z<.55:continue
        k=r.uniform(.12,.34)*R0/2;q=d.to_track_quat('Z','Y').to_euler();p=d*R0*.995;B.ball((p.x,p.y,cb+p.z),(k,k,k*.10),C["dk"],W,2,r=tuple(q),m=em)
    for n,x in(("R",-1),("L",1)):
        s=R["ua"+n];e=R["fa"+n][2];h=e-D["fa"];X=x*D["shx"];wa=armw(n,e,h,.5);ra=lambda q:.15;tube(B,X,0,s[2]+.30,h+.1,ra,ra,C.get("limb",'2a2a3a'),wa,n=9);gl=C.get("glove",'ffffff');B.cone((X,0,h+.28),(X,0,h+.02),.24,.30,gl,"hd"+n,k=12);B.ball((X,-.04,h-.12),(.34,.28,.32),gl,"hd"+n,2)
        for i in range(3):B.ball((X+(i-1)*.20,-.12,h-.42),(.12,.13,.21),gl,"hd"+n,2)
        B.ball((X-x*.30,-.20,h-.10),(.12,.20,.13),gl,"hd"+n,2);k=R["sh"+n][2];lx=x*D["hipw"];rl=lambda q:.17;tube(B,lx,0,D["hipz"]+.5,.30,rl,rl,C.get("limb",'2a2a3a'),lerpw("th"+n,"sh"+n,k+.5,k-.5),n=9);sh=C.get("shoe",'c8382e');B.ball((lx,-.26,.26),(.46,.78,.30),sh,"ft"+n,3);B.box((lx,-.24,.07),(.90,1.52,.14),C.get("sole",'fff4e0'),"ft"+n,b=.05)
    if g("extra"):g("extra")(B,dict(D=D,R=R,cb=cb,R0=R0,W=W,C=C,r=r))
    K=g("face_k",2.6);fc=Vector((0,0,cb+g("face_z",.0)));bd=F.human_build(M,Vector((0,0,0)),0.,g("brow",'5a4a2a'),g("face",{}))
    def build(**k):
        b=bd(**k);v=[]
        for x,y,z in b.v:
            X_,Z_=x*K,(z-.0)*K+g("face_z",.0);v.append((X_,-math.sqrt(max(.15,R0*R0-X_*X_-Z_*Z_))+y*K*.9-.01,cb+Z_))
        b.v=v;b.w=[W]*len(v);return b
    return arm,[B.obj(name,col,arm),F.finish(M,name,col,arm,build,F.HK)]
# ================================================================ размеры и паспорта
from dims import *
def ex_pickle(B,q):
    """веточка укропа на макушке, росток-хвостик, пупырышки"""
    r=q["r"];t=q["top"]
    B.cone((0,.05,t-.12),(.05,.10,t+.55),.10,.06,'4c8a34',{"head":.6,"head.lag":.4},k=7)
    for i in range(26):
        a=r.uniform(0,2*pi);u=r.uniform(.1,.62);p=Vector((.05*u,.05+.08*u,t-.05+u));e=p+Vector((cos(a)*r.uniform(.25,.55),sin(a)*r.uniform(.2,.45),r.uniform(.10,.45)));B.cone(tuple(p),tuple(e),.035,.012,'3f8f34',{"head":.35,"head.lag":.65},k=4)
        for j in range(4):b=r.uniform(0,2*pi);f=e+Vector((cos(b)*.14,sin(b)*.12,r.uniform(.0,.18)));B.cone(tuple(p+(e-p)*(.55+.12*j)),tuple(f),.022,.004,r.choice(['63b848','7ed05c','4fa03c']),{"head":.2,"head.lag":.8},k=3)
PICKLE=dict(col=dict(dk='2f6a22',md='4f9c33',lt='74c24a',hi='9be065',belly='8fd05c',hand='3f8429',claw='fff3c4',head='4f9c33',jaw='458c2d'),torso=[(0,.55),(.10,.98),(.30,1.16),(.52,1.08),(.72,1.12),(.88,.98),(.96,.66),(1.,.16)],onebody=True,asp=.86,sq=.94,skin="bumps",nb=150,eyes=[(.44,.36,.38)],ey=-.90,brow='24521a',rim='2c5f20',arm=(.36,.30),hand_size=.40,leg=(.50,.40),foot=(1.02,1.5,.46),my=-.12,mw=1.06,extra=ex_pickle,mouth="teeth",nt=10,tl=1.05)
MOON=dict(col=dict(md='ffe9a6',dk='e6c873',limb='3a3560',glove='ffffff',shoe='5a4bd0',sole='ffffff'),glow=1,face_k=2.55,face_z=.25,spots=22,brow='b8954a',face=dict(lip='7a3a20',blush='ffb48a'))
# ---------------------------------------------------------------- серия 08: монстры и пришельцы
def spiral(B,c,sx,R0,R1,turns,w0,w1,cols,W,n=26,out=.9,ph=-1.9):
    """бараний рог: спираль в плоскости YZ, уходящая вбок"""
    P=[]
    for i in range(n+1):
        t=i/n;a=ph-2*pi*turns*t;r=R0+(R1-R0)*t;P.append((c[0]+sx*out*t**1.1,c[1]+r*cos(a)-R0*cos(ph),c[2]+r*sin(a)-R0*sin(ph)))
    for i in range(n):w=w0+(w1-w0)*(i/n);v=w0+(w1-w0)*((i+1)/n);B.cone(P[i],P[i+1],w*(1.08 if i%2 else 1),v,cols[i%2],W,k=9,sm=False);B.ball(P[i+1],(v,v,v),cols[i%2],W,1)
def ex_ram(B,q):
    cz=q["cz"];H="head"
    for sx in(-1,1):spiral(B,(sx*.72,.12,cz+.62),sx,.78,.26,1.18,.33,.07,('f6e6c0','dcc490'),H)
    zt=q["zt"];r=q["r"]
    for i in range(22):a=2*pi*i/22;B.cone((1.18*cos(a),.05+.92*sin(a),zt+.18),(1.62*cos(a)+r.uniform(-.1,.1),.05+1.30*sin(a),zt-.35-r.uniform(0,.35)),.20,.01,r.choice([q["C"]["lt"],q["C"]["hi"],q["C"]["md"]]),{"chest":.55,"head":.25,"chest.lag":.2},k=5)
def ex_bull(B,q):
    """прямые рога, хвост, полоски на пузе, пятна"""
    cz=q["cz"];r=q["r"];z=q["z"]
    for sx in(-1,1):
        P=[(sx*.74,.0,cz+.55),(sx*1.25,.0,cz+.78),(sx*1.62,-.02,cz+1.25),(sx*1.66,-.05,cz+1.90)];w=(.30,.25,.17,.03)
        for i in range(3):B.cone(P[i],P[i+1],w[i],w[i+1],('fff6dc','efdcb0')[i%2],"head",k=10,sm=True);B.ball(P[i+1],(w[i+1],)*3,('fff6dc','efdcb0')[i%2],"head",1)
    for i in range(5):zz=z+.15+i*.42;yy=-q["ry"](zz)*.985;B.box((0,yy-.02,zz),(1.35-.12*abs(i-2),.14,.10),'e8b878',q["cw"],b=.04)
    T=[(0,1.0,z-.1),(0,1.6,z-.45),(0,2.15,z-.35),(0,2.5,z+.15)]
    for i in range(3):B.cone(T[i],T[i+1],.30-.07*i,.23-.07*i,q["C"]["md"],{"hips":.7-.2*i,"hips.lag":.3+.2*i},k=9,sm=True)
    for i in range(7):a=i*.9;B.cone((0,2.5,z+.1),(.35*cos(a),2.75+.2*sin(a),z+.6),.12,.01,q["C"]["dk"],{"hips.lag":1},k=5)
def ex_zel(B,q):
    """антенны с огоньками, гребень, воротник и знак на груди"""
    cz=q["cz"];zt=q["zt"];z=q["z"];H="head"
    for sx in(-1,1):
        P=[(sx*.45,.0,cz+.95),(sx*.62,.05,cz+1.40),(sx*.95,.05,cz+1.80),(sx*1.30,.0,cz+1.98)]
        for i in range(3):B.cone(P[i],P[i+1],.10-.02*i,.08-.02*i,q["C"]["md"],{"head":.7-.25*i,"head.lag":.3+.25*i},k=7,sm=True)
        B.ball(P[3],(.24,.24,.24),'c8fff0',{"head.lag":1},3,m=1)
    for i in range(5):B.cone((0,.25+.25*i,cz+1.00-.10*i*i*.6),(0,.45+.32*i,cz+1.55-.16*i*i*.5),.18,.01,q["C"]["lt"],H,k=6)
    for i in range(20):a=2*pi*i/20;B.box((.98*cos(a),.05+.80*sin(a),zt-.04),(.34,.18,.30),'d6e4ea',"chest",(0,0,a+pi/2),b=.05)
    for i in range(10):a=2*pi*i/10;B.ball((1.06*cos(a),.05+.88*sin(a),zt-.04),(.09,.09,.09),'4ff5d0',"chest",1,m=1)
    y=-q["ry"](z+1.35)-.04;B.ball((0,y,z+1.35),(.40,.10,.40),'0b2f3a',"chest",3);B.ball((0,y-.06,z+1.35),(.26,.08,.26),'5effd8',"chest",3,m=1)
    for i in range(6):zz=z-.15+i*.22;B.box((0,-q["ry"](zz)-.01,zz),(.95-.05*i,.10,.07),q["C"]["dk"],q["cw"],b=.03)
KOS=dict(col=dict(dk='5a2414',md='8a3a1c',lt='b85a28',hi='e08a44',hand='3c1a10',claw='fff1cf',head='5f2716',jaw='4a1c10'),torso=[(0,.78),(.2,1.08),(.5,1.22),(.75,1.38),(.92,.98),(1.,.42)],skin="fur",asp=.78,head=(1.12,.96,.84),head_sq=.85,eyes=[(.40,.28,.31),(.80,.58,.15)],eyec='fff2b0',iris='ff7a1a',pupil="slit",brow='2a0e08',rim='2a0e08',arm=(.50,.42),hand_size=.52,leg=(.62,.50),foot=(1.25,1.7,.55),claw_len=1.2,mouth="teeth",nt=11,tl=1.25,mw=1.15,extra=ex_ram,seed=21)
RYZ=dict(col=dict(dk='b8501a',md='ea8428',lt='ffa94a',hi='ffd08a',belly='ffe2b0',hand='c8641e',claw='fff8e0',head='ea8428',jaw='d8741f'),torso=[(0,.86),(.18,1.36),(.42,1.56),(.66,1.46),(.86,1.18),(.95,.86),(1.,.2)],onebody=True,asp=.84,sq=.95,skin="spots",nb=60,eyes=[],eye1=(.42,.56),eyec='fffdf0',iris='4fae3a',brow='5a2410',rim='9a4416',arm=(.52,.44),hand_size=.54,leg=(.70,.58),foot=(1.35,1.6,.52),ey=-1.12,my=-.30,mw=1.30,mouth="square",nt=8,tl=1.1,extra=ex_bull,seed=5)
ZEL=dict(col=dict(dk='0d6a60',md='1fae93',lt='62e8c4',hi='b0ffe4',belly='a8f5dc',hand='17917b',head='1fae93',jaw='17917b',teeth='e8fff6'),torso=[(0,.52),(.18,.84),(.45,.76),(.72,.94),(.90,.66),(1.,.26)],asp=.80,sq=.96,skin="spots",nb=70,head=(1.30,1.06,1.10),head_sq=.96,face_up=1.22,eyes=[(.56,.30,.47)],eyec='06161c',pupc='7dffe0',rim='0a4a44',brow='0a3f3a',ey=-.92,arm=(.32,.26),hand_size=.40,claw=None,leg=(.44,.34),foot=(.95,1.6,.42),fingers=3,mouth="square",mw=.95,my=-.10,mz=-.10,nt=7,tl=.8,tw=1,extra=ex_zel,seed=8)
ZEL["col"]["claw"]=None

# ---------------------------------------------------------------- серия 10: великан с бобового стебля
def leaf(B,p,d,L,w,c,W,up=(0,0,1),fold=.25):
    """лист: от точки p вдоль d, длина L, полуширина w"""
    p,d=Vector(p),Vector(d).normalized();s=d.cross(Vector(up)).normalized();n=s.cross(d).normalized();N=6;v=[];f=[]
    for i in range(N+1):
        u=i/N;k=w*math.sin(math.pi*min(1,u*1.02))**.7*(1-.25*u);q=p+d*L*u+n*L*.22*math.sin(math.pi*u)-n*L*.18*u*u;v+=[tuple(q-s*k+n*k*fold),tuple(q),tuple(q+s*k+n*k*fold)]
    for i in range(N):
        a=i*3
        for j in(0,1):f+=[(a+j,a+j+1,a+j+4,a+j+3),(a+j+3,a+j+4,a+j+1,a+j)]
    B.add(v,f,[c if (k//2)%2 else c for k in range(len(f))],W)
def ex_bob(B,q):
    """росток с листьями на макушке, листовой воротник, уши, светлое пузо, заплатка"""
    cz,zt,z,r=q["cz"],q["zt"],q["z"],q["r"];H="head";S2={"head":.55,"head.lag":.45}
    B.cone((0,.05,cz+.62),(.08,.02,cz+1.55),.13,.08,'4f9a34',S2,k=8,sm=True)
    for a,L,w,c in((.35,1.35,.40,'7ccf4e'),(2.75,1.25,.38,'62b83e'),(1.45,.85,.26,'8fdc5e')):leaf(B,(.08,.02,cz+1.50),(cos(a),-.35,.62),L,w,c,S2)
    for i in range(3):a=.8+i*2.1;P=[(.08+.10*cos(a+k*.8)*k*.35,.02+.10*sin(a+k*.8)*k*.35,cz+1.5+.16*k) for k in range(5)];[B.cone(P[k],P[k+1],.030,.026,'8fdc5e',S2,k=5) for k in range(4)]
    for sx in(-1,1):B.ball((sx*1.12,.06,cz+.18),(.24,.17,.34),q["C"]["md"],H,3);B.ball((sx*1.17,-.06,cz+.16),(.13,.10,.20),'f0b8c8',H,2)
    B.ball((0,-.60,z+.95),(.98,.72,1.15),'dfcba6',q["cw"],4);B.box((.42,-1.30,z+.55),(.52,.10,.50),'e8a04a',q["cw"],(0,.2,.12),b=.03);[B.box((.42+x*.26,-1.36,z+.55+y*.25),(.10,.05,.03) if y else (.03,.05,.10),'5a3a1a',q["cw"],(0,.2,.12)) for x,y in((0,1),(0,-1),(1,0),(-1,0))]
    for i in range(13):a=2*pi*i/13;leaf(B,(1.12*cos(a),.06+.88*sin(a),zt+.12),(cos(a),sin(a),-.75),r.uniform(.85,1.15),.30,r.choice(['5fb040','78c850','4f9a34']),{"chest":.6,"head":.2,"chest.lag":.2})
    B.ball((0,-1.06,cz-.05),(.30,.24,.22),'c86a86',H,3)
BOB=dict(col=dict(dk='4b3288',md='7450bc',lt='9c79e2',hi='c7aaff',hand='d9c197',claw='fff6e0',head='8a64d0',jaw='6d49b4'),torso=[(0,1.05),(.2,1.40),(.45,1.50),(.7,1.34),(.9,.98),(1.,.42)],skin="fur",asp=.84,head=(1.12,.98,.92),head_sq=.92,eyes=[(.44,.34,.36)],eyec='fffdf0',iris='3f9a4a',brow='2c1c58',rim='3c2870',arm=(.50,.44),hand_size=.56,claw_len=.35,leg=(.66,.56),foot=(1.35,1.75,.56),mouth="square",nt=5,tl=.75,tw=1,mw=.95,my=-.10,extra=ex_bob,seed=31,fur_len=.9)

# ---------------------------------------------------------------- серия 13: беглец с городом на спине и волк
def ex_nash(B,q):
    """длинные уши, рюкзак-город на спине, лямки, хвост с домиком"""
    import giants as GT
    cz,zt,z,r=q["cz"],q["zt"],q["z"],q["r"];C=q["C"];H="head"
    for sx in(-1,1):
        P=[(sx*.42,.10,cz+.60),(sx*.60,.16,cz+1.35),(sx*.92,.30,cz+2.00),(sx*1.42,.46,cz+2.22),(sx*1.86,.56,cz+1.92)];w=(.24,.33,.34,.28,.06);W=[{"head":1-.24*i,"head.lag":.24*i} if i else {"head":1} for i in range(5)]
        for i in range(4):B.cone(P[i],P[i+1],w[i],w[i+1],C["md"],W[i+1],k=12,sm=True);B.ball(P[i+1],(w[i+1],)*3,C["md"],W[i+1],2);B.cone((P[i][0],P[i][1]-w[i]*.55,P[i][2]),(P[i+1][0],P[i+1][1]-w[i+1]*.55,P[i+1][2]),w[i]*.62,w[i+1]*.62,'ffd9d2',W[i+1],k=10,sm=True)
    for sx in(-1,1):B.box((sx*.15,-1.10,cz-.62),(.27,.12,.50),'fffdf0',H,b=.04)                 # два резца
    B.ball((0,-.98,cz+.02),(.17,.12,.12),'8a2a4a',H,2)
    GT.merge(B,GT.townhill(0,"chest",2.55,5,True),lambda p:(p[0],2.95+p[1]*.995,zt+.05+p[2]-.06*p[1]))
    for sx in(-1,1):
        P=[(sx*.74,1.05,zt+.15),(sx*.80,.30,zt+.36),(sx*.80,-.55,zt+.18),(sx*.86,-1.10,zt-.55),(sx*1.02,-.95,zt-1.35),(sx*1.10,.2,zt-1.75),(sx*.9,1.1,zt-1.35)]
        for a,b in zip(P,P[1:]):B.cone(a,b,.13,.13,'7a4a2a',"chest",k=7,sm=True)
        B.box((sx*.93,-1.12,zt-.90),(.34,.10,.30),'ffcf45',"chest",b=.03);B.cone((sx*1.3,1.0,z+.3),(sx*1.5,2.4,zt-.62),.10,.10,'8a5a34',"chest",k=6)
    T=[(0,.95,z-.05),(0,1.9,z-.55),(0,3.1,z-.75),(0,4.5,z-.55),(0,5.9,z+.05),(0,7.0,z+.75)]
    for i in range(5):k=i/5;w={"hips":max(0,.85-k),"hips.lag":min(1,.15+k)};B.cone(T[i],T[i+1],.42-.045*i,.375-.045*i,C["md"],w,k=11,sm=True);B.ball(T[i+1],(.375-.045*i,)*3,C["md"],w,2)
    for i in range(70):
        u=r.uniform(.05,4.9);j=int(u);f=u-j;p=Vector(T[j]).lerp(Vector(T[j+1]),f);a=r.uniform(0,2*pi);R_=.42-.045*u;n=Vector((cos(a),0,sin(a)));e=p+n*(R_+.22)+Vector((0,.38,0));B.cone(tuple(p+n*R_*.7),tuple(e),.11,.004,r.choice([C["md"],C["lt"],C["hi"]]),{"hips.lag":1},k=4)
    x,y,zz=0,7.3,z+.98;W={"hips.lag":1};B.cone((x,y,zz-.24),(x,y,zz),.55,1.05,'8a5a34',W,k=22);B.cone((x,y,zz),(x,y,zz+.07),1.08,1.05,'74c456',W,k=22);GT.mh(B,x,y+.10,zz+.07,0,.92,.78,.86,'ffd76a','c9402f',W,True)
    for i in range(14):
        a=2*pi*i/14
        if abs(a-1.5*pi)>.35:B.box((x+.95*cos(a),y+.95*sin(a),zz+.20),(.09,.05,.30),'ffffff',W,(0,0,a+pi/2))
    B.ball((x+.68,y-.30,zz+.44),(.22,.22,.28),'3f8f3a',W,1,sm=False);B.cone((x+.68,y-.30,zz),(x+.68,y-.30,zz+.3),.05,.05,'6a4526',W,k=5)
def ex_wolf(B,q):
    """морда, уши, грива, хвост"""
    cz,zt,z,r=q["cz"],q["zt"],q["z"],q["r"];C=q["C"];H="head"
    B.ball((0,-1.10,cz-.10),(.60,.86,.36),C["md"],H,3);B.ball((0,-1.22,cz+.10),(.34,.66,.20),C["lt"],H,3);B.ball((0,-1.92,cz+.10),(.22,.17,.16),'0c0c14',H,3)
    for sx in(-1,1):
        B.cone((sx*.62,.10,cz+.52),(sx*.92,.14,cz+1.62),.36,.02,C["md"],H,k=9);B.cone((sx*.63,-.06,cz+.60),(sx*.89,.0,cz+1.42),.22,.01,'b8607a',H,k=7)
        for i in range(9):a=-.5+i*.17;B.cone((sx*.88,-.35+i*.10,cz+.10-.05*i),(sx*(1.42+.10*(i%3)),-.10+i*.16,cz-.30-.12*i),.17,.006,r.choice([C["md"],C["lt"],C["hi"]]),{"head":.7,"head.lag":.3},k=5)
        for i in range(3):B.cone((sx*.30,-1.55+.12*i,cz-.06),(sx*(1.10+.05*i),-1.72+.2*i,cz-.10-.10*i),.014,.004,'c8d0e6',H,k=3)
    for k,(R0,dz) in enumerate(((1.10,.32),(1.24,-.05))):
        for i in range(24):a=2*pi*(i+.5*k)/24;L=r.uniform(.55,.95);B.cone((R0*cos(a),.05+.82*R0*sin(a),zt+dz),((R0+.50)*cos(a),.05+(.82*R0+.45)*sin(a),zt+dz-L),.22,.008,r.choice([C["md"],C["lt"],C["hi"],C["dk"]]),{"chest":.6,"head":.2,"chest.lag":.2},k=5)
    T=[(0,.95,z+.1),(0,1.9,z+.15),(0,3.0,z-.15),(0,4.0,z-.75)]
    for i in range(3):w={"hips":.8-.3*i,"hips.lag":.2+.3*i};B.cone(T[i],T[i+1],.34+.12*i,.46+.12*i if i<2 else .10,C["md"],w,k=9,sm=True)
    for i in range(70):
        u=r.uniform(.2,2.95);j=int(u);p=Vector(T[j]).lerp(Vector(T[j+1]),u-j);a=r.uniform(0,2*pi);R_=.34+.13*u*(1 if u<2 else max(.2,3-u));n=Vector((cos(a),0,sin(a)));B.cone(tuple(p+n*R_*.7),tuple(p+n*(R_+.35)+Vector((0,.62,-.12))),.15,.004,r.choice([C["md"],C["lt"],C["hi"],C["dk"]]),{"hips.lag":1},k=4)
NASH=dict(col=dict(dk='a83a5e',md='dd6684',lt='f594a8',hi='ffc6d0',belly='ffe9dc',hand='ffd9d2',claw=None,head='e57590',jaw='cf5a78'),torso=[(0,.86),(.2,1.14),(.48,1.18),(.74,1.08),(.90,.84),(1.,.36)],skin="fur",asp=.86,head=(1.04,.92,.86),head_sq=.92,eyes=[(.46,.34,.43)],eyec='fffdf6',iris='6a4a2a',brow='6a1f3a',rim='8a2a4a',ey=-.86,arm=(.40,.34),hand_size=.44,fingers=3,leg=(.56,.44),foot=(1.10,1.95,.48),mouth="square",nt=6,tl=.5,mw=.78,my=-.06,mz=-.06,extra=ex_nash,seed=41,fur_len=.85)
WOLF=dict(col=dict(dk='20263a',md='38425e',lt='5a688f',hi='8c9ac4',hand='1b2032',claw='f4f0e0',head='323b56',jaw='28304a'),torso=[(0,.80),(.2,1.08),(.5,1.22),(.75,1.44),(.92,1.02),(1.,.44)],skin="fur",asp=.80,head=(1.02,.92,.84),head_sq=.86,eyes=[(.42,.34,.27)],eyec='ffe14a',pupc='140a10',pupil="slit",brow='12162a',rim='12162a',ey=-.86,arm=(.48,.40),hand_size=.54,claw_len=1.35,leg=(.62,.48),foot=(1.2,1.8,.52),mouth="teeth",nt=9,tl=1.15,mw=.86,my=-.72,mz=-.04,extra=ex_wolf,seed=43)
