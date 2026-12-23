"""Земля и Луна в пикселях: сфера с вращением, материки — грубые контуры по долготе/широте"""
from px8 import *
LAND=[[(-168,66),(-140,70),(-95,72),(-80,64),(-60,52),(-68,44),(-81,30),(-97,26),(-97,18),(-84,10),(-105,20),(-118,33),(-125,48),(-150,59)],[(-55,60),(-42,60),(-20,72),(-30,83),(-60,80)],
[(-80,8),(-62,10),(-50,0),(-35,-7),(-40,-22),(-55,-35),(-66,-54),(-74,-50),(-71,-20),(-81,-5)],[(-17,15),(-9,33),(10,37),(32,31),(43,12),(51,11),(40,-15),(32,-29),(18,-34),(12,-17),(9,3),(-8,4)],
[(-9,37),(-9,43),(-1,46),(5,54),(10,60),(18,69),(40,67),(70,73),(105,77),(140,73),(180,68),(162,58),(142,54),(130,42),(121,38),(121,28),(108,20),(105,9),(98,16),(90,22),(80,8),(72,20),(58,25),(44,14),(35,30),(27,37),(20,38),(12,44)],[(114,-22),(130,-12),(142,-11),(153,-27),(146,-39),(131,-32),(115,-34)],[(44,-14),(50,-16),(46,-26)],[(130,32),(141,42),(141,36)],[(96,4),(105,-6),(119,-2),(117,6)],[(-6,50),(-3,58),(1,52)],[(-180,-72),(180,-72),(180,-90),(-180,-90)]]
def _map():
    im=Image.new("L",(720,360));d=ImageDraw.Draw(im);[d.polygon([((x+180)*2,(90-y)*2) for x,y in P],fill=255) for P in LAND];return np.asarray(im)>128
MAP=_map();_C={}
def _sph(r):
    if r not in _C:
        yy,xx=np.mgrid[-r:r+1,-r:r+1].astype(float);q=1-(xx**2+yy**2)/(r+.35)**2;m=q>=0;z=np.sqrt(np.clip(q,0,1));_C[r]=(xx/r,-yy/r,z,m)
    return _C[r]
def _shade(x,y,z,L,X0,Y0,n=5):
    l=np.clip(x*L[0]+y*L[1]+z*L[2],0,1);h,w=l.shape;yy,xx=np.mgrid[0:h,0:w];return np.floor(l*n+BAY[yy%4,xx%4]*.85)/n
def _put(g,cx,cy,r,A,m):
    x0,y0=round(cx)-r,round(cy)-r;im=Image.fromarray(A.astype(np.uint8));g.im.paste(im,(x0,y0),Image.fromarray((m*255).astype(np.uint8)));g.d=ImageDraw.Draw(g.im)
def earth(g,cx,cy,r,rot=0.,L=(-.5,.55,.67),air=True):
    r=int(round(r));x,y,z,m=_sph(r);lat=np.arcsin(np.clip(y,-1,1));lon=np.arctan2(x,z)-rot;u=(np.degrees(lon)%360)*2;v=(90-np.degrees(lat))*2;q=MAP[np.clip(v.astype(int),0,359),((u+360)%720).astype(int)];ice=np.abs(np.degrees(lat))>72
    c=np.where(q[...,None],np.array(rgb("#5fbf7a"),float),np.array(rgb("#2f7fc8"),float));dry=q&(np.abs(np.degrees(lat)-22)<11);c[dry]=rgb("#cdb871");c[ice]=rgb("#e8f6fb");s=_shade(x,y,z,L,0,0);k=.28+.86*s;c=np.clip(c*k[...,None],0,255)
    if air:g.circ(cx,cy,r+2,None,(80,150,205));g.circ(cx,cy,r+1,(40,86,130))
    _put(g,cx,cy,r,c,m)
_CR=[(.30,.35,.30),(-.35,.10,.22),(.05,-.45,.26),(-.15,.58,.16),(.52,-.20,.17),(-.55,-.35,.18),(.0,.05,.12)]
def moon(g,cx,cy,r,L=(-.5,.55,.67),k=1.):
    r=int(round(r));x,y,z,m=_sph(r);c=np.tile(np.array(rgb("#d9d6c8"),float),(2*r+1,2*r+1,1))
    for a,b,q in _CR:
        d=np.hypot(x-a,y-b);c[d<q]=rgb("#b3b0a6");c[(d<q)&(d>q*.72)&((x-a)-(y-b)<0)]=rgb("#8f8d88")
    s=_shade(x,y,z,L,0,0);c=np.clip(c*(.30+.82*s)[...,None],0,255)*k;_put(g,cx,cy,r,c,m)
def stars(g,t,n=46,seed=3,y0=100,y1=372):
    q=random.Random(seed)
    for i in range(n):
        x,y,p=q.uniform(12,258),q.uniform(y0,y1),q.uniform(0,6.28);k=.45+.55*sin(t*2.2+p);g.px(x,y,mx((40,58,74),(225,235,240),k))
        if i%9==0 and k>.8:[g.px(x+a,y+b,(120,140,156)) for a,b in((1,0),(-1,0),(0,1),(0,-1))]
