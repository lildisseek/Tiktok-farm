"""13 — почему в пачке чипсов половина воздуха (азот вместо кислорода, подушка от ударов)"""
from px8 import *
A="#ff9f5a";RB="#d8483e";RD="#ff6b5e";BL="#7fb4ff";YE="#ffd27a";CH="#f2c25a"
def chip(g,x,y,a,k=1.,c=CH,bend=0.):
    """чипс: овал с волнами"""
    ca,sa=cos(a),sin(a);P=[];n=18
    for i in range(n):q=i/n*2*pi;px_,py=11*k*cos(q)*(1+.05*sin(3*q)),(6.2-bend*2.4)*k*sin(q)+bend*3.4*k*cos(q)**2;P.append((x+px_*ca-py*sa,y+px_*sa+py*ca))
    g.poly(P,lit(c,-.3));Q=[(px_-.8*k*(1 if True else 0),py-1.1*k) for px_,py in P];g.poly(Q,c)
    for q in(-5,0,5):g.line([(x+q*k*ca+2.6*k*sa-.8,y+q*k*sa-2.6*k*ca-1),(x+q*k*ca-2.6*k*sa-.8,y+q*k*sa+2.6*k*ca-1)],lit(c,-.16))
    g.px(x+(-6*ca+1*sa)*k,y+(-6*sa-1*ca)*k,lit(c,.5),max(1,round(1.4*k)))
_q=random.Random(6)
def heap(n,w,h,seed=6):
    q=random.Random(seed);L=[]
    for i in range(n):r_=i/n;L.append((q.uniform(-w,w)*(1-.12*r_),-h*r_+q.uniform(-3,3),q.uniform(-.7,.7),q.uniform(.85,1.1)))
    return L
HP=heap(34,46,62)
def bag(g,x,y,w=70,h=104,open_=0.,cut=True,puff=1.,t=0.,sq=0.,chips=True,label=True):
    """пачка: контур с зубчатым швом; cut — окно внутрь"""
    pw=w*(1+.10*puff+.12*sq);hh=h*(1-.18*sq);L=[];R=[]
    for i in range(15):
        k=i/14;b=pw*(.80+.20*sin(pi*k)**.7*puff+.06*(1-puff)*sin(k*9));L.append((x-b,y-hh+2*hh*k));R.append((x+b,y-hh+2*hh*k))
    P=L+R[::-1];g.poly(P,lit(RB,-.3));g.poly([(a+(3 if a<x else -5),b) for a,b in P],RB);g.poly([(x-pw*.72,y-hh+6),(x-pw*.58,y-hh+6),(x-pw*.66,y+hh-8),(x-pw*.80,y+hh-8)],lit(RB,.28))
    for yy,s_ in((y-hh,-1),(y+hh,1)):
        if s_<0 and open_>0:continue
        ww=pw*.80;g.rect(x-ww,yy-(9 if s_<0 else 0),x+ww,yy+(0 if s_<0 else 9),lit(RB,-.18));[g.line([(q,yy-(8 if s_<0 else -1)),(q,yy-(1 if s_<0 else -8))],lit(RB,-.4)) for q in range(int(x-ww)+3,int(x+ww),5)]
    if open_>0:
        P=[(x-pw*.8+pw*1.6*i/12,y-hh+(4 if i%2 else -5)) for i in range(13)];g.poly(P+[(x+pw*.8,y-hh+12),(x-pw*.8,y-hh+12)],lit(RB,.12));g.ell(x,y-hh+9,pw*.74,6,(60,26,30))
    if cut:
        a,b,c,d=x-pw*.68,y-hh+22,x+pw*.68,y+hh-12;g.rect(a,b,c,d,(48,26,34),lit(RB,.45));return a,b,c,d
    if label:g.ell(x,y-6,pw*.62,30,YE);g.ell(x,y-6,pw*.54,25,(150,40,40));g.text(x,y-6,"ЧИПСЫ",WHITE,14);chip(g,x,y+44,.3,1.5);chip(g,x-20,y+52,-.4,1.2)
def mol(g,x,y,a,c,s,k=1.):
    dx,dy=4.2*k*cos(a),4.2*k*sin(a);g.ball(x-dx,y-dy,4.6*k,c);g.ball(x+dx,y+dy,4.6*k,c)
    if s:g.text(x,y-11*k,s,c,8)
def scene(g,t,s,u):
    if s==0:
        x,y=135,238;w=2*sin(t*2.2);a,b,c,d=bag(g,x,y,74,108,1. if u<4.3 or True else 0,True,1.,t);mid=(b+d)/2+6;g.dash((a,mid-8),(c,mid-8),YE,4,3,t*10)
        for dx,dy,r_,k in HP:chip(g,x+dx,d-9+dy*1.02,r_,k)
        for i in range(9):q=random.Random(i);X=lerp(a+8,c-8,q.random())+3*sin(t*1.3+i);Y=lerp(b+8,mid-18,q.random())+3*cos(t*1.7+i);g.circ(X,Y,2,None,(150,120,130))
        g.arrow(c+9,mid-12,c+9,b+2,WHITE,1,5);g.arrow(c+9,b+2,c+9,mid-12,WHITE,1,5);g.text(x,(b+mid)/2-4,"ПУСТО?",mx(YE,(48,26,34),.5-.5*cos(t*5)*.4),14)
    if s==1:
        k=ss(u,1.6,6.4);cc=mx(CH,"#8a6a3a",k);q=random.Random(3)
        for i in range(6):x=(62,135,206,92,172,135)[i];y=(300,316,298,336,338,286)[i];chip(g,x,y,(-.25,.1,.3,.15,-.2,0)[i],2.4,cc,.9*k)
        for i in range(9):
            x0,ph=q.uniform(30,240),q.uniform(0,1);p=(t*.34+ph)%1;y=lerp(108,276,p);mol(g,x0+8*sin(t*2+i),y,t*2+i,RD,"O₂" if i%2==0 else "")
            if p>.93:g.glow(x0,284,14,YE,.7)
        for i in range(6):
            x0,ph=q.uniform(30,240),q.uniform(0,1);p=(t*.4+ph)%1;x,y=x0+5*sin(t*1.7+i),lerp(108,280,p);g.poly([(x,y-6),(x+4,y+1),(x-4,y+1)],BL);g.circ(x,y+2,4,BL);g.px(x-2,y+1,WHITE)
        g.lab("КИСЛОРОД",70,116,96,150,RD);g.lab("ВЛАГА",206,116,186,150,BL)
        if k>.5:g.text(135,360,"ГОРЬКИЕ И МЯГКИЕ" if k>.8 else "ПОРТЯТСЯ...",YE,10)
    if s==2:
        x,y=135,254;a,b,c,d=bag(g,x,y,72,96,1.,True,.75+.25*ss(u,1,5),t);k=ss(u,.8,5.4)
        for dx,dy,r_,z in HP:chip(g,x+dx*.96,d-9+dy*.86,r_,z*.95)
        g.rect(x-9,96,x+9,b+16,(120,138,160));g.rect(x-9,96,x-5,b+16,(170,188,208));g.rect(x-13,b+10,x+13,b+18,(90,106,128));q=random.Random(9)
        for i in range(8):
            ph=q.uniform(0,1);p=(u*.55+ph)%1
            if u>.4:X=x+(q.uniform(-1,1))*46*ss(p,.1,.9);Y=lerp(b+22,b+22+q.uniform(20,56),ss(p,0,.8));mol(g,X,Y,t*2+i,BL,"N₂" if i%3==0 else "",.95)
        for i in range(9):
            t0=.6+i*.5;v=u-t0;sx=-1 if i%2 else 1;x0,y0=x+q.uniform(-38,38),b+26+q.uniform(0,34)
            if v<0:mol(g,x0+2*sin(t*3+i),y0+2*cos(t*2.6+i),t*2+i,RD,"O₂" if i%2 else "",.95)
            elif v<1.3:p=v/1.3;X=lerp(x0,x+sx*(52+60*p),ss(p,0,.7));Y=lerp(y0,b-10-52*p,p);mol(g,X,Y,t*5+i,mx(RD,DARK,ss(p,.6,1)),"",.95)
        g.lab("АЗОТ",62,116,x-9,142,BL);g.lab("КИСЛОРОД",208,108,222,150,RD) if .8<u<6 else g.text(208,116,"КИСЛОРОДА НЕТ",A,10) if u>=6 else None
    if s==3:
        GY=332;g.rect(12,GY,258,376,(40,54,72));g.rect(12,GY,258,GY+3,(96,118,144));per=4.4;v=(u%per);h=lambda q:0
        for j,(x,puff) in enumerate(((76,1.),(194,.0))):
            H=62;f=.55;g_=2*150/f**2;w0=v-.35
            if w0<0:z=150;sq=0
            elif w0<f:z=150-.5*g_*w0*w0;sq=0
            else:
                q=w0-f
                if puff:z=abs(44*sin(q*4.6))*math.exp(-1.25*q);sq=math.exp(-3*q)*max(0,cos(q*9.2))
                else:z=0;sq=.0+.95*min(1,q/.07)
            y=GY-H*(1-.18*sq)-9-z;hit=w0>=f;a,b,c,d=bag(g,x,y,42,H,0,True,puff,t,sq*(1 if puff else .55));q_=random.Random(5)
            if puff or not hit:
                for dx,dy,r_,z_ in heap(15,24,34,4):chip(g,x+dx,d-7+dy,r_,z_*.78)
                if puff:[mol(g,x+q_.uniform(-22,22)+2*sin(t*2+i),b+7+q_.uniform(0,14),t+i,BL,"",.6) for i in range(5)]
            else:
                for i in range(70):X=x+q_.uniform(-26,26);Y=d-2-abs(q_.gauss(0,9));g.rect(X,Y,X+q_.randint(1,3),Y+q_.randint(0,2),mx(CH,"#b8842e",q_.random()))
            if hit and w0-f<.5:
                p=(w0-f)/.5;[g.circ(x+sx*(44+22*p),GY-4-6*p,3*(1-p)+1,(150,168,186)) for sx in(-1,1)]
        if v>1.1:g.text(76,130,"ЦЕЛЫЕ",A,12);g.text(194,130,"КРОШКИ",GREY,12)
        g.text(76,350,"С ГАЗОМ",BL,10);g.text(194,350,"БЕЗ ГАЗА",WHITE,10);u>4.4 and g.text(135,367,"ВЕС НА ПАЧКЕ УКАЗАН БЕЗ ГАЗА",YE,9)
V=dict(num=13,title=("ПОЧЕМУ В ЧИПСАХ","ПОЛПАЧКИ ВОЗДУХА?"),acc=A,scene=scene,steps=(("ПАЧКА",("Открыл, а там половина.","Тебя обманули?")),("ВРАГИ ЧИПСОВ",("От кислорода жир горчит.","От влаги чипсы мякнут.")),("АЗОТ",("Поэтому воздух выгоняют","и закачивают азот.")),("ПОДУШКА",("Газ держит удар в дороге.","Без него будут крошки."))))
