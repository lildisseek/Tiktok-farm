"""Танцы и игра актёров. Экранные координаты рук/ног сняты по кадрам образца (сетка px/10), решатель — IK, выход: матрицы костей."""
import json, numpy as np
from scipy.interpolate import PchipInterpolator,CubicSpline
from scipy.ndimage import gaussian_filter1d
V=np.array
DIM=dict(hipz=2.72,hipw=.5,th=1.24,sh=1.18,ank=.30,waist=.55,shx=1.10,shz=1.78,ua=1.0,fa=1.02,neck=2.1)
def dim(**k): d=dict(DIM); d.update(k); return d
D_H=dim(); D_DOG=dim(hipz=1.55,th=.68,sh=.60,ank=.27,hipw=.45,shz=1.7,neck=2.0); D_BIG=dim(shx=1.3,hipw=.62,ua=1.05,fa=1.1)
D_KID=dim(); D_MON0=dim(shx=1.15,ua=1.45,fa=1.4,hipz=2.85,th=1.32,sh=1.23,hipw=.55); D_MON=dim(src=D_MON0,shx=1.15,ua=1.72,fa=1.68,hipz=3.55,th=1.67,sh=1.58,hipw=.55,shz=2.12,neck=2.46,waist=.7)
CH=["hx","hy","hz","yaw","pit","rol","hyaw","hpit","hrol","ny","np","nr"]+[a+b for a in("R","L") for b in("x","y","z")]+[a+b for a in("r","l") for b in("x","y","z")]+["ko","Rex","Rey","Rez","Lex","Ley","Lez","ew"]
FEET={"rx","ry","rz","lx","ly","lz","ko","ew"}
BASE=dict(hx=0,hy=0,hz=0,yaw=0,pit=0,rol=0,hyaw=None,hpit=None,hrol=None,ny=0,np=0,nr=0,Rx=-1.45,Ry=-.1,Rz=2.57,Lx=1.45,Ly=-.1,Lz=2.57,rx=-.5,ry=0,rz=0,lx=.5,ly=0,lz=0,ko=.15,Rex=0,Rey=0,Rez=0,Lex=0,Ley=0,Lez=0,ew=0)
def track(keys,carry=True):
    """keys: [(t,{...})] → функция t→dict; hz — смещение таза, остальное — мир персонажа (x вправо на экране, y от камеры, z вверх)."""
    cur=dict(BASE); T=[];rows=[]
    for t,k in keys:
        if not carry: cur=dict(BASE)
        cur.update(k); r=dict(cur)
        if r["hyaw"] is None: r["hyaw"]=.55*r["yaw"]
        if r["hpit"] is None: r["hpit"]=.35*r["pit"]
        if r["hrol"] is None: r["hrol"]=-.25*r["rol"]
        T.append(t); rows.append([r[c] for c in CH])
    T=V(T,float); A=V(rows,float)
    if len(T)==1: return lambda t:dict(zip(CH,A[0]))
    P=PchipInterpolator(T,A,axis=0)
    if len(T)<3: return lambda t:dict(zip(CH,P(np.clip(t,T[0],T[-1]))))
    Q=CubicSpline(T,A,axis=0,bc_type='natural');mx=V([0 if c in FEET else .55 for c in CH]);lo,hi=A.min(0),A.max(0);pad=(hi-lo)*.14
    def f(t):
        t=np.clip(t,T[0],T[-1]);return dict(zip(CH,P(t)*(1-mx)+np.clip(Q(t),lo-pad,hi+pad)*mx))
    return f
def scr(S,X0,SH,G,hip0,D,hipk=1.0):
    """преобразование экран→персонаж для образца"""
    shz=D["hipz"]+D["shz"]
    def H(px,py,d=0): return ((px-X0)/S,-d,shz+(SH-py)/S)
    def F(px,py,d=0): return ((px-X0)/S,-d,max(0,(G-py)/S))
    def k(t,hip=None,R=None,L=None,RF=None,LF=None,**o):
        if hip: o["hx"]=(hip[0]-X0)/S; o["hz"]=(hip0-hip[1])/S*hipk
        for n,v,f in(("R",R,H),("L",L,H),("r",RF,F),("l",LF,F)):
            if v: o[n+"x"],o[n+"y"],o[n+"z"]=f(*v)
        return (t,o)
    return k
# ---------------------------------------------------------------- хирург (высокий мах, присед, «волна» в упоре)
k=scr(15.5,53,66,139,95.5,D_H)
surgeon=[k(10.87,(53,95),(27,95),(84,94),(46,139),(58,137,.3)),
k(11.03,(51,93),(7,62),(99,62),(48,139),(69,92,1.7),pit=-6,rol=-3),
k(11.17,(52,92),(28,34),(77,38),(51,139),(67,52,.95),pit=-8,rol=-5,np=8),
k(11.30,(52,92),(43,27),(70,30),(52,139),(65,46,.8),pit=-6,rol=-5,np=8),
k(11.43,(52,93),(22,40),(88,40),(51,139),(69,75,1.6),pit=-6,rol=-4),
k(11.57,(54,93),(12,78),(100,72),(50,139),(63,126,.5),pit=0,rol=0,np=0),
k(11.70,(55,96),(36,98),(84,94),(49,139),(62,139),rol=2),
k(11.83,(55,95),(33,97),(90,93),(48,139),(63,139),rol=3,nr=6),
k(11.97,(55,101),(17,79),(103,69),(46,139),(64,139),rol=4,ko=.8,nr=8),
k(12.10,(57,118),(34,56,.2),(79,52,.2),(45,139),(67,139),rol=0,ko=1.6,nr=0),
k(12.23,(57,123),(50,56,.25),(64,56,.25),(45,139),(67,139),ko=1.9,np=6),
k(12.37,(57,119),(38,58,.2),(91,64,.2),(45,139),(67,139),ko=1.6,yaw=12,np=0),
k(12.50,(52,121),(28,82,.3),(98,94,.6),(45,139),(63,139),yaw=38,pit=18,ko=1.0),
(12.63,dict(hx=-.45,hz=-1.45,yaw=60,pit=42,hyaw=55,hpit=20,Rx=1.1,Ry=-1.1,Rz=1.1,Lx=2.2,Ly=-.3,Lz=1.0,rx=-.6,ry=-.4,rz=0,lx=-.5,ly=.5,lz=0,ko=.5,np=-20)),
(12.77,dict(hx=-.75,hz=-1.35,yaw=76,pit=66,hyaw=74,hpit=36,Rx=2.0,Ry=-.95,Rz=.25,Lx=2.1,Ly=.85,Lz=.25,rx=-1.0,ry=-.5,lx=-1.0,ly=.5,ko=.3,np=-35)),
(12.90,dict(hx=-.65,hz=-1.0,yaw=86,pit=84,hyaw=85,hpit=62,Rx=1.55,Ry=-1.05,Rz=.12,Lx=1.55,Ly=.95,Lz=.12,rx=-1.75,ry=-.5,rz=.15,lx=-1.75,ly=.5,lz=.15,ko=.1,np=-50))]
fl=lambda t,z,b=0:(t,dict(hx=-.55,hz=z,yaw=88,hyaw=88,pit=90+b,hpit=78+b*.4-(z+1.1)*30,Rx=1.6,Lx=1.6,Ry=-1.05,Ly=.95,Rz=.12,Lz=.12,rx=-2.15,lx=-2.15,rz=.2,lz=.2,ry=-.5,ly=.5,ko=.1,np=-58+b))
surgeon+=[fl(13.07,-.55,6),fl(13.20,-1.05,-3),fl(13.33,-1.2,-7),fl(13.47,-.6,5),fl(13.60,-1.1,-4),fl(13.73,-1.15,-6),fl(13.87,-.55,6),fl(14.0,-1.1,-3),fl(14.13,-1.15,-6),fl(14.27,-.6,5),fl(14.45,-.95,0)]
# ---------------------------------------------------------------- качок (локти у лица, раскачка)
def bd(t,up,yaw=0,rol=0,hx=0,ny=0,hz=-.12,lift=0,dx=0):
    z=lambda a,b:a+(b-a)*up
    return (t,dict(hx=hx,hz=hz-.05*(1-up),yaw=yaw+z(-4,10),rol=rol+z(-2,-7),hrol=z(4,-3),ny=ny,nr=z(5,-6),np=z(4,-2),
      Rx=-.45+dx,Ry=-1.35,Rz=z(3.15,3.5),Lx=z(-.35,-.05)+dx,Ly=z(-1.45,-1.35),Lz=z(3.30,4.55),Rex=-1.9,Rey=-.9,Rez=z(2.6,2.9),Lex=z(1.75,1.75),Ley=z(-1.0,-.9),Lez=z(2.45,4.45),ew=1,
      rx=-1.0,ry=0,rz=0,lx=1.35,ly=-.1,lz=lift,ko=.25))
body=[(18.13,dict(hx=-.4,hz=-.55,yaw=-12,pit=14,rol=-10,Rx=-.9,Ry=-1.1,Rz=2.3,Lx=-.4,Ly=-1.3,Lz=3.3,Rex=-1.9,Rey=-.5,Rez=2.8,Lex=1.6,Ley=-.8,Lez=3.7,ew=1,rx=-1.0,lx=1.2,ko=.4,np=6)),
(18.37,dict(hx=-.1,hz=-.12,yaw=0,pit=0,rol=0,Rx=-.05,Ry=-1.2,Rz=4.5,Lx=.65,Ly=-.9,Lz=2.1,Rex=-1.7,Rey=-.8,Rez=3.2,Lex=1.7,Ley=-.6,Lez=3.3,np=0)),
(18.53,dict(hx=.1,hz=-.05,rol=3,Rx=.2,Ry=-1.35,Rz=2.7,Lx=-.1,Ly=-1.15,Lz=2.4,Rex=-1.9,Rey=-.5,Rez=3.6,Lex=1.95,Ley=-.5,Lez=3.6)),
(18.70,dict(hx=.1,hz=-.05,rol=4,Rx=-1.0,Ry=-1.1,Rz=2.6,Lx=-.6,Ly=-1.35,Lz=2.7,Rex=-2.0,Rey=-.4,Rez=3.9,Lex=1.7,Ley=-.8,Lez=2.8)),
bd(18.87,.85),bd(19.03,0),bd(19.20,1),bd(19.37,0,hx=.05),bd(19.53,1,hx=-.05),bd(19.70,0,hx=.05),bd(19.87,1,lift=.12),bd(20.03,0,hx=.1),
bd(20.20,1,yaw=-8,hx=.1,lift=.15,ny=-12),bd(20.37,.55,yaw=10,hx=.25,ny=-40),bd(20.53,.1,yaw=16,hx=.3,ny=-60,lift=.12),bd(20.70,.75,yaw=8,hx=.25,ny=-45),
bd(20.87,0),bd(21.03,1,hx=.1,lift=.1),bd(21.20,0,hx=.05),bd(21.37,1,lift=.14),bd(21.53,.15,hx=.1),bd(21.70,0),bd(21.87,1,hz=-.35)]
# ---------------------------------------------------------------- пёс
k=scr(18,55,89,152,122,D_DOG)
dog=[k(24.10,(55,122),(68,92,1.2),(74,88,1.0),(47,152),(63,152),yaw=48,rol=0),k(24.30,(54,122),(62,97,1.2),(80,96,.9),yaw=38),
k(24.43,(54,120),(18,112,.1),(98,112,.1),yaw=14,rol=2),k(24.57,(55,119),(8,95),(102,94),yaw=0,rol=3),k(24.70,(55,121),(6,98),(103,96),rol=0),k(24.83,(56,119),(8,96),(103,97),rol=-3),
k(24.97,(54,121),(9,108),(101,110),rol=0),k(25.10,(52,124),(20,128,.7),(90,120,.2),rol=-4),k(25.23,(54,126),(42,130,1.0),(74,124,.9),rol=-2,pit=8),
k(25.37,(56,124),(66,112,1.1),(84,126,1.0),rol=4,yaw=10,pit=6),k(25.50,(56,120),(60,62,1.0),(98,64,.7),rol=3,yaw=4,pit=0),k(25.63,(54,121),(18,64,.5),(66,60,1.0),rol=-4,yaw=-4),
k(25.77,(55,126),(12,99,.1),(48,90,1.2),rol=0),k(25.90,(55,122),(16,74,.4),(56,74,1.1),rol=-3),k(26.03,(54,120),(46,50,1.0),(90,58,.6),rol=0),
k(26.17,(55,126),(72,86,1.2),(98,102,.5),rol=3,yaw=8),k(26.30,(56,124),(64,114,1.1),(94,108,.7),rol=4),k(26.43,(56,122),(34,126,.6),(72,58,1.0),rol=0,yaw=0),
k(26.57,(57,124),(34,132,.5),(52,94,1.2),yaw=-28,rol=2),k(26.70,(61,126),(40,128,.4),(62,130,.8),yaw=-62,RF=(52,152,.3),LF=(68,152,-.3)),
k(26.83,(63,127),(50,130,-.4),(62,134,.9),yaw=-82,pit=2),k(26.97,(64,128),(54,128,-.6),(66,134,.9),yaw=-88,pit=6),k(27.10,(66,129),(44,134,-.6),(42,138,.9),yaw=-88,pit=14),
k(27.23,(72,128),(18,106,-.6),(16,104,.8),yaw=-88,pit=32,np=-8),k(27.37,(74,127),(98,72,-.7),(18,72,.8),yaw=-88,pit=42,np=-10),k(27.50,(72,130),(98,104,-.7),(24,64,.8),pit=34),
k(27.63,(74,126),(100,78,-.7),(20,58,.8),pit=42),k(27.77,(74,129),(98,92,-.7),(16,50,.8),pit=38),k(27.90,(75,126),(98,84,-.7),(16,54,.8),pit=42),
k(28.03,(68,128),(94,100,-.6),(22,112,.8),pit=18,np=0),k(28.17,(62,126),(92,108,-.5),(30,112,.9),yaw=-62,pit=10),k(28.30,(58,123),(94,114,-.3),(24,108,.8),yaw=-46,pit=6),
k(28.43,(55,125),(40,132,.7),(48,130,1.0),yaw=-20,pit=5,RF=(47,152),LF=(63,152)),k(28.57,(53,121),(18,126,.1),(88,126,.3),yaw=0,pit=0),k(28.70,(53,120),(9,114),(99,110),rol=2),k(28.95,(52,123),(10,104),(96,116),rol=-2)]
# ---------------------------------------------------------------- бабушка (Say So)
k=scr(15.2,50,64,140,99,D_H)
gm=[k(29.73,(49,99),(10,62,.4),(88,62,.4),(41,140),(59,140)),k(29.93,(49,96),(9,54,.3),(91,54,.3),rol=1,ny=6),k(30.07,(49,98),(8,60,.4),(91,60,.4),rol=0),
k(30.20,(50,104),(14,80,.8),(82,76,.8),nr=4),k(30.33,(50,101),(16,106,.6),(70,95,1.1),nr=0),k(30.47,(50,104),(40,80,1.15),(54,90,1.3),rol=5,yaw=6),k(30.60,(50,104),(47,76,1.2),(52,82,1.3),rol=3),
k(30.73,(47,106),(12,122,.4),(90,120,.4),rol=0,yaw=0),k(30.87,(48,104),(10,120,.4),(90,120,.4)),k(31.0,(48,102),(12,92,.6),(88,80,.6)),k(31.13,(48,100),(14,48),(80,47)),
k(31.27,(48,102),(24,40,.1),(72,42,.1),rol=-6,hrol=6,nr=-4),k(31.40,(49,103),(20,41,.1),(66,46,.1),rol=-11,hrol=9,nr=-6),k(31.53,(48,102),(16,48),(84,68,.4),rol=-7,hrol=5),k(31.67,(46,102),(7,84,.3),(90,92,.3),rol=0,hrol=0,nr=0),
k(31.80,(44,104),(10,110,.2),(86,107,.2),rol=5,hrol=-5),k(31.93,(47,103),(10,112,.2),(86,108,.2),rol=-3,hrol=4),k(32.07,(44,103),(10,112,.2),(86,106,.2),rol=4,hrol=-5),k(32.20,(46,103),(9,112,.2),(86,107,.2),rol=-3,hrol=4),
k(32.33,(44,103),(9,113,.2),(86,107,.2),rol=4,hrol=-5),k(32.47,(46,104),(10,113,.3),(84,110,.3),rol=-2,hrol=2),
k(32.60,(45,110),(9,98,.5),(76,110,.6),rol=0,hrol=0,yaw=14,ko=.5,RF=(38,140),LF=(58,140)),k(32.73,(46,108),(18,78,.8),(74,96,1.1),yaw=22,rol=-6),k(32.87,(47,106),(24,86,.7),(34,88,1.2),yaw=-28,rol=0),
k(33.0,(46,106),(22,70,.7),(34,70,1.1),yaw=-24,rol=-4),k(33.13,(49,110),(38,74,1.1),(62,76,1.2),yaw=-6,rol=2),k(33.27,(52,106),(38,73,1.0),(82,73,.9),yaw=0,RF=(33,140),LF=(68,140)),
k(33.40,(54,104),(47,70,1.15),(66,70,1.15)),k(33.53,(54,106),(44,77,1.1),(68,77,1.1),RF=(32,140),LF=(66,140)),k(33.67,(56,110),(40,82,1.0),(64,82,1.1),rol=5),k(33.80,(60,113),(47,88,1.1),(64,93,1.2),rol=7,yaw=-8,pit=8),
k(33.93,(62,114),(42,99,1.0),(50,98,1.2),yaw=-24,pit=16,rol=6),k(34.07,(60,112),(28,90,.8),(32,99,1.0),yaw=-34,pit=12,rol=0),k(34.20,(60,108),(36,80,.7),(34,86,1.0),yaw=-38,pit=8,rol=-4),
k(34.33,(60,105),(26,72,.6),(26,80,.9),yaw=-40,pit=5,rol=-8),k(34.47,(58,103),(18,73,.5),(18,76,.8),rol=-11),k(34.75,(57,102),(18,72,.5),(18,75,.8),rol=-12)]
# ---------------------------------------------------------------- курьер
k=scr(16,53,87,160,125,D_H)
courier=[k(41.17,(53,124),(12,86),(80,108,.6),(46,150,.3),(60,160),rol=-3),k(41.30,(52,125),(10,95),(82,108,.6),(47,160),(60,160),rol=-1),k(41.43,(54,124),(14,107,.3),(100,86),(48,160),(62,152,.3),rol=4),k(41.57,(54,125),(10,103),(100,96),(49,160),(62,160),rol=1),
k(41.70,(53,124),(12,98),(96,104),(43,152,.3),(60,160),rol=-3),k(41.83,(52,125),(9,99),(98,103),(45,160),(60,160)),k(41.97,(53,124),(12,90),(90,106,.4),(46,152,.3),(60,160),rol=-3)]
# ---------------------------------------------------------------- монстр
k=scr(16.5,52,66,164,109,D_MON0)
mon=[k(0.0,(52,112),(18,98),(92,98),(44,164),(60,164)),k(.13,(52,111),(12,64),(98,98),rol=3),k(.27,(53,111),(16,50),(103,95),rol=5,nr=5),k(.40,(53,112),(6,72),(103,97),rol=0),k(.53,(52,112),(6,92),(103,72),rol=-4),k(.60,(52,111),(8,92),(96,44),rol=-6,nr=-4),
k(.70,(52,110),(36,124,.5),(68,124,.5),rol=0,nr=10),k(.80,(52,108),(38,126,.5),(66,126,.5),nr=14),k(.93,(53,106),(32,122,.2),(72,122,.2),nr=16),k(1.07,(53,105),(30,122),(75,122),nr=18),k(1.33,(53,105),(30,120),(74,121),nr=18),
k(1.47,(53,106),(44,116,.8),(74,122,.1),nr=16,ko=.2),k(1.60,(52,109),(48,118,.9),(78,122,.1),nr=12,LF=(64,152,.8),RF=(44,164)),k(1.73,(54,117),(10,104),(92,116),nr=6,LF=(48,152,1.0),RF=(40,164),ko=1.0,rol=2),
k(1.87,(53,113),(12,108),(94,118),nr=0,LF=(56,160,.6),RF=(42,164),ko=.7),k(2.0,(54,120),(8,103),(102,96),LF=(64,164),RF=(40,164),ko=1.4),k(2.17,(54,114),(9,118),(102,90),LF=(64,164),RF=(42,164),ko=.5),k(2.30,(55,117),(8,118),(104,82),RF=(52,156,.9),LF=(64,164),ko=.7,rol=2),
k(2.43,(56,119),(8,116),(104,82),RF=(36,152,1.0),LF=(66,164),ko=1.2,rol=3),k(2.57,(56,115),(9,114),(104,88),RF=(44,158,.7),LF=(66,164),ko=.8),k(2.70,(55,120),(6,94),(105,82),RF=(42,164),LF=(66,164),ko=1.5,rol=0),k(2.83,(54,113),(9,84),(102,90),ko=.5),
k(2.97,(54,114),(20,76,.5),(100,96),LF=(62,156,.7),ko=.8,rol=-3),k(3.10,(56,119),(34,74,1.0),(102,92),LF=(48,152,1.0),ko=1.2,rol=-2),k(3.23,(56,115),(12,68,.4),(104,94),LF=(60,156,.7),RF=(40,164),ko=.9),k(3.37,(56,119),(10,76,.3),(104,86),LF=(66,152,.9),ko=1.2,rol=2),
k(3.50,(55,115),(8,94),(103,88),LF=(66,164),RF=(48,158,.6),ko=.8),k(3.63,(54,113),(10,108),(98,98),RF=(42,164),ko=.5),k(3.77,(54,112),(9,96),(104,76),LF=(62,158,.5),ko=.7,rol=-3),k(3.95,(54,112),(9,98),(104,78),LF=(64,164))]
# ---------------------------------------------------------------- герой — из MediaPipe
def hero_keys():
    R=json.load(open("pose/hero.json")); R=[r for r in R if r["img"] and r["t"]>=49.39]
    T=V([r["t"] for r in R]); P=V([r["img"] for r in R])[:,:,:2]/10; W=V([r["w"] for r in R])[:,:,:3]
    g=lambda a:gaussian_filter1d(a,.9,axis=0); P=g(P); W=g(W)
    sh=(P[:,11]+P[:,12])/2; hip=(P[:,23]+P[:,24])/2
    S=np.median(np.linalg.norm(sh-hip,axis=1))/1.72; G=np.percentile(np.maximum(P[:,31,1],P[:,32,1]),75); x0=np.median(hip[:,0]); hm=np.percentile(hip[:,1],20)
    out=[]
    for i,t in enumerate(T):
        h=lambda j,s:((P[i,j]-P[i,s])/S,-(W[i,j,2]-W[i,s,2])*3.1)
        o=dict(hx=(hip[i,0]-x0)/S,hz=min(.05,(hm-hip[i,1])/S*.9),rol=np.degrees(np.arctan2((sh-hip)[i,0],-(sh-hip)[i,1])),ko=.25)
        for n,j,s,sx in(("R",16,12,-1.1),("L",15,11,1.1)):
            v,d=h(j,s); v=v*1.12; o[n+"x"]=o["hx"]+sx+v[0]; o[n+"z"]=4.5+o["hz"]-v[1]; o[n+"y"]=-max(.05,d)
        raw={n:(G-3.2-P[i,j,1])/S for n,j in(("r",28),("l",27))}; mn=min(raw.values())
        for n,j in(("r",28),("l",27)):
            o[n+"x"]=(P[i,j,0]-x0)/S+(-.12 if n=="r" else .06); lf=max(0,raw[n]-mn-.05)*(1.5 if n=="l" else .4)+(.16 if n=="l" and t<52 else 0); o[n+"z"]=min(1.35,lf*2.6); o[n+"y"]=-.75*min(1,lf*2.2)
        if t>52.05:
            w=min(1,(t-52.05)/.15);o['rz']*=1-w;o['lz']*=1-w;o['ry']*=1-w;o['ly']*=1-w;o['rx']=o['rx']*(1-w)-.8*w;o['lx']=o['lx']*(1-w)+.8*w;o['ko']=.8;o['hz']-=.28*w*(.5+.5*np.sin((t-52.05)*2*np.pi/.27))
        nose=P[i,0]-sh[i]; o["nr"]=np.degrees(np.arctan2(nose[0],-nose[1]))*.5
        out.append((t,o))
    return out
hero=hero_keys()
SHIFT={}
body=[(t,{k:(v+.32 if k in('Rz','Lz','Rez','Lez') else v) for k,v in o.items()}) for t,o in body]
def boost(v,hx=1.25,hz=1.12,rol=1.3,yaw=1.0):
    return [(t,{k:(q*dict(hx=hx,hz=hz,rol=rol,hrol=rol,yaw=yaw).get(k,1) if q is not None else q) for k,q in o.items()}) for t,o in v]
gm=boost(gm);body=boost(body,1.4,1.3,1.6,1.4);courier=boost(courier,1.5,1.2,2.0);hero=boost(hero,1.2,1.3,1.15)
def steps(v,a,b,T,h=.22):   # переступание в такт
    out=[]
    for t,o in v:
        o=dict(o)
        if a<=t<=b: q=np.sin((t-a)*np.pi/T);o['rz']=max(0,q)*h;o['lz']=max(0,-q)*h;o['hx']=o.get('hx',0)+.16*q;o['hz']=o.get('hz',0)-.08*(1-abs(q))
        elif t>b: o.setdefault('rz',0);o.setdefault('lz',0)
        out.append((t,o))
    return out
dog=steps(boost(dog,1.2,1.15,1.6),24.4,26.5,.267)
CLIPS={n:track(v) for n,v in dict(surgeon=surgeon,body=body,dog=dog,gran=gm,courier=courier,monster=mon,hero=hero).items()}
SPAN=dict(surgeon=(10.87,14.45),body=(18.17,21.87),dog=(24.13,28.90),gran=(29.77,34.70),courier=(41.17,41.95),monster=(.66,3.85),hero=(49.40,53.23))
# ================================================================ решатель
def rx(a):c,s=np.cos(a),np.sin(a);return V([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a):c,s=np.cos(a),np.sin(a);return V([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a):c,s=np.cos(a),np.sin(a);return V([[c,-s,0],[s,c,0],[0,0,1]])
def swing(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);c=a@b
    if c<-.9999: return rx(np.pi)
    v=np.cross(a,b);K=V([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
def ik(A,T,a,b,pole,st=1.22):
    d=T-A;L=np.linalg.norm(d)+1e-9;u=d/L;k=1.
    if L>(a+b)*.995: k=min(st,L/((a+b)*.995))
    a*=k;b*=k;L=min(L,(a+b)*.998);L=max(L,abs(a-b)+.12)
    x=(a*a-b*b+L*L)/(2*L);h=np.sqrt(max(0,a*a-x*x));p=pole-u*(pole@u);n=np.linalg.norm(p)
    p=p/n if n>1e-6 else V([1.,0,0]);E=A+u*x+p*h;return E,A+u*L,k
BONES=["hips","chest","head","uaR","faR","hdR","uaL","faL","hdL","thR","shR","ftR","thL","shL","ftL"]
def rest(D):
    z=D["hipz"];s=z+D["shz"];r={"hips":(0,0,z),"chest":(0,0,z+D["waist"]),"head":(0,0,z+D["neck"])}
    for n,x in(("R",-1),("L",1)):
        r["ua"+n]=(x*D["shx"],0,s);r["fa"+n]=(x*D["shx"],0,s-D["ua"]);r["hd"+n]=(x*D["shx"],0,s-D["ua"]-D["fa"]+.36);r["th"+n]=(x*D["hipw"],0,z);r["sh"+n]=(x*D["hipw"],0,z-D["th"]);r["ft"+n]=(x*D["hipw"],0,D["ank"])
    return r
def solve(p,D,sq=1.,hsq=1.,hr=(0,0,0),flop=None):
    d=np.radians;out={}
    Rh=rz(d(p["hyaw"]))@rx(d(p["hpit"]))@ry(d(p["hrol"]));Rc=rz(d(p["yaw"]))@rx(d(p["pit"]))@ry(d(p["rol"]))
    H=V([p["hx"],p["hy"],D["hipz"]+p["hz"]])
    # таз не выше, чем достают ноги
    heel={"r":0.,"l":0.};mid=(p["rx"]+p["lx"])/2;up_=p["pit"]<45
    for n,x in(("r",-1),("l",1)):
        if p[n+"z"]<.05:
            sh_=np.clip((p["hx"]-mid)*(-x)*1.1-.06,0,1) if up_ else 0
            a=V([p[n+"x"],p[n+"y"],D["ank"]]);j=H+Rh@V([x*D["hipw"],0,0]);L=np.linalg.norm(j-a);m=(D["th"]+D["sh"])
            heel[n]=float(np.clip(.26*sh_+max(0,L-m*.985)*.9,0,.34)) if up_ else 0.
            a=a+V([0,-.10*heel[n],heel[n]]);w=np.hypot(*(j-a)[:2]);m*=1.03
            H[2]=min(H[2],a[2]+np.sqrt(max(.04,m*m-w*w))-(j-H)[2])
    W=H+Rh@V([0,0,D["waist"]]);out["hips"]=(H,Rh,1);out["chest"]=(W,Rc,sq)
    N=W+Rc@V([0,0,(D["neck"]-D["waist"])*sq])
    out["head"]=(N,rz(d(hr[2]))@rx(d(hr[0]))@ry(d(hr[1]))@rz(d(p["yaw"]*.75+p["ny"]))@rx(d(p["pit"]*.45+p["np"]))@ry(d(p["rol"]*.4+p["nr"])),hsq)
    for n,x in(("R",-1),("L",1)):
        T=V([p[n+"x"],p[n+"y"],p[n+"z"]])
        S0=W+Rc@V([x*D["shx"]/np.sqrt(sq),0,(D["shz"]-D["waist"])*sq]);up=np.clip((T[2]-S0[2])/1.6,0,1)
        S=S0+Rc@V([-x*.12*up,0,.24*up])
        t=np.clip((T[2]-S[2]+.6)/1.6,0,1);pole=Rc@(V([x*.75,.55,-.75])*(1-t)+V([x*1.,.25,-.1])*t)
        if p["ew"]>.01:
            e=V([p[n+"ex"],p[n+"ey"],p[n+"ez"]])-S;pole=pole*(1-p["ew"])+e*p["ew"]*2
        E,Q,k=ik(S,T,D["ua"],D["fa"],pole)
        side=V([x,0,0.]);u=(E-S);f=(Q-E);uc=Rc.T@u
        Ru=Rc@swing(side,uc)@ry(d(-90*x));Rf=swing(u,f)@Ru
        out["ua"+n]=(S,Ru,k);out["fa"+n]=(E,Rf,k)
        fl=flop[n] if flop else (0,0);out["hd"+n]=(E+(Q-E)*(1-.36/D["fa"]),Rf@rx(fl[1])@ry(fl[0]),1)
        m=n.lower();j=H+Rh@V([x*D["hipw"],0,0]);lf=p[m+"z"];A=V([p[m+"x"],p[m+"y"]-.10*heel[m],D["ank"]+lf+heel[m]])
        ko=p["ko"];pole=Rh@V([x*ko,-1.,.15])
        E,Q,k=ik(j,A,D["th"],D["sh"],pole,1.12);dn=V([0,0,-1.])
        Rt=Rh@swing(dn,Rh.T@(E-j));Rs=swing(E-j,Q-E)@Rt
        fy=rz(d(p["hyaw"]*.8))@rz(x*min(.6,ko*.35))@rx(heel[m]/.62);w=np.clip(lf/.6,0,1)
        F=Rs if w>=1 else (lambda M:(lambda U,_,Vt:U@Vt)(*np.linalg.svd(M)))((1-w)*fy+w*Rs)
        out["th"+n]=(j,Rt,k);out["sh"+n]=(E,Rs,k);out["ft"+n]=(Q,F,1)
    return out
def spring(u,fps=30,hz=4.2,z=.42):
    """отставание с перелётом: пружина 2-го порядка, вход — «сила»"""
    w=2*np.pi*hz;x=np.zeros(u.shape[1:]);v=x.copy();o=np.empty_like(u);S_=8;dt=1/fps/S_;x=u[0]*0
    for i in range(len(u)):
        for _ in range(S_):v=v+dt*(w*w*(u[i]-x)-2*z*w*v);x=x+dt*v
        o[i]=x
    return o
def retarget(p,D):
    """поза, снятая под старый рост (D["src"]), переносится на новые пропорции: руки — от плеча, ноги — от таза"""
    D0=D["src"];rl=(D["th"]+D["sh"])/(D0["th"]+D0["sh"]);ra=(D["ua"]+D["fa"])/(D0["ua"]+D0["fa"]);q=dict(p)
    for c in("hz","rz","lz"):q[c]=p[c]*rl
    for c in("rx","lx","ry","ly"):q[c]=p[c]*1.12
    a,b=solve(p,D0),solve(q,D)
    for n in("R","L"):
        for pre in("","e"):
            o=V([p[n+pre+c] for c in"xyz"]);t=b["ua"+n][0]+(o-a["ua"+n][0])*ra
            if pre=="" or p["ew"]>.01:q[n+pre+"x"],q[n+pre+"y"],q[n+pre+"z"]=t
    return q
def solve_seq(fn,D,T,fps=30,big=1.):
    """последовательность поз с вторичным движением: таз ведёт, корпус и голова догоняют, кисти болтаются, корпус пружинит"""
    dt=1/fps;hipk=("hx","hy","hz","hyaw","hpit","hrol");P=[]
    for t in T:
        a=fn(t);b=fn(t+.022)
        for k in hipk:a[k]=b[k]
        P.append(retarget(a,D) if "src" in D else a)
    g=lambda k:V([p[k] for p in P]);G=lambda a:np.gradient(a,axis=0)*fps if len(a)>1 else a*0
    vx,vz=G(g("hx")+.02*g("rol")),G(g("hz"));vy=G(g("yaw"));vp=G(g("pit"))
    sq=1+np.clip(spring(np.clip(vz*.030,-.13,.13),hz=5,z=.5),-.13,.15);hs=1+np.clip(spring(np.clip(vz*.022,-.1,.1),hz=3.6,z=.4),-.10,.12)
    hr=np.stack([spring(np.clip(vz*2.2-vp*.05,-15,15)),spring(np.clip(-vx*3.6-G(g("rol"))*.06,-18,18)),spring(np.clip(-vy*.075,-22,22))],1)
    raw=[solve(p,D,sq[i],hs[i],hr[i]) for i,p in enumerate(P)];fl={}
    for n in("R","L"):
        X=V([r["hd"+n][0] for r in raw]);v=G(X);R=[r["fa"+n][1] for r in raw];loc=V([R[i].T@v[i] for i in range(len(X))])
        c=.052*big;fl[n]=spring(np.stack([np.clip(loc[:,0]*c,-.85,.85),np.clip(-loc[:,1]*c,-.85,.85)],1),hz=4.8,z=.38)
    out=[solve(p,D,sq[i],hs[i],hr[i],{n:fl[n][i] for n in fl}) for i,p in enumerate(P)]
    for n in("R","L"):
        for b in("ua"+n,"fa"+n,"th"+n,"sh"+n):
            old=[o[b][1] for o in out];new=untwist(old)
            for o,r0,r in zip(out,old,new):
                o[b]=(o[b][0],r,o[b][2])
                if b[:2]=="fa":h=o["hd"+n];o["hd"+n]=(h[0],r@r0.T@h[1],h[2])
    return out
def axang(a,t):
    x,y,z=a;c,s=np.cos(t),np.sin(t);K=V([[0,-z,y],[z,0,-x],[-y,x,0]]);return np.eye(3)+s*K+(1-c)*(K@K)
def untwist(R,sig=2.6):
    """скручивание кости вокруг своей оси — непрерывное и плавное; направление кости не меняется"""
    n=len(R)
    if n<4:return R
    ax=[r@V([0,0,-1.]) for r in R];Pt=[R[0]];ph=[0.]
    for i in range(1,n):
        T=swing(ax[i-1],ax[i])@Pt[-1];U,_,Vt=np.linalg.svd(T);T=U@Vt;Pt.append(T);M=R[i]@T.T
        ph.append(np.arctan2(np.dot(ax[i],V([M[2,1]-M[1,2],M[0,2]-M[2,0],M[1,0]-M[0,1]]))/2,(np.trace(M)-1)/2))
    ph=np.unwrap(ph);k=np.exp(-.5*(np.arange(-9,10)/sig)**2);k/=k.sum();q=np.convolve(np.pad(ph,9,mode="edge"),k,"valid")
    return [axang(ax[i],q[i])@Pt[i] for i in range(n)]
if __name__=="__main__":
    for n,(a,b) in SPAN.items():
        for t in np.arange(a,b,1/30): solve(CLIPS[n](t),D_H)
        print(n,"ok")
