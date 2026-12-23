"""Крыша, машинное отделение — функции двенадцатой серии для остальных."""
from common import *
from ep09lib import *
from ep10lib import orl,camset,cctvpost
RZ=ST.RZ
def Lr12(f,k=1.,fl=0.):
    """ночь на крыше: холодный верх, лампа над будкой, молния fl"""
    f.light((0,2.5,-2.2),"#ffd9a0",3.2*k,8,wrap=.2);f.light((-2.5,4.5,6.),"#a9c4ec",4.6*k,16,wrap=.3);f.light((2.5,5.,-.5),"#8fb0e8",3.0*k,12,cone=80,sh=True,size=.5)
    if fl>0:f.light((-6,14,8),"#dfeaff",420*fl,60)
    f.E(ex=1.3+.5*fl)
def bolt(t,ts):return max([0.]+[max(np.exp(-((t-q)/.05)**2),.75*np.exp(-((t-q-.16)/.07)**2)) for q in ts])
def rdoor(f,a):f.prop("rdoor",lambda:ST.roofdoor(f.ep.tx),T(-.49,.02,-2.84)@Ry(-a))
def Lmach(f,k=1.):f.light((0,2.7,1.2),"#dff0e6",2.4*k,7,cone=80,sh=True,size=.4);f.light((.4,1.5,2.8),"#8fb0e8",1.0*k,5,wrap=.3);f.E(ex=1.2)
def lever12(f,a):f.prop("lever12",lambda:join([cyl(.018,.018,.20,8,"#c9d2d8",spec=.8),ball(.038,col="#b3231f",nu=10,nv=6).at(0,.21,0)]),T(.42,1.42,-.19)@Rx(a))
def yardtop(f,cars=0.,t=0.,dy=-25.2):
    """двор с крыши: cars — насколько подъехали машины 0…1"""
    M=mT((0,dy,RZ+7.));f.set("yard",M,steps=False,umb=False);b=int(t*4)%2
    for i,(x,z,a,d) in enumerate(((-3.2,3.6,20,0.),(3.6,5.0,160,.25))):
        c=np.clip(cars*1.25-d,0,1);q=T((x-(1-ease(c))*14*(1 if i==0 else -1)),0,z);A=M@q@Ry(a)
        if c>0:
            f.prop(f"pcar{1+(b+i)%2}",lambda n=1+(b+i)%2:ST.pcar(f.ep.tx,n),A);p=(A@np.array([-.2,1.6,0,1]))[:3];f.glow+=[("spot",p+np.array([0,.4,0]),4.2,"#2f6bff" if (b+i)%2 else "#ff3a2a",.55),("spot",p+np.array([0,.3,0]),1.2,"#cfe0ff",.8)]
    return M
