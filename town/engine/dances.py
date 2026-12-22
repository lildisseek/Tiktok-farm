"""Скелет и решатель поз: размеры персонажей, ключевые позы (track), IK, вторичное движение, перенос поз на другой рост."""
import json, numpy as np
from scipy.interpolate import PchipInterpolator,CubicSpline
from scipy.ndimage import gaussian_filter1d
V=np.array
DIM=dict(hipz=2.72,hipw=.5,th=1.24,sh=1.18,ank=.30,waist=.55,shx=1.10,shz=1.78,ua=1.0,fa=1.02,neck=2.1)
def dim(**k): d=dict(DIM); d.update(k); return d
D_H=dim(); D_DOG=dim(hipz=1.55,th=.68,sh=.60,ank=.27,hipw=.45,shz=1.7,neck=2.0); D_BIG=dim(shx=1.3,hipw=.62,ua=1.05,fa=1.1)
D_KID=dim(); D_MON0=dim(shx=1.15,ua=1.45,fa=1.4,hipz=2.85,th=1.32,sh=1.23,hipw=.55); D_MON=dim(src=D_MON0,shx=1.15,ua=1.72,fa=1.68,hipz=3.55,th=1.67,sh=1.58,hipw=.55,shz=2.12,neck=2.46,waist=.7)
CH=["hx","hy","hz","yaw","pit","rol","hyaw","hpit","hrol","ny","np","nr"]+[a+b for a in("R","L") for b in("x","y","z")]+[a+b for a in("r","l") for b in("x","y","z")]+["ko","Rex","Rey","Rez","Lex","Ley","Lez","ew"]
FEET={"rx","ry","rz","lx","ly","lz","ko","ew"}
BASE=dict(hx=0,hy=0,hz=0,yaw=0,pit=0,rol=0,hyaw=None,hpit=None,hrol=None,ny=0,np=0,nr=0,Rx=-1.45,Ry=-.1,Rz=2.57,Lx=1.45,Ly=-.1,Lz=2.57,rx=-.5,ry=0,rz=0,lx=.5,ly=0,lz=0,ko=.15,Rex=0,Rey=0,Rez=0,Lex=0,Ley=0,Lez=0,ew=0)
def track(keys,carry=True):
    """keys: [(t,{...})] → функция t→dict; hz — смещение таза, остальное — мир персонажа (x вправо на экране, y от камеры, z вверх)."""
    cur=dict(BASE); T=[];rows=[]
    for t,k in keys:
        if not carry: cur=dict(BASE)
        cur.update(k); r=dict(cur)
        if r["hyaw"] is None: r["hyaw"]=.55*r["yaw"]
        if r["hpit"] is None: r["hpit"]=.35*r["pit"]
        if r["hrol"] is None: r["hrol"]=-.25*r["rol"]
        T.append(t); rows.append([r[c] for c in CH])
    T=V(T,float); A=V(rows,float)
    if len(T)==1: return lambda t:dict(zip(CH,A[0]))
    P=PchipInterpolator(T,A,axis=0)
    if len(T)<3: return lambda t:dict(zip(CH,P(np.clip(t,T[0],T[-1]))))
    Q=CubicSpline(T,A,axis=0,bc_type='natural');mx=V([0 if c in FEET else .55 for c in CH]);lo,hi=A.min(0),A.max(0);pad=(hi-lo)*.14
    def f(t):
        t=np.clip(t,T[0],T[-1]);return dict(zip(CH,P(t)*(1-mx)+np.clip(Q(t),lo-pad,hi+pad)*mx))
    return f
# ================================================================ решатель
def rx(a):c,s=np.cos(a),np.sin(a);return V([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a):c,s=np.cos(a),np.sin(a);return V([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a):c,s=np.cos(a),np.sin(a);return V([[c,-s,0],[s,c,0],[0,0,1]])
def swing(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);c=a@b
    if c<-.9999: return rx(np.pi)
    v=np.cross(a,b);K=V([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
def ik(A,T,a,b,pole,st=1.22):
    d=T-A;L=np.linalg.norm(d)+1e-9;u=d/L;k=1.
    if L>(a+b)*.995: k=min(st,L/((a+b)*.995))
    a*=k;b*=k;L=min(L,(a+b)*.998);L=max(L,abs(a-b)+.12)
    x=(a*a-b*b+L*L)/(2*L);h=np.sqrt(max(0,a*a-x*x));p=pole-u*(pole@u);n=np.linalg.norm(p)
    p=p/n if n>1e-6 else V([1.,0,0]);E=A+u*x+p*h;return E,A+u*L,k
BONES=["hips","chest","head","uaR","faR","hdR","uaL","faL","hdL","thR","shR","ftR","thL","shL","ftL"]
def rest(D):
    z=D["hipz"];s=z+D["shz"];r={"hips":(0,0,z),"chest":(0,0,z+D["waist"]),"head":(0,0,z+D["neck"])}
    for n,x in(("R",-1),("L",1)):
        r["ua"+n]=(x*D["shx"],0,s);r["fa"+n]=(x*D["shx"],0,s-D["ua"]);r["hd"+n]=(x*D["shx"],0,s-D["ua"]-D["fa"]+.36);r["th"+n]=(x*D["hipw"],0,z);r["sh"+n]=(x*D["hipw"],0,z-D["th"]);r["ft"+n]=(x*D["hipw"],0,D["ank"])
    return r
def solve(p,D,sq=1.,hsq=1.,hr=(0,0,0),flop=None):
    d=np.radians;out={}
    Rh=rz(d(p["hyaw"]))@rx(d(p["hpit"]))@ry(d(p["hrol"]));Rc=rz(d(p["yaw"]))@rx(d(p["pit"]))@ry(d(p["rol"]))
    H=V([p["hx"],p["hy"],D["hipz"]+p["hz"]])
    # таз не выше, чем достают ноги
    heel={"r":0.,"l":0.};mid=(p["rx"]+p["lx"])/2;up_=p["pit"]<45
    for n,x in(("r",-1),("l",1)):
        if p[n+"z"]<.05:
            sh_=np.clip((p["hx"]-mid)*(-x)*1.1-.06,0,1) if up_ else 0
            a=V([p[n+"x"],p[n+"y"],D["ank"]]);j=H+Rh@V([x*D["hipw"],0,0]);L=np.linalg.norm(j-a);m=(D["th"]+D["sh"])
            heel[n]=float(np.clip(.26*sh_+max(0,L-m*.985)*.9,0,.34)) if up_ else 0.
            a=a+V([0,-.10*heel[n],heel[n]]);w=np.hypot(*(j-a)[:2]);m*=1.03
            H[2]=min(H[2],a[2]+np.sqrt(max(.04,m*m-w*w))-(j-H)[2])
    W=H+Rh@V([0,0,D["waist"]]);out["hips"]=(H,Rh,1);out["chest"]=(W,Rc,sq)
    N=W+Rc@V([0,0,(D["neck"]-D["waist"])*sq])
    out["head"]=(N,rz(d(hr[2]))@rx(d(hr[0]))@ry(d(hr[1]))@rz(d(p["yaw"]*.75+p["ny"]))@rx(d(p["pit"]*.45+p["np"]))@ry(d(p["rol"]*.4+p["nr"])),hsq)
    for n,x in(("R",-1),("L",1)):
        T=V([p[n+"x"],p[n+"y"],p[n+"z"]])
        S0=W+Rc@V([x*D["shx"]/np.sqrt(sq),0,(D["shz"]-D["waist"])*sq]);up=np.clip((T[2]-S0[2])/1.6,0,1)
        S=S0+Rc@V([-x*.12*up,0,.24*up])
        t=np.clip((T[2]-S[2]+.6)/1.6,0,1);pole=Rc@(V([x*.75,.55,-.75])*(1-t)+V([x*1.,.25,-.1])*t)
        if p["ew"]>.01:
            e=V([p[n+"ex"],p[n+"ey"],p[n+"ez"]])-S;pole=pole*(1-p["ew"])+e*p["ew"]*2
        E,Q,k=ik(S,T,D["ua"],D["fa"],pole)
        side=V([x,0,0.]);u=(E-S);f=(Q-E);uc=Rc.T@u
        Ru=Rc@swing(side,uc)@ry(d(-90*x));Rf=swing(u,f)@Ru
        out["ua"+n]=(S,Ru,k);out["fa"+n]=(E,Rf,k)
        fl=flop[n] if flop else (0,0);out["hd"+n]=(E+(Q-E)*(1-.36/D["fa"]),Rf@rx(fl[1])@ry(fl[0]),1)
        m=n.lower();j=H+Rh@V([x*D["hipw"],0,0]);lf=p[m+"z"];A=V([p[m+"x"],p[m+"y"]-.10*heel[m],D["ank"]+lf+heel[m]])
        ko=p["ko"];pole=Rh@V([x*ko,-1.,.15])
        E,Q,k=ik(j,A,D["th"],D["sh"],pole,1.12);dn=V([0,0,-1.])
        Rt=Rh@swing(dn,Rh.T@(E-j));Rs=swing(E-j,Q-E)@Rt
        fy=rz(d(p["hyaw"]*.8))@rz(x*min(.6,ko*.35))@rx(heel[m]/.62);w=np.clip(lf/.6,0,1)
        F=Rs if w>=1 else (lambda M:(lambda U,_,Vt:U@Vt)(*np.linalg.svd(M)))((1-w)*fy+w*Rs)
        out["th"+n]=(j,Rt,k);out["sh"+n]=(E,Rs,k);out["ft"+n]=(Q,F,1)
    return out
def spring(u,fps=30,hz=4.2,z=.42):
    """отставание с перелётом: пружина 2-го порядка, вход — «сила»"""
    w=2*np.pi*hz;x=np.zeros(u.shape[1:]);v=x.copy();o=np.empty_like(u);S_=8;dt=1/fps/S_;x=u[0]*0
    for i in range(len(u)):
        for _ in range(S_):v=v+dt*(w*w*(u[i]-x)-2*z*w*v);x=x+dt*v
        o[i]=x
    return o
def retarget(p,D):
    """поза, снятая под старый рост (D["src"]), переносится на новые пропорции: руки — от плеча, ноги — от таза"""
    D0=D["src"];rl=(D["th"]+D["sh"])/(D0["th"]+D0["sh"]);ra=(D["ua"]+D["fa"])/(D0["ua"]+D0["fa"]);q=dict(p)
    for c in("hz","rz","lz"):q[c]=p[c]*rl
    for c in("rx","lx","ry","ly"):q[c]=p[c]*1.12
    a,b=solve(p,D0),solve(q,D)
    for n in("R","L"):
        for pre in("","e"):
            o=V([p[n+pre+c] for c in"xyz"]);t=b["ua"+n][0]+(o-a["ua"+n][0])*ra
            if pre=="" or p["ew"]>.01:q[n+pre+"x"],q[n+pre+"y"],q[n+pre+"z"]=t
    return q
def solve_seq(fn,D,T,fps=30,big=1.):
    """последовательность поз с вторичным движением: таз ведёт, корпус и голова догоняют, кисти болтаются, корпус пружинит"""
    dt=1/fps;hipk=("hx","hy","hz","hyaw","hpit","hrol");P=[]
    for t in T:
        a=fn(t);b=fn(t+.022)
        for k in hipk:a[k]=b[k]
        P.append(retarget(a,D) if "src" in D else a)
    g=lambda k:V([p[k] for p in P]);G=lambda a:np.gradient(a,axis=0)*fps if len(a)>1 else a*0
    vx,vz=G(g("hx")+.02*g("rol")),G(g("hz"));vy=G(g("yaw"));vp=G(g("pit"))
    sq=1+np.clip(spring(np.clip(vz*.030,-.13,.13),hz=5,z=.5),-.13,.15);hs=1+np.clip(spring(np.clip(vz*.022,-.1,.1),hz=3.6,z=.4),-.10,.12)
    hr=np.stack([spring(np.clip(vz*2.2-vp*.05,-15,15)),spring(np.clip(-vx*3.6-G(g("rol"))*.06,-18,18)),spring(np.clip(-vy*.075,-22,22))],1)
    raw=[solve(p,D,sq[i],hs[i],hr[i]) for i,p in enumerate(P)];fl={}
    for n in("R","L"):
        X=V([r["hd"+n][0] for r in raw]);v=G(X);R=[r["fa"+n][1] for r in raw];loc=V([R[i].T@v[i] for i in range(len(X))])
        c=.052*big;fl[n]=spring(np.stack([np.clip(loc[:,0]*c,-.85,.85),np.clip(-loc[:,1]*c,-.85,.85)],1),hz=4.8,z=.38)
    out=[solve(p,D,sq[i],hs[i],hr[i],{n:fl[n][i] for n in fl}) for i,p in enumerate(P)]
    for n in("R","L"):
        for b in("ua"+n,"fa"+n,"th"+n,"sh"+n):
            old=[o[b][1] for o in out];new=untwist(old)
            for o,r0,r in zip(out,old,new):
                o[b]=(o[b][0],r,o[b][2])
                if b[:2]=="fa":h=o["hd"+n];o["hd"+n]=(h[0],r@r0.T@h[1],h[2])
    return out
def axang(a,t):
    x,y,z=a;c,s=np.cos(t),np.sin(t);K=V([[0,-z,y],[z,0,-x],[-y,x,0]]);return np.eye(3)+s*K+(1-c)*(K@K)
def untwist(R,sig=2.6):
    """скручивание кости вокруг своей оси — непрерывное и плавное; направление кости не меняется"""
    n=len(R)
    if n<4:return R
    ax=[r@V([0,0,-1.]) for r in R];Pt=[R[0]];ph=[0.]
    for i in range(1,n):
        T=swing(ax[i-1],ax[i])@Pt[-1];U,_,Vt=np.linalg.svd(T);T=U@Vt;Pt.append(T);M=R[i]@T.T
        ph.append(np.arctan2(np.dot(ax[i],V([M[2,1]-M[1,2],M[0,2]-M[2,0],M[1,0]-M[0,1]]))/2,(np.trace(M)-1)/2))
    ph=np.unwrap(ph);k=np.exp(-.5*(np.arange(-9,10)/sig)**2);k/=k.sum();q=np.convolve(np.pad(ph,9,mode="edge"),k,"valid")
    return [axang(ax[i],q[i])@Pt[i] for i in range(n)]
