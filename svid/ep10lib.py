"""Площадка седьмого этажа, Орлова, запись с камеры лифта — функции десятой серии для остальных."""
from common import *
from ep09lib import *
CO=np.array([-1.72,3.75,-3.85]) # глаз камеры лифта: выше угла, стены снаружи прозрачны
def land7(f,g=.75,y=-.82,k=1.,num="7",cab=.35):
    """площадка: двери разжаты, кабина застряла ниже пола"""
    M=mT((0,y,0));f.set("lift",num=num);cabin_(f,M,lamp=0.);doors(f,g);f.prop("roofedge",lambda:join([box(1.6,.12,1.75,"#3a4450",0,2.42,-.92),box(1.24,3.,.05,"#0a0e15",0,3.9,-1.6)]),M);f.light((.2,3.0,2.3),"#dbe8ff",3.3*k,8,cone=75,sh=True,size=.5);f.light((-.6,1.6,3.2),"#8fb0e8",1.2*k,6,wrap=.3);f.light((0,1.2+y,-.6),"#ff9a4a",cab,3,wrap=.3);f.E(ex=1.22,fogk=.04)
def orl(f,x,z,yaw,mood="weak",look=None,y=0,lean=0.,side=1.,vest=0,**k):
    """Орлова: еле стоит, рукой держится за бок"""
    a=np.sin(f.T*1.25);p=dict(stand(f.T,seed=1.),pr=lean+1.4*a,cr=-lean*.5-1.*a,cp=8,np=4)
    if side:p.update(tl=(.10,.93,.27),wl=side,hl="open",fl_=(-1,-.1,.1,0,0,1),pl=(1,-.2,.3))
    p.update(k);return f.act("orlova",x,y,z,yaw,P=p,mood=mood,look=look,o=dict(vest=1) if vest else {})
def hem(f,x,z,y=0,seed=3,n=5):
    """капает с пальто, под ногами лужица"""
    f.prop("puddle",lambda:faces([[(.42*np.cos(t)*(1+.12*np.sin(3*t)),.004,.30*np.sin(t)) for t in np.linspace(0,-2*PI,19)[:-1]]],"#3f5d7a",spec=1.4),T(x,y,z),sh=False);drops(f,(x-.12,y+.52,z+.14),n,h=.50,seed=seed,sz=.7);drops(f,(x+.14,y+.50,z+.10),n,h=.48,seed=seed+4,sz=.7)
# ---- запись с камеры
def camset(f,g,k=1.):
    f.set("cctvcab");doors(f,g);f.light((0,2.25,-.85),"#fff0d8",3.0*k,6,size=.35,wrap=.3);f.light((.3,2.6,1.5),"#dbe8ff",.7,3.4);f.E(ex=1.05,vg=.5,rain=0.,fogc=hx("#05070b"))
def cctvpost(f,t,stamp="21.12.2026  23:47:",zoom=None,sec0=0.):
    """zoom=(точка в сцене, k): цифровое приближение — крупные пиксели"""
    def P(im):
        if zoom and zoom[1]>1.001:
            x,y=project(f.ep.r.VP,zoom[0])[:2];k=zoom[1];h,w=im.shape[:2];cw,ch=w/k,h/k;x0,y0=np.clip(x*w/1080-cw/2,0,w-cw),np.clip(y*h/1920-ch/2,0,h-ch);c=im[int(y0):int(y0+ch),int(x0):int(x0+cw)];n=int(1080/(1+2.2*(k-1)));s=cv2.resize(c,(n,n*16//9),interpolation=cv2.INTER_AREA);im[:]=cv2.resize(s,(w,h),interpolation=cv2.INTER_NEAREST)
        U2.cctv(im,t+sec0,"КАМЕРА 1 · ЛИФТ",stamp)
    f.post.append(P)
def ringl(im,x,y,rx,ry,t,txt=None,ty=0,col=(255,150,40)):
    z=im.shape[1]/1080;k=ease(t/.28)
    if k>0:cv2.ellipse(im,(int(x*z),int(y*z)),(int(rx*z),int(ry*z)),0,-90,-90+int(360*k),col,max(2,int(12*z)),cv2.LINE_AA)
    if txt and t>.2:U2.label(im,txt,x if 260<x<820 else (300 if x<540 else 780),ty,60,(20,16,10),(255,160,44),ease((t-.2)/.15))
