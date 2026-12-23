"""Кот Рыжий и поза «лёжа под кроватью»."""
from common import *
def lie(D,t,sd=0.,h=1.):
    k=D["sc"];return dict(pp=82,cp=-10,hy=D["hip"]-.13*k,hz=-D["tor"]-.02,np=0,nr=2*np.sin(t*.8+sd),tl=(.23*k,.045,.20),wl=1*h,tr=(-.23*k,.045,.20),wr=1*h,pl=(1,.25,-.35),prr=(-1,.25,-.35),fl_=(-.35,0,1,0,-1,0),fr_=(.35,0,1,0,-1,0),fl=(.04,.0,-1.25*k,60,0),fr=(-.04,.0,-1.25*k,60,0),hl="open",hr="open",br=.5)
def cat(f,x,y,z,yaw=0,lid=1.,hy=0,hp=0,hr=0,sc=1.,purr=1.,eyes=True):
    t=f.T;v=.0022*np.sin(t*95)*purr;A=T(x+v,y,z)@Ry(yaw)@S(sc)
    f.prop("cat_b",ST.cat_body,A@S(1,1+.018*np.sin(t*2.6),1));H=A@T(0,.30,.13)@R(hp,hy,hr+4*np.sin(t*1.1));f.prop("cat_h%d"%(lid>.5),lambda:ST.cat_head(lid),H);q=A@T(.12,.05,-.16)@Rz(-60)
    for k in range(4):q=q@Rz(22+16*np.sin(t*1.7+k*.8));f.prop("cat_t%d"%k,lambda k=k:ST.cat_tail(k),q);q=q@T(0,.13,0)
    return A
def eyes(f,x,y,z,s=1.,lid=1.):
    """только глаза в темноте"""
    for q in (-1,1):f.prop("cat_eye",lambda:join([ball(.034,.036,.014,10,6,"#9dff6a",em=2.2),ball(.009,.028,.006,7,5,"#0c1408",em=.01).at(0,0,.013)]),T(x+.058*q*s,y,z)@S(s,s*max(.05,lid),s));f.glow.append(("spot",(x+.058*q*s,y,z+.02),.16*s,"#7dff50",.35*lid))
