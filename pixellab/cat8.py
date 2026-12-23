"""Пиксельный кот сбоку: перед и зад крутятся вокруг спины отдельно (rf, rr: 0 — лапы вниз, pi — лапы вверх)"""
from px8 import *
OC,DC,LC,OL=(244,164,86),(204,116,48),(255,232,200),(74,42,30)
class Part:
    def __init__(s,g):s.g=g;s.P=[]
    def ell(s,x,y,rx,ry,c):s.P.append(("e",x,y,rx,ry,c))
    def cap(s,a,b,w,c):s.P.append(("c",a,b,w,c))
    def poly(s,P,c):s.P.append(("p",P,c))
    def draw(s,o=1):
        g=s.g
        if o:
            for q in s.P:
                if q[0]=="e":g.ell(q[1],q[2],q[3]+1,q[4]+1,OL)
                if q[0]=="c":cap(g,q[1],q[2],q[3]+2,OL)
                if q[0]=="p":g.poly(q[1],OL);g.line(list(q[1])+[q[1][0]],OL,3)
        for q in s.P:
            if q[0]=="e":g.ell(*q[1:])
            if q[0]=="c":cap(g,*q[1:])
            if q[0]=="p":g.poly(q[1],q[2])
        s.P=[]
def cap(g,a,b,w,c):
    g.line([a,b],c,max(1,round(w)));r=w/2-.3
    if r>=1:g.circ(a[0],a[1],r,c);g.circ(b[0],b[1],r,c)
def cat(g,x,y,rf=0.,rr=0.,rh=None,lf=.6,lr=.6,k=1.,t=0.,tail=0.,wig=0.,arch=0.,blink=False,scared=0.,hit=0.,look=0.):
    rh=rf if rh is None else rh;p=Part(g);X=lambda a:x+a*k;Y=lambda b:y+b*k;R=11
    cf,sf,cr,sr,ch=cos(rf),sin(rf),cos(rr),sin(rr),cos(rh)
    # хвост
    P=[];b0=(-28,-4*cr)
    for i in range(9):q=i/8;P.append((X(b0[0]-19*q-3*sin(q*3)),Y(b0[1]-cr*(20*q*q)+7*q*sin(t*5+q*3+tail)+tail*6*q)))
    for a,b in zip(P,P[1:]):p.cap(a,b,5*k,OC)
    p.draw();g.circ(P[-1][0],P[-1][1],2*k,DC)
    legs=[]
    for c,s,xb,L,ex,sl,ph in((cr,sr,-17,11+13*lr,lr,-7,0),(cf,sf,14,10+13*lf,lf,7,1.7)):
        for i in(-1,1):
            w=wig*sin(t*9+ph+i*1.3);base=(xb+i*2.5,R*.55*c-i*4.5*s);tip=(base[0]+sl*ex*(1 if ex>.3 else .3)+w*5+i*1.5,base[1]+(L-hit*8)*c+w*3-(0 if abs(c)>.2 else i*2));kn=((base[0]+tip[0])/2+(5 if xb<0 else -4)*(1-ex*.7)+hit*5*(1 if xb<0 else -1),(base[1]+tip[1])/2);legs.append((i*c*5+L*.6*s,base,kn,tip,c,s))
    def leg(q):
        d,b,kn,tp,c,s=q;fr=d<=0;cc=lit(OC,-.18) if fr else OC;p.cap((X(b[0]),Y(b[1])),(X(kn[0]),Y(kn[1])),8*k,cc);p.cap((X(kn[0]),Y(kn[1])),(X(tp[0]),Y(tp[1])),6*k,cc);pw=(4.6+1.6*max(0,s))*k;p.ell(X(tp[0]+1),Y(tp[1]),pw,pw*.8,LC if not fr else lit(LC,-.18));p.draw()
        if s>.6:[g.px(X(tp[0]+a),Y(tp[1]+b_),(240,150,150),max(1,round(k*1.3))) for a,b_ in((-1,0),(1.5,-1.5),(2.5,.8))]
    [leg(q) for q in legs if q[0]<=0]
    ay=-arch*7;p.ell(X(-15),Y(0),15*k,R*k,OC);p.ell(X(13),Y(-1),14*k,(R)*k,OC);p.ell(X(-1),Y(ay-.5),17*k,(R-.5)*k,OC);p.draw()
    for c,s,cx,rx in((cr,sr,-15,12),(cf,sf,13,11)):
        if s>-.35:g.ell(X(cx),Y(R*.74*c),rx*k,(1.6+6.5*max(0,s))*k,LC)
    for c,s,L_ in((cr,sr,(-25,-18,-11)),(cf,sf,(0,7,14))):
        for a in L_:
            y1=-R*c*.98;y2=y1+R*c*.95 if s>-.4 else R*c*.6
            if abs(c)<.35 and s<0:y1,y2=-R*.8,R*.8
            if abs(c)<.35 and s>0:continue
            g.line([(X(a),Y(y1+(ay*.6 if -8<a<8 else 0))),(X(a-1.5),Y(y2+(ay*.6 if -8<a<8 else 0)))],DC,max(1,round(2.4*k)))
    [leg(q) for q in legs if q[0]>0]
    # голова
    hx,hy=31,-7.5*ch-look*2;q=ch if abs(ch)>.3 else (.3 if ch>=0 else -.3)
    for a,b in((25,21),(38,42)):p.poly([(X(a-4.5),Y(hy-6*q)),(X(b),Y(hy-19*q)),(X(a+4.5),Y(hy-7*q))],OC)
    p.ell(X(hx),Y(hy),12.5*k,11*k,OC);p.draw();[g.poly([(X(a-2),Y(hy-8*q)),(X((a+b*2)/3),Y(hy-15*q)),(X(a+2),Y(hy-8.5*q))],(236,140,130)) for a,b in((25,21),(38,42))]
    [g.line([(X(a),Y(hy-10.5*q)),(X(a),Y(hy-5.5*q))],DC,max(1,round(1.8*k))) for a in(28,32,36)]
    g.ell(X(36),Y(hy+4.5*q),6*k,4.2*k,LC)
    for a in(27.5,37):
        if blink:g.line([(X(a-3),Y(hy-1*q)),(X(a+3),Y(hy-1*q))],OL,max(1,round(k)))
        else:g.ell(X(a),Y(hy-1.2*q),(3.1+scared*.9)*k,(3.7+scared*1.2)*k,(250,250,235));g.ell(X(a+.8),Y(hy-1.*q),(1.7-scared*.5)*k,(2.8-scared*1.)*k,(40,70,50));g.px(X(a+.2),Y(hy-2.6*q),WHITE,max(1,round(k*.8)))
    g.poly([(X(38),Y(hy+2*q)),(X(42),Y(hy+2*q)),(X(40),Y(hy+4.4*q))],(230,110,110));g.line([(X(40),Y(hy+4.4*q)),(X(39),Y(hy+6.5*q)),(X(36.5),Y(hy+6.8*q))],OL)
    if scared>.5:g.ell(X(38.5),Y(hy+8*q),2.2*k,2.4*k,(120,40,40))
    [g.line([(X(41),Y(hy+(4+i)*q)),(X(51),Y(hy+(3+i*2.4)*q))],(250,240,225)) for i in(-.6,.8)]
