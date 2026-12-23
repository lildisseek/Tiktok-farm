"""Лифт в темноте, будка диспетчера, мокрая рука — функции девятой серии для остальных."""
from common import *
from ep05lib import pic
def inlift(f,g=0.,k=0.,red=1.,door=True,**q):
    """кабина изнутри: k — сила лампы (0 — темно)"""
    f.set("cabset",lamp=3. if k>.5 else 0.,**q)
    if door:doors(f,g)
    if k>0:f.light((0,2.05,-.9),"#ffc77a",3.6*k,6.5,size=.35,wrap=.25)
    if red:f.light((.55,1.05,-.25),"#ff8a3a",.42*red,2.6,wrap=.3)
    f.light((0,2.0,-.8),"#5f7fb8",.36*(1-.5*k),5,wrap=.4);f.E(ex=1.25,fogk=.05,faceglow=.75)
def steam(f,x,y,z,k=1.,s=1.,n=7):
    for i in range(n):
        q=(f.T*.28+i/n)%1.;f.glow.append(("spot",(x+.018*s*np.sin(f.T*1.4+i*1.9+q*4)+.01*q,y+.26*s*q,z+.01*np.cos(i+f.T)),(.022+.050*q)*s,"#dfe6f0",.13*k*np.sin(np.pi*min(1,q*1.15))**1.2))
NOBODY=("head","neck","tor","pel","skirt","th","sh","ft","br","xH","xT")
def garm(f,tgt,x=.0,z=.95,yaw=180,side="R",hand="fist",fd=(0,-.75,1,0,1,.3),other=True,y=-.05,cuff=2,**k):
    """рука в форме с золотыми пуговицами; остальное тело не показываем"""
    q="R" if side=="R" else "L";o="L" if q=="R" else "R";hide=NOBODY+tuple(p+o for p in ("ua","fa","ha"));return f.act("grisha",x,y,z,yaw,mute=True,mood="cold",o=dict(cuffL=cuff),hide=hide,**{"t"+q.lower():np.asarray(tgt,float),"s"+q.lower():"w","w"+q.lower():1,"h"+q.lower():hand,"f"+q.lower()+"_":fd},**k)
def Lbooth(f,k=1.):f.light((-.75,1.42,.20),"#ffd79a",2.1*k,3.6,size=.3,wrap=.25);f.light((.9,2.3,1.6),"#ffcf90",1.1*k,6,cone=70,sh=True,size=.5);f.light((.4,1.3,1.8),"#7fa0dc",.45,5)
TEA=(-.02,.79,.20)
def desk(f,t,stir=1.,led=1.,spy=0.):
    """стол: микрофон, чай, ложка"""
    f.set("booth");f.prop("mic",ST.mic,T(-.29,.79,.04)@Ry(24)@S(1.05));f.prop("tea",ST.tea,T(*TEA)@S(1.25));f.prop("saucer",ST.saucer,T(.26,.79,.02)@S(1.1));a=f.T*5.2*stir;sx,sz=.016*np.cos(a),.016*np.sin(a);f.prop("spoon",ST.spoon,T(TEA[0]+sx,TEA[1]+.050,TEA[2]+sz)@Rz(-13-22*sx)@Rx(10+22*sz)@S(1.25));steam(f,TEA[0],TEA[1]+.16,TEA[2],1.,1.1)
    if led:f.glow.append(("spot",(-.24,.86,.11),.055,"#ff3a2a",.9*led))
    return sx,sz
ONLYR=("head","neck","tor","pel","skirt","th","sh","ft","br","xH","xT","uaL","faL","haL")
def wetarm(f,tgt,sh=(.06,1.34,.16),hand="open",fd=(0,-.12,1,0,1,.15),sil=1.,sx=.0,**k):
    """мокрая рука в светлом рукаве из-за дверей: видна только рука, хозяйка — чёрный силуэт против света"""
    D=DIM["orlova"];x,y,z=sh
    if sil:f.act("orlova",sx,.82,.95,180,o=dict(black=1,id="sil"),mute=True,P=dict(stand(f.T),hy=.46,fl=(.05,0,-.35,40,0),fr=(-.05,0,-.35,40,0),pp=14,cp=16),nr=8+3*np.sin(f.T*1.3),look=None)
    return f.act("orlova",x-D["sh"],y-D["hip"]-D["tor"]*.82,z,180,mute=True,mood="weak",hide=ONLYR,tr=np.asarray(tgt,float),sr="w",wr=1,hr=hand,fr_=fd,prr=(-.6,-.9,-.2),br=0,**k)
def drops(f,p,n=5,v=1.,h=1.2,seed=0,sz=.55):
    """капли с руки"""
    r=np.random.RandomState(seed);p=np.asarray(p,float)
    for i in range(n):
        per=.62+.35*r.rand();q=((f.T+r.rand()*per)%per)/per;hang=.35;o=p+np.array([r.uniform(-.05,.05),-.01,r.uniform(-.06,.06)]);y=0 if q<hang else 4.9*((q-hang)*per)**2;s=min(1,q/hang)*sz
        if y<h:f.prop("drop",ST.dropm,T(o[0],o[1]-y-.012,o[2])@S(s,s*(1+min(1.2,y*3)),s),sh=False)
def Lslit(f,g,k=1.):f.light((0,2.45,1.5),"#dcebff",5.*k,7,cone=70,sh=True,size=.3);f.glow.append(("beam",(0,.84,.03),(0,2.10,.03),.03+g*.9,.03+g*.9,"#bcd8ff",.55*k))
