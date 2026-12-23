"""14 — как холодильник делает холод (хладагент: испарение внутри, сжатие, отдача тепла сзади)"""
from px8 import *
A="#8fdcff";RD="#ff7a66";BL="#6fb8ff";YE="#ffd27a";BD=(196,210,222);BS=(150,168,186);IN=(226,240,248)
def flake(g,x,y,r_,c):[g.line([(x-r_*cos(a),y-r_*sin(a)),(x+r_*cos(a),y+r_*sin(a))],c) for a in(0,pi/3,2*pi/3)]
def food(g,x0,y0,w,t,rows=3):
    g.rect(x0+6,y0-22,x0+16,y0,(236,240,244),(180,196,210));g.rect(x0+6,y0-14,x0+16,y0-6,(90,150,220));g.rect(x0+8,y0-26,x0+14,y0-22,(220,80,70));g.rect(x0+22,y0-14,x0+40,y0,(250,214,110),(200,160,60));[g.circ(x0+q,y0-r_,1,(210,170,70)) for q,r_ in((27,9),(34,5),(30,4))]
    y1=y0+38;[g.circ(x0+10+11*i,y1-6,5,(226,72,64) if i%2 else (130,190,80)) for i in range(4)];y2=y1+38
    if rows<3:return
    g.rect(x0+5,y2-16,x0+26,y2,(120,176,110),(80,130,76));g.rect(x0+30,y2-20,x0+40,y2,(200,110,70),(150,80,50));g.rect(x0+31,y2-25,x0+39,y2-20,(240,220,190))
def fridge(g,x,y,w,h,t,open_=0.,side=False):
    """вид спереди; open_ — дверь"""
    g.rect(x,y,x+w,y+h,BS);g.rect(x,y,x+w-4,y+h,BD);[g.rect(a,y+h,a+9,y+h+5,(70,84,100)) for a in(x+6,x+w-18)]
    if open_>0:
        g.rect(x+6,y+6,x+w-8,y+h-8,IN);g.grad(x+6,y+6,x+w-8,y+h-8,"#f4fbff","#b8dcee");[g.rect(x+6,y+q,x+w-8,y+q+2,(150,190,210)) for q in(h*.27,h*.52,h*.77)];food(g,x+10,y+h*.27,w,t);g.rect(x+w*.5-9,y+8,x+w*.5+9,y+11,(255,250,210));dw=w*.62*open_
        g.poly([(x+w,y),(x+w+dw,y+10),(x+w+dw,y+h+12),(x+w,y+h)],(214,226,236),(150,168,186));g.poly([(x+w+5,y+10),(x+w+dw-5,y+19),(x+w+dw-5,y+h+2),(x+w+5,y+h-8)],(236,244,250));[g.poly([(x+w+5,y+q),(x+w+dw-5,y+q+8),(x+w+dw-5,y+q+14),(x+w+5,y+q+6)],(170,206,224)) for q in(h*.3,h*.55,h*.8)]
    else:g.line([(x,y+h*.34),(x+w,y+h*.34)],(120,138,156),2);[g.rect(x+8,y+a,x+11,y+b,(110,126,146)) for a,b in((h*.12,h*.28),(h*.4,h*.62))]
# контур хладагента: внутри — змейка испарителя, снаружи — конденсатор, снизу компрессор
EV=[(96,150),(150,150),(150,170),(96,170),(96,190),(150,190),(150,210),(96,210)];CO=[(208,300),(208,284),(234,284),(234,264),(208,264),(208,244),(234,244),(234,224),(208,224),(208,204),(234,204),(234,184),(208,184),(208,164)]
LOOP=EV+[(96,232),(76,232),(76,326),(120,326),(150,326),(208,326),(208,300)]+CO[1:]+[(208,140),(180,140),(180,132),(96,132),(96,150)]
def seg(P):
    L=[0.]
    for a,b in zip(P,P[1:]):L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    return L
LL=seg(LOOP)
def at(P,L,d):
    d%=L[-1];i=max(j for j in range(len(L)) if L[j]<=d);i=min(i,len(P)-2);k=(d-L[i])/max(1e-6,L[i+1]-L[i]);return lerp(P[i][0],P[i+1][0],k),lerp(P[i][1],P[i+1][1],k)
D_EV=LL[len(EV)-1];D_K=LL[len(EV)+3];D_CO=LL[len(EV)+6+len(CO)-1]
def tempc(d):
    d%=LL[-1]
    if d<D_EV:return mx(BL,"#a9c8ff",d/D_EV)
    if d<D_K:return "#a9c8ff"
    if d<D_CO:return mx("#ff5a48","#ffc07a",(d-D_K)/(D_CO-D_K))
    return mx("#ffc07a",BL,(d-D_CO)/(LL[-1]-D_CO))
def pipes(g,t,hi=None):
    for a,b in zip(LOOP,LOOP[1:]):g.line([a,b],(40,54,72),9);g.circ(b[0],b[1],4,(40,54,72))
    n=60
    for i in range(n):
        d=(i/n*LL[-1]+t*34)%LL[-1];x,y=at(LOOP,LL,d);c=tempc(d);gas=D_EV*.75<d<D_CO*.94;(g.rect(x-1,y-1,x+1,y+1,c) if gas else g.circ(x,y,3,c))
def comp(g,x,y,t,k=1.):
    p=.5+.5*sin(t*11);g.rect(x-24*k,y-15*k,x+24*k,y+15*k,(62,76,98),(130,148,172));g.rect(x-18*k,y-9*k,x+18*k,y+9*k,(22,30,42));q=lerp(-12,6,p)*k;g.rect(x+q,y-8*k,x+q+5*k,y+8*k,(190,204,220));g.line([(x-24*k,y),(x+q,y)],(150,166,186),2);return p
def scene(g,t,s,u):
    if s==0:
        g.rect(12,336,258,376,(34,48,64));g.rect(12,336,258,338,(84,104,128));fridge(g,74,136,82,196,t,1.);q=random.Random(4)
        for i in range(9):
            p=(t*.28+q.uniform(0,1))%1;x=lerp(104,q.uniform(82,140),p);flake(g,x,lerp(150,316,p),3,mx("#7fb8dc","#e8f6fc",p))
        for i in range(8):
            p=(t*.4+i/8)%1;x=lerp(68,22,p);y=170+18*i+6*sin(t*3+i);c=mx(RD,DARK,p**1.6);g.circ(x,y,3,c);g.arrow(x+4,y,x-7,y,c,1,4)
        g.lab("ТЕПЛО",42,112,48,172,RD);g.lab("ХОЛОД",146,112,122,158,A)
    if s==1:
        x0,y0,x1,y1=22,128,248,300;g.rect(x0,y0,x1,y1,(20,34,50),A);g.grad(x0+1,y0+1,x1-1,y1-1,"#16304a","#0f1f30");P=[(30,168),(214,168),(214,214),(56,214),(56,260),(230,260)];L=seg(P)
        for a,b in zip(P,P[1:]):g.line([a,b],(150,172,194),26);g.circ(b[0],b[1],12,(150,172,194));
        for a,b in zip(P,P[1:]):g.line([a,b],(18,40,66),20);g.circ(b[0],b[1],9,(18,40,66))
        q=random.Random(3)
        for i in range(74):
            d=(q.uniform(0,L[-1])+t*30)%L[-1];x,y=at(P,L,d);k=d/L[-1];gas=k>.25+.5*q.random();o=q.uniform(-7,7);b=q.uniform(-7,7)
            if gas:r_=2+2*q.random();g.circ(x+o,y+b+sin(t*9+i),r_,None,"#d8ecff")
            else:g.circ(x+o,y+b,4,BL);g.px(x+o-1,y+b-2,WHITE)
        for i in range(12):
            p=(t*.55+q.uniform(0,1))%1;xx=q.uniform(34,236);up=i%2;y=lerp(y0-14 if up else y1+16,q.choice((158,204)) if up else 270,p);c=mx(RD,(40,30,50),p);g.arrow(xx,y-5*(1 if up else -1),xx,y+5*(1 if up else -1),c,2,5)
        g.text(135,114,"ТЕПЛО ОТ ЕДЫ",RD,10);g.lab("ЖИДКОСТЬ",64,330,52,170,BL,up=False);g.lab("ПАР",214,330,206,262,WHITE,up=False);g.text(135,356,"ИЗОБУТАН КИПИТ ПРИ −12°",YE,10)
    if s==2:
        cy=232;p=.5+.5*sin(u*3.1-1.57);X=lerp(70,150,p);g.rect(40,cy-46,226,cy+46,(62,76,98),(130,148,172));g.rect(50,cy-36,216,cy+36,mx("#16324e","#5a221e",p));g.rect(X-10,cy-36,X,cy+36,(196,210,224));g.rect(X-10,cy-36,X-7,cy+36,WHITE);g.rect(20,cy-5,X-10,cy+5,(150,166,186));q=random.Random(2);w=214-X-4;sp=lerp(5,16,p)
        for i in range(30):
            a,b,c,d=q.random(),q.random(),q.uniform(0,6),q.uniform(.7,1.3);x=X+7+(w-8)*abs(((a+t*sp*.02*d+c)%2)-1);y=cy-29+58*abs(((b+t*sp*.027*d+c)%2)-1);g.ball(x,y,3.4,mx(BL,RD,p));p>.6 and i%4==0 and g.glow(x,y,8,RD,.4*p)
        [g.line([(218,cy+o),(248,cy+o)],mx((90,106,128),RD,p),3) for o in(-14,14)];g.arrow(226,cy,252,cy,mx((60,76,96),RD,p),3,9)
        g.lab("ПОРШЕНЬ",70,150,X-5,cy-36,WHITE);x=236;T=round(lerp(-10,60,p));g.text(158,142,"%s%d°"%("+" if T>0 else "−" if T<0 else "",abs(T)),mx(BL,RD,p),20);g.text(135,304,"СЖАЛИ ГАЗ → ОН НАГРЕЛСЯ",YE,10);g.text(135,322,"КАК НАСОС ДЛЯ ВЕЛОСИПЕДА",GREY,10)
    if s==3:
        g.rect(60,118,196,346,(30,44,60),(110,130,152));g.rect(84,136,184,300,(24,52,78),A);[g.px(88+6*i,140+6*j,(34,68,98)) for i in range(16) for j in range(27)];[g.rect(86,y_,182,y_+2,(110,160,190)) for y_ in(252,290)];food(g,108,252,60,t,2);q=random.Random(8)
        [flake(g,q.uniform(92,176),142+((t*14+q.uniform(0,150))%150),2,"#bfe6fb") for _ in range(8)]
        pipes(g,t);comp(g,134,326,t,.8);[g.rect(202,y,240,y+1,(120,138,160)) for y in range(172,300,8)]
        for i in range(10):p=(t*.5+i/10)%1;y=176+12.5*i;x=242+16*p;g.arrow(x-5,y+3*sin(t*4+i),x+3,y+3*sin(t*4+i),mx("#ff6b55",DARK,p**1.5),2,5)
        g.text(134,128,"ХОЛОДНО",A,10) if False else None;g.lab("РЕШЁТКА СЗАДИ",206,108,222,160,RD);g.lab("ВНУТРИ",44,150,92,176,A);g.text(34,300,"НАСОС",WHITE,10) if False else g.lab("НАСОС",38,360,116,332,WHITE,up=False);g.text(190,360,"И ТАК ПО КРУГУ",YE,10)
V=dict(num=14,title=("КАК ХОЛОДИЛЬНИК","ДЕЛАЕТ ХОЛОД?"),acc=A,scene=scene,steps=(("ОБМАН",("Он не делает холод.","Он выносит тепло.")),("ИСПАРИТЕЛЬ",("Внутри трубок жидкость","кипит и забирает тепло.")),("КОМПРЕССОР",("Насос сжимает пар,","и тот становится горячим.")),("РЕШЁТКА",("Сзади пар отдаёт тепло","кухне и остывает."))))
