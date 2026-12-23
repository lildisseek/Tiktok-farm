"""07 — почему Луна не падает (орбита — это падение мимо)"""
from globe import *
A="#f0dc9a";RD="#ff7d6e";CY="#7fd4ff";GR="#8fe3a0"
EX,EY,ER=135,292,56;R0=ER+19
def shot(v):
    """снаряд пушки Ньютона: v — доля круговой скорости; точки до удара о землю или полный круг"""
    x,y,vx,vy=0.,R0,v,0.;mu=R0*1.;P=[(x,y)];h=.22
    vx*=1.
    for i in range(9000):
        r=math.hypot(x,y);a=-mu/r**2/ (1);ax,ay=a*x/r,a*y/r;vx+=ax*h;vy+=ay*h;x+=vx*h;y+=vy*h
        if i%4==0:P.append((x,y))
        if math.hypot(x,y)<=ER+1:break
        if v>=.99 and i>50 and x<0 and math.hypot(x,y-R0)<.7:break
    return [(EX+a,EY-b) for a,b in P]
SH=[(.62,.3,1.3,RD,"СЛАБЫЙ БРОСОК"),(.84,2.0,1.6,"#ffd27a","БРОСОК СИЛЬНЕЕ"),(1.,4.0,2.4,GR,"ЕЩЁ СИЛЬНЕЕ: МИМО!")];PT=[shot(s[0]) for s in SH]
def scene(g,t,s,u):
    stars(g,t)
    if s==0:
        ex,ey=94,272;mxx,my=206,146;earth(g,ex,ey,58,t*.35);b=2*sin(t*1.7);moon(g,mxx,my+b,19);ux,uy=ex-mxx,ey-my-b;L=math.hypot(ux,uy);ux/=L;uy/=L;p=(mxx+ux*24,my+b+uy*24);q=(ex-ux*63,ey-uy*63);g.dash(p,q,RD,5,4,t*22,2)
        k=.5+.5*sin(t*5);g.arrow(mxx+ux*24,my+b+uy*24,mxx+ux*(42+5*k),my+b+uy*(42+5*k),RD,2,8);g.text(206,112,"ЛУНА",A,10);g.text(94,346,"ЗЕМЛЯ",CY,10);g.lab("ПРИТЯЖЕНИЕ",74,150,(p[0]+q[0])/2-1,(p[1]+q[1])/2,RD)
    if s==1:
        earth(g,EX,EY,ER,.9);g.poly([(EX-13,EY-ER+4),(EX-5,EY-R0+1),(EX+5,EY-R0+1),(EX+13,EY-ER+4)],(118,104,96));g.poly([(EX-5,EY-R0+1),(EX+5,EY-R0+1),(EX+7,EY-R0+6),(EX-7,EY-R0+6)],WHITE);fire=0
        for (v,t0,d,c,nm),P in zip(SH,PT):
            if u<t0:continue
            k=cl((u-t0)/d);k=k if v>=.99 else k**1.15;n=int(k*(len(P)-1));[g.px(P[i][0],P[i][1],mx(c,DARK,.25)) for i in range(0,n,3)]
            x,y=P[n]
            if v>=.99 and k>=1:n=int((((u-t0)/d)%1)*(len(P)-1));x,y=P[n]
            if v<.99 and k>=1:
                q=cl((u-t0-d)/.5);g.line([(x-4,y-4),(x+4,y+4)],c,2);g.line([(x+4,y-4),(x-4,y+4)],c,2)
                if q<1:g.circ(x,y,3+12*q,None,mx(c,DARK,q),1)
            else:g.ball(x,y,4,c)
            fire=max(fire,1-cl((u-t0)/.25));cur=(c,nm)
        g.rect(EX-10,EY-R0-7,EX+8,EY-R0,(88,98,116));g.rect(EX+6,EY-R0-8,EX+11,EY-R0+1,(120,132,152));g.circ(EX-5,EY-R0+1,4,(60,50,48),(140,120,110))
        if fire>0:g.glow(EX+18,EY-R0-4,16,"#ffd27a",.9*fire);g.ball(EX+16,EY-R0-4,3+3*fire,"#ffd27a",False)
        if u>.5:g.text(135,128,cur[1],cur[0],12)
        if u>6.4:g.text(135,146,"ЭТО УЖЕ ОРБИТА",WHITE,10)
    if s==2:
        ex,ey,R=52,336,180;earth(g,ex,ey,50,.4+t*.12);per=10/3.;i=min(2,int(u/per));p=(u-i*per)/per;SA,DA=88,23;a0=math.radians(SA-DA*i);a1=math.radians(SA-DA*(i+1));f=lambda a:(ex+R*cos(a),ey-R*sin(a))
        [g.px(*f(math.radians(q)),(70,92,110)) for q in np.arange(16,92,1.6)]
        for j in range(i):[g.px(*f(math.radians(q)),A,2) for q in np.arange(SA-DA*(j+1),SA-DA*j,1.4)]
        P0,P1=f(a0),f(a1);tx,ty=sin(a0),cos(a0);d=R*math.tan(a0-a1);T=(P0[0]+tx*d,P0[1]+ty*d);k1,k2=ss(p,.06,.5),ss(p,.56,.92);g.dash(P0,T,CY,4,3,0,1)
        if k1>0:g.arrow(P0[0],P0[1],lerp(P0[0],T[0],max(.12,k1)),lerp(P0[1],T[1],max(.12,k1)),CY,2,8)
        if k2>0:g.arrow(T[0],T[1],lerp(T[0],P1[0],k2),lerp(T[1],P1[1],k2),RD,2,8)
        C=(lerp(lerp(P0[0],T[0],k1),P1[0],k2),lerp(lerp(P0[1],T[1],k1),P1[1],k2));moon(g,C[0],C[1],13);g.text(150,112,"ВБОК: 1 КМ/С",mx((60,80,96),CY,.35+.65*(k1>0 and k2<=0)),10,"lm");g.text(150,126,"ВНИЗ: К ЗЕМЛЕ",mx((60,80,96),RD,.35+.65*(k2>0)),10,"lm");g.text(24,112,"ШАГ %d"%(i+1),A,10,"lm")
    if s==3:
        ex,ey,R=135,236,98;w=u*1.05-1.2;[g.px(ex+R*cos(math.radians(q)),ey+R*sin(math.radians(q)),(66,88,106)) for q in range(0,360,3)]
        for j in range(60):
            a=w-j*.026;c=mx(A,DARK,j/60);x,y=ex+R*cos(a),ey+R*sin(a);g.px(x,y,c,2 if j<26 else 1)
        earth(g,ex,ey,34,t*.8);x,y=ex+R*cos(w),ey+R*sin(w);moon(g,x,y,13);ux,uy=(ex-x)/R,(ey-y)/R;g.arrow(x+ux*17,y+uy*17,x+ux*32,y+uy*32,RD,2,7);g.arrow(x+uy*17,y-ux*17,x+uy*33,y-ux*33,CY,2,7)
        day=int(27*((u*1.05)%6.283)/6.283)+1;g.text(135,290,"ДЕНЬ %02d ИЗ 27"%min(27,day),YEL,10);g.text(135,356,"ОРБИТА = ПАДЕНИЕ МИМО",WHITE,10)
V=dict(num=7,title=("ПОЧЕМУ ЛУНА","НЕ ПАДАЕТ?"),acc=A,scene=scene,steps=(("ПРИТЯЖЕНИЕ",("Земля тянет Луну к себе.","Но Луна не падает.")),("ПУШКА НЬЮТОНА",("Чем сильнее бросок,","тем дальше упадёт ядро.")),("ПРОМАХ",("Луна летит вбок. Поэтому","она падает мимо Земли.")),("ОРБИТА",("Падает и промахивается","уже 4,5 миллиарда лет."))))
