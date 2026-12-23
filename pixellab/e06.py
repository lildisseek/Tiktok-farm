"""06 — как наушники глушат шум (активное шумоподавление: противофаза)"""
from px8 import *
A="#b79cf2";NO="#ff7d6e";AN="#7fd4ff";SK="#e8b48c";HR="#4a3560"
def wv(x,t,k=1.):return k*(10*sin(x*.11-t*5)+6*sin(x*.23-t*8.3+1.1)+3*sin(x*.41-t*12.+.4))
def head(g,x,y,calm=1.,t=0.,mood=0):
    B=2*sin(t*2.6)*calm;y+=B
    g.ell(x,y+92,62,38,lit(A,-.55));g.ell(x,y+94,56,34,lit(A,-.35));g.rect(x-11,y+34,x+11,y+58,lit(SK,-.25));g.poly([(x-11,y+52),(x+11,y+52),(x,y+66)],lit(SK,-.15))
    [g.line([(x+sx*7,y+60),(x+sx*8,y+78)],WHITE,2) for sx in(-1,1)]
    g.ell(x,y-6,41,46,HR);g.ell(x,y+2,33,40,lit(SK,-.18));g.ell(x-1,y+1,32,39,SK);g.poly([(x-34,y-8),(x-30,y-34),(x,y-46),(x+31,y-34),(x+34,y-8),(x+24,y-16),(x+12,y-14),(x+4,y-22),(x-10,y-15),(x-22,y-17)],HR);g.line([(x-20,y-34),(x-4,y-40)],lit(HR,.3),2)
    bl=(t%3.1)<.12
    for sx in(-1,1):
        ex=x+sx*13
        if calm>.5 or bl:g.arc(ex,y+2,6,20,160,(70,40,60),2)
        else:g.ell(ex,y+2,6,7,WHITE);g.ell(ex+mood,y+2,3,4,(60,40,60));g.px(ex+mood-1,y,WHITE,1)
        g.line([(ex-6,y-9-(2 if calm<.5 else 0)-sx*0),(ex+5,y-9-(2 if calm<.5 else 0))],lit(HR,-.2),2)
        g.ell(x+sx*20,y+13,5,3,mx(SK,"#ff8a80",.45))
    g.line([(x,y+6),(x-3,y+13),(x+1,y+13)],lit(SK,-.35));g.arc(x,y+17,9,25,155,(120,50,60),2) if calm>.5 else g.ell(x,y+24,5,4,(120,50,60))
    g.arc(x,y-6,45,188,352,(92,104,122),7,47);g.arc(x,y-7,46,200,340,(170,186,200),2,48)
    for sx in(-1,1):
        cx=x+sx*42;g.rect(cx-9,y-16,cx+9,y+24,(52,62,80));g.rect(cx-7,y-20,cx+7,y+28,(52,62,80));g.rect(cx+sx*2-5,y-17,cx+sx*2+5,y+25,(86,98,118));g.rect(cx+sx*4-3,y-8,cx+sx*4+3,y+16,A);g.px(cx-sx*7-(1 if sx>0 else 0),y-12,(120,132,150),2)
def noise(g,x,y0,y1,t,c,k):
    """зубчатая волна шума — вертикальный фронт"""
    P=[(x+(4 if i%2 else -4)*k+2*sin(t*9+i),y) for i,y in enumerate(range(int(y0),int(y1),9))];g.line(P,c,2)
def train(g,t):
    y=318;g.rect(12,y-32,258,y+36,(14,24,36));x=(t*150)%420-300
    for i in range(3):
        a=x+i*128;g.rect(a,y-24,a+122,y+20,(40,66,92));g.rect(a,y+6,a+122,y+10,A);[g.rect(a+9+j*28,y-18,a+27+j*28,y-2,(252,226,150)) for j in range(4)];[g.circ(a+w,y+22,5,(24,32,44),(80,96,112)) for w in(20,102)]
    g.line([(12,y+28),(258,y+28)],(90,104,118),2)
def scene(g,t,s,u):
    if s==0:
        train(g,t);x,y=135,214
        for sx in(-1,1):
            for i in range(4):
                p=((t*.62+i/4)%1);X=x+sx*lerp(126,62,p);k=1-ss(p,.55,1);h=lerp(46,20,p)
                if k>.04:noise(g,X,y-h,y+h+6,t,mx("#2a2030",NO,k),k)
        head(g,x,y,1.,t);g.lab("ГРОХОТ МЕТРО",70,112,30,176,NO)
    if s==1:
        for i in range(6):
            p=(t*.33+i/6)%1;X=lerp(16,106,p);noise(g,X,150+18*p,322-18*p,t,mx(DARK,NO,.35+.65*p),1.)
        # чаша в разрезе
        g.rect(118,148,150,326,(46,58,76));g.rect(122,142,146,332,(46,58,76));g.rect(118,150,122,324,(120,136,156));g.rect(142,158,150,316,(32,42,58))
        g.rect(150,146,182,176,(70,84,106));g.rect(150,298,182,328,(70,84,106));[g.rect(154+7*i,150,157+7*i,172,(92,108,132)) for i in range(4)];[g.rect(154+7*i,302,157+7*i,324,(92,108,132)) for i in range(4)]
        g.poly([(152,216),(152,256),(172,280),(172,192)],lit(A,-.25),A);g.rect(146,222,154,250,(150,166,186))
        # ухо
        ex,ey=218,238;g.ell(ex+4,ey,27,46,lit(SK,-.3));g.ell(ex+6,ey,24,42,SK);g.arc(ex+8,ey-6,16,120,330,lit(SK,-.35),3,27);g.arc(ex+4,ey+10,9,300,140,lit(SK,-.35),2,12);g.ell(ex-2,ey+4,6,8,lit(SK,-.55));g.rect(236,186,262,292,SK)
        hit=(t*.33*6)%1;ml=1-ss(hit,0,.45)
        g.circ(116,184,8,(28,38,54),(150,166,186));[g.line([(110,180+4*i),(122,180+4*i)],(110,126,146)) for i in range(3)];g.glow(116,184,18,NO,.6*ml)
        g.rect(126,226,140,250,(20,30,44),A);[(g.px(124,229+5*i,(200,212,224)),g.px(141,229+5*i,(200,212,224))) for i in range(4)];g.rect(130,232,136,244,mx("#2b2440",A,ss(hit,.3,.6)*(1-ss(hit,.75,1))))
        g.line([(116,192),(116,204),(133,204),(133,226)],(110,126,146));q=cl(hit/.4);L=[(116,192),(116,204),(133,204),(133,226)];D=[12,17,22];a=q*51;k=0
        while k<2 and a>D[k]:a-=D[k];k+=1
        p0,p1=L[k],L[k+1];v=a/D[k];g.rect(lerp(p0[0],p1[0],v)-1,lerp(p0[1],p1[1],v)-1,lerp(p0[0],p1[0],v)+1,lerp(p0[1],p1[1],v)+1,YEL)
        g.lab("МИКРОФОН",74,112,115,176,NO);g.lab("ЧИП",166,348,134,250,A,up=False);g.lab("УХО",224,164,224,194,YEL)
    if s==2:
        k=ss(u,.2,1.4)
        for y,c,sg,nm in((172,NO,1,"ШУМ"),(300,AN,-1,"АНТИШУМ")):
            g.dash((20,y),(250,y),(60,80,96),2,4);n=int(228*(k if sg>0 else ss(u,1.6,3.)));P=[(21+x,y-sg*1.55*wv(x,t*.55)) for x in range(0,n)]
            if len(P)>1:g.line(P,lit(c,-.35),4);g.line(P,c,2)
            g.text(24,y-46,nm,c,10,"lm")
        if u>3.2:
            v=ss(u,3.2,3.9)
            for x in(62,135,208):
                a,b=172-1.55*wv(x-21,t*.55),300+1.55*wv(x-21,t*.55);g.dash((x,a),(x,lerp(a,b,v)),(150,166,180),3,3,t*8);g.rect(x-2,a-2,x+2,a+2,WHITE)
                if v>.95:g.rect(x-2,b-2,x+2,b+2,WHITE);up=a<172;g.text(x+10,a,"+" if up else "−",NO,12);g.text(x+10,b,"−" if up else "+",AN,12)
            g.text(135,236,"ЗЕРКАЛО",YEL,10)
        else:g.dash((20,236),(250,236),(90,110,126),5,5,-t*10)
    if s==3:
        if u<4.6:
            k=ss(u,.3,2.4);y0,y1=lerp(172,232,k),lerp(300,232,k);q=ss(u,2.2,3.4)
            g.dash((20,232),(250,232),(60,80,96),2,4)
            if q<1:
                for y,c,sg in((y0,NO,1),(y1,AN,-1)):g.line([(21+x,y-sg*1.55*wv(x,t*.55)*(1-.0*k)) for x in range(229)],mx(c,(8,20,32),q*.95),2)
            if q>0:g.line([(21+x,232-1.55*wv(x,t*.55)*.0-1.2*sin(x*.3-t*6)*(1-.4*q)) for x in range(229)],mx((8,20,32),WHITE,q),3);g.glow(135,232,int(20+60*q),A,.35*q)
            g.text(135,136,"ШУМ + АНТИШУМ",mx(DARK,YEL,ss(u,.2,.7)),12)
            if u>2.9:g.text(135,154,"= ТИШИНА",WHITE,12)
        else:
            v=u-4.6;x,y=135,222;train(g,t);head(g,x,y-6,1.,t)
            for sx in(-1,1):
                for i in range(3):
                    p=(t*.5+i/3)%1;X=x+sx*lerp(126,92,p);k=(1-ss(p,.35,1))*.55;h=lerp(40,24,p)
                    if k>.04:noise(g,X,y-h,y+h,t,mx("#101c2a",NO,k),k)
                g.arc(x+sx*52,y,30,(-70 if sx>0 else 110),(70 if sx>0 else 250),lit(A,.1),2,44)
            for i in range(3):
                p=(v*.35+i/3)%1;X=x+(-1)**i*(54+14*sin(p*6+i));Y=y-30-70*p;c=mx(A,(10,22,34),ss(p,.6,1));g.ell(X,Y,4,3,c);g.line([(X+4,Y),(X+4,Y-13),(X+9,Y-10)],c,2)
            g.text(135,352,"ЛУЧШЕ ВСЕГО ГАСНЕТ РОВНЫЙ ГУЛ",WHITE,10)
V=dict(num=6,title=("КАК НАУШНИКИ","ГЛУШАТ ШУМ?"),acc=A,scene=scene,steps=(("ШУМ",("Вокруг грохочет метро.","А в ушах тихо.")),("МИКРОФОН",("Микрофон снаружи слышит","шум раньше тебя.")),("АНТИШУМ",("Динамик играет ту же волну,","но перевёрнутую.")),("ТИШИНА",("Плюс и минус гасят","друг друга."))))
