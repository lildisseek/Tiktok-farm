"""09 — почему кот падает на лапы (рефлекс выравнивания)"""
from cat8 import *
A="#ffc45e";RD="#ff7d6e";CY="#7fd4ff"
def wall(g,off):
    """стена дома, мимо которой летит кот"""
    g.rect(12,96,258,376,(26,38,56));per=96
    for j in range(-1,5):
        y=96+j*per-(off%per);g.rect(12,y,258,y+5,(44,60,82))
        for i,x in enumerate((22,196)):
            n=int(off//per)+j;on=(n*7+i*3)%5 in(0,3);g.rect(x,y+22,x+52,y+80,(60,78,104));c=(252,220,140) if on else (30,48,72);g.rect(x+4,y+26,x+48,y+76,c);g.rect(x+25,y+26,x+27,y+76,(60,78,104));g.rect(x+4,y+50,x+48,y+52,(60,78,104));g.rect(x-3,y+80,x+55,y+84,(84,104,132))
            if on and (n+i)%2==0:g.ell(x+15,y+72,6,8,(120,90,70));g.poly([(x+10,y+66),(x+11,y+58),(x+15,y+64)],(120,90,70));g.poly([(x+20,y+66),(x+19,y+58),(x+15,y+64)],(120,90,70))
def wind(g,t,n=14,sp=330,sd=4):
    q=random.Random(sd)
    for i in range(n):x,l,v=q.uniform(16,254),q.uniform(12,34),q.uniform(.8,1.25);y=374-((t*sp*v+q.uniform(0,400))%330);g.line([(x,y),(x,y+l)],(150,176,196))
def spin(g,x,y,rx,ry,c,ph,d=1):
    """дуга-стрелка вокруг половины тела"""
    P=[(x+rx*cos(a),y+ry*sin(a)) for a in np.linspace(ph,ph+d*4.2,26)];g.line(P,c,2);g.arrow(P[-3][0],P[-3][1],P[-1][0]+(P[-1][0]-P[-3][0]),P[-1][1]+(P[-1][1]-P[-3][1]),c,2,7)
def scene(g,t,s,u):
    if s==0:
        wall(g,t*210);wind(g,t);cat(g,128+3*sin(t*3),232+4*sin(t*2.3),pi,pi,lf=.75,lr=.8,k=2.,t=t,wig=1.,scared=1.);g.rect(76,344,194,358,(15,31,46));g.text(135,351,"ОПОРЫ НЕТ",A,10)
    if s==1:
        k=ss(u,1.2,3.2)-ss(u,5.4,6.2);k=ss(u,1.0,2.6);a=pi*(1-k);wind(g,t,8,260);cat(g,92,164,pi if u<6.6 else pi,pi,a,lf=.5,lr=.6,k=1.55,t=t,wig=.5,scared=1-k,look=0)
        cx,cy,R=164,292,64;ex,ey=92+25*1.55,164-(-7.5*-1 if False else 7.5*cos(a))*1.55-12*cos(a)*1.55;g.line([(ex,ey),(cx-R*.72,cy-R*.7)],GREY);g.line([(ex+8,ey),(cx+R*.3,cy-R*.95)],GREY);g.circ(ex+2,ey,4,None,YEL,1)
        g.circ(cx,cy,R,(34,26,40),A,2);v=a+.9*sin(u*3.2)*math.exp(-max(0,u-2.6)*.8)*(u>2.6)
        for dx,dy,rx,ry,c,o in((-16,-12,25,30,"#e88aa0",0),(18,-14,28,18,"#d77aa8",1),(2,14,32,14,"#f0a0a0",2)):
            g.ell(cx+dx,cy+dy,rx+4,ry+4,None,lit(c,-.35),9);g.ell(cx+dx,cy+dy,rx+2,ry+2,None,c,5)
            for i in range(9):q=i/9*6.283+(v-pi)*-1.6+o+t*.25;g.rect(cx+dx+rx*cos(q)-1,cy+dy+ry*sin(q)-1,cx+dx+rx*cos(q),cy+dy+ry*sin(q),CY)
        g.circ(cx,cy+2,12,"#c86888","#f0b0c0",1);b=v;g.ball(cx-7*sin(b)*1.,cy+2+7*1.*abs(cos(b))**.5,4,WHITE)
        g.arrow(244,300,244,334,YEL,3,10);g.text(244,290,"НИЗ",YEL,10);g.text(52,262,"ВНУТРЕННЕЕ",A,10);g.text(52,275,"УХО",A,10);g.text(48,322,"ЖИДКОСТЬ",CY,10);g.text(48,335,"И КАМЕШЕК",WHITE,10)
    if s==2:
        T=u%5.;wind(g,t,8,150);k1=ss(T,.7,2.0);k2=ss(T,2.5,3.7);rf=pi*(1-k1)-.0;rr=pi*(1-k2)+.45*sin(pi*cl(k1))*(1-k2);lf=lerp(.05,1.,ss(T,2.0,2.4)) if T>.0 else .05;lr=lerp(1.,.05,ss(T,2.0,2.4)) if T<3.8 else lerp(.05,.8,ss(T,3.8,4.2))
        cat(g,128,236,rf,rr,pi*(1-ss(T,.45,1.5)),lf=lf,lr=lr,k=2.15,t=t*.6,wig=.12,scared=1-ss(T,1.2,2.))
        if T<2.25:g.text(200,150,"ПЕРЕД КРУТИТСЯ",A,10);g.text(200,163,"ЛАПЫ ПОДЖАТЫ",WHITE,10);g.text(72,318,"ЗАД ТОРМОЗИТ",GREY,10);g.text(72,331,"ЛАПЫ ВЫТЯНУТЫ",WHITE,10)
        elif T<4.:g.text(72,150,"ТЕПЕРЬ ЗАД",A,10);g.text(72,163,"ЛАПЫ ПОДЖАТЫ",WHITE,10);g.text(200,318,"ПЕРЕД ДЕРЖИТ",GREY,10);g.text(200,331,"ЛАПЫ ВЫТЯНУТЫ",WHITE,10)
        else:g.text(135,140,"ГОТОВО!",A,17)
        if .6<T<2.1:spin(g,166,236,16,44,A,-2.4+T*3.2)
        if 2.45<T<3.8:spin(g,92,236,16,44,A,-2.4+T*3.2)
    if s==3:
        GY=334;g.rect(12,GY,258,376,(38,54,74));g.rect(12,GY,258,GY+3,(96,118,144));[g.line([(x,GY+4),(x-14,376)],(28,42,60)) for x in range(20,290,34)]
        T=u if u<3.6 else (u-3.6)*.5 if u<6.4 else 9;f=.5;H=34*2.05
        if T<f:q=(T/f)**2;y=lerp(70,GY-H,q);cat(g,126,y,0,0,lf=1.,lr=1.,k=2.05,t=t,wig=.1,scared=.6);wind(g,t,8)
        elif T<9:
            v=T-f;h=math.exp(-4.2*v)*cos(v*9);hit=cl(h);y=GY-H+hit*30;cat(g,126,y,0,0,lf=1.,lr=1.,k=2.05,t=t,arch=-hit*.9+.15,hit=hit*2.2,blink=hit>.5 or t%2.7<.1,tail=-1.*(1-hit))
            for i in range(10):
                r_=(1-math.exp(-3*v));sx=-1 if i%2 else 1;x=126+sx*(46+ (30+6*i)*r_);yy=GY-3-14*sin(pi*cl(v*.9))*((i*7%5)/5+.3);c=mx((190,206,220),(38,54,74),cl(v/1.1))
                if v<1.1:g.circ(x,yy,4*(1-v/1.4)+1,c)
            if hit>.25:[g.arrow(x,GY+30-10*hit,x,GY+8,RD,3,8) for x in(88,160)]
        else:
            cat(g,126,GY-H,0,0,lf=1.,lr=1.,k=2.05,t=t,blink=t%1.9<.12,tail=-1.);p=(u*.8)%1;g.spr(198,170-24*p,[" ## ## ","#######","#######"," ##### ","  ###  ","   #   "],{"#":mx("#ff7d8e",(10,22,34),p**2)},2)
        if .7<u<3.6 or 4.7<u:g.text(135,118,"СПИНА И ЛАПЫ ПРУЖИНЯТ" if u<6.4 else "НЕ ПРОВЕРЯЙ НА СВОЁМ КОТЕ",A if u<6.4 else WHITE,10)
V=dict(num=9,title=("ПОЧЕМУ КОТ ПАДАЕТ","НА ЛАПЫ?"),acc=A,scene=scene,steps=(("ПАДЕНИЕ",("Кот летит спиной вниз.","Оттолкнуться не от чего.")),("ГДЕ НИЗ?",("Внутреннее ухо сразу","подсказывает, где земля.")),("РАЗВОРОТ",("Сначала крутится перед,","потом зад.")),("ПОСАДКА",("Лапы гасят удар,","спина гнётся."))))
