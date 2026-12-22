"""сдвиги между роликами с одной песней: песня ролика X = песня эталона + сдвиг; сила совпадения"""
import numpy as np,subprocess,sys
from clips import C
S=11025
def load(n):
    r=subprocess.run(["ffmpeg","-v","error","-i",f"v/b{n:03d}.mp4","-ac","1","-ar",str(S),"-f","f32le","-"],capture_output=True).stdout;return np.frombuffer(r,np.float32)
def feat(x,h=110):          # огибающая по 6 полосам, 100 к/с
    n=512;w=np.hanning(n);F=np.abs(np.fft.rfft(np.stack([x[i:i+n]*w for i in range(0,len(x)-n,h)]),axis=1));e=[F[:,a:b].sum(1) for a,b in((2,8),(8,20),(20,45),(45,90),(90,160),(160,256))];E=np.log1p(20*np.stack(e,1));E=np.diff(E,axis=0);return E-E.mean(0)
def best(a,b):              # сдвиг b относительно a, с
    n=len(a)+len(b);c=sum(np.fft.irfft(np.fft.rfft(a[:,k],n)*np.conj(np.fft.rfft(b[:,k],n)),n) for k in range(a.shape[1]));na=np.sqrt((a**2).sum()*(b**2).sum());c=c/na;i=int(c.argmax());z=(c[i]-c.mean())/c.std();lag=i if i<n-len(b) else i-n;return lag*110/S,float(c[i]),float(z)
G=dict(toctoc=(99,[1,2,5,9,10,18,30,52,96,106,108,118,122,128,4]),balenci=(60,[6,37,62,72,76,97,116,73]),heyhi=(25,[27,11,19]),gotta=(36,[17,80,40,117,70]),aeao=(115,[83,93,95]),midas=(29,[94]),dudu=(43,[79]),mj=(82,[63]),nif=(126,[110]),nuja=(124,[89]))
for g,(m,L) in G.items():
    A=feat(load(m));print(g,"эталон",m)
    for n in L:
        l,c,z=best(A,feat(load(n)));print("   b%03d: время эталона = время ролика %+.3f с, совпадение %.2f (z=%.0f)"%(n,l,c,z))
