"""Кости: поза → матрицы частей. Углы в градусах, метры. Позу задают словарём, всё — функции времени."""
import numpy as np
from mesh import *
from chars import PI_,NP_
DEF=dict(x=0.,y=0.,z=0.,yaw=0.,hy=0.,hx=0.,hz=0.,pp=0.,pw=0.,pr=0.,cp=0.,cw=0.,cr=0.,np=0.,nw=0.,nr=0.,look=None,lw=1.,
 fl=(0,0,0,0,0),fr=(0,0,0,0,0),al=(4,9,14),ar=(4,9,14),tl=None,wl=0.,sl="c",tr=None,wr=0.,sr="c",hl="open",hr="open",rl=(0,0,0),rr=(0,0,0),pl=None,prr=None,hide=(),br=1.,scale=1.,kl=0.,kr=0.)
def ik2(S,T_,a,b,pole):
    d=T_-S;L=np.linalg.norm(d);u=d/max(L,1e-6);L=np.clip(L,abs(a-b)+1e-3,(a+b)*.9995);ca=(a*a+L*L-b*b)/(2*a*L);p=pole-u*(pole@u);n=np.linalg.norm(p);p=p/n if n>1e-5 else np.cross(u,(1.,0,0));return S+u*a*ca+p*a*np.sqrt(max(0,1-ca*ca)),S+u*L
def lerp(a,b,t):return a+(b-a)*t
ZERO=np.diag([0.,0,0,1.]);ZERO[1,3]=-50
def solve(D,P,t=0.,ph=0.):
    p=dict(DEF);p.update(P);s=D["sc"];M_=np.tile(ZERO,(NP_,1,1));W=T(p["x"],p["y"],p["z"])@Ry(p["yaw"])@S(p["scale"]);br=np.sin(t*2.1+ph)*p["br"]
    H=W@T(p["hx"],D["hip"]-p["hy"]+.004*br*0,p["hz"])@R(p["pp"],p["pw"],p["pr"]);M_[PI_["pel"]]=H;M_[PI_["skirt"]]=H@T(0,.0,0)
    C=H@T(0,.0,0)@R(p["cp"]+.7*br,p["cw"],p["cr"])@S(1+.004*br,1+.005*br,1+.012*br);M_[PI_["tor"]]=C;N=C@T(0,D["tor"]+.02,.0);M_[PI_["neck"]]=N@R(p["np"]*.35,p["nw"]*.35,p["nr"]*.35)
    A=N@T(0,.045*s,.004)@R(p["np"],p["nw"],p["nr"])
    if p["look"] is not None and p["lw"]>0:
        o=A[:3,3]+W[:3,1]*D["hh"]*.45;d=np.asarray(p["look"],float)-o;d/=np.linalg.norm(d);cz=N[:3,2] if np.hypot(N[0,2],N[2,2])>.5 else W[:3,2];yw=np.degrees(np.arctan2(d[0],d[2]));base=np.degrees(np.arctan2(cz[0],cz[2]));dy=(yw-base+180)%360-180;dy=np.clip(dy,-72,72);pt=np.clip(-np.degrees(np.arcsin(np.clip(d[1],-1,1))),-34,26);w=p["lw"]
        up=N[:3,1];A=T(*(N@np.array([0,.045*s,.004,1.]))[:3])@Ry(base+dy*w+p["nw"])@Rx(pt*w+p["np"])@Rz(p["nr"])@S(p["scale"])
    M_[PI_["head"]]=A;M_[PI_["xH"]]=A;M_[PI_["xT"]]=C
    hw=D["hw"]
    for q,sg in (("L",1),("R",-1)):
        # нога
        h=(H@np.array([sg*D["tw"]*.235,0,0,1.]))[:3];f=p["fl" if q=="L" else "fr"];f=np.r_[np.asarray(f,float),np.zeros(5)][:5];ft=(W@np.array([sg*D["tw"]*.255+f[0],D["ank"]+f[1],f[2],1.]))[:3];F=W[:3,:3]@Ry(f[4]+sg*7)[:3,:3];pole=F@np.array([sg*(.10+(p["kl"] if q=="L" else p["kr"])),0,1.]);k,a=ik2(h,ft,D["thi"]*p["scale"],D["shi"]*p["scale"],pole)
        for nm,u,v in (("th"+q,h,k),("sh"+q,k,a)):B=frame(u,u-v,F[:,2] if abs(((u-v)/np.linalg.norm(u-v))@F[:,2])<.95 else W[:3,1]);B[:3,:3]*=p["scale"];M_[PI_[nm]]=B
        B=np.eye(4);B[:3,:3]=F@Rx(f[3])[:3,:3]*1.;B[:3,3]=a;M_[PI_["ft"+q]]=B
        # рука
        sh=(C@np.array([sg*D["sh"],D["tor"]*.82,0,1.]))[:3];sw,ou,be=p["al" if q=="L" else "ar"][:3];U=C[:3,:3]/np.cbrt(np.linalg.det(C[:3,:3]))@Rx(-sw)[:3,:3]@Rz(sg*ou)[:3,:3];a_,b_=D["ua"]*p["scale"],D["fa"]*p["scale"];e=sh+U@np.array([0,-a_,0]);w_=e+U@Rx(-be)[:3,:3]@np.array([0,-b_,0]);tt=p["tl" if q=="L" else "tr"];wt=p["wl" if q=="L" else "wr"];pol=e-(sh+w_)/2;pol=pol/max(np.linalg.norm(pol),1e-6)*.3+(U@np.array([sg*.25,-.2,-.9]))*.35
        if tt is not None and wt>0:
            sp=p["sl" if q=="L" else "sr"];tt=np.asarray(tt,float);G=(A@np.r_[tt,1.])[:3] if sp=="h" else (W@np.r_[tt,1.])[:3] if sp=="c" else tt;w_=lerp(w_,G,wt);pp=p["pl" if q=="L" else "prr"]
            pol=lerp(pol,W[:3,:3]@np.asarray(pp if pp is not None else (sg*.75,-.75,-.25),float),wt)
        k,a=ik2(sh,w_,a_,b_,pol);fw=C[:3,2]
        for nm,u,v in (("ua"+q,sh,k),("fa"+q,k,a)):y=(u-v)/max(np.linalg.norm(u-v),1e-6);B=frame(u,y,fw if abs(y@fw)<.93 else C[:3,1]);B[:3,:3]*=p["scale"];M_[PI_[nm]]=B
        r=p["rl" if q=="L" else "rr"];y=(k-a)/max(np.linalg.norm(k-a),1e-6);B=frame(a,y,fw if abs(y@fw)<.93 else C[:3,1])@R(*r)@T(0,.0,0);
        fd=p.get("fl_" if q=="L" else "fr_")
        if fd is not None:
            wf=min(1.,max(0.,p["wl" if q=="L" else "wr"]));v=W[:3,:3]@np.asarray(fd[:3],float);v/=np.linalg.norm(v);n=W[:3,:3]@np.asarray(fd[3:6] if len(fd)>=6 else (0,0,1.),float);G=frame(a,-v,n);y0=B[:3,1]*(1-wf)+G[:3,1]*wf;z0=B[:3,2]*(1-wf)+G[:3,2]*wf;B=frame(a,y0,z0)
        B[:3,:3]*=p["scale"];kd=p["hl" if q=="L" else "hr"];M_[PI_["ha"+q+{"open":"","fist":"1","point":"2"}[kd]]]=B;M_[PI_["x"+q]]=B
    for q,sg in (("L",1),("R",-1)):
        B=A@T(sg*(hw*.5+.052),D["hh"]*.46,-.02);u=np.array([0,1.,0]);sway=p.get("sway",0.);b=np.eye(4);b[:3,:3]=(B[:3,:3]*.45+W[:3,:3]*.55);z=b[:3,2]/np.linalg.norm(b[:3,2]);y=b[:3,1]-z*(b[:3,1]@z);y/=np.linalg.norm(y);b[:3,:3]=np.c_[np.cross(y,z),y,z];b[:3,3]=B[:3,3];M_[PI_["br"+q]]=b@R(sway,0,sg*(6+2*np.sin(t*3.1+sg)))@S(p["scale"])
    for h in p["hide"]:
        for q in ([h] if h in PI_ else [k for k in PI_ if k.startswith(h)]):M_[PI_[q]]=ZERO
    return M_,dict(W=W,head=A,chest=C,hip=H,face=(A@np.array([0,D["hh"]*.36,D["hw"]*.5,1.]))[:3],hc=(A@np.array([0,D["hh"]*.42,0,1.]))[:3],handL=M_[PI_["xL"]],handR=M_[PI_["xR"]],foreL=M_[PI_["faL"]],foreR=M_[PI_["faR"]])
# ---------- готовые позы: функции времени → словарь
def ease(x):x=np.clip(x,0,1);return x*x*(3-2*x)
def seg(t,a,b):return ease((t-a)/max(b-a,1e-6))
def back(x,k=1.6):x=np.clip(x,0,1)-1;return 1+(k+1)*x**3+k*x*x
def mix(P,Q,w):
    """смешать две позы"""
    o=dict(P)
    for k in set(P)|set(Q):
        a,b=P.get(k,DEF.get(k)),Q.get(k,DEF.get(k))
        if k in("look","sl","sr","hl","hr","hide","pl","prr","fl_","fr_") or a is None or b is None or isinstance(a,str) or isinstance(b,str):o[k]=b if (w>.5 or a is None) else a
        else:
            a,b=np.asarray(a,float),np.asarray(b,float)
            if a.ndim and len(a)!=len(b):n=max(len(a),len(b));a=np.r_[a,np.zeros(n-len(a))];b=np.r_[b,np.zeros(n-len(b))]
            v=a+(b-a)*w;o[k]=float(v) if v.ndim==0 else v
    return o
def stand(t,k=0.,seed=0.):
    a=np.sin(t*1.3+seed);return dict(hx=.006*a,pr=.6*a,cr=-.5*a,cp=1.5,al=(5+1.5*a,9,16),ar=(5-1.5*a,9,16),np=0,nw=1.5*np.sin(t*.7+seed*2),nr=1.2*np.sin(t*.9+seed))
def walk(D,t,sp=1.0,run=0.,ph=0.,arms=1.,step=None):
    """цикл шага; фаза по пройденному пути — ноги не скользят. sp — м/с (может быть 0)"""
    L=(D["thi"]+D["shi"]);st=step or L*(1.05+1.0*run);f=sp/(2*st);p=2*PI*(t*f)+ph;o={}
    def foot(q):
        u=(q/(2*PI))%1.;d=.62-.20*run
        if u<d:z=st*(.5-u/d)*2*.5*(d*2)*.8;return z,0.,0.
        v=(u-d)/(1-d);z=st*(-.5+v)*(d*2)*.8;h=np.sin(v*PI)*(.10+.17*run)*L*1.6;return z,h,(38*(1-v)-16*v)*np.sin(v*PI)*(.8+.5*run)
    zl,hl,pl=foot(p);zr,hr,pr=foot(p+PI);bob=np.abs(np.sin(p))*(.022+.03*run)*L*1.6;c=np.cos(p);o.update(fl=(0,hl,zl,pl,0),fr=(0,hr,zr,pr,0),hy=.035*L+.05*run*L-bob+.02*L,pw=-6*c*(1+run*.6),cw=11*c*(1+run*.5),pp=2+6*run,cp=3+9*run,pr=2.5*np.sin(p),cr=-3*np.sin(p),np=-3-9*run,nr=1.5*np.sin(p),nw=-3*c,sway=-14*run+6*np.sin(2*p))
    A=(26+20*run)*arms;o.update(al=(-A*c*1.,9+4*run,18+62*run),ar=(A*c,9+4*run,18+62*run));o["hl"]=o["hr"]="fist" if run>.5 else "open";return o
def crouch(t,seed=0.,k=1.):
    """сидят у стены, колени к груди"""
    a=np.sin(t*2.2+seed);return dict(hy=.0,pp=-6,cp=22+1.*a,fl=(-.01,0,.16),fr=(.01,0,.16),al=(38,6,38),ar=(38,6,38),np=-10,nw=2*np.sin(t*.8+seed),_sit=1.)
def sit_floor(D,t,seed=0.):
    o=crouch(t,seed);o["hy"]=D["hip"]-D["leg"]*1.15-.03;o["hz"]=-.10;o["fl"]=(.0,0,D["thi"]*.85);o["fr"]=(.0,0,D["thi"]*.85);return o
def sit_seat(D,t,seat,seed=0.,out=.0):
    """сидит на ступеньке или стуле высотой seat"""
    a=np.sin(t*1.9+seed);return dict(hy=D["hip"]-seat-D["leg"]*.9,hz=0,pp=-3,cp=6+a,fl=(out,0,D["thi"]*.95),fr=(-out,0,D["thi"]*.95),al=(30,5,45),ar=(30,5,45),np=2,nw=1.5*np.sin(t*.8+seed))
