"""Игра и хронометраж серий «В этом городе»: озвучка → планы → позы, танцы с живых людей, камеры. Серия делает from act import *; start(...); add(...); mdance(...); export()."""
import json,pickle,sys,os,numpy as np
sys.path.insert(0,"/home/claude/town")
import dances as d,rigmap as R,lib
from facelife import fx,face_anim
rad=np.radians;sin=np.sin;cos=np.cos;pi=np.pi;FPS=30
class _S:pass
st=_S()
def start(ep,vo,sp=1.2,mocap=None,dims=None,scale=None,n=None):
    """ep — папка серии; vo — папка озвучки (01.json…); mocap={имя:файл_3d.npz} или {имя:"lib:танец"} из библиотеки (lib.py); dims={персонаж:размеры}; scale={персонаж:масштаб}"""
    st.ep,st.vo,st.sp=ep,vo,sp;st.T=0.;st.win={};st.voice=[];st.shots=[];st.dims=dims or {};st.scale=scale or {}
    st.W={f[:-5]:json.load(open(vo+"/"+f))["words"] for f in sorted(os.listdir(vo)) if f.endswith(".json")}
    st.mc={k:R.load(lib.npz(f) if f.startswith("lib:") else f"{ep}/hum/{f}_3d.npz") for k,f in (mocap or {}).items()};st.libopt={k:lib.opt(f) for k,f in (mocap or {}).items() if f.startswith("lib:")};_MC.clear();st.used={k:[0]*len(v) for k,v in st.W.items()}
now=lambda:st.T
def wdur(f,a,b):w=st.W[f];return (w[b]["endMs"]-w[a]["startMs"])/1000/st.sp
def wat(f,i,a=0):w=st.W[f];return (w[i]["startMs"]-w[a]["startMs"])/1000/st.sp      # когда звучит слово i внутри фразы, начатой словом a
def add(name,vo=None,pre=.03,post=.07,dur=None,**k):
    """vo: [(файл, слово_с, слово_по[, пауза перед])]; свойства плана — в **k"""
    T=st.T;t=T+pre
    for f,a,b,*g in vo or []:
        w=st.W[f][a:b+1];s=w[0]["startMs"]/1000;e=w[-1]["endMs"]/1000;t+=g[0] if g else 0
        for i in range(a,b+1):st.used[f][i]+=1
        st.voice.append(dict(at=t,file=f,s=max(0,s-.04),e=e+.05,words=[dict(t=x["text"],a=t+(x["startMs"]/1000-s)/st.sp,b=t+(x["endMs"]/1000-s)/st.sp) for x in w]));t+=(e-s)/st.sp
    D=(t+post-T) if dur is None else dur;n=max(4,round(D*FPS));a=round(T*FPS);k.update(name=name,f0=a+1,n=n,t=a/FPS,dur=n/FPS,voend=t-T);st.shots.append(k);st.T=(a+n)/FPS;return k
seq=lambda *k:d.track(list(k))
sm=lambda x:(lambda u:u*u*(3-2*u))(min(1.,max(0.,x)))
eo=lambda x,p=3:1-(1-min(1.,max(0.,x)))**p
DN=dict(Rx=-1.45,Ry=-.1,Rz=2.57,Lx=1.45,Ly=-.1,Lz=2.57);HU=dict(Rx=-1.75,Ry=-.3,Rz=6.3,Lx=1.75,Ly=-.3,Lz=6.3)
LO=dict(pit=14,np=10,Rx=-2.4,Ry=-.6,Rz=2.6,Lx=2.4,Ly=-.6,Lz=2.6,rx=-.9,lx=.9,ko=.5,hz=-.12)
SIT=dict(hz=-2.02,hpit=6,pit=27,np=20,Rx=-.80,Ry=-1.95,Rz=.62,Lx=.72,Ly=-1.80,Lz=.60,rx=-1.25,ry=-2.5,lx=1.25,ly=-2.5,ko=1.15)
EDGE=dict(DN,hz=-1.2,pit=6,Rx=-1.1,Ry=-.7,Rz=1.75,Lx=1.1,Ly=-.7,Lz=1.75,rx=-.5,ry=-1.5,rz=.05,lx=.5,ly=-1.5,lz=.05,ko=.2)      # сидит на краю
HUG=dict(DN,hz=-1.62,hpit=-8,pit=24,np=18,Rx=-.55,Ry=-1.75,Rz=1.95,Lx=.55,Ly=-1.75,Lz=1.95,rx=-.45,ry=-1.55,lx=.45,ly=-1.55,ko=.35)     # обнял колени
CROUCH=dict(DN,hz=-1.05,pit=26,np=-14,Rx=-1.3,Ry=-.9,Rz=1.9,Lx=1.3,Ly=-.9,Lz=1.9,rx=-.6,lx=.6,ry=-.2,ly=.15,ko=.8)
FEAR=dict(DN,Rx=-1.0,Ry=-1.0,Rz=3.4,Lx=1.0,Ly=-1.0,Lz=3.4,np=4);SHY=dict(DN,Rx=-.55,Ry=-1.15,Rz=2.9,Lx=.55,Ly=-1.15,Lz=2.9,np=14,pit=5)
SAD=dict(sad=1.15,squint=.35,lookz=-.5)
def full(b):
    o=dict(d.BASE);o.update(b)
    for a,s,m in(("hyaw","yaw",.55),("hpit","pit",.35),("hrol","rol",-.25)):
        if o[a] is None:o[a]=m*o[s]
    return o
def breath(base,hz=.035,f=1.1):
    b=full(base)
    def g(t):
        o=dict(b);q=sin(t*2*pi*f);o["hz"]+=hz*q-hz
        for h in("Rz","Lz"):o[h]+=hz*2*sin(t*2*pi*f-.7)
        o["hx"]+=.05*sin(t*1.9);o["nr"]+=3.2*sin(t*1.5+.6);o["rol"]+=1.6*sin(t*1.9-.5);return o
    return g
shake=lambda b,f=5,a=.05:breath(b,a,f)
sit=lambda **k:breath(dict(SIT,**k),.05,.33)
def walk(per=.62,amp=.75,sneak=0.,base=None,sw=1.):
    """шаг на месте: per — секунд на два шага; движение вперёд задаёт loc"""
    b=full(base or DN)
    def g(t):
        o=dict(b);p=2*pi*t/per
        for s,ph in(("r",0),("l",pi)):o[s+"z"]=max(0,sin(p+ph))*(.42+.5*sneak)
        o["ry"],o["ly"]=-amp*cos(p),amp*cos(p);o["hz"]=b["hz"]-.10-.35*sneak+.07*cos(2*p);o["hx"]=b["hx"]+.07*sin(p);o["rol"]=b["rol"]+3.5*sin(p);o["yaw"]=b["yaw"]+7*cos(p)*sw;o["hyaw"]=-6*cos(p);o["nr"]=b["nr"]-2.5*sin(p)
        if sw:o["Ry"]=b["Ry"]+.75*amp*cos(p)*sw;o["Ly"]=b["Ly"]-.75*amp*cos(p)*sw;o["Rz"]=b["Rz"]+.12*abs(cos(p));o["Lz"]=b["Lz"]+.12*abs(cos(p))
        o["ko"]=.2+.5*sneak;return o
    return g
run=lambda per=.42,amp=1.05,**k:walk(per,amp,0,dict(DN,pit=10,np=-6,Rx=-1.35,Rz=3.1,Lx=1.35,Lz=3.1,**k),1.25)
mix=lambda a,b,t0,t1:(lambda t:(lambda w:{k:(full(a(t))[k] or 0)*(1-w)+(full(b(t))[k] or 0)*w for k in d.CH})(sm((t-t0)/(t1-t0))))
def joy(t,P=.86,ph=.30):
    """присед → прыжок звездой, руки ведут"""
    p=(t/P+ph)%1;c=np.sin(np.pi*p/.40)**1.3 if p<.40 else 0.;x=(p-.40)/.60;u=4*x*(1-x) if p>=.40 else 0.;v=sm((p-.24)/.32)*sm((1.04-p)/.30);w=min(1,u*3)
    return full(dict(HU,hz=1.8*u-.60*c,rz=1.8*u+.16*v*w,lz=1.8*u+.16*v*w,rx=-.55-.75*v*w,lx=.55+.75*v*w,ry=.45*v*w,ly=.45*v*w,Rx=-1.6-.75*v,Lx=1.6+.75*v,Ry=-.5+.2*v,Ly=-.5+.2*v,Rz=3.2+3.0*v+1.4*u-.5*c,Lz=3.2+3.0*v+1.4*u-.5*c,np=-10*v+8*c,pit=14*c-4*v,ko=.25+.9*c,rol=5*sin(t*7)))
laugh=lambda ph=0:(lambda t:full(dict(EDGE,hz=-1.2+.06*abs(sin(t*11+ph)),pit=4+7*sin(t*11+ph),np=-10+8*sin(t*11+ph),nr=7*sin(t*3+ph),Rx=-.6,Ry=-1.15,Rz=3.0+.10*sin(t*11),Lx=.7,Ly=-1.1,Lz=2.9,rol=5*sin(t*3.3+ph))))
LAUGH=lambda t:dict(blink=.92,smile=1.3,op=.75+.35*sin(t*22),up=.5)
def A(who,p=None,loc=(0,0,0),rz=0,sc=None,face=None,**k):return dict(who=who,pose=breath(p,.02,1.) if isinstance(p,dict) else p,loc=loc,rz=rz,sc=st.scale.get(who,1.) if sc is None else sc,face=face or {},**k)
C=lambda p0,l0,p1,l1,f0=35,f1=None,**k:dict(p0=p0,l0=l0,p1=p1,l1=l1,f0=f0,f1=f1 or f0,**k)
def orb(c,phi,d0,z0,tz0,d1,z1,tz1,f,f1=None,dphi=.88):
    """камера вокруг точки c: phi — угол от −Y"""
    a,b=rad(phi),rad(phi*dphi);q=lambda a,r,z:(c[0]+r*sin(a),c[1]-r*cos(a),z);return C(q(a,d0,z0),(c[0],c[1],tz0),q(b,d1,z1),(c[0],c[1],tz1),f,f1)
mc=lambda clip,t0,**o:dict(clip=clip,t0=t0,opt=o)
def mdance(name,clip,t0,dur,who,cam,face,loc=(0,0,0),rz=0,song=None,extra=(),opt=None,sc=None,akw=None,**k):
    st.win.setdefault(clip,(t0,t0+dur))
    return add("Танец: "+name,dur=dur,actors=[A(who,mc=mc(clip,t0,**(opt or {})),loc=loc,rz=rz,face=face,sc=sc,**(akw or {}))]+list(extra),cam=cam,drop=(song or clip,t0,0.),dance=(clip,t0),**k)
# ================================================================ сборка
_MC={}
def mc_seq(clip,D,key,t0,n,opt):
    opt={**st.libopt.get(clip,{}),**opt}      # у танцев из библиотеки настройки переноса уже подобраны
    k=(clip,key,tuple(sorted(opt.items())))
    if k not in _MC:                 # танцор держится середины кадра: вычитаем средний сдвиг за главный кусок
        H=st.mc[clip];P=R.clip(H,D,0,float(H["T"][-1]),**opt);a,b=st.win.get(clip,(0,99));W=np.array([p["hips"][0][:2] for p in P[int(a*FPS):max(int(a*FPS)+2,int(b*FPS))]]);c=np.array([*(.5*(W.min(0)+W.max(0))),0.]);_MC[k]=[{b_:(np.asarray(v[0])-c,*v[1:]) for b_,v in p.items()} for p in P]
    P=_MC[k];i0=int(round(t0*FPS))
    if i0<0 or i0+n>len(P)+1:print("  ! съёмка короче плана:",clip,round(t0,2),"+",round(n/FPS,2),"из",round(len(P)/FPS,2))
    return [P[min(len(P)-1,max(0,i0+i))] for i in range(n)]
def orth(M):
    U,_,Vt=np.linalg.svd(M);Q=U@Vt
    if np.linalg.det(Q)<0:U[:,-1]*=-1;Q=U@Vt
    return Q
def blendp(a,b,w):return {k:((1-w)*a[k][0]+w*b[k][0],orth((1-w)*a[k][1]+w*b[k][1]),(1-w)*a[k][2]+w*b[k][2]) for k in a}
def acted(fn,D,t):
    """сыгранная поза: решатель + вторичное движение + снятие одиночных щелчков"""
    po=d.solve_seq(fn,D,t)
    for b in po[0]:
        Rm=[p[b][1] for p in po]
        for _ in range(2):
            v=[np.degrees(np.arccos(np.clip((np.trace(Rm[i+1].T@Rm[i])-1)/2,-1,1))) for i in range(len(Rm)-1)];hot={j for i in range(1,len(v)-1) if v[i]>45 and v[i]>2*max(v[i-1],v[i+1]) for j in(i,i+1)};N=list(Rm)
            for j in hot:N[j]=orth(.5*Rm[j]+.25*(Rm[max(0,j-1)]+Rm[min(len(Rm)-1,j+1)]))
            Rm=N
        for p,q in zip(po,Rm):p[b]=(p[b][0],q,p[b][2])
    return po
def nf(v):return tuple(nf(x) for x in v) if isinstance(v,(tuple,list,np.ndarray)) else v if isinstance(v,str) or v is None else float(v)
def call_(f,x,D):
    try:return f(x,D)
    except TypeError:return f(x)
def ev(v,t,D):
    """функции (t[, длина]) → список значений по кадрам; словари и кортежи — вглубь"""
    if callable(v):return [nf(call_(v,x,D)) for x in t]
    if isinstance(v,dict):return {k:ev(x,t,D) for k,x in v.items()}
    if isinstance(v,tuple) and any(callable(x) for x in v):return tuple(ev(x,t,D) for x in v)
    return v
def export(keys=(),verbose=False):
    """ключи keys попадают в ep.json (для звука и титров); всё — в ep.pkl (для сцены)"""
    out=[]
    for s in st.shots:
        n=s["n"];t=np.arange(n)/FPS;done={};o={k:ev(v,t,s["dur"]) for k,v in s.items() if k!="actors"};o["actors"]=[]      # функции (t, длина) → ряд значений
        for a in s.get("actors",[]):
            who=a["who"];D=st.dims.get(who,d.D_H);key=str(id(D))
            if a.get("mc"):po=[dict(p) for p in mc_seq(a["mc"]["clip"],D,key,a["mc"]["t0"],n,a["mc"]["opt"])]
            else:po=acted(a["pose"],D,t)
            if a.get("blend"):
                clip,t1,w=a["blend"]
                if w>0:m=int(w*FPS);B=mc_seq(clip,D,key,t1,1,{})[0];po=[blendp(p,B,sm((i-(n-m))/m)) for i,p in enumerate(po)]      # в конце перетекает в танец
                else:m=int(-w*FPS);B=mc_seq(clip,D,key,t1,n,{});po=[blendp(B[i],p,sm(i/m)) for i,p in enumerate(po)]             # начинает танцем и выходит из него
            if a.get("frz") is not None:k_=int(round(a["frz"]*FPS));po=[po[min(i,k_)] for i in range(n)]      # «морская фигура, замри»: с этого кадра поза не меняется
            f=a["loc"];loc=[tuple(f(x,s["dur"])) if callable(f) else tuple(f) for x in t];rzv=[a["rzf"](x,s["dur"]) if "rzf" in a else a["rz"]+a.get("spin",0)*x for x in t]
            if a.get("grip"):          # кисть согнута: когти/пальцы вниз
                for hb in a.get("griphand","hdR").split():
                    for i,x in enumerate(t):
                        w=a["grip"](x)
                        if w>0:P_,R_,k_=po[i][hb];po[i][hb]=(P_,orth((1-w)*R_+w*np.eye(3)),k_)
            h=a.get("hang")            # висит в лапе: hang=dict(by=кто, off=(x,y,z) в мире, neck=высота воротника, until=с)
            if h:
                pb,lb,rb,sb=done[h["by"]];hb=h.get("hand","hdR");L2=[]
                for i in range(n):
                    a_=rad(rb[i]);Rz=np.array([[cos(a_),-sin(a_),0],[sin(a_),cos(a_),0],[0,0,1]]);p=Rz@np.array(pb[i][hb][0])*sb+np.array(lb[i])+np.array(h.get("off",(0,-1.,-3.55)));z=max(h.get("floor",.22),p[2]-h.get("neck",4.95)*a["sc"]);r_=rad(rzv[i]);L2.append((float(p[0]+.52*a["sc"]*sin(r_)),float(p[1]-.52*a["sc"]*cos(r_)),float(z)))
                if h.get("until") is not None:k=int(h["until"]*FPS);fl=h.get("floor",.22);L2=[L2[i] if i<=k else (L2[k][0],L2[k][1],fl+(L2[k][2]-fl)*max(0,1-(i-k)/3)) for i in range(n)]
                if h.get("smooth"):k=int(h["smooth"]);Q_=np.array(L2);K1=np.hanning(2*k+3)[1:-1];K1/=K1.sum();L2=[tuple(x) for x in np.stack([np.convolve(np.pad(Q_[:,i],k,mode="edge"),K1,"valid") for i in range(3)],1)]
                loc=L2
            ha=a.get("handat")         # кисть в момент t стоит в точке: handat=((x,y,z), t[, кость])
            if ha:
                i=min(n-1,int(ha[1]*FPS));hb=ha[2] if len(ha)>2 else "hdR";a_=rad(rzv[i]);Rz=np.array([[cos(a_),-sin(a_),0],[sin(a_),cos(a_),0],[0,0,1]]);sh=np.array(ha[0])-(Rz@np.array(po[i][hb][0])*a["sc"]+np.array(loc[i]));loc=[tuple(np.array(l)+sh) for l in loc]
            rxv=None
            if a.get("flip"):          # поворот всего тела вокруг таза: flip(t) → градусы (плюс — кувырок вперёд, минус — назад)
                rxv=[float(a["flip"](x)) for x in t];hc=a.get("fliph",D["hipz"]+.3)*(a["sc"] if np.isscalar(a["sc"]) else 1);L2=[]
                for i in range(n):
                    b_=rad(rxv[i]);a_=rad(rzv[i]);dy,dz=hc*sin(b_),hc*(1-cos(b_));L2.append((loc[i][0]-dy*sin(a_),loc[i][1]+dy*cos(a_),loc[i][2]+dz))
                loc=L2
            if a.get("rxf"):rxv=[float(a["rxf"](x)) for x in t]      # наклон вокруг X от стоп (бег по шару)
            done[who]=(po,loc,rzv,a["sc"])
            jaw=a.get("jaw");jaw=[float(jaw(x)) for x in t] if callable(jaw) else [.25+.25*abs(sin(x*2*pi/.88)) for x in t] if who in st.dims and who not in("moon",) else None
            mo=who in st.dims and who not in("moon",);FA=face_anim(a.get("face"),po,t,s["f0"]*7+sum(map(ord,who)),mo,auto=not s.get("noblink"))
            o["actors"].append(dict(who=a.get("as",who),poses=po,loc=loc,rz=rzv,sc=[float(a["scf"](x)) for x in t] if "scf" in a else a["sc"],jaw=jaw,face=FA,rx=rxv,**{k:(ev(a[k],t,s["dur"]) if k=="tag" and isinstance(a[k],dict) else a[k]) for k in("eyepos","tag") if k in a}))
        out.append(o)
    E=round(st.T*FPS);pickle.dump(dict(shots=out,DIM=dict(st.dims,human=d.D_H),end=E),open(st.ep+"/ep.pkl","wb"))
    K=["name","f0","n","t","dur","voend","sfx","drop","dance","song","set","night","dawn","thump","door","quake","rocks",*keys]
    json.dump(dict(fps=FPS,end=st.T,frames=E,sp=st.sp,voice=st.voice,shots=[{k:o.get(k) for k in K} for o in out]),open(st.ep+"/ep.json","w"),ensure_ascii=False,indent=1,default=float)
    print("END",round(st.T,2),E,"планов",len(st.shots))
    for f,u in st.used.items():
        if any(x!=1 for x in u):print("  ! слова не на месте:",f,[(st.W[f][i]["text"],x) for i,x in enumerate(u) if x!=1])
    if verbose:[print(f'{s["t"]:6.2f} {s["dur"]:5.2f} {s["name"]}') for s in st.shots]
