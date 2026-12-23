"""Помощники хронометража серий 19+: камера cv, позы, лица, движения предметов, танцы из библиотеки одной строкой.
from tl import *; go(19, dict(toc="toctoc", toc_b="toctoc_b"), dims, scale)"""
from act import *
from dims import *
import lib,sys
def go(n,mus,dims=None,scale=None,sp=1.28):
    """mus: {имя: танец библиотеки}"""
    global MUS
    MUS=mus;ep=f"/home/claude/ep{n:02d}";start(ep,ep+"/voice",sp,{k:"lib:"+v for k,v in mus.items()},dims or {},scale or {})
P_=lambda who,p,x,y=0.,rz=0,face=None,z=0.,sc=None,**k:A(who,p,(x,y,z),rz,sc,face or {},**k)
JW=lambda a=.05,b=.05,f=5.:(lambda t:a+b*abs(sin(t*f)))
IDL=lambda s=0.,**k:breath(dict(DN,**k),.02,1.+.13*s)
def cv(t0,d0,a0=0,h0=0,t1=None,d1=None,a1=None,h1=None,f=30,f1=None,**k):
    """камера: смотрит в точку t, стоит на расстоянии d под углом a от −Y (плюс — правее), выше точки на h; вторая четвёрка — конец движения"""
    t1=t1 or t0;d1=d0 if d1 is None else d1;a1=a0 if a1 is None else a1;h1=h0 if h1 is None else h1;q=lambda T,d,a,h:(T[0]+d*sin(rad(a)),T[1]-d*cos(rad(a)),T[2]+h);return C(q(t0,d0,a0,h0),t0,q(t1,d1,a1,h1),t1,f,f1,**k)
# ---------------------------------------------------------------- движения
rp=lambda t0,t1,a=0.,b=1.:(lambda t:a+(b-a)*sm((t-t0)/max(1e-6,t1-t0)))
eas=lambda t0,t1,a=0.,b=1.,p=3:(lambda t:a+(b-a)*eo((t-t0)/max(1e-6,t1-t0),p))
def fall(t0,t1,a,b):
    """падает с ускорением и чуть подпрыгивает"""
    def f(t):
        u=(t-t0)/(t1-t0)
        if u<=0:return a
        if u<1:return a+(b-a)*u*u
        w=t-t1;return b+(a-b)*.10*abs(sin(w*13))*np.exp(-9*w)
    return f
def pops(t0,s=1.,k=9.,w=17.,T=.09):
    """появляется с пружинкой: масштаб"""
    return lambda t:1e-4 if t<t0 else s*(min(1,(t-t0)/T)*(1+.32*np.exp(-k*(t-t0))*sin(w*(t-t0))))
osc=lambda a,f=1.,c=0.,ph=0.:(lambda t:c+a*sin(2*pi*f*t+ph))
def arc(p0,p1,h,t0,t1,then=None):
    """прыжок по дуге: loc(t)"""
    def f(t,D=0):
        u=min(1,max(0,(t-t0)/(t1-t0)));return tuple(a+(b-a)*u for a,b in zip(p0[:2],p1[:2]))+(p0[2]+(p1[2]-p0[2])*u+4*h*u*(1-u),)
    return f
def go_(p0,p1,t0=0.,t1=None):
    """идёт из p0 в p1 к концу плана (или за t0…t1)"""
    return lambda t,D:tuple(a+(b-a)*min(1,max(0,(t-t0)/((t1 or D)-t0))) for a,b in zip(p0,p1))
# ---------------------------------------------------------------- позы (Rx…Lz — кисти: R на экране слева)
ARMS=dict(DN,Rx=.42,Ry=-1.05,Rz=3.42,Lx=-.42,Ly=-1.16,Lz=3.16)                       # скрестил руки
HIPS=dict(DN,Rx=-1.18,Ry=-.34,Rz=2.95,Lx=1.18,Ly=-.34,Lz=2.95,Rex=-1.4,Lex=1.4)       # руки в боки
THINK=dict(DN,Rx=-.10,Ry=-1.02,Rz=4.62,Lx=.30,Ly=-1.02,Lz=3.25)                       # рука у подбородка
SHRUG=dict(DN,Rx=-1.95,Ry=-.95,Rz=3.75,Lx=1.95,Ly=-.95,Lz=3.75,np=4)
SALUTE=dict(DN,Rx=-.88,Ry=-.52,Rz=5.72)
CLASP=dict(DN,Rx=-.16,Ry=-1.12,Rz=3.95,Lx=.16,Ly=-1.12,Lz=3.95)                      # ладони вместе
HOLD=dict(DN,Rx=-.62,Ry=-1.42,Rz=3.45,Lx=.62,Ly=-1.42,Lz=3.45)                       # держит перед собой
GIVE=dict(DN,Rx=-.55,Ry=-2.0,Rz=3.75,Lx=.55,Ly=-2.0,Lz=3.75)
STAR=dict(DN,Rx=-2.35,Ry=-.2,Rz=5.3,Lx=2.35,Ly=-.2,Lz=5.3,rx=-1.15,lx=1.15)
OOPS=dict(DN,Rx=-.82,Ry=-.62,Rz=5.35,Lx=.82,Ly=-.62,Lz=5.35)                         # схватился за голову
MOUTH=dict(DN,Rx=-.28,Ry=-1.0,Rz=4.75,Lx=.28,Ly=-1.0,Lz=4.75)                        # прикрыл рот
PT=lambda s=1,z=4.4,y=-1.5,x=2.1,b=None:dict(b or DN,**(dict(Lx=x,Ly=y,Lz=z) if s>0 else dict(Rx=-x,Ry=y,Rz=z)))   # показывает: s>0 — вправо по экрану
SOFA=dict(SIT,hz=-.92,hpit=0,pit=-3,np=2,rx=-.55,lx=.55,ry=-1.95,ly=-1.95,ko=.25,Rx=-1.15,Ry=-1.05,Rz=2.35,Lx=1.15,Ly=-1.05,Lz=2.35)     # сидит на диване (сиденье z≈1.75: loc z=0, y у края сиденья)
CHR=dict(SOFA,hz=-.98,Rx=-.75,Ry=-1.55,Rz=2.7,Lx=.75,Ly=-1.55,Lz=2.7)
LAY=dict(DN,Rx=-1.35,Rz=2.6,Lx=1.35,Lz=2.6,rx=-.45,lx=.45)
def wag(b,s=1,f=3.2,a=.42,x=.95,y=-1.25,z=5.0):
    """грозит пальцем"""
    B=full(b);return lambda t:dict(B,**({"Lx":x+a*sin(2*pi*f*t),"Ly":y,"Lz":z-.10*abs(sin(2*pi*f*t))} if s>0 else {"Rx":-x+a*sin(2*pi*f*t),"Ry":y,"Rz":z-.10*abs(sin(2*pi*f*t))}))
def scared(s=0.,f=9.,b=None,a=.05):
    B=full(b or FEAR);return lambda t:dict(B,hx=a*sin(t*2*pi*f+s),rol=1.4*sin(t*2*pi*f*.9+s),hz=B["hz"]-.05+.03*sin(t*2*pi*f+1))
def flail(s=0.,f=2.6):
    """машет руками на бегу/в панике"""
    return lambda t:full(dict(DN,Rx=-1.7,Ry=-.5,Rz=5.4+.9*sin(2*pi*f*t+s),Lx=1.7,Ly=-.5,Lz=5.4-.9*sin(2*pi*f*t+s),rol=5*sin(2*pi*f*t+s),np=-6))
def runarms(per=.40,amp=1.1,**k):
    """бежит с поднятыми руками"""
    b=dict(DN,pit=8,np=-8,Rx=-1.5,Ry=-.5,Rz=5.7,Lx=1.5,Ly=-.5,Lz=5.7,**k);return walk(per,amp,0,b,0.)
def add_(p,**f):
    """к позе-функции добавить каналы: add_(IDL(), np=lambda t: …) (значения складываются)"""
    def g(t):
        o=dict(full(p(t)))
        for k,v in f.items():o[k]=(o[k] or 0)+(v(t) if callable(v) else v)
        return o
    return g
def tap_(p,per=.5,s="l",h=.34):
    """притопывает ногой"""
    def g(t):o=dict(full(p(t) if callable(p) else p));o[s+"z"]=max(0,sin(2*pi*t/per))*h;return o
    return g
nod=lambda p,f=1.6,a=9:add_(p,np=lambda t:a*abs(sin(pi*f*t)))
# ---------------------------------------------------------------- лица
SAY=lambda f=9.,**k:(lambda t:dict(k,op=k.get("op",.12)+.55*abs(sin(t*f))))
HAPPY=dict(smile=1.3,up=.55,op=.35);CALM=dict(smile=.35);SMUG=dict(smile=.8,squint=.45,up=.3);WOW=dict(wide=1.2,up=1.1,o=.8);SCR=dict(wide=1.2,up=1.1,sad=.7,op=.7);SADF=dict(sad=1.2,squint=.3,lookz=-.5);CRY=dict(sad=1.4,squint=.7,op=.5);MAD=dict(angry=1.,squint=.25,op=.2);BORED=dict(squint=.55,sad=.2);PROUD=dict(squint=.35,smile=.7,up=.5)
DF=(dict(smile=1.4,up=.6,op=.4),dict(smile=1.2,squint=.4),dict(op=.7,up=.9,smile=1.2),dict(smile=1.,blink=.0,up=.3))    # лица танцующих
# ---------------------------------------------------------------- танцы
def bt(k):return lib.beat(MUS[k])
def cut(k,beats=8,at=None):
    """(t0, длина) — начало чуть раньше доли, длина ровно в долях и в кадрах"""
    t0,d=lib.win(MUS[k],beats,at);d=round(beats*bt(k)*FPS)/FPS;return max(0.,round(t0-.03,3)),d
def D_(name,k,t0,dur,who,cam,face=None,loc=(0,0,0),rz=0,mates=(),extra=(),sc=None,opt=None,**kw):
    """танец крупно под полную музыку. mates: [(кто, вариант, (x,y,z), поворот, лицо, масштаб)] — в такт с главным"""
    E=[]
    for i,m in enumerate(mates):
        w,v,l,*r=m;v=v or k;t1=t0 if v==k else lib.same(MUS[k],t0,MUS[v]);E.append(A(w,mc=mc(v,t1,**(opt or {})),loc=l,rz=(r[0] if r else 0),face=(r[1] if len(r)>1 and r[1] else DF[(i+1)%4]),sc=(r[2] if len(r)>2 else None),**({"jaw":JW(.08,.12,6.)} if w in st.dims else {})))
    akw={"jaw":JW(.08,.12,6.)} if who in st.dims else {}
    return mdance(name,k,t0,dur,who,cam,face or DF[0],loc,rz,extra=E+list(extra),opt=opt,sc=sc,akw=akw,**kw)
def W_(who,k,t0,loc=(0,0,0),rz=0,face=None,sc=None,main=None,**o):
    """танцор внутри обычного плана (под словами): main — главный танец, чтобы попасть с ним в такт"""
    t1=t0 if not main or main==k else lib.same(MUS[main],t0,MUS[k]);return A(who,mc=mc(k,t1,**o),loc=loc,rz=rz,face=face or DF[1],sc=sc,**({"jaw":JW(.08,.12,6.)} if who in st.dims else {}))
def still(**k):
    """застывшие позы массовки: still(kos=(D_KOS,[поза,…])) → frozen.pkl, в сцене — frozen("kos",паспорт,размеры)"""
    import pickle;pickle.dump({n:[acted(p if callable(p) else (lambda t,q=full(p):dict(q)),D,np.array([0.]))[0] for p in P] for n,(D,P) in k.items()},open(st.ep+"/frozen.pkl","wb"))
    pickle.dump({n:D for n,(D,P) in k.items()},open(st.ep+"/frozen_dims.pkl","wb"))
def shots(keys=(),v=None):
    K=["set","on","light","sky","amb","hop","song","dance","drop","quake","tag",*keys];export([k for k in K if k not in("set","dance","song","drop","quake")],"-v" in sys.argv if v is None else v)
