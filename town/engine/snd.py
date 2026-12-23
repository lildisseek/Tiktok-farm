"""Звук серий «В этом городе»: голос, загадочная мелодия пользователя, музыка танцев, шумы, сведение −14 LUFS.
Серия (запуск из её папки): from snd import *; load(озвучка, MUS); voice(); music(); melody(); …cue(...)…; ambience(...); master()"""
import json,subprocess,os,sys,numpy as np,pyloudnorm as pyln
sys.path.insert(0,"/home/claude/town")
import lib
from scipy.signal import resample_poly,butter,sosfilt,sosfiltfilt,fftconvolve
from scipy.ndimage import minimum_filter1d
S=48000;tau=2*np.pi;rng=np.random.default_rng(6);db=lambda x:10**(x/20);ix=lambda t:int(round(t*S));met=pyln.Meter(S);KIT="/home/claude/townlab/TownLab-V2/audio/"
class _K:pass
k_=_K()
def read(p,af="anull",ch=2):
    r=subprocess.check_output(["ffmpeg","-v","error","-i",p,"-vn","-af",af,"-ar",str(S),"-ac",str(ch),"-f","f32le","-"]);x=np.frombuffer(r,"<f4").astype(float);return x.reshape(-1,ch) if ch>1 else x
def load(vo,mus):
    os.makedirs("audio",exist_ok=True);k_.E=E=json.load(open("ep.json"));k_.vo=vo;k_.N=N=int(round(E["end"]*S));k_.V,k_.M,k_.D,k_.X,k_.A=[np.zeros((N,2)) for _ in range(5)];k_.t=np.arange(N)/S;k_.mus={k:lib.song(v) if isinstance(v,str) else v for k,v in mus.items()};k_.src={};k_.cues=[];k_.wins=[];k_.mel=np.ones(N);k_.sh={s["name"]:s for s in E["shots"]};return E
def fade(x,a=.004,b=.012):
    n=len(x);w=np.ones(n);i,j=min(n,ix(a)),min(n,ix(b));w[:i]*=np.linspace(0,1,i);w[n-j:]*=np.linspace(1,0,j);return x*(w[:,None] if x.ndim>1 else w)
def put(tr,t,x,g=1.,pan=0.):
    if x.ndim==1:x=np.stack([x*(1-max(0,pan)),x*(1+min(0,pan))],1)
    N=k_.N;i=ix(t);j=max(0,-i);n=min(len(x),N-i)
    if n>j:tr[i+j:i+n]+=x[j:n]*g
pk=lambda x,d:x*db(d)/(np.abs(x).max()+1e-9)
def lu(x):
    try:return met.integrated_loudness(x)
    except ValueError:return met.integrated_loudness(np.vstack([x]*(1+ix(1.)//max(1,len(x)))))
lpf=lambda x,f,o=4:sosfiltfilt(butter(o//2,f,"lowpass",fs=S,output="sos"),x,axis=0)
hpf=lambda x,f,o=4:sosfiltfilt(butter(o//2,f,"highpass",fs=S,output="sos"),x,axis=0)
CH="aresample=48000,asetrate=54300,aresample=48000,atempo=%.5f,highpass=f=89,equalizer=f=315:t=q:w=1.3:g=-2.3,equalizer=f=1900:t=q:w=1.6:g=1.7,equalizer=f=6800:t=q:w=1.7:g=-2.4,acompressor=threshold=0.096:ratio=2.5:attack=5:release=85"
def voice(fx=None,even=0.):
    """fx: {файл: функция(звук)} — обработка отдельных фраз; even 0…1 — насколько подтянуть тихие (шёпот) и громкие фразы к общему уровню"""
    E=k_.E;SP=E["sp"];src={f:read(f"{k_.vo}/{f}.mp3",CH%(.883978*SP),1) for f in{v["file"] for v in E["voice"]}};al=np.concatenate(list(src.values()));vg=db(-17.4)/np.sqrt(np.mean(al[np.abs(al)>.004]**2))
    for v in E["voice"]:
        x=fade(src[v["file"]][ix(v["s"]/SP):ix(v["e"]/SP)],.008,.03)
        if fx and v["file"] in fx:x=fx[v["file"]](x)
        if even:
            q=x[np.abs(x)>.004]
            if len(q)>ix(.12):x=x*db(float(np.clip(even*(20*np.log10(.1)-20*np.log10(np.sqrt(np.mean((q*vg)**2))) +(-17.4+20)),-4,7)))
        put(k_.V,v["at"]-.04/SP,x,vg)
    k_.vl=met.integrated_loudness(k_.V);a=np.convolve(np.abs(k_.V[:,0]),np.ones(ix(.22))/ix(.22),"same");k_.act=np.clip(a/(np.percentile(a[a>1e-3],60)),0,1)
def mus(n,a,d):
    """кусок музыки танца: a — время съёмки"""
    f,o=k_.mus[n][:2]
    if f not in k_.src:k_.src[f]=read(f,"highpass=f=30")
    i=ix(o+a);x=k_.src[f][max(0,i):i+ix(d)];return np.vstack([np.zeros((max(0,-i),2)),x])
def music(loud=3.6,shape=None,quiet=.12):
    """drop — полная громкость, song=(клип,t0,дБ[,срез Гц]) — под словами; shape: {план: функция(x,t)}"""
    vl,tt=k_.vl,k_.t;ref={}
    for s in k_.E["shots"]:
        a,d=s["t"],s["dur"]
        if s["drop"]:
            n,o,g=s["drop"];x=mus(n,o,d);k_.wins.append((s["name"],a,a+d));put(k_.D,a,fade(x*db(vl+loud+g-lu(x)),.003,.018));k_.mel*=1-np.interp(tt,[a-.06,a,a+d,a+d+.15],[0,1,1,0])
        if s["song"]:
            n,o,g,*lp=s["song"];x=mus(n,o-.01,d+.02);f=k_.mus[n][0]
            if f not in ref:ref[f]=max(lu(mus(m,0,k_.mus[m][2] if len(k_.mus[m])>2 else 5)) for m in k_.mus if k_.mus[m][0]==f)
            if shape and s["name"] in shape:x=shape[s["name"]](x,np.arange(len(x))/S)
            elif lp:x=lpf(x,lp[0])*(2.2 if lp[0]<250 else 1.25)
            i=ix(a);du=db(-3*k_.act[i:i+len(x)]);du=np.pad(du,(0,max(0,len(x)-len(du))),mode="edge");put(k_.D,a-.01,fade(x*db(vl+3.0+g-ref[f]),.02,.02)*du[:,None]);q=.35 if lp and lp[0]<250 else quiet;k_.mel*=1-(1-q)*np.interp(tt,[a-.10,a+.02,a+d-.02,a+d+.10],[0,1,1,0])
def melody(mute=(),lev=-11.5,f="/home/claude/ep03/ref/loop.wav"):
    """mute: [(с,до)] — тишина мелодии"""
    lp=read(f);g=db(k_.vl+lev-met.integrated_loudness(lp));m=lp[np.arange(k_.N)%len(lp)];w=np.clip(k_.mel,0,1)*np.interp(k_.t,[0,.03,k_.E["end"]-.3,k_.E["end"]-.01],[0,1,1,0])
    for a,b in mute:w=w*(1-np.interp(k_.t,[a-.10,a,b,b+.10],[0,1,1,0]))
    k_.M+=m*g*db(-4*k_.act)[:,None]*w[:,None]
# ------------------------------------------------ генераторы шумов
U=lambda d:np.arange(ix(d))/S
def nz(d,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],"bandpass",fs=S,output="sos"),rng.normal(0,1,ix(d)))
def boom(f=38,d=.6,k=7):u=U(d);return fade(np.sin(tau*(u*f+2.4*(1-np.exp(-30*u))))*np.exp(-k*u),.002,.05)
def room(x,d=.5,w=.25):
    ir=rng.normal(0,1,(ix(d),2))*np.exp(-7*U(d)/d)[:,None];ir=lpf(ir,3500);ir/=np.sqrt((ir**2).sum());z=np.pad(x,(0,ix(d)));y=np.stack([fftconvolve(z,ir[:,c])[:len(z)] for c in(0,1)],1);return np.stack([z,z],1)*(1-w)+y*w*2.2
def clack():u=U(.35);return room(fade(nz(.35,700,5200)*np.exp(-75*u)*.9+nz(.35,140,520)*np.exp(-26*u)*1.6+np.sin(tau*(96*u+1.2*(1-np.exp(-60*u))))*np.exp(-20*u)*1.1,.0006,.05),.45,.30)
def thumpw():u=U(.5);return room(fade(np.sin(tau*(52*u+1.6*(1-np.exp(-45*u))))*np.exp(-9*u)+nz(.5,70,330)*np.exp(-17*u)*.8,.001,.08),.5,.25)
def crash(d=1.6):u=U(d);return room(fade(nz(d,60,900)*np.exp(-3.2*u)*1.4+nz(d,900,5000)*np.exp(-6*u)*.6+boom(34,d,2.6)*1.2+sum(np.interp(u,[a,a+.004,a+.12],[0,1,0])*nz(d,200,2600) for a in rng.uniform(.05,d*.7,9))*.8,.002,.3),.8,.3)
def shatter(d=1.1):
    u=U(d);x=nz(d,2500,12000)*np.exp(-9*u)*.8
    for a in rng.uniform(0,.55,26):f=rng.uniform(2600,8200);j=ix(a);w=U(d)[:len(u)-j];x[j:]+=np.sin(tau*f*w)*np.exp(-rng.uniform(18,45)*w)*rng.uniform(.1,.5)
    return room(fade(x,.0005,.2),.5,.25)
def creak(d,r0=22,r1=48):
    u=U(d);r=np.interp(u,[0,d*.35,d*.7,d],[r0,r1,r0*1.3,r1*.8])*(1+.25*np.sin(tau*1.7*u));p=np.cumsum(r)/S;im=np.diff(np.floor(p),prepend=0)*rng.uniform(.5,1,len(u));k=U(.05);b=sum(a*np.sin(tau*f*k)*np.exp(-c*k) for f,a,c in((310,1,70),(540,.8,85),(905,.5,110),(1480,.25,150)));return fade(fftconvolve(im,b)[:len(u)]*np.interp(u,[0,min(.1,d*.2),max(d*.6,d-.2),d],[0,1,.8,0]),.02,.08)
def rumble(d,a=.3,b=.4,hi=110):return fade(nz(d,24,hi)*(1+.35*np.sin(tau*3.1*U(d))),a,b)
def breathe(d,out=True,lo=160,hi=900):u=U(d);e=np.sin(np.pi*np.clip(u/d,0,1)**(.55 if out else 1.6))**1.5;return nz(d,lo,hi)*e
def roar(d=1.1,f0=62,lo=70,hi=900):
    u=U(d);f=f0*(1+.35*np.sin(np.pi*u/d))*(1+.05*np.sin(tau*23*u));x=np.tanh(2.2*sum(np.sin(tau*np.cumsum(f*m)/S+m)*a for m,a in((1,1),(2,.8),(3,.6),(4.02,.45),(6,.25))))*.6+nz(d,lo,hi)*.9;return lpf(x*np.sin(np.pi*np.clip(u/d,0,1)**.6)**.9,1700)
def pop(a=320,b=980):u=U(.10);return fade(np.sin(tau*np.cumsum(np.interp(u,[0,.1],[a,b]))/S)*np.exp(-26*u),.001,.02)
def chirp(f,d=.09,k=1):u=U(d);return fade(np.sin(tau*np.cumsum(f*(1+.18*np.sin(tau*k*u/d)))/S)*np.sin(np.pi*u/d)**1.2,.004,.02)
def sweep(d,f0,f1,k=3):u=U(d);return fade(np.sin(tau*np.cumsum(np.interp(u,[0,d],[f0,f1]))/S)*np.exp(-k*u),.004,.04)
def ding(f=1320,d=.9):u=U(d);return fade(sum(np.sin(tau*f*m*u)*np.exp(-c*u)*a for m,a,c in((1,1,4),(2.76,.5,7),(5.4,.25,12))),.001,.1)
def bell(f=196,d=2.4):u=U(d);return room(fade(sum(np.sin(tau*f*m*u+m)*np.exp(-c*u)*a for m,a,c in((.5,.6,1.2),(1,1,1.5),(1.19,.6,2.),(1.5,.5,2.4),(2,.7,2.6),(2.74,.4,4),(3.76,.25,6))),.001,.3),.8,.25)
def zap(d=.35):u=U(d);return fade(np.sign(np.sin(tau*np.cumsum(np.interp(u,[0,d],[1900,140])*(1+.25*np.sin(tau*61*u)))/S))*np.exp(-7*u)*.5+nz(d,1500,9000)*np.exp(-12*u)*.5,.001,.05)
def beep(f=880,d=.12):u=U(d);return fade(np.sign(np.sin(tau*f*u))*.4+np.sin(tau*f*u)*.6,.002,.02)
def braam(d=1.9,f=41.2):u=U(d);x=sum(np.sign(np.sin(tau*g*u+p))*a for g,p,a in((f,0,1),(f*1.01,.7,.9),(f*1.5,.2,.6),(f*2,.4,.35)));return fade(lpf(np.tanh(x),620)*np.interp(u,[0,.03,.5,d],[0,1,.7,0]),.004,.2)
def gulp():u=U(.42);f=np.interp(u,[0,.12,.2,.42],[420,120,210,70]);return fade(np.sin(tau*np.cumsum(f)/S)*np.exp(-6*u)*(1+.5*np.sin(tau*24*u)),.004,.06)+.25*fade(nz(.42,150,900)*np.exp(-9*u),.003,.05)
def snap():u=U(.12);return fade(nz(.12,900,8000)*np.exp(-60*u)+.7*np.sin(tau*190*u)*np.exp(-45*u),.0005,.02)
def step(f=95):return boom(f,.09,30)
def heart(at,n,per=.56,g=-14):
    for k in range(n):
        for x,q in((0,0),(.17,-3)):cue(at+per*k+x,boom(47,.25,16),g+q,"сердце")
_f={}
def _file(n,af,ch=1):
    if (n,af) not in _f:_f[n,af]=read(KIT+n,af,ch)
    return _f[n,af]
wh=lambda d,a=.02,b=.12:fade(_file("whoosh_1.mp3","highpass=f=98,lowpass=f=4800")[:ix(d)],a,b)
sl=lambda d,a=.03,b=.15:fade(_file("whoosh_1.mp3","aresample=48000,asetrate=30000,aresample=48000,highpass=f=55,lowpass=f=2400")[:ix(d)],a,b)
cheer=lambda d,a=.1,b=.5,t0=0.:fade(_file("applause.ogg","highpass=f=200")[ix(t0):ix(t0+d)],a,b)
def cue(at,x,g,name,pan=0):put(k_.X,at,x*db(g)/(np.abs(x).max()+1e-9),1,pan);k_.cues.append((round(at,2),name))
def steps(npz,t0,d):
    """моменты, когда стопа танцора встаёт на пол"""
    z=np.load(npz,allow_pickle=True);c=z["con"];T=z["T"];return sorted(float(T[i])-t0 for k in(0,1) for i in np.where((c[1:,k]>.5)&(c[:-1,k]<=.5))[0]+1 if t0<=T[i]<t0+d-.1)
# ------------------------------------------------ фоны
def env(fn):
    """громкость фона по планам: fn(план) → 0…1"""
    g=np.zeros(k_.N)
    for s in k_.E["shots"]:
        v=fn(s)
        if v:a,b=s["t"],s["t"]+s["dur"];g=np.maximum(g,v*np.interp(k_.t,[a-.04,a+.04,b-.04,b+.04],[0,1,1,0]))
    return g
def bg_people(fn,lev=-17.5):p=_file("people.mp3","highpass=f=100,lowpass=f=3700",2)[ix(4):];k_.A+=np.vstack([p]*(k_.N//len(p)+1))[:k_.N]*db(k_.vl+lev-met.integrated_loudness(p))*env(fn)[:,None]
def bg_crickets(fn,lev=-20):
    u=k_.t;cr=np.zeros(k_.N)
    for f,r,ph,g in((4350,2.35,.0,1.),(4720,1.9,.4,.6),(3980,2.7,.7,.45)):e=((u*r+ph)%1);cr+=g*np.sin(tau*f*u)*(e<.34)*np.sin(np.pi*np.clip(e/.34,0,1))*(.5+.5*np.sign(np.sin(tau*31*u)))
    k_.A+=np.stack([cr,np.roll(cr,ix(.011))],1)*(env(fn)*db(k_.vl+lev))[:,None]*.5
def bg_wind(fn,lev=-25,hi=420):w=lpf(rng.normal(0,1,(k_.N,2)),hi);w/=np.sqrt((w**2).mean());k_.A+=w*(env(fn)*(.7+.3*np.sin(tau*.23*k_.t)))[:,None]*db(k_.vl+lev)
def bg_birds(a,b,lev=-9,seed=8):
    r=np.random.default_rng(seed);t=a
    while t<b:
        f=r.uniform(2900,4600);p=r.uniform(-.7,.7)
        for k in range(r.integers(2,5)):put(k_.A,t+k*.12,pk(chirp(f*(1+.06*k),.09,r.uniform(.5,1.5)),k_.vl+lev),1,p)
        t+=r.uniform(.5,1.1)
def bg_hum(fn,lev=-26,f=58):u=k_.t;h=sum(np.sin(tau*f*m*u+m)*a for m,a in((1,1),(2,.5),(3.01,.25),(5,.12)));k_.A+=np.stack([h,h],1)*(env(fn)*db(k_.vl+lev))[:,None]*.6
# ------------------------------------------------ сведение
def _lim(x,c):
    p=np.abs(resample_poly(x,4,1,axis=0)).max(1).reshape(-1,4).max(1);need=np.minimum(1,db(c)/np.maximum(p,1e-9));k=ix(.004);g=minimum_filter1d(need,2*k+1);al=np.exp(-1/(.12*S));o=np.empty_like(g);q=1.
    for i,z in enumerate(g):q=z if z<q else al*q+(1-al)*z;o[i]=q
    return x*minimum_filter1d(o,2*k+1)[:,None]
def wav(n,x):subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(S),"-ac","2","-i","-","-c:a","pcm_s24le",n],input=np.clip(x,-1,1).astype("<f4").tobytes(),check=True)
def master(report=True):
    V,M,D,A,X=k_.V,k_.M,k_.D,k_.A,k_.X;mix=np.tanh((V+M+D+A+X)*1.12)*.9;mix=sosfiltfilt(butter(6,16000,"lowpass",fs=S,output="sos"),mix,axis=0);g=db(-14-met.integrated_loudness(mix))
    for c in(-1.8,-2.4,-3.0):
        for _ in range(2):o=_lim(mix*g,c);g*=db(-14-met.integrated_loudness(o))
        o=_lim(mix*g,c);wav("audio/mix.wav",o);subprocess.run("ffmpeg -v error -y -i audio/mix.wav -c:a aac -b:a 224k -aac_pns 0 audio/mix.m4a",shell=True,check=True);y=read("audio/mix.m4a");tp=20*np.log10(np.abs(resample_poly(y,4,1,axis=0)).max());print(c,"TP",round(tp,2),"LUFS",round(met.integrated_loudness(o),2))
        if tp<=-1.1:break
    for n,x in(("01-Voice",V),("02-Melody",M),("03-Dance-music",D),("04-Foley",X),("05-Ambience",A)):wav(f"audio/{n}.wav",x*g)
    open("audio/timecodes.txt","w").write("\n".join(f"{a:7.2f}  {n}" for a,n in sorted(k_.cues)))
    def seg(x,a,b):
        try:return round(float(met.integrated_loudness(x[ix(a):ix(b)]*g)),1)
        except Exception:return None
    print("голос",round(k_.vl+20*np.log10(g),1),"танцы",[(n,seg(D,a,b)) for n,a,b in k_.wins])
    if report:
        for s in k_.E["shots"]:
            a,b=s["t"],s["t"]+s["dur"]
            if b-a>=.95:print(f'{a:6.2f} {s["name"][:24]:24} голос {seg(V,a,b)} мелодия {seg(M,a,b)} музыка {seg(D,a,b)} шумы {seg(X,a,b)} фон {seg(A,a,b)}')
