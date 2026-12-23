"""Общее для серий: запуск, частые планы и свет."""
import sys;sys.path.insert(0,"/home/claude/svid/eng")
from show import *
def cli(ep,num,sound):
    a=sys.argv[1] if len(sys.argv)>1 else "sheet"
    if a=="t":
        for l in ep.L:print(l["i"],l["role"],"%.2f–%.2f"%(l["a"],l["b"])," ".join(f"{k}:{w['t']}" for k,w in enumerate(l["words"])))
        print("длина",round(ep.dur,2))
    if a=="one":
        fs=[]
        for x in sys.argv[3:]:Image.fromarray(ep.frame(float(x))).save(f"/tmp/o_{x}.png");fs.append(x)
        w=1080*3//max(3,len(fs)) if len(fs)>3 else 540;W_=Image.new("RGB",(w*min(len(fs),4),w*16//9*((len(fs)+3)//4)))
        for k,x in enumerate(fs):W_.paste(Image.open(f"/tmp/o_{x}.png").resize((w,w*16//9),Image.LANCZOS),((k%4)*w,(k//4)*(w*16//9)))
        W_.save("/tmp/ones.jpg",quality=90)
    if a=="sheet":
        ts=ep.mids();sel=sys.argv[3:] 
        if sel:ts=[t for t in ts if ep.at(t)[3] in sel]
        ep.sheet(ts,f"/tmp/s{num}.jpg",w=int(1080*float(sys.argv[2]) if len(sys.argv)>2 else 238),cols=8 if not sel else min(6,len(ts)))
    if a=="segs":ep.render(f"/home/claude/svid/out/SVID-{num:02d}.mp4",part=(int(sys.argv[3]),int(sys.argv[4])))
    if a in("snd","final"):sound()
    if a=="final":ep.render(f"/home/claude/svid/out/SVID-{num:02d}.mp4",wav=f"/home/claude/svid/a{num:02d}.wav",force=sys.argv[3:])
SC=float(sys.argv[2]) if len(sys.argv)>2 else 1.
def mk(num,title,**k):return Ep(num,title,W=int(1080*SC),H=int(1920*SC),**k)
def times(ep):return {fn:tt for tt,fn,_ in ep.SH}
def mT(p):A=np.eye(4);A[:3,3]=p;return A
def cabin_(f,M=None,**k):f.items.append((f.ep.getset("cabset",**k)["key"],(np.eye(4) if M is None else M)[None]))
def doors(f,g,z=.02,cut=0.):
    """двери лифта: g — щель в метрах"""
    for x in (-1,1):A=np.eye(4);A[0,3]=x*(.3125+g/2);A[2,3]=z;f.prop("liftdoor",lambda:ST.liftdoor(f.ep.tx),A)
def handphone(f,layer,p=(0,1.4,0),yaw=0,pitch=0,roll=0,s=1.,thumb=0.,skin="#d8cfc4"):
    """телефон крупно в руке: экран к +Z; layer — номер экрана"""
    def body():return join([loft([ring_rect(.46,.045,.02,-.46),ring_rect(.46,.045,.02,.46)],"#0b0e15",spec=.4),box(.012,.10,.03,"#2a3140",.232,.12,0),box(.012,.16,.03,"#2a3140",.232,-.06,0)])
    def hand():
        P=[loft([ring_rect(.24,.16,.05,-.62,-.24,-.02),ring_rect(.23,.15,.05,-.38,-.26,.02),ring_rect(.15,.12,.04,-.20,-.27,.04)],skin),box(.30,.30,.10,skin,-.14,-.40,-.10)]
        P+=[ball(.040,.036,.045,8,5,skin).at(.245,y,.012) for y in (.05,-.07,-.19)]+[box(.30,.062,.05,skin,.09,y,-.055) for y in (.05,-.07,-.19)];return join(P).jit(.05,3)
    def thumb_():return loft([ring_ell(.052,.046,0,8),ring_ell(.050,.044,.14,8),ring_ell(.046,.040,.25,8),ring_ell(.030,.026,.30,8)],skin).jit(.05,2)
    A=T(*p)@R(pitch,yaw,roll)@S(s);f.prop("hp_body",body,A);f.prop(f"hp_scr{layer}",lambda:plane(.425,.85,em=1.12,layer=200+layer),A@T(0,0,.0235),sh=False);f.prop("hp_hand",hand,A);f.prop("hp_thumb",thumb_,A@T(-.27,-.24,.05)@R(8,0,-22-26*thumb));return A
def cardbg(f,k=1.):pass

def rain3(f,X,Y,Z,n=120,a=.16,v=7.5,l=.34,w=.006,seed=3,slant=.05):
    """дождь в самой сцене: заслоняется стенами и людьми"""
    r=np.random.RandomState(seed);H=Y[1]-Y[0]
    for i in range(n):
        x,z,p,s=r.uniform(*X),r.uniform(*Z),r.rand(),r.uniform(.8,1.25);y=Y[1]-((p*H+f.T*v*s)%H);f.glow.append(("beam",(x,y,z),(x+slant*l*s,y+l*s,z),w,w,"#a9c6ea",a*r.uniform(.5,1.4)))
