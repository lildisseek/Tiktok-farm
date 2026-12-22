"""Поворот головы по точкам лица (PnP), устойчив к руке у лица. head(K,wh,Rc) → R в осях рига, маска доверия"""
import numpy as np,cv2
from scipy.ndimage import gaussian_filter1d as gf,median_filter as mf
MOD={30:(0,0,0),8:(0,-330,-65),36:(-225,170,-135),45:(225,170,-135),48:(-150,-150,-125),54:(150,-150,-125),27:(0,200,-90),33:(0,-60,-60),39:(-75,165,-120),42:(75,165,-120),21:(-70,265,-90),22:(70,265,-90),18:(-240,270,-160),25:(240,270,-160),51:(0,-110,-40),57:(0,-205,-55)}
EAR={3:(343,40,-460),4:(-343,40,-460)}
C=np.array([[1,0,0],[0,0,1],[0,-1,0.]]);M=np.array([[1,0,0],[0,0,1],[0,-1,0.]]).T
M=np.stack([np.array([1,0,0.]),np.array([0,0,-1.]),np.array([0,1,0.])],1)
def head(K,wh,Rc,f_k=.85,show=False):
    W,H=wh;f=f_k*H;cam=np.array([[f,0,W/2],[0,f,H/2],[0,0,1.]]);n=len(K);ids=list(MOD);O=np.array([MOD[i] for i in ids]+[EAR[i] for i in EAR],np.float64)*.21;R=np.tile(np.eye(3),(n,1,1));er=np.full(n,99.);pv=None
    for i in range(n):
        p=np.concatenate([K[i,[23+j for j in ids],:2],K[i,list(EAR),:2]]).astype(np.float64);s=np.concatenate([K[i,[23+j for j in ids],3],K[i,list(EAR),3]]);fw=np.linalg.norm(K[i,3,:2]-K[i,4,:2])+np.linalg.norm(K[i,23+27,:2]-K[i,23+8,:2])
        best=None
        for ini in([pv] if pv is not None else [])+[None]:
            ok,rv,tv=cv2.solvePnP(O,p,cam,None,flags=cv2.SOLVEPNP_SQPNP) if ini is None else cv2.solvePnP(O,p,cam,None,ini[0].copy(),ini[1].copy(),True,cv2.SOLVEPNP_ITERATIVE)
            if not ok or tv[2]<=0:continue
            w=np.ones(len(O))
            for _ in range(3):
                q=cv2.projectPoints(O,rv,tv,cam,None)[0][:,0];e=np.linalg.norm(q-p,axis=1);m=np.median(e)+1e-3;good=e<2.6*m
                if good.sum()<8:break
                rv,tv=cv2.solvePnPRefineLM(O[good],p[good],cam,None,rv,tv)
            q=cv2.projectPoints(O,rv,tv,cam,None)[0][:,0];e=np.median(np.linalg.norm(q-p,axis=1))/max(fw,1)*100
            if best is None or e<best[2]:best=(rv,tv,e)
        if best is None:continue
        pv=best[:2] if best[2]<9 else None;R[i]=C@cv2.Rodrigues(best[0])[0]@M;er[i]=best[2]
    # относительно корпуса, выбросы — вон
    import rigmap as r
    rel=np.array([r.rlog(Rc[i].T@R[i]) for i in range(n)]);lim=np.radians([62,62,88]);sc=K[:,[0,1,2],3].mean(1);ok=(np.abs(rel)<lim).all(1)&(er<9)&(sc>.30)
    med=mf(rel,(9,1),mode="nearest");ok&=np.abs(rel-med).max(1)<np.radians(24)
    if ok.sum()<4:return Rc.copy(),ok,er
    ix=np.arange(n);rel=np.stack([np.interp(ix,ix[ok],rel[ok,j]) for j in range(3)],1);rel=gf(rel,1.1,axis=0,mode="nearest")
    return np.array([Rc[i]@r.rexp(rel[i]) for i in range(n)]),ok,er
