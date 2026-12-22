import numpy as np,subprocess,sys
def load(p,a=0,d=20,S=22050):
    r=subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-i",p,"-t",str(d),"-ac","1","-ar",str(S),"-f","f32le","-"],capture_output=True).stdout;return np.frombuffer(r,np.float32),S
def onset(x,S,h=256,n=1024):
    w=np.hanning(n);F=np.array([np.abs(np.fft.rfft(x[i:i+n]*w)) for i in range(0,len(x)-n,h)]);L=np.log1p(50*F);d=np.maximum(0,np.diff(L,axis=0));f=np.fft.rfftfreq(n,1/S);lo=d[:,f<200].sum(1);al=d.sum(1);return al/al.max()+1.2*lo/lo.max(),h/S
def fit(p,a,d,bpm0,bpm1):
    x,S=load(p,a,d);o,dt=onset(x,S);o=o-np.convolve(o,np.ones(40)/40,"same");t=np.arange(len(o))*dt+512/S;best=[]
    for b in np.arange(bpm0,bpm1,.1):
        P=60/b;z=(o*np.exp(2j*np.pi*t/P)).sum();best.append((abs(z),b,(np.angle(z)/(2*np.pi)*P)%P))
    best.sort(reverse=True);return best[0]
if __name__=="__main__":
    H="/home/claude/ep12/hum/"
    for n,f,a,d,b0,b1 in (("kaka",H+"kaka.mp4",.3,5.8,90,160),("say",H+"say.mp4",.2,10.7,105,118),("gang",H+"gang.mp4",2.8,5.5,124,140),("sav",H+"sav.mp4",1.6,5.,75,95),("swish","/home/claude/dances/swish.mp4",0,12,112,128)):
        print(n,"сила %.1f темп %.1f первая доля %.3f"%fit(f,a,d,b0,b1))
