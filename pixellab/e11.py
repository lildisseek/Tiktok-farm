"""11 — откуда берётся молния (разделение зарядов → ступенчатый лидер → обратный удар → гром)"""
from px8 import *
A="#a9b8ff";YE="#fff0a0";RD="#ff8a7a";CY="#7fd4ff";CL=((58,70,98),(78,92,124),(104,120,154));GY=344
_r=random.Random(5);PUF=[(135,142,46),(84,154,34),(188,152,36),(50,170,22),(222,168,24),(108,132,32),(166,130,34),(135,166,28),(92,170,24),(180,170,24)]
def cloud(g,t,fl=0.,cut=False):
    for d,c in((0,CL[0]),(-3,CL[1]),(-8,CL[2])):
        for i,(x,y,r_) in enumerate(PUF):b=1.2*sin(t*.8+i);g.circ(x+b*(d==0),y+d*1.2,r_+(3 if d==0 else -2 if d==-3 else -13),mx(c,(236,240,255),fl*.8))
    g.rect(36,178,236,190,mx(CL[0],(236,240,255),fl*.8));[g.circ(x,188+(x//14)%2*2,8,mx(CL[0],(236,240,255),fl*.8)) for x in range(42,234,14)];[g.circ(x,184,5,mx(CL[1],(236,240,255),fl*.8)) for x in range(56,220,28)]
def ground(g,t,fl=0.):
    c=mx((30,48,58),(150,170,200),fl*.5);g.rect(12,GY,258,376,c);g.rect(12,GY,258,GY+2,mx((70,104,104),WHITE,fl*.5))
    x=204;g.rect(x-22,GY-24,x+22,GY,mx((66,58,74),WHITE,fl*.4));g.poly([(x-28,GY-24),(x,GY-44),(x+28,GY-24)],mx((104,62,66),WHITE,fl*.4));g.rect(x-15,GY-18,x-6,GY-9,(252,220,140));g.rect(x+4,GY-18,x+13,GY,(46,38,50));g.line([(x,GY-44),(x,GY-60)],(190,204,220),2);g.line([(x+24,GY-25),(x+24,GY)],(150,166,184))
    for tx,h in((52,46),(82,32)):g.rect(tx-3,GY-14,tx+3,GY,(80,60,50));g.circ(tx,GY-14-h*.45,h*.42,mx((44,92,76),WHITE,fl*.4));g.circ(tx-4,GY-18-h*.5,h*.28,mx((66,124,96),WHITE,fl*.4))
def rain(g,t,n=34):
    q=random.Random(4)
    for i in range(n):
        x,v=q.uniform(20,256),q.uniform(.8,1.2);y=196+((t*170*v+q.uniform(0,300))%(GY-196));g.line([(x,y),(x-3,y+7)],(82,122,160))
def bolt(seed,p,q,n,amp):
    r_=random.Random(seed);P=[p]
    for i in range(1,n):k=i/n;P.append((lerp(p[0],q[0],k)+r_.uniform(-amp,amp),lerp(p[1],q[1],k)+r_.uniform(-amp*.25,amp*.25)))
    return P+[q]
TOP=(146,188);ROD=(204,GY-60);MAIN=bolt(11,TOP,ROD,9,12);BR=[(2,bolt(3,MAIN[2],(70,272),5,9)),(4,bolt(8,MAIN[4],(112,314),5,8)),(3,bolt(9,MAIN[3],(240,262),4,8)),(5,bolt(14,MAIN[5],(154,326),4,6))]
def part(P,k):
    """первые k отрезков ломаной"""
    n=int(k);Q=P[:n+1]
    if n<len(P)-1 and k-n>.02:a,b=P[n],P[n+1];Q=Q+[(lerp(a[0],b[0],k-n),lerp(a[1],b[1],k-n))]
    return Q
def pm(g,x,y,sg,r_=6,c=None):
    c=c or (RD if sg>0 else CY);g.circ(x,y,r_,mx(c,DARK,.55),c);g.line([(x-3,y),(x+3,y)],WHITE)
    if sg>0:g.line([(x,y-3),(x,y+3)],WHITE)
def scene(g,t,s,u):
    if s==0:
        f=max(0,1-abs((t%2.4)-1.9)/.09)*.5;cloud(g,t,f);ground(g,t,f*.4);rain(g,t);q=random.Random(2)
        for i in range(13):
            x0,ph,v=q.uniform(66,206),q.uniform(0,1),q.uniform(.32,.5);p=(t*v+ph)%1;x=x0+5*sin(t*3+i);y=182-76*p;[g.line([(x-4*cos(a),y-4*sin(a)),(x+4*cos(a),y+4*sin(a))],(206,236,250)) for a in(0,1.05,2.1)]
        for i in range(8):
            x0,ph,v=q.uniform(70,200),q.uniform(0,1),q.uniform(.4,.6);p=(t*v+ph)%1;g.ball(x0,106+76*p,4,(176,190,206))
        for i in range(4):
            p=(t*1.3+i*.27)%1;x,y=(88,120,156,186)[i],(142,160,134,158)[i]
            if p<.3:[g.line([(x+3*cos(a),y+3*sin(a)),(x+(5+14*p)*cos(a),y+(5+14*p)*sin(a))],YE) for a in(.4,1.7,3.,4.3,5.5)]
        g.lab("ЛЬДИНКИ ВВЕРХ",78,226,98,166,(206,236,250),up=False);g.lab("КРУПА ВНИЗ",206,226,178,160,(196,206,220),up=False)
    if s==1:
        k=ss(u,.2,3.6);cloud(g,t);ground(g,t);rain(g,t,20);q=random.Random(7)
        for i in range(12):
            a,b=q.uniform(72,204),q.uniform(116,178);tx,ty=(86+20*(i%6),114+15*(i//6));x,y=lerp(a,tx,k),lerp(b,ty,k);pm(g,x+1.5*sin(t*4+i),y,1)
        for i in range(14):
            a,b=q.uniform(66,208),q.uniform(116,178);tx,ty=(66+23*(i%7),158+15*(i//7));x,y=lerp(a,tx,k),lerp(b,ty,k);pm(g,x+1.5*sin(t*4+i),y,-1)
        for i in range(9):
            z=ss(u,3.2+i*.12,4.+i*.12)
            if z>0:pm(g,32+27*i,GY+10+12*(1-z),1,5)
        if u>4.4:
            for x in(40,112,140,240):k_=(t*1.6+x*.01)%1;g.arrow(x,206+12*k_,x,236+12*k_,mx(A,DARK,.3),1,5)
            g.text(135,264,"НАПРЯЖЕНИЕ РАСТЁТ",A,10)
    if s==2:
        ground(g,t);rain(g,t,20);cloud(g,t);[pm(g,66+23*i,174,-1,5) for i in range(7)];[pm(g,32+27*i,GY+12,1,5) for i in range(9)]
        st=min(8.3,math.floor(u/.85)+min(1,(u%.85)/.16));k=min(st,7.4);tip=part(MAIN,k)
        for j,P in BR:
            z=(k-j)*1.0
            if z>0:g.line(part(P,min(z,len(P)-1)),mx(A,DARK,.45),1)
        g.line(tip,mx(A,DARK,.1),2);x,y=tip[-1];g.glow(x,y,13,A,.9*(1-min(1,(u%.85)/.5))+.15);g.rect(x-1,y-1,x+1,y+1,WHITE)
        g.lab("РЫВОК ЗА РЫВКОМ",70,214,*tip[-1],A)
        if u>6.6:
            q=ss(u,6.6,8.4);g.line(bolt(int(t*9),ROD,(ROD[0]+3,ROD[1]-22*q),4,2.5),RD,2);g.lab("НАВСТРЕЧУ",226,212,ROD[0]+3,ROD[1]-22*q,RD)
    if s==3:
        hits=(.12,.55,5.0,5.45);f=max([math.exp(-(u-h)*7) if u>=h else 0 for h in hits]);v=u if u<5 else u-5
        if f>.02:g.add(np.full((282,247,3),1,np.int16)*np.array([120,130,170],np.int16)*0+ (np.array([110,120,165])*f*1.1).astype(np.int16),12,96)
        cloud(g,t,f);ground(g,t,f);rain(g,t,20)
        if f>.05:
            for j,P in BR:g.line(P,mx(A,WHITE,.4*f),1 if f<.4 else 2)
            g.line(MAIN,mx(A,DARK,.0),7 if f>.4 else 5);g.line(MAIN,WHITE,3);g.glow(ROD[0],ROD[1],34,YE,.9*f)
        elif v<3.4:g.line(MAIN,mx("#ffb27a",DARK,cl((v-.9)/1.8)),1)
        for i in range(4):
            p=(v-.15-.28*i)/1.7
            if 0<p<1:c=mx(YE,DARK,p);[g.arc(MAIN[4][0],MAIN[4][1],16+150*p,a,b,c,2,(16+150*p)*.8) for a,b in((-60,60),(120,240))]
        if u>1.4:
            a=ss(u,1.4,2.);g.rect(20,212,116,322,(10,20,32),(70,90,112));g.text(68,223,"КАНАЛ МОЛНИИ",YE,10) if False else g.text(68,223,"МОЛНИЯ",YE,10);h=62*ss(u,1.6,3.2);g.rect(30,306-h,56,306,"#ffd27a");g.rect(30,306-h,56,308-h,WHITE);g.text(43,238,"30 000°" if h>60 else "",WHITE,8);h2=62*.19*ss(u,1.6,2.4);g.rect(78,306-h2,104,306,"#ff8a5e");g.text(91,286,"5 500°",WHITE,8);g.text(91,315,"СОЛНЦЕ",GREY,8);g.text(43,315,"РАЗРЯД",GREY,8)
        if .3<u<1.4:g.text(70,252,"БА-БАХ!",YE,17)
V=dict(num=11,title=("ОТКУДА БЕРЁТСЯ","МОЛНИЯ?"),acc=A,scene=scene,steps=(("ТУЧА",("Внутри тучи сталкиваются","льдинки и крупа.")),("ЗАРЯД",("Вверху копится плюс,","внизу минус.")),("ПОИСК ПУТИ",("Разряд рывками ищет","дорогу к земле.")),("УДАР",("Воздух раскаляется","и взрывается. Это гром."))))
