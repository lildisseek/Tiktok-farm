"""2D+глубина → согласованный 3D-скелет: постоянные длины костей, стопы на полу, плавность. python3 fit3d.py вход.npz выход.npz [--speed 0.75]"""
import sys,numpy as np,torch
sys.path.insert(0,"/home/claude/town")
torch.set_num_threads(2)
NM=["nose","leye","reye","lear","rear","lsh","rsh","lel","rel","lwr","rwr","lhip","rhip","lkn","rkn","lan","ran","ltoe","rtoe","lheel","rheel","lpalm","rpalm"]
IX={n:i for i,n in enumerate(NM)}
def pick(K):
    P=np.zeros((len(K),len(NM),4),np.float32)
    P[:,:17]=K[:,:17];P[:,17]=K[:,[17,18]].mean(1);P[:,18]=K[:,[20,21]].mean(1);P[:,19]=K[:,19];P[:,20]=K[:,22];P[:,21]=K[:,[96,100,104]].mean(1);P[:,22]=K[:,[117,121,125]].mean(1);return P
B=[("lsh","lel",.29),("rsh","rel",.29),("lel","lwr",.255),("rel","rwr",.255),("lwr","lpalm",.09),("rwr","rpalm",.09),("lhip","lkn",.42),("rhip","rkn",.42),("lkn","lan",.41),("rkn","ran",.41),("lan","ltoe",.17),("ran","rtoe",.17),("lan","lheel",.075),("ran","rheel",.075),("ltoe","lheel",.22),("rtoe","rheel",.22),
 ("lsh","rsh",.36),("lhip","rhip",.23),("lsh","lhip",.50),("rsh","rhip",.50),("lsh","rhip",.58),("rsh","lhip",.58),("lear","rear",.15),("nose","lear",.13),("nose","rear",.13),("leye","reye",.065),("nose","leye",.05),("nose","reye",.05),("lear","leye",.10),("rear","reye",.10)]
SYM=[(0,1),(2,3),(4,5),(6,7),(8,9),(10,11),(12,13),(14,15),(18,19),(20,21),(23,24),(26,27),(28,29)]
def fit(inp,out,speed=1.,f_k=.85,it=900,verbose=True,depth=False):
    d=np.load(inp);K,T=d["K"],d["T"];W,H=d["wh"];P=pick(K);n=len(P);J=len(NM)
    k2=torch.tensor(P[:,:,:2]);sc=torch.tensor(P[:,:,3]).clamp(.02,1);zp=torch.tensor(P[:,:,2]);f=f_k*float(H);c=torch.tensor([W/2,H/2],dtype=torch.float32)
    hp=np.linalg.norm(P[:,[5,6],:2].mean(1)-P[:,[11,12],:2].mean(1),axis=1);px=np.percentile(hp,80)/.50;Z0=f/px     # пикселей на метр, расстояние до камеры
    zc=zp-(zp[:,11]+zp[:,12])[:,None]/2
    Zt=np.full(n,Z0);pit0=0.;Gm=None
    if depth:        # человек ходит к камере и от неё: глубина каждого кадра — по видимой длине костей, наклон — по следу стоп
        from scipy.ndimage import gaussian_filter1d as gf0,percentile_filter as pf
        bb=[q for q in B if q[2]>=.23 and q[0] not in("nose","lear")];ra=np.stack([np.linalg.norm(P[:,IX[q[0]],:2]-P[:,IX[q[1]],:2],axis=1)/q[2]*np.where(np.minimum(P[:,IX[q[0]],3],P[:,IX[q[1]],3])>.35,1,np.nan) for q in bb],1)
        pt=np.nanpercentile(ra,86,axis=1);g_=np.isfinite(pt);pt=np.interp(np.arange(n),np.arange(n)[g_],pt[g_]);pt=gf0(pf(pt,80,size=9,mode="nearest"),3.,mode="nearest");Zt=f/pt;px=float(np.percentile(pt,60));Z0=f/px
        fy=np.maximum(P[:,[17,19],1].max(1),P[:,[18,20],1].max(1));Yf=(fy-H/2)/f*Zt;ok=fy>np.percentile(fy,8);A_=np.stack([Zt[ok]-Z0,np.ones(ok.sum())],1);w_=np.ones(ok.sum())
        for _ in range(12):q_=np.linalg.lstsq(A_*w_[:,None],Yf[ok]*w_,rcond=None)[0];w_=1/np.sqrt(1+((A_@q_-Yf[ok])/.04)**2)
        pit0=float(np.arctan(q_[0]));Gm=float(q_[1]*np.cos(pit0));print("глубина от %.2f до %.2f м, наклон по следу стоп %.1f°"%(Zt.min(),Zt.max(),np.degrees(pit0)))
    Zt_=torch.tensor(Zt,dtype=torch.float32)[:,None]
    X=torch.zeros(n,J,3);X[:,:,2]=Zt_+zc*.8;X[:,:,:2]=(k2-c)/f*X[:,:,2:3];X.requires_grad_(True)
    L=torch.tensor([b[2] for b in B]).log().requires_grad_(True);a=torch.tensor([IX[b[0]] for b in B]);b_=torch.tensor([IX[b[1]] for b in B]);L0=torch.tensor([b[2] for b in B]);pit=torch.full((1,),pit0,requires_grad=True);G=torch.zeros(1,requires_grad=True)
    fps=(n-1)/(T[-1]-T[0]);sp=lambda i:np.linalg.norm(np.gradient(P[:,i,:2],axis=0),axis=1)*fps/px          # м/с в кадре
    from scipy.ndimage import gaussian_filter1d as gf
    con=np.stack([1/(1+np.exp((gf(np.minimum(sp(i),sp(j)),1.2)-.32)/.07)) for i,j in((15,17),(16,18))],1)
    # опора — только если стопа внизу кадра
    lo=np.stack([P[:,[15,17,19],1].max(1),P[:,[16,18,20],1].max(1)],1);gr=np.percentile(lo,85,axis=0).mean();con*=1/(1+np.exp((gr-lo-.10*px)/(.03*px)));con=torch.tensor(con,dtype=torch.float32)
    if depth:lo=None;con=con_=None;fl=Yf*np.cos(pit0)-(Zt-Z0)*np.sin(pit0);con=np.stack([1/(1+np.exp((gf(np.minimum(sp(i),sp(j)),1.2)*px/pt-.32)/.07)) for i,j in((15,17),(16,18))],1);hh_=np.stack([(P[:,q,1].max(1)-H/2)/f*Zt*np.cos(pit0)-(Zt-Z0)*np.sin(pit0) for q in([15,17,19],[16,18,20])],1);con*=1/(1+np.exp((Gm-hh_-.12)/.035));con=torch.tensor(con,dtype=torch.float32)
    with torch.no_grad():G[:]=Gm if depth else float(np.median((P[:,[17,18],1]-H/2)/f*Z0))
    opt=torch.optim.Adam([{"params":[X],"lr":.02},{"params":[L],"lr":.004},{"params":[pit,G],"lr":.004}]);wj=torch.ones(J);wj[[9,10,21,22]]=.9;wj[[17,18,19,20]]=.8
    sg=.012*px/1.0;lam=torch.ones(J);lam[[9,10,21,22,15,16,17,18]]=.35;lam[[0,1,2,3,4]]=.8
    for i in range(it):
        opt.zero_grad();Z=X[:,:,2].clamp(min=.5);pr=X[:,:,:2]/Z[:,:,None]*f+c;e=((pr-k2)**2).sum(-1)/sg**2;l2=(sc*wj*(e/(1+e/9))).mean()
        v=X[:,a]-X[:,b_];l=(v**2).sum(-1).clamp(min=1e-8).sqrt();LL=L.exp();lb=(((l-LL)/.010)**2);lb=(lb/(1+lb/40)).mean();lp=((L-L0.log())/.10).pow(2).mean();ls=sum((L[p]-L[q])**2 for p,q in SYM)*2000/len(SYM)
        z0=(X[:,11,2]+X[:,12,2])/2;dz=(X[:,:,2]-z0[:,None]-zc)/.10;lz=(sc*(dz**2/(1+dz**2/6))).mean()
        ac=X[2:]-2*X[1:-1]+X[:-2];s=fps/30;la=((ac[:,:,:2]**2).sum(-1)*lam*900*s**4).mean()+((ac[:,:,2]**2)*lam*5200*s**4).mean()
        # пол: мировая высота = поворот камеры на pit
        y=X[:,:,1]*torch.cos(pit)-(X[:,:,2]-Z0)*torch.sin(pit);lg=0
        for q,(t_,h_) in enumerate(((17,19),(18,20))):
            lg=lg+(con[:,q]*(((y[:,t_]-G)/.02)**2+((y[:,h_]-G)/.02)**2)).mean();vf=(X[1:,[t_,h_]]-X[:-1,[t_,h_]])/.006;lg=lg+.5*((con[1:,q]*con[:-1,q])[:,None,None]*vf**2).mean()
        low=torch.relu(y[:,[17,18,19,20]]-G-.01)/.02;lg=lg+(low**2).mean()
        # колени вперёд, локти не выгибаются
        loss=l2+1.2*lb+.6*lp+ls+.55*lz+la+.35*lg+((pit-pit0)/.12)**2*.05;loss.backward();opt.step()
        if i==int(it*.7):
            for q in opt.param_groups:q["lr"]*=.25
        if verbose and i in(0,it//2,it-1):print(i,"2d",round(float(l2),2),"кости",round(float(lb),2),"z",round(float(lz),2),"плавн",round(float(la),3),"пол",round(float(lg),3))
    with torch.no_grad():
        cp,sp_=torch.cos(pit),torch.sin(pit);yy=X[:,:,1]*cp-(X[:,:,2]-Z0)*sp_;zz=X[:,:,1]*sp_+(X[:,:,2]-Z0)*cp;Wd=torch.stack([X[:,:,0],zz,-(yy-G)],-1).numpy();pr=(X[:,:,:2]/X[:,:,2:3]*f+c).numpy()
    er=np.linalg.norm(pr-P[:,:,:2],axis=-1)[:,5:17]/px*100
    print(out,"кадров",n,"к/с",round(fps,1),"ошибка в кадре: медиана",round(float(np.median(er)),1),"см, 95% —",round(float(np.percentile(er,95)),1),"см; наклон камеры",round(float(np.degrees(pit.detach())[0]),1),"°")
    import rigmap as r,headpose as hh
    g=lambda k:Wd[:,IX[k]];Rc=r.smoothR(r.frame(g("lsh")-g("rsh"),r.nrm((g("lsh")+g("rsh"))/2-(g("lhip")+g("rhip"))/2)),.8);RH,ok,eh=hh.head(K,(W,H),Rc,f_k);print("голова: доверие",round(float(ok.mean())*100),"% кадров, ошибка",round(float(np.median(eh)),1),"%")
    np.savez_compressed(out,RH=RH,X=Wd,T=(T-T[0])*speed,T0=T[0],speed=speed,L=np.exp(L.detach().numpy()),con=con.numpy(),names=NM,proj=pr)
if __name__=="__main__":
    a=[q for q in sys.argv[1:]];s=1.
    if "--speed" in a:i=a.index("--speed");s=float(a[i+1]);del a[i:i+2]
    dp="--depth" in a;a=[q for q in a if q!="--depth"]
    fit(a[0],a[1],s,depth=dp)
