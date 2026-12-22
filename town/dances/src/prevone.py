"""prevone.py id [n] — перенос на скин и лист «человек / наш»; параметры из opts.json"""
import sys,os,pickle,json,subprocess,shutil;sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/bisou")
from clips import C
import numpy as np,rigmap as r,dims
k=sys.argv[1];n=int(sys.argv[2]) if len(sys.argv)>2 else 16
O=json.load(open("opts.json")) if os.path.exists("opts.json") else {}
o=dict(O.get(k,{}));f=f"hum/{k}_3d.npz";H=r.load(f);a,b=o.pop("t0",0.),o.pop("t1",float(H["T"][-1]))
if len(sys.argv)>4:a,b=float(sys.argv[3]),float(sys.argv[4])
N=int(round((b-a)*30));ids=np.linspace(0,N-1,n).astype(int)
z=np.load(f"hum/{k}.npz");K=z["K"][:,:17];W,Hh=z["wh"];x0,x1=np.percentile(K[...,0],1),np.percentile(K[...,0],99);y0,y1=np.percentile(K[...,1],.5),np.percentile(K[...,1],99.5);cx,cy=(x0+x1)/2,(y0+y1)/2;h=max((y1-y0)*1.18,(x1-x0)*1.15*210/118);w=h*118/210;q=lambda v,m:int(min(max(v,0),m))
cr=f"{q(cx-w/2,W)},{q(cy-h/2,Hh)},{q(cx+w/2,W)},{q(cy+h/2,Hh)}";o.setdefault("trend",1.) if k in open("dep.txt").read().split() else None
P=dict(who="hero",D=dims.D_H,poses=r.clip(H,dims.D_H,a,b,**o),dist=15.5,cz=3.1,pick=[int(i)+1 for i in ids]);t=f"/tmp/pv_{k}";shutil.rmtree(t,ignore_errors=True);pickle.dump(P,open(t+".pkl","wb"))
subprocess.run(["bl","-b","--factory-startup","--python-exit-code","1","-P","/home/claude/town/tclip.py","--",t+".pkl","wb","236","420",t],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
v=f"v/b{C[k][0]:03d}.mp4"
print(k,subprocess.run([sys.executable,"/home/claude/town/strip.py",v,f,t,str(a),str(b),str(n),f"prev/{k}.jpg",cr],capture_output=True,text=True).stdout.strip(),round(b-a,1),"с",flush=True);shutil.rmtree(t,ignore_errors=True)
