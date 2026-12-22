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
        s=R["ua"+n];e=R["fa"+n][2];h=e-D["fa"];X=x*(D["shx"]+g("arm_out",.12));wa=armw(n,e,h,.55);a0,a1=ar;ra=prof([(h-.1,a1*.95),(h+.3,a1),((e+h)/2,a1*1.12),(e,a1*1.04),((s[2]+e)/2,a0*.98),(s[2]+.1,a0),(s[2]+.40,a0*.55)]);tube(B,X,0,s[2]+.42,h-.05,ra,ra,lambda q,a,h=h:(hand if q<h+g("glove",.55) else (md if skin!="fur" else dk)),wa,n=12,sq=.92);parts.append((X,0,s[2]+.3,h+.25,ra,wa,int(190*g("fur_arm",1))))
        B.ball((X,-.03,h-.10),(hs*.92,hs*.78,hs*.82),hand,"hd"+n,2)
        for i in range(nf):
            u=(i-(nf-1)/2);fx=X+u*hs*.46;B.cone((fx,-.10,h-.10-hs*.45),(fx+u*.05,-.20,h-.10-hs*1.25),hs*.25,hs*.20,hand,"hd"+n,k=8,sm=True)
            if claw:B.cone((fx+u*.05,-.20,h-.10-hs*1.15),(fx+u*.08,-.34,h-.10-hs*(1.15+g("claw_len",.95))),hs*.19,.005,claw,"hd"+n,k=7)
            else:B.ball((fx+u*.05,-.20,h-.10-hs*1.25),(hs*.21,)*3,hand,"hd"+n,2)
        B.cone((X-x*hs*.55,-.22,h+.02),(X-x*hs*.75,-.55,h-.25),hs*.24,hs*.17,hand,"hd"+n,k=8,sm=True)
        # ноги
        k=R["sh"+n][2];lx=x*D["hipw"];lr=g("leg",(.52,.40));wl=lerpw("th"+n,"sh"+n,k+.6,k-.6);rl=prof([(.18,lr[1]*1.05),(k-.3,lr[1]),(k+.1,lr[1]*1.08),(z-.2,lr[0]),(z+.35,lr[0]*.7)]);tube(B,lx,0,z+.35,.18,rl,rl,lambda q,a:(C.get("boot",md) if q<g("boot",.0)+.3 and "boot" in C else (md if skin!="fur" else dk)),wl,n=14,sq=.92);parts.append((lx,0,z+.1,.55,rl,wl,int(200*g("fur_leg",1))))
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
            for i in range(int(60*g("fur_arm",1))):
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
        jc=C.get("jaw",hc if not one else md);B.ball((0,my-.50,Q-.76),(.78*mw,.56,.20),jc,J,3);B.box((0,my-.52,Q-.74),(1.38*mw,.92,.22),jc,J,b=.10);mi=g("mi",0.);B.box((0,my-.62+mi,Q-.60),(1.1*mw,.75,.12),'c23a56',J,b=.05);B.box((0,my-.86+mi,Q-.53),(.55*mw,.42,.12),'ff6f86',J,b=.05)
        for i in range(nt):
            sp_=g("tspan",.6);x=(-sp_+i*2*sp_/(nt-1))*mw;l=(.30+.12*(i%2))*g("tl",1.);w_=.085*g("tw",1.)
            if g("mouth","teeth")=="square":B.box((x,my-.97+.25*x*x,Q-.30-l*.36),(1.1*mw/nt*.92,.10,l*.8),tc,H,b=.03);g("low",1) and B.box((x+.06,my-.94+.25*x*x,Q-.62+l*.26),(1.1*mw/nt*.9,.10,l*.55),tc,J,b=.03)
            else:B.cone((x,my-.96+.25*x*x,Q-.28),(x,my-1.0+.25*x*x,Q-.28-l),w_,.004,tc,H,k=6);B.cone((x+.07,my-.95+.25*x*x,Q-.62),(x+.07,my-1.0+.25*x*x,Q-.62+l*.8),w_*.95,.004,tc,J,k=6)
        if g("lip"):B.box((0,my-.90,Q-.24),(1.42*mw,.16,.13),g("lip"),H,b=.05)
    if g("extra"):g("extra")(B,dict(D=D,R=R,z=z,zt=zt,cz=cz,wz=wz,rx=rx,ry=ry,cw=cw,r=r,top=top,S=S,C=C))
    if g("hface"):                       # человеческая мимика на голове: hface=(масштаб, сдвиг вверх), face=dict(lip,blush)
        K,dz=g("hface");hx,hy,hzz=g("head");bd=F.human_build(M,Vector((0,0,0)),0.,g("brow",'5a4a2a'),g("face",{}))
        def build(**k):
            b=bd(**k);v=[]
            for x,y,zz in b.v:X_,Z_=x*K,zz*K+dz;v.append((X_,-.08-hy*math.sqrt(max(.10,1-min(.98,abs(X_/hx)**2.6)-min(.98,abs(Z_/hzz)**2.6)))+y*K*.9-.01,cz+Z_))
            b.v=v;b.w=[{H:1}]*len(v);return b
        return arm,[B.obj(name,col,arm),F.finish(M,name,col,arm,build,F.HK)]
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

# ---------------------------------------------------------------- серия 14: Старый год и Новый год
def ring_(B,rx,ry,y0,z,w,c,W,n=30,wob=0.):[B.cone((rx*cos(2*pi*i/n),y0+ry*sin(2*pi*i/n),z+wob*(i%2)),(rx*cos(2*pi*(i+1)/n),y0+ry*sin(2*pi*(i+1)/n),z+wob*((i+1)%2)),w,w,c,W,k=8,sm=True) for i in range(n)]
def star5(B,p,s,c,W,d=.05,rot=0.,m=0):
    """пятиконечная звезда лицом к −Y"""
    P=[(s*(1 if i%2==0 else .42)*sin(rot+pi*i/5),s*(1 if i%2==0 else .42)*cos(rot+pi*i/5)) for i in range(10)];v=[(p[0]+x,p[1]-d,p[2]+z) for x,z in P]+[(p[0]+x,p[1]+d,p[2]+z) for x,z in P]+[(p[0],p[1]-d*2.2,p[2])];B.add(v,[((i+1)%10,i,20) for i in range(10)]+[(i,(i+1)%10,(i+1)%10+10,i+10) for i in range(10)]+[tuple(range(10,20))],c,W,m)
def ex_god(B,q):
    """кафтан с опушкой, часы на животе, борода-мишура, усы, красный нос"""
    cz,zt,z,r=q["cz"],q["zt"],q["z"],q["r"];C=q["C"];S=q["S"];H="head";ry=q["ry"];rx=q["rx"];zc=z+S["clock"][0];Rc=S["clock"][1];y0=-ry(zc)
    for zz,k in((z-.42,.24),(zt-.02,.24)):
        W=q["cw"]((0,0,zz));n=26
        for i in range(n):a=2*pi*i/n;B.ball((rx(zz)*1.03*cos(a),ry(zz)*1.03*sin(a),zz),(k*1.05,k,k),'f6f9ff',W,1)
    for i in range(9):
        zz=zt-.35-i*.26
        if abs(zz-zc)>Rc*.95:B.ball((0,-ry(zz)*1.0,zz),(.20,.14,.17),'f6f9ff',q["cw"],1)
    W={"chest":1.};B.cone((0,y0+.25,zc),(0,y0-.16,zc),Rc*1.10,Rc*1.06,'c98a1e',W,k=40);B.cone((0,y0-.12,zc),(0,y0-.20,zc),Rc*.98,Rc*.98,'fffaf0',W,k=40);n=40
    for i in range(n):a,b=2*pi*i/n,2*pi*(i+1)/n;B.cone((Rc*1.02*cos(a),y0-.18,zc+Rc*1.02*sin(a)),(Rc*1.02*cos(b),y0-.18,zc+Rc*1.02*sin(b)),.095,.095,'ffcf45',W,k=8,sm=True)
    for i in range(12):a=pi/2-2*pi*i/12;k=1.35 if i%3==0 else .8;B.box((Rc*.82*cos(a),y0-.225,zc+Rc*.82*sin(a)),(.085*k,.03,.19*k),'c9302a' if i==0 else '2a2f45',W,(0,pi/2-a,0))
    for x,zz,s in S.get("stars",[]):
        yy=-math.sqrt(max(.02,1-min(.98,(x/rx(zz))**2)))*ry(zz);star5(B,(x,yy-.03,zz),s,'ffcf45',q["cw"]((0,0,zz)))
    if S.get("beard"):
        BC=['f4f7fc','dfe6f2','ffffff','c9d6ea']
        for i in range(64):
            a=-pi/2+r.uniform(-1.25,1.25);R0=.86;x,yy=R0*cos(a)*1.05,-.08+R0*.86*sin(a);L=(1.55-.75*abs(a+pi/2)**1.2)*r.uniform(.75,1.05)
            if abs(x)<.62:continue                     # перед ртом — борода на челюсти, ниже губы
            p=(x,yy-.10,cz-.38-.10*r.random());e=(x*1.10+r.uniform(-.08,.08),yy-.34-.10*r.random(),cz-.40-L);B.cone(p,e,.17,.03,r.choice(BC),{"head":.55,"head.lag":.45},k=6)
        WJ={"jaw":.72,"head.lag":.28}
        for k_,(y_,z_,n_) in enumerate(((-1.17,-.86,9),(-1.10,-.96,9),(-.98,-1.02,8))):
            for i in range(n_):x=(-.62+1.24*(i+.5*(k_%2))/(n_-1));L=(1.10-.55*abs(x)**1.4)*r.uniform(.86,1.05);B.cone((x,y_+.30*x*x,cz+z_+.03*r.random()),(x*1.08+r.uniform(-.05,.05),y_-.16+.25*x*x,cz+z_-L),.155,.03,BC[(i+k_)%4],WJ,k=6)
        for i in range(11):x=-.66+1.32*i/10;B.ball((x,-1.17+.34*x*x,cz-.84+.10*x*x),(.12,.11,.10),['ffffff','f4f7fc'][i%2],"jaw",1)     # край бороды под губой
        for i in range(14):a=-pi/2+r.uniform(.72,1.15)*(-1)**i;L=r.uniform(.4,1.1);B.ball((.95*cos(a),-.12+.82*sin(a)-.24,cz-.45-L),(.07,.07,.07),r.choice(['ffcf45','e8463c','5fd0ff']),{"head":.45,"head.lag":.55},1,m=1)
        for sx in(-1,1):
            P=[(sx*.10,-1.02,cz-.22),(sx*.48,-1.04,cz-.34),(sx*.86,-.92,cz-.28),(sx*1.12,-.78,cz-.04)];w=(.15,.19,.14,.03);[B.cone(P[i],P[i+1],w[i],w[i+1],'ffffff',{"head":.8,"head.lag":.2},k=9,sm=True) for i in range(3)]
            for i in range(9):a=.2+i*.17;B.cone((sx*.90*cos(a*.5),-.30+.13*i,cz+.10-.03*i),(sx*(1.10+.05*(i%3)),-.32+.15*i,cz-.62-.06*(i%4)),.17,.03,r.choice(['f4f7fc','dfe6f2','ffffff']),{"head":.6,"head.lag":.4},k=6)
    B.ball((0,-1.02,cz-.02),(.23,.20,.20) if S.get("beard") else (.13,.11,.11),'e8505a' if S.get("beard") else 'ff8a9a',H,3)
    if S.get("scarf"):
        ring_(B,.92,.80,0,zt+.12,.21,S["scarf"],{"chest":.6,"head":.4},22);B.box((.42,-.98,zt-.38),(.36,.14,1.0),S["scarf"],{"chest":.7,"chest.lag":.3},(0,-.12,0),b=.05);[B.box((.42+.03,-1.0,zt-.55-j*.22),(.37,.15,.07),'ffffff',{"chest":.7,"chest.lag":.3},(0,-.12,0)) for j in range(2)]
def hat_(B,D,cz,hx,c='22357c',c2='ffffff',h=1.5,W=None,tilt=0.,x0=0.,y0=-.02):
    """колпак года с белой опушкой; начало координат модели"""
    z=cz;P=[(x0,y0,z+.42),(x0+.05,y0+.06,z+.42+h*.55),(x0+.22+tilt,y0+.16,z+.42+h)];B.cone(P[0],P[1],hx*1.02,hx*.62,c,W,k=26,sm=True);B.cone(P[1],P[2],hx*.62,.10,c,W,k=20,sm=True);B.ball(P[2],(.27,.27,.27),c2,W,3);n=22
    for i in range(n):a=2*pi*i/n;B.ball((x0+hx*1.03*cos(a),y0+hx*.95*sin(a),z+.44),(.21,.21,.20),c2,W,1)
GOD=dict(mi=.20,col=dict(dk='2746a8',md='3a5cd8',lt='6f92f0',hi='b0c6ff',hand='f2f5fb',claw=None,head='9cc0ee',jaw='7fa6dc',teeth='ffffff',boot='c4cad6',foot='b3bac8'),torso=[(0,1.22),(.16,1.66),(.40,1.98),(.62,1.82),(.84,1.36),(1.,.70)],skin="smooth",asp=.92,sq=.97,head=(1.06,.94,.92),head_sq=.92,face_up=1.0,eyes=[(.40,.30,.31)],eyec='fffdf6',iris='3f7fd8',brow='ffffff',rim='5f86c4',ey=-.86,arm=(.56,.46),hand_size=.52,fingers=3,glove=.62,leg=(.62,.52),boot=.62,foot=(1.25,1.7,.62),mouth="square",nt=6,tl=.6,mw=.70,my=-.12,mz=-.14,clock=(1.10,.98),stars=[(-1.3,3.3,.26),(1.35,3.2,.26),(-1.15,5.1,.20),(1.2,5.0,.22),(-.95,2.35,.2),(1.0,2.3,.2)],beard=True,extra=ex_god,seed=14)
def ex_krot(B,q):
    """сосед снизу: халат в клетку, бигуди, круглые очки, нос звёздочкой, тапочки-зайцы"""
    cz,zt,z,r=q["cz"],q["zt"],q["z"],q["r"];S=q["S"];D=q["D"];R=q["R"];rx,ry=q["rx"],q["ry"];H="head";c1,c2,c3='c8434c','a83440','f4d27c'
    def plaid(q_,a):
        i=int(((q_+20)*2.6)%4);j=int((a/(2*pi)*24)%4);return c3 if i==3 and j==3 else c3 if (i==3 or j==3) and (i+j)%2==0 else c2 if (i==1)!=(j==1) else c1
    fr=lambda a:abs((a+pi/2+pi)%(2*pi)-pi)                                  # угол от середины груди
    # полы халата: открытый клин спереди
    n=48;Z=[zt-.02-.115*k for k in range(int((zt-.02-(z-1.28))/.115)+1)];V=[];W=[]
    for zz in Z:
        k=1.10 if zz>z-.35 else 1.10+.16*(z-.35-zz);
        for i in range(n+1):
            a=-pi/2+.05+(2*pi-.10)*i/n;op=max(0,(zz-(z+.55))/(zt-z-.55))*.42 if zz>z+.55 else max(0,(z-.10-zz))*.20;a=-pi/2+op+(2*pi-2*op)*i/n;zq=max(z-.5,zz);V.append((rx(zq)*k*cos(a),ry(zq)*k*sin(a)-.02,zz));lg=min(1,max(0,(z-.25-zz)/.9));sd="thL" if cos(a)>0 else "thR";w=q["cw"]((0,0,zz));m=abs(cos(a))*.55*lg;W.append({**{b_:v_*(1-m) for b_,v_ in w.items()},sd:m} if m>.01 else w)
    o=len(B.v);B.v+=V;B.w+=W
    for j in range(len(Z)-1):
        for i in range(n):a=(i+.5)/n*2*pi-pi/2;q_=(j*(n+1)+i,(j+1)*(n+1)+i,(j+1)*(n+1)+i+1,j*(n+1)+i+1);B.f+=[tuple(o+v for v in q_)];B.c+=[plaid(Z[j],a)];B.m+=[0];B.s+=[True]
    for sx in(-1,1):                                                        # отвороты
        P=[]
        for u in np.linspace(0,1,9):zz=zt-.02-(zt-z-.62)*u;op=max(0,(zz-(z+.55))/(zt-z-.55))*.42;a=-pi/2+sx*op;P.append((rx(zz)*1.14*cos(a),ry(zz)*1.14*sin(a)-.03,zz))
        [B.cone(P[i],P[i+1],.15,.15,'f7e3b0',q["cw"]((0,0,P[i][2])),k=8,sm=True) for i in range(8)]
    for i in range(30):a,b=2*pi*i/30,2*pi*(i+1)/30;zz=z+.50;B.cone((rx(zz)*1.13*cos(a),ry(zz)*1.13*sin(a),zz),(rx(zz)*1.13*cos(b),ry(zz)*1.13*sin(b),zz),.13,.13,'f7e3b0',q["cw"]((0,0,zz)),k=7,sm=True)
    y0=-ry(z+.5)*1.13;w=q["cw"]((0,0,z+.5));B.ball((0,y0-.12,z+.5),(.20,.16,.18),'f7e3b0',w,2)
    for sx in(-1,1):B.ball((sx*.34,y0-.12,z+.56),(.30,.10,.17),'f7e3b0',w,2,r=(0,sx*.35,0));B.cone((sx*.10,y0-.12,z+.42),(sx*.24,y0-.16,z-.55),.075,.10,'f7e3b0',{"hips":1},k=7)
    ar=S["arm"]
    for n_,x in(("R",-1),("L",1)):                                          # рукава
        s_=R["ua"+n_];e=R["fa"+n_][2];h=e-D["fa"];X=x*(D["shx"]+S.get("arm_out",.12));wa=armw(n_,e,h,.55);tube(B,X,0,s_[2]+.50,h+.62,lambda q_:ar[0]*1.16,lambda q_:ar[0]*1.16,plaid,wa,n=16,sq=.92);B.cone((X,0,h+.74),(X,0,h+.56),ar[0]*1.26,ar[0]*1.30,'f7e3b0',wa,k=16)
        lx=x*D["hipw"];ft="ft"+n_                                           # тапочки-зайцы
        B.ball((lx,-.30,.30),(.72,1.06,.40),'ff9ac4',ft,3);B.box((lx,-.26,.08),(1.30,1.90,.16),'ffffff',ft,b=.07);B.ball((lx,-1.02,.44),(.46,.38,.34),'ffb4d4',ft,3);B.ball((lx,-1.40,.46),(.09,.07,.07),'e8463c',ft,1)
        for sx in(-1,1):B.ball((lx+sx*.19,-1.28,.62),(.075,.05,.09),'2a1a24',ft,1);B.ball((lx+sx*.20,-.72,.98),(.13,.10,.44),'ff9ac4',ft,2,r=(.35,sx*.22,0));B.ball((lx+sx*.20,-.80,.98),(.07,.05,.30),'ffffff',ft,2,r=(.35,sx*.22,0))
    # морда: нос звёздочкой, усы, щёки
    B.ball((0,-.98,cz-.10),(.42,.42,.30),'9a8296',H,3);B.ball((0,-1.38,cz-.06),(.20,.16,.18),'ff7a90',H,3)
    for i in range(10):a=2*pi*(i+.5)/10;B.cone((.12*cos(a),-1.36,cz-.06+.12*sin(a)),(.36*cos(a),-1.46,cz-.06+.34*sin(a)),.085,.05,'ff94a8',H,k=7,sm=True)
    for sx in(-1,1):[B.cone((sx*.30,-1.16,cz-.16-.06*i),(sx*(1.05+.05*i),-1.22,cz-.06-.20*i),.018,.006,'f4ecf4',H,k=4) for i in range(3)]
    for sx in(-1,1):                                                        # очки
        for i in range(20):a,b=2*pi*i/20,2*pi*(i+1)/20;B.cone((sx*.44+.40*cos(a),-1.10,cz+.32+.40*sin(a)),(sx*.44+.40*cos(b),-1.10,cz+.32+.40*sin(b)),.045,.045,'2f8f7a',H,k=6,sm=True)
        B.cone((sx*.82,-1.08,cz+.36),(sx*1.06,-.10,cz+.40),.04,.04,'2f8f7a',H,k=6)
    B.cone((-.06,-1.12,cz+.34),(.06,-1.12,cz+.34),.045,.045,'2f8f7a',H,k=6)
    for i,(x,y) in enumerate(((-.62,-.30),(0,-.46),(.62,-.30),(-.40,.30),(.40,.30))):  # бигуди
        zz=cz+.84-.16*abs(x);c=['5fc8e8','ffd04a','ff8ab8','ffd04a','5fc8e8'][i];B.cone((x-.27,y,zz),(x+.27,y,zz),.23,.23,c,{H:.8,"head.lag":.2},k=14);[B.cone((x-.27+.135*j,y,zz),(x-.25+.135*j,y,zz),.255,.255,'ffffff',{H:.8,"head.lag":.2},k=14) for j in range(5)]
KROT=dict(col=dict(dk='4c3c54',md='6c5a78',lt='8c7896',hi='b09aba',hand='f2b4a6',claw='fff2d4',head='7c6886',jaw='6a5674',teeth='ffffff',foot='ff9ac4'),torso=[(0,1.10),(.2,1.46),(.45,1.56),(.7,1.38),(.9,1.0),(1.,.46)],skin="fur",fur_body=.12,fur_arm=0,fur_leg=.7,asp=.88,head=(1.12,1.0,.92),head_sq=.92,eyes=[(.44,.32,.32)],eyec='fffdf0',iris='7a4a2a',brow='3a2a42',rim='4a3a52',ey=-.90,arm=(.50,.44),hand_size=.62,fingers=4,claw_len=.55,leg=(.62,.52),foot=(1.0,1.2,.30),mouth="square",nt=2,tspan=.24,low=0,tl=1.3,mw=.66,my=-.12,mz=-.16,extra=ex_krot,seed=61,fur_len=.8)
NOV=dict(col=dict(dk='1f9a8c',md='3fc8b4',lt='8af0dc',hi='c8fff2',hand='ffffff',claw=None,head='ffcba2',jaw='f2b48e',teeth='ffffff',boot='ffffff',foot='f2f5fb'),torso=[(0,.86),(.2,1.10),(.5,1.12),(.8,.86),(1.,.46)],skin="smooth",asp=.94,sq=.98,head=(1.42,1.24,1.22),head_sq=.95,face_up=1.42,eyes=[(.55,.04,.46)],eyec='ffffff',iris='4aa8e8',brow='c98a5a',rim='e8b896',ey=-1.10,arm=(.34,.30),hand_size=.36,fingers=3,glove=.45,leg=(.42,.38),boot=.50,foot=(.92,1.2,.44),mouth=None,hface=(1.78,.20),face=dict(lip='7a2a2a',blush='ff9a8a'),clock=(.62,.50),stars=[(-.75,1.9,.15),(.78,1.95,.15)],scarf='e8463c',extra=ex_god,seed=15)
def ex_hud(B,q):
    """худой регистратор: огромные очки, вязаный жилет в ромбик, бабочка, рожки, карандаш за ухом"""
    cz,zt,z=q["cz"],q["zt"],q["z"];rx,ry=q["rx"],q["ry"];H="head"
    def knit(q_,a):
        u=((q_-z)*1.55)%1;v=(a/(2*pi)*9)%1;return 'f4dca0' if abs(u-.5)+abs(v-.5)<.24 else '8c3348' if int(q_*9)%2 else '98394f'
    tube(B,0,0,zt-.10,z-.02,lambda q_:rx(q_)*1.20+.03,lambda q_:ry(q_)*1.20+.03,knit,q["cw"],n=30,sq=.96,step=.10);ring_(B,rx(z)*1.24+.04,ry(z)*1.24+.04,0,z+.02,.075,'f4dca0',"hips");ring_(B,rx(zt-.12)*1.26+.04,ry(zt-.12)*1.26+.04,0,zt-.10,.075,'f4dca0',"chest")
    y=-ry(z+1.1)*1.22-.06;[B.ball((0,y,z+.45+.42*i),(.075,.05,.075),'fff2cc',q["cw"]((0,0,z+.45+.42*i)),2) for i in range(4)]
    y=-ry(zt-.2)*1.3-.12;B.ball((0,y-.04,zt-.16),(.10,.09,.10),'e8463c',"chest",2);[B.ball((sx*.24,y,zt-.16),(.21,.08,.15),'e8463c',"chest",2,r=(0,sx*.30,0)) for sx in(-1,1)]
    for sx in(-1,1):
        P=[(sx*.50,.05,cz+.82),(sx*.62,.02,cz+1.16),(sx*.52,-.02,cz+1.46)];[B.cone(P[i],P[i+1],(.20,.13)[i],(.13,.02)[i],'f4e6c8',H,k=9,sm=True) for i in range(2)]
        for i in range(7):a=-.5+.32*i;B.cone((sx*.94,.05+.10*sin(a*2),cz+.05+.10*i),(sx*(1.28+.10*(i%3)),.10+.30*sin(a*3),cz-.10+.15*i),.10,.01,['cfe0fa','ffffff','b4ccf0'][i%3],{H:.6,"head.lag":.4},k=5)
        for i in range(28):a,b=2*pi*i/28,2*pi*(i+1)/28;B.cone((sx*.45+.45*cos(a),-1.10,cz+.32+.45*sin(a)),(sx*.45+.45*cos(b),-1.10,cz+.32+.45*sin(b)),.062,.062,'20263c',H,k=7,sm=True)
        B.cone((sx*.89,-1.08,cz+.38),(sx*1.02,-.05,cz+.40),.05,.05,'20263c',H,k=6)
    B.cone((-.07,-1.14,cz+.36),(.07,-1.14,cz+.36),.06,.06,'20263c',H,k=7);B.ball((0,-1.04,cz-.10),(.17,.30,.20),'6f92c8',H,3)
    B.cone((1.02,-.55,cz+.52),(1.00,.75,cz+.66),.075,.075,'ffc83a',H,k=6);B.cone((1.02,-.55,cz+.52),(1.025,-.78,cz+.495),.075,.01,'f4d8b0',H,k=6);B.ball((1.0,.78,cz+.665),(.085,.07,.085),'ff8aa0',H,2)
HUD=dict(col=dict(dk='4a6a9a',md='7fa0d4',lt='a8c4ee',hi='cfe0fa',hand='6f92c8',claw='f4ecd8',head='8fb0e0',jaw='7896cc',teeth='fffdf4'),torso=[(0,.46),(.2,.58),(.45,.52),(.7,.62),(.9,.44),(1.,.24)],skin="smooth",asp=.84,sq=.96,head=(1.00,.90,1.02),head_sq=.96,face_up=1.20,eyes=[(.45,.32,.34)],eyec='ffffff',iris='5a8a3a',brow='2f4468',rim='5f82ba',ey=-.86,arm=(.21,.17),hand_size=.32,fingers=4,claw_len=.5,leg=(.26,.20),foot=(.86,1.5,.34),mouth="square",nt=4,tspan=.42,tl=.55,low=0,mw=.66,my=-.10,mz=-.24,extra=ex_hud,seed=71)

# ---------------------------------------------------------------- серия 18: свой монстр под каждой кроватью
def ear_(B,sx,cz,P,w,c,c2,W0="head",W1="head.lag"):
    """висячее ухо: цепочка колбасок с розовой изнанкой"""
    n=len(P)-1
    for i in range(n):k=(i+1)/n;W={W0:1-.75*k,W1:.75*k};B.cone(P[i],P[i+1],w[i],w[i+1],c,W,k=12,sm=True);B.ball(P[i+1],(w[i+1],)*3,c,W,2);B.cone((P[i][0],P[i][1]-w[i]*.60,P[i][2]),(P[i+1][0],P[i+1][1]-w[i+1]*.60,P[i+1][2]),w[i]*.58,w[i+1]*.58,c2,W,k=10,sm=True)
def patch_(B,p,s,c,W,rot=0.,st='3a2a1a',ry=0.):
    """заплатка со стежками, лицом к −Y"""
    B.box(p,(s,.10,s),c,W,(0,rot,ry),b=.04);ca,sa=cos(rot),sin(rot)
    for a_,b_,hz in[(u*s*.5,k*s*.5,0) for u in(-.6,0,.6) for k in(-1,1)]+[(k*s*.5,u*s*.5,1) for u in(-.6,0,.6) for k in(-1,1)]:
        x=a_*ca+b_*sa;z=-a_*sa+b_*ca;B.box((p[0]+x,p[1]-.05,p[2]+z),(.05,.06,.20) if not hz else (.20,.06,.05),st,W,(0,rot,ry))
def ex_tap(B,q):
    """пушистик в ночном колпаке со звёздами: висячие уши, рожки, светлое пузо, хвостик"""
    cz,zt,z,r=q["cz"],q["zt"],q["z"],q["r"];C=q["C"];H="head"
    B.ball((0,-.52,z+.62),(.86,.62,.92),'fff2c0',q["cw"],4);B.ball((0,-1.02,cz-.02),(.20,.15,.15),'ff7a90',H,3)
    for sx in(-1,1):
        ear_(B,sx,cz,[(sx*.86,.06,cz+.42),(sx*1.28,.02,cz+.52),(sx*1.52,-.04,cz+.14),(sx*1.50,-.10,cz-.36)],(.22,.29,.30,.16),C["md"],'ffb0b8')
        P=[(sx*.60,-.34,cz+.66),(sx*.72,-.42,cz+.94),(sx*.62,-.48,cz+1.16)];[B.cone(P[i],P[i+1],(.15,.10)[i],(.10,.02)[i],'c8fff0',H,k=9,sm=True) for i in range(2)]
        B.ball((sx*.66,-.92,cz-.10),(.20,.10,.13),'ff9a80',H,2)
    hat_(B,q["D"],cz+.10,.86,'3a55b8','fff6e0',1.45,{"head":.45,"head.lag":.55},.75)
    for a,zz,s in((-1.9,.95,.13),(-1.25,1.20,.11),(-2.4,1.25,.10),(-1.5,.74,.08)):star5(B,(.80*cos(a)+.06,.78*sin(a)-.06,cz+zz-.02),s,'ffe14a',{"head":.6,"head.lag":.4},.03)
    for i in range(12):a=2*pi*i/12;B.cone((.12*cos(a),.95,z-.10+.12*sin(a)),(.36*cos(a),1.45+.12*(i%3),z+.02+.36*sin(a)),.13,.006,r.choice([C["lt"],C["hi"],C["md"]]),{"hips":.5,"hips.lag":.5},k=5)
TAP=dict(col=dict(dk='d9920e',md='f7b91e',lt='ffd658',hi='fff0a6',hand='ff9a5a',claw='fff6e0',head='ffc93a',jaw='f0ae22',teeth='ffffff'),torso=[(0,.86),(.2,1.14),(.45,1.20),(.72,1.04),(.90,.80),(1.,.38)],skin="fur",asp=.88,sq=.96,head=(1.16,1.00,.96),head_sq=.94,face_up=1.04,eyes=[(.44,.30,.42)],eyec='ffffff',iris='3f8fd8',brow='9a5a10',rim='e8a020',ey=-.92,arm=(.38,.33),hand_size=.44,fingers=3,claw_len=.35,leg=(.48,.40),foot=(1.05,1.45,.46),mouth="square",nt=2,tspan=.20,low=0,tl=.75,mw=.64,my=-.12,mz=-.20,extra=ex_tap,seed=81,fur_len=.85)
def ex_hom(B,q):
    """хомяк-монстрик: круглые уши, щёки, резцы, рожки, белое пузо"""
    cz,zt,z,r=q["cz"],q["zt"],q["z"],q["r"];C=q["C"];H="head"
    B.ball((0,-.66,z+.60),(.92,.66,1.02),'fff6e6',q["cw"],4);B.ball((0,-1.08,cz-.02),(.14,.12,.11),'ff6a88',H,3)
    for sx in(-1,1):
        B.ball((sx*.78,.08,cz+.78),(.40,.16,.40),C["md"],H,3);B.ball((sx*.78,-.06,cz+.78),(.27,.10,.27),'ffb0b8',H,3);B.ball((sx*.62,-.66,cz-.26),(.52,.46,.40),'fff6e6',H,3)
        P=[(sx*.34,-.20,cz+.84),(sx*.42,-.28,cz+1.10),(sx*.32,-.34,cz+1.30)];[B.cone(P[i],P[i+1],(.13,.09)[i],(.09,.015)[i],'8a5ad8',H,k=9,sm=True) for i in range(2)]
        B.box((sx*.12,-1.10,cz-.52),(.21,.10,.34),'ffffff',H,b=.03);[B.cone((sx*.40,-1.10,cz-.12-.07*i),(sx*(1.25+.05*i),-1.02,cz+.02-.22*i),.020,.006,'6a3a1a',H,k=4) for i in range(3)]
HOM=dict(col=dict(dk='9a5424',md='d08442',lt='f0b070',hi='ffd8a4',hand='ffc6b4',claw=None,head='de9450',jaw='f4e2cc',teeth='ffffff'),torso=[(0,.96),(.2,1.22),(.45,1.28),(.72,1.12),(.90,.88),(1.,.42)],skin="fur",asp=.90,sq=.98,head=(1.18,1.02,.94),head_sq=.98,face_up=1.0,eyes=[(.44,.32,.36)],eyec='ffffff',iris='5a2a12',brow='6a3414',rim='b8703a',ey=-.94,arm=(.36,.30),hand_size=.40,fingers=3,leg=(.46,.38),foot=(1.0,1.45,.42),mouth="square",nt=2,tspan=.10,low=0,tl=.1,mw=.50,my=-.14,mz=-.18,extra=ex_hom,seed=83,fur_len=.7)
def ex_bor(B,q):
    """старый монстр: обломанный рог, рваное ухо, седая борода, заплатки, вытертый плюшевый бок, хвост"""
    cz,zt,z,r=q["cz"],q["zt"],q["z"],q["r"];C=q["C"];H="head";rx,ry=q["rx"],q["ry"]
    B.ball((0,-.92,z+.80),(1.22,.80,1.22),'c4c0cc',q["cw"],4);B.ball((0,-1.12,cz+.0),(.34,.26,.24),'8a6a74',H,3)
    for sx in(-1,1):
        ear_(B,sx,cz,[(sx*.92,.10,cz+.42),(sx*1.42,.10,cz+.46),(sx*1.74,.02,cz+.02),(sx*1.76,-.06,cz-.62)],(.26,.34,.36,.20),C["md"],'c89aa4')
        for i in range(5):B.cone((sx*(.30+.13*i),-1.12,cz+.62+.03*i),(sx*(.42+.17*i),-1.36,cz+.52-.05*i),.10,.01,'eef0f6',H,k=5)             # седые брови
    P=[(.52,-.10,cz+.74),(.78,-.14,cz+1.18),(.72,-.18,cz+1.60),(.42,-.22,cz+1.78)];w=(.27,.21,.13,.02);[B.cone(P[i],P[i+1],w[i],w[i+1],['f0e2c0','e0cfa6'][i%2],H,k=10,sm=True) for i in range(3)]
    B.cone((-.52,-.10,cz+.74),(-.74,-.14,cz+1.12),.27,.22,'e0cfa6',H,k=10,sm=True);B.cone((-.735,-.139,cz+1.115),(-.755,-.143,cz+1.15),.225,.20,'fff6e0',H,k=10)                                     # обломок
    for i in range(34):a=r.uniform(-1.25,1.25);L=r.uniform(.45,.95)*(1-.35*abs(a));B.cone((.78*sin(a),-.86-.10*cos(a),cz-.72),(.62*sin(a)+r.uniform(-.1,.1),-1.12,cz-.72-L),.15,.008,r.choice(['e6e8f0','cdd2e0','f6f7fb']),{"head":.6,"head.lag":.4},k=5)   # борода
    patch_(B,(-.70,-1.44,z+1.30),.62,'c8566a',q["cw"]((0,0,z+1.3)),.22);patch_(B,(.72,-1.42,z+.62),.70,'5fa88a',q["cw"]((0,0,z+.6)),-.18);patch_(B,(.86,-1.24,z+1.78),.46,'e0b050',q["cw"]((0,0,z+1.78)),.30)
    T=[(0,1.2,z-.1),(0,2.1,z-.5),(0,3.0,z-.6),(0,3.8,z-.2)]
    for i in range(3):W={"hips":.8-.3*i,"hips.lag":.2+.3*i};B.cone(T[i],T[i+1],.40-.06*i,.34-.06*i,C["md"],W,k=10,sm=True);B.ball(T[i+1],(.34-.06*i,)*3,C["md"],W,2)
    for i in range(16):a=2*pi*i/16;B.cone((0,3.8,z-.2),(.40*cos(a),4.2+.1*(i%3),z+.05+.40*sin(a)),.14,.006,r.choice([C["lt"],C["hi"],'eef0f6']),{"hips.lag":1},k=5)
BOR=dict(col=dict(dk='3a3f62',md='5b6492',lt='848db8',hi='b4bcda',hand='a8939c',claw='efe6d0',head='6a739e',jaw='565e88',teeth='f4ecd0'),torso=[(0,1.20),(.2,1.62),(.45,1.76),(.70,1.54),(.90,1.14),(1.,.54)],skin="fur",asp=.88,sq=.94,head=(1.22,1.06,.96),head_sq=.92,face_up=1.02,eyes=[(.44,.32,.36)],eyec='fffbe8',iris='c8862a',brow='e4e7f0',rim='4a5078',ey=-.94,arm=(.54,.48),hand_size=.60,fingers=4,claw_len=.45,leg=(.70,.60),foot=(1.40,1.85,.60),mouth="square",nt=5,tspan=.44,tl=.8,mw=.86,my=-.14,mz=-.14,extra=ex_bor,seed=87,fur_len=1.05)
