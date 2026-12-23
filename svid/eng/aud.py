"""Звук «Свидетеля»: голос по ролям, гул (соль–ре, как в 1–3 сериях), дождь, шумы, сведение −14 LUFS. ElevenLabs здесь не нужен."""
import sys,os,subprocess
sys.path.insert(0,"/home/claude/town")
import numpy as np
from sfx import *
from scipy.signal import resample_poly
def band(x,a,b):return lpf(hpf(x,a),b)
def spk(x,a=380,b=3100,dr=2.4):
    """динамик: телефон, лифт, рация"""
    y=band(x,a,b);p=np.abs(y).max()+1e-9;return np.tanh(y/p*dr)*p*.75
def behind(x,f=950):return lpf(x,f)*1.5+lpf(x,2600)*.12
class Mix:
    def __init__(s,ep,fx=None,seed=4):
        """fx: {номер строки: функция(звук)}; роли обрабатываются сами"""
        s.ep=ep;s.N=N=ix(ep.dur)+ix(.02);s.V,s.X,s.A=[np.zeros((N,2)) for _ in range(3)];s.log=[];s.r=np.random.RandomState(seed);k_.N=N;fx=fx or {};s.dry=np.zeros(N);s.wet=np.zeros((N,2));P=ep.pieces
        lv={}
        for i in sorted({p[3] for p in P}):
            q=np.concatenate([p[0] for p in P if p[3]==i]).astype(float);z=q[np.abs(q)>.01];lv[i]=np.sqrt((z**2).mean()) if len(z)>ix(.05) else .1
        for a,t,r,i in P:
            if len(a)<10:continue
            x=fade(a.astype(float),.004,.012);g=db(-20)/lv[i]*(1. if r=="N" else {"M":.92,"V":.95,"P":.95,"C":.98,"D":.95,"R":.9,"G":.95,"O":.8,"L":.8}.get(r,1));x=x*g
            x=hpf(x,85);w=dict(N=.05,M=.09,V=.14,P=.14,C=.12,D=.12,R=.12,G=.05,O=.02,L=.10).get(r,.05)
            if i in fx:x=fx[i](x)
            elif r in "GOL":x=spk(x)
            j=ix(t);n=min(len(x),N-j);s.dry[j:j+n]+=x[:n];y=room(x[:n],.55 if r!="N" else .30,1.)*.30;m=min(len(y),N-j);s.wet[j:j+m]+=y[:m]*w/.12
        s.V=np.stack([s.dry]*2,1)+s.wet;s.vl=met.integrated_loudness(s.V);e=np.convolve(np.abs(s.dry),np.ones(ix(.18))/ix(.18),"same");s.act=np.clip(e/(np.percentile(e[e>1e-3],55)+1e-9),0,1);s.t=np.arange(N)/S
    def env(s,pts):p=np.array(pts,float);return np.interp(s.t,p[:,0],p[:,1])
    def bed(s,pts,g=-11.,tense=None):
        """гул под всей серией: pts — [(с, сила 0…1)], tense — то же для тревожной прослойки"""
        t=s.t;r=s.r;x=np.zeros((s.N,2));lf=lambda f,p:.72+.28*np.sin(tau*f*t+p)
        for f,a in ((49.,1.),(73.5,.62),(98.,.55),(147.,.20),(55.1,.22)):
            for c in (0,1):x[:,c]+=a*np.sin(tau*(f+(.13 if c else -.11))*t+f)*lf(.07+.013*(f%7),f+c)
        n=lpf(r.normal(0,1,(s.N,2)),260)*1.1;x+=n*lf(.11,1.)[:,None];e=s.env(pts);x*=e[:,None]
        if tense is not None:
            q=np.zeros((s.N,2))
            for f,a in ((207.7,.5),(220.,.42),(311.1,.26),(622.3,.10),(659.3,.08)):
                for c in (0,1):q[:,c]+=a*np.sin(tau*f*(1+.0011*np.sin(tau*.23*t+f))*t*(1.0009 if c else 1.)+f*c)*lf(.31,f+c)
            x+=lpf(q,1500)*.55*s.env(tense)[:,None]
        ref=met.integrated_loudness(x) if e.max()>0 else -30;s.A+=x*db(s.vl+g-ref)*db(-3.*s.act)[:,None]
    def rain(s,a,b,g=-14,inside=True,fa=.05,fb=.08):
        n=ix(b-a);r=s.r;x=r.normal(0,1,(n,2));y=band(x,500,7800)*.55+band(x,120,900)*.55
        for _ in range(int((b-a)*42)):
            i=r.randint(0,max(1,n-600));f=r.uniform(900,4200);u=np.arange(600)/S;y[i:i+600,r.randint(0,2)]+=np.sin(tau*f*u)*np.exp(-u*r.uniform(120,300))*r.uniform(.2,1.4)
        if inside:y=lpf(y,1500)*1.6
        y*=db(s.vl+g-met.integrated_loudness(y if n>ix(.5) else np.vstack([y]*(1+ix(.5)//max(n,1)))));y=fade(y,min(fa,(b-a)/3),min(fb,(b-a)/3));i=ix(a);m=min(n,s.N-i);s.A[i:i+m]+=y[:m]*db(-2.5*s.act[i:i+m])[:,None]
    def cue(s,t,x,g=-14.,name="",pan=0.,du=0.):
        """x — звук; g — пик в дБ относительно полной шкалы"""
        x=np.asarray(x,float)
        if x.ndim==1:x=np.stack([x*(1-max(0,pan)),x*(1+min(0,pan))],1)
        i=ix(t);j=max(0,-i);n=min(len(x),s.N-i)
        if n<=j:return
        y=x[j:n]*db(g)/(np.abs(x).max()+1e-9)
        if du:y=y*db(-du*s.act[i+j:i+n])[:,None]
        s.X[i+j:i+n]+=y;s.log.append((round(t,2),name))
    # --- готовые звуки
    def hit(s,t,g=-7.):s.cue(t,room(fade(boom(41,1.3,3.2)*1.2+nz(1.3,60,420)*np.exp(-7*U(1.3))*.5,.002,.4),.9,.3),g,"удар",du=2)
    def sting(s,t,g=-9.,d=2.2,hi=1.):
        u=U(d);x=sum(np.sin(tau*f*(1+.002*np.sin(tau*4.7*u+f))*u+f)*a for f,a in ((98,.8),(103.8,.7),(146.8,.4),(155.6,.35),(311,.20*hi),(329.6,.18*hi),(622,.07*hi)));x=np.tanh(x*.9)*np.exp(-1.5*u);s.cue(t,room(fade(x+boom(38,d,2.6)*1.1+nz(d,2000,7000)*np.exp(-26*u)*.35,.002,.6),1.2,.35),g,"аккорд страха",du=2.5)
    def heart(s,a,b,per=.95,g=-12.,rise=0.):
        t=a;k=0
        while t<b:
            q=(t-a)/max(b-a,1e-6);G=g+rise*q
            for o,v in ((0,0),(.19,-4)):s.cue(t+o,boom(52,.26,13)+nz(.26,60,180)*np.exp(-20*U(.26))*.3,G+v,"сердце")
            t+=per;k+=1
    def steps(s,ts,g=-15.,kind="shoe",pan=0.):
        for k,t in enumerate(ts):
            u=U(.16)
            if kind=="shoe":x=np.sin(tau*(92*u+.8*(1-np.exp(-60*u))))*np.exp(-34*u)*1.0+nz(.16,500,3400)*np.exp(-75*u)*.55
            elif kind=="run":x=np.sin(tau*(105*u+.8*(1-np.exp(-60*u))))*np.exp(-38*u)+nz(.16,700,4600)*np.exp(-70*u)*.8
            elif kind=="slip":x=nz(.16,300,2300)*np.exp(-40*u)*1.1+np.sin(tau*(150*u))*np.exp(-50*u)*.6+np.roll(nz(.16,900,3800)*np.exp(-60*u)*.7,ix(.045))
            elif kind=="bare":x=np.sin(tau*(110*u+.5*(1-np.exp(-50*u))))*np.exp(-42*u)+nz(.16,200,900)*np.exp(-60*u)*.4
            else:x=nz(.16,900,6500)*np.exp(-30*u)+nz(.16,200,1200)*np.exp(-40*u)*.7
            s.cue(t,room(fade(x,.001,.03),.5,.30),g+s.r.uniform(-1.5,1.),"шаг",pan+.12*(-1)**k)
    def bell(s,t,g=-17):
        """лифт: динь-дон 867 → 651 Гц"""
        for o,f in ((0,867),(.26,651)):u=U(.9);s.cue(t+o,room(fade((np.sin(tau*f*u)+.35*np.sin(tau*2.01*f*u)*np.exp(-6*u))*np.exp(-5*u),.002,.2),.6,.25),g,"лифт")
    def thunder(s,t,g=-10.):u=U(3.2);s.cue(t,room(fade(nz(3.2,35,260)*np.exp(-1.3*u)*(1+.6*np.sin(tau*3.1*u))+nz(3.2,200,1600)*np.exp(-9*u)*.5,.004,1.2),1.2,.3),g,"гром",du=3)
    def whoosh(s,t,d=.45,g=-17,up=True):u=U(d);w=np.sin(np.pi*u/d)**1.6;x=nz(d,300,1800)*np.linspace(1,.2,len(u))+nz(d,1500,7000)*np.linspace(.2,1,len(u));s.cue(t,fade((x if up else x[::-1])*w,.02,.05),g,"пролёт")
    def rise(s,t,d=1.2,g=-15,a=90,b=520):s.cue(t,riser(d,a,b),g,"нарастание",du=1.5)
    def click(s,t,g=-16):s.cue(t,click(),g,"щелчок")
    def ring(s,t,n=2,g=-18,per=2.,vib=False):
        """звонок телефона"""
        for k in range(n):
            if vib:u=U(.75);s.cue(t+k*per,lpf(np.sign(np.sin(tau*148*u))*.5+np.sin(tau*296*u)*.3,900)*(.8+.2*np.sin(tau*22*u)),g,"вибро")
            else:
                for i,f in enumerate((1319,1568,1760,2093,1760,1568)*2):u=U(.16);s.cue(t+k*per+i*.105,fade((np.sin(tau*f*u)+.3*np.sin(tau*2*f*u))*np.exp(-16*u),.002,.03),g,"звонок")
    def dial(s,t,n=2,g=-20):
        for k in range(n):u=U(1.);s.cue(t+k*1.35,fade(np.sin(tau*425*u),.01,.02)*(u<.62),g,"гудок")
    def master(s,out,lufs=-14.,pk_=-1.6,cg=0.):
        mixv=s.V*db(-17-s.vl);k=db(-17-s.vl);Y=mixv+(s.A)*k+s.X*db(cg)
        Y=hpf(Y,28);g=db(lufs-met.integrated_loudness(Y));Y=Y*g;th=db(pk_-1.2)
        for _ in range(3):
            a=np.abs(Y).max(1);n=ix(.006);m=minimum_filter1d(np.minimum(1,th/np.maximum(a,1e-9)),n*2+1);w=np.hanning(n*2+1);w/=w.sum();m=np.convolve(np.pad(m,n,mode="edge"),w,"valid");Y=Y*m[:,None];Y=Y*db(lufs-met.integrated_loudness(Y))
        Y=np.clip(Y,-db(pk_),db(pk_));Y=fade(Y,.004,.12);subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(S),"-ac","2","-i","-","-c:a","pcm_s16le",out],input=Y.astype("<f4").tobytes(),check=True)
        print("звук",out,"LUFS %.1f пик %.1f голос %.1f гул %.1f шумы %.1f"%(met.integrated_loudness(Y),20*np.log10(np.abs(Y).max()),met.integrated_loudness(mixv*g),met.integrated_loudness(s.A*k*g+1e-9),met.integrated_loudness(s.X*db(cg)*g+1e-9)))
