"""«В этом городе» 25 «Лифт»: кабина без кнопок, площадки этажей, подвал, крыша, девятиэтажка с десятым окном, шахта, машинное отделение → Town-E25.blend"""
import sys;sys.path.insert(0,"/home/claude/town")
from sets import *
import cast2 as C2
SH_=begin(25,dict(lft=K_(C2.LIFT),krt=K_(X_.KROT)),("day","night"));q=random.Random(4);beats(dee="deepend",los="loser",nas="nasty",hus="huss",mj="mj",got="gotta",vou="voudy")
CB,LD,BS,RF,FC,SH,MR=300,380,460,560,680,800,900;NUM=["П","1","2","3","4","5","6","7","8","9","10","К"]
def digs(k,pre,x,y,z,s=1.):
    """табло: чёрная панель и по одной надписи на каждый этаж"""
    B=MB();B.box((x,y,z),(4.4*s,.35,2.2*s),'c9a24a',b=.10);B.box((x,y-.16,z),(4.0*s,.12,1.8*s),'14141c',b=.05);put(k,obj(B,"Табло "+pre))
    for n in NUM:pr(k,pre+n,[text(n,(0,0,0),1.65*s,'ff5a2a',"Реквизит",ex=.02,emit=5.)],(x,y-.26,z),shadow=False)
def cabin(k,X,Y0,w=9.6,d=7.4,h=12.4,front=True,pn='c98a4a',pd='a86c34',e=1.,y_=0):
    """кабина: деревянные панели, латунный поручень, плафон; открыта к −Y"""
    B=MB();yb=Y0+d;n=5;s_=w/n
    B.box((X,yb+.25,h/2),(w+1,.5,h),pd);[B.box((X-w/2+(i+.5)*s_,yb-.03,z),(s_-.22,.14,hh),pn,b=.06) for i in range(n) for z,hh in((2.0,3.2),(7.8,7.4))]
    for sx in(-1,1):
        B.box((X+sx*(w/2+.25),Y0+d/2,h/2),(.5,d,h),pd);[B.box((X+sx*(w/2-.03),Y0+(i+.5)*d/3,z),(.14,d/3-.22,hh),pn,b=.06) for i in range(3) for z,hh in((2.0,3.2),(7.8,7.4))]
        B.cone((X+sx*(w/2-.45),Y0+.4,3.95),(X+sx*(w/2-.45),yb-.4,3.95),.12,.12,'e8c25a',k=9,sm=True)
    B.cone((X-w/2+.4,yb-.42,3.95),(X+w/2-.4,yb-.42,3.95),.12,.12,'e8c25a',k=9,sm=True);[B.box((X-w/2+(i+.5)*w/6,Y0+(j+.5)*d/4,-.1),(w/6-.03,d/4-.03,.22),['5a3a4a','8a5a5a'][(i+j)%2],b=.02) for i in range(6) for j in range(4)];B.box((X,Y0+d/2,h+.2),(w+1,d,.4),'e8dcc0');put(k,obj(B,"Кабина "+k));B=MB();B.cone((X,Y0+d/2,h-.02),(X,Y0+d/2,h-.22),2.3,2.1,'fff2cc',k=30,m=1);o=put(k,obj(B,"Плафон "+k));o.visible_shadow=False
    if front:
        B=MB();[B.box((X+sx*(w/2+9.6),Y0-.3,10),(17.6,.6,46),'20222e') for sx in(-1,1)];B.box((X,Y0-.3,h+12.4),(w+3,.6,24),'20222e');B.box((X,Y0-.3,-12.3),(w+3,.6,24),'20222e');[B.box((X+sx*(w/2+.95),Y0+2.4,8),(1.3,.3,60),'2c2f40') for sx in(-1,1)];put(k,obj(B,"Рама кабины "+k))
# ================================================================ кабина
cabin("cb",CB,-3.2);digs("cb","ц",CB,4.0,10.5);tri("cb",CB,0,.62,z=9.,back=300);lp("cb","top","POINT","Плафон",(CB,.6,11.4),900,(1,.90,.70),size=1.8)
B=MB();x=CB+4.62;B.box((x,-1.2,5.0),(.16,2.0,3.9),'d8b86a',b=.08);[B.cone((x-.06,-1.7+j*1.0,3.7+i*.86),(x-.14,-1.7+j*1.0,3.7+i*.86),.30,.30,'2a2018',k=16) for i in range(4) for j in range(2)];[B.ball((x-.12,-1.7+j*1.0+.05,3.7+i*.86-.05),(.03,.05,.05),'8a8f9c',sub=1) for i in range(4) for j in range(2)];put("cb",obj(B,"Панель без кнопок"),text("КНОПОК\nНЕТ",(x-.10,-1.2,7.6),.62,'fff2cc',rot=(pi/2,0,-pi/2)))
B=MB();B.box((CB,3.95,8.2),(5.6,.22,1.5),'7a2f5a',b=.10);put("cb",obj(B,"Табличка ТАНЦУЙ"),text("ТАНЦУЙ",(CB,3.80,8.2),1.0,'ffe9b0'));pr("cbs","танцуй",[text("ТАНЦУЙ",(0,0,0),1.0,'ffd23f',"Реквизит",ex=.03,emit=5.)],(CB,3.70,8.2),shadow=False)
B=MB();q3=random.Random(9)
for sx in(-1,1):
    for i in range(9):B.box((CB+sx*5.75,-.9,-18+i*5.0),(.70,.12,1.3),'ffe2a0',b=.05,m=1)
pr("cb","огни шахты",B,(CB,0,0),shadow=False)
for i,(n,c,dx) in enumerate((("di1",(1,.18,.55),-3.6),("di2",(.15,.6,1),3.6),("di3",(1,.75,.1),0.))):lp("dis",n,"POINT","Диско %d"%i,(CB+dx,-2.2,9.6),1500,c,size=.8)
B=MB();B.ball((0,0,0),(1.0,1.0,1.0),'dfe6f4',sub=3);[B.ball((.98*cos(a)*cos(b),.98*sin(a)*cos(b),.98*sin(b)),(.13,.13,.13),q.choice(['ff7ab8','5fc8f8','ffcf45','ffffff']),sub=1,m=1) for a in np.arange(0,6.28,.52) for b in(-.9,-.45,0,.45,.9)];B.cone((0,0,.9),(0,0,2.2),.05,.05,'8a8f9c',k=6);pr("dis","диско-шар",B,(CB,-1.6,11.3),0,.72)
# сколько лет на втором
B=MB();B.box((0,0,0),(3.0,.2,3.3),'fffaf0',b=.05);B.box((0,-.04,1.25),(3.0,.2,.85),'e8463c',b=.05);pr("yrs","счётчик лет",B,(CB+3.0,3.92,5.6));e=EM["счётчик лет"][0];t_=text("НА ВТОРОМ",(0,-.17,1.25),.42,'ffffff',"Реквизит");t_.parent=e;t2=text("ЛЕТ",(0,-.14,-1.15),.5,'2a2f45',"Реквизит");t2.parent=e;put("yrs",t_,t2);[pr("yrs","г"+n,[text(n,(0,0,0),1.5,'2a2f45',"Реквизит")],(CB+3.0,3.76,5.55)) for n in("1","3","7","12","16","20")]
# ================================================================ площадка этажа и подвал: двери лифта
def landing(k,X,y,up,lo,fl,day=True):
    """стена подъезда с проёмом лифта; up/lo — верх и низ стены"""
    B=MB();w,h,W=3.5,9.4,17.
    for sx in(-1,1):
        B.box((X+sx*(w+(W-w)/2+.3),y+.3,11),(W-w,.6,22),up);B.box((X+sx*(w+(W-w)/2+.3),y-.03,3.1),(W-w,.16,6.2),lo);B.box((X+sx*(w+(W-w)/2+.3),y-.08,6.25),(W-w,.16,.22),'fff6e6');B.box((X+sx*(w+.16),y-.16,h/2),(.42,.9,h),'c9a24a',b=.06)
    B.box((X,y+.3,h+6.3),(2*w+.8,.6,12.6),up);B.box((X,y-.16,h+.1),(2*w+.8,.9,.5),'c9a24a',b=.06)
    nx,ny=17,9;[B.box((X-16+i*2.0,y-1.0-j*2.0,-.12),(1.96,1.96,.24),fl[(i+j)%2],b=.02) for i in range(nx) for j in range(ny)];put(k,obj(B,"Площадка "+k));cabin(k,X,y+.6,front=False)
    for sx in(-1,1):
        B=MB();B.box((0,0,4.7),(3.55,.22,9.4),'8d95a8',b=.03);[B.box((sx*.0+dx,-.13,4.7),(.10,.06,8.8),'767f94') for dx in(-1.1,-.4,.4,1.1)];B.box((-sx*1.70,-.14,4.7),(.14,.10,9.3),'5c6478');pr(k,("створка Л " if sx<0 else "створка П ")+k,B,(X+sx*1.76,y+.30,0))
    lp(k,"in","POINT","Свет кабины "+k,(X,y+4.,9.6),620,(1,.86,.58),size=1.6)
landing("ld",LD,6.,'eef2e4','5fae9a',('c9b79a','b8a386'));digs("ld","л",LD,5.75,11.3,.9);tri("ld",LD,0,.85,z=11.,back=500)
B=MB();x=LD+7.4;B.cone((x,3.6,0),(x,3.6,1.9),.9,1.15,'c86a3a',k=18);[B.ball((x+1.5*cos(a)*u,3.6+1.2*sin(a)*u,2.6+2.6*(1.2-u)+.4*sin(a*3)),(.62,.18,1.15),['3a8c48','4fae5a','2f7a3e'][i%3],sub=2,r=(.5*sin(a),.6*cos(a),a)) for i,(a,u) in enumerate((k_*.9,.35+.65*((k_*7)%5)/4) for k_ in range(18))];x=LD-7.6;B.box((x,5.75,4.2),(3.8,.4,7.8),'8a5230',b=.08);B.box((x,5.5,4.2),(3.2,.14,7.2),'a8683c',b=.06);[B.box((x,5.40,z),(2.5,.08,2.7),'8a5230',b=.05) for z in(2.4,5.9)];B.ball((x+1.3,5.35,4.1),(.16,.16,.16),'ffcf45',sub=2);put("ld",obj(B,"Фикус и дверь"));put("ld",text("КВ. 5",(LD-7.6,5.32,8.6),.62,'2a4a42'))
B=MB();B.box((LD,5.6,5.7),(6.2,.16,3.9),'fffaf0',b=.05);B.box((LD,5.52,7.15),(6.2,.10,1.0),'e8303a',b=.04);[B.box((LD+sx*2.9,5.48,7.5),(.5,.06,.5),'ffe9a0',b=.02) for sx in(-1,1)];put("wed",obj(B,"Объявление"),text("ПО СРЕДАМ",(LD,5.42,7.15),.72,'ffffff'),text("ЛИФТ НЕ\nРАБОТАЕТ",(LD,5.46,5.35),1.0,'2a2f45'))
landing("bs",BS,8.,'5c6270','474d5a',('4a4f5c','424753'));digs("bs","п",BS,7.75,11.3,.9);lp("bs","key","POINT","Лампочка подвала",(BS-4.6,-1.,11.5),2300,(1,.80,.50),size=1.2);lp("bs","cold","POINT","Холод подвала",(BS+9,-9,9),1500,(.5,.66,1),size=4.);B=MB()
for z,r_,c in((14.2,.55,'8a5a3a'),(12.9,.34,'5a7a8a'),(15.6,.40,'a0522a')):B.cone((BS-17,6.6,z),(BS+17,6.6,z),r_,r_,c,k=14,sm=True);[B.cone((BS+x,6.6,z),(BS+x+.5,6.6,z),r_*1.3,r_*1.3,c,k=14) for x in(-9,-3.6,2.2,7.8)]
B.cone((BS+6.6,6.6,0),(BS+6.6,6.6,15),.42,.42,'5a7a8a',k=14,sm=True);[B.cone((BS+6.6+.9*cos(a),6.0,5.+.9*sin(a)),(BS+6.6+.9*cos(a+.55),6.0,5.+.9*sin(a+.55)),.11,.11,'e8303a',k=7) for a in np.arange(0,6.2,.52)];B.cone((BS+6.6,6.6,5),(BS+6.6,5.9,5),.12,.12,'8d95a3',k=7);B.cone((BS-4.6,-1.,17),(BS-4.6,-1.,12.1),.04,.04,'14141c',k=5);B.ball((BS-4.6,-1.,11.7),(.36,.36,.46),'ffe9a0',sub=3,m=1)
B.box((BS-8.6,5.4,3.2),(5.4,1.8,.2),'6a4a30');B.box((BS-8.6,5.4,6.2),(5.4,1.8,.2),'6a4a30');[B.box((BS-8.6+sx*2.6,5.4,3.6),(.2,1.8,7.2),'5a3a24') for sx in(-1,1)];[(B.cone((BS-10.6+i*1.0,5.3,z+.1),(BS-10.6+i*1.0,5.3,z+1.2),.38,.38,c,k=14),B.cone((BS-10.6+i*1.0,5.3,z+1.2),(BS-10.6+i*1.0,5.3,z+1.36),.40,.40,'e8c25a',k=14)) for z in(3.3,6.3) for i,c in enumerate(('5a9a4a','c8503a','5a9a4a','e8a03a','8a3a5a'))];put("bs",obj(B,"Трубы и банки"))
# ================================================================ крыша
B=MB();B.box((RF,-3,-.2),(70,34,.4),'6a6f80');[B.box((RF-20+i*4.0,-3,.03),(.12,34,.04),'5a5f70') for i in range(11)];B.box((RF,13.6,1.1),(70,.8,2.2),'d8a07a');B.box((RF,13.6,2.3),(70,1.2,.3),'f4e2c8');B.box((RF,8.6,6.),(9.4,.8,12.),'e8b48a')
for sx in(-1,1):B.box((RF+sx*4.6,11.2,6.),(.8,5.4,12.),'d8a07a')
put("rf",obj(B,"Крыша"));B=MB();[B.box((RF+sx*3.9,8.1,4.75),(2.2,.5,9.5),'e8b48a') for sx in(-1,1)];B.box((RF,8.1,11.),(9.8,.5,3.1),'e8b48a');[B.box((RF+sx*2.95,7.8,4.75),(.34,.7,9.5),'c9a24a',b=.05) for sx in(-1,1)];B.box((RF,8.45,4.7),(5.8,.2,9.4),'ffdf9a',m=1);[B.box((RF+sx*2.85,8.2,4.7),(.5,.2,9.2),'8d95a8',b=.03) for sx in(-1,1)];put("rf",obj(B,"Будка лифта"));B=MB();B.box((RF,8.,12.9),(11.2,7,.6),"8a4a3a",b=.1);o_=put("rf",obj(B,"Козырёк будки"));(o_[0] if isinstance(o_,(list,tuple)) else o_).visible_shadow=False;digs("rf","к",RF,7.7,11.1,.85)
B=MB()
for x,y,h in((-9.6,4,8.5),(8.6,5,10.5),(13,9,7.5)):B.cone((RF+x,y,0),(RF+x,y,h),.12,.10,'4a5064',k=7);[B.box((RF+x,y,h-.5-i*.9),(3.4-.5*i,.12,.12),'4a5064') for i in range(4)];[B.box((RF+x+sx*(1.6-.25*i),y,h-.5-i*.9),(.12,1.0,.12),'4a5064') for i in range(4) for sx in(-1,1)]
B.cone((RF-13,6,0),(RF-13,6,5),1.0,1.0,'c86a4a',k=4);B.box((RF-13,6,5.2),(2.2,2.2,.5),'a85236');put("rf",obj(B,"Антенны"));[put("rf",inst(G.hs[0][(i*5+1)%6],(RF-54+i*12.5+q.uniform(-2,2),q.uniform(34,60),-16+q.uniform(-4,3)),0,1.3,n="Дом внизу")) for i in range(10)];put("rf",obj(disc('8cbf5e',900,-17,RF,60),"Земля внизу"))
B=MB();B.ball((0,0,.42),(.34,.60,.34),'8a94a8',sub=3);B.ball((0,-.50,.86),(.22,.24,.24),'6a7488',sub=3);B.cone((0,-.68,.84),(0,-.96,.80),.07,.01,'ffb52e',k=6);B.box((0,.72,.44),(.36,.6,.10),'5a6478');[B.ball((sx*.30,.06,.50),(.10,.46,.24),'aab4c8',sub=2) for sx in(-1,1)];[B.ball((sx*.17,-.62,.92),(.04,.04,.04),'14141c',sub=1) for sx in(-1,1)];[B.cone((sx*.12,-.05,.15),(sx*.12,-.05,0),.03,.03,'e8603a',k=5) for sx in(-1,1)];PG=mesh(B,"Голубь");PGL=[]
for i,(x,y,r_) in enumerate(((-3.6,-3.4,30),(-5.4,-1.6,-40),(3.4,-3.0,-30),(5.2,-1.0,60),(-4.6,-5.2,10),(4.4,-5.4,-15),(-2.6,1.4,80),(2.8,1.6,-70))):pr("pig","голубь %d"%i,PG,(RF+x,y,.0),r_,1.35);PGL.append("голубь %d"%i)
# ================================================================ девятиэтажка
FH=3.4;z0=1.4;HT=z0+9*FH;B=MB();B.box((FC,16,HT/2),(17,16,HT),'e8a888');B.box((FC,7.95,z0/2),(17.2,.3,z0),'8a94a8');[B.box((FC,7.9,z0+i*FH),(17.3,.3,.16),'fff2dc') for i in range(10)];[B.box((FC+sx*8.4,7.9,HT/2),(.5,.4,HT),'fff2dc') for sx in(-1,1)]
WX=(-4.6,-1.5,1.6,4.7)
for i in range(9):
    for j,x in enumerate(WX):
        if i==0 and j in(1,2):continue
        z=z0+i*FH+1.75;B.box((FC+x,7.85,z),(2.0,.2,2.3),'fff6e6',b=.03);B.box((FC+x,7.55,z-1.25),(2.2,.6,.16),'fff2dc')
        if (i*3+j)%7==2:B.box((FC+x,7.2,z-.9),(2.6,1.2,1.2),['3f8fd8','4fb56a','e8a03a'][(i+j)%3],b=.05)
B.add([(FC-8.8,7.7,HT),(FC+8.8,7.7,HT),(FC+5.4,7.7,HT+6.2),(FC-5.4,7.7,HT+6.2),(FC-8.8,24,HT),(FC+8.8,24,HT),(FC+5.4,24,HT+6.2),(FC-5.4,24,HT+6.2)],[(0,1,2,3),(4,7,6,5),(3,2,6,7),(0,3,7,4),(1,5,6,2)],'9a4a3a');B.box((FC,7.6,HT+.15),(18.4,.7,.5),'fff2dc');B.box((FC,16,HT+6.3),(11.6,17,.4),'7a3a2c');[B.box((FC+x,14,HT+8),(1.2,1.2,3.4),'a85236') for x in(-3.6,3.0)]
B.cone((FC+.2,7.72,HT+3.0),(FC+.2,7.3,HT+3.0),2.05,2.05,'fff2dc',k=32);B.box((FC,7.6,2.9),(3.6,.5,5.0),'fff6e6',b=.06);B.box((FC,7.3,2.6),(2.8,.2,4.4),'7a3a2c',b=.05);B.box((FC,6.3,5.6),(5.6,3.4,.4),'8a94a8',b=.08);[B.cone((FC+sx*2.4,4.9,0),(FC+sx*2.4,4.9,5.5),.14,.14,'8a94a8',k=8) for sx in(-1,1)];B.box((FC,5.6,.2),(6,4.4,.4),'c4ccd8',b=.05);put("fc",obj(B,"Девятиэтажка"));[put("fc",text(str(i+1),(FC-7.15,7.7,z0+i*FH+1.75),1.7,'c8503a')) for i in range(9)];put("fc",text("ЛИФТ ЕСТЬ",(FC,4.55,5.62),.52,'ffffff'))
for k,c,m_ in(("fcd",'a8dcf4',0),("fcn",'2c3658',0)):
    B=MB()
    for i in range(9):
        for j,x in enumerate(WX):
            if i==0 and j in(1,2):continue
            z=z0+i*FH+1.75;B.box((FC+x,7.78,z),(1.7,.2,2.0),c,m=m_)
    if k=="fcd":B.cone((FC+.2,7.35,HT+3.0),(FC+.2,7.2,HT+3.0),1.72,1.72,'5a6a88',k=30)
    put(k,obj(B,"Стёкла "+k))
B=MB();B.cone((0,.1,0),(0,-.05,0),1.72,1.72,'ffd070',k=30,m=1);pr("fcn","десятое окно",B,(FC+.2,7.30,HT+3.0),shadow=False);B=MB();B.cone((0,0,0),(0,-.05,0),1.72,1.72,'1c2340',k=30);pr("fcn","десятое тёмное",B,(FC+.2,7.24,HT+3.0),shadow=False);B=MB();B.box((0,0,0),(3.4,.06,.12),'5a3a24');B.box((0,0,0),(.12,.06,3.4),'5a3a24');put("fcn",inst(mesh(B,"Крест окна"),(FC+.2,7.08,HT+3.0),0,1.,"Реквизит","Крест окна"))
B=MB();B.ball((0,0,-1.1),(1.2,.04,1.1),'2a1c30',sub=3);B.ball((0,0,.12),(.62,.04,.60),'2a1c30',sub=3);B.box((0,0,.70),(1.0,.05,.34),'2a1c30');B.box((0,0,.90),(1.25,.05,.16),'2a1c30');[B.ball((sx*.72,0,.0),(.18,.04,.40),'2a1c30',sub=2) for sx in(-1,1)];pr("fcn","силуэт",B,(FC-.6,7.14,HT+2.8),shadow=False);B=MB();ring3(B,2.55,2.55,HT+3.0,.0,"9a4a3a",3) if 0 else None;AN=48;[B.add([(FC+.2+r1*cos(2*pi*(i+a)/AN),7.02,HT+3.0+r1*sin(2*pi*(i+a)/AN)) for r1,a in((1.74,0),(3.0,0),(3.0,1),(1.74,1))],[(0,1,2,3),(3,2,1,0)],"9a4a3a") for i in range(AN)];put("fcn",obj(B,"Маска окна"));B=MB();[B.cone((FC+.2+1.88*cos(2*pi*i/40),6.98,HT+3.0+1.88*sin(2*pi*i/40)),(FC+.2+1.88*cos(2*pi*(i+1)/40),6.98,HT+3.0+1.88*sin(2*pi*(i+1)/40)),.17,.17,"fff2dc",k=7) for i in range(40)];put("fcn",obj(B,"Рама десятого"));lp("fcn","win","POINT","Свет десятого",(FC+.2,4.6,HT+3.0),1600,(1,.74,.36),size=1.)
put("fc",obj(disc('86c45a',900,-.16,FC),"Двор"));B=MB();[B.box((FC-22+i*2.2,-3+j*2.2,-.05),(2.14,2.14,.14),q.choice(['d8c4a0','ccb690','e0ceae']),b=.02) for i in range(21) for j in range(-5,4)];put("fc",obj(B,"Плитка двора"));[put("fc",inst(G.gn[0 if i%3 else 1],(FC+x,y,0),i,sc,n="Дерево двора")) for i,(x,y,sc) in enumerate(((-13,3,1.6),(-19,9,1.9),(14.5,8,1.8),(21,4,1.7),(-26,14,2.),(28,13,2.)))]
hrow("fcd",FC-58,FC+62,34,1.4,9.,((FC-13,FC+13),),3,0,False);hrow("fcn",FC-58,FC+62,34,1.4,9.,((FC-13,FC+13),),3,0,True)
sky_day();sky_night();lp("fcn","moon","POINT","Луна на дом",(FC-22,-24,26),42000,(.52,.66,1),size=9.)
B=MB();x,y=FC+6.6,1.6;B.cone((x,y,0),(x,y,6.0),.62,.46,'7a5230',k=10);[B.ball((x+dx,y+dy,z),(r_,r_,r_*.9),c,sub=2) for dx,dy,z,r_,c in((0,0,7.6,2.3,'4fa84a'),(-1.3,.3,6.9,1.6,'5fb858'),(1.4,-.2,7.0,1.7,'459a42'),(.2,.4,9.0,1.5,'6cc464'))];[ring3(B,.66,.62,0,.0,'000000',3) for _ in range(0)];[B.cone((x+.66*cos(a),y+.66*sin(a),2.6+.28*i),(x+.66*cos(a+.5),y+.66*sin(a+.5),2.6+.28*i),.15,.15,'d8b070',k=6) for i in range(4) for a in np.arange(0,6.28,.5)];B.ball((x-.2,y-.75,3.1),(.42,.36,.42),'c89a58',sub=2);put("tied",obj(B,"Дерево с канатом"));B=MB();A0,A1=Vector((FC+.4,6.6,HT+2.0)),Vector((x,y,3.3));[B.cone(tuple(A0.lerp(A1,i/30)),tuple(A0.lerp(A1,(i+1)/30)),.15,.15,["d8b070","c89a58"][i%2],k=7) for i in range(30)];put("tied",obj(B,"Канат из окна"))
# ================================================================ шахта
B=MB();S=5.6;c4=('4c5270','454b66','535a78','3f455e')
def shaft(B,z0,z1,cols,st=1.6):
    for z in np.arange(z0,z1,st):
        for i in range(4):
            u=-S+(i+.5)*S/2+(.35 if int(z/st)%2 else -.35)
            for f in range(4):p=[(SH+u,S,z),(SH+u,-S,z),(SH-S,u,z),(SH+S,u,z)][f];sz=(S/2-.10,.3,st-.10) if f<2 else(.3,S/2-.10,st-.10);B.box(p,sz,cols[int(q.random()*4)],b=.03)
shaft(B,-12,56,c4);[B.box((SH+f*(S+.2)*(1 if d==0 else 0),(S+.2)*f*(1 if d else 0),22),(.3 if d==0 else 2*S+.6,.3 if d else 2*S+.6,70),'262a3a') for d in(0,1) for f in(-1,1)]
for i in range(6):z=i*8.;B.box((SH,S-.25,z+3.4),(4.8,.3,6.6),'7a8298',b=.04);B.box((SH,S-.45,z+3.4),(.12,.1,6.4),'3a3f52');B.box((SH,S-.42,z+7.2),(2.6,.2,.9),'ffe2a0',m=1,b=.03);[B.cone((SH+sx*4.4,S-.8,z),(SH+sx*4.4,S-.8,z+8),.10,.10,'8d95a8',k=6) for sx in(-1,1)]
put("sh",obj(B,"Шахта"));[put("sh",text(str(i+1),(SH,S-.55,i*8.+7.2),.8,'2a2030')) for i in range(6)];B=MB();B.box((SH,S-.42,-1.8),(2.6,.2,.9),'c8503a',m=1,b=.03);B.box((SH,S-.25,-5.4),(4.8,.3,6.0),'5a6070',b=.04);put("sh",obj(B,"Подвал в шахте"),text("П",(SH,S-.55,-1.8),.8,'fff2dc'))
B=MB();shaft(B,-88,-12,('2a2e42','252939','2f3449','212534'),2.4);[B.box((SH+f*(S+.2)*(1 if d==0 else 0),(S+.2)*f*(1 if d else 0),-52),(.3 if d==0 else 2*S+.6,.3 if d else 2*S+.6,82),'10121c') for d in(0,1) for f in(-1,1)];put("shd",obj(B,"Ниже подвала"));B=MB();B.box((SH,0,-90),(2*S+2,2*S+2,.4),'050509');put("shd",obj(B,"Дно"))
B=MB();B.box((SH,0,57),(2*S,2*S,.4),'ffe2b0',m=1);put("shu",obj(B,"Свет сверху"));lp("shu","top","POINT","Свет десятого в шахте",(SH,0,48),7000,(1,.78,.44),size=2.);lp("shu","low","POINT","Снизу в шахте",(SH-1,-3,2),700,(.5,.66,1),size=2.)
def twist(L_,r_=.30,c=('d8b070','b88a48'),st=.9):
    B=MB();n=int(L_/st)
    for i in range(n):z=i*st;B.cone((0,0,z),(0,0,z+st*1.02),r_,r_,c[0],k=9,sm=True);[B.cone((r_*cos(a+i*1.5),r_*sin(a+i*1.5),z),(r_*cos(a+1.5+i*1.5),r_*sin(a+1.5+i*1.5),z+st),.07,.07,c[1],k=5) for a in(0,2.1,4.2)]
    return B
pr("shu","канат шахты",twist(64),(SH+.9,.2,-8));pr("shd","канат вниз",twist(100,.26,st=1.5),(SH,-.3,-62));DST=puffs("shp",16,'c8b8a0',.5,"Пыль")
B=MB();
for sx in(-1,1):B.ball((sx*1.55,0,0),(1.30,1.30,.30),'ffe85a',sub=4,m=1)
pr("eye","глаза внизу",B,(SH,.2,-54),shadow=False);B=MB();[B.ball((sx*1.55,0,.30),(.30,1.02,.12),'1a0a10',sub=3) for sx in(-1,1)];pr("eye","зрачки внизу",B,(SH,.2,-54),shadow=False);lp("eye","ey","POINT","Свет глаз",(SH,-.4,-50.5),900,(1,.8,.2),size=1.)
lp("shd","fol","POINT","Фонарь камеры",(SH,-1.,20),900,(.75,.84,1),size=1.4)
# ================================================================ машинное отделение: чердак, колесо, дыра в полу
rm("mr",MR,0,wl='7a5a48',st='866452',fl=('8a6040','7c5436','966a48'),W_=34,h=24,back=9.,skirt='5a3f30',e=1.12);B=MB();[B.box((MR+x,2.0,19.6),(1.1,16,1.1),'5a3a26',b=.08) for x in(-11,-3.6,3.6,11)];B.box((MR,4.,18.6),(34,1.2,1.2),'6a4630',b=.08);[B.box((MR+sx*8.4,8.3,10),(.9,.7,20),'5a3a26',b=.06) for sx in(-1,1)]
for sx in(-1,1):B.box((MR+sx*5.,8.2,15.4),(11.4,.6,.8),'5a3a26',r=(0,sx*.55,0),b=.05)
B.box((MR+9.2,8.2,2.2),(6.0,1.4,4.4),'4a5570',b=.08);[B.ball((MR+7.4+i*1.2,7.4,3.3),(.22,.10,.22),c,sub=2,m=1) for i,c in enumerate(('4fe07a','ffcf45','ff5a4a'))];B.box((MR+9.2,7.45,1.8),(4.6,.12,1.3),'2a3145');put("mr",obj(B,"Балки"))
B=MB();wx,wz=MR+8.0,13.0;B.cone((wx,8.5,wz),(wx,8.2,wz),3.1,3.1,'d8b890',k=36);B.cone((wx,8.3,wz),(wx,8.12,wz),2.6,2.6,'1a2450',k=36,m=1);B.ball((wx+.8,8.02,wz+.7),(.85,.05,.85),'fff2c4',sub=3,m=1);[B.ball((wx+q.uniform(-2,2),8.0,wz+q.uniform(-2,1.6)),(.06,.03,.06),'ffffff',sub=1,m=1) for _ in range(16)];B.box((wx,7.95,wz),(5.2,.14,.18),'8a6040');B.box((wx,7.95,wz),(.18,.14,5.2),'8a6040');put("mr",obj(B,"Круглое окно"));put("mr",text("10",(MR+2.2,8.55,16.),1.8,'d8b890'))
PX,PZ_=MR-6.6,15.4;B=MB();[B.cone((0,-.42+.7*i,0),(0,-.28+.7*i,0),2.3,2.3,'8d95a8',k=36,sm=False) for i in(0,1)];B.cone((0,-.30,0),(0,.30,0),2.0,2.0,'5c6478',k=36);B.cone((0,-.7,0),(0,.7,0),.42,.42,'c9a24a',k=16);[B.box((1.15*cos(a),-.46,1.15*sin(a)),(1.9,.12,.34),'6a7288',r=(0,-a,0)) for a in np.arange(0,6.2,1.047)];pr("mr","колесо",B,(PX,-1.,PZ_));B=MB();B.box((PX,-1.,18.),(.7,1.8,5.6),'4a5570',b=.08);put("mr",obj(B,"Подвес колеса"))
B=MB();B.box((PX-2.2,-1.,.05),(3.6,3.6,.14),'0a0a10');[B.box((PX-2.2+sx*1.95,-1.,.16),(.4,4.3,.32),'c9a24a',b=.04) for sx in(-1,1)];[B.box((PX-2.2,-1.+sy*1.95,.16),(4.3,.4,.32),'c9a24a',b=.04) for sy in(-1,1)];put("mrh",obj(B,"Дыра слева"));B=MB();B.cone((PX-2.2,-1.,-.2),(PX-2.2,-1.,PZ_),.26,.26,'d8b070',k=10,sm=True);put("mrh",obj(B,"Канат к кабине"))
[leash(k,n,'e8c484',.18 if n[-1] in '123' else .24,24,9) for k,n in(("rp1","канат 1"),("rp1","канат 2"),("rp1","канат 3"),("rp2","канат 4"),("rp3","канат 5"),("rp3","канат 6"))]
B=MB();[B.cone(((1.3-.12*(i//12))*cos(i*.55),(1.0-.1*(i//12))*sin(i*.55),.16+.17*(i//12)),((1.3-.12*(i//12))*cos(i*.55+.6),(1.0-.1*(i//12))*sin(i*.55+.6),.16+.17*(i//12)),.20,.20,['d8b070','c89a58'][i%2],k=7) for i in range(48)];pr("rp1","бухта",B,(MR+3.6,-3.6,0));B=MB()
for g_ in range(8):
    x0=MR-5.2+(g_%4)*2.6;z=9.8-(g_//4)*2.4;[B.box((x0+.34*i,8.55,z),(.10,.08,1.3),'f4e6cc') for i in range(4)];B.box((x0+.5,8.5,z),(1.7,.08,.10),'f4e6cc',r=(0,.55,0))
put("mr",obj(B,"Зарубки"));B=MB();wx,wy,wz=MR+3.4,-1.2,11.6;P=[(wx-3.0*u*cos(a),wy,wz-3.0*u*sin(a)) for a in np.linspace(.1,1.5,6) for u in(1,)];[B.cone((wx,wy,wz),p,.02,.02,'e8ecf4',k=4) for p in P];[B.cone((wx-3.0*u*cos(a),wy,wz-3.0*u*sin(a)),(wx-3.0*u*cos(b),wy,wz-3.0*u*sin(b)),.02,.02,'e8ecf4',k=4) for u in(.25,.45,.65,.85) for a,b in zip(np.linspace(.1,1.5,6),np.linspace(.1,1.5,6)[1:])];put("web",obj(B,"Паутина"))
def note(c):B=MB();B.ball((0,0,0),(.42,.14,.32),c,sub=3,m=1);B.box((.34,0,.85),(.12,.12,1.7),c,m=1);B.box((.70,0,1.55),(.8,.12,.34),c,r=(0,.35,0),m=1);return B
for i in range(9):pr("not","нота %d"%i,note(('ff7ab8','ffd23f','5fd8f8')[i%3]),(MR-4+i,-3,2),shadow=False)
B=MB();B.box((MR+.1,-3.4,.05),(4.6,3.2,.14),'07070c');[B.box((MR+.1+sx*2.45,-3.4,.16),(.4,3.9,.32),'c9a24a',b=.04) for sx in(-1,1)];[B.box((MR+.1,-3.4+sy*1.75,.16),(5.3,.4,.32),'c9a24a',b=.04) for sy in(-1,1)];put("hol",obj(B,"Дыра посередине"));pr("hol","канат в дыре",twist(24,.22),(MR-1.5,-3.4,-3));TRL=drops("trl",12,'8fd4f8',.13);DS2=puffs("hol",14,'c8b8a0',.5,"Пыль")
# ================================================================ планы
def more(q_,x,on,mv):
    f0,n,fr,t=x.f0,x.n,x.fr,x.t;nm=q_["name"];S0=q_["set"].split()[0];T=q_["t"];lk=dict(q_.get("lk") or {})
    pre=dict(cb="ц",ld="л",bs="п",rf="к").get(S0)
    if pre:
        L=q_.get("dig") or [];cur=[""]*n
        for i,tt in enumerate(t):
            for a,d in L:
                if tt>=a:cur[i]=d
        for d in NUM:s_=np.array([1. if c==d else .0001 for c in cur]);mv[pre+d]=dict(s=s_)
        if q_.get("ten") is not None:z=q_["ten"];mv["ц10"]["s"]=mv["ц10"]["s"]*(1+.35*np.exp(-np.maximum(0,t-z)*6)*np.abs(np.sin(np.maximum(0,t-z)*18)))
    if S0 in("ld","bs"):
        d=q_.get("doors") or (9,9.1,0,1);u=np.clip((t-d[0])/(d[1]-d[0]),0,1);u=d[2]+(d[3]-d[2])*(1-(1-u)**2);mv["створка Л "+S0]=dict(x=(LD if S0=="ld" else BS)-1.76-3.4*u);mv["створка П "+S0]=dict(x=(LD if S0=="ld" else BS)+1.76+3.4*u)
        lk["in"]=.25+.75*u
        if q_.get("dark"):lk.update(key=.30,fill=.55,back=.14)
        if q_.get("wed"):on.add("wed")
    if S0=="cb":
        v=q_.get("ride");mv["огни шахты"]=dict(z=0*t if v is None else -(((T+t)*v)%5.0))
        if q_.get("sgn") is not None:on.add("cbs");k=(t>=q_["sgn"])*(1+.10*np.sin(t*14));mv["танцуй"]=dict(s=np.maximum(.0001,k))
        if q_.get("disco"):
            on.add("dis");a=(T+t)*2*pi*1.3;w=np.clip((t-(q_.get("sgn") or 0))/.1,0,1);lk.update(di1=w*(.35+.9*np.maximum(0,np.sin(a))),di2=w*(.35+.9*np.maximum(0,np.sin(a+2.1))),di3=w*(.25+.7*np.maximum(0,np.sin(a+4.2))),key=.72,top=.5);mv["диско-шар"]=dict(rz=(T+t)*120)
        if q_.get("flick"):b=np.sign(np.sin((T+t)*31)*np.sin((T+t)*17.3))>0;lk.update(top=np.where(b,1.1,.35),key=np.where(b,.75,.52),fill=.7)
        if q_.get("years"):
            on.add("yrs");N=("1","3","7","12","16","20");e_=np.minimum(5,(t/.34).astype(int))
            for i,c in enumerate(N):mv["г"+c]=dict(s=np.where(e_==i,1.,.0001))
    if S0=="rf":
        on.add("pig");z=q_.get("fly")
        for i,g in enumerate(PGL):
            a=t if z is None else np.maximum(0,t-z-.05*i);d=(-1 if i%2==0 else 1)
            if z is not None:mv[g]=dict(x=EM[g][1][0]+d*a*9.,y=EM[g][1][1]-a*3.,z=a*7.+a*a*4,rx=-25*np.clip(a*6,0,1),ry=18*np.sin(a*40))
            elif nm=="Танец: на крыше":mv[g]=dict(z=.35*np.abs(np.sin((t+i*.1)*pi/.431)),rz=EM[g][2][2]*57.3+20*np.sin((t+i)*3))
    if S0=="fc":
        on.add("fcn" if q_["light"]=="night" else "fcd")
        if q_["light"]=="night":
            z=q_.get("w10");k=np.where(t>z,np.where((t>z+.10)&(t<z+.17),0.,1.),0.);mv["десятое тёмное"]=dict(s=np.where(k>0,.0001,1.));lk["win"]=k;mv["силуэт"]=dict(x=FC-.75+1.1*np.clip((t-z-.12)/.9,0,1)**.7,z=HT+2.75+.10*np.abs(np.sin(t*7)),s=np.where(k>0,1.,.0001))
    if q_.get("tied"):on.add("tied")
    if S0=="sh":
        if q_.get("kn"):
            on|={"shu","shp"};K=q_["kn"];w=sum(np.where(t>k,np.exp(-np.maximum(0,t-k)*9)*np.sin(np.maximum(0,t-k)*60),0) for k in K);mv["канат шахты"]=dict(x=SH+.9+.35*w,ry=.5*w);lk["top"]=1-.45*np.clip(sum(np.where(t>k,np.exp(-np.maximum(0,t-k)*12),0) for k in K),0,1);[puffanim(DST[i*4:(i+1)*4],fr,t,(SH+(-2,2,-1)[i],(-1,1,2)[i],26-6*i),K[(0,1,3)[i]],1.2,-7.,2.2,1.) for i in range(3)]
        if q_.get("deep"):
            on|={"shd","eye"};a,b,c=q_["deep"];C_=t;z=mv.setdefault("глаза внизу",{});op=np.clip((t-a)/.10,0,1)*(1-np.clip((t-a-.42)/.06,0,1)*(1-np.clip((t-a-.52)/.06,0,1)));gr=1+.9*np.clip((t-b)/.5,0,1)**1.4;rise=22*np.clip((t-c+.1)/.9,0,1)**1.6;mv["глаза внизу"]=dict(z=-54+rise,sy=np.maximum(.02,op)*gr,sx=gr,sz=np.ones(n));mv["зрачки внизу"]=dict(z=-53.6+rise,sy=np.maximum(.02,op)*gr,sx=gr*(1-.25*np.sin(t*9)*0),sz=np.where(op>.3,1.,.0001))
            lk["ey"]=op;p=q_["pull"];mv["канат вниз"]=dict(z=-62-34*np.clip((t-p)/.7,0,1)**1.7,x=SH+.10*np.sin(t*55)*(t>p));lk["fol"]=np.clip(1-t/1.6,.10,1.);G_=[o for o,e,tg in LMP["shd"]][0];key(G_,"location",2,fr,np.interp(t,[0,t[-1]],[30,-14]))
    if S0=="mr":
        rp=q_.get("rope");R=(PX+2.05,-1.,PZ_+.2)
        if rp in(1,2,3):on.add("mrh")
        if rp==1:
            on.add("rp1");A_=bpos(x,"lft","hdR",(0,-.10,-.35));B_=bpos(x,"lft","hdL",(0,-.10,-.35));z=q_.get("slip");d=np.zeros(n)
            if z is not None:
                w=(t>.05)&(t<z+.28);B_=np.where(w[:,None],A_+np.array([.25,-.2,-1.4]),B_);d=1.6*np.clip((t-z)/.18,0,1)*(1-np.clip((t-z-.35)/.3,0,1));mv["колесо"]=dict(ry=-160*np.clip((t-z)/.3,0,1))
            leashmv(mv,"канат 1",np.tile(np.array(R),(n,1)),A_,.0);leashmv(mv,"канат 2",A_,B_,.0);leashmv(mv,"канат 3",B_,np.tile(np.array([MR+2.6,-4.0,.35]),(n,1)),1.1)
        if rp==2:on.add("rp2");H=bpos(x,"hero","hdR",(0,-.1,-.3));K_2=bpos(x,"timka","hdL",(0,-.1,-.3));on.add("rp3");leashmv(mv,"канат 4",np.tile(np.array(R),(n,1)),H,.0);leashmv(mv,"канат 5",H,K_2,.12);leashmv(mv,"канат 6",K_2,K_2+np.array([1.6,.4,-3.4]),.3)
        if rp==3:
            on|={"rp2","rp3"};y=1.95;w=.10*np.sin(t*2*pi*1.42);A_=np.stack([MR-6.6+w,np.full(n,y),np.full(n,3.55)],1);B_=A_+np.array([13.6,0,-.1]);leashmv(mv,"канат 4",np.tile(np.array(R),(n,1)),A_,.0);leashmv(mv,"канат 5",A_,B_,.10);leashmv(mv,"канат 6",B_,B_+np.array([.5,-.4,-3.2]),.1)
        if rp==4:on.discard("mrh")
        if q_.get("hole"):
            on.add("hol");K=q_.get("kn3") or [];w=sum((np.where(t>k,np.exp(-np.maximum(0,t-k)*9)*np.sin(np.maximum(0,t-k)*60),0) for k in K),np.zeros(n));mv["канат в дыре"]=dict(x=MR-1.5+.22*w)
            for i in range(3):
                if i<len(K):puffanim(DS2[i*4:(i+1)*4],fr,t,(MR+.1+(-1,1,.2)[i],-3.4,.2),K[i],1.0,4.,1.6,1.)
            if not K:[key(o,"scale",i,[fr[0]],[.0001]) for o in DS2 for i in range(3)]
        if q_.get("web"):on.add("web")
        if q_.get("notes"):
            on.add("not")
            for i in range(9):p=((t*.55+i/9)%1.);mv["нота %d"%i]=dict(x=MR-7.2+(i%5)*3.0+.6*np.sin(p*9+i),y=np.full(n,-2.4-.5*(i%3)),z=.4+11*p,ry=18*np.sin(p*11+i),s=np.minimum(1,p*6)*np.clip((1-p)*5,0.0001,1))
        if q_.get("tear"):on.add("trl");H=bpos(x,"lft","head",(0,-1.35,.35));dropanim(TRL,fr,t+1.,H,.7,9.,.42,1.,5,.2,0.,1.,.1)
    q_["lk"]=lk
roll(more);noshadow("Капля","Пар","Дым","Пыль")
save("Town-E25")
