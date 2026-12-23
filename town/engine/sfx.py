"""Все шумы серий одним набором (поверх snd): from sfx import *; mix(19) → планы, MC, at_, feet; дальше cue(...), master()"""
import sys;sys.path.insert(0,"/home/claude/town")
from snd import *
import snd as SN,lib
r=np.random.default_rng(19)
def mix(n,mus,loud=3.6,shape=None,mute=(),lev=-11.5):
    """mus: {имя: танец библиотеки}. Загружает серию, ставит голос, музыку танцев и мелодию; mute — [(с,до)] тишина мелодии"""
    import os
    global sh,at_,MC,E,r
    os.chdir(f"/home/claude/ep{n:02d}");r=np.random.default_rng(n);E=load(f"/home/claude/ep{n:02d}/voice",{k:"lib:"+v for k,v in mus.items()});voice(None,.65);music(loud,shape);sh=k_.sh;at_=lambda s,x=0.:sh[s]["t"]+x;MC={k:lib.npz(v) for k,v in mus.items()};melody([(at_(*a),at_(*b)) for a,b in mute],lev);return E
def feet(s,fn,g=-14,name="шаги"):
    c=s["dance"] or s["song"];[cue(s["t"]+x,fn(),g,name,r.uniform(-.2,.2)) for x in steps(MC[c[0]],c[1],s["dur"])]
def every(a,d,per,fn,g,name,pan=0.,x0=.0):[cue(a+x,fn(i) if fn.__code__.co_argcount else fn(),g,name,pan if np.isscalar(pan) else pan[i%len(pan)]) for i,x in enumerate(np.arange(x0,d-.03,per))]
# ------------------------------------------------ мелочи
def tick(hi=True,k=1.):u=U(.09);f=2350 if hi else 1750;return fade(nz(.09,1800,8200)*np.exp(-95*u)*.8+np.sin(tau*f*u)*np.exp(-70*u)*.8+np.sin(tau*f*.31*u)*np.exp(-46*u)*.7*k,.0004,.02)
def click():u=U(.05);return room(fade(nz(.05,1500,9000)*np.exp(-190*u)+np.sin(tau*320*u)*np.exp(-110*u)*.8,.0004,.01),.3,.2)
def paper(d=.32):
    x=np.zeros(ix(d))
    for a in np.sort(r.uniform(0,d*.75,13)):i=ix(a);c=fade(nz(.035,1500,8800)*np.exp(-95*U(.035)),.0006,.01)*r.uniform(.4,1.)*np.exp(-3*a);m=min(len(c),len(x)-i);x[i:i+m]+=c[:m]
    return x
def scratch(d=.3,f=11.):u=U(d);return fade(nz(d,2100,7600)*(.35+.65*np.abs(np.sin(tau*f*.5*u)))**1.5*np.interp(u,[0,.03,d-.05,d],[0,1,.9,0]),.004,.03)
def drag(d=.6):u=U(d);return fade(nz(d,180,1700)*(.6+.4*np.sin(tau*23*u))*np.interp(u,[0,.08,d-.12,d],[0,1,.8,0]),.01,.08)
def rustle(d=.4):u=U(d);return fade(nz(d,1200,7500)*(.35+.65*np.abs(np.sin(tau*5*u+np.sin(tau*3*u))))*np.interp(u,[0,.06,d*.7,d],[0,1,.6,0]),.01,.08)
def crunchs(d=.16):u=U(d);x=np.zeros(len(u));[x.__setitem__(slice(ix(a),len(u)),x[ix(a):]+rng.normal(0,1,len(u)-ix(a))*np.exp(-90*u[:len(u)-ix(a)])*r.uniform(.4,1)) for a in np.sort(r.uniform(0,d*.7,9))];return lpf(hpf(x,700),6500)
def crunch(d=.32):u=U(d);x=np.zeros(len(u));[x.__setitem__(slice(ix(a),len(u)),x[ix(a):]+rng.normal(0,1,len(u)-ix(a))*np.exp(-55*u[:len(u)-ix(a)])*r.uniform(.4,1)) for a in np.sort(r.uniform(0,d*.7,8))];return room(lpf(hpf(x,120),4200),.3,.2)
def bub(f=420,d=.10):u=U(d);return fade(np.sin(tau*np.cumsum(np.interp(u,[0,d],[f,f*2.3]))/S)*np.exp(-20*u),.002,.03)
def drip(f=900):u=U(.12);return room(fade(np.sin(tau*np.cumsum(np.interp(u,[0,.12],[f,f*1.9]))/S)*np.exp(-34*u),.001,.03),.4,.3)
def squelch(d=.22):u=U(d);return fade(nz(d,200,1700)*(.5+.5*np.sin(tau*41*u))*np.exp(-9*u)+.7*np.sin(tau*np.cumsum(np.interp(u,[0,d],[230,90]))/S)*np.exp(-9*u),.003,.04)
def boing(d=1.1,f0=118):u=U(d);f=f0*(1+.9*np.exp(-5*u))*(1+.16*np.sin(tau*13*u)*np.exp(-1.6*u));x=np.sin(tau*np.cumsum(f)/S)+.5*np.sin(tau*np.cumsum(2.76*f)/S)*np.exp(-3*u)+.3*np.sin(tau*np.cumsum(5.4*f)/S)*np.exp(-6*u);return room(fade(x*np.exp(-2.6*u),.001,.1),.8,.35)
def spring(f=230):u=U(.28);return fade(np.sin(tau*np.cumsum(f*(1+.55*np.sin(tau*13*u)*np.exp(-6*u))*(1+.8*u))/S)*np.exp(-9*u)+.2*nz(.28,1200,4200)*np.exp(-20*u),.002,.03)
def clang(f=172,d=.9):u=U(d);return room(fade(sum(np.sin(tau*f*m*u+m)*np.exp(-c*u)*a for m,a,c in((1,1,6),(1.53,.8,8),(2.42,.6,10),(4.,.4,14),(6.57,.25,20)))+nz(d,200,3000)*np.exp(-50*u)*.8,.0008,.2),.6,.3)
def tink(f=2300,d=.35):u=U(d);return fade(sum(np.sin(tau*f*m*u)*np.exp(-c*u)*a for m,a,c in((1,1,11),(2.31,.45,17),(4.1,.2,26))),.0008,.05)
def bonk():u=U(.35);return fade(np.sin(tau*np.cumsum(np.interp(u,[0,.35],[520,180]))/S)*np.exp(-14*u)+nz(.35,300,2500)*np.exp(-60*u)*.5,.001,.05)
def tapw():u=U(.16);return room(fade(np.sin(tau*(150*u+1.*(1-np.exp(-60*u))))*np.exp(-32*u)+nz(.16,900,5000)*np.exp(-90*u)*.6,.0005,.04),.25,.2)
def knock():u=U(.22);return room(fade(np.sin(tau*(118*u+1.2*(1-np.exp(-60*u))))*np.exp(-24*u)*1.2+nz(.22,300,2600)*np.exp(-60*u)*.9,.0005,.04),.4,.28)
def splat():u=U(.34);return fade(nz(.34,160,1500)*np.exp(-13*u)*(1+.6*np.sin(tau*38*u))+np.sin(tau*np.cumsum(np.interp(u,[0,.34],[240,90]))/S)*np.exp(-11*u)*.5,.002,.06)
def splash(d=1.,big=1.):u=U(d);return SN.room(fade(nz(d,160,1500)*np.exp(-(4.4/big)*u)*1.3+nz(d,1500,8500)*np.exp(-(5.2/big)*u)*.6+boom(44/big**.4,d,5/big)*.9*big,.004,.2),.6,.25)
def wave(d,a=.4,b=.6):u=U(d);return fade((nz(d,140,900)*1.1+nz(d,900,5200)*.4)*np.sin(np.pi*np.clip(u/d,0,1))**.8,a*d*.5,b*d*.5)
def slurp(d=.34):u=U(d);f=np.interp(u,[0,d],[260,820]);x=nz(d,300,3600);return fade(np.sin(tau*np.cumsum(f)/S)*(.5+.5*np.sin(tau*31*u))*.6+x*(.4+.6*np.abs(np.sin(tau*23*u)))*.7,.02,.05)
def fire(d):u=U(d);return fade((nz(d,80,900)*1.2+nz(d,900,4200)*.35)*(.75+.25*np.sin(tau*13*u)*np.sin(tau*7.3*u)),.05,.12)
def hiss(d=.8,k=2.2):return fade(nz(d,2200,9000)*np.exp(-k*U(d)),.02,.2)
def kettle(d=1.2,f0=900,f1=2300):u=U(d);f=np.interp(u,[0,d*.7,d],[f0,f1,f1*1.03])*(1+.012*np.sin(tau*9*u));return room(fade((np.sin(tau*np.cumsum(f)/S)+.4*np.sin(tau*np.cumsum(f*1.5)/S)+.35*nz(d,1800,6500))*np.interp(u,[0,d*.5,d],[.05,1,.9]),.03,.12),.6,.25)
def horn(d=.42,f=392):u=U(d);return room(fade(lpf(sum(np.sign(np.sin(tau*f*m*u))*a for m,a in((1,.6),(1.26,.5))),2600)*np.interp(u,[0,.03,d*.86,d],[0,1,1,0]),.004,.04),.5,.2)
def servo(d,f0=240,f1=420,g=.35):u=U(d);f=np.interp(u,[0,d*.3,d*.8,d],[f0,f1,f1*.96,f0*.8]);return fade((np.sign(np.sin(tau*np.cumsum(f)/S))*.35+np.sin(tau*np.cumsum(f*2.01)/S)*.4+nz(d,900,4200)*g)*np.interp(u,[0,.04,d-.05,d],[0,1,.9,0]),.01,.04)
def metal(d=.7,f=172):u=U(d);return room(fade(sum(np.sin(tau*f*m*u+m)*np.exp(-c*u)*a for m,a,c in((1,1,7),(1.52,.7,9),(2.33,.6,12),(3.91,.4,18),(5.2,.25,26)))+nz(d,300,3800)*np.exp(-34*u)*1.2,.0008,.08),.5,.25)
def powerdown(d=.45,a=900,b=70):u=U(d);return fade(np.sin(tau*np.cumsum(np.interp(u,[0,d],[a,b]))/S)*np.exp(-2.5*u)+.25*nz(d,200,2400)*np.exp(-6*u),.002,.08)
def powerup(d=.5,a=120,b=1300):u=U(d);return fade(np.sin(tau*np.cumsum(a*(b/a)**(u/d))/S)*np.interp(u,[0,d*.8,d],[.3,1,0]),.004,.04)
def skid(d=.55):u=U(d);return fade(nz(d,180,2600)*np.interp(u,[0,.05,d*.7,d],[0,1,.6,0])+.5*rumble(d,.02,.1,140),.01,.08)
def scratchdisc(d=.32):u=U(d);f=300+900*np.abs(np.sin(tau*3.2*u));return fade(np.sin(tau*np.cumsum(f)/S)*.7+nz(d,900,5200)*(.4+.6*np.abs(np.sin(tau*3.2*u))),.002,.03)
def switch():u=U(.8);return room(fade(nz(.8,300,3800)*np.exp(-40*u)+np.sin(tau*(78*u+1.4*(1-np.exp(-50*u))))*np.exp(-9*u)*1.3,.0008,.2),.8,.35)
def twinkle():return room(sum(np.pad(ding(f,.7),(ix(.07*i),ix(.28)-ix(.07*i)))*a for i,(f,a) in enumerate(((1568,.7),(1976,.6),(2349,.6),(3136,.4)))),.8,.35)
def shing(d=.9):u=U(d);return room(fade(sum(np.sin(tau*f*u*(1+.004*np.sin(tau*5*u)))*np.exp(-k*u)*a for f,k,a in((3120,4,1),(4680,5,.7),(6240,7,.5),(7900,9,.35)))+nz(d,4000,11000)*np.exp(-22*u)*1.2,.0008,.1),.9,.35)
# ------------------------------------------------ голоса без слов
def vowel(f,F=((700,1.,90),(1100,.6,110),(2500,.25,160))):
    """гласная: f — частота по отсчётам; F — форманты (частота, сила, ширина)"""
    ph=np.cumsum(f)/S;x=np.zeros(len(f));m=np.mean(f)
    for k in range(1,26):
        w=sum(a*np.exp(-((k*m-c)/(b*1.6))**2) for c,a,b in F)+.05/k
        x+=np.sin(tau*k*ph)*w
    return x
def growl(f=300,d=.34,b=2400):u=U(d);g_=f*np.interp(u,[0,.06,d],[.85,1.12,.8]);x=sum(np.sin(tau*np.cumsum(g_*m)/S)*a for m,a in((1,1),(2,.8),(3,.6),(4,.45),(6,.2)));return room(fade(lpf(np.tanh(x*1.3)*(.75+.25*np.sin(tau*29*u)),b)*np.interp(u,[0,.03,d*.7,d],[0,1,.8,0]),.004,.05),.6,.25)
def giggle(f=420,n=5,per=.105,b=4200):
    x=np.zeros(ix(n*per+.12))
    for i in range(n):c=growl(f*(1+.10*np.sin(i*1.9)),.085,b)[:,0];j=ix(i*per);m=min(len(c),len(x)-j);x[j:j+m]+=c[:m]*(1-.10*i)
    return x
def giantlaugh(n=5,f=74,per=.20):
    x=np.zeros(ix(n*per+.5))
    for i in range(n):u=U(.19);g=f*(1.18-.05*i)*np.interp(u,[0,.19],[1.12,.86]);c=fade(vowel(g,((520,1.,130),(900,.7,140),(2100,.12,220)))*np.sin(np.pi*u/.19)**.7,.01,.03);j=ix(i*per);x[j:j+len(c)]+=c
    return room(x,1.1,.35)
def whine(d=.6,a=760,b=430):u=U(d);f=np.interp(u,[0,d*.25,d],[a*.85,a,b]);return room(fade((np.sin(tau*np.cumsum(f*(1+.02*np.sin(tau*7*u)))/S)+.35*np.sin(tau*np.cumsum(2*f)/S))*np.interp(u,[0,.06,d-.15,d],[0,1,.7,0]),.01,.1),.7,.3)
def gasp(d=.32):u=U(d);return fade(nz(d,700,4600)*np.sin(np.pi*np.clip(u/d,0,1)**.7)**1.4,.01,.05)
def snore(d=1.0):u=U(d);e=np.sin(np.pi*np.clip(u/d,0,1))**1.4;return room(fade(nz(d,90,900)*(.5+.5*np.sign(np.sin(tau*31*u)))*e+np.sin(tau*72*u)*(.5+.5*np.sin(tau*31*u))*e*.6,.02,.1),.5,.2)
def yawn(d=1.1,f=78):u=U(d);return room(fade(vowel(np.interp(u,[0,d*.4,d],[f*.9,f*1.35,f*.6]),((430,1.,130),(850,.6,140),(2100,.12,220))),.12,.25),1.,.35)
def shiver(d=.8):
    x=np.zeros(ix(d))
    for a in np.arange(0,d-.03,.052):i=ix(a);c=fade(nz(.02,1500,6500)*np.exp(-220*U(.02)),.0003,.006)*r.uniform(.6,1.);m=min(len(c),len(x)-i);x[i:i+m]+=c[:m]
    return x
def hic(f=520):u=U(.16);return room(fade(np.sin(tau*np.cumsum(np.interp(u,[0,.05,.16],[f*.7,f*1.5,f*.9]))/S)*np.interp(u,[0,.02,.09,.16],[0,1,.6,0])+nz(.16,700,3800)*np.exp(-60*u)*.35,.002,.02),.3,.2)
def sob(f=430,d=.34):u=U(d);return room(fade(vowel(f*np.interp(u,[0,.1,d],[1.,1.22,.78])*(1+.03*np.sin(tau*13*u)),((760,1.,110),(1250,.5,130),(2700,.2,180)))*np.sin(np.pi*np.clip(u/d,0,1))**.8,.02,.06),.6,.25)
def gull(d=.34,f=1500):u=U(d);g=f*np.interp(u,[0,d*.25,d],[.8,1.18,.72])*(1+.02*np.sin(tau*34*u));return room(fade(sum(np.sin(tau*np.cumsum(g*m)/S)*a for m,a in((1,1),(2,.6),(3,.3)))*np.sin(np.pi*u/d)**.7,.01,.06),.8,.3)
def murmur(d=1.,g=1.):p=_f_people();i=ix(r.uniform(6,20));return fade(p[i:i+ix(d)],.08,.2)
def _f_people():
    if "pp" not in SN._f:SN._f["pp"]=read(KIT+"people.mp3","highpass=f=120,lowpass=f=3600",1)
    return SN._f["pp"]
# ------------------------------------------------ музыкальные
def chord(fs,d=1.6):return room(sum(ding(f,d)*a for f,a in fs),.9,.3)
def pad(fs,d=2.2):u=U(d);x=sum(np.sin(tau*f*u+f)*(1+.3*np.sin(tau*.7*u+f))*.5+np.sin(tau*f*2.003*u)*.18 for f in fs);return room(fade(x*np.interp(u,[0,min(.35,d*.3),max(d*.6,d-.5),d],[0,1,.8,0]),.02,.3),.95,.5)
def wah(f,d=.42):u=U(d);g_=f*np.interp(u,[0,d],[1,.955]);x=sum(np.sin(tau*np.cumsum(g_*m)/S)*a for m,a in((1,1),(2,.6),(3,.42),(4,.25),(5,.15)));return room(fade(lpf(x,1100)*np.interp(u,[0,.04,d*.7,d],[0,1,.8,0])*(1+.12*np.sin(tau*5.5*u)),.006,.08),.7,.3)
def fail(a,g=-13):[cue(a+.24*i,wah(f,.22 if i<2 else .6),g,"провал") for i,f in enumerate((294,277,247))]
def tada(a,g=-11):cue(a,chord(((523,.7),(659,.6),(784,.55),(1047,.45)),1.4),g,"готово")
def sadch(a,g=-14):cue(a,chord(((523,.6),(622,.5),(784,.4)),1.5),g,"грустно")
def riser(d=1.,a=120,b=640):u=U(d);return fade((np.sin(tau*np.cumsum(a*(b/a)**(u/d))/S)*.6+nz(d,300,4200)*.5)*np.interp(u,[0,d*.92,d],[.02,1,0]),.05,.03)
