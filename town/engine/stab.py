"""Убрать движение камеры из снятых точек: python3 stab.py видео поза.npz выход.npz
Между соседними кадрами по фону (человек закрыт маской) находится сдвиг, поворот и масштаб; точки всех кадров переводятся в систему опорного кадра.
Нужно для съёмки с рук и проводок: иначе fit3d принимает движение камеры за движение танцора."""
import sys,cv2,numpy as np
from scipy.ndimage import gaussian_filter1d as gf
def track(video,T,K,S=.5):
    c=cv2.VideoCapture(video);G=[];i=0;A=[np.eye(3)];ok=[1];pg=None
    while i<len(T) and c.grab():
        t=c.get(cv2.CAP_PROP_POS_MSEC)/1000
        if t<T[i]-1e-3:continue
        g=cv2.resize(cv2.cvtColor(c.retrieve()[1],cv2.COLOR_BGR2GRAY),None,fx=S,fy=S,interpolation=cv2.INTER_AREA);h,w=g.shape
        m=np.full((h,w),255,np.uint8)
        for q in (max(i-1,0),i):                     # закрываем человека (с запасом) в обоих кадрах
            p=K[q][:23][K[q][:23,3]>.2,:2]*S
            if len(p):x0,y0=p.min(0);x1,y1=p.max(0);d=.12*(y1-y0);cv2.rectangle(m,(int(x0-d),int(y0-d)),(int(x1+d),int(y1+d*.6)),0,-1)
        if pg is not None:
            M=np.eye(3);good=0;p0=cv2.goodFeaturesToTrack(pg,500,.008,7,mask=m)
            if p0 is not None and len(p0)>=12:
                p1,st,_=cv2.calcOpticalFlowPyrLK(pg,g,p0,None,winSize=(21,21),maxLevel=4);pb,s2,_=cv2.calcOpticalFlowPyrLK(g,pg,p1,None,winSize=(21,21),maxLevel=4)
                f=(st[:,0]==1)&(s2[:,0]==1)&(np.abs(pb-p0).reshape(-1,2).max(1)<1.)
                if f.sum()>=10:
                    a,inl=cv2.estimateAffinePartial2D(p0[f],p1[f],method=cv2.RANSAC,ransacReprojThreshold=1.2,maxIters=3000)
                    if a is not None and inl.sum()>=8 and .8<np.hypot(a[0,0],a[1,0])<1.25:M[:2]=a;M[:2,2]/=S;good=inl.mean()
            A.append(M);ok.append(good)
        pg=g;i+=1
    return np.array(A),np.array(ok)
def main():
    v,p,o=sys.argv[1:4];z=np.load(p);K,T,wh=z["K"].copy(),z["T"],z["wh"];A,ok=track(v,T,K);n=len(T);A=A[:n]
    C=[np.eye(3)]
    for a in A[1:]:C.append(a@C[-1])                 # из кадра 0 в кадр i
    C=np.array(C);r=n//2;B=np.array([C[r]@np.linalg.inv(c) for c in C]) # из кадра i в опорный
    P=np.concatenate([K[:,:,:2],np.ones(K.shape[:2]+(1,))],2);Q=np.einsum("nij,nkj->nki",B,P);K[:,:,:2]=Q[:,:,:2]
    s=np.hypot(B[:,0,0],B[:,1,0]);np.savez_compressed(o,K=K.astype(np.float32),T=T,wh=wh,B=B)
    print(o,"увод %.0f/%.0f px, поворот до %.1f°, масштаб %.2f–%.2f, плохих кадров %d из %d"%(np.abs(B[:,0,2]).max(),np.abs(B[:,1,2]).max(),np.degrees(np.abs(np.arctan2(B[:,1,0],B[:,0,0]))).max(),s.min(),s.max(),(ok<.3).sum(),n))
main()
