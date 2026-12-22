"""«В этом городе» 16 «Тени»: полдень на площади, тени встают с земли, помост мэра, завод, дом мамы, кухня → Town-E16.blend"""
import sys
sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep16")
from kit import *
from world import *
import models as M,beasts as X_
SH=init("/home/claude/ep16",16);r=random.Random(16);q=random.Random(8)
hv,hn=houses();tree,pine,GRS,FLW=greens();P_up,P_dn=people();DIM=G.E["DIM"]
# ================================================================ тени: те же люди, перекрашенные в цвет тени
BASE=np.array(M.lin('33226a')[:3]);MOUTH=np.array(M.lin('4a1a20')[:3])
def dark(me,eyes=False,k0=.60,k1=1.5):
    a=me.color_attributes["Col"];n=len(a.data);c=np.zeros(n*4,np.float32);a.data.foreach_get("color",c);c=c.reshape(-1,4);L=c[:,:3]@np.array([.2126,.7152,.0722],np.float32);d=c.copy();d[:,:3]=BASE*np.clip(k0+k1*L,0,1.9)[:,None]
    if eyes:
        for m_ in(L>.985,np.abs(c[:,:3]-MOUTH).max(1)<.004):d[m_,:3]=.93
    a.data.foreach_set("color",d.ravel().astype(np.float32));me.update();return me
def shade(w):
    def f(n,c,D):
        arm,obs=M.human(n,c,D,dict(M.SPEC[w],brow='efe8ff',face=dict(lip='fbf8ff',blush='33226a')));dark(obs[0].data);return arm,obs
    return f
WHO=sorted({a["who"] for s_ in SH for a in s_["actors"]});ACT=cast_all({w:shade(w[2:]) for w in WHO if w.startswith("s_")});camera();G.cam.data.clip_end=2600;G.cam.data.clip_start=.3;sky(("day","dawn"))
G.beat=dict(dead=(60/123.4,.244),crank=(60/139.8,.177),moon=(60/116.6,.335))
PAR={}
for w,(arm,obs) in ACT.items():
    e=empty("Плоскость "+w,col="Актёры");arm.parent=e;PAR[w]=e
    for o in obs:o.visible_shadow=False
# ================================================================ площадь
GRC=['dcb67c','d2a96e','e2bf88','cba065','d8b075','e6c692']
def tiles(B,x0,x1,y0,y1,s=4.,z=0.):
    for i in range(int((x1-x0)/s)):
        for j in range(int((y1-y0)/s)):B.box((x0+(i+.5)*s,y0+(j+.5)*s,z-.15),(s-.10,s-.10,.42),q.choice(GRC),b=.05)
B=MB();N=60;B.add([(900*cos(2*pi*i/N),900*sin(2*pi*i/N),-.16) for i in range(N)],[tuple(range(N))],'86b052');B.box((0,-14,-.12),(268,106,.2),'a88456');tiles(B,-132,132,-64,28);put("up",obj(B,"Площадь"))
for i in range(35):
    x=-134+i*9.6
    if abs(x-TX)<9 or abs(x-WX)<17 or abs(x-MX)<3:continue
    put("town",inst(hv[(i*3+1)%6],(x,30,0),0,1.12,n="Дом"))
for i in range(24):put("town",inst(hv[(i*5+2)%6],(-150+i*15.8,48,0),0,1.6,n="Дом"))
for i in range(6):put("town",inst(hv[i*2%6],(-146,-40+i*13,0),.5*pi,1.25,n="Дом"))
for i in range(26):
    x=q.choice([-1,1])*q.uniform(26,128);y=q.uniform(17,23)
    if abs(x-WX)<20 or abs(x-PX)<12:continue
    put("town",inst(tree if i%3 else pine,(x,y,0),i,q.uniform(1.1,1.6),n="Дерево"))
B=MB();LMP=[(x,18.) for x in(-122,-50,-24,24,50,98,122)]
for x,y in LMP:B.cone((x,y,0),(x,y,.6),.55,.45,'3f5f5a',k=10);B.cone((x,y,.4),(x,y,8.8),.20,.15,'3f5f5a',k=8);B.cone((x,y,9.95),(x,y,10.6),.75,.06,'3f5f5a',k=4);B.box((x,y,9.4),(.8,.8,1.1),'fff6dc',b=.1)
for x in(-15,15):                                                          # клумбы по бокам
    B.cone((x*2.2,14,0),(x*2.2,14,.8),3.2,3.0,'d8c8a8',k=20);B.cone((x*2.2,14,.75),(x*2.2,14,.95),2.8,2.7,'6a4a34',k=20)
put("town",obj(B,"Фонари и клумбы"))
for x in(-33,33):
    for i in range(22):a=q.uniform(0,2*pi);d_=q.uniform(0,2.4);put("town",inst(FLW[i%4],(x+d_*cos(a),14+d_*sin(a),.9),0,q.uniform(.8,1.2),n="Цветок"))
for p0,p1 in(((-50,18,14),(-24,18,14)),((24,18,14),(50,18,14))):garland("town",p0,p1,2.6,23,1.3)
# башня: часы на полдень, сверху колокол
B=MB();W1,W2='f0b68a','e8a878';B.box((TX,TY+4,16),(13,10,32),W2,b=.1);B.box((TX,TY+3.6,1.2),(14,11,2.4),'b08a80',b=.1);B.box((TX,TY+3.6,24),(14,11,.7),'fff6e2',b=.1);B.box((TX,TY+3.6,37),(14.4,11.4,.9),'fff6e2',b=.1);B.box((TX,TY+4,30.5),(12.6,9.6,13),W1,b=.1)
for sx in(-1,1):
    for sy in(-1,1):B.box((TX+sx*4.8,TY+4+sy*3.6,42.4),(1.5,1.5,10),W1,b=.08)
B.box((TX,TY+4,47.6),(12.6,9.8,1.0),'fff6e2',b=.1);B.cone((TX,TY+4,48),(TX,TY+4,58),9.2,.2,'d85a48',k=4);B.cone((TX,TY+4,58),(TX,TY+4,62),.25,.1,'ffcf45',k=6);B.ball((TX,TY+4,62),(.8,.8,.8),'ffcf45',sub=2);B.box((TX,TY+4,46.6),(9,.7,.8),'8a5a34',b=.05)
for z in(8,15):
    for x in(-3.6,0,3.6):B.box((TX+x,TY-1.05,z),(1.9,.2,3.2),'fff6e2',b=.03);B.box((TX+x,TY-1.16,z),(1.5,.16,2.7),'8fd0ea')
B.box((TX,TY-1.1,2.8),(4.2,.4,5.6),'8a4a34',b=.06);put("town",obj(B,"Башня"));CZ,CR,CY=30.6,5.3,TY-1.0;B=MB();B.cone((TX,CY+.2,CZ),(TX,CY-.5,CZ),CR*1.10,CR*1.06,'c98a1e',k=48);[B.cone((TX+CR*1.02*cos(2*pi*i/48),CY-.55,CZ+CR*1.02*sin(2*pi*i/48)),(TX+CR*1.02*cos(2*pi*(i+1)/48),CY-.55,CZ+CR*1.02*sin(2*pi*(i+1)/48)),.30,.30,'ffcf45',k=8,sm=True) for i in range(48)];B.cone((TX,CY-.42,CZ),(TX,CY-.62,CZ),CR*.98,CR*.98,'fffaf0',k=48)
for i in range(12):a=pi/2-2*pi*i/12;k=1.35 if i%3==0 else .8;B.box((TX+CR*.82*cos(a),CY-.70,CZ+CR*.82*sin(a)),(.34*k,.12,.80*k),'c9302a' if i==0 else '2a2f45',r=(0,pi/2-a,0))
for L,wd,c_,a in((.52,.13,'2a2f45',.02),(.80,.085,'c9302a',-.02)):B.box((TX+sin(a)*CR*L/2,CY-.86,CZ+CR*L/2-.2),(CR*wd,.16,CR*L),c_,b=.03,r=(0,a,0))
B.cone((TX,CY-.7,CZ),(TX,CY-1.0,CZ),CR*.09,CR*.09,'2a2f45',k=16);put("town",obj(B,"Часы на двенадцать"));BEL=empty("Колокол",(TX,TY+4,46.4));B=MB();B.cone((0,0,-.3),(0,0,-1.2),.35,.5,'c98a1e',k=10);PF=[(1.1,-1.2),(1.7,-2.0),(1.95,-3.4),(2.3,-4.6),(3.0,-5.4),(3.1,-5.8)]
[B.cone((0,0,PF[i][1]),(0,0,PF[i+1][1]),PF[i][0],PF[i+1][0],'ffcf45' if i!=3 else 'e8b030',k=26,sm=True) for i in range(5)];B.cone((0,0,-3),(0,0,-6.4),.22,.22,'8a5a1e',k=8);B.ball((0,0,-6.4),(.62,.62,.62),'8a5a1e',sub=2);o=obj(B,"Колокол башни");o.parent=BEL;put("town",o)
put("town",text("ПОЛДЕНЬ",(TX,CY-.35,22.0),1.7,'8a3a2a',ex=.05));clouds(26,(0,40),(300,460),(70,190),(8,16))
for o in bpy.data.objects:
    if o.name.startswith("Облако"):put("sky",o)
# ================================================================ помост мэра
B=MB()
for w_,k in((7.6,"pod"),(15.0,"podw")):
    B=MB();B.box((PX,PY+2.4,1.2),(w_*2 if k=="podw" else w_*2,8.4,2.4),'c8434c',b=.08);B.box((PX,PY+2.4,2.36),(w_*2+.6,9.0,.24),'8a5630',b=.05);[B.box((PX-w_+.9+i*1.8,PY-1.86,1.1),(1.0,.12,1.7),'ffcf45',b=.04) for i in range(int(w_*2/1.8))]
    for sx in(-1,1):B.box((PX+sx*(w_+.9),PY+1,.6),(1.6,4,1.2),'b0784a',b=.06)
    put("pod" if k=="pod" else "podw",obj(B,"Помост "+k))
B=MB();[B.cone((PX+sx*8.6,PY+7.6,0),(PX+sx*8.6,PY+7.6,17.4),.34,.30,'8a5630',k=10) for sx in(-1,1)];[B.ball((PX+sx*8.6,PY+7.6,17.6),(.62,.62,.62),'ffcf45',sub=2) for sx in(-1,1)];B.box((PX,PY+7.4,13.6),(17.0,.24,5.6),'c8242e',b=.06);[B.box((PX,PY+7.24,13.6+sz*2.5),(16.6,.10,.22),'ffcf45') for sz in(-1,1)]
put("podb",obj(B,"Плакат мэра"),text("III СРОК",(PX,PY+7.2,14.2),2.9,'fff6dc',ex=.05),text("ХОЧУ ЕЩЁ",(PX,PY+7.2,11.7),1.0,'ffcf45',ex=.03) if False else text("ОПЯТЬ МЭР",(PX,PY+7.2,11.75),1.05,'ffcf45',ex=.03));B=MB();x,y=PX-2.0,PY-1.0
B.cone((x,y,2.4),(x,y,2.7),.8,.7,'2a2f45',k=16);B.cone((x,y,2.6),(x,y,5.9),.09,.09,'c4ccd6',k=8);B.cone((x,y,5.9),(x+.55,y+.35,6.5),.07,.07,'c4ccd6',k=8);B.ball((x+.62,y+.40,6.6),(.30,.30,.34),'2a2f45',sub=2);put("mic",obj(B,"Микрофон"))
for sx in(-1,1):put("podb",*[inst(FLW[i%4],(PX+sx*(9.4+q.uniform(-.8,.8)),PY-1.2+q.uniform(-.8,.8),0),0,1.2,n="Цветок") for i in range(9)])
# ================================================================ завод и доска почёта
B=MB();x,y=WX-4,18.
B.box((x,y+4,6),(30,12,12),'c86a4e',b=.08);B.box((x,y-2.2,.9),(30.4,.6,1.8),'8a4a3a');[B.box((x-12+i*6,y-2.1,7.4),(3.8,.24,4.4),'fff0d8',b=.04) for i in range(5) if i!=2];[B.box((x-12+i*6,y-2.25,7.4),(3.2,.16,3.8),'8fd0ea') for i in range(5) if i!=2]
for i in range(5):
    x0=x-15+i*6;B.add([(x0,y-2,12),(x0+6,y-2,12),(x0+6,y-2,15.4),(x0,y+10,12),(x0+6,y+10,12),(x0+6,y+10,15.4)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],'9a5040')
for dx,h in((-9,26),(-4.6,22)):
    B.cone((x+dx,y+6,10),(x+dx,y+6,h),1.7,1.3,'d8806a',k=18,sm=True);[B.cone((x+dx,y+6,h-1-j*3.2),(x+dx,y+6,h-2.2-j*3.2),1.42+.05*j,1.46+.05*j,'fff0d8',k=18) for j in range(2)]
    for j in range(4):B.ball((x+dx+1.2+j*2.0,y+6,h+1.6+j*1.5),(1.5+.45*j,1.4,1.2+.35*j),'ffffff',sub=3)
B.box((x,y-2.3,3.6),(7.2,.3,7.2),'fff0d8',b=.05);B.box((x,y-2.5,3.4),(6.2,.2,6.6),'3a4a6a');[B.box((x-2.6+i*1.3,y-2.65,3.4),(.16,.12,6.6),'5f7aa0') for i in range(5)];B.box((x,y-2.6,9.4),(8.2,.5,2.2),'2a2f45',b=.08);put("wrk",obj(B,"Завод"),text("ЗАВОД",(x,y-2.95,9.4),1.75,'ffcf45',ex=.04))
B=MB();x,y=WX+13.4,WY+1.4;[B.cone((x+sx*5.0,y,0),(x+sx*5.0,y,11.6),.26,.24,'8a5630',k=10) for sx in(-1,1)];B.box((x,y-.1,7.6),(10.6,.5,7.0),'2f7f5a',b=.1);B.box((x,y-.40,7.6),(9.9,.14,6.3),'3a946a',b=.05);B.box((x,y-.55,6.7),(3.9,.16,4.1),'ffcf45',b=.05);B.box((x,y-.66,6.7),(3.4,.10,3.6),'bfe3f2')
[B.box((x+sx*3.5,y-.56,z),(1.9,.12,1.9),'ffffff',b=.04) for sx in(-1,1) for z in(7.8,5.5)];[B.box((x+sx*3.5,y-.64,z),(1.5,.08,1.5),q.choice(['ffd8a8','ffe8c0'])) for sx in(-1,1) for z in(7.8,5.5)]
put("medal",obj(B,"Доска почёта"),text("ЛУЧШИЙ РАБОТНИК",(x,y-.62,9.95),.92,'fff6dc',ex=.03));B=MB();S='33226a';B.box((x,y-.74,5.5),(2.3,.06,1.2),S,b=.03);B.box((x,y-.76,6.9),(1.35,.06,1.3),S,b=.10);B.box((x,y-.77,7.42),(1.5,.05,.22),'52389a');[B.ball((x+sx*.30,y-.82,6.98),(.17,.03,.20),'ffffff',sub=2) for sx in(-1,1)];[B.ball((x+sx*.30,y-.85,6.96),(.08,.02,.11),'17131c',sub=1) for sx in(-1,1)];B.box((x,y-.80,6.52),(.52,.04,.10),'ffffff',b=.03);X_.star5(B,(x+1.75,y-.95,5.2),.62,'ffcf45','c98a1e',.12);put("medal",obj(B,"Портрет тени"))
# ================================================================ дом мамы
B=MB();B.box((MX,-8,-.02),(46,46,.16),'74a848');[B.box((MX+q.uniform(-.2,.2),MY-6-i*1.9,.08),(2.8+q.uniform(-.3,.3),1.5,.18),'cdb48c',r=(0,0,q.uniform(-.1,.1)),b=.06) for i in range(13)]
hx,hy=MX,MY+3.4;B.box((hx,hy+1.2,6),(17,9,12),'f6cf7a',b=.06);B.box((hx,hy+1.2,.7),(17.4,9.4,1.4),'c98a6a',b=.06);[B.box((hx+sx*5.1,hy+1.2,14.0),(12.2,10.6,.5),'d85a48',r=(0,sx*.62,0),b=.05) for sx in(-1,1)]
for i in range(6):B.box((hx,hy-3.1,12.3+i*1.05),(16.4-2.75*(i+.35),.5,1.1),'f6cf7a')
for sx in(-1,1):B.box((hx+sx*5.4,hy-3.36,6.6),(4.0,.2,4.2),'ffffff',b=.04);B.box((hx+sx*5.4,hy-3.5,6.6),(3.4,.16,3.6),'9fdcf4');B.box((hx+sx*5.4,hy-3.6,6.6),(.14,.1,3.6),'ffffff');B.box((hx+sx*5.4,hy-3.6,6.8),(3.4,.1,.14),'ffffff');B.box((hx+sx*5.4,hy-3.9,4.1),(4.0,.9,.8),'a8603c',b=.05);[B.ball((hx+sx*5.4-1.5+.5*j,hy-4.0,4.75),(.30,.30,.30),['ff6f9a','ffcf45','ffffff'][j%3],sub=2) for j in range(7)]
B.box((hx,hy-3.40,4.6),(5.2,.3,8.0),'ffffff',b=.05);B.box((hx,hy-3.52,4.4),(4.4,.2,7.2),'ffdf9a');B.box((hx,hy-3.62,4.0),(4.4,.06,6.4),'ffe9b4',m=1);B.box((hx-3.3,hy-4.9,4.3),(.24,3.0,7.0),'3f8f84',r=(0,0,.25),b=.04);B.ball((hx-3.4,hy-6.1,4.2),(.2,.2,.2),'ffcf45',sub=2)
B.box((hx+.4,hy-5.6,.3),(7.4,4.6,.6),'cfc2ae',b=.05);B.box((hx+.4,hy-5.6,9.9),(8.4,4.8,.4),'d85a48',r=(.14,0,0),b=.05);[B.cone((hx+.4+sx*3.7,hy-7.6,.5),(hx+.4+sx*3.7,hy-7.6,9.6),.20,.20,'ffffff',k=8) for sx in(-1,1)]
for sx in(-1,1):
    for i in range(9):x=hx+sx*(4.6+i*1.7);B.box((x,hy-15.4,1.3),(.9,.22,2.6),'ffffff',b=.05);B.box((x,hy-15.4,2.75),(.64,.22,.64),'ffffff',r=(0,pi/4,0))
    B.box((hx+sx*11.4,hy-15.25,.9),(15,.16,.3),'ffffff');B.box((hx+sx*11.4,hy-15.25,2.0),(15,.16,.3),'ffffff')
put("home",obj(B,"Дом мамы"));[put("home",inst(FLW[i%4],(hx+q.choice([-1,1])*q.uniform(4.6,16),hy-q.uniform(5.5,13.5),.05),0,q.uniform(.9,1.3),n="Цветок")) for i in range(34)];put("home",inst(tree,(hx+15,hy-1,0),1,2.0,n="Дерево"),inst(tree,(hx-14.5,hy+1,0),4,1.8,n="Дерево"));lamp("home","POINT","Свет из двери",(hx,hy-5.0,5.0),420,(1,.80,.50),size=1.6)
# ================================================================ кухня
B=room(KX_,0,wall='f7e2b2',side='eecf98',dot='f2c98a',gable=False,h=12,beam='e8c890',rug=('3f8f8a','fff3da','3f8f8a','fff3da'),rugc=(0,1.0))
B.box((KX_,1.0,2.55),(10.4,3.8,.32),'c98a48',b=.08);[B.box((KX_+sx*4.7,1.0+sy*1.5,1.2),(.45,.45,2.5),'8a5630') for sx in(-1,1) for sy in(-1,1)]
B.box((KX_-4.4,3.1,1.0),(1.8,1.7,.3),'d8806a',b=.08);[B.box((KX_-4.4+sx*.7,3.1+sy*.6,.45),(.2,.2,.9),'8a5630') for sx in(-1,1) for sy in(-1,1)]
B.box((KX_-6.2,7.3,3.2),(3.8,1.8,6.4),'9fdcf4',b=.12);B.box((KX_-6.2,6.3,4.6),(3.5,.14,3.2),'bfe8f8',b=.06);B.box((KX_-6.2,6.3,1.6),(3.5,.14,2.6),'bfe8f8',b=.06);B.box((KX_-4.9,6.15,4.4),(.16,.2,1.2),'8d95a3');B.box((KX_-7,6.18,5.1),(.6,.06,.7),'ffcf45',r=(0,.1,0))
B.box((KX_-1.7,7.85,7.0),(4.6,.2,4.2),'ffffff',b=.05);B.box((KX_-1.7,7.74,7.0),(4.0,.16,3.6),'9fdcf4');B.box((KX_-1.7,7.62,7.0),(.14,.1,3.6),'ffffff');B.box((KX_-1.7,7.62,7.2),(4.0,.1,.14),'ffffff');[B.box((KX_-1.7+sx*2.5,7.6,7.0),(1.0,.3,4.8),'e8604a',b=.1) for sx in(-1,1)];B.box((KX_-1.7,7.55,9.4),(6.4,.4,.7),'e8604a',b=.1)
B.box((KX_+7.6,6.4,9.0),(1.6,3.6,3.0),'e8a860',b=.08);B.box((KX_+7.3,6.0,1.5),(2.4,4.4,3.0),'e8a860',b=.08);B.box((KX_+7.3,6.0,3.1),(2.6,4.6,.24),'fff6e2',b=.05);B.cone((KX_+7.2,5.6,3.2),(KX_+7.2,5.6,4.2),.75,.80,'e8463c',k=20);B.cone((KX_+7.2,5.6,4.2),(KX_+7.2,5.6,4.35),.84,.80,'c8343c',k=20)
B.cone((KX_,1,12),(KX_,1,10.0),.06,.06,'5a3a24',k=6);B.cone((KX_,1,10.0),(KX_,1,8.9),.35,1.5,'e8604a',k=24,sm=True);B.ball((KX_,1,8.95),(.5,.5,.4),'fff2c0',sub=2,m=1)
for x,c in((-3.4,'ff8a5a'),(3.7,'7ac88a')):B.cone((KX_+x,.6,2.7),(KX_+x,.6,3.5),.34,.40,c,k=16)
B.cone((KX_+.2,1.9,2.72),(KX_+.2,1.9,2.90),.9,1.1,'e8a860',k=20);[B.ball((KX_+.2+.45*cos(a),1.9+.4*sin(a),3.15),(.42,.30,.28),'e0a050',sub=2) for a in(0,1.3,2.6,3.9,5.2)]
put("kit",obj(B,"Кухня"));PLT=[]
for i in range(3):
    e=empty("Тарелка",(KX_+(-3.6,-1.6,1.5)[i],(.4,.5,.6)[i],2.72));B=MB();B.cone((0,0,0),(0,0,.12),.55,.92,'ffffff',k=28,sm=True);B.cone((0,0,.10),(0,0,.14),.95,.92,'5fa8e8',k=28);B.ball((-.15,.05,.30),(.50,.42,.26),'f4e2a0',sub=3);B.ball((.38,-.18,.30),(.28,.24,.20),'b8683c',sub=2);B.ball((.30,.28,.28),(.20,.20,.18),'5fae4a',sub=2);B.box((1.15,0,.06),(.10,.9,.04),'c4ccd6');o=obj(B,"Ужин","Реквизит");o.parent=e;PLT.append(e);put(("kit","kit","kit2")[i],o)
lamp("kit","POINT","Лампа",(KX_,-.6,8.0),1500,(1,.84,.58),size=1.2);lamp("kit","POINT","Свет кухни",(KX_+3,-16,9),5200,(1,.90,.74),size=5.);lamp("kit","POINT","Свет окна",(KX_-3,5.6,8),260,(.72,.86,1),size=2.)
# ================================================================ стена для последних планов
B=MB();B.box((0,-5.2,6.6),(40,1.5,13.2),'f4d9a4',b=.08);B.box((0,-5.2,13.4),(41,2.0,.7),'d85a48',b=.08);B.box((0,-5.2,.35),(40,1.52,.7),'dcb27c')
for i in range(64):
    x=q.uniform(-18,18);z=q.uniform(2,12)
    if 0<x<5.6 and z<8.5:continue
    B.box((x,-5.97,z),(1.5,.08,.62),q.choice(['e8bf86','ecc994','e0b27a']),b=.03)
put("wall",obj(B,"Стена"));put("wall",text("ТАНЦЫ В ПОЛДЕНЬ",(-7.4,-6.0,9.2),1.0,'c8434c',ex=.02))
# ================================================================ толпа и её тени
NP=noshadow;HOPC=empty("Толпа прыгает");HOPS=empty("Тени прыгают");DN_=[dark(m.copy()) for m in P_dn];UP_=[dark(m.copy(),True) for m in P_up+P_dn[:4]];UD_=[dark(m.copy(),True) for m in P_dn];SHD=[]
def crr(k,me,N,box,look,ex,seed,b,md,par=None,sh=True):
    """люди + их тени: k_lie лежат, k_up стоят рядом, k_rise — встают"""
    n0=len(GR.get(k,[]));P=crowd(k,me,N,box,look,b,seed,ex=ex,md=md);L=GR[k][n0:]
    for o in L:
        o.visible_shadow=False
        if par:o.parent=par
    qs=random.Random(seed*3)
    for (x,y),o in zip(P,L):
        i=qs.randrange(8);a=inst(DN_[i],(x,y,.06),0,1.,"Толпа","Тень лежит");a.rotation_euler=(-pi/2,0,rad(SDR));a.scale=(1,.10,.74);a.visible_shadow=False;put(k+"_lie",a);lk=o.rotation_euler[2]
        a=inst(UP_[qs.randrange(len(UP_))],(x+1.9,y+1.4,0),lk,1.,"Толпа","Тень стоит");a.scale=(1,.12,1);a.visible_shadow=False;a.parent=HOPS;put(k+"_up",a)
        a=inst(UD_[i],(x,y,.06),0,1.,"Толпа","Тень встаёт");a.rotation_mode='XYZ';a.visible_shadow=False;a["h"]=(x,y,lk,qs.random());put(k+"_rise",a)
rad=math.radians;exM=lambda x,y:(abs(x)<13.5 and y<5.5)
crr("cw1",P_dn+P_up[:6],34,(-34,34,-12,15),lambda x,y:(x*.3,-60),exM,3,False,3.4,HOPC);crr("cw1",P_dn+P_up[:6],16,(-15,15,6,16),lambda x,y:(x*.3,-60),lambda x,y:False,5,False,3.4,HOPC)
crr("cp",P_dn+P_up[:8],22,(PX-20,PX+20,PY-13,PY+5),lambda x,y:(PX,PY),lambda x,y:abs(x-PX)<10.5,7,False,3.0,HOPC);crr("cwk",P_dn+P_up[:8],15,(WX-3,WX+32,WY-10,WY+4),lambda x,y:(WX+13.4,WY-6),lambda x,y:WX+4.5<x<WX+20.5,9,False,3.0,HOPC)
# ================================================================ реквизит на актёрах
D_=DIM["human"];HZ=D_["hipz"]+D_["neck"];R0=M.rest(D_)
def on_(o,w,b):bonechild(o,ACT[w][0],b);o.visible_shadow=False;return o
if "s_gena" in ACT:
    B=MB();B.cone((0,.02,HZ+1.02),(0,.02,HZ+1.10),1.02,1.0,'ffcf2e',k=26);B.ball((0,.02,HZ+1.12),(.80,.78,.52),'ffcf2e',sub=3);B.box((0,.02,HZ+1.50),(.24,1.35,.24),'ffe27a',b=.06);B.box((0,-.74,HZ+1.22),(.34,.10,.26),'e8463c',b=.03);put("case",on_(obj(B,"Каска","Реквизит"),"s_gena","head"))
    h=R0["faL"][2]-D_["fa"];x=1.34;B=MB();B.box((x,-.02,h-.80),(.42,1.55,1.05),'a8603c',b=.08);B.box((x,-.02,h-.62),(.46,1.60,.10),'7a4028');[B.box((x+.0,-.02+sy*.5,h-.62),(.50,.16,.24),'ffcf45',b=.03) for sy in(-1,1)];[B.cone((x,-.02+sy*.32,h-.28),(x,-.02+sy*.32,h-.05),.05,.05,'7a4028',k=6) for sy in(-1,1)];B.cone((x,-.34,h-.05),(x,.30,h-.05),.06,.06,'7a4028',k=6);put("case",on_(obj(B,"Портфель","Реквизит"),"s_gena","hdL"))
if "s_gran" in ACT:
    for n_,sx in(("R",-1),("L",1)):
        h=R0["fa"+n_][2]-D_["fa"];x=sx*1.34;B=MB();c=['f0c48a','ff8a5a'][sx>0];B.box((x,-.05,h-1.15),(.85,1.15,1.50),c,b=.08);B.box((x,-.05,h-.46),(.88,1.18,.14),'fff6e2',b=.03);[B.cone((x,-.05+sy*.30,h-.42),(x,-.05+sy*.12,h+.02),.05,.05,'8a5630',k=6) for sy in(-1,1)]
        [B.cone((x+q.uniform(-.25,.25),-.05+q.uniform(-.35,.35),h-.5),(x+q.uniform(-.45,.45),-.05+q.uniform(-.55,.55),h+.40),.10,.02,q.choice(['5fae4a','7cc458']),k=5) for _ in range(6)];B.cone((x-.15,-.35,h-.6),(x-.25,-.62,h+.35),.13,.11,'e0a050',k=8);B.ball((x+.2,.25,h-.30),(.24,.24,.24),'e8463c',sub=2);put("bags",on_(obj(B,"Сумка "+n_,"Реквизит"),"s_gran","hd"+n_))
RD='f0322e'
B=MB();x,z=.49,.50                                                         # шнурок бантиком на левой ноге героя
for sx in(-1,1):
    for i in range(10):a,b=2*pi*i/10,2*pi*(i+1)/10;P=lambda t:(x+sx*(.10+.30*(1-cos(t))),-.80,z+.10*sin(t)+.10*(1-cos(t))*.3);B.cone(P(a),P(b),.055,.055,RD,k=6)
    B.cone((x+sx*.05,-.82,z),(x+sx*.30,-.86,z-.26),.05,.05,RD,k=6);B.cone((x+sx*.30,-.86,z-.26),(x+sx*.72,-.86,.05),.05,.045,RD,k=6)
B.ball((x,-.84,z),(.11,.09,.10),RD,sub=2);[B.box((x,-.60+.2*i,.40+.06*i),(.62,.07,.07),RD,b=.02) for i in range(3)];put("lace",on_(obj(B,"Бантик","Реквизит"),"hero","ftL"));B=MB();B.cone((0,0,0),(0,0,1),.055,.055,RD,k=7);LCE=obj(B,"Нить шнурка","Реквизит");LCE.visible_shadow=False;put("lacep",LCE)
B=MB();y=-.60;c='6a4a30'                                                       # след ботинка: на груди и лице
P_=[(-.42,-1.0),(-.50,-.55),(-.36,-.18),(-.44,.30),(-.48,.75),(-.30,1.12),(0,1.24),(.30,1.12),(.48,.75),(.44,.30),(.36,-.18),(.50,-.55),(.42,-1.0),(0,-1.16)];B.add([(-.02+a_*cos(.16)+b_*sin(.16),y+.035,HZ-1.10+b_*cos(.16)-a_*sin(.16)) for a_,b_ in P_],[tuple(range(len(P_)))],'c99a58')
for z0,k,rr in((HZ-1.15,1.,.16),):
    for i in range(7):w=[.62,.74,.78,.70,.0,.52,.50][i];z=z0+.86-i*.27;(B.box((-.10+.03*i,y,z),(w,.06,.17),c,r=(0,rr,0),b=.03) if w else None)
put("print",on_(obj(B,"След на груди","Реквизит"),"hero","chest"));B=MB()
for i in range(3):B.box((.06+.03*i,-.665,HZ+.98-i*.20),([.44,.52,.50][i],.03,.12),c,r=(0,.16,0),b=.02)
put("print",on_(obj(B,"След на лице","Реквизит"),"hero","head"))
SOL=empty("Подошва",(0,0,0));B=MB();n=40;OL=[]
for i in range(n):a=2*pi*i/n;OL.append((1.35*cos(a)*(1-.20*sin(a)*(1 if sin(a)<0 else 0)-.12*(abs(sin(a))<.35)),3.1*sin(a)))
B.add([(x_,0,z_) for x_,z_ in OL]+[(x_*1.05,1.0,z_*1.04) for x_,z_ in OL],[tuple(range(n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],'f4e2b8')
for i in range(13):z=-2.7+i*.45;w=2.2*(1-(z/3.3)**2)**.5*(.78 if abs(z+.5)<.5 else 1);[B.box((sx*w*.24,-.10,z),(w*.42,.26,.24),'c8743a',r=(0,sx*.35,0),b=.04) for sx in(-1,1)]
o=obj(B,"Подошва ботинка","Реквизит");o.parent=SOL;o.visible_shadow=False;put("sole",o)
# вспышка обмена
BST=empty("Вспышка",(0,0,0))
def burst(R_,k,c,n=13):
    B=MB();v=[(0,0,0)]+[((R_ if i%2==0 else R_*k)*(1+.2*sin(i*2.7))*sin(pi*i/n),0,(R_ if i%2==0 else R_*k)*(1+.2*sin(i*2.7))*cos(pi*i/n)) for i in range(2*n)];B.add(v,[(0,i+1,(i+1)%(2*n)+1) for i in range(2*n)],c,m=1);return B
for R_,k,c,y in((1.,.50,'ff9a2e',0),(.76,.52,'ffe27a',-.12),(.48,.55,'ffffff',-.24)):o=obj(burst(R_,k,c),"Звезда вспышки","Реквизит");o.location=(0,y,0);o.parent=BST;o.visible_shadow=False;put("swap",o)
SPK=pixels("swap",[(0,0,0)]*9,.8,16,['ffe27a','ffffff','b49aff','7a5ae0'])
noshadow("Вспышка","Звезда")
SUNR=tuple(Vector((.30,.38,-.875)).to_track_quat('-Z','Y').to_euler())
# ================================================================ планы
def arr(v,n):return np.asarray(v,float) if isinstance(v,(list,np.ndarray)) and len(v)==n else np.full(n,float(v))
def bpos(x,w,b):
    """кость актёра в мире с учётом плоскости-родителя"""
    a=x.pres[w];n=x.n;P=np.array([p[b][0] for p in a["poses"]],float)*a["sc"];L=np.array(a["loc"],float);rz=np.radians(np.array(a["rz"],float));V_=np.stack([L[:,0]+P[:,0]*np.cos(rz)-P[:,1]*np.sin(rz),L[:,1]+P[:,0]*np.sin(rz)+P[:,1]*np.cos(rz),L[:,2]+P[:,2]],1);g=a.get("tag")
    if not g:return V_
    sy,sz=arr(g["sy"],n),arr(g["sz"],n);V_[:,1]*=sy;V_[:,2]*=sz;c,s=np.cos(np.radians(arr(g["rx"],n))),np.sin(np.radians(arr(g["rx"],n)));V_=np.stack([V_[:,0],V_[:,1]*c-V_[:,2]*s,V_[:,1]*s+V_[:,2]*c],1);c,s=np.cos(np.radians(arr(g["rz"],n))),np.sin(np.radians(arr(g["rz"],n)));V_=np.stack([V_[:,0]*c-V_[:,1]*s,V_[:,0]*s+V_[:,1]*c,V_[:,2]],1);return V_+np.stack([arr(g["p"][i],n) for i in range(3)],1)
UPN={"Повторяешь за своей","Танец: полдень","Отстал на полтакта","Вы поменялись","Бабушка перетанцевала","Танец: бабушка","Моя не танцует","Мне повезло","Вспомнил полдень","Танец: тень мэра","Тень мэра правит","Никто не заметил"}
def hook(q,x):
    f0,n,fr,u,t=x.f0,x.n,x.fr,x.u,x.t;D=q["dur"];nm=q["name"];g=lambda k,d=None:q.get(k) if q.get(k) is not None else d;on=set();st=q["set"]
    if st=="sq":on|={"up","town","sky"}
    if st=="kit":on|={"kit"}|({"kit2"} if g("kit")==2 else set())
    # плоские люди и тени
    for w,e in PAR.items():
        a=x.pres.get(w)
        if not a:continue
        tg=a.get("tag")
        if not tg:
            for i in range(3):key(e,"location",i,[f0],0.);key(e,"rotation_euler",i,[f0],0.);key(e,"scale",i,[f0],1.)
            continue
        for i in range(3):key(e,"location",i,fr,arr(tg["p"][i],n))
        key(e,"rotation_euler",0,fr,np.radians(arr(tg["rx"],n)));key(e,"rotation_euler",1,[f0],0.);key(e,"rotation_euler",2,fr,np.radians(arr(tg["rz"],n)));key(e,"scale",0,[f0],1.);key(e,"scale",1,fr,arr(tg["sy"],n));key(e,"scale",2,fr,arr(tg["sz"],n))
        ey=arr(tg.get("eyes",1.),n)>.5;fc=[ACT[w][1][1]];last=None
        for i in range(n):
            if ey[i]!=last:vis(fc,f0+i,bool(ey[i]));last=ey[i]
    # толпа
    c=g("crowd");k={1:"cw1","up":"cw1","wrk":"cwk","pod":"cp"}.get(c)
    if k:on|={k};on|={k+("_rise" if g("rise") else "_up" if c=="up" or nm in UPN else "_lie")}
    J=1.1*np.abs(np.sin(pi*t/(2*60/123.4/2)*1.0)) if g("jumps") else 0*t
    if g("jumps") and q.get("dance"):Pb,ph=G.beat[q["dance"][0]];J=1.0*np.abs(np.sin(pi*((t+q["dance"][1]-ph)/Pb)))
    key(HOPC,"location",2,fr,J);key(HOPS,"location",2,fr,np.roll(J,2) if g("jumps") else J)
    if g("rise"):
        t0,t1=g("rise")
        for o in GR[k+"_rise"]:
            X0,Y0,lk,ph=o["h"];w=(t-t0-(t1-t0)*ph)/.42;z=np.clip(w,0,1);v=np.where(w<=0,0,np.where(w>=1.6,1.,1-np.cos(np.clip(w,0,1.6)*pi*1.25)*np.exp(-3.2*np.clip(w,0,1.6))));m=1-(1-z)**2.2
            key3(o,"location",fr,np.stack([X0+1.9*m,Y0+1.4*m,.06*(1-m)],1));key(o,"rotation_euler",0,fr,-pi/2*(1-v));key(o,"rotation_euler",2,fr,rad(SDR)*(1-m)+lk*m);key(o,"scale",0,[f0],1.);key(o,"scale",1,[f0],.11);key(o,"scale",2,fr,.74+.26*m)
    # сцены
    if g("pod"):on|={"podw" if g("podw") else "podw","podb"}|({"mic"} if not g("podw") else set())
    if nm=="Никто не заметил":on|={"podw","podb","mic"}
    if abs(x.p[0][0]-WX)<34:on|={"wrk","medal"}
    if g("door"):on|={"home"}
    for k_ in("case","bags","print","sole","wall"):
        if g(k_):on|={k_}
    if g("lace") is not None:on|={"lace"}|({"lacep"} if q["lace"][0]>0 else set())
    if g("swap") is not None:on|={"swap"}
    for k_ in GR:vis(GR[k_],f0,k_ in on)
    # колокол
    key(BEL,"rotation_euler",1,fr,.62*np.sin(t*2*pi/1.05) if g("bell") else 0.)
    # вспышка: кто-то с кем-то поменялся
    if g("swap") is not None:
        w=t-g("swap");p=g("swp",(0,-10,3));k_=6.6 if g("flash2") else 5.2;s_=np.where((w>=-.034)&(w<.36),k_*np.clip((w+.05)/.07,0,1)*np.clip(1-w/.36,0,1)**.8,.0001);key3(BST,"location",fr,np.tile((p[0],p[1]-3.6,p[2]+.4),(n,1)));[key(BST,"scale",i,fr,s_) for i in range(3)];key(BST,"rotation_euler",1,fr,w*2.4)
        for o in SPK:o["h"]=[p[0],p[1]-1.5,p[2]]
        pixanim(SPK,fr,t,[g("swap")+.01*(i%5) for i in range(len(SPK))],3.0,.50,1.6,11)
    else:
        for i in range(3):key(BST,"scale",i,[f0],.0001)
    # шнурок в руке тени
    if "lacep" in on:
        H_=bpos(x,"s_hero","hdR");F_=bpos(x,"hero","ftL");A0=np.stack([F_[:,0]+.35,F_[:,1]-.10,0*t+.30],1);pl=np.zeros(n)
        for z in q["lace"]:pl=np.maximum(pl,np.where(t>=z,np.exp(-(t-z)*7),0))
        Bp=np.where((t>=.45)[:,None],H_+np.array([0,-.35,-.25]),A0+np.array([1.0,0,-.2]));d_=Bp-A0;L_=np.linalg.norm(d_,axis=1);key3(LCE,"location",fr,A0);key(LCE,"rotation_euler",0,fr,0*t);key(LCE,"rotation_euler",1,fr,np.arctan2(np.hypot(d_[:,0],d_[:,1]),d_[:,2]));key(LCE,"rotation_euler",2,fr,np.arctan2(d_[:,1],d_[:,0]));key(LCE,"scale",2,fr,L_)
    # подошва накрывает камеру
    if g("sole"):
        P=np.asarray(x.p);L=np.asarray(x.l);d_=L-P;d_=d_/np.linalg.norm(d_,axis=1)[:,None];w=np.clip((t-(D-.42))/.40,0,1)**1.6;s_=7.5*(1-w)+.95*w;up=np.array([0,0,1.]);side=np.cross(d_,up);side/=np.linalg.norm(side,axis=1)[:,None];U_=np.cross(side,d_);key3(SOL,"location",fr,P+d_*s_[:,None]+U_*(7.5*(1-w))[:,None])
        E_=[]
        for i in range(n):m_=Matrix((tuple(side[i]),tuple(d_[i]),tuple(U_[i]))).transposed();E_.append((m_.to_euler()[:]))
        E_=np.unwrap(np.array(E_),axis=0);[key(SOL,"rotation_euler",i,fr,E_[:,i]) for i in range(3)];[key(SOL,"scale",i,[f0],.62) for i in range(3)]
    # тарелки
    if g("kit"):
        m=sm((t-g("push",9))/.42);key3(PLT[2],"location",fr,np.stack([KX_-.4+3.2*m,.7+.5*m,2.72+0*t],1)) if g("kit")==2 else None
    if st=="sq" and not q.get("sunrot"):q["sunrot"]=SUNR if not g("mem") else None;q["sunk"]=.86
play(hook)
save("Town-E16",12,.5)
