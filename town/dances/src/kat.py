"""Каталог библиотеки: позы персонажей → pkl. python3 kat.py"""
import sys,os,pickle,json,numpy as np;sys.path.insert(0,"/home/claude/town")
import lib,rigmap as R,dims
from facelife import face_anim
from scipy.ndimage import gaussian_filter1d as gf
J=lib._j();O="/home/claude/dances/katalog/";WHO=["hero","cop","sister","courier","surgeon","local","gran"]
SONGS=[s for s,_ in sorted(J["songs"].items(),key=lambda q:-q[1]["views"])]
def window(k):
    d=lib.item(k);t0=d["best"][0];n=d["b"]-t0
    if n<4.2:t0=max(d["a"],d["b"]-5.8);n=d["b"]-t0
    return t0,min(5.8,n)
def actor(k,t0,dur,who,follow=True,seed=0,**kw):
    H=R.load(lib.npz(k));o=lib.opt(k);P=R.clip(H,dims.D_H,0,float(H["T"][-1]),**o);i0=int(round(t0*30));n=int(round(dur*30));P=P[max(0,i0):i0+n];P=P+[P[-1]]*(n-len(P))
    c=np.array([p["hips"][0][:2] for p in P]);c=gf(c,14,axis=0,mode="nearest") if follow else np.tile((c.min(0)+c.max(0))/2,(n,1));P=[{b:(np.asarray(v[0])-np.array([*c[i],0]),*v[1:]) for b,v in p.items()} for i,p in enumerate(P)]
    t=np.arange(n)/30;F=face_anim(dict(smile=.75,up=.45),P,t,17+seed*31,False,auto=True);return dict(who=who,D=dims.D_H,poses=P,face=F,**kw)
def main():
    idx=[]
    for i,s in enumerate(SONGS):
        ks=[k for k,d in J["dances"].items() if d["song"]==s];k=ks[0];t0,dur=window(k);n=int(round(dur*30));A=[]
        if s=="dudu":A=[actor("dudu",t0,dur,"hero",loc=(-1.75,0,0),sc=.82),actor("dudu_s",t0,dur,"sister",loc=(1.75,0,0),sc=.78,seed=3)]
        else:A=[actor(k,t0,dur,WHO[i%len(WHO)],seed=i)]
        pickle.dump(dict(actors=A,n=n,dist=17.6,cz=3.25),open(O+f"{i+1:02d}_{k}.pkl","wb"));d=lib.item(k);idx.append(dict(n=i+1,id=k,song=s,t0=round(t0,3),dur=n/30,frames=n,views=J["songs"][s]["views"],name=J["songs"][s]["name"],by=J["songs"][s]["by"],variants=len(ks),url=d["url"],clip=d["clip"]));print(i+1,k,round(t0,2),n,flush=True)
    # толпа: шесть разных вариантов одной песни в один такт
    t0,dur=5.316,5.8;C=[("toctoc","hero",(0,-2.2,0),0,1.),("toctoc_d","cop",(-2.9,-.2,0),6,1.),("toctoc_e","sister",(2.9,-.2,0),-6,.9),("toctoc_k","courier",(-5.4,2.6,0),10,1.),("toctoc_g","surgeon",(5.4,2.6,0),-10,1.),("toctoc_b","local",(0,3.2,0),0,1.05)];A=[]
    for q,(k,w,l,r,sc) in enumerate(C):A.append(actor(k,lib.same("toctoc",t0,k),dur,w,seed=q,loc=l,rz=r,sc=sc))
    n=int(round(dur*30));pickle.dump(dict(actors=A,n=n,dist=19.5,cz=4.1,tilt=.05),open(O+"99_tolpa.pkl","wb"));idx.append(dict(n=99,id="tolpa",song="toctoc",t0=t0,dur=n/30,frames=n,clip="b099"));json.dump(idx,open(O+"idx.json","w"),ensure_ascii=False,indent=1);print("кадров всего",sum(x["frames"] for x in idx))
main()
