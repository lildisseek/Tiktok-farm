import numpy as np,subprocess,sys
def rd(p,a=None,b=None,sr=16000):
    c=["ffmpeg","-v","error"]+(["-ss",str(a),"-t",str(b-a)] if a is not None else [])+["-i",p,"-ac","1","-ar",str(sr),"-f","f32le","-"];return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32)
def f0(x,sr=16000,lo=70,hi=500):
    n=1024;H=160;o=[]
    for i in range(0,len(x)-n,H):
        s=x[i:i+n]*np.hanning(n)
        if np.sqrt((s**2).mean())<.01:continue
        r=np.correlate(s,s,"full")[n-1:];r/=r[0]+1e-9;a=int(sr/hi);b=int(sr/lo);k=a+np.argmax(r[a:b])
        if r[k]>.5:o.append(sr/k)
    return np.array(o)
Q={"рассказчик":[(1,12.8,19.8),(1,23,28.7),(3,25.4,37),(3,44.3,54.4)],"Маша":[(1,49.5,53.1),(2,20.8,24.2),(2,45.1,46.6),(2,57.6,59.7),(3,7.2,9),(3,12.4,16),(3,55.5,57.2)],"папа":[(1,70.1,72.7),(2,68.7,70.6),(3,3.8,5.8),(3,9.8,11.8),(3,79,80.4)],"коп":[(3,72.6,74.4)],"Вася":[(2,32,33.3)],"смс":[(2,53.5,55.4)]}
for n,L in Q.items():
    for i,a,b in L:
        f=f0(rd(f"ref/sep/htdemucs/v{i}/vocals.wav",a,b));print(n,i,a,"n",len(f),"медиана",round(float(np.median(f))) if len(f) else None,"10-90%",[round(float(v)) for v in np.percentile(f,[10,90])] if len(f) else None)
