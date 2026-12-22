import json,cv2,numpy as np,sys
import dances as d
CR=dict(surgeon=(0,200,1080,1712),body=(0,300,1080,1812),dog=(0,250,1080,1762),gran=(0,130,1080,1642),courier=(0,350,1080,1862),monster=(0,200,1080,1712),hero=(0,250,1080,1762))
E=json.load(open("ep.json"));W,H,N=118,165,16;rows=[]
A=cv2.VideoCapture("ref/tt.mp4");B=cv2.VideoCapture(sys.argv[1]);O={};R={};want={}
for s in E["shots"]:
    n=s["clip"]
    if not n:continue
    for i in np.linspace(1,s["n"]-2,N).astype(int):want.setdefault(n,[]).append((s["f0"]-1+int(i),d.SPAN[n][0]+i/30))
need=sorted({f for v in want.values() for f,_ in v});k=0
while B.grab():
    if k in need:
        _,im=B.retrieve();O[k]=cv2.resize(im[210:1722],(W,H),interpolation=cv2.INTER_AREA)
    k+=1
ts=sorted((t,n) for n,v in want.items() for _,t in v);j=0
while A.grab() and j<len(ts):
    p=A.get(cv2.CAP_PROP_POS_MSEC)/1000
    while j<len(ts) and p>=ts[j][0]-.017:
        _,im=A.retrieve();x0,y0,x1,y1=CR[ts[j][1]];R[ts[j]]=cv2.resize(im[y0:y1,x0:x1],(W,H),interpolation=cv2.INTER_AREA);j+=1
for n,v in want.items():rows+=[np.hstack([R[(t,n)] for _,t in v]),np.hstack([O[f] for f,_ in v]),np.full((5,W*N,3),255,np.uint8)]
cv2.imwrite("/tmp/cmpf.jpg",np.vstack(rows),[1,86]);print(np.vstack(rows).shape,list(want))
