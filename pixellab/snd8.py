"""Звук PIXEL LAB: чиптюн (пульс, треугольник, шум) + шумы сцены. python3 snd8.py NN → out/PX-NN.wav"""
import numpy as np,sys,os,subprocess,wave
S=48000;D=32.;L=int(S*D);tau=2*np.pi;HERE=os.path.dirname(os.path.abspath(__file__));CUT=(0.,5.,13.,23.)
rg=np.random.default_rng(8)
def U(d):return np.arange(int(S*d))/S
def lp(x,f):
    from scipy.signal import butter,sosfilt
    return sosfilt(butter(2,min(.99,f/(S/2)),output="sos"),x)
def hp(x,f):
    from scipy.signal import butter,sosfilt
    return sosfilt(butter(2,f/(S/2),"high",output="sos"),x)
def fade(x,a=.002,b=.01):
    n=len(x);i,j=min(n,int(S*a)),min(n,int(S*b));x=x.copy()
    if i:x[:i]*=np.linspace(0,1,i)
    if j:x[-j:]*=np.linspace(1,0,j)
    return x
def ph(f,d):u=U(d);return np.cumsum(np.full(len(u),float(f)) if np.isscalar(f) else np.interp(u,np.linspace(0,d,len(f)),f))/S
def pulse(f,d,duty=.5,vib=0.):
    p=ph(f,d);p=p+vib*np.sin(tau*5.5*U(d));return np.where(p%1<duty,1.,-1.)-(2*duty-1)
def tri(f,d):p=ph(f,d)%1;return np.round((4*np.abs(p-.5)-1)*7.5)/7.5
def nz(d,rate=9000):
    n=int(S*d);k=max(1,int(S/rate));return np.repeat(rg.uniform(-1,1,n//k+2),k)[:n]
def env(x,k,a=.003):u=np.arange(len(x))/S;return fade(x*np.exp(-k*u),a,.012)
M=lambda m:440*2**((m-69)/12)
class Mix:
    def __init__(s):s.b={n:np.zeros((L,2)) for n in("mus","sfx")}
    def add(s,t,x,g=-12.,pan=0.,bus="sfx"):
        i=int(t*S);x=np.asarray(x);n=min(len(x),L-i)
        if n<=0 or i<0:return
        a=10**(g/20);s.b[bus][i:i+n,0]+=x[:n]*a*np.sqrt(.5*(1-pan))*1.2;s.b[bus][i:i+n,1]+=x[:n]*a*np.sqrt(.5*(1+pan))*1.2
MAJ,MIN,DOM=(0,4,7,12),(0,3,7,12),(0,4,7,10)
# тональность (корень баса MIDI) и четыре аккорда каждого ролика, рисунок арпеджио, характер мелодии
SONG={6:(45,((0,MIN),(8,MAJ),(3,MAJ),(10,MAJ)),(0,2,1,3,2,1,2,0),.25,3),7:(40,((0,MIN),(8,MAJ),(3,MAJ),(10,MAJ)),(0,1,2,3,3,2,1,2),.5,7),8:(38,((0,MIN),(8,MAJ),(3,MAJ),(10,MAJ)),(0,3,1,3,2,3,1,2),.125,11),9:(48,((0,MAJ),(9,MIN),(5,MAJ),(7,MAJ)),(0,2,3,2,1,2,3,1),.25,5),
10:(42,((0,MIN),(8,MAJ),(3,MAJ),(10,MAJ)),(0,2,3,1,0,2,3,2),.25,13),11:(36,((0,MIN),(8,MAJ),(5,MIN),(7,DOM)),(0,1,2,1,3,1,2,1),.125,17),12:(43,((0,MAJ),(9,MIN),(5,MAJ),(7,MAJ)),(0,1,2,3,2,1,2,3),.5,19),13:(41,((0,MAJ),(9,MIN),(5,MAJ),(7,MAJ)),(0,3,2,3,1,3,2,1),.25,23),
14:(47,((0,MIN),(8,MAJ),(3,MAJ),(10,MAJ)),(3,2,1,2,3,1,2,0),.5,29),15:(38,((0,MAJ),(7,MAJ),(9,MIN),(5,MAJ)),(0,1,2,3,2,3,1,2),.25,31)}
ST=.2;ORD=(0,1,2,3,0,1,2,3,1,3)
def music(m,n,mute=()):
    root,CH,AR,duty,seed=SONG[n];q=np.random.default_rng(seed);pent=(0,3,5,7,10) if CH[0][1]==MIN else (0,2,4,7,9);scale=[root+36+o*12+p for o in(0,1) for p in pent]
    R=[(1,0,0,1,0,0,1,0,1,0,1,0,0,0,0,0),(1,0,1,0,0,1,0,0,1,0,0,1,0,0,0,0),(1,0,0,0,1,0,1,0,1,1,0,0,1,0,0,0)];pat=R[seed%3];mot=[]
    cur=4
    for i in range(4):
        row=[]
        for s in pat:
            if s:cur=int(np.clip(cur+q.integers(-2,3),1,8));row.append(cur)
            else:row.append(None)
        mot.append(row)
    for b,c in enumerate(ORD):
        r,qual=CH[c];base=root+(r if r<8 else r-12);t0=b*16*ST
        for s in range(16):
            t=t0+s*ST;k=max(j for j in range(4) if t>=CUT[j]-.05)
            if any(a<=t<e for a,e in mute):continue
            nt=base+24+qual[AR[s%8]];m.add(t,env(lp(pulse(M(nt),ST*1.55,duty),5200),9.),-19 if s%4 else -17.5,-.28 if s%2 else .28,"mus");m.add(t+ST*1.5,env(lp(pulse(M(nt),ST*1.2,duty),2600),11.),-31,.45 if s%2 else -.45,"mus")
            if s in(0,6,8,14) or (k>=2 and s in(3,11)):m.add(t,fade(tri(M(base if s not in(6,14) else base+7),ST*(1.8 if s in(0,8) else .95)),.003,.04),-13,0,"mus")
            if k>=1 and s%2==0:m.add(t,env(hp(nz(.05,16000),5000),70),-29 if s%4 else -33,.15,"mus")
            if k>=1 and s in(4,12):m.add(t,env(hp(nz(.14,8000),1400),26),-24,0,"mus")
            if k>=3 and s in(0,8,10):m.add(t,env(np.sin(tau*ph([150,52,46],.16)),16),-13,0,"mus")
            v=mot[c][s]
            if k>=2 and v is not None:
                nl=scale[v]+(r if False else 0);cand=[base+36+a for a in qual]+[base+48+a for a in qual[:3]];nn=min(cand,key=lambda z:abs(z-nl)) if s%8==0 else nl;d=ST*(2.4 if s in(8,) else 1.5);m.add(t,fade(lp(pulse(M(nn),d,.25,.004 if d>.35 else 0),6500)*np.exp(-2.6*U(d)),.004,.05),-18,0,"mus");m.add(t+ST*1.5,fade(lp(pulse(M(nn),d*.8,.25),3000)*np.exp(-4*U(d*.8)),.004,.05),-29,.5,"mus")
# ------------------------------------------------ шумы
def blip(f=880,d=.08,duty=.25):return env(lp(pulse(f,d,duty),8000),18)
def cut_():
    x=np.zeros(int(S*.5));[x.__iadd__(np.pad(blip(M(76+a),.09),(int(S*.055*i),len(x)-int(S*.055*i)-int(S*.09)))) for i,a in enumerate((0,4,7,12))];y=hp(nz(.28,12000),1800)*np.sin(np.pi*np.linspace(0,1,int(S*.28)))**2;x[:len(y)]+=y*.35;return x
def whoosh(d=.4,a=400,b=3200):
    u=U(d);x=nz(d,20000);e=np.sin(np.pi*np.clip(u/d,0,1))**1.6;return lp(hp(x,a),b)*e
def boom(f=60,d=.9,k=4.):return env(np.sin(tau*ph([f*2.4,f,f*.8],d)),k)+env(lp(nz(d,3000),500),k*1.4)*.5
def ding(f=1318,d=1.):u=U(d);return fade((np.sin(tau*f*u)+.5*np.sin(tau*2.01*f*u)*np.exp(-6*u)+.25*np.sign(np.sin(tau*f*u))*np.exp(-14*u))*np.exp(-4.2*u),.001,.05)
def tap():return env(nz(.05,14000),70)+env(np.sin(tau*ph([420,180],.05)),50)*.9
def meow(d=.45,f=560):
    u=U(d);p=ph([f*.8,f*1.35,f*1.25,f*.7],d);x=(np.where(p%1<.3,1.,-1.)*.6+np.sin(tau*p)*.7)*np.interp(u,[0,.05,d*.7,d],[0,1,.8,0]);return lp(x,3400)
def crunch(d=.28,n=16):
    x=np.zeros(int(S*d))
    for i in range(n):a=int(rg.uniform(0,d*.7)*S);y=env(hp(nz(.03,9000),1200),110)*rg.uniform(.4,1.);x[a:a+len(y)]+=y[:len(x)-a]
    return x
def rumble(d,f=120,r=2400):return fade(lp(nz(d,r),f)*2.6,.25,.35)
def hum(d,f=100):u=U(d);return fade((np.sign(np.sin(tau*f*u))*.35+np.sin(tau*f*2*u)*.5+lp(nz(d,9000),900)*.25),.08,.12)
def wind(d,f=700):u=U(d);return fade(lp(hp(nz(d,16000),260),f)*(.75+.25*np.sin(tau*.7*u)),.2,.3)
def bub(f=420):return env(np.sin(tau*ph([f,f*2.1],.09)),22)
def zap(d=.5):u=U(d);return env(hp(nz(d,11000),900)*(.5+.5*np.sign(np.sin(tau*43*u+3*np.sin(tau*17*u)))),6)
def thunder(d=2.6):u=U(d);return fade(lp(nz(d,5200),900)*np.exp(-2.6*u)*1.6+lp(nz(d,1400),140)*np.exp(-1.1*u)*2.2*(.7+.3*np.sin(tau*3.1*u)),.002,.5)+np.pad(env(hp(nz(.3,12000),600),12),(0,int(S*d)-int(S*.3)))
def sonar(f=1480,d=.5):return env(np.sin(tau*f*U(d)),7)
def train(d):
    x=rumble(d,150,2600)
    for a in np.arange(.1,d-.2,.42):
        for o in(0,.09):i=int((a+o)*S);y=env(lp(nz(.09,5000),1500),36)*1.2;x[i:i+len(y)]+=y[:len(x)-i]
    return x
def rain(d):return fade(hp(nz(d,18000),2600)*.5,.3,.3)
def SFX(m,n):
    A=m.add
    for c in CUT[1:]:A(c-.02,cut_(),-15)
    A(31.55,whoosh(.42,300,2400),-24)
    if n==6:
        A(0,train(5.05),-9);[A(.35+i*.37,lp(zap(.18),1600),-26) for i in range(12)];A(5.1,lp(train(7.9),420),-19);[A(5.05+k/1.98,blip(1480,.05),-22,-.3) for k in range(16)]
        u=U(9.9);w=lambda c:np.sign(np.sin(tau*92*u+2*np.sin(tau*3.3*u)))*.4;A(13.1,fade(lp(w(1),700),.1,.2),-20,-.5);A(14.7,fade(lp(w(1)[:int(S*8.2)],1900),.3,.2),-21,.5)
        x=lp(np.sign(np.sin(tau*92*U(3.2)))*.4,1400)*np.interp(U(3.2),[0,1.8,3.2],[1,.8,0]);A(23.05,x,-17);A(26.0,ding(1046,1.2),-17);[A(27.7+i*.9,ding((784,988,1175,988)[i],.8),-22,.3*(-1)**i) for i in range(4)]
    if n==7:
        [A(i*1.25+.1,np.sin(tau*ph([70,58],.5))*np.exp(-6*U(.5)),-13) for i in range(4)]
        for a,f in((5.3,150),(7.0,150),(9.0,150)):A(a,boom(f*.5,.5,9),-9);A(a,whoosh(.7,300,2600),-22)
        A(6.65,boom(70,.4,10),-12);A(6.65,crunch(.2,10),-18);A(8.65,boom(70,.4,10),-12);A(8.65,crunch(.2,10),-18);A(11.4,ding(1318,1.2),-16);A(11.55,ding(1760,1.2),-18)
        for i in range(3):A(13.2+i*3.33,whoosh(1.4,400,2800),-20,-.3);A(14.9+i*3.33,np.sin(tau*ph([520,190],1.1))*np.exp(-1.6*U(1.1)),-22,.3);A(16.1+i*3.33,blip(988,.07),-18)
        [A(23.3+i*1.5,sonar(740,.8),-24,.4*(-1)**i) for i in range(6)]
    if n==8:
        A(0,hum(5.0),-21);[A(i+.02,blip(1760,.03),-26) for i in range(5)];A(5.05,hum(7.9,120),-24)
        for i,a in enumerate((.9,1.5,2.0,2.6,3.2,3.7,4.2)):A(5+a,zap(.12),-22,(-.4,.4)[i%2])
        for i in range(12):A(13.05+i*.833,blip((660,495)[i%2],.07,.5),-22,(-.4,.4)[i%2]);A(13.05+i*.833,whoosh(.25,500,2200),-28)
        for i in range(34):a=23.3+6.*(i/34)**.62;A(a,tap(),-27+7*(i/34),rg.uniform(-.5,.5))
        A(23.2,np.sin(tau*ph([180,720],5.6))*.5*np.interp(U(5.6),[0,1,5,5.6],[0,.6,1,0]),-29);A(29.25,hum(1.25),-21);[A(30.52+i*.17,ding(2093,.5),-10) for i in range(3)]
    if n==9:
        A(0,wind(5.1,1500),-13);A(.35,meow(.6,620),-12,.2);A(2.9,meow(.5,700),-15,.2);A(5,wind(8,700),-22);A(6.0,whoosh(.7,300,1800),-20);[A(7.6+i*.62,bub(380+40*i),-20) for i in range(7)];A(8.6,ding(1568,.8),-18)
        for c in(13.,18.):A(c+.7,whoosh(1.1,350,2600),-14,.4);A(c+2.5,whoosh(1.1,350,2600),-14,-.4);A(c+4.02,ding(1318,.8),-17);A(c+.1,meow(.3,660),-20)
        A(23.02,whoosh(.5,500,3600),-14);A(23.5,boom(92,.35,12),-9);A(23.5,tap(),-9);A(24.6,meow(.42,520),-13);A(27.4,boom(92,.35,12),-11);A(27.4,tap(),-11);A(29.6,meow(.6,500),-13)
        for i in range(20):A(29.9+i*.09,lp(nz(.05,2400),260)*np.hanning(int(S*.05)),-15)
    if n==10:
        for i in range(5):
            a=i*1.25-.56+.45*1.25
            if a>=0 and a<4.95:A(a,tap(),-8);A(a+.02,blip((988,1318,1175,1568,1760)[i],.12),-14)
        A(5.1,whoosh(1.3,300,2600),-15);[A(6.6+i*.42,blip(1318+(i%5)*110,.03),-26,rg.uniform(-.5,.5)) for i in range(15)];A(15.5,boom(110,.25,16),-12);[A(15.7+i*.21,bub(520+rg.uniform(-60,120)),-21,rg.uniform(-.3,.3)) for i in range(34)]
        A(16.,np.sin(tau*ph([700,430],2.))*.4,-26);[A(23.2+i*.24,blip(700+300*np.sin(i*.9),.04),-23,.5*np.sin(i*.7)) for i in range(22)];[A(28.9+i*.45,env(lp(pulse(150,.12,.5),900),14),-15) for i in range(6)];A(30.9,env(lp(pulse([220,130],.4,.5),1200),5),-15)
    if n==11:
        A(0,rain(23),-27);A(23,rain(9),-27);[A(i*.31+.1,env(hp(nz(.03,15000),4000),100),-22,rg.uniform(-.6,.6)) for i in range(16)];A(1.75,thunder(1.8)*.5,-17)
        [A(8.2+i*.12,blip(1046+60*i,.03),-24) for i in range(9)];A(9.4,np.sin(tau*ph([90,180],3.4))*.6*np.interp(U(3.4),[0,3.2,3.4],[0,1,0]),-22)
        for i in range(12):A(13+i*.85,zap(.22),-15 if i<9 else -18,.3*(-1)**i)
        A(19.6,np.sin(tau*ph([200,900],3.2))*.4*np.interp(U(3.2),[0,3.1,3.2],[0,1,0]),-23);A(23.1,zap(.35),-7);A(23.16,thunder(3.4),-4);A(28.0,zap(.35),-9);A(28.06,thunder(3.2),-6)
    if n==12:
        [A(.2+i*1.1,sonar(1480,.5),-22,(-.5,0,.5)[i%3]) for i in range(5)]
        [A(5.1+i*.4,blip(1975 if i%5 else 2637,.04),-22) for i in range(20)]
        for i,(a,d) in enumerate(((13.4,1.1),(16.,1.2),(18.6,1.35))):A(a,np.sin(tau*ph([1760,880],d))*.5*np.interp(U(d),[0,.05,d*.9,d],[0,1,.8,0]),-20,(-.4,0,.4)[i]);A(a+d,ding(1318+i*220,.8),-15,(-.4,0,.4)[i])
        for i in range(4):A(23.3+i*1.35,whoosh(.9,300,2000),-18);A(24.3+i*1.35,ding((784,988,1175,1568)[i],.7),-16)
        A(28.96,boom(130,.3,14),-8);A(28.96,tap(),-9);A(29.05,ding(2093,1.2),-15)
    if n==13:
        A(.02,crunch(.5,26),-10);A(2.4,crunch(.3,14),-14);[A(5.2+i*.46,bub(300+rg.uniform(0,260)),-20,rg.uniform(-.5,.5)) for i in range(16)];A(10.4,np.sin(tau*ph([400,160],1.2))*.5*np.exp(-1.2*U(1.2)),-20);A(13.2,fade(hp(nz(6.,18000),2600),.3,.6),-25);[A(13.6+i*.5,blip(523+40*i,.05),-22,.4*(-1)**i) for i in range(9)];A(19.1,ding(1568,.9),-16)
        for c in(23.,27.4,31.8):
            if c+.9<32:A(c+.35,whoosh(.5,400,3000),-17);A(c+.9,boom(95,.3,12),-8);A(c+.9,crunch(.45,30),-9,.4);A(c+.92,np.sin(tau*ph([170,330],.22))*np.exp(-8*U(.22)),-13,-.4);A(c+1.58,boom(120,.2,16),-16,-.4)
    if n==14:
        A(0,hum(5.,100),-27);A(.05,env(lp(nz(.3,4000),1200),12),-14);[A(.5+i*.55,ding(2093+(i%3)*300,.5),-25,rg.uniform(-.4,.4)) for i in range(8)];[A(5.2+i*.17,bub(rg.uniform(300,700)),-20,rg.uniform(-.6,.6)) for i in range(45)]
        for i in range(5):c=13+1.0+i*2.027;A(c-.75,env(lp(nz(.7,3000),700)*np.linspace(.2,1,int(S*.7)),.6),-15);A(c,boom(85,.3,12),-10);A(c+.03,fade(hp(nz(.5,16000),3200),.02,.3),-23,.5)
        A(23,hum(9.,100),-25);[A(23.1+i*.571,boom(70,.16,22),-17) for i in range(15)];[A(23.5+i*.62,bub(420+(i%4)*60),-25) for i in range(13)]
    if n==15:
        A(0,wind(5.1,900),-16);A(0,rumble(5.1,190,3000),-17);A(5,wind(8.1,1900),-19);A(7.7,whoosh(1.,500,1800),-17,.5);[A(8.2+i*.77,blip(392,.05,.5),-24,.4) for i in range(6)];A(13,wind(10,700),-24);[A(13.2+i*1.57,np.sin(tau*ph([150,230],.7))*np.sin(np.pi*np.linspace(0,1,int(S*.7))),-17) for i in range(6)]
        A(23,wind(9,900),-17);A(23,rumble(9,190,3000),-18);A(23.35,np.sin(tau*ph([330,660],1.))*.6*np.interp(U(1.),[0,.1,.9,1],[0,1,.8,0]),-17,-.3);A(23.35,np.sin(tau*ph([330,165],1.))*.6*np.interp(U(1.),[0,.1,.9,1],[0,1,.8,0]),-17,.3);A(25.2,ding(1175,.8),-17);A(27.4,ding(880,.8),-18)
def make(n,lufs=-15.):
    m=Mix();rg.bit_generator.state=np.random.default_rng(n).bit_generator.state;music(m,n);SFX(m,n)
    x=m.b["mus"]*10**(-1.5/20)+m.b["sfx"];x=np.tanh(x*1.1)/1.1;x[:240]*=np.linspace(0,1,240)[:,None];x[-960:]*=np.linspace(1,0,960)[:,None];tmp=f"{HERE}/out/_{n:02d}.wav";os.makedirs(f"{HERE}/out",exist_ok=True)
    def save(p,y):
        with wave.open(p,"wb") as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(S);w.writeframes((np.clip(y,-1,1)*32767).astype("<i2").tobytes())
    def loud(p):
        e=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",p,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr;t=e[e.rindex("Summary"):];return float(t.split("I:")[1].split("LUFS")[0]),float(t.split("Peak:")[1].split("dBFS")[0])
    save(tmp,x*.5);i,p=loud(tmp);g=10**((lufs-i)/20)*.5;y=x*g;lim=10**(-1.6/20);pk=np.abs(y).max()
    if pk>lim:
        from scipy.ndimage import maximum_filter1d,uniform_filter1d
        e=maximum_filter1d(np.abs(y).max(1),int(S*.006));gr=np.minimum(1,lim*.97/np.maximum(e,1e-9));gr=uniform_filter1d(gr,int(S*.006));y=y*gr[:,None];y=np.clip(y,-lim,lim)
    save(f"{HERE}/out/PX-{n:02d}.wav",y);os.remove(tmp);print(n,"LUFS/пик",loud(f"{HERE}/out/PX-{n:02d}.wav"))
if __name__=="__main__":[make(int(a)) for a in sys.argv[1:]]
