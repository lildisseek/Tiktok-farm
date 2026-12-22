"""Робот из старого телевизора, шлангов и кухонных шкафов: гнущиеся руки-ноги, лицо — экран (мимика ключами), экраны с надписями."""
import bpy,math,random,numpy as np
import models as M,faces
from models import MB,smooth,armw,lerpw
pi=math.pi;sin,cos=math.sin,math.cos
CYAN='8ff8ff'
def hose(B,x,y,z0,z1,r0,r1,w,n=9,ca='4a5563',cb='6b7887',k=16):
    """гофра вдоль z: кольца чередуются"""
    h=(z1-z0)/n
    for i in range(n):
        a,b=z0+i*h,z0+(i+1)*h;u=(i+.5)/n;r=r0+(r1-r0)*u;q=.82 if i%2 else 1.
        B.cone((x,y,a),(x,y,a+h*.5),r*q*.92,r*q,ca if i%2 else cb,w,k=k,sm=True);B.cone((x,y,a+h*.5),(x,y,b),r*q,r*q*.92,ca if i%2 else cb,w,k=k,sm=True)
def robot(name,col,D,mint='6fd3b5',mint2='53b397',org='ff9a3c',org2='d9731c',cream='f7ecd2',lid=True):
    R=M.rest(D);arm=M.armature(name+" риг",D,col,[("head.lag","head")]);B=MB();z=D["hipz"];zt=z+D["neck"];s=z+D["shz"];wz=z+D["waist"]
    wt=lambda p:(lambda t:{"chest":t,"hips":1-t})(smooth(wz-.34,wz+.34,p[2]))
    # таз, гофра-живот, грудь
    B.box((0,0,z-.02),(2.02,1.14,.62),mint2,"hips",b=.14,seg=3);B.box((0,-.56,z-.02),(.62,.10,.40),org,"hips",b=.05);[B.ball((sx*.78,-.57,z+.05),(.09,.05,.09),cream,"hips",2) for sx in(-1,1)]
    hose(B,0,0,z+.24,z+.90,.84,.90,wt,5,k=20)
    cz=(z+.80+zt)/2;ch=zt-z-.80;B.box((0,0,cz),(2.50,1.36,ch),mint,"chest",b=.17,seg=3);B.box((0,0,zt-.05),(1.70,1.10,.20),mint2,"chest",b=.07)
    y=-.68
    B.box((0,y-.005,cz-.04),(1.56,.10,1.12),org2,"chest",b=.05);B.box((0,y-.045,cz-.04),(1.36,.06,.94),'2a1c14',"chest",b=.03)
    r=random.Random(4)                                                             # внутри — полки с огоньками
    for j in range(5):
        B.box((0,y-.075,cz-.43+j*.185),(1.30,.03,.025),'8a5a34',"chest")
        for i in range(8):B.box((-.56+i*.16,y-.08,cz-.36+j*.185),(.11,.02,.085),r.choice(['fff0b8','ffd27a','9ff4ff','ffe9a0']),"chest",m=1)
    for sx in(-1,1):
        for zz in(-.48,.44):B.ball((sx*1.06,y-.01,cz+zz),(.075,.05,.075),cream,"chest",2)
        for i in range(4):B.box((sx*1.02,y-.02,cz-.20+i*.13),(.26,.05,.055),mint2,"chest")
    # труба с крышечкой и граммофон за плечами
    B.cone((-.82,.62,cz-.3),(-.82,.62,zt+.55),.17,.17,'8d95a3',"chest",k=14,sm=True);B.cone((-.82,.62,zt+.52),(-.82,.62,zt+.66),.24,.24,org,"chest",k=14)
    P=[(.80,.62,cz+.2),(.86,.70,zt+.15),(1.02,.66,zt+.62),(1.34,.40,zt+1.0)];Q=[.09,.10,.14,.24]
    for i in range(3):B.cone(P[i],P[i+1],Q[i],Q[i+1],'c98a2c',"chest",k=16,sm=True)
    B.cone(P[3],(1.78,-.10,zt+1.36),.24,.60,'f0b84a',"chest",k=20,sm=True);B.cone((1.70,.0,zt+1.29),(1.785,-.105,zt+1.365),.50,.585,'8a5516',"chest",k=20)
    # руки
    for n,x in(("R",-1),("L",1)):
        a=R["ua"+n];e=R["fa"+n][2];h=e-D["fa"];X=x*1.62;wa=armw(n,e,h,.34)
        B.ball((x*1.50,0,s+.02),(.46,.46,.46),org,"ua"+n,3);B.ball((x*1.50,0,s+.02),(.50,.20,.20),org2,"ua"+n,2)
        hose(B,X,0,e-.12,s-.12,.25,.29,wa,8);B.ball((X,0,e),(.30,.30,.30),'8d95a3',{"ua"+n:.5,"fa"+n:.5},2)
        B.box((X,0,(e-.14+h+.42)/2),(.74,.80,e-.14-h-.42),mint,"fa"+n,b=.12,seg=3);B.box((X,0,h+.56),(.80,.86,.16),org,"fa"+n,b=.04)
        B.box((X,-.02,h+.22),(.70,.62,.42),'8d95a3',"hd"+n,b=.12)
        for i in(-1,1):B.box((X+i*.19,-.12,h-.10),(.29,.42,.44),org,"hd"+n,(.22,0,0),b=.11,seg=3);B.box((X+i*.19,-.20,h-.30),(.27,.34,.20),org2,"hd"+n,(.4,0,0),b=.08)
        B.box((X-x*.42,-.24,h+.12),(.25,.30,.44),org,"hd"+n,(.35,-x*.35,0),b=.10,seg=3)
        # ноги
        k=R["sh"+n][2];lx=x*D["hipw"];wl=lerpw("th"+n,"sh"+n,k+.30,k-.30);hose(B,lx,0,k-.02,z+.04,.33,.38,wl,8);B.ball((lx,-.02,k),(.40,.40,.36),org,{"th"+n:.4,"sh"+n:.6},3)
        B.box((lx,0,(k-.10+.42)/2),(.98,.98,k-.10-.42),mint,"sh"+n,b=.13,seg=3);B.box((lx,-.50,k-.55),(.52,.06,.34),mint2,"sh"+n,b=.03)
        B.box((lx,-.16,.30),(1.20,1.66,.52),org,"ft"+n,b=.16,seg=3);B.box((lx,-.16,.07),(1.26,1.74,.14),'3a3f4a',"ft"+n,b=.04);B.box((lx,-.80,.28),(1.10,.44,.38),org2,"ft"+n,b=.12)
    # голова-телевизор
    hz=zt;H="head";c=(0,0,hz+.94);[B.cone((0,0,hz-.06+i*.07),(0,0,hz+.01+i*.07),.34-.03*(i%2),.34-.03*(i%2),['4a5563','6b7887'][i%2],{"head":.6,"chest":.4},k=16) for i in range(3)]
    B.box(c,(2.24,1.24,1.60),org,H,b=.20,seg=4);B.box((0,.52,c[2]),(1.70,.60,1.20),org2,H,b=.16,seg=3);B.box((0,-.605,c[2]),(2.02,.08,1.40),cream,H,b=.04);B.box((-.20,-.640,c[2]+.03),(1.56,.05,1.16),'2a3038',H,b=.05)
    pts=faces.oval(-.20,c[2]+.03,.735,.545,28,.42);faces.poly(B,pts,-.668,'0c2a38');faces.poly(B,faces.oval(-.62,c[2]+.36,.16,.07,12,.8,.5),-.670,'1d4a5c')
    for i,(zz,q_) in enumerate(((.42,.13),(.08,.13))):B.cone((.80,-.64,c[2]+zz),(.80,-.76,c[2]+zz),q_,q_*.9,'5a3a22',H,k=16);B.box((.80,-.77,c[2]+zz+.05),(.035,.03,.12),cream,H)
    for i in range(5):B.box((.80,-.65,c[2]-.20-i*.085),(.26,.03,.035),'8a5a34',H)
    for sx in(-1,1):
        B.cone((sx*1.10,0,c[2]),(sx*1.24,0,c[2]),.30,.26,cream,H,k=18);B.cone((sx*1.22,0,c[2]),(sx*1.30,0,c[2]),.14,.12,org2,H,k=14)
        a0=(sx*.16,.05,c[2]+.80);
        for i in range(6):
            u0,u1=i/6,(i+1)/6;q0,q1=[(sx*(.16+.78*u),.05,c[2]+.80+1.06*u) for u in(u0,u1)];B.cone(q0,q1,.045,.040,'c4ccd6',{"head":1-.75*(u0+.08),"head.lag":.75*(u0+.08)},k=8)
        B.ball((sx*.95,.05,c[2]+1.90),(.13,.13,.13),'ff4f4f',{"head":.25,"head.lag":.75},2,m=1)
    B.box((0,.05,c[2]+.82),(.62,.42,.16),cream,H,b=.05)
    o=B.obj(name,col,arm);f=screen_face(name,col,arm,-.20,c[2]+.03);return arm,[o,f]
def screen_face(name,col,arm,cx,cz,y=-.684,c=CYAN):
    """глаза-пиксели и рот-полоска, те же ключи, что у людей"""
    def build(**k):
        g=lambda n:k.get(n,0);B=MB()
        for x,w in((-1,"R"),(1,"L")):
            shut=min(1,g("blink")+g("wink"+w));wd=g("wide");rx=.135+.025*wd;rz=(.215+.045*wd)*(1-.90*shut)*(1-.50*g("squint"));ex=cx+x*.315+g("lookx")*.10;ez=cz+.13+g("lookz")*.085+.035*g("up")+.03*g("br"+w)
            P=[]
            for px,pz in faces.oval(0,0,rx,rz,16,.42):
                u=(px*x)/rx;P.append((ex+px,ez+pz+(.5+.5*pz/max(rz,1e-4))*(.13*g("angry")*(u-.6)-.12*g("sad")*(u+.5))))      # верхний край наклоняется: злость, грусть
            faces.poly(B,P,y,c,1);faces.poly(B,[(ex+a*.25-rx*.34,ez+b*.20+rz*.42) for a,b in faces.oval(0,0,rx,rz,8,.6)],y-.006,'ffffff',1)
            s_=.02+.98*min(1,.7*g("smile")+.5*g("grin"));faces.poly(B,faces.oval(cx+x*.55,cz-.12,.085*s_,.045*s_,10,.7),y,'ff8fb0',1)
        N=11;X=[-1+2*i/(N-1) for i in range(N)];hw=.20+.09*g("smile")+.07*g("grin")-.09*g("o")+.02*g("op");mz=cz-.245
        cv=lambda u:.150*g("smile")*(u*u-.35)-.120*g("sad")*(u*u-.45)
        zu=lambda u:mz+cv(u)+(1-u**4)*(.030+.030*g("op")+.045*g("grin")+.055*g("o"));zl=lambda u:mz+cv(u)-(1-u**4)*(.030+.190*g("op")+.045*g("grin")+.080*g("o"))
        def strip(a,b,y_,cc,kx,m):v=[(cx+u*hw*kx,y_,a(u)) for u in X]+[(cx+u*hw*kx,y_,b(u)) for u in X];B.add(v,[(i,i+1,N+i+1,N+i) for i in range(N-1)],cc,"head",m)
        strip(zu,zl,y,c,1.,1);d_=.034;strip(lambda u:zu(u)-d_*(1-u**6),lambda u:min(zu(u)-d_*(1-u**6)-.0004,zl(u)+d_*(1-u**6)),y-.005,'0c2a38',.86,0)
        return B
    return faces.finish(M,name,col,arm,build,faces.HK)
def screens(arm,D,texts,put,text,obj,bonechild,cx=-.20):
    """texts: {имя: [(строка, высота, dz, цвет)…]} → тёмный щиток с буквами на экране; put(ключ, объект)"""
    cz=D["hipz"]+D["neck"]+.94+.03;L={}
    for k,rows in texts.items():
        B=MB();faces.poly(B,faces.oval(cx,cz,.735,.545,28,.42),-.700,'0c2a38');o=obj(B,"Экран "+k,"Реквизит");bonechild(o,arm,"head");L[k]=[o];o.visible_shadow=False
        for s,h,dz,c in rows:t=text(s,(cx,-.712,cz+dz),h,c,"Реквизит",ex=.004,emit=1.7);bonechild(t,arm,"head");t.visible_shadow=False;L[k].append(t)
        put("scr:"+k,L[k])
    return L
def door(arm,D,obj,bonechild,empty,text):
    """дверца на груди: пустышка-петля слева, поворот z открывает"""
    z=D["hipz"];zt=z+D["neck"];cz=(z+.80+zt)/2;e=empty("Петля дверцы",(-.70,-.755,cz-.04));bonechild(e,arm,"chest");B=MB();B.box((.70,0,0),(1.40,.10,.98),'ff9a3c',b=.05,seg=3);B.box((.70,-.055,0),(1.18,.03,.76),'ffb35c',b=.03)
    n=20
    for i in range(n):a,b=2*pi*i/n,2*pi*(i+1)/n;B.cone((.70+.23*cos(a),-.085,.10+.23*sin(a)),(.70+.23*cos(b),-.085,.10+.23*sin(b)),.036,.036,'d9731c',k=6)
    B.cone((.70,-.05,.10),(.70,-.082,.10),.20,.20,'ffe9a0',k=20,m=1);B.box((1.22,-.09,-.04),(.07,.08,.26),'5a3a22',b=.03);[B.box((.02,-.03,s*.32),(.10,.10,.16),'8d95a3',b=.03) for s in(-1,1)];o=obj(B,"Дверца","Реквизит");o.parent=e
    t=text("НЕ ТРЯСТИ",(.70,-.078,-.27),.155,'8a3a10',"Реквизит",ex=.004);t.parent=e;return e,[o,t]
