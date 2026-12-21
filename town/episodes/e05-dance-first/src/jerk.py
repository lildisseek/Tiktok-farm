"""рывки: скачки ускорения кистей/головы и повороты костей больше 40° за кадр"""
import pickle,sys,numpy as np
def load(p): return pickle.load(open(p,"rb"))["shots"]
A,B=load("v1/ep.pkl"),load("ep.pkl")
def stat(po):
    r={}
    for b in po[0]:
        R=np.array([p[b][1] for p in po]);a=np.degrees(np.arccos(np.clip((np.einsum('ijk,ijk->i',R[1:],R[:-1])-1)/2,-1,1)));r[b]=a
    return r
for x,y in zip(A,B):
    for a,b in zip(x["actors"],y["actors"]):
        if len(a["poses"])<4:continue
        sa,sb=stat(a["poses"]),stat(b["poses"]);out=[]
        for k,v in sb.items():
            i=int(v.argmax());o=sa.get(k);lim=62 if k.startswith("hd") else 48
            if v[i]>lim and (o is None or v[i]>1.25*o.max()):out.append(f"{k}@{y['f0']+i}:{v[i]:.0f}°(было {o.max() if o is not None else 0:.0f})")
        if out:print(f"{y['name']:18s}{b['who']:8s}"," ".join(out))
# общая «пластика»: амплитуда растяжения корпуса и запаздывание кистей
for y in B:
    if y.get("clip"):
        p=y["actors"][-1]["poses"];q=np.array([z["chest"][2] for z in p]);h=[np.degrees(np.arccos(np.clip((np.trace(z["faR"][1].T@z["hdR"][1])-1)/2,-1,1))) for z in p]
        print(f"{y['name']:18s} корпус {q.min():.2f}–{q.max():.2f}  кисть до {max(h):.0f}°")
