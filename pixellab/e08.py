"""08 — как микроволновка греет еду (диэлектрический нагрев воды, 2,45 ГГц)"""
from px8 import *
A="#ff9a86";RD="#ff6b5e";CY="#7fd4ff";HO="#ffd27a";MB=(52,66,86);ML=(86,102,126);MD=(30,40,56)
def bowl(g,x,y,k=1.,steam=1.,t=0.):
    g.ell(x,y+2,26*k,6*k,(180,88,60));g.poly([(x-26*k,y+2),(x+26*k,y+2),(x+16*k,y+22*k),(x-16*k,y+22*k)],(224,232,240));g.poly([(x+6*k,y+3),(x+26*k,y+2),(x+16*k,y+22*k),(x+4*k,y+22*k)],(186,198,212));g.ell(x,y+2,26*k,6*k,None,(240,246,250));g.ell(x,y+2,22*k,4.4*k,(226,120,70));[g.rect(x+a*k,y+b,x+a*k+2,y+b+1,c) for a,b,c in((-10,1,(255,214,120)),(4,3,(120,190,100)),(11,1,(255,214,120)),(-2,0,(120,190,100)))]
    if steam>0:
        for i in range(3):
            P=[(x+(i-1)*12*k+4*sin(q*.32+t*3+i),y-6-q*steam) for q in range(0,26,2)];[g.px(a,b,mx((230,238,244),(40,48,58),j/len(P))) for j,(a,b) in enumerate(P) if (j+i+int(t*6))%5]
def oven(g,t,left,on=True):
    g.rect(24,150,246,312,MD);g.rect(24,148,246,308,MB,ML);[g.rect(x,309,x+18,315,MD) for x in(38,214)]
    L=(74,52,34) if on else (28,34,46);g.rect(36,162,188,294,(18,24,34),(110,128,152));g.rect(41,167,183,289,L)
    if on:g.glow(112,214,51,"#ffb45a",.42);g.rect(92,163,132,166,(255,226,160))
    a=t*1.5;g.ell(112,276,54,9,(150,170,190),(206,220,232));g.ell(112,276,46,7,(120,140,162));[g.ell(112+50*cos(a+i*pi/2),276+7*sin(a+i*pi/2),2,1,(236,244,250)) for i in range(4)];g.rect(106,284,118,289,(90,106,126))
    bowl(g,112+3*cos(a),250+1.5*sin(a),1.,1. if left<=8 else .5,t);[g.px(41+3*i,167+3*j,mx(L,(10,14,22),.35)) for i in range(48) for j in range(41) if (i+j)%2==0 and (j<4 or j>37 or i<3 or i>44)]
    g.rect(196,162,238,180,(10,18,20),(70,90,96));g.text(217,171,"0:%02d"%max(0,int(math.ceil(left))),"#7dffb0",12);[g.rect(199+13*i,188+13*j,208+13*i,197+13*j,ML if (i+j*3)!=4 else A) for i in range(3) for j in range(5)];g.rect(199,258,234,274,(96,58,54),A);g.text(217,266,"СТОП",WHITE,9);g.rect(199,280,234,294,ML)
def h2o(g,x,y,a,k=1.,c="#ff6b5e"):
    for q in(-52,52):b=a+math.radians(q);g.ball(x+cos(b)*7.4*k,y+sin(b)*7.4*k,3.6*k,WHITE)
    g.ball(x-cos(a)*1.*k,y-sin(a)*1.*k,6*k,c)
R_=random.Random(8);MO=[(R_.uniform(0,6.28),R_.uniform(.75,1.25),R_.uniform(0,6.28)) for _ in range(40)]
def wave(g,P,t,c,amp=5,lam=16.):
    """волна вдоль ломаной"""
    d=0
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        L=math.hypot(x1-x0,y1-y0);ux,uy=(x1-x0)/L,(y1-y0)/L;Q=[]
        for q in range(0,int(L)+1,1):v=amp*sin((d+q)/lam*6.283-t*13);Q.append((x0+ux*q-uy*v,y0+uy*q+ux*v))
        g.line(Q,c,2);d+=L
def scene(g,t,s,u):
    if s==0:oven(g,t,30-u);g.lab("ОГНЯ НЕТ",70,120,112,287,HO)
    if s==1:
        g.rect(20,140,206,322,ML);g.rect(26,146,200,316,(22,30,42));[g.px(28+4*i,148+4*j,(34,46,62)) for i in range(43) for j in range(42)]
        g.ell(112,306,48,6,(120,140,162));bowl(g,112,280,1.,.8,t)
        P=[(200,190),(26,226),(104,316-40),(170,146),(200,250),(60,146),(26,190),(118,276)];n=ss(u,.3,4.2)*(len(P)-1);k=int(n);Q=P[:k+1]+([(lerp(P[k][0],P[k+1][0],n-k),lerp(P[k][1],P[k+1][1],n-k))] if k<len(P)-1 and n-k>.02 else [])
        if len(Q)>1:wave(g,Q,t,mx(A,DARK,.12),4,15.)
        [g.glow(x,y,12,A,.6) for x,y in P[1:min(k+1,len(P)-1)]]
        g.rect(200,176,214,206,(96,112,136));g.rect(214,164,248,220,(70,84,106),(130,148,172));[g.rect(216+6*i,158,219+6*i,226,(120,136,158)) for i in range(6)];g.circ(231,192,12,(150,72,52),(255,190,140));g.circ(231,192,5,mx((255,190,120),(255,250,220),.5+.5*sin(t*20)));[g.line([(231+7*cos(q*pi/4+t*4),192+7*sin(q*pi/4+t*4)),(231+11*cos(q*pi/4+t*4),192+11*sin(q*pi/4+t*4))],HO) for q in range(8)]
        g.line([(231,226),(231,336),(150,336)],(110,126,146),2);q=(t*60)%190;x,y=(150+q,336) if q<81 else (231,336-(q-81));g.rect(x-1,y-1,x+1,y+1,YEL);g.text(146,336,"ТОК",YEL,10,"rm");g.lab("МАГНЕТРОН",190,112,231,160,A);g.text(60,128,"2,45 ГГЦ",WHITE,10)
    if s==2:
        f=2.4;ph=(u*f/2)%1;sg=1 if ph<.5 else -1;q=(ph%.5)/.5;tu=ss(q,0,.42);ang=(0 if sg>0 else pi)-(pi*(1-tu));
        for x,v in((22,sg),(240,-sg)):c=RD if v>0 else CY;g.rect(x,140,x+8,330,mx(DARK,c,.45),c);[g.text(x+4,y,"+" if v>0 else "−",WHITE,12) for y in range(156,330,29)]
        for y in(150,205,262,318):
            for i in range(5):x=44+38*i+((u*26)%38 if sg>0 else 38-(u*26)%38)-0;g.arrow(x-(6 if sg>0 else -6),y,x+(6 if sg>0 else -6),y,(52,76,98),1,4) if 38<x<232 else None
        for j in range(3):
            for i in range(4):
                a,b,c=MO[j*4+i];x=62+49*i+3*sin(u*3+a);y=177+57*j+3*cos(u*2.6+c);h2o(g,x,y,ang+.16*sin(u*9+a),1.25)
        g.lab("H₂O",135,112,111,164,YEL);g.text(135,346,"ПОЛЕ МЕНЯЕТ ЗНАК",A,10)
    if s==3:
        if u<6.2:
            k=ss(u,.2,5.);c0,c1=mx("#2a5f8f","#c2452f",k),mx("#1d3f63","#7c2a22",k);cx,cy,R=104,236,88
            yy,xx=np.mgrid[0:2*R+1,0:2*R+1];m=((xx-R)**2+(yy-R)**2<=R*R);q=np.floor((yy/(2.*R))*5+BAY[yy%4,xx%4])/5;Z=(np.array(c0)[None,None]*(1-q[...,None])+np.array(c1)[None,None]*q[...,None]).astype(np.uint8);g.im.paste(Image.fromarray(Z),(cx-R,cy-R),Image.fromarray((m*255).astype(np.uint8)));g.d=ImageDraw.Draw(g.im);g.circ(cx,cy,R,None,lit(c0,.45),2);am=lerp(1.2,8,k);w=lerp(3,15,k)
            for i in range(15):
                a,b,c=MO[i];r_=math.sqrt((i+.5)/15)*70;an=i*2.399;x=cx+r_*cos(an)+am*sin(t*w*b+a)+am*.4*sin(t*w*1.7+c);y=cy+r_*sin(an)+am*cos(t*w*b*1.13+c);h2o(g,x,y,a+t*w*.7*b*(1 if i%2 else -1)*.8,1.05,mx("#ff6b5e","#ffd27a",.25*k))
                if k>.45 and (int(t*12)+i)%6==0:[g.line([(x+cos(z)*9,y+sin(z)*9),(x+cos(z)*13,y+sin(z)*13)],HO) for z in(a,a+2.1,a+4.2)]
            x=226;g.rect(x-8,140,x+8,300,(210,222,232));g.rect(x-5,143,x+5,298,(26,36,50));h=int(lerp(18,128,k));cc=mx(CY,RD,k);g.rect(x-3,298-h,x+3,300,cc);g.circ(x,308,13,cc,(210,222,232),2);[g.line([(x+10,298-i*22),(x+14,298-i*22)],GREY) for i in range(7)];g.text(x,128,"%d°"%round(lerp(20,85,k)),mx(CY,HO,k),12)
        else:
            v=u-6.2;oven(g,t,max(0,1.3-v),v<1.3)
            if v>1.3:
                q=v-1.3;b=4*math.exp(-3*q)*sin(q*26);g.text(135,126+b,"ДЗЫНЬ!",HO,17)
                for sx in(-1,1):[g.arc(135+sx*40,126,7+7*i,(-50 if sx>0 else 130),(50 if sx>0 else 230),mx(HO,DARK,.25*i+.25*(sin(t*9-i)>0)),2) for i in range(3)]
V=dict(num=8,title=("КАК МИКРОВОЛНОВКА","ГРЕЕТ ЕДУ?"),acc=A,scene=scene,steps=(("СУП",("Огня внутри нет.","А суп через минуту горячий.")),("МАГНЕТРОН",("Магнетрон превращает ток","в радиоволны.")),("ВОДА",("Волна дёргает воду в еде","миллиарды раз в секунду.")),("ТЕПЛО",("Молекулы толкаются.","Эта толкотня и есть тепло."))))
