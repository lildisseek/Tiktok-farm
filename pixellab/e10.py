"""10 — как экран чувствует палец (проекционно-ёмкостный сенсор)"""
from px8 import *
A="#62e0c8";SK=(236,184,144);YE="#ffd27a";RD="#ff7d6e";CY="#7fd4ff";GL=(70,120,150)
def finger(g,x,y,k=1.,glove=False,press=0.):
    """палец сверху-справа, кончик в (x,y)"""
    c=(120,96,150) if glove else SK;dx,dy=.62,.78;w=15*k;n=(-dy,dx);P=[(x+dx*q,y+dy*q) for q in(0,150*k)]
    for ww,cc in((w+2,lit(c,-.5)),(w,c)):
        g.line([(x+dx*ww*.95,y+dy*ww*.95),P[1]],cc,round(ww*2));g.circ(x+dx*w*.95,y+dy*w*.95,ww,cc)
    g.line([(x+dx*w*1.3+n[0]*w*.72,y+dy*w*1.3+n[1]*w*.72),(P[1][0]+n[0]*w*.72,P[1][1]+n[1]*w*.72)],lit(c,-.14),round(w*.5))
    if glove:[g.line([(x+dx*q+n[0]*w,y+dy*q+n[1]*w),(x+dx*(q+3)-n[0]*w,y+dy*(q+3)-n[1]*w)],lit(c,-.25),2) for q in(46*k,54*k,62*k)]
    else:
        a,b=x+dx*w*.9-n[0]*w*.1,y+dy*w*.9-n[1]*w*.1;g.ell(a+1,b-1,w*.52,w*.46,(255,226,206),lit(c,-.2));[g.line([(x+dx*q-n[0]*w*.35,y+dy*q-n[1]*w*.35),(x+dx*(q+2)+n[0]*w*.4,y+dy*(q+2)+n[1]*w*.4)],lit(c,-.22)) for q in(40*k,44*k)]
def phone(g,x,y,w,h,t,hit=None,q=9):
    g.rect(x-w/2-5,y-h/2-7,x+w/2+5,y+h/2+7,(58,72,94));g.rect(x-w/2-4,y-h/2-8,x+w/2+4,y+h/2+8,(58,72,94));g.rect(x-w/2-2,y-h/2-4,x+w/2+2,y+h/2+4,(20,28,40));g.grad(x-w/2,y-h/2,x+w/2,y+h/2,"#245a7a","#3a2f6e");g.rect(x-9,y-h/2+3,x+9,y-h/2+6,(14,20,30));g.text(x-w/2+5,y-h/2+7,"12:07",WHITE,8,"lm") if False else None
    C=("#ff7d6e","#ffd27a","#62e0c8","#7fd4ff","#b79cf2","#8fe388","#f4a77b","#e88ac0","#9fe3ff");i=0;s=int(w*.22)
    for r_ in range(4):
        for c_ in range(3):
            a,b=x-w/2+w*(.2+.3*c_),y-h/2+h*(.17+.185*r_);on=hit==i;k=s/2+(2 if on and q<.5 else 0);g.rect(a-k,b-k,a+k,b+k,C[i%9]);g.rect(a-k,b-k,a+k,b-k+1,lit(C[i%9],.4));g.rect(a-k*.4,b-k*.4,a+k*.4,b+k*.4,lit(C[i%9],.6 if i%2 else -.4));i+=1
    g.rect(x-w*.38,y+h*.34,x+w*.38,y+h*.44,mx("#3a2f6e",WHITE,.18));[g.rect(x+w*(-.25+.25*j)-5,y+h*.39-5,x+w*(-.25+.25*j)+5,y+h*.39+5,C[(j*2+3)%9]) for j in range(3)]
def iso(x,y,z):return 135+(x-y)*.86,234+(x+y)*.42-z
def slab(g,z,h,c,o,n=62):
    P=[iso(*p,z) for p in((-n,-n),(n,-n),(n,n),(-n,n))];Q=[iso(*p,z-h) for p in((n,-n),(n,n),(-n,n))];g.poly([P[1],P[2],Q[1],Q[0]],lit(c,-.35));g.poly([P[2],P[3],Q[2],Q[1]],lit(c,-.5));g.poly(P,c,o)
SEQ=[1,5,6,10,3,8]
def scene(g,t,s,u):
    if s==0:
        per=1.25;u+=.56;i=int(u/per);p=(u%per)/per;x,y,w,h=112,232,112,200;k=SEQ[i%6];tx,ty=x-w/2+w*(.2+.3*(k%3)),y-h/2+h*(.17+.185*(k//3));k0=SEQ[(i-1)%6];sx,sy=x-w/2+w*(.2+.3*(k0%3)),y-h/2+h*(.17+.185*(k0//3))
        m=ss(p,.0,.38);dn=ss(p,.36,.46)*(1-ss(p,.62,.8));fx,fy=lerp(sx,tx,m)+4,lerp(sy,ty,m)+3;hit=k if p>.44 else None;phone(g,x,y,w,h,t,hit,(p-.44)/.4)
        if p>.45:[g.circ(tx,ty,4+34*((p-.45)/.55)*j,None,mx(WHITE,"#2d4676",(p-.45)/.55),2 if j==1 else 1) for j in(1,.6)]
        up=(1-dn)*11;finger(g,fx+up,fy+up*1.2,.95);g.text(214,122,"ТАП!",mx(DARK,A,1-ss(p,.7,1)) if p>.45 else DARK,17) if p>.45 else None
    if s==1:
        k=ss(u,.1,1.5);Z=[-52*k,-16*k,18*k,62*k];slab(g,Z[0]-4,8,(38,48,82),(96,110,160));
        for j in range(5):
            for i in range(5):a,b=iso(-48+24*i,-48+24*j,Z[0]-4);g.poly([(a-8,b),(a,b-4),(a+8,b),(a,b+4)],(("#7a4a4a","#4a7a5a","#4a5a8a")[(i+j)%3]))
        for z,ax,c in((Z[1],0,YE),(Z[2],1,CY)):
            n=62;P=[iso(*p,z) for p in((-n,-n),(n,-n),(n,n),(-n,n))];g.poly(P,None,mx(c,DARK,.55))
            for i in range(7):
                v=-54+18*i;a,b=((v,-n),(v,n)) if ax==0 else ((-n,v),(n,v));g.line([iso(*a,z),iso(*b,z)],mx(c,DARK,.25),2);q=(u*.7+i*.143+ax*.37)%1;pt=(lerp(a[0],b[0],q),lerp(a[1],b[1],q));X,Y=iso(*pt,z);g.rect(X-1,Y-1,X+2,Y+1,WHITE)
        z=Z[3];n=62;P=[iso(*p,z) for p in((-n,-n),(n,-n),(n,n),(-n,n))];back=G(g.im.copy());g.poly(P,GL);g.fade(back,.42);g.poly(P,None,(190,226,240));Q=[iso(*p,z-5) for p in((n,-n),(n,n),(-n,n))];g.poly([P[1],P[2],Q[1],Q[0]],(120,170,190));g.poly([P[2],P[3],Q[2],Q[1]],(90,140,162));a,b=iso(-44,30,z);c,d=iso(6,-20,z);g.line([(a,b-2),(c,d-2)],WHITE,2)
        if u>1.2:
            g.lab("СТЕКЛО",214,112,*iso(30,-40,Z[3]),WHITE);g.lab("НЕВИДИМАЯ СЕТКА",66,354,*iso(-58,46,Z[1]),YE,up=False);g.lab("ПИКСЕЛИ",222,354,*iso(56,6,Z[0]-4),A,up=False)
    if s==2:
        dn=ss(u,1.2,2.6);yt=214;g.rect(12,yt,258,yt+26,(58,104,130));g.rect(12,yt,258,yt+2,(190,226,240));g.rect(12,yt+25,258,yt+26,(36,70,92));g.rect(12,yt+27,258,yt+72,(18,30,44));tx=135;ty=lerp(118,yt-1,dn)
        E=[(40,1),(88,0),(135,1),(182,0),(230,1)]
        for x,q in E:g.rect(x-15,yt+38,x+15,yt+46,YE if q else CY,lit(YE if q else CY,.4));g.text(x,yt+59,"+" if q else "−",YE if q else CY,12)
        for i,((x0,_),(x1,_2)) in enumerate(zip(E,E[1:])):
            for j,h in enumerate((22,44,66)):
                n=22;P=[]
                near=dn*max(0,1-abs((x0+x1)/2-tx)/70);cut=near>.45 and j>0
                for m in range(n+1):
                    v=m/n;X=lerp(x0+(9-4*j)*(1 if x1>x0 else -1),x1-(9-4*j),v);Y=yt+38-h*sin(pi*v)
                    if near>0 and j>0:
                        e=near*sin(pi*v);X=lerp(X,tx+(X-tx)*.35,e*.9);Y=lerp(Y,yt-4,e*.7)
                    P.append((X,Y))
                c=mx("#5f9fb6",A,.6);g.line(P,mx(DARK,c,.75) if not cut else mx(DARK,YE,.55))
                if not cut:v=(t*.6+i*.3+j*.2)%1;a,b=P[int(v*n)];g.rect(a-1,b-1,a,b,WHITE)
        # палец вниз
        w=30;g.rect(tx-w-1,100,tx+w+1,ty-w*.8,lit(SK,-.5));g.ell(tx,ty-w*.86,w+1,w*.86+1,lit(SK,-.5));g.rect(tx-w,100,tx+w,ty-w*.8,SK);g.ell(tx,ty-w*.86,w,w*.86,SK);g.rect(tx+w*.45,100,tx+w-1,ty-w*.9,lit(SK,-.12));[g.line([(tx-14,y),(tx+12,y+1)],lit(SK,-.22)) for y in(ty-66,ty-62) if y>104]
        if dn>.9:
            for i in range(10):q=(t*.8+i/10)%1;x=tx+(((i*37)%27)-13);y=lerp(yt+36,ty-60,q);g.ball(x,y,3,YE,False);g.text(x,y,"−",DARK,8)
        ch=lerp(100,78,ss(u,2.4,4.2));g.rect(34,322,236,340,(20,30,44),GREY);g.rect(36,324,36+198*ch/100,338,mx(A,YE,(100-ch)/22));g.text(135,331,"ЗАРЯД В СЕТКЕ",DARK if ch>60 else WHITE,10);g.text(135,352,"ЧАСТЬ УШЛА В ПАЛЕЦ" if dn>.95 else "ПАЛЬЦА НЕТ",YE if dn>.95 else GREY,10)
    if s==3:
        gl=u>5.6;nx,ny=9,11;x0,y0,c=36,118,18
        if not gl:q=u*1.25;fx=4+2.9*sin(q);fy=5+3.4*sin(2*q)*.9
        else:fx,fy=4.2,5.
        for j in range(ny):
            for i in range(nx):
                d=math.hypot(i-fx,j-fy);k=0 if gl else math.exp(-d*d/2.1);k=round(k*5)/5;g.rect(x0+i*c,y0+j*c*.98,x0+i*c+c-2,y0+j*c*.98+c-3,mx("#1f4a56",YE,k));k>.3 and g.text(x0+i*c+c/2-1,y0+j*c*.98+c/2-1,str(int(99-k*41)),DARK,8)
        X,Y=x0+fx*c+c/2-1,y0+fy*c*.98+c/2-1
        if not gl:
            g.line([(X,y0-6),(X,y0+ny*c*.98+2)],A);g.line([(x0-6,Y),(x0+nx*c+2,Y)],A);g.circ(X,Y,13,None,WHITE,1);g.poly([(X,y0-6),(X-4,y0-12),(X+4,y0-12)],A);g.poly([(x0-6,Y),(x0-12,Y-4),(x0-12,Y+4)],A);g.text(228,140,"X %d"%(fx*120),A,10);g.text(228,155,"Y %d"%(fy*195),A,10);g.text(228,176,"ЕСТЬ!",YE,10);finger(g,X+7,Y+9,.8);g.rect(42,339,198,353,(9,20,30));g.text(120,346,"МЕНЬШЕ ЗАРЯДА: ТУТ ПАЛЕЦ",YE,10)
        else:
            b=3*sin(t*7);finger(g,X+5+b*.4,Y+8+b,.95,True);g.rect(42,339,198,353,(9,20,30));g.text(120,346,"ПЕРЧАТКА ТОК НЕ ПРОВОДИТ",WHITE,10);g.text(228,140,"X ---",GREY,10);g.text(228,155,"Y ---",GREY,10);g.text(228,176,"ПУСТО",RD,10)
V=dict(num=10,title=("КАК ЭКРАН","ЧУВСТВУЕТ ПАЛЕЦ?"),acc=A,scene=scene,steps=(("КАСАНИЕ",("Экран не чует нажим.","Он чует твоё тело.")),("СЕТКА",("Под стеклом невидимая","сетка с зарядом.")),("ЗАРЯД",("Тело проводит ток. Палец","забирает часть заряда.")),("ТОЧКА",("Чип ищет, где заряда","стало меньше."))))
