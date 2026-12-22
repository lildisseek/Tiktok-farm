"""«В этом городе» 06 «Ворота» — звук. Голос + мелодия пользователя (Mogged City Mystery Loop) + музыка трендовых танцев (из роликов живых танцоров) + свои шумы."""
import json,subprocess,os,numpy as np,pyloudnorm as pyln
from scipy.signal import resample_poly,butter,sosfilt,sosfiltfilt,fftconvolve
from scipy.ndimage import minimum_filter1d
os.makedirs("audio",exist_ok=True)
E=json.load(open("ep.json"));S=48000;L=E["end"];N=int(round(L*S));tau=2*np.pi;rng=np.random.default_rng(6);db=lambda x:10**(x/20);ix=lambda t:int(round(t*S));met=pyln.Meter(S)
VO="/home/claude/tiktok-farm/creatives/town-e06-vorota/voice/";KIT="/home/claude/townlab/TownLab-V2/audio/";SP=E["sp"]
def read(p,af="anull",ch=2):
    r=subprocess.check_output(["ffmpeg","-v","error","-i",p,"-vn","-af",af,"-ar",str(S),"-ac",str(ch),"-f","f32le","-"]);x=np.frombuffer(r,"<f4").astype(float);return x.reshape(-1,ch) if ch>1 else x
V,M,D,X,A=[np.zeros((N,2)) for _ in range(5)]
def fade(x,a=.004,b=.012):
    n=len(x);w=np.ones(n);i,j=min(n,ix(a)),min(n,ix(b));w[:i]*=np.linspace(0,1,i);w[n-j:]*=np.linspace(1,0,j);return x*(w[:,None] if x.ndim>1 else w)
def put(tr,t,x,g=1.,pan=0.):
    if x.ndim==1:x=np.stack([x*(1-max(0,pan)),x*(1+min(0,pan))],1)
    i=ix(t);j=max(0,-i);n=min(len(x),N-i)
    if n>j:tr[i+j:i+n]+=x[j:n]*g
pk=lambda x,d:x*db(d)/(np.abs(x).max()+1e-9)
def lu(x):
    try:v=met.integrated_loudness(x)
    except ValueError:v=met.integrated_loudness(np.vstack([x]*(1+ix(1.)//max(1,len(x)))))
    return v
# ------------------------------------------------ голос (та же обработка, что в сериях 01 и 05)
CH=("aresample=48000,asetrate=54300,aresample=48000,atempo=%.5f,highpass=f=89,equalizer=f=315:t=q:w=1.3:g=-2.3,equalizer=f=1900:t=q:w=1.6:g=1.7,equalizer=f=6800:t=q:w=1.7:g=-2.4,acompressor=threshold=0.096:ratio=2.5:attack=5:release=85"%(.883978*SP))
src={f:read(VO+f+".mp3",CH,1) for f in{v["file"] for v in E["voice"]}}
allv=np.concatenate(list(src.values()));vg=db(-17.4)/np.sqrt(np.mean(allv[np.abs(allv)>.004]**2))
for v in E["voice"]:put(V,v["at"]-.04/SP,fade(src[v["file"]][ix(v["s"]/SP):ix(v["e"]/SP)],.008,.03),vg)
vl=met.integrated_loudness(V);act=np.convolve(np.abs(V[:,0]),np.ones(ix(.22))/ix(.22),"same");act=np.clip(act/(np.percentile(act[act>1e-3],60)),0,1)
# ------------------------------------------------ музыка танцев: файл и сдвиг «время ролика = сдвиг + время съёмки»
MUS=dict(dougie=("hum/d_vincent.mp4",67.5),dougie2=("hum/d_vincent.mp4",73.0),huss=("hum/u_full.mp4",.035),jingle=("hum/j_yj3.mp4",1.672),evan=("hum/e_walk.mp4",4.53333))
_m={}
def mus(n,a,d):
    f,o=MUS[n]
    if f not in _m:_m[f]=read(f,"highpass=f=30")
    i=ix(o+a);x=_m[f][max(0,i):i+ix(d)];return np.vstack([np.zeros((max(0,-i),2)),x])
ref={n:lu(mus(n,0,{"dougie":5.5,"dougie2":6.4,"huss":9,"jingle":10,"evan":3.4}[n])) for n in MUS};ref["dougie"]=ref["dougie2"]=max(ref["dougie"],ref["dougie2"])
lpf=lambda x,f,o=4:sosfiltfilt(butter(o//2,f,"lowpass",fs=S,output="sos"),x,axis=0)
mel=np.ones(N);tt=np.arange(N)/S;wins=[]
for s in E["shots"]:
    a,d=s["t"],s["dur"]
    if s["drop"]:
        n,o,g=s["drop"];x=mus(n,o,d);wins.append((s["name"],a,a+d));put(D,a,fade(x*db(vl+3.6+g-lu(x)),.003,.018));mel*=1-np.interp(tt,[a-.06,a,a+d,a+d+.15],[0,1,1,0])
    if s["song"]:
        n,o,g,*lp=s["song"];x=mus(n,o-.01,d+.02)
        if s["name"]=="Открыл ворота":w=np.interp(np.arange(len(x))/S,[.35,1.6],[0,.65])[:,None];x=lpf(x,lp[0])*(1-w)+x*w;x*=np.interp(np.arange(len(x))/S,[0,.3,1.6],[.25,.6,1.1])[:,None]
        elif lp:x=lpf(x,lp[0])*(2.2 if lp[0]<250 else 1.25)
        if s["name"] in("Ржать","Один раз","Выйти"):x*=np.linspace(1,.0 if s["name"]!="Выйти" else .2,len(x))[:,None]**.7
        i=ix(a);du=db(-3*act[i:i+len(x)]);du=np.pad(du,(0,max(0,len(x)-len(du))),mode="edge");put(D,a-.01,fade(x*db(vl+3.0+g-ref[n]),.02,.02)*du[:,None]);k=.35 if lp and lp[0]<250 else .12;mel*=1-(1-k)*np.interp(tt,[a-.10,a+.02,a+d-.02,a+d+.10],[0,1,1,0])
# ------------------------------------------------ загадочная мелодия
sh={s["name"]:s for s in E["shots"]};q=sh["Остановился"];stop=q["t"]+q["voend"]-.12
lp=read("/home/claude/ep03/ref/loop.wav");lg=db(vl-11.5-met.integrated_loudness(lp));m=lp[np.arange(N)%len(lp)]
M+=m*lg*db(-4*act)[:,None]*np.clip(mel,0,1)[:,None]*np.interp(tt,[0,.03,stop,stop+.10],[0,1,1,0])[:,None]
# ------------------------------------------------ генераторы шумов
U=lambda d:np.arange(ix(d))/S
def nz(d,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],"bandpass",fs=S,output="sos"),rng.normal(0,1,ix(d)))
def boom(f=38,d=.6,k=7):u=U(d);return fade(np.sin(tau*(u*f+2.4*(1-np.exp(-30*u))))*np.exp(-k*u),.002,.05)
def room(x,d=.5,w=.25):
    ir=rng.normal(0,1,(ix(d),2))*np.exp(-7*U(d)/d)[:,None];ir=lpf(ir,3500);ir/=np.sqrt((ir**2).sum());y=np.stack([fftconvolve(np.pad(x,(0,ix(d))),ir[:,c]) for c in(0,1)],1)[:len(x)+ix(d)];z=np.pad(x,(0,ix(d)));return np.stack([z,z],1)*(1-w)+y*w*2.2
def clack():u=U(.35);return room(fade(nz(.35,700,5200)*np.exp(-75*u)*.9+nz(.35,140,520)*np.exp(-26*u)*1.6+np.sin(tau*(96*u+1.2*(1-np.exp(-60*u))))*np.exp(-20*u)*1.1,.0006,.05),.45,.30)
def thumpw():u=U(.5);return room(fade(np.sin(tau*(52*u+1.6*(1-np.exp(-45*u))))*np.exp(-9*u)+nz(.5,70,330)*np.exp(-17*u)*.8,.001,.08),.5,.25)
def creak(d,r0=22,r1=48):
    u=U(d);r=np.interp(u,[0,d*.35,d*.7,d],[r0,r1,r0*1.3,r1*.8])*(1+.25*np.sin(tau*1.7*u));p=np.cumsum(r)/S;im=np.diff(np.floor(p),prepend=0)*rng.uniform(.5,1,len(u));k=U(.05);b=sum(a*np.sin(tau*f*k)*np.exp(-c*k) for f,a,c in((310,1,70),(540,.8,85),(905,.5,110),(1480,.25,150)));return fade(fftconvolve(im,b)[:len(u)]*np.interp(u,[0,.1,d-.2,d],[0,1,.8,0]),.02,.08)
def rumble(d,a=.3,b=.4,hi=110):return fade(nz(d,24,hi)*(1+.35*np.sin(tau*3.1*U(d))),a,b)
def breath(d,out=True,lo=160,hi=900):u=U(d);e=np.sin(np.pi*np.clip(u/d,0,1)**(.55 if out else 1.6))**1.5;return nz(d,lo,hi)*e
def pop():u=U(.10);return fade(np.sin(tau*np.cumsum(np.interp(u,[0,.1],[320,980]))/S)*np.exp(-26*u),.001,.02)
def chirp(f,d=.09,k=1):u=U(d);return fade(np.sin(tau*np.cumsum(f*(1+.18*np.sin(tau*k*u/d)))/S)*np.sin(np.pi*u/d)**1.2,.004,.02)
def sweep(d,f0,f1,k=3):u=U(d);return fade(np.sin(tau*np.cumsum(np.interp(u,[0,d],[f0,f1]))/S)*np.exp(-k*u),.004,.04)
who=read(KIT+"whoosh_1.mp3","highpass=f=98,lowpass=f=4800",1);slow=read(KIT+"whoosh_1.mp3","aresample=48000,asetrate=30000,aresample=48000,highpass=f=55,lowpass=f=2400",1);cheer=read(KIT+"applause.ogg","highpass=f=200",1);ppl=read(KIT+"people.mp3","highpass=f=100,lowpass=f=3700")[ix(4):]
wh=lambda d,a=.02,b=.12:fade(who[:ix(d)],a,b);sl=lambda d,a=.03,b=.15:fade(slow[:ix(d)],a,b)
cues=[]
def cue(at,x,g,name,pan=0):put(X,at,x*db(g)/(np.abs(x).max()+1e-9),1,pan);cues.append((round(at,2),name))
# ------------------------------------------------ фоны
pl=np.vstack([ppl]*(N//len(ppl)+1))[:N]*db(vl-17.5-met.integrated_loudness(ppl));gp=np.zeros(N);gn=np.zeros(N);gb=np.zeros(N);gw=np.zeros(N)
for s in E["shots"]:
    a,b=s["t"],s["t"]+s["dur"];w=np.interp(tt,[a-.04,a+.04,b-.04,b+.04],[0,1,1,0]);n=s["name"]
    if s["set"]=="gate" and not s["night"]:gp=np.maximum(gp,w*(1. if n in("Хук","Танец: монстр","Выйти") else .55 if "ирпич" not in n else .22))
    if n=="Третий день":gp=np.maximum(gp,w*1.3)
    if s["night"]:gn=np.maximum(gn,w)
    if s["set"]=="out":gb=np.maximum(gb,w*(1 if a<q["t"]+q["voend"] else 0));gw=np.maximum(gw,w)
A+=pl*gp[:,None]
u=tt;cr=np.zeros(N)
for f,rate,ph,g in((4350,2.35,.0,1.),(4720,1.9,.4,.6),(3980,2.7,.7,.45)):          # сверчки
    e=((u*rate+ph)%1);cr+=g*np.sin(tau*f*u)*(e<.34)*np.sin(np.pi*np.clip(e/.34,0,1))*(.5+.5*np.sign(np.sin(tau*31*u)))
A+=np.stack([cr,np.roll(cr,ix(.011))],1)*(gn*db(vl-20))[:,None]*.5
wind=lpf(rng.normal(0,1,(N,2)),420);wind/=np.sqrt((wind**2).mean());A+=wind*((.35*gn+.8*gw)*(.7+.3*np.sin(tau*.23*u)))[:,None]*db(vl-25)
rb=np.random.default_rng(8);t_=sh["Прямо там"]["t"]
while t_<q["t"]+q["voend"]-.2:                                                         # птицы на рассвете
    f=rb.uniform(2900,4600);pan=rb.uniform(-.7,.7)
    for k in range(rb.integers(2,5)):put(A,t_+k*.12,pk(chirp(f*(1+.06*k),.09,rb.uniform(.5,1.5)),vl-9),1,pan)
    t_+=rb.uniform(.5,1.1)
# ------------------------------------------------ события
con=np.load("hum/u_red_3d.npz",allow_pickle=True)
def steps(clip,t0,d):
    c=con["con"];T=con["T"];o=[]
    for k in(0,1):
        on=np.where((c[1:,k]>.5)&(c[:-1,k]<=.5))[0]+1;o+=[float(T[i])-t0 for i in on if t0<=T[i]<t0+d-.1]
    return sorted(o)
for s in E["shots"]:
    a,d,n=s["t"],s["dur"],s["name"]
    if n=="Хук":cue(a,boom(34,1.),-9,"монстр у ворот");cue(a+.05,fade(cheer[:ix(1.6)],.1,.6),-19,"толпа")
    if n=="Танец: монстр":[cue(a+x,boom(40,.35),-16,"топот монстра") for x in steps("huss",s["drop"][1],d)]
    if n=="Перетанцуешь":cue(a+.3,sl(.9),-15,"монстр наклоняется");cue(a+.55,breath(.8,True,70,420),-13,"рык")
    if n=="Сто лет":cue(a+.42,wh(.6),-13,"житель летит")
    if n=="Мэр":cue(a+1.22,pop(),-12,"двойник выскочил")
    if n=="Дед Мороз":cue(a+.1,fade(cheer[:ix(1.2)],.1,.5),-22,"толпа")
    for x in(s["slot"],s["slot2"]):
        if x:cue(a+max(0,x[1]-.12),wh(.3,.01,.06),-17,"кирпич летит");cue(a+x[1]+.235,clack(),-5.5,"кирпич встал")
    if n=="Побег":[cue(a+.15+.35*k,fade(nz(.12,500,2600)*np.sin(np.pi*U(.12)/.12),.02,.04),-27,"простыня") for k in range(4)]
    if n=="Брат Тимка":cue(a+.24,fade(nz(.42,4200,9500)*np.interp(U(.42),[0,.05,.3,.42],[0,1,.7,0]),.02,.1),-25,"тсс")
    if n=="Один":cue(a+.25,breath(1.1,True,55,300),-12,"рык");[cue(a+.13+.26*k,boom(95,.09,30),-25,"шаги") for k in range(3)]
    if n=="Кровать пустая":cue(a+.14,wh(.45),-14,"одеяло")
    if n=="Когда я плакал":pass
    for x in(s["thump"] or []):cue(a+x,thumpw(),-7,"топот за стеной")
    if n=="Топал":cue(a+.62,wh(.25),-24,"ухо к стене")
    if n=="Выиграл":[cue(a+x,boom(70,.2),-17,"прыжок") for x in(.03,.46,.89)];cue(a+.02,fade(cheer[:ix(1.1)],.05,.4),-21,"стена радуется")
    if n=="Третий день":cue(a,fade(cheer[ix(.5):ix(2.2)],.03,.35),-13,"праздник");cue(a+.10,wh(.5),-16,"подбросили")
    if n=="Просто сидел":cue(a+.3,breath(1.2,True,80,420),-19,"вздох монстра")
    if n=="Не танцевал":cue(a+.25,breath(1.3,True,75,380),-15,"вздох монстра")
    if n=="За шкирку":cue(a+.03,fade(nz(.09,900,4200)*np.exp(-30*U(.09)),.001,.02),-17,"схватил");cue(a+.08,sl(.7),-12,"поднял")
    if n=="Развернул":cue(a+.12,wh(.45),-13,"развернул");cue(a+.90,boom(60,.3),-12,"поставил")
    if n=="Два раза":[(cue(a+.03+.52*k,wh(.42),-12,"ещё раз"),cue(a+.47+.52*k,boom(64,.25),-13,"поставил")) for k in(0,1)]
    if n=="Тимкин":cue(a+.04,clack(),-16,"прожектор")
    if n=="Замер":cue(a+.30,breath(.5,False,180,1500),-14,"монстр ахнул");cue(a+.36,boom(36,.9),-9,"узнал")
    if n=="Уже видел: Тимка":cue(a-.02,wh(.35),-18,"вспышка памяти")
    if n=="Открыл ворота":cue(a+.10,clack(),-15,"засов");cue(a+.33,creak(1.45),-13,"ворота");cue(a+.40,rumble(1.4,.2,.4),-14,"ворота тяжёлые")
    if n=="Ноги":[cue(a+x,fade(nz(.11,90,1100)*np.exp(-26*U(.11)),.002,.03),-17,"земля") for x in np.arange(.06,1.2,.353)]
    if n=="Не гора":z=s["rocks"];cue(a+z-.45,rumble(1.6,.35,.6),-6,"гора дрожит");cue(a+z,boom(30,1.4,3.5),-6,"веко");cue(a+z+.02,creak(.8,30,70),-16,"веко");[cue(a+z+.12+.13*k,fade(nz(.10,200,1900)*np.exp(-34*U(.10)),.001,.03),-18-k,"камни",rng.uniform(-.6,.6)) for k in range(6)]
    if n=="Она спит":cue(a+.10,breath(2.1,True,38,230),-8,"гора дышит")
    if n=="Победил":cue(a+.72,boom(32,.9),-8,"монстр осел")
    if n=="Его работа":cue(a+.15,breath(1.5,False,38,210),-13,"гора дышит")
    if n=="Обернулся":cue(a+.20,wh(.35),-20,"обернулся")
    if n=="Остановился":cue(a+1.40,creak(.45,34,80),-13,"веко открылось");cue(a+1.42,boom(28,.8,4),-6,"веко открылось")
    if n=="Глаз":
        u=U(1.9);br=sum(np.sign(np.sin(tau*f*u+p))*g for f,p,g in((41.2,0,1),(41.6,.7,.9),(61.8,.2,.6),(82.4,.4,.35)));br=lpf(np.tanh(br),np.float64(620))*np.interp(u,[0,.03,.5,1.9],[0,1,.7,0]);cue(a,fade(br,.004,.2),-6.5,"удар");cue(a,rumble(2.4,.05,1.),-9,"дрожь");cue(a+.40,sweep(.35,2100,520,6),-19,"зрачок")
    if n=="Танцуйте":
        cue(a,rumble(d,.1,.15),-15,"дрожь")
        for k in range(5):
            for x,g in((0,-14),(.17,-17)):cue(a+.05+.56*k+x,boom(47,.25,16),g,"сердце")
# ------------------------------------------------ сведение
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
for n,x in(("01-Voice",V),("02-Melody",M),("03-Dance-music",D),("04-Foley",X),("05-Ambience",A)):wav(f"audio/{n}.wav",x*g)
open("audio/timecodes.txt","w").write("\n".join(f"{a:7.2f}  {n}" for a,n in sorted(cues)))
G=20*np.log10(g)
def seg(x,a,b):
    try:return round(met.integrated_loudness(x[ix(a):ix(b)]*g),1)
    except Exception:return None
print("голос",round(vl+G,1));print("танцы",[(n,seg(D,a,b)) for n,a,b in wins])
for s in E["shots"]:
    a,b=s["t"],s["t"]+s["dur"]
    if b-a>=.95:print(f'{a:6.2f} {s["name"]:24} голос {seg(V,a,b)} мелодия {seg(M,a,b)} музыка {seg(D,a,b)} шумы {seg(X,a,b)} фон {seg(A,a,b)}')
