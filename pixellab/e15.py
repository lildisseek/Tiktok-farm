"""15 — что держит самолёт в небе (крыло отклоняет поток вниз, разность давлений)"""
from px8 import *
A="#7fc8ff";RD="#ff7a66";BL="#6fb8ff";YE="#ffd27a";GR="#8fe3a0";WB=(226,234,242)
def cloudlet(g,x,y,k,c=(52,72,96)):
    for a,b,r_ in((-16,2,9),(-4,-4,13),(10,-1,11),(21,4,7)):g.circ(x+a*k,y+b*k,r_*k,c)
    g.rect(x-24*k,y+3*k,x+27*k,y+9*k,c)
def plane(g,x,y,k=1.,t=0.,tilt=0.,lights=True):
    """лайнер сбоку, летит вправо"""
    ca,sa=cos(tilt),sin(tilt);T=lambda a,b:(x+(a*ca+b*sa)*k,y+(-a*sa+b*ca)*k);P=lambda *L:[T(*p) for p in L]
    g.poly(P((-74,-6),(-98,-40),(-84,-41),(-56,-10)),lit(A,-.1));g.poly(P((-80,-22),(-88,-34),(-84,-36),(-72,-20)),lit(A,.35))
    g.poly(P((-86,-7),(-60,-13),(66,-13),(84,-8),(93,0),(84,7),(62,11),(-46,11),(-70,4)),WB,lit(WB,-.35));g.poly(P((-70,4),(-46,11),(62,11),(84,7),(90,2),(20,4)),lit(WB,-.16));g.line(P((-78,-1),(78,-1)),lit(A,-.1),max(1,round(2*k)))
    [g.rect(*T(a,-7),*T(a+3,-3.5),(70,100,132)) for a in range(-52,66,9)];g.poly(P((74,-9),(83,-7),(87,-3),(76,-3)),(60,90,122))
    g.poly(P((-92,-8),(-70,-6),(-84,2),(-100,1)),(186,200,214),lit(WB,-.4))
    g.poly(P((-18,22),(12,22),(16,28),(12,33),(-16,32),(-20,27)),(150,166,186),(90,106,126));g.poly(P((12,22),(16,28),(12,33),(9,28)),(60,76,96))
    g.poly(P((34,4),(8,6),(-46,30),(-34,31),(4,16),(30,9)),(196,208,222),lit(WB,-.45))
    if lights and (t*1.4)%1<.25:g.rect(*T(-47,29),*T(-44,32),RD)
AL=math.radians(9)
def foil():
    """профиль крыла с углом атаки, нос слева"""
    U=[(0,0),(.02,.045),(.07,.085),(.16,.122),(.3,.142),(.45,.135),(.62,.108),(.8,.064),(1,0)];L=[(1,0),(.8,-.004),(.55,-.016),(.3,-.032),(.12,-.036),(.03,-.022)]
    c=128;ox,oy=72,222;return [(ox+(a*cos(AL)+b*sin(AL))*c,oy+(a*sin(AL)-b*cos(AL))*c) for a,b in U+L]
FO=foil()
def stream(y0,x):
    """линия потока: обтекает крыло и уходит вниз"""
    cx,cy=138,216;d=y0-cy;up=d<0;w=math.exp(-abs(d)/58.)
    r=math.exp(-((x-118)/52.)**2);lift=-(24 if up else -13)*w*r*(1 if up else .9)
    dn=26*w*ss(x,120,250)+ (0 if not up else 0);rise=-9*w*ss(x,20,84)*(1-ss(x,90,170))
    return y0+lift+dn+rise+(20*w*ss(x,84,196) if up else 9*w*ss(x,84,196))
def flow(g,t,cu,cd,n=60,ys=None,big=False):
    ys=ys or (112,132,152,172,190,206,232,248,266,286,308)
    for j,y0 in enumerate(ys):
        P=[(x,stream(y0,x)) for x in range(14,259,4)];c=cu if y0<216 else cd;g.line(P,mx(c,DARK,.62),1)
        for i in range(5):
            v=1.25 if y0<216 else .95;x=14+((t*78*v+i*49+j*17)%245);g.line([(x,stream(y0,x)),(min(258,x+9),stream(y0,min(258,x+9)))],c,2)
def wing(g):
    g.poly(FO,(176,192,210),WHITE);Q=[(a,b+3) for a,b in FO[2:8]];g.line(Q,(226,236,244),2);cx=sum(a for a,b in FO)/len(FO);[g.circ(72+128*q,222+128*q*math.tan(AL)-6+q*2,2,(110,128,150)) for q in(.25,.45,.65)]
def scene(g,t,s,u):
    if s==0 or s==9:
        g.grad(12,96,258,376,"#17324c","#2a5a7c");q=random.Random(3)
        for i in range(8):k=q.uniform(.6,1.5);x=280-((t*40*k+q.uniform(0,330))%330);cloudlet(g,x,q.uniform(130,366),k,mx("#3b6a8c","#6b98b6",(k-.6)/.9))
        y=226+4*sin(t*1.8);plane(g,136,y,1.18,t,.05+.015*sin(t*1.8));g.lab("70 ТОНН",80,132,110,y-16,YE);p=(t*1.2)%1
        [g.line([(18+q_,y+o),(18+q_-14,y+o)],(150,190,216)) for q_,o in((26-20*p,-8),(18-16*p,6))];g.text(136,330,"ПОД НИМ ПУСТО",WHITE,10)
    if s==1:
        flow(g,t,A,A);wing(g);k=ss(u,.8,1.8)
        if k>0:g.dash((72,222),(72+168*k,222),GREY,4,4);g.arc(72,222,150,0,8.6*k,YE,2)
        g.lab("НАКЛОН",226,196,222,233,YE)
        if u>2.6:
            for x in(206,228,250):y=stream(232,x);p=(t*1.3+x*.02)%1;g.arrow(x,y+4+6*p,x,y+30+6*p,RD,3,9)
            g.text(206,340,"ВОЗДУХ ВНИЗ",RD,10)
    if s==2:
        yy,xx=np.mgrid[100:372,13:258].astype(float);k=ss(u,.1,1.2);a=np.exp(-(((xx-122)/66)**2+((yy-184)/30)**2));b=np.exp(-(((xx-118)/62)**2+((yy-258)/28)**2));Z=np.zeros(xx.shape+(3,));f=lambda m:np.floor(m*5+BAY[yy.astype(int)%4,xx.astype(int)%4]*.9)/5
        Z+=f(a)[...,None]*np.array([20,70,130])*k;Z+=f(b)[...,None]*np.array([150,52,36])*k;g.add(Z.astype(np.int16),13,100);q=random.Random(5)
        for i in range(120):
            x0,y0,ph=q.uniform(14,256),q.uniform(108,360),q.uniform(0,6);x=14+((x0+t*(34 if y0<222 else 24))%242);y=stream(y0,x);
            if y0<222:
                if abs(x-122)<62 and y>150 and i%3:continue
                g.circ(x,y+sin(t*6+ph),1.6,"#a9d4ff")
            else:g.circ(x,y+sin(t*6+ph),1.8,"#ffb09c");abs(x-118)<62 and y<292 and g.circ(x+5,y+4*sin(ph),1.8,"#ffb09c")
        wing(g);p=.5+.5*sin(t*4)
        for x in(94,124,154):yb=222+(x-72)*math.tan(AL)+8;g.arrow(x,yb+34+4*p,x,yb+5+2*p,RD,3,9)
        [(g.rect(135-w,y_-8,135+w,y_+8,(9,20,30)),g.text(135,y_,s_,c_,z_)) for y_,s_,c_,z_,w in((124,"ДАВЛЕНИЕ НИЖЕ",BL,12,54),(322,"ДАВЛЕНИЕ ВЫШЕ",RD,12,54),(344,"ВОЗДУХ ТОЛКАЕТ ВВЕРХ",YE,10,66))]
    if s==3:
        g.grad(12,96,258,376,"#17324c","#2a5a7c");q=random.Random(6)
        for i in range(7):k=q.uniform(.6,1.4);x=280-((t*46*k+q.uniform(0,330))%330);cloudlet(g,x,q.uniform(110,366),k,mx("#3b6a8c","#6b98b6",(k-.6)/.9))
        y=236+3*sin(t*1.8);k=ss(u,.3,1.4);plane(g,132,y,1.0,t,.05)
        g.arrow(132,y-16,132,y-16-74*k,GR,5,14);g.arrow(132,y+32,132,y+32+66*k,RD,5,14);u>1.2 and (g.text(176,y-74,"ПОДЪЁМ",GR,12),g.text(170,y+82,"ВЕС",RD,12))
        if u>2.2:
            z=ss(u,2.2,3.);g.arrow(226,y,226+26*z,y,YE,4,11);g.arrow(30,y,30-14*z,y,GREY,4,9);g.text(224,y-16,"ТЯГА",YE,10)
        if u>4.4:g.rect(48,344,222,362,(15,31,46),A);g.text(135,353,"НЕТ СКОРОСТИ, НЕТ ПОДЪЁМА",WHITE,10)
V=dict(num=15,title=("ЧТО ДЕРЖИТ","САМОЛЁТ В НЕБЕ?"),acc=A,scene=scene,steps=(("ВЕС",("Он весит 70 тонн","и ни на чём не висит.")),("КРЫЛО",("Крыло чуть наклонено","и гонит воздух вниз.")),("ДАВЛЕНИЕ",("Над крылом давление ниже,","под крылом выше.")),("ПОДЪЁМ",("Крыло толкает воздух вниз,","воздух толкает крыло вверх."))))
