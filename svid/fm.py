import numpy as np,json
exec(open("f0.py").read().split("Q={")[0])
from numpy.linalg import solve
def lpc(x,o):
    r=np.correlate(x,x,"full")[len(x)-1:][:o+1];R=np.array([[r[abs(i-j)] for j in range(o)] for i in range(o)])+np.eye(o)*r[0]*1e-6
    return np.r_[1,-solve(R,r[1:o+1])]
def forms(x,sr=11025):
    n=int(.03*sr);H=n//2;O=[]
    x=np.append(x[0],x[1:]-.95*x[:-1]);
    e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,H)]);th=np.percentile(e,60)
    for k,i in enumerate(range(0,len(x)-n,H)):
        if e[k]<th:continue
        s=x[i:i+n]*np.hamming(n);a=lpc(s,12);z=np.roots(a);z=z[z.imag>.01];f=np.angle(z)*sr/2/np.pi;b=-np.log(np.abs(z))*sr/np.pi
        q=sorted(f[(f>200)&(b<500)])
        if len(q)>=4:O.append(q[:4])
    return np.median(np.array(O),0) if O else None
def F(p,L=None):
    if L is None:return forms(rd(p,sr=11025))
    return forms(np.concatenate([rd(p.format(i),a,b,11025) for i,a,b in L]))
Q={"рассказчик":[(1,12.8,19.8),(1,23,28.7),(3,25.4,37),(3,44.3,54.4)],"Маша":[(1,49.5,53.1),(2,20.8,24.2),(2,45.1,46.6),(2,57.6,59.7),(3,7.2,9),(3,12.4,16),(3,55.5,57.2)],"папа":[(1,70.1,72.7),(2,68.7,70.6),(3,3.8,5.8),(3,9.8,11.8)],"коп":[(3,72.6,74.4)],"Вася":[(2,32,33.3)],"смс":[(2,53.5,55.4)]}
if __name__=="__main__":
    for n,L in Q.items():print(n,np.round(F("ref/sep/htdemucs/v{}/vocals.wav",L)))
    V=json.load(open("voices/ru.json"))
    for i in ["vpUqfpCIn34tjFW4KHjt","nkvv6waLzFah2jTNUZGT","TPIitICAZ8CqlGZ81AKm","deqzqEZ3ngCdcOl0jF1F","BE01v3e9mZOvL75SsISY","VlCYpQzyafIQIhmvxR2w","pt59eUh1t64I0oYRF5j2"]:
        x=rd(f"voices/{i}.mp3");print(V[i][0][:40],np.round(F(f"voices/{i}.mp3")),"F0",round(float(np.median(f0(x)))))
