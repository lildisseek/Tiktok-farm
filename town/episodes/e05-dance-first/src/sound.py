"""«В этом городе» 05 — звук. Голос + мелодия пользователя (Mogged City Mystery Loop) + музыка танцев из образца + шумы."""
import json,subprocess,numpy as np,pyloudnorm as pyln,os
from scipy.signal import resample_poly,butter,sosfilt,sosfiltfilt
from scipy.ndimage import minimum_filter1d
E=json.load(open("ep.json"));S=48000;L=E["end"];N=int(round(L*S));tau=2*np.pi;rng=np.random.default_rng(5);db=lambda x:10**(x/20);ix=lambda t:int(round(t*S));met=pyln.Meter(S)
VO="/home/claude/tiktok-farm/creatives/town-e05-dance-first/voice/";KIT="/home/claude/townlab/TownLab-V2/audio/"
def read(p,af="anull",ch=2):
    r=subprocess.check_output(["ffmpeg","-v","error","-i",p,"-af",af,"-ar",str(S),"-ac",str(ch),"-f","f32le","-"]);x=np.frombuffer(r,"<f4").astype(float);return x.reshape(-1,ch) if ch>1 else x
V,M,D,X,A=[np.zeros((N,2)) for _ in range(5)]
def fade(x,a=.004,b=.012):
    n=len(x);w=np.ones(n);i,j=min(n,ix(a)),min(n,ix(b));w[:i]*=np.linspace(0,1,i);w[n-j:]*=np.linspace(1,0,j);return x*(w[:,None] if x.ndim>1 else w)
def put(tr,t,x,g=1.,pan=0.):
    if x.ndim==1:x=np.stack([x*(1-max(0,pan)),x*(1+min(0,pan))],1)
    i=ix(t);j=max(0,-i);n=min(len(x),N-i)
    if n>j:tr[i+j:i+n]+=x[j:n]*g
pk=lambda x,d:x*db(d)/(np.abs(x).max()+1e-9)
SP=E["sp"]
# голос: та же обработка, что в серии 01, плюс темп
CH=("aresample=48000,asetrate=54300,aresample=48000,atempo=%.5f,highpass=f=89,equalizer=f=315:t=q:w=1.3:g=-2.3,equalizer=f=1900:t=q:w=1.6:g=1.7,equalizer=f=6800:t=q:w=1.7:g=-2.4,acompressor=threshold=0.096:ratio=2.5:attack=5:release=85"%(.883978*SP))
src={f:read(VO+f+".mp3",CH,1) for f in{v["file"] for v in E["voice"]}}
allv=np.concatenate(list(src.values()));vg=db(-17.4)/np.sqrt(np.mean(allv[np.abs(allv)>.004]**2))
for v in E["voice"]:
    put(V,v["at"]-.04/SP,fade(src[v["file"]][ix(v["s"]/SP):ix(v["e"]/SP)],.008,.03),vg)
vl=met.integrated_loudness(V);act=np.convolve(np.abs(V[:,0]),np.ones(ix(.22))/ix(.22),"same");act=np.clip(act/(np.percentile(act[act>1e-3],60)),0,1)
# музыка танцев
dr=np.ones(N);wins=[]
for s in E["shots"]:
    if not s["drop"]:continue
    n,o=s["drop"];a=s["t"]+o;b=s["t"]+s["dur"];wins.append((a,b));d=b-a
    if n=="courier":
        x=read("/home/claude/tiktok-farm/town/samples/audio/drop-dance.mp3","highpass=f=42")[ix(.027):ix(.027+d)]
    else:
        r0=.66 if n=="monster" else E["spans"][n][0];x=read("audio/ref.wav","highpass=f=30")[ix(r0):ix(r0+d)]
    if n=="hero":x=np.tanh(x/np.percentile(np.abs(x),99)*.9)
    x=fade(x*db(vl+(3.5 if n!="hero" else 4.0)-met.integrated_loudness(np.vstack([x]*max(1,int(.9/d)+1)))),.003,.02);put(D,a,x)
    dr*=1-np.interp(np.arange(N)/S,[a-.08,a,b,b+.12],[0,1,1,0])
# мелодия: на 14 LU тише голоса, под словами ещё −4 дБ, на дропах молчит, перед финалом темнеет
lp=read("ref/loop.wav");lg=db(vl-12-met.integrated_loudness(lp));m=lp[np.arange(N)%len(lp)]
t=np.arange(N)/S;sh={s["name"]:s for s in E["shots"]}
M+=m*lg*db(-4*act)[:,None]*dr[:,None]*np.interp(t,[0,.03,L-.35,L-.01],[0,1,1,0])[:,None]
# площадь
ppl=read(KIT+"people.mp3","highpass=f=100,lowpass=f=3700")[ix(4):];n=N//len(ppl)+1;A+=np.vstack([ppl]*n)[:N]*db(vl-24-met.integrated_loudness(ppl))*(.35+.65*dr)[:,None]
who=read(KIT+"whoosh_1.mp3","highpass=f=98,lowpass=f=4800",1);slow=read(KIT+"whoosh_1.mp3","aresample=48000,asetrate=30000,aresample=48000,highpass=f=55,lowpass=f=2400",1);cheer=read(KIT+"applause.ogg","highpass=f=200",1)
U=lambda d:np.arange(ix(d))/S
def nz(d,lo,hi):return sosfilt(butter(2,[lo,hi],"bandpass",fs=S,output="sos"),rng.normal(0,1,ix(d)))
def boom(f=38,d=.6):u=U(d);return fade(np.sin(tau*(u*f+2.4*(1-np.exp(-30*u))))*np.exp(-7*u),.002,.05)
def gulp():
    u=U(.42);f=np.interp(u,[0,.12,.2,.42],[420,120,210,70]);return fade(np.sin(tau*np.cumsum(f)/S)*np.exp(-6*u)*(1+.5*np.sin(tau*24*u)),.004,.06)+.25*fade(nz(.42,150,900)*np.exp(-9*u),.003,.05)
def snap():u=U(.12);return fade(nz(.12,900,8000)*np.exp(-60*u)+.7*np.sin(tau*190*u)*np.exp(-45*u),.0005,.02)
cues=[]
def cue(at,x,g,name,pan=0):put(X,at,pk(x,g),1,pan);cues.append((round(at,2),name))
for s in E["shots"]:
    a=s["t"];d=s["dur"];n=s["name"]
    if s["claw"]:cue(a+max(0,s["claw"]-.42),fade(slow[:ix(.6)],.03,.15),-14,"коготь опускается");cue(a+s["claw"],boom(44,.4),-13,"коготь: удар")
    if s["sfx"]=="gulp":cue(a+.05,fade(slow[:ix(.5)],.03,.12),-17,"жертва летит");cue(a+d*.655,snap(),-9,"зубы");cue(a+d*.66,boom(46,.4),-11,"челюсть");cue(a+d*.74,gulp(),-8,"глоток")
    if s["sfx"]=="gulp2":cue(a+.0,gulp(),-8,"глоток");cue(a+.433,boom(90,.15),-20,"кепка упала")
    if n=="Минус Петрович":cue(a+.02,gulp(),-10,"глоток");cue(a+.433,boom(90,.15),-18,"фуражка упала")
    if s["sfx"]=="slip":
        u=U(.3);cue(a+1.0,fade(np.sin(tau*(900*u+1500*u*u))*np.exp(-5*u),.01,.05),-20,"поскользнулся");cue(a+1.46,boom(62,.35),-8,"упал")
    if s["sfx"]=="crack":cue(a+s["sfxt"],snap(),-10,"хруст");cue(a+s["sfxt"]+.05,snap(),-14,"хруст")
    if n=="Монстр первым":cue(a+.1,fade(cheer[:ix(1.7)],.15,.5),-17,"толпа");cue(a,boom(34,.9),-10,"монстр поднял лапы")
    if n=="Повернулся":[cue(a+x,boom(32,.7),-9,"шаг монстра") for x in(.15,.62,1.08)]
    if n in("К дому","Крыша"):cue(a+.05,boom(32,.8),-12,"гул")
    if n=="Третий":cue(a+1.25,boom(30,1.2),-7,"коготь в камеру")
    if n=="Кроме меня":cue(a+.42,fade(nz(.05,1500,7000)*np.exp(-70*U(.05)),.0005,.01),-20,"щелчок камеры")
    if s["drop"] and s["drop"][0]!="courier":r=fade(who[:ix(.34)],.02,.004)[::-1];put(X,a+s["drop"][1]-.34,pk(r,-19))
for x in(1.47,1.73,2.0,2.43,2.70,3.10,3.37,3.77):cue(1.18+x-.66,boom(36,.35),-15,"топот монстра")
mix=np.tanh((V+M+D+A+X)*1.12)*.9;mix=sosfiltfilt(butter(6,16000,"lowpass",fs=S,output="sos"),mix,axis=0)
def lim(x,c):
    p=np.abs(resample_poly(x,4,1,axis=0)).max(1).reshape(-1,4).max(1);need=np.minimum(1,db(c)/np.maximum(p,1e-9));k=ix(.004);g=minimum_filter1d(need,2*k+1);al=np.exp(-1/(.12*S));o=np.empty_like(g);q=1.
    for i,z in enumerate(g):q=z if z<q else al*q+(1-al)*z;o[i]=q
    return x*minimum_filter1d(o,2*k+1)[:,None]
def wav(n,x):subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(S),"-ac","2","-i","-","-c:a","pcm_s24le",n],input=np.clip(x,-1,1).astype("<f4").tobytes(),check=True)
g=db(-14-met.integrated_loudness(mix))
for c in(-1.8,-2.4,-3.0):
    for _ in range(2):o=lim(mix*g,c);g*=db(-14-met.integrated_loudness(o))
    o=lim(mix*g,c);wav("audio/mix.wav",o);subprocess.run("ffmpeg -v error -y -i audio/mix.wav -c:a aac -b:a 224k -aac_pns 0 audio/mix.m4a",shell=True,check=True)
    y=read("audio/mix.m4a");tp=20*np.log10(np.abs(resample_poly(y,4,1,axis=0)).max());print(c,"TP",round(tp,2),"LUFS",round(met.integrated_loudness(o),2))
    if tp<=-1.1:break
for n,x in(("01-Voice",V),("02-Melody",M),("03-Dance-music",D),("04-Foley",X),("05-Square",A)):wav(f"audio/{n}.wav",x*g)
open("audio/timecodes.txt","w").write("\n".join(f"{a:7.2f}  {n}" for a,n in sorted(cues)))
def lu(x,a,b):
    try:return round(met.integrated_loudness(x[ix(a):ix(b)]*g),1)
    except:return None
print("voice",round(vl+20*np.log10(g),1));print("drops",[lu(D,a,b) for a,b in wins if b-a>.5]);print("melody speech",lu(M,44,47))
