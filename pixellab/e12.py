"""12 — как GPS находит тебя (время в пути сигнала → расстояние → пересечение сфер)"""
from globe import *
A="#8fe388";CY="#7fd4ff";YE="#ffd27a";RD="#ff7d6e";PK="#e88ac0"
def sat(g,x,y,k=1.,t=0.,c=A):
    for sx in(-1,1):
        x0=x+sx*9*k;x1=x+sx*31*k;g.line([(x,y),(x0,y)],(150,166,184),2);g.rect(x0,y-7*k,x1,y+7*k,(44,84,150),(150,190,230))
        for i in(1,2):a=lerp(x0,x1,i/3);g.line([(a,y-6*k),(a,y+6*k)],(104,150,206))
        g.line([(min(x0,x1)+1,y),(max(x0,x1)-1,y)],(104,150,206))
    g.rect(x-7*k,y-9*k,x+7*k,y+9*k,(196,170,96),(250,226,150));g.rect(x-4*k,y-6*k,x+4*k,y+1*k,(150,122,60));g.poly([(x-6*k,y+9*k),(x+6*k,y+9*k),(x+2*k,y+14*k),(x-2*k,y+14*k)],(206,216,228))
    if (t*1.6)%1<.5:g.rect(x-1,y-13*k,x+1,y-11*k,RD)
def phone(g,x,y,w,h):g.rect(x-w/2-4,y-h/2-7,x+w/2+4,y+h/2+7,(58,72,94));g.rect(x-w/2-1,y-h/2-3,x+w/2+1,y+h/2+3,(20,28,40))
def city(g,x0,y0,x1,y1,ox=0.,oy=0.,z=1.):
    """карта: кварталы, река, парк"""
    im=Image.new("RGB",(int(x1-x0),int(y1-y0)),(40,56,66));m=G(im);w,h=im.size;sx,sy=30*z,26*z;q0=int(ox//sx)-1
    for i in range(q0,q0+int(w/sx)+3):
        for j in range(int(oy//sy)-1,int(oy//sy)+int(h/sy)+3):
            c=(58,78,90) if (i*7+j*13)%5 else (60,106,84);m.rect(i*sx-ox+2,j*sy-oy+2,(i+1)*sx-ox-2,(j+1)*sy-oy-2,c)
            if (i*7+j*13)%5==0:[m.circ(i*sx-ox+a*z,j*sy-oy+b*z,3*z,(84,146,104)) for a,b in((9,9),(20,15),(12,18))]
    P=[(q-ox%1000*0,h*.72+18*sin((q+ox)*.022)-oy*.5) for q in range(-10,w+20,8)];m.line(P,(52,104,150),max(3,round(12*z)));m.line([(w*.32-ox*.6,-5),(w*.62-ox*.6,h+5)],(120,140,150),max(2,round(4*z)));g.im.paste(im,(int(x0),int(y0)));g.d=ImageDraw.Draw(g.im)
def pin(g,x,y,c=RD,k=1.,b=0.):
    y-=b;g.poly([(x-7*k,y-13*k),(x+7*k,y-13*k),(x,y)],c);g.circ(x,y-15*k,8*k,c);g.circ(x,y-15*k,3.2*k,WHITE)
SA=[(64,128,.067,20200,CY),(140,112,.072,21600,YE),(214,136,.081,24300,PK)]
def scene(g,t,s,u):
    if s==0:
        stars(g,t,30,5,100,170);x,y,w,h=135,272,88,146;phone(g,x,y,w,h);city(g,x-w/2,y-h/2,x+w/2,y+h/2,t*7,t*2,.9);b=3*abs(sin(t*3));p=(t*.7)%1;g.ell(x,y+8,4+20*p,2+9*p,None,mx(CY,(58,78,90),p),1);pin(g,x,y+8,RD,1.35,b);g.rect(x-34,y+50,x+34,y+66,(15,31,46),A);g.text(x,y+58,"ТЫ ЗДЕСЬ",A,10)
        for i,(a,c) in enumerate(((52,132),(135,120),(218,132))):sat(g,a+4*sin(t*.9+i),c+2*cos(t*1.1+i),.86,t+i*.3)
        g.lab("ОН ТЕБЯ НЕ ВИДИТ",74,166,60,142,YE,up=False)
    if s==1:
        stars(g,t);x,y=135,160
        for i in range(6):
            p=(u*.42+i/6)%1;r=12+190*p;c=mx(A,DARK,p**.7);g.arc(x,y+12,r,28,152,c,2)
        sat(g,x,y,1.7,t);earth(g,135,452,104,t*.12);T=u*1.;ms=int((T*1000)%1000);bx=g.rect(38,232,232,286,(12,26,38),A);g.text(135,244,"Я: СПУТНИК №7",WHITE,10);g.text(135,258,"ВЫСОТА: 20 200 КМ",CY,10);g.text(135,273,"ВРЕМЯ: 12:00:%02d.%03d"%(int(T),ms),YE,10);g.lab("АТОМНЫЕ ЧАСЫ",210,118,150,150,YE)
    if s==2:
        px_,py=135,318;stars(g,t,34,5);g.rect(px_-13,py-8,px_+13,py+34,(58,72,94));g.rect(px_-10,py-4,px_+10,py+30,(30,60,72));pin(g,px_,py+20,RD,.8)
        for i,(x,y,tm,km,c) in enumerate(SA):
            t0=.4+i*2.6;q=u-t0;sat(g,x,y,.72,t+i*.3)
            if q>0:
                d=(1.1,1.2,1.35)[i];k=cl(q/d);L=(px_-x,py-10-y-14);g.dash((x,y+12),(x+L[0]*k,y+12+L[1]*k),mx(c,DARK,.35 if k>=1 else .1),4,3,0,1)
                if k<1:X,Y=x+L[0]*k,y+12+L[1]*k;g.glow(X,Y,12,c,.8);g.rect(X-2,Y-2,X+2,Y+2,WHITE)
                elif (u*.9+i*.33)%1<.8:v=(u*.9+i*.33)%1/.8;g.rect(x+L[0]*v-1,y+12+L[1]*v-1,x+L[0]*v+1,y+12+L[1]*v+1,c)
                xx,yy=((52,214),(135,196),(220,214))[i];w=30;g.rect(xx-w,yy-9,xx+w,yy+21,(12,26,38),c);g.text(xx,yy,("%.3f С"%(tm*k)).replace(".",","),WHITE,10);k>=1 and g.text(xx,yy+13,"%d %03d КМ"%(km//1000,km%1000),c,9)
        pass
        g.text(64,346,"ВРЕМЯ В ПУТИ",GREY,10);g.text(208,346,"= РАССТОЯНИЕ",A,10) if u>1.6 else None
    if s==3:
        X0,Y0,X1,Y1=18,102,252,370;G0=g;g=G(G0.im.copy());city(g,X0,Y0,X1,Y1,40,30,1.25);P=(142,248);C=[((70,176),CY),((226,196),YE),((100,338),PK),((232,324),A)];n=0
        for i,(c,col) in enumerate(C):
            z=ss(u,.3+i*1.35,1.3+i*1.35);R=math.hypot(P[0]-c[0],P[1]-c[1])
            if z>0:
                g.circ(c[0],c[1],R*z,None,lit(col,-.45),4);g.circ(c[0],c[1],R*z-1,None,col,2);g.rect(c[0]-8,c[1]-4,c[0]+8,c[1]+4,(44,84,150));g.rect(c[0]-3,c[1]-5,c[0]+3,c[1]+5,(196,170,96));n+=z>=1
        if n>=1 and u<5.9:
            def cross(a,b):
                (x0,y0),(x1,y1)=C[a][0],C[b][0];r0,r1=[math.hypot(P[0]-q[0],P[1]-q[1]) for q in((x0,y0),(x1,y1))];d=math.hypot(x1-x0,y1-y0);aa=(r0*r0-r1*r1+d*d)/(2*d);h=math.sqrt(max(0,r0*r0-aa*aa));mxx,my=x0+aa*(x1-x0)/d,y0+aa*(y1-y0)/d;return [(mxx+h*(y1-y0)/d,my-h*(x1-x0)/d),(mxx-h*(y1-y0)/d,my+h*(x1-x0)/d)]
            if n==1:
                for i in range(12):a=i/12*6.283+t*.8;R=math.hypot(P[0]-70,P[1]-176);X,Y=70+R*cos(a),176+R*sin(a);X0<X<X1 and Y0<Y<Y1 and g.rect(X-2,Y-2,X+2,Y+2,WHITE)
            if n==2:[(g.circ(a,b,6+2*sin(t*8),None,WHITE,2),g.rect(a-2,b-2,a+2,b+2,WHITE)) for a,b in cross(0,1)]
            if n>=3:g.circ(P[0],P[1],7+3*sin(t*9),None,WHITE,2)
        msg=["ОДИН СПУТНИК: ТЫ ГДЕ-ТО НА КРУГЕ","ДВА: УЖЕ ДВЕ ТОЧКИ","ТРИ: ОДНА ТОЧКА","ЧЕТВЁРТЫЙ СВЕРЯЕТ ЧАСЫ"][max(0,min(3,n-1))]
        if n:
            w=font(10).getlength(msg)/2+7;g.rect(135-w,352,135+w,367,(12,26,38),WHITE);g.text(135,359,msg,WHITE,10)
        if u>5.7:
            v=u-5.7;b=26*max(0,1-v/.28) if v<.28 else 5*abs(sin((v-.28)*9))*math.exp(-3*(v-.28));p=(v*.8)%1;g.ell(P[0],P[1],6+30*p,3+13*p,None,mx(RD,(58,78,90),p),2);pin(g,P[0],P[1],RD,1.8,b)
        g.rect(X0,Y0,X1-1,Y1-1,None,(80,103,119));G0.im.paste(g.im.crop((X0,Y0,X1,Y1)),(X0,Y0));G0.d=ImageDraw.Draw(G0.im)
V=dict(num=12,title=("КАК GPS","НАХОДИТ ТЕБЯ?"),acc=A,scene=scene,steps=(("ТЕЛЕФОН",("Спутник тебя не видит.","Телефон всё считает сам.")),("СИГНАЛ",("Спутник без конца шлёт,","где он и который час.")),("РАССТОЯНИЕ",("Чем дольше шёл сигнал,","тем дальше спутник.")),("ТОЧКА",("Круги от спутников","сходятся в одной точке."))))
