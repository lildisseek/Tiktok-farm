"""Мимика: ключи выражений + жизнь (моргание, взгляд, рот и брови в такт телу)."""
import numpy as np,dances as d
KEYS=["blink","winkR","winkL","angry","sad","up","brR","brL","op","smile","grin","o","tongue","wide","squint","lookx","lookz","pup"]
def fx(*K,d_=.16):
    def g(t):
        cur={}
        for i,(a,e) in enumerate(K):
            if i==0:cur=dict(e);continue
            if t<a:break
            u=min(1,(t-a)/d_);w=1 if u>=1 else 1+2.2*(u-1)**3+1.2*(u-1)**2
            cur={k:cur.get(k,0)*(1-w)+e.get(k,0)*w for k in {*cur,*e}}
        return cur
    return g
def face_anim(f,po,t,seed,mo=False,fps=30,live=1.,auto=True):
    f=f or {};E=[f(x) if callable(f) else f for x in t];n=len(t);F={k:np.array([float(e.get(k,0)) for e in E]) for k in KEYS};rg=np.random.default_rng(seed)
    hz=np.array([p["head"][0][2] for p in po]);v=np.gradient(hz)*fps if n>2 else hz*0;b=np.clip(d.spring(v[:,None],hz=5,z=.5)[:,0]*(.14 if not mo else .25),-.5,.5)*live
    F["up"]+=np.clip(b,-.25,.5);F["op"]+=np.clip(-b,0,.35)*(F["op"]+F["smile"]+F["grin"]*.4>.3);F["squint"]+=np.clip(-b,0,.25)
    i=int(rg.integers(10,40))
    while i<n and auto:
        for j,k in enumerate((.55,1,1,.6,.2) if not mo else (.3,.7,1,1,1,.7,.3)):
            if i+j<n and F["winkL"][i+j]+F["winkR"][i+j]<.3:F["blink"][i+j]=max(F["blink"][i+j],k)
        i+=int(rg.integers(38,85))
    lx=np.zeros(n);lz=np.zeros(n);i=0
    while i<n:
        k=int(rg.integers(14,30));lx[i:i+k]=rg.uniform(-.45,.45);lz[i:i+k]=rg.uniform(-.25,.3);i+=k
    F["lookx"]+=np.convolve(np.pad(lx,2,mode="edge"),[.1,.25,.3,.25,.1],"valid")*live;F["lookz"]+=np.convolve(np.pad(lz,2,mode="edge"),[.1,.25,.3,.25,.1],"valid")*live
    q=np.clip(F["squint"],0,1)*(.45 if not mo else .48);lim=np.clip((1-q)/.93,0,1)          # моргание с прищуром не выворачивает глаз
    for k in("blink","winkL","winkR"):F[k]=np.minimum(F[k],lim)
    return {k:np.clip(x,-1 if k in("smile","lookx","lookz") else 0,1.1 if k in("lookx","lookz","blink","winkL","winkR") else 1.5) for k,x in F.items() if mo or k!="pup"}
