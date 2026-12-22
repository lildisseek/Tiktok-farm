"""Перенос движения человека (fit3d) на блочный риг: таз, корпус, голова — по осям тела; руки — по близости к голове/корпусу; стопы — с опорой."""
import sys,numpy as np
sys.path.insert(0,"/home/claude/town")
from scipy.interpolate import CubicSpline,interp1d
from scipy.ndimage import gaussian_filter1d as gf
import dances as d
from dances import rx,ry,rz,swing,ik,untwist,spring,axang
V=np.array;NM=["nose","leye","reye","lear","rear","lsh","rsh","lel","rel","lwr","rwr","lhip","rhip","lkn","rkn","lan","ran","ltoe","rtoe","lheel","rheel","lpalm","rpalm"];I={n:i for i,n in enumerate(NM)}
def nrm(v):return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
def frame(x,z):
    x=nrm(x);z=nrm(z-(z*x).sum(-1,keepdims=True)*x);y=np.cross(z,x);return np.stack([x,y,z],-1)
def rlog(R):
    c=np.clip((np.trace(R)-1)/2,-1,1);a=np.arccos(c)
    if a<1e-5:return V([0,0,0.])
    return a/(2*np.sin(a))*V([R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]]) if a<np.pi-1e-3 else V([0,0,a])
def rexp(v):
    a=np.linalg.norm(v);return np.eye(3) if a<1e-8 else axang(v/a,a)
def split(R):
    yaw=np.unwrap([np.arctan2(r[1,0],r[0,0]) if abs(r[2,0])<.98 else 0 for r in R]);tilt=[rlog(rz(-y)@r) for y,r in zip(yaw,R)];return yaw,V(tilt)
def smoothR(R,s):
    M=gf(R.reshape(len(R),9),s,axis=0).reshape(-1,3,3);U,_,Vt=np.linalg.svd(M);return U@Vt
def swp(a,b,k,lim):
    """частичный поворот a→b"""
    v=rlog(swing(a,b));n=np.linalg.norm(v);m=min(n*k,lim);return rexp(v/n*m) if n>1e-6 else np.eye(3)
def swivel(S,T,pole,w,sig):
    """направление локтя/колена: угол вокруг линии сустав–цель, непрерывный и сглаженный; ненадёжные кадры (рука почти прямая) берутся из соседних"""
    n=len(S);u=nrm(T-S);pp=pole-(pole*u).sum(-1,keepdims=True)*u;m=np.linalg.norm(pp,axis=1)/(np.linalg.norm(pole,axis=1)+1e-9);w=np.clip(w,0,1)*np.clip((m-.12)/.35,0,1);e=nrm(pp);r=[e[int(w.argmax())]-0];k0=int(w.argmax());ref=np.zeros((n,3));ref[k0]=e[k0]
    for rg,st in((range(k0+1,n),-1),(range(k0-1,-1,-1),1)):
        for i in rg:
            q=swing(u[i+st],u[i])@ref[i+st];ref[i]=nrm(q-(q@u[i])*u[i])
    y=np.cross(u,ref);ph=np.arctan2((e*y).sum(1),(e*ref).sum(1));ok=np.where(w>.12)[0]
    if len(ok)<2:ok=np.arange(n)
    f=np.unwrap(ph[ok]);f=np.interp(np.arange(n),ok,f);ww=np.interp(np.arange(n),ok,w[ok])+.05;g_=gf(f*ww,sig,mode="nearest")/gf(ww,sig,mode="nearest")
    return np.cos(g_)[:,None]*ref+np.sin(g_)[:,None]*y
HB_HEAD=V([.085,.105,.125]);HB_CH=V([.175,.115,.24])            # полуразмеры человека, м
def load(f):
    z=np.load(f);return {k:z[k] for k in("X","T","con","L","RH") if k in z.files}
def clip(H,D,t0,t1,fps=30,amp=1.22,hx=1.2,face=0.,lock=True,head=None,squash=.8,arm=1.,sm=.55,t_pad=.25,yaw_fix=True,mirror=False,hi=0.,kick=1.,low=0.,legs=None,trend=0.,keep=0.):
    """H — load(); t0,t1 — секунды клипа; D — размеры рига. → список поз (как dances.solve)"""
    n=int(round((t1-t0)*fps));t=t0+np.arange(n)/fps;t=np.clip(t,H["T"][0],H["T"][-1]);X=CubicSpline(H["T"],gf(H["X"],sm,axis=0),axis=0)(t);con=np.clip(interp1d(H["T"],H["con"],axis=0)(t),0,1)
    if mirror:
        X=X.copy();X[:,:,0]*=-1;sw=[I[("r" if k[0]=="l" else "l")+k[1:]] if k!="nose" and k[0] in"lr" else I[k] for k in NM];X=X[:,sw];con=con[:,::-1]
    g=lambda k:X[:,I[k]];full=H["X"]
    if mirror:full=full*V([-1,1,1])
    Ms,Mh=(g("lsh")+g("rsh"))/2,(g("lhip")+g("rhip"))/2;u=nrm(Ms-Mh);legl=H["L"][6]+H["L"][8];sL=(D["th"]+D["sh"])/legl
    thd=nrm(((Mh-g("lkn"))+(Mh-g("rkn")))/2)
    Rc=smoothR(frame(g("lsh")-g("rsh"),u),.7);Rh=smoothR(frame(g("lhip")-g("rhip"),.72*u+.28*thd),1.3)
    fw=g("nose")-(g("lear")+g("rear"))/2;xh=nrm(g("lear")-g("rear"));yb=-nrm(fw-(fw*xh).sum(-1,keepdims=True)*xh);RH=smoothR(np.stack([xh,yb,np.cross(xh,yb)],-1),1.0)
    if "RH" in H:
        q=H["RH"].reshape(-1,9);RH=interp1d(H["T"],q,axis=0)(t).reshape(-1,3,3)
        if mirror:RH=RH*V([[1,-1,-1],[-1,1,1],[-1,1,1]])
        RH=smoothR(RH,.6)
    if head is not None:RH=Rc.copy()                # лица не видно (снято со спины): голова идёт за корпусом
    # усиление наклонов, поворот — только быстрая часть
    def boost(R,a,base=None):
        y,tl=split(R);ys=gf(y,14*fps/30,mode="nearest") if len(y)>8 else y;return y,ys,tl
    yc,ycs,tc=boost(Rc,amp);yh,yhs,tht=boost(Rh,amp);yH,yHs,tH=boost(RH,amp);f0=0.
    if yaw_fix:                       # перед — там, куда танцор смотрит дольше всего; полный оборот не сбивает
        wr=lambda q:(q+np.pi)%(2*np.pi)-np.pi;cand=wr(ycs[::max(1,len(ycs)//120)]);f0=float(cand[np.argmin([np.abs(wr(ycs-c)).sum() for c in cand])])
    med=np.median(tH[:,0]-tc[:,0]*.6)*.85*(1-keep);medc=np.median(tc[:,0])*.5*(1-keep)      # keep=1 — танец весь с наклоном (корпус откинут), постоянный наклон не вычитать
    Rc=[rz(ycs[i]-f0+(yc[i]-ycs[i])*amp)@rexp((tc[i]-V([medc,0,0]))*amp) for i in range(n)]
    Rh=[rz(yhs[i]-f0+(yh[i]-yhs[i])*min(amp,1.1))@rexp((tht[i]-V([medc*.6,0,0]))*V([.8,1,1])*amp) for i in range(n)]
    RHd=[rz(yHs[i]-f0+(yH[i]-yHs[i])*1.05)@rexp((tH[i]-V([med,0,0]))*V([.9,1.08,1])) for i in range(n)]
    Q0=rz(-f0);fh=(full[:,I["lhip"]]+full[:,I["rhip"]])/2;x0=np.median(fh[:,0]);y0=np.median(fh[:,1]);h0=np.percentile(fh[:,2],96);run=lambda y,p:np.interp(t,H["T"],gf([np.percentile(y[max(0,i-int(trend*30)):i+int(trend*30)+1],p) for i in range(len(y))],trend*12,mode="nearest"));h0=run(fh[:,2],92) if trend else h0;org=V([x0,y0,0.])
    X=(X-org)@Q0.T;g=lambda k:X[:,I[k]];Mh=(g("lhip")+g("rhip"))/2;Ms=(g("lsh")+g("rsh"))/2
    vz=np.gradient(Mh[:,2]*sL)*fps;sq=1+np.clip(spring(np.clip(vz*.022*squash,-.10,.10),fps=fps,hz=5,z=.5),-.10,.11);hsq=1+np.clip(spring(np.clip(vz*.018*squash,-.09,.09),fps=fps,hz=3.8,z=.42),-.09,.10)
    hz=(Mh[:,2]-h0)*sL*1.28-.04-low;hp=Mh[:,:2]*sL*V([hx,.9])
    # стопы
    foot={}
    for s,q in(("l",0),("r",1)):
        sd=1 if s=="l" else -1;an,to,he=g(s+"an"),g(s+"toe"),g(s+"heel");an_f=((full[:,I[s+"an"]]-org)@Q0.T);az0=run(an_f[:,2],12) if trend else np.percentile(an_f[:,2],12);lo_=np.minimum(full[:,I["lan"],2],full[:,I["ran"],2]);fl_=run(lo_,12) if trend else np.percentile(lo_,12);az0=np.where(az0>fl_+.05,fl_+.01,az0);c=gf(con[:,q],.8)      # нога поджата весь клип — пол берём по опорной
        dx=sd*(D["hipw"]-H["L"][11+0*q]*0-.112*sL*.9);yw=gf(np.unwrap([np.arctan2(r[1,0],r[0,0]) for r in Rh]),4*fps/30,mode="nearest")
        A=np.stack([an[:,0]*sL*hx+dx*np.cos(yw),an[:,1]*sL*.9+dx*np.sin(yw),np.maximum(0,an[:,2]-az0-.012)*sL],1)
        v=to-he;psi=np.unwrap(np.arctan2(v[:,0],-v[:,1]));psi=gf(psi,1.6*fps/30,mode="nearest");th=np.arcsin(np.clip(-v[:,2]/(np.linalg.norm(v,axis=1)+1e-6),-1,1));th0=np.median(th[c>.6]) if (c>.6).sum()>4 else 0;th=gf(th-th0,.8);w=np.clip((A[:,2]-.06)/.25,0,1);th=th*np.clip(w+ .15,0,1)
        if lock:
            on=c>.5;i=0
            while i<n:
                if on[i]:
                    j=i
                    while j<n and on[j]:j+=1
                    if j-i>=3:
                        m=np.median(A[i:j,:2],0);k=c[i:j,None]**.5;A[i:j,:2]=A[i:j,:2]*(1-k)+m*k;pm=np.median(psi[i:j]);psi[i:j]=psi[i:j]*(1-k[:,0])+pm*k[:,0]
                    i=j
                else:i+=1
            A[:,:2]=gf(A[:,:2],.9,axis=0)
        if legs=="plant":                # ступней в кадре не было: стоят на месте, таз качается над ними
            A[:,0]=sd*D["hipw"]*1.22;A[:,1]=0;A[:,2]=0;psi=psi*0+sd*.16;th=th*0;c=c*0+1
        if kick!=1:                      # размашистее удары ногой: дальше от таза и выше
            lf=np.clip(A[:,2:3]/.55,0,1);A=np.concatenate([hp+(A[:,:2]-hp)*(1+(kick-1)*lf),A[:,2:3]*(1+(kick-1)*lf)],1)
        foot[s]=(A,psi,th,c)
    out=[];arms=dict(R=[],L=[]);legs=dict(R=[],L=[]);hands=dict(R=[],L=[])
    for i in range(n):
        o={};R_h,R_c=Rh[i],Rc[i];Hp=V([hp[i,0],hp[i,1],D["hipz"]+hz[i]]);F={}
        for s in"lr":
            A,psi,th,c=foot[s];M=rz(psi[i])@rx(th[i]);cr=V([[a,b,e] for a in(-.45,.45) for b in(-.72,.50) for e in(-.30,)])@M.T;lift=A[i,2];z=-cr[:,2].min()+max(0,lift-max(0,.62*np.sin(max(0,th[i])))*.55);F[s]=(V([A[i,0],A[i,1],z]),M,lift)
        for s,sd in(("r",-1),("l",1)):
            a,_,lift=F[s]
            if lift<.10:
                j=Hp+R_h@V([sd*D["hipw"],0,0]);m=(D["th"]+D["sh"])*1.035;w=np.hypot(*(j-a)[:2]);Hp[2]=min(Hp[2],a[2]+np.sqrt(max(.04,m*m-w*w))-(j-Hp)[2])
        W=Hp+R_h@V([0,0,D["waist"]]);o["hips"]=(Hp,R_h,1);o["chest"]=(W,R_c,sq[i]);N=W+R_c@V([0,0,(D["neck"]-D["waist"])*sq[i]]);o["head"]=(N,RHd[i],hsq[i])
        # человеческие рамки для кистей
        hc=(X[i,I["lear"]]+X[i,I["rear"]])/2;hc=hc+(X[i,I["nose"]]-hc)*.18;Hh=Q0@RH[i];Ch=Q0@frame((X[i,I["lsh"]]-X[i,I["rsh"]])@Q0,(Ms[i]-Mh[i])@Q0);cc=Ms[i]+(Mh[i]-Ms[i])*.42
        rh_c=N+RHd[i]@V([0,-.02,.60*hsq[i]]);rh_b=V([.68,.66,.66]);rc_c=W+R_c@V([0,0,.62*sq[i]]);rc_b=V([1.02,.56,1.05])
        for n_,sd in(("R",-1),("L",1)):
            s=n_.lower();sh,el,wr,pa=X[i,I[s+"sh"]],X[i,I[s+"el"]],X[i,I[s+"wr"]],X[i,I[s+"palm"]];ph=wr+(pa-wr)*.6
            S0=W+R_c@V([sd*D["shx"]/np.sqrt(sq[i]),0,(D["shz"]-D["waist"])*sq[i]]);la=H["L"][0]+H["L"][2]+.054;ka=(D["ua"]+D["fa"])/la*arm;rel=(ph-sh)
            up=np.clip((rel[2]*ka)/1.6+.1,0,1);S=S0+R_c@V([-sd*.12*up,0,.24*up])
            dl=(R_c@Ch.T);dl=rexp(rlog(dl));Ts=S+dl@(rel*ka)
            uh=Hh.T@(ph-hc)/HB_HEAD;uc=Ch.T@(ph-cc)/HB_CH;Th=rh_c+RHd[i]@(uh*rh_b);Tc=rc_c+R_c@(uc*rc_b)
            wh=1/(np.linalg.norm(uh)**4+.05);wc=.55/(np.linalg.norm(uc)**4+.05);ws=1/2.1**4;T=(wh*Th+wc*Tc+ws*Ts)/(wh+wc+ws)
            if hi:T=T+V([0,0,hi*(D["ua"]+D["fa"])*float(np.clip((ph[2]-X[i,I["nose"]][2]+.06)/.26,0,1))])      # руки выше головы — тянем вверх
            # не входить в голову и грудь
            for c_,R_,b_,m_ in(((rh_c,RHd[i],V([.65,.64,.60]),.26),(rc_c,R_c,V([1.0,.51,1.0]),.24)) if D["ua"]<1.4 else ((rh_c+RHd[i]@V([0,-.1,.35]),RHd[i],V([.92,.82,.85]),.22),(rc_c,R_c,V([1.12,.98,1.25]),.22))):
                q=R_.T@(T-c_);e=b_+m_;z_=q/e;ro=(np.abs(z_)**4).sum()**.25
                if ro<1:
                    z_=z_+V([0,-.9*(1-ro),.0]);ro=max(1e-3,(np.abs(z_)**4).sum()**.25);T=c_+R_@(z_/ro*e)
            mid=(sh+ph)/2;pv=el-mid;bend=np.linalg.norm(pv);dn=R_c@V([sd*.6,.35,-.7]);pole=dl@nrm(pv)*np.clip((bend-.015)/.05,0,1)+dn*.25*(1-np.clip((bend-.015)/.05,0,1))
            arms[n_].append((S,T,pole,np.clip((bend-.02)/.07,0,1),R_c));fh_,hh=wr-el,pa-wr;hands[n_].append(swp(dl@nrm(fh_),dl@nrm(hh),.75,np.radians(48)))
            a,M,lift=F[s];j=Hp+R_h@V([sd*D["hipw"],0,0]);kn=X[i,I[s+"kn"]];hj=X[i,I[s+"hip"]];an=X[i,I[s+"an"]];pv=kn-(hj+an)/2;b=np.linalg.norm(pv);fwd=.5*(M@V([0,-1.,0]))+.5*(R_h@V([0,-1.,0]));wb=np.clip((b-.02)/.06,0,1);pole=nrm(pv)*wb+nrm(fwd)*(1.05-wb)
            if pole@fwd<0:pole=pole-1.3*(pole@nrm(fwd))*nrm(fwd)
            legs[n_].append((j,a,pole,wb,R_h,M))
        out.append(o)
    ks=fps/30
    for n_,sd in(("R",-1),("L",1)):
        S,T,P,w,Rb_=[V([a[k] for a in arms[n_]]) for k in range(5)]
        loc=np.einsum('nji,nj->ni',Rb_,T-S);loc=gf(loc,.55*ks,axis=0,mode="nearest");dm=.72*D["ua"];loc=loc+np.outer(np.exp(-1.2*(np.linalg.norm(loc,axis=1)/dm)**2)*dm,V([0,-1.,0]));T=S+np.einsum('nij,nj->ni',Rb_,loc);off=np.zeros((n,3));side=V([sd,0,0.])
        for _ in range(3):
            Tg=T-off;pl=swivel(S,Tg,P,w,1.7*ks);RF=[];RU=[];EE=[];QQ=[];KK=[]
            for i in range(n):
                E,Q,k=ik(S[i],Tg[i],D["ua"],D["fa"],pl[i],1.20);a_=E-S[i];Ru=Rb_[i]@swing(side,Rb_[i].T@a_)@ry(np.radians(-90*sd));RU.append(Ru);RF.append(swing(a_,Q-E)@Ru);EE.append(E);QQ.append(Q);KK.append(k)
            RU,RF=untwist(RU,2.6*ks),untwist(RF,2.6*ks);off=gf(V([r@V([sd*.20,0,0]) for r in RF]),1.2*ks,axis=0,mode="nearest")
        hl=smoothR(V([RF[i].T@hands[n_][i]@RF[i] for i in range(n)]),1.1*ks)
        for i,o in enumerate(out):o["ua"+n_]=(S[i],RU[i],KK[i]);o["fa"+n_]=(EE[i],RF[i],KK[i]);o["hd"+n_]=(EE[i]+(QQ[i]-EE[i])*(1-.36/D["fa"]),RF[i]@hl[i],1)
        J,A_,P,w=[V([a[k] for a in legs[n_]]) for k in range(4)];pl=swivel(J,A_,P,.35+.65*w,1.5*ks);RT=[];RS=[];EE=[];QQ=[];KK=[];dn=V([0,0,-1.])
        for i in range(n):
            E,Q,k=ik(J[i],A_[i],D["th"],D["sh"],pl[i],1.12);R_h=legs[n_][i][4];Rt=R_h@swing(dn,R_h.T@(E-J[i]));RT.append(Rt);RS.append(swing(E-J[i],Q-E)@Rt);EE.append(E);QQ.append(Q);KK.append(k)
        RT,RS=untwist(RT,2.6*ks),untwist(RS,2.6*ks)
        for i,o in enumerate(out):o["th"+n_]=(J[i],RT[i],KK[i]);o["sh"+n_]=(EE[i],RS[i],KK[i]);o["ft"+n_]=(QQ[i],legs[n_][i][5],1)
    return out
