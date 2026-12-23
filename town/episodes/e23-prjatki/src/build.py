"""«В этом городе» 23 «Прятки»: площадь с башней и замшелым великаном, бельё на рогах, рынок на хвосте, ваза, столб, тесто, вечер, школьный шкаф → Town-E23.blend"""
import sys;sys.path.insert(0,"/home/claude/town")
from sets import *
import cast2 as C2
GS=3.0
def ex_sch(B,q):
    """замшелый: прямые рога, мох, грибы, цветы и гнездо — стоит с 1987-го"""
    X_.ex_bull(B,q);r=random.Random(77);z,top,cz=q["z"],q["top"],q["cz"];M_=['3f7a2e','57984a','74b454','2f6326']
    for i in range(150):
        zz=r.uniform(z+.6,top-.15);a=r.uniform(-.25,pi+.25) if r.random()<.75 else r.uniform(0,2*pi)
        if sin(a)<-.15 and zz<top-.55:continue
        p=(q["rx"](zz)*.98*cos(a),q["ry"](zz)*.98*sin(a),zz);k=r.uniform(.10,.24);B.ball(p,(k,k,k*.7),r.choice(M_),q["cw"](p),1,sm=False)
    for i in range(60):
        a=r.uniform(-.3,pi+.3);zz=r.uniform(top-1.3,top-.1);p=Vector((q["rx"](zz)*.97*cos(a),q["ry"](zz)*.97*sin(a),zz));B.cone(tuple(p),tuple(p+Vector((cos(a)*.16+r.uniform(-.06,.06),sin(a)*.16,r.uniform(.18,.40)))),.06,.005,r.choice(M_),q["cw"](p),k=4)
    for i in range(16):
        a=r.uniform(-.2,pi+.2);zz=r.uniform(z+1.0,top-.2);p=Vector((q["rx"](zz)*1.02*cos(a),q["ry"](zz)*1.02*sin(a),zz+.06));c=r.choice(['ff8ac0','ffffff','ffcf45']);[B.ball(tuple(p+Vector((.07*cos(b),-.0,.07*sin(b)))),(.05,.05,.05),c,q["cw"](p),1) for b in np.arange(0,6.2,1.26)];B.ball(tuple(p),(.045,.07,.045),'ffb02e',q["cw"](p),1)
    for n in("R","L"):
        x=(-1 if n=="R" else 1)*(q["D"]["shx"]+.12);s=q["R"]["ua"+n][2]
        for i in range(22):a=r.uniform(0,2*pi);k=r.uniform(.10,.20);B.ball((x+.42*cos(a),.40*sin(a),s+r.uniform(-.5,.28)),(k,k,k*.7),r.choice(M_),"ua"+n,1,sm=False)
    for i in range(3):p=(.62-.32*i,.55,top-.42+.10*i);B.cone(p,(p[0],p[1],p[2]+.30),.06,.05,'fff0d8',"head",k=7);B.ball((p[0],p[1],p[2]+.32),(.17,.17,.11),'e8463c',"head",2)
    ring3(B,.34,.34,top+.0,.09,['a8743c','8a5a2c'],16);B.w[-16*18:]=[{"head":1}]*(16*18) if len(B.w)>=16*18 else B.w
SCH=dict(X_.RYZ,col=dict(dk='3f6a3a',md='6a9a58',lt='94c278',hi='c4e6a0',belly='e8e6bc',hand='567f48',claw='fff6dc',head='6a9a58',jaw='5a8a4a'),eyes=[(.44,.44,.36)],eye1=None,ey=-1.10,eyec='fffdf0',iris='e08a2a',brow='2f4a22',rim='3f6a34',extra=ex_sch,seed=31)
SH=begin(23,dict(sch=K_(SCH)),("day","dawn","night"));q=random.Random(6);beats(nuj="nuja",toc="toctoc",wip="wipe")
CX=300;TY=15.0;D0=G.DIM["human"];R0=M.rest(D0);NZ=R0["head"][2];DS=G.DIM["sch"];OS=G.ACT["sch"][1][0]
# ================================================================ площадь и башня
plaza("pl",0,0,W_=100,H_=66,ring=36,kh=("hd","hn"),ex=((-10,10),),sides=True);tower("pl",0,27,(.9,-.35),"ГОРОД");sky_day();cl=tintcloud("закат","e8b0b8","c86a8a",.22);cloudring("dsky",cl,22,4,(300,460),(70,170),(8,15),(-1.5,1.5));tree,pine,GRS,FLW=G.gn
lp("hn","wall","POINT","Вечер на площади",(-10,-14,14),4200,(1,.72,.48),size=5.);lp("hn","cold","POINT","Вечер холодный",(14,-10,12),2600,(.60,.70,1),size=5.)
B=MB();LP=[(-15,2),(15,2),(-15,-12),(15,-12)]
for x,y in LP:B.cone((x,y,0),(x,y,.7),.60,.46,'3a4a68',k=10);B.cone((x,y,.5),(x,y,10.2),.24,.18,'3a4a68',k=9);B.box((x,y,10.8),(1.0,1.0,1.3),'ffe7a8',b=.12,m=1);B.cone((x,y,11.4),(x,y,12.1),.9,.06,'3a4a68',k=4)
put("lampn",obj(B,"Вечерние фонари"));[lp("lampn","l","POINT","Фонарь площади",(x,y-1.4,10.0),900,(1,.80,.50),size=.8) for x,y in LP]
# табло счёта
B=MB();x,y=-12.6,17.0;[B.cone((x+sx*5.0,y+.2,0),(x+sx*5.0,y+.2,17.6),.30,.26,'8a5a34',k=10) for sx in(-1,1)];B.box((x,y,14.6),(12.4,.6,6.4),'2a3350',b=.14);B.box((x,y-.32,13.6),(11.2,.12,2.9),'141a30');B.box((x,y-.34,16.55),(11.2,.10,1.5),'c8303a',b=.05);put("board",obj(B,"Табло"),text("ДОСЧИТАЛ ДО",(x,y-.44,16.55),.92,'fff6e0',ex=.02))
for k,t_,c in(("n0","000 003",'9ff4a0'),("n1","999 871",'ffe14a'),("n2","999 990",'ff9a4a'),("n3","1 000 000",'ff5a5a')):put(k,text(t_,(x,y-.44,13.55),2.1 if k!="n3" else 1.72,c,ex=.02,emit=1.1))
B=MB();[(B.box((x-4.9+1.63*i,y-.46,13.6),(1.45,.10,2.6),'1c2444',b=.05)) for i in range(0)];CDG=[]
for i in range(6):
    xx=x-4.55+1.45*i+(.9 if i>2 else 0);L=[text(str(d_),(0,0,-2.6*d_),2.1,'ff9a4a',"Реквизит",ex=.02,emit=1.1) for d_ in range(0)];CDG.append(L)
lp("flt","f","POINT","Свет на морду",(9.5,24.6,19.5),3000,(1,.95,.86),size=3.);lp("flt","f","POINT","Свет на морду снизу",(-4,24.8,13),1300,(1,.88,.74),size=3.)
# бельё между рогами
V_=np.array([v.co[:] for v in OS.data.vertices]);tip=V_[np.argmax(V_[:,2])];hx_,hz_=abs(float(tip[0])),float(tip[2]);print("РОГА",round(hx_,2),round(hz_,2));B=MB();n=16;P=[(-hx_+2*hx_*i/n,.12,hz_+1.02-.34*4*(i/n)*(1-i/n)) for i in range(n+1)];[B.cone((sx*hx_,.0,hz_-.4),(sx*hx_,.12,hz_+1.10),.05,.04,'c89a5a',k=7) for sx in(-1,1)];[B.cone(a,b,.022,.022,'fff6e6',k=5) for a,b in zip(P,P[1:])]
def shirt(B,p,s,c,kind):
    x,y_,z=p
    if kind=="shirt":B.box((x,y_,z-.36*s),(.52*s,.05,.62*s),c,b=.02);[B.box((x+sx*.34*s,y_,z-.20*s),(.24*s,.05,.24*s),c,r=(0,sx*.6,0),b=.02) for sx in(-1,1)]
    if kind=="sock":B.box((x,y_,z-.20*s),(.14*s,.06,.40*s),c,b=.03);B.box((x+.07*s,y_,z-.40*s),(.28*s,.06,.13*s),c,b=.03)
    if kind=="pants":[B.box((x+sx*.13*s,y_,z-.42*s),(.20*s,.06,.62*s),c,b=.02) for sx in(-1,1)];B.box((x,y_,z-.10*s),(.48*s,.06,.20*s),c,b=.02)
    if kind=="dot":B.box((x,y_,z-.26*s),(.62*s,.05,.50*s),c,b=.02);[B.ball((x-.2*s+.2*s*(i%3),y_-.03,z-.14*s-.2*s*(i//3)),(.05*s,.02,.05*s),'e8463c',sub=1) for i in range(6)]
    [B.box((x+sx*.12*s,y_-.02,z+.02),(.035,.05,.10),'ffcf45') for sx in(-1,1)]
for u,c,k,s in((.13,'e8463c',"shirt",.9),(.27,'ffffff',"sock",1.),(.35,'ffffff',"sock",1.),(.50,'fff6e6',"dot",1.05),(.66,'3f8fd8',"pants",1.),(.80,'ffcf45',"sock",1.),(.88,'4fb56a',"shirt",.8)):i=u*n;shirt(B,(-hx_+2*hx_*u,.12,hz_+1.02-.34*4*u*(1-u)),s*.95,c,k)
on_("wash","sch",obj(B,"Бельё на рогах","Реквизит"),"head")
B=MB();T=[(0,1.0,DS["hipz"]-.1),(.3,1.9,DS["hipz"]-.7),(.9,2.7,DS["hipz"]-1.5),(1.8,3.3,.62),(2.9,3.4,.34),(3.7,2.9,.26)];w=(.52,.46,.38,.30,.21,.05)
[B.cone(T[i],T[i+1],w[i],w[i+1],['6a9a58','5f8d4e'][i%2],k=11,sm=True) for i in range(5)];on_("tl1","sch",obj(B,"Хвост короткий","Реквизит"),"hips")
# длинный хвост с рынком: лежит на площади
def crv_(u):
    K=[(.4,12.6,6.4),(4.6,9.8,3.9),(10.6,9.6,2.95),(16.6,7.6,2.35),(18.6,2.4,1.85),(15.4,-1.6,1.35),(11.6,-1.2,.95),(9.6,1.0,.45)];n=len(K)-1;i=min(n-1,int(u*n));f=u*n-i;g=lambda j:Vector(K[max(0,min(n,j))]);a,b,c,d=g(i-1),g(i),g(i+1),g(i+2);return .5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
RAD=lambda u:float(np.interp(u,[0,.12,.3,.5,.7,.88,1],[2.3,2.9,2.8,2.3,1.75,1.05,.25]));B=MB();n,m=60,22;VT=[]
for i in range(n+1):
    u=i/n;c=crv_(u);d=(crv_(min(1,u+.01))-crv_(max(0,u-.01))).normalized();s_=d.cross(Vector((0,0,1))).normalized();up=s_.cross(d);r_=RAD(u);VT.append([tuple(c+s_*(r_*1.08*cos(2*pi*j/m))+up*(r_*sin(2*pi*j/m)*(.96 if sin(2*pi*j/m)<0 else .98))) for j in range(m)])
for i in range(n):
    for j in range(m):B.add([VT[i][j],VT[i][(j+1)%m],VT[i+1][(j+1)%m],VT[i+1][j]],[(0,1,2,3),(3,2,1,0)],'e8e6bc' if 13<j<20 else ['6a9a58','64935a','70a25e'][(i//3)%3],sm=True)
q8=random.Random(8)
for i in range(170):u=q8.uniform(.02,.92);c=crv_(u);a=q8.uniform(.25,pi-.25);r_=RAD(u);d=(crv_(min(1,u+.01))-crv_(max(0,u-.01))).normalized();s_=d.cross(Vector((0,0,1))).normalized();p=c+s_*(r_*1.08*cos(a))+Vector((0,0,r_*sin(a)*.98));k=q8.uniform(.2,.55);B.ball(tuple(p),(k,k,k*.45),q8.choice(['3f7a2e','57984a','74b454']),sub=1,sm=False)
put("tail",obj(B,"Длинный хвост"));U,Dn=people();B=MB();ST_=[(.27,'e8463c'),(.385,'3f8fd8'),(.50,'ffcf45')]
for u,c in ST_:
    p=crv_(u);z=p.z+RAD(u)*.93;x,y=p.x,p.y-.3;B.box((x,y,z+.75),(4.4,1.8,1.5),'a8743c',b=.05);[B.cone((x+sx*2.1,y+sy*.8,z),(x+sx*2.1,y+sy*.8,z+4.6),.09,.09,'fff6e6',k=6) for sx in(-1,1) for sy in(-1,1)]
    for i in range(6):B.box((x-2.2+.44+i*.88,y-.1,z+4.75),(.88,3.0,.22),[c,'fffaf0'][i%2],r=(.16,0,0))
    for i in range(16):B.ball((x-1.9+(i%8)*.54,y-.62+.5*(i//8),z+1.68),(.24,.24,.24),q8.choice(['e8463c','ff8a3a','ffcf45','4fb56a','8a5ac8']),sub=2)
    o=inst(U[int(u*20)%8],(x+.2,y+1.6,z-.1),0,1.,"Толпа","Продавец");put("tail",o)
put("tail",obj(B,"Прилавки"))
for i in range(8):
    x,y=((7.5,9.4,11.6,20.6,22.4,24.0,5.2,26.0)[i],q8.uniform(1.0,3.0) if i<3 else q8.uniform(-4.4,1.0));o=inst((U+Dn)[q8.randrange(len(U+Dn))],(x,y,0),q8.uniform(2.4,3.9),q8.uniform(.92,1.04),"Толпа","Покупатель");put("shop",o)
[EK.setdefault(k,set()) for k in()]
# календарь
B=MB();B.cone((-3.0,8.9,0),(-3.0,8.9,3.2),.18,.16,'8a5a34',k=8);B.box((-3.0,8.8,5.4),(5.0,.26,5.8),'8a5a34',b=.10);put("cal",obj(B,"Доска календаря"))
for i,y_ in enumerate(("1987","1996","2005","2014","2026")):calendar_("cal","год %d"%i,(-3.0,8.6-.10*i,5.4),y_,"ГОД",s=1.28)
CNF=flakes("conf","conf",70,(-16,16,-6,14,-14,14),3,4,.55)
# ================================================================ ваза, столб, куст, тесто
VX,VY,PX_,PY=-9.0,-6.0,7.0,-6.0;B=MB();P=[(1.35,0),(1.75,.5),(2.15,1.7),(2.05,3.0),(1.45,3.9),(1.40,4.3),(1.85,4.7)]
for i,(a,b) in enumerate(zip(P,P[1:])):B.cone((VX,VY,a[1]),(VX,VY,b[1]),a[0],b[0],['3f6fc0','4a7ed0','3f6fc0','ffffff','3f6fc0','4a7ed0'][i],k=36,sm=True)
B.cone((VX,VY,4.55),(VX,VY,4.60),1.70,1.70,'2a3a5a',k=30);[B.ball((VX+2.16*cos(a),VY+2.16*sin(a),2.35),(.26,.12,.26),'ffcf45',sub=2,r=(0,0,a+pi/2)) for a in np.arange(0,6.2,.7)];put("vase",obj(B,"Ваза"));B=MB()
for i in range(11):
    a=i*.62;r_=1.35+.1*(i%2);x,y=VX+r_*cos(a),VY+r_*sin(a);h=q8.uniform(1.0,2.4)
    if sin(a)<-.45:h*=.35
    B.cone((x,y,4.4),(x+.35*cos(a),y+.35*sin(a),4.7+h),.07,.05,'4f9a3a',k=5);c=q8.choice(['ff5a8a','ffcf45','ffffff','ff8a3a']);[B.ball((x+.35*cos(a)+.30*cos(b),y+.35*sin(a)-.05,4.8+h+.30*sin(b)),(.22,.10,.22),c,sub=2) for b in np.arange(0,6.2,1.05)];B.ball((x+.35*cos(a),y+.35*sin(a)-.14,4.8+h),(.17,.10,.17),'a8641c',sub=2)
put("vase",obj(B,"Цветы в вазе"))
B=MB();[B.ball(((-.4+.4*i)*1.0,-.18,NZ+2.62+.1*(i%2)),(.24,.12,.24),c,sub=2) for i,c in enumerate(('ff5a8a','ffcf45','ffffff'))];[B.cone((-.7+.35*i,0,NZ+2.35),(-1.0+.5*i,.1,NZ+3.1),.13,.01,'4f9a3a',k=5) for i in range(5)];on_("vase","mayor",obj(B,"Цветы на цилиндре","Реквизит"),"head")
B=MB();B.cone((PX_,PY,0),(PX_,PY,.5),.62,.50,'3a4a68',k=12);B.cone((PX_,PY,.4),(PX_,PY,11.0),.24,.20,'3a4a68',k=10);B.box((PX_,PY,11.6),(1.1,1.1,1.4),'fff0c0',b=.12);B.cone((PX_,PY,12.3),(PX_,PY,13.0),1.0,.06,'3a4a68',k=4);o=obj(B,"Тонкий столб");put("post",o)
B=MB();x,y=PX_-3.0,4.2;B.cone((x,y,0),(x,y,.8),.80,.60,'3a4a68',k=12);[B.cone((x,y,.6+j*1.5),(x,y,.6+(j+1)*1.5),.44,.44,['ffffff','e8303c'][j%2],k=14) for j in range(16)];B.box((x,y,24.8),(1.5,1.5,1.9),'fff0c0',b=.14);B.cone((x,y,25.8),(x,y,26.8),1.3,.06,'3a4a68',k=4);put("post2",obj(B,"Столб великана"))
B=MB();[B.ball((q8.uniform(-.8,.8),q8.uniform(-.5,.5),NZ+1.5+q8.uniform(-.1,.8)),(q8.uniform(.4,.62),)*3,q8.choice(['55a046','63b04a','7cc458']),sub=1,sm=False) for _ in range(12)];on_("bush","cop",obj(B,"Куст на голове","Реквизит"),"head")
TX,TYY=-15.5,-5.0;put("tbl",inst(me("Стол бабушки",table,7.0,3.2,2.75),(TX,TYY-2.0,0),0,1.,n="Стол"));B=MB();[B.box((TX-3.0+i*1.0,TYY-3.66,2.35),(.98,.06,.8),['e8463c','fff6e6'][i%2]) for i in range(7)];B.ball((TX+2.4,TYY-2.0,3.2),(.62,.62,.52),'fff2d8',sub=3);B.cone((TX-2.5,TYY-2.1,2.75),(TX-2.5,TYY-2.1,3.7),.55,.62,'c8d0dc',k=18);B.cone((TX-2.5,TYY-2.1,3.6),(TX-2.5,TYY-2.1,3.66),.55,.55,'fffaf0',k=18);B.cone((TX+1.0,TYY-2.9,2.95),(TX+3.2,TYY-2.6,2.95),.18,.18,'c89a5a',k=10);[B.box((TX+x,TYY-2.0,2.79),(2.6,1.9,.03),'fffaf0') for x in(0,)];put("tbl",obj(B,"На столе"));B=MB();B.ball((0,0,.42),(1.15,.85,.50),'fff0d0',sub=4);B.ball((.35,-.2,.62),(.5,.4,.32),'fff6e0',sub=3);pr("tbl","тесто",B,(TX,TYY-1.75,2.78));FLR=puffs("flr",10,'fffaf0',.55,"Мука")
# ================================================================ машины
B=None
for n_,c,loc,rz in(("машина 0",'3f8fd8',(-10.5,-6.5,0),8),("машина 1",'e8463c',(.2,-2.2,0),-8),("машина 2",'ffcf45',(11.0,-9.0,0),12)):pr("cars",n_,me("Машина "+c,car,c),loc,rz)
# ================================================================ шкаф
B=MB();w0='6a4630';w1='7a5238'
for i in range(8):B.box((CX-4.2+.6+i*1.03,3.2,6),(1.0,.3,12.6),[w0,w1][i%2])
for sx in(-1,1):[B.box((CX+sx*4.4,-3.2+j*1.6,6),(.3,1.56,12.6),[w1,w0][j%2]) for j in range(5)]
B.box((CX,-.4,.25),(9,7.4,.5),'5a3a26');B.box((CX,1.0,10.4),(9,4.4,.3),'5a3a26');B.ball((CX-2.2,1.6,11.7),(1.2,1.2,1.2),'3f8fd8',sub=3);B.ball((CX-2.5,.7,12.0),(.6,.4,.7),'4fb56a',sub=2);[B.box((CX+1.2+.5*i,1.6,11.4+.1*(i%2)),(.44,1.4,1.7+.2*(i%2)),q8.choice(['e8463c','ffcf45','4fb56a','8a5ac8']),b=.03) for i in range(5)]
B.cone((CX-3.7,2.4,.5),(CX-3.4,2.7,8.8),.12,.12,'c89a5a',k=8);[B.cone((CX-3.7+.09*i-.4,2.3,.5),(CX-3.68,2.4,1.9),.05,.05,'e8c878',k=4) for i in range(9)];B.cone((CX+3.75,2.5,.5),(CX+3.6,2.7,8.4),.12,.12,'a8743c',k=8);B.box((CX+3.75,2.4,.8),(1.3,.5,.4),'c8d0dc',b=.08);B.cone((CX+.1,1.9,.5),(CX+.1,1.9,1.7),.62,.80,'8d95a3',k=18)
for g in range(8):
    x,z=CX+.4+(g%4)*1.0,7.9-(g//4)*1.15;[B.box((x+.15*i,3.02,z),(.055,.03,.75),'f4ead0') for i in range(4)];B.box((x+.22,3.0,z),(.80,.03,.06),'f4ead0',r=(0,.5,0))
B.box((CX+2.4,2.98,5.3),(1.5,.04,1.9),'d8c8a0');put("clo",obj(B,"Шкаф изнутри"),text("1987",(CX+2.4,2.93,5.5),.52,'8a3a2a',ex=.01));lp("clo","clo","POINT","Щель шкафа",(CX-2,-8,8),1500,(1,.84,.60),size=2.5);lp("clo","clo","POINT","Холодная щель",(CX+4,-7,3),620,(.58,.70,1),size=2.);lp("clo","clo","POINT","Фонарик",(CX+.2,-2.6,3.0),240,(1,.88,.62),size=.6)
B=MB();[B.box((CX-.5,-8.6,-.6+i*1.42),(16,.16,.34),'2a1a12',r=(.5,0,0),b=.03) for i in range(12)];B.box((CX,-14,-.4),(60,30,.5),'14100e');put("slat",obj(B,"Щели дверцы"))
B=MB();B.cone((0,0,-.9),(0,0,.1),.13,.12,'a8743c',k=8);[B.cone((0,0,.05),(sx*.42,0,.85),.11,.09,'a8743c',k=8) for sx in(-1,1)];[B.cone((sx*.42,-.02,.82),(sx*.12,.42,.55),.035,.035,'e8463c',k=5) for sx in(-1,1)];B.box((0,.46,.54),(.30,.10,.20),'5a3a22',b=.03);pr("sling","рогатка",B,(CX+2,-1,4),0,1.15)
# ================================================================ лапы сзади
B=MB()
for hx in(-1,1):
    for i in range(4):
        x=hx*(.36+.62*i);z0=.55*abs(i-1.3)*.6;B.cone((x,.0,3.2),(x-hx*.04,-.05,1.1+z0),.30,.29,'6a9a58',k=12,sm=True);B.ball((x-hx*.04,-.05,1.1+z0),(.29,.29,.29),'6a9a58',sub=3);B.cone((x-hx*.04,-.12,1.05+z0),(x-hx*.06,.06,.35+z0),.17,.01,'fff6dc',k=9)
        for j in range(9):B.ball((x+q8.uniform(-.24,.24),.22,1.3+z0+q8.uniform(0,1.8)),(q8.uniform(.08,.15),)*3,q8.choice(['3f7a2e','57984a','74b454']),sub=1,sm=False)
pr("fing","пальцы сзади",B,(0,-18,8),0,.62,shadow=False);TRS=drops("tear",40,'8fdcff',.42)
# ================================================================ планы
def more(q_,x,on,mv):
    f0,n,fr,t=x.f0,x.n,x.fr,x.t;T=q_["t"];nm=q_["name"];S0=q_["set"].split()[0]
    if nm=="На хвосте рынок":on.add("shop")
    if q_.get("pages"):
        for i,a in enumerate(q_["pages"]):w=t-a;k=np.where(w<0,.0001,np.minimum(1,w/.06)*(1+.16*np.exp(-10*np.maximum(w,0))*np.sin(20*w)));mv["год %d"%i]=dict(s=k,ry=np.where(w<0,0,-9*np.exp(-9*np.maximum(w,0))))
    if "conf" in on:flakesanim(CNF,fr,t,T,7.,26.);[key(o,"location",1,[fr[0]],[4.]) for o in CNF]
    if q_.get("flour") or q_.get("dough"):
        on.add("flr")
        if q_.get("dough"):k=np.zeros(n);[k.__iadd__(np.exp(-np.maximum(0,t-z)*9)*np.cos((t-z)*22)*(t>z)) for z in q_["dough"]];mv["тесто"]=dict(sz=1-.42*k,sx=1+.18*k,sy=1+.18*k);puffanim(FLR,fr,t,(TX,TYY-2.0,3.2),q_["dough"][0],.8,1.8,1.6,1.,4,(0,0),q_["dough"][-1]+.10)
        else:mv["тесто"]=dict(sz=1+.12*np.sin(t*20),sx=1-.06*np.sin(t*20));puffanim(FLR,fr,t+3,(TX,TYY-2.0,3.0),-9,1.1,1.2,1.5,.7)
    if q_.get("lift") is not None:H=bpos(x,"sch","hdR",(0,-.2,-.35));u=np.clip((t-.10)/.30,0,1);u=u*u*(3-2*u);mv["машина 1"]=dict(x=.2-.6*u,z=.0+4.6*u,ry=-16*u,rx=10*u+2*np.sin(t*9)*u)
    if q_.get("sling") is not None:on.add("sling");H=bpos(x,"vova","hdL",(0,0,-.3));mv["рогатка"]=dict(at=H+np.array([0,-.35,.35]),ry=8*np.sin(t*5))
    if q_.get("tears"):on.add("tear");H=bpos(x,"sch","head",(0,-1.35,.75));[dropanim(TRS[j*20:(j+1)*20],fr,t+1.,H+np.array([sx*1.7,-.6,0]),1.0,15.,.25,1.,5+j,0.,2.0,1.0,1.0) for j,sx in enumerate((-1,1))]
    if q_.get("fing") is not None:u=np.clip((t-q_["fing"])/.34,0,1);e=1-(1-u)**3;D_=np.array(x.p)-np.array(x.l);D_/=np.linalg.norm(D_,axis=1)[:,None];C_=np.array(x.p)-D_*3.9;wv=np.maximum(0,t-q_["fing"]-.5);mv["пальцы сзади"]=dict(x=C_[:,0],y=C_[:,1],z=C_[:,2]+2.6-1.75*e+.06*np.sin(wv*13)*np.exp(-wv*1.5),rx=-6+0*t)
roll(more);noshadow("Конфетти","Мука","Капля")
save("Town-E23")
