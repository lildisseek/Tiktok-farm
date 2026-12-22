"""Лица с мимикой: человечки, пёс, монстр. Одна сетка на лицо, выражения — shape keys (складываются)."""
import bpy,math,numpy as np
KEYS=["blink","winkR","winkL","angry","sad","up","brR","brL","op","smile","grin","o","tongue","wide","squint","lookx","lookz","pup"]
HK=[k for k in KEYS if k!="pup"]
def poly(B,pts,y,c,m=0,flip=False):
    v=[(x,y,z) for x,z in pts];B.add(v,[tuple(range(len(v)))],c,"head",m)
def oval(cx,cz,rx,rz,n=12,sq=.75,rot=0):
    o=[]
    for i in range(n):
        a=2*math.pi*(i+.5)/n;s,c=math.sin(a),math.cos(a);x=math.copysign(abs(c)**sq,c)*rx;z=math.copysign(abs(s)**sq,s)*rz;o.append((cx+x*math.cos(rot)-z*math.sin(rot),cz+x*math.sin(rot)+z*math.cos(rot)))
    return o
def human_face(M,name,col,arm,c,yf,brow,opt):return finish(M,name,col,arm,human_build(M,c,yf,brow,opt),HK)
def human_build(M,c,yf,brow,opt):
    lip=opt.get("lip",'5a1c24');pk=opt.get("blush",'f08a86')
    def build(**k):
        g=lambda n:k.get(n,0);B=M.MB();y=c.y-yf-.010;mz=c.z-.33
        for x,w in((-1,"R"),(1,"L")):
            shut=min(1,g("blink")+g("wink"+w));sq=g("squint");wd=g("wide");ex=x*.295;ez=c.z+.085
            rx=.165+.025*wd;rz=(.205+.055*wd)*(1-.93*shut)*(1-.45*sq);ez2=ez-.05*shut+.035*sq
            poly(B,oval(ex,ez2,rx+.014,rz+.014),y,'33222a')                              # контур
            poly(B,oval(ex,ez2,rx,rz),y-.008,'ffffff')
            pr=.092-.012*wd;px=ex+g("lookx")*.062;pz=ez2+g("lookz")*.075*(1-shut)
            poly(B,oval(px,pz,pr,min(pr*1.15,pr*1.15*(1-.95*shut)*(1-.25*sq)),sq=1),y-.016,'17131c')
            poly(B,oval(px-.030,pz+.038*(1-shut),.030,.030*(1-.98*shut),8,1),y-.024,'ffffff')
            poly(B,oval(px+.030,pz-.036*(1-shut),.015,.015*(1-.98*shut),6,1),y-.024,'ffffff')
            bz=ez+.300+.13*g("up")+.15*g("br"+w)+.05*wd-.075*g("angry")+.03*g("sad")-.03*sq-.02*shut
            B.box((ex+x*(.01-.03*g("angry")),y-.085,bz),(.37,.09,.11),brow,"head",(0,x*(.34*g("sad")-.46*g("angry")-.10*g("up")),0))
            poly(B,oval(x*.47,c.z-.17+.03*g("smile"),.075*(.25+.75*min(1,g("smile")+g("grin"))),.045*(.25+.75*min(1,g("smile")+g("grin")))),y-.004,pk)
        N=11;hw=.170+.075*g("smile")+.085*g("grin")-.075*g("o")+.02*g("op");X=[-1+2*i/(N-1) for i in range(N)]
        cv=lambda u:.125*g("smile")*(u*u-.35)-.105*g("sad")*(u*u-.45)+.02*g("grin")*u*u
        zu=lambda u:mz+cv(u)+(1-u**4)*(.024+.045*g("op")+.070*g("grin")+.075*g("o"))+.006
        zl=lambda u:mz+cv(u)-(1-u**4)*(.024+.275*g("op")+.062*g("grin")+.115*g("o")+.03*g("smile"))-.006
        def strip(a,b,y_,cc,kx=1.):
            v=[(u*hw*kx,y_,a(u)) for u in X]+[(u*hw*kx,y_,b(u)) for u in X];B.add(v,[(i,i+1,N+i+1,N+i) for i in range(N-1)],cc,"head")
        strip(lambda u:zu(u)+.018,lambda u:zl(u)-.018,y-.002,'2c1018',1.10);strip(zu,zl,y-.010,lip)
        th=min(1,g("op")*3+g("grin"));t1=.055*min(1,g("op")*1.2)+.118*g("grin")
        strip(lambda u:zu(u)-.006,lambda u:zu(u)-.006-t1*(1-u**6)-.0005,y-.018,'ffffff',.90)
        tg=.105*g("op")+.02*g("o");strip(lambda u:zl(u)+.008+tg*(1-u*u),lambda u:zl(u)+.008,y-.016,'e8606e',.80)
        T=g("tongue");v=[(-.085,y-.026,mz-.02),(.085,y-.026,mz-.02),(.085,y-.05,mz-.02-.17*T),(.045,y-.05,mz-.02-.225*T),(-.045,y-.05,mz-.02-.225*T),(-.085,y-.05,mz-.02-.17*T)];s=T if T else .001
        B.add([(p[0]*s,p[1],p[2]) for p in v],[(0,1,2,3,4,5)],'f0707e',"head")
        return B
    return build
def dog_face(M,name,col,arm,zt,z):
    w,d,h=2.0,1.7,1.75;cz=zt+h/2-.02;c_,br='e0ae6c','7a4a2c';y=-d/2
    def build(**k):
        g=lambda n:k.get(n,0);B=M.MB()
        for x,s in((-1,"R"),(1,"L")):
            shut=min(1,g("blink")+g("wink"+s));wd=1+.16*g("wide");sq=(1-.42*g("squint"))*(1-.92*shut);ex=x*.50;ez=cz+.40+.02*g("squint")
            B.ball((ex,y-.03,ez),(.40*wd,.09,.42*wd),br if x>0 else 'c99657',"head",3);B.ball((ex,y-.085,ez),(.315*wd,.11,.335*wd*sq),'ffffff',"head",3)
            px=ex-x*.03+g("lookx")*.13;pz=ez+g("lookz")*.13*sq;B.ball((px,y-.165,pz),(.165,.07,.18*sq),'17131a',"head",3);B.ball((px-.055,y-.225,pz+.07*sq),(.052,.03,.052*sq+.001),'ffffff',"head",2)
            B.box((ex,y-.13,cz+.78+.10*g("up")+.13*g("br"+s)+.03*g("wide")-.10*g("angry")),(.52,.14,.135),br,"head",(0,x*(.36*g("sad")-.50*g("angry")+.10),0),b=0)
        o=g("op")+.45*g("smile")+.35*g("grin")+.55*g("o")
        B.box((0,y-.42,cz-.80-.10*o),(1.10-.30*g("o"),.80,.06+.26*o),'5a1c24',"head");B.box((0,y-.44,cz-.86-.30*o),(1.16-.30*g("o"),.88,.15),'fbf8f0',"head")
        for x in(-1,1):B.box((x*(.50+.05*g("smile")),y-.905,cz-.60+.12*g("smile")-.10*g("sad")),(.30,.05,.07),'221c22',"head",(0,-x*(.35+.55*g("smile")-.8*g("sad")),0))
        T=1+.9*g("tongue")+.3*o;B.box((.08,y-.88,cz-.86-.16*o-.26*T),(.36,.13,.52*T),'ff7f98',{"head":.45,"head.lag":.55},(.10,0,0))
        return B
    return finish(M,name,col,arm,build,HK)
def monster_face(M,name,col,arm,cz,keyhole=False):
    def build(**k):
        g=lambda n:k.get(n,0);B=M.MB();H="head"
        for x,n in((-1,"R"),(1,"L")):
            shut=min(1,g("blink")+g("wink"+n));zf=(1-.93*shut)*(1-.48*g("squint"));wd=1+.16*g("wide")
            for ex_,ez,s in((.40,.18,.27),(.74,.42,.15)):
                y=-.86 if s>.2 else -.72;e=x*ex_
                B.ball((e,y+.03,cz+ez),(s*1.18*wd,.12,s*1.12*wd),'0a0610',H,2);B.ball((e,y-.03,cz+ez),(s*wd,.12,s*.92*zf*wd),'ffc02e',H,3,m=1)
                px,pz,k_=e*.97+g("lookx")*s*.42,cz+ez+g("lookz")*s*.34*zf,1+.75*g("pup")
                if keyhole:
                    B.ball((px,y-.135,pz+s*.20*zf*k_),(s*.27*k_,.05,s*.27*zf*k_),'1a0800',H,2);B.ball((px,y-.135,pz-s*.22*zf*k_),(s*.15*k_,.05,s*.38*zf*k_),'1a0800',H,2)
                else:B.ball((px,y-.135,pz),(s*(.22+.42*g("pup")),.05,s*(.62-.02*g("pup"))*zf),'1a0800',H,2)
                B.ball((e*.97+g("lookx")*s*.42-s*.22,y-.175,cz+ez+g("lookz")*s*.34*zf+s*.36*zf),(s*.13,.03,s*.13*zf),'fff6d8',H,1,m=1)
            B.box((x*(.42-.02*g("angry")),-.95,cz+.49+.17*g("up")+.18*g("br"+n)+.05*g("wide")-.06*g("angry")),(.68,.19,.18),'120a1c',H,(0,-x*(.40+.16*g("angry")-.85*g("sad")-.22*g("up")),0))
        return B
    return finish(M,name,col,arm,build,KEYS)
def finish(M,name,col,arm,build,keys):
    B=build();o=B.obj(name+" лицо",col,arm);o.shape_key_add(name="Basis")
    for k in keys:
        s=o.shape_key_add(name=k);s.slider_min=-1.6;s.slider_max=1.8;s.data.foreach_set("co",np.array(build(**{k:1}).v,np.float32).ravel())
    return o
