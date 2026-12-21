import sys,pickle,numpy as np,subprocess,cv2,os,glob
import dances as d
CR=dict(surgeon=(0,200,1080,1712),body=(0,300,1080,1812),dog=(0,250,1080,1762),gran=(0,130,1080,1642),courier=(0,350,1080,1862),monster=(0,200,1080,1712),hero=(0,250,1080,1762))
DD=dict(dog=d.D_DOG,body=d.D_BIG,monster=d.D_MON)
os.makedirs("/tmp/td",exist_ok=True)
for n in sys.argv[1:]:
    for f in glob.glob(f"/tmp/td/{n}_*"): os.remove(f)
    a,b=d.SPAN[n];a0=0 if n=="monster" else a;T=np.arange(a0,b,1/30);D=DD.get(n,d.D_H);po=[d.solve(d.CLIPS[n](t),D) for t in T];st=max(1,len(T)//18);pick=list(range(0,len(T),st))[:20]
    pickle.dump(dict(D=D,fr=list(range(1,len(T)+1)),poses=po,pick=pick,who=n),open(f"/tmp/t_{n}.pkl","wb"))
    r=subprocess.run(f"bl -b --factory-startup --python-exit-code 1 -P test_dance.py -- {n}",shell=True,capture_output=True,text=True)
    if r.returncode: print(r.stdout[-1500:],r.stderr[-800:]);continue
    print([l for l in r.stdout.split("\n") if "verts" in l])
    cap=cv2.VideoCapture("ref/tt.mp4");x0,y0,x1,y1=CR[n];want={int(round(T[i]*1000)):i for i in pick};R=[];W=180;H=252;ts=[T[i] for i in pick];j=0
    while cap.grab() and j<len(ts):
        if cap.get(cv2.CAP_PROP_POS_MSEC)/1000>=ts[j]+.004: _,im=cap.retrieve();R.append(cv2.resize(im[y0:y1,x0:x1],(W,H),interpolation=cv2.INTER_AREA));j+=1
    O=[cv2.resize(cv2.imread(f"/tmp/td/{n}_{i:03d}.jpg"),(W,H)) for i in pick];rows=[]
    while len(R)%10: R.append(np.zeros((H,W,3),np.uint8));O.append(R[-1])
    for q in range(0,len(R),10): rows+=[np.hstack(R[q:q+10]),np.hstack(O[q:q+10])]
    cv2.imwrite(f"/tmp/cmp_{n}.jpg",np.vstack(rows),[1,80])
