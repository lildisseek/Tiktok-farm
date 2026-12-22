"""рывки: кость повернулась больше порога за кадр и соседние кадры этого не подхватывают; скачки положения кистей/таза/героя"""
import pickle,numpy as np
S=pickle.load(open("ep.pkl","rb"))["shots"];bad=0
for y in S:
    for b in y["actors"]:
        po=b["poses"];n=len(po);out=[]
        if n<5:continue
        for k in po[0]:
            R=np.array([p[k][1] for p in po]);a=np.degrees(np.arccos(np.clip((np.einsum('ijk,ijk->i',R[1:],R[:-1])-1)/2,-1,1)));i=int(a.argmax());lim=62 if k[:2]=="hd" else 45
            nb=max(a[i-1] if i else 0,a[i+1] if i+1<len(a) else 0)
            if a[i]>lim and a[i]>1.9*nb:out.append(f"{k}@{y['f0']+i}:{a[i]:.0f}°(рядом {nb:.0f})")
            P=np.array([p[k][0] for p in po]);v=np.linalg.norm(np.diff(P,axis=0),axis=1);acc=np.linalg.norm(np.diff(P,2,axis=0),axis=1);j=int(acc.argmax())
            if acc[j]>.55 and acc[j]>3*np.median(acc)+.35:out.append(f"{k}@{y['f0']+j}: рывок {acc[j]:.2f}")
        L=np.array(b["loc"]);acc=np.linalg.norm(np.diff(L,2,axis=0),axis=1)/b["sc"] if n>2 else np.zeros(1)
        if acc.max()>.6:out.append(f"место@{y['f0']+int(acc.argmax())}: рывок {acc.max():.2f}")
        if out:bad+=1;print(f"{y['name']:22s}{b['who']:8s}"," | ".join(out[:7]))
print("планов с замечаниями:",bad)
