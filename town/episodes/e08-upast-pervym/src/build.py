"""«В этом городе» 08 «Упасть первым»: город, поделённый белой линией: слева пришельцы, справа монстры; прожекторы над чёрной пустотой → Town-E08.blend"""
import sys
sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep08")
from stage import *
import beasts as X_
from world import *
SH=init("/home/claude/ep08",8);r=random.Random(8);sin,cos=math.sin,math.cos;sm=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1))
GR={}
def put(k,*o):
    for x in o:(GR.setdefault(k,[]).extend(x) if isinstance(x,(list,tuple)) else GR.setdefault(k,[]).append(x))
    return o[0]
def empty(n,loc=(0,0,0)):e=bpy.data.objects.new(n,None);e.location=loc;coll("Город").objects.link(e);return e
# ================================================================ земля: два полукруга и белая линия
RG=178;B=MB();n=96
for i in range(n):
    a,b=2*pi*i/n,2*pi*(i+1)/n;P=[(0,0,0),(RG*cos(a),RG*sin(a),0),(RG*cos(b),RG*sin(b),0)];B.add(P,[(0,1,2)],'17605f' if cos((a+b)/2)<0 else '8a4a22')
    B.add([(RG*cos(a),RG*sin(a),0),(RG*cos(b),RG*sin(b),0),(RG*cos(b)*.96,RG*sin(b)*.96,-14),(RG*cos(a)*.96,RG*sin(a)*.96,-14)],[(0,3,2,1)],'0f4544' if cos((a+b)/2)<0 else '5f3015')
q=random.Random(4)
for i in range(26):          # металлические плиты слева
    for j in range(46):
        x,y=-3.6-i*5.0,-112+j*5.0
        if x*x+y*y>(RG-6)**2:continue
        c=q.choice(['1b6d6a','1f7a75','19656a','237f78']);B.box((x-1.2,y,.03),(4.7,4.7,.05),c)
        if q.random()<.10:B.box((x-1.2,y,.06),(3.2,.22,.02),'3ff0cf',m=1)
for i in range(900):         # растрескавшаяся земля справа
    x,y=q.uniform(2.6,130),q.uniform(-112,112)
    if x*x+y*y>(RG-6)**2:continue
    k=q.uniform(1.4,3.4);B.box((x+k*.3,y,.03),(k,k*q.uniform(.7,1.3),.05+.03*q.random()),q.choice(['9a5628','a8602e','8f4e24','b46a34','7d4320']),r=(0,0,q.uniform(0,3)))
B.box((0,0,.075),(2.2,RG*1.96,.05),'dcd4c0');[B.box((q.uniform(-.8,.8),q.uniform(-120,120),.103),(q.uniform(.2,.6),q.uniform(.4,1.6),.01),q.choice(['d8d0bc','c9c0aa'])) for _ in range(90)]
put("line",obj(B,"Земля"))
# ================================================================ сторона пришельцев
B=MB()
for i in range(20):
    x,y=-46-(i%5)*21+q.uniform(-4,4),-62+(i//5)*46+q.uniform(-9,9);h=q.uniform(22,62);w=q.uniform(7,12)
    if x*x+y*y>(RG-12)**2:continue
    c=q.choice(['234f5c','2c6470','1c4450','3a7f86']);B.box((x,y,h/2),(w,w,h),c,b=.3);B.box((x,y,h+1.0),(w*.72,w*.72,2.0),'8fd8d2',b=.2);B.cone((x,y,h+2),(x,y,h+9),.35,.05,'c8f4ee',k=6);B.ball((x,y,h+9),(.7,.7,.7),'7dffe0',sub=1,m=1)
    for k in range(int(h/5)):B.box((x+w*.5+.03,y,3+k*5),(.10,w*.72,1.1),'46f0d2' if q.random()<.75 else '9fffee',m=1);B.box((x,y-w*.5-.03,3+k*5),(w*.72,.10,1.1),'46f0d2' if q.random()<.75 else '17424c',m=1 if q.random()<.75 else 0)
for i in range(9):            # купола
    x,y=-34-q.uniform(0,16),-54+i*15+q.uniform(-3,3);R_=q.uniform(3.2,5.2);B.ball((x,y,.4),(R_,R_,R_*.8),'9fe8e0',sub=3);B.cone((x,y,0),(x,y,.9),R_*1.12,R_*1.05,'2c6470',k=24);B.box((x+R_*.95,y,1.4),(1.0,2.0,2.6),'0f3a44',b=.1)
put("line",obj(B,"Город пришельцев"))
def ufo():
    B=MB();k=40;B.cone((0,0,-.9),(0,0,.3),4.6,8.6,'8fa9b6',k=k);B.cone((0,0,.3),(0,0,1.5),8.6,3.6,'b8cdd6',k=k);B.ball((0,0,1.4),(3.4,3.4,2.8),'9ff5e6',sub=3);B.cone((0,0,-1.5),(0,0,-.9),2.6,3.4,'eafff8',k=24,m=1)
    for i in range(14):a=2*pi*i/14;B.ball((7.3*cos(a),7.3*sin(a),.15),(.55,.55,.35),'5effd8' if i%2 else 'eaff6a',sub=1,m=1)
    return B
UM=mesh(ufo(),"Тарелка");UFO=[]
for x,y,z,s_ in((-34,34,46,1.1),(-62,76,64,1.5),(-24,96,72,1.2),(-80,10,58,1.3),(-52,-40,60,1.0)):o=inst(UM,(x,y,z),0,s_,n="Тарелка");o["p"]=(x,y,z);UFO.append(o)
put("line",UFO);U1=inst(UM,(SCH[0],SCH[1],33),0,1.55,n="Тарелка над школой");put("ufo",U1)
put("ufo",beamcone("школа",(SCH[0],SCH[1],31.5),(SCH[0],SCH[1],.1),4.2,15.5,'5effc8',.17,1.0),beamcone("школа 2",(SCH[0],SCH[1],31.5),(SCH[0],SCH[1],.1),2.4,10.5,'b8ffe8',.10,1.0))
# ================================================================ сторона монстров
B=MB()
for i in range(26):           # скалы
    x,y=44+q.uniform(0,90),-90+i*8+q.uniform(-4,4);h=q.uniform(14,46);w=q.uniform(5,11)
    if x*x+y*y>(RG-10)**2:continue
    c=q.choice(['7a3a18','8f4a20','6a3014','a35a28']);B.cone((x,y,-.5),(x+q.uniform(-3,3),y+q.uniform(-3,3),h),w,w*.18,c,k=7);B.cone((x+w*.8,y-2,-.5),(x+w*.8+1,y-2,h*.45),w*.55,w*.08,c,k=6)
for i in range(6):            # костяные арки
    x,y=36+(i%2)*9,-58+i*24;R_=8.5+2*(i%2)
    for k in range(12):a,b=pi*k/12,pi*(k+1)/12;w0=.55+.55*sin(a);B.cone((x+R_*cos(a),y,R_*1.35*sin(a)),(x+R_*cos(b),y,R_*1.35*sin(b)),w0,.55+.55*sin(b),'f4e8c8',k=8,sm=True)
for i in range(12):           # факелы
    x,y=(24 if i%2 else 31)+0,-66+i*11.5
    B.cone((x,y,0),(x+.3,y,5.6),.30,.20,'4a2814',k=7);B.cone((x+.3,y,5.4),(x+.3,y,6.3),.45,.75,'3a3f4a',k=9)
    for k in range(5):a=k*1.256;B.cone((x+.3+.3*cos(a),y+.3*sin(a),6.1),(x+.3+.12*cos(a),y+.12*sin(a),8.0+.6*(k%2)),.42,.01,['ffb02e','ff7a1f','ffd860'][k%3],k=6,m=1)
put("line",obj(B,"Земля монстров"));tree,pine,GRS,FLW=greens()
B=MB();B.cone((0,0,0),(0,0,2.8),.40,.26,'5a3418',k=7)
for p,d_ in(((0,0,4.2),(2.0,1.9,1.8)),((1.0,.2,3.5),(1.3,1.2,1.1)),((-1.0,-.2,3.6),(1.35,1.2,1.2))):B.ball(p,d_,q.choice(['e8781e','ffa02e','d85a14']),sub=2,sm=False)
atree=mesh(B,"Осеннее дерево")
for i in range(26):x,y=q.uniform(27,60),-84+i*7;put("line",inst(atree,(x,y,0),q.uniform(0,6),q.uniform(.9,1.6),n="Дерево"))
# облака двух цветов
def cloudset(k,sg,tint,base,N,seed):
    q=random.Random(seed);m=bpy.data.materials.new("Облако "+k);m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=lin(base);b.inputs["Roughness"].default_value=1;b.inputs["Emission Color"].default_value=lin(tint);b.inputs["Emission Strength"].default_value=.30;me=G.cloudmesh.copy();me.materials.clear();me.materials.append(m)
    for i in range(N):
        a=q.uniform(.06,3.05);R_=q.uniform(235,330);o=inst(me,(sg*R_*sin(a),R_*cos(a),q.uniform(56,190)),-sg*a,q.uniform(5.5,10.5),"Небо","Облако");o.visible_shadow=False;put("sky2",o)
_t=clouds(1);bpy.data.objects.remove(_t[0]);cloudset("бирюза",-1,'2fb8b0','8fe0dc',30,3);cloudset("рыжее",1,'e07a28','ffc890',30,5)
# ================================================================ дома людей
hv,hn=houses();TW={}
for sx in(-1,1):
    for j in range(7):o=inst(hv[(j*2+(sx>0)*3)%6],(sx*15.5,-8-j*9.5,0),sx*pi/2,1.0,n="Дом");TW[sx,j]=o
    for j in range(7):o=inst(hv[(j*3+(sx>0)*2+1)%6],(sx*25.5,-5-j*9.8,0),sx*pi/2,1.0,n="Дом");TW[sx,j+7]=o
put("town",list(TW.values()));q=random.Random(15)
B=MB()                        # дом на линии: крыша половина на половину
B.box((0,26,4.4),(9.6,7,8.8),'ecd6a8',b=.06);B.box((0,26,.9),(9.9,7.3,1.8),'b8a892',b=.05);B.box((0,26,8.9),(10.2,7.6,.45),'efe6d4',b=.05)
for sx,c in((-1,'1f8f8a'),(1,'d9641e')):
    B.box((sx*2.62,26,10.9),(6.6,8.2,.40),c,r=(0,sx*.70,0),b=.05)
    for i in range(5):B.box((sx*(.75+i*.98),22.05,12.55-i*.83),(.98,.14,.22),'efe6d4',r=(0,sx*.70,0))
for i in range(5):B.box((0,22.7,9.5+i*.78),(9.0-1.9*i,.8,.80),'ecd6a8',b=.03)
B.cone((0,22.2,11.0),(0,22.05,11.0),.85,.85,'efe6d4',k=20);B.cone((0,22.1,11.0),(0,21.95,11.0),.62,.62,'ffe08a',k=20,m=1)
for x in(-3.3,3.3):
    for z in(3.5,6.9):B.box((x,22.44,z),(1.9,.16,2.0),'efe6d4');B.box((x,22.36,z),(1.55,.1,1.65),'ffe9a8',m=1);B.box((x,22.30,z),(.10,.06,1.65),'efe6d4');B.box((x,22.30,z),(1.55,.06,.10),'efe6d4');B.box((x,22.2,z-1.15),(2.2,.5,.16),'efe6d4')
B.box((0,22.42,3.0),(2.9,.2,5.0),'efe6d4',b=.04);B.box((0,22.32,2.85),(2.4,.12,4.6),'8a3a22',b=.04);B.ball((.85,22.2,2.8),(.12,.12,.12),'ffd24a',sub=1);B.box((0,22.40,6.9),(2.3,.16,1.6),'efe6d4');B.box((0,22.32,6.9),(1.95,.1,1.25),'ffe9a8',m=1)
B.box((0,19.6,.21),(8.6,5.8,.42),'c9a070',b=.05)
for i in range(7):B.box((0,16.98+i*.86,.43),(8.5,.80,.03),['bd9364','c9a070'][i%2])
B.box((0,16.3,.12),(4.0,.9,.24),'b08a5c',b=.04)
for sx in(-1,1):
    B.box((sx*4.1,16.9,4.2),(.34,.34,8.0),'efe6d4',b=.04)
    for i in range(5):B.box((sx*4.1,17.6+i*.95,1.25),(.14,.14,1.5),'efe6d4')
    B.box((sx*4.1,19.5,2.0),(.22,4.8,.16),'efe6d4')
    for i in range(6):a=i*1.05;B.ball((sx*5.6+.5*cos(a),18.6+.8*sin(a),.8),(.6,.6,.6),['4f9434','63b04a'][i%2],sub=1,sm=False)
B.box((0,19.4,8.25),(9.4,6.4,.30),'d9cfba',b=.04);put("line",obj(B,"Дом на линии"))
def rubble(k,N,seed,box):
    q=random.Random(seed);B=MB()
    for i in range(N):
        x,y=q.uniform(*box[:2]),q.uniform(*box[2:])
        if abs(x)<3.4 or(abs(x)<12 and 8<y<34):continue
        w=q.uniform(.5,2.2);c=q.choice(['e98a63','f2c46b','8fb8c9','d9736a','fff4e0','8a4238','9a8f88','35507e']);t=q.random()
        if t<.55:B.box((x,y,w*.22),(w,w*q.uniform(.4,1),w*q.uniform(.25,.6)),c,r=(q.uniform(-.4,.4),q.uniform(-.4,.4),q.uniform(0,3)),b=.03)
        elif t<.8:B.box((x,y,w*.3),(w*1.9,.24,.24),'8a5a34',r=(q.uniform(-.2,.4),q.uniform(-.3,.3),q.uniform(0,3)))
        else:B.box((x,y,.5),(1.35,.14,1.9),'fff4e0',r=(q.uniform(.9,1.5),0,q.uniform(0,3)));B.box((x,y,.56),(1.0,.10,1.5),'bfe3f2',r=(q.uniform(.9,1.5),0,q.uniform(0,3)))
    return put(k,obj(B,"Обломки"))
rubble("rub1",240,1,(-34,34,-70,6));rubble("rub2",330,2,(-40,40,-92,12))
B=MB()
for sx in(-1,1):
    for j in range(6):x,y=sx*(15.5+q.uniform(-1,1)),-9-j*10.5;B.cone((x,y,.02),(x,y,.09),4.9,4.7,'0d3c3e' if sx<0 else '4a2410',k=18);B.cone((x,y,.08),(x,y,.11),3.7,3.5,'082c2e' if sx<0 else '381a0a',k=16)
put("rub1",obj(B,"Воронки"));put("onehouse",inst(hv[1],(19.5,-3.5,0),0,1.0,n="Дом сравнения"))
# ================================================================ реквизит планов
B=MB()                        # машина
B.box((0,0,1.05),(6.2,2.9,1.2),'e8362e',b=.30,seg=3);B.box((-.25,0,2.05),(3.3,2.6,1.1),'e8362e',b=.30,seg=3);B.box((-.25,0,2.1),(2.6,2.66,.75),'9fd8ee',b=.05);B.box((-.25,0,2.1),(3.36,2.2,.75),'9fd8ee',b=.05)
for x in(-1.9,1.9):
    for y in(-1.35,1.35):B.cone((x,y-.22,.62),(x,y+.22,.62),.72,.72,'1a1a20',k=16);B.cone((x,y-.26,.62),(x,y+.26,.62),.36,.36,'c9d2da',k=12)
for y in(-.95,.95):B.ball((3.05,y,1.15),(.14,.28,.22),'fff2b0',sub=2,m=1);B.ball((-3.05,y,1.15),(.14,.28,.22),'ff5a4a',sub=2,m=1)
CAR=obj(B,"Машина");put("car",CAR);AL=[mesh(cast.critter("a",k,m),"Пришелец") for m in(1,3,0) for k in range(5)];MO=[mesh(cast.critter("m",k,m),"Монстрик") for m in(1,3,0) for k in range(5)]
CARR=[inst(AL[i],(0,0,0),-pi/2,1,"Толпа","Несёт машину") for i in range(4)];put("car",CARR)
# дом, у которого снимают крышу
B=MB();w,h=9.6,9.4;wl='f2c46b'
for x,y,dx,dy in((0,3.4,w,.4),(-w/2,0,.4,7),(w/2,0,.4,7)):B.box((x,y,h/2),(dx,dy,h),wl)
B.box((0,-3.4,h*.36),(w,.4,h*.72),wl);B.box((0,-3.4,h-.55),(w,.4,1.1),wl);[B.box((x,-3.4,h*.80),(1.4,.4,h*.36),wl) for x in(-w/2+.7,0,w/2-.7)];B.box((0,0,h*.55),(w-.4,6.8,.3),'c49a6a');B.box((0,-3.65,2.3),(2.3,.2,4.4),'2f5f8a',b=.04);B.box((0,0,.8),(w+.3,7.3,1.6),'9a8f88',b=.05)
for x in(-3.2,3.2):B.box((x,-3.62,2.9),(1.7,.16,2.0),'fff4e0');B.box((x,-3.70,2.9),(1.35,.1,1.65),'bfe3f2')
o=obj(B,"Дом без крыши");o.location=(15,-14,0);put("roof",o);B=MB()
for sx in(-1,1):B.box((sx*2.75,0,1.75),(6.6,8.4,.45),'8a4238',r=(0,sx*.60,0),b=.05)
for i in range(4):B.box((0,-3.4,.35+i*.88),(9.2-2.3*i,.5,.90),wl,b=.03)
ROOF=obj(B,"Крыша");ROOF.location=(15,-14,h);put("roof",ROOF);POPM=[inst(MO[i],(15+x,-14+y,4.2),0,1.0,"Толпа","Монстрик в доме") for i,(x,y) in enumerate(((-3.0,-1.2),(0,-.6),(3.0,-1.2),(-1.5,1.4),(1.6,1.4)))];put("roof",POPM)
# кусок города, который уносят
PE=empty("Кусок");B=MB();B.box((0,0,-1.6),(13,12,3.0),'8a6a48',b=.5);B.box((0,0,-.12),(13.2,12.2,.5),'6fae4a',b=.12)
for i in range(16):B.cone((q.uniform(-5.5,5.5),q.uniform(-5,5),-2.6),(q.uniform(-5,5),q.uniform(-4.5,4.5),-3.4-q.uniform(.5,2.6)),q.uniform(.6,1.3),.05,q.choice(['7a5a3a','6a4a2e','8a6a48']),k=6)
o=obj(B,"Земля куска");o.parent=PE;L=[o];o=inst(hv[0],(1.2,1.6,.1),0,1.0,n="Дом куска");o.parent=PE;L.append(o);o=inst(tree,(-4.6,2.0,.1),0,1.0,n="Дерево");o.parent=PE;L.append(o);put("piece",L);PE.location=(-13,-6,0)
B=MB();B.box((-13,-6,.10),(13.4,12.4,.12),'3a2a1c');B.box((-13,-6,.16),(11.6,10.6,.10),'2a1c12');put("piece",obj(B,"Яма"));put("piece",beamcone("кусок",(-13,-6,40),(-13,-6,.1),4,11.5,'5effc8',.17,1.0));o=inst(UM,(-13,-6,40.5),0,1.3,n="Тарелка над куском");put("piece",o)
# школа и автобус
SE=empty("Школа низ",SCH);so=school().obj("Школа",coll("Город"));so.parent=SE;so.scale=(.72,)*3;t=text("ШКОЛА",(0,-4.62*.72,12.65*.72),1.45,'b3472f',ex=.05);t.parent=SE;put("school",so,t);B=MB();B.box((0,0,-.9),(21,8,1.6),'8a6a48',b=.4);o=obj(B,"Земля школы");o.parent=SE;put("schoolg",o)
def bus():
    B=MB();y_='ffc21f';d_='2a2620'
    B.box((0,4.6,1.7),(5.2,12.6,.5),d_,b=.06);B.box((0,-1.55,2.75),(5.2,.35,2.4),y_,b=.10);B.box((0,-1.35,7.25),(5.3,.9,.9),y_,b=.14);B.box((0,4.7,7.45),(5.3,12.9,.45),y_,b=.16)
    for sx in(-1,1):
        B.box((sx*2.45,-1.45,5.35),(.32,.40,3.2),y_,b=.05);B.box((sx*2.5,4.7,2.9),(.25,12.4,2.2),y_,b=.05);B.box((sx*2.5,4.7,6.9),(.25,12.4,.8),y_)
        for k in range(6):B.box((sx*2.5,-.9+k*2.45,5.2),(.25,.45,3.0),y_)
        B.box((sx*2.62,4.7,3.3),(.06,12.2,.28),d_)
        for y in(.6,9.0):B.cone((sx*2.15,y,1.25),(sx*2.75,y,1.25),1.25,1.25,'1a1a20',k=20);B.cone((sx*2.75,y,1.25),(sx*2.82,y,1.25),.62,.62,'c9d2da',k=14)
        B.cone((sx*1.85,-1.72,2.75),(sx*1.85,-1.86,2.75),.46,.46,'fff0b8',k=18);B.box((sx*3.05,-1.75,5.9),(.55,.14,1.1),d_,b=.05);B.box((sx*2.8,-1.65,6.2),(.5,.08,.08),d_);B.ball((sx*1.7,-1.75,7.65),(.30,.20,.24),'ff5a3a',sub=2,m=1)
    for i in range(5):B.box((0,-1.76,2.15+i*.27),(2.3,.10,.14),d_)
    B.box((0,-1.82,1.75),(5.4,.35,.42),'c9d2da',b=.08);B.box((0,-1.85,7.25),(3.0,.10,.62),d_,b=.04);B.box((0,10.9,4.6),(5.0,.3,5.6),y_);B.box((0,-.55,3.72),(4.7,1.7,.25),'4a4640',b=.05);B.box((0,2.25,3.3),(1.9,.5,3.0),'3a5a8a',b=.12);B.box((0,1.35,2.35),(1.9,1.8,.6),'3a5a8a',b=.12);return B
BM=mesh(bus(),"Автобус");WHB=MB()
for i in range(18):a,b=2*pi*i/18,2*pi*(i+1)/18;WHB.cone((.95*cos(a),0,.95*sin(a)),(.95*cos(b),0,.95*sin(b)),.10,.10,'1a1a20',k=7)
for i in range(3):a=2*pi*i/3+.5;WHB.cone((0,0,0),(.92*cos(a),0,.92*sin(a)),.07,.07,'3a3f4a',k=6)
WHB.ball((0,-.03,0),(.24,.12,.24),'3a3f4a',sub=2);BE=empty("Автобус низ",(BUSX,0,0));bb=inst(BM,(0,0,0),0,1,n="Автобус");bb.parent=BE;wh_=obj(WHB,"Руль");wh_.parent=BE;wh_.location=(0,-.75,4.25);wh_.rotation_euler=(.95,0,0);wh_.scale=(.86,)*3;bt=text("ШКОЛЬНЫЙ",(0,-1.93,7.25),.50,'ffcf4a',ex=.01);bt.parent=BE;put("bus",bb,wh_,bt)
BF=inst(BM,(0,0,0),0,.85,n="Автобус в луче");put("busup",BF);dm=inst(P_dn_:=people()[1][3],(0,0,0),0,.62,n="Водитель вдали");dm.parent=BF;dm.scale=(1,1,1);dm.location=(0,1.1,1.2);put("busup",dm)
B=MB()                        # полосы света внутри луча
for i in range(150):a=r.uniform(0,2*pi);R_=r.uniform(7,24);x,y,z=BUSX+R_*cos(a),abs(R_*sin(a))+(-2 if abs(cos(a))>.6 else 6),r.uniform(-24,60);B.box((x,y,z),(.16,.16,r.uniform(1.5,5)),r.choice(['b8ffe8','5effc8','eafff8']),m=1)
STR=obj(B,"Полосы луча");put("beamin",STR);BI=beamcone("внутри",(BUSX,16,60),(BUSX,16,-30),26,30,'2fbf9a',.70,.9,40,.0);put("beamin",BI);CLB=[inst(G.cloudmesh,(BUSX+x,30+y,0),0,s_,"Небо","Облако мимо") for x,y,s_ in((-13,4,2.6),(12,8,3.2),(-6,16,3.0),(15,2,2.2))];put("beamin",CLB)
B=MB();B.box((BUSX,20,-.25),(160,120,.5),'9a9088')
for i in range(20):
    for j in range(16):
        if(i+j)%2:B.box((BUSX-24+i*2.5,-14+j*2.5,.02),(2.42,2.42,.03),'8d8378')
put("busst",obj(B,"Дорога"));[put("busst",inst(hv[(i*2+1)%6],(BUSX-31+i*8.9,30,0),0,1.15,n="Дом")) for i in range(8)]
# еда: дома, которые съедают
EAT=[inst(hv[k],(x,y,0),rz,.66,n="Дом на обед") for k,x,y,rz in((0,6.0,-9,.2),(3,20.5,-8,-.2),(4,9.5,-15,.1),(2,24,-14,-.3),(5,2.5,-4,.3))];put("eat",EAT);B=MB();B.cone((3.5,-31,0),(3.5,-31,3.6),.14,.12,'4a4f5a',k=8);B.box((3.5,-31.2,3.0),(5.6,.18,1.35),'2f5fb0',b=.06);B.box((3.5,-31.3,3.0),(5.2,.06,1.0),'3a70c8');put("eat",obj(B,"Табличка улицы"),text("УЛ. САДОВАЯ",(3.5,-31.36,3.0),.70,'ffffff',ex=.01))
MX,MY,MZ=RE_X,RE_Y,RE_Z=13.,4-1.35*3.3,17.0
B=MB();B.cone((0,0,-3.0),(0,0,3.4),.16,.12,'3a3f4a',k=7);B.box((0,0,3.9),(.85,.85,1.05),'ffe08a',m=1,b=.05);B.cone((0,0,4.45),(0,0,5.05),.72,.03,'3a3f4a',k=4);LMP=obj(B,"Фонарь в зубах");put("lampt",LMP)
B=MB();PX,PY,PZ_=15.3,-4.4,13.5;B.box((PX,PY+.8,PZ_-.15),(6.0,5.4,.5),'b98a58',b=.06)      # крыльцо
for i in range(6):B.box((PX,PY-1.5+i*.86,PZ_+.12),(5.9,.80,.04),['c99a68','b98a58'][i%2])
for i in range(11):B.box((PX-2.7+i*.54,PY-1.75,PZ_+.95),(.13,.13,1.6),'ffffff')
B.box((PX,PY-1.75,PZ_+1.78),(5.9,.22,.18),'ffffff',b=.03);B.box((PX,PY-1.75,PZ_+.22),(5.9,.16,.14),'ffffff')
for sx in(-1,1):
    for i in range(4):B.box((PX+sx*2.85,PY-1.2+i*.75,PZ_+.95),(.13,.13,1.6),'ffffff')
    B.box((PX+sx*2.85,PY,PZ_+1.78),(.22,3.4,.18),'ffffff')
for i in range(5):x=PX-2.2+i*1.1;B.box((x,PY-2.05,PZ_+1.55),(.9,.5,.36),'c8643a',b=.04);[B.ball((x+.22*(k-1),PY-2.1,PZ_+1.92),(.17,.15,.16),['ff4f5a','ffd23c','ff8aa0'][(i+k)%3],sub=1,sm=False) for k in range(3)]
put("porch",obj(B,"Крыльцо"))
# щит с правилами
X,Y=RB[0],RB[1];B=MB()
for sx in(-1,1):B.box((X+sx*3.1,Y+.3,4.4),(.5,.5,8.8),'6a4526',b=.06)
B.box((X,Y,5.9),(8.0,.4,5.6),'5a3a22',b=.14);B.box((X,Y-.24,5.9),(7.4,.12,5.0),'fff3da',b=.06);B.box((X,Y-.1,9.0),(8.8,1.0,.3),'c0262c',b=.05)
put("rules",obj(B,"Щит правил"),text("ПРАВИЛА",(X,Y-.34,7.65),1.05,'c0262c',ex=.02),text("1. УПАЛ — ПРОИГРАЛ",(X+.35,Y-.34,6.25),.56,'2a2230',ex=.01),text("2. СТОИШЬ — ЗАБРАЛ",(X+.35,Y-.34,5.15),.56,'2a2230',ex=.01),text("3.",(X-2.95,Y-.34,4.05),.62,'2a2230',ex=.01))
# арки раундов
ARC={}
def arch(k,x,y,w,h,tx,c1,c2,size):
    B=MB()
    for sx in(-1,1):
        B.box((x+sx*w/2,y,h/2),(.9,.9,h),'2a2a3a',b=.08);B.box((x+sx*w/2,y,.3),(1.8,1.8,.6),'3a3a4a',b=.08)
        for i in range(int(h/1.3)):B.ball((x+sx*w/2,y-.5,.9+i*1.3),(.20,.14,.20),c2,sub=1,m=1)
    B.box((x,y,h+size*.55),(w+2.2,.9,size*1.75),'2a2a3a',b=.14);B.box((x,y-.46,h+size*.55),(w+1.6,.10,size*1.40),'12121c',b=.05)
    for i in range(int(w/1.2)+2):
        for z in(-.86,.86):B.ball((x-w/2-.7+i*(w+1.4)/(int(w/1.2)+1),y-.55,h+size*(.55+z*.93)),(.17,.12,.17),c2,sub=1,m=1)
    fr_=obj(B,f"Арка {k}");of=text(tx,(x,y-.56,h+size*.50),size,'4a4a5c',ex=.02);on_=text(tx,(x,y-.60,h+size*.50),size,c1,ex=.03,emit=1.5);ARC[k]=(fr_,of,on_);return ARC[k]
arch(1,R1[0],-12.2,10.2,8.4,"РАУНД 1",'6affe0','3ff0cf',1.75);arch(2,R2[0]+1,3.4,21,15.2,"РАУНД 2",'ffb23c','ff8a2a',3.3);arch(3,0,-9.5,11.6,9.0,"ФИНАЛ",'fff2b0','ffcf4a',2.3)
RC=[]
for i,w_ in enumerate(("97","98","99","100")):RC.append(text("РАУНД "+w_,(0,-10.14,10.15),1.55,'fff2b0',ex=.03,emit=1.5))
put("rndc",RC)
# счёт жителей
B=MB()
for sx in(-1,1):B.box((-6.6+sx*4.2,-56,3.6),(.6,.6,7.2),'6a4526',b=.05)
B.box((-6.6,-56.3,7.6),(12.4,.5,6.4),'5a3a22',b=.14);B.box((-6.6,-56.6,7.6),(11.6,.12,5.6),'23423a',b=.06);put("vanish",obj(B,"Щит жителей"),text("НАС ОСТАЛОСЬ",(-6.6,-56.72,9.35),1.15,'fff3da',ex=.01));CNT=[text(w_,(-6.6,-56.72,6.6),2.9,'ffcf4a',ex=.02) for w_ in("4012","1204","311","38","2")];put("cnt",CNT)
VB=[beamcone(f"дом{j}",(-15.5,-8-j*9.5,46),(-15.5,-8-j*9.5,.1),2.6,6.4,'5effc8',.24,1.1) for j in range(7)];put("vb",VB)
B=MB();ST5=MB()
for i in range(5):a=pi/2+i*2*pi/5;b=a+pi/5;ST5.add([(0,-.09,0),(.46*cos(a),0,.46*sin(a)),(.19*cos(b),0,.19*sin(b)),(.19*cos(a-pi/5),0,.19*sin(a-pi/5)),(0,.09,0)],[(0,3,1),(0,1,2),(4,1,3),(4,2,1)],'ffd83a',m=1)
sme=mesh(ST5,"Звёздочка");STARS=[inst(sme,(0,0,0),0,1,"Реквизит","Звёздочка") for _ in range(5)];put("stars",STARS)
DS=MB()
for i in range(10):a=i*.63;DS.ball((.9*cos(a),.9*sin(a),0),(.42,.42,.30),'d8b890',sub=2)
dme=mesh(DS,"Пыль");DU=[[inst(dme,(0,0,0),i,1,"Реквизит","Пыль") for i in range(16)] for _ in range(2)];put("dust",DU[0]);put("dust2",DU[1])
CF=[]
for k in range(3):
    B=MB();q=random.Random(k)
    for i in range(110):B.box((q.uniform(-10,10),q.uniform(-7,8),q.uniform(-12,12)),(.34,.05,.24),q.choice(['e8463c','3f8fd8','ffe14a','4fb56a','ffffff','c86ad8']),r=(q.uniform(0,3),q.uniform(0,3),q.uniform(0,3)))
    CF.append(obj(B,f"Конфетти{k}","Реквизит"))
put("conf",CF)
# ================================================================ толпы
def crowd(k,me,N,box,look,seed,ex,sc=1.,md=1.9,bounce=True):
    q=random.Random(seed);P=[];tr=0
    while len(P)<N and tr<N*50:
        tr+=1;x,y=q.uniform(*box[:2]),q.uniform(*box[2:])
        if ex(x,y) or any((x-a)**2+(y-b)**2<(md*sc)**2 for a,b in P[-160:]):continue
        P.append((x,y));put(k,folk(me[q.randrange(len(me))],x,y,0,look,bounce,sc*q.uniform(.9,1.15)))
near=lambda c,R_:(lambda x,y:(x-c[0])**2+(y-c[1])**2<R_*R_)
crowd("cr",AL,64,(-31,-4.5,-24,2),(0,-34),1,lambda x,y:near(R1,5.4)(x,y) or (abs(x+6)<6.4 and -15<y<-10) or(x>-8.5 and y<-17))
crowd("cr",MO,64,(4.5,31,-24,2),(0,-34),2,lambda x,y:near(R2,8.6)(x,y) or (x<9.5 and y<-16.5) or (x>13 and x<26 and -8<y<1))
crowd("cr2",AL,64,(-31,-4.5,-24,2),(0,-34),1,lambda x,y:near(R1,5.4)(x,y) or (abs(x+6)<6.4 and -15<y<-10) or(x>-8.5 and y<-17));crowd("cr2",MO,46,(4.5,40,-20,24),(9,-10),12,lambda x,y:(x<20.5 and y<7) or near((9,4),6)(x,y) or (x<13 and y>18))
crowd("hook",MO,120,(4,62,2,62),(24,72),3,lambda x,y:near(KH,15)(x,y) or (x<12 and y<16),1.25);crowd("hook",AL,46,(-34,-5,-8,60),(24,60),4,lambda x,y:x>-6,1.1)
P_up,P_dn=people();crowd("folkup",P_up,56,(-15,15,-20,-8),(0,-30),5,lambda x,y:abs(x)<4.6 and y<-17.5);crowd("folkup",P_up,20,(-15,15,-34,-21),(0,-26),6,lambda x,y:abs(x)<6.4 or (y<-29 and abs(x)<8.5))
crowd("folklow",P_up,60,(-26,26,-82,-66),(0,-40),7,lambda x,y:abs(x)<2.4)
GRD=[inst(AL[k],(x,-13.6,0),0,2.25,"Толпа","Охрана") for k,x in((12,-11.2),(13,-.8))];put("guards",GRD)
# ================================================================ прожекторы и пустота
def spotlamp(n,at,to,c,R_=26):
    e=empty("Лампа "+n,at);B=MB();k=40;B.cone((0,0,10),(0,0,-16),R_*.72,R_,'2a2c36',k=k);B.cone((0,0,16),(0,0,10),R_*.34,R_*.72,'363845',k=k);ring_=[]
    for i in range(16):a=2*pi*i/16;B.box((R_*1.02*cos(a),R_*1.02*sin(a),-14),(1.4,3.2,5),'4a4d5c',r=(0,0,a),b=.2)
    for sx in(-1,1):B.box((sx*R_*1.12,0,8),(3,5,40),'3a3d4a',b=.4)
    B.box((0,0,29),(R_*2.5,5,3.4),'3a3d4a',b=.4);o=obj(B,"Корпус лампы "+n);o.parent=e;B=MB();B.cone((0,0,-14.5),(0,0,-15.6),R_*.93,R_*.93,'1c1e26',k=k);of=obj(B,"Линза тёмная "+n);of.parent=e
    B=MB();B.cone((0,0,-15.0),(0,0,-16.2),R_*.93,R_*.93,c,k=k);on_=paint(obj(B,"Линза "+n),glow(c,7.));on_.parent=e;e.rotation_euler=(Vector(to)-Vector(at)).to_track_quat('-Z','Y').to_euler();return [o,of],on_
L1,L1o=spotlamp("Л",LAMPL,(-78,0,0),'3ff0d8');L2,L2o=spotlamp("П",LAMPR,(78,0,0),'ff9a3a');L3,L3o=spotlamp("Б",LAMPW,HS,'ffffff',21);put("void",L1,L2,L3,L1o,L2o);put("white",L3o)
B=MB()                        # ферма, на которой висят лампы
for y,z in((66,296),(80,296),(73,308)):B.cone((-190,y,z),(190,y,z),1.5,1.5,'565a6a',k=8)
for i in range(38):x=-190+i*10;P=[(66,296),(80,296),(73,308)];[B.cone((x,*P[a]),(x+10,*P[b]),.7,.7,'464a58',k=5) for a,b in((0,2),(1,2),(0,1))]
for x in(-95,0,95):B.box((x,73,288),(5,8,18),'3a3d4a',b=.4)
put("void",obj(B,"Ферма"));put("voidb",beamcone("бирюзовый",LAMPL,(-84,0,1),25,92,'2fe0c8',.30,1.0,64),beamcone("рыжий",LAMPR,(84,0,1),25,92,'ff8a2a',.30,1.0,64));put("whiteb",beamcone("белый",LAMPW,(HS[0],HS[1],.3),18,7.6,'ffffff',.42,1.2,48))
B=MB();B.cone((HS[0],HS[1],.10),(HS[0],HS[1],.14),7.4,7.4,'ffffff',k=48);SP=paint(obj(B,"Белый круг"),glow('e8e2d4',.10));SP.visible_shadow=False;put("spot",SP);put("spotn",beamcone("белый близко",(0,-6,60),(HS[0],HS[1],.2),5.4,7.4,'fff8e8',.012,1.0,40));put("spotf",beamcone("белый издали",(0,-6,75),(HS[0],HS[1],.2),5.4,7.4,'fff8e8',.075,1.0,40))
q=random.Random(77);B=MB()     # зал: глаза в темноте
for i in range(150):
    a=q.uniform(-1.25,1.25);R_=q.uniform(250,420);x,y,z=R_*sin(a),R_*cos(a),q.uniform(-20,120);k=q.uniform(1.2,2.6)
    for sx in(-1,1):B.ball((x+sx*k*1.7,y,z),(k,.5,k*1.15),q.choice(['fff2b0','eafff8','ffd0a0']),sub=1,m=1);B.ball((x+sx*k*1.5,y-.6,z),(k*.45,.3,k*.55),'05050a',sub=1)
put("void",obj(B,"Глаза в зале"))
# туфли финалиста
def shoe():
    B=MB();bk='2c2c3e';wt='e4e0d4'
    B.box((0,-2.5,.7),(12.5,33,1.4),'2a1a12',b=.5);B.box((0,9.5,1.6),(12.2,9,3.0),'1a100a',b=.4);B.ball((0,-9.5,3.6),(6.1,10.5,4.2),wt,sub=4);B.box((0,-8,2.5),(12.0,17,3.0),wt,b=1.2,seg=3);B.ball((0,4,5.4),(6.0,11.5,5.6),bk,sub=4);B.box((0,6,4.0),(11.8,15,5.4),bk,b=1.6,seg=3)
    B.box((0,-4.6,6.6),(8.0,6.4,2.2),bk,r=(.42,0,0),b=.8);[B.box((0,-6.6+i*1.75,7.35+i*.78),(5.6,.55,.42),'ffffff',r=(.42,0,.12*(-1)**i),b=.12) for i in range(4)]
    for sx in(-1,1):
        for i in range(10):a=pi*i/9;B.ball((sx*(5.4+.3*sin(a)),-4.5-7.5*cos(a)*.6,4.4+1.2*sin(a)),(.28,.28,.28),bk,sub=1)
    for i in range(7):B.cone((0,6,9.0+i*2.1),(0,6,11.1+i*2.1),4.5,4.4,['c9262c','f8f6ee'][i%2],k=24)
    B.cone((0,6,21),(0,6.8,90),7.4,10.5,'2a2a52',k=24);[B.box((8.0*cos(a)*1.0,6+8.0*sin(a),46),(.35,.35,50),'5a5a92') for a in [i*pi/6 for i in range(12)]];B.cone((0,6,20.0),(0,6,22.6),7.9,7.7,'3a3a6a',k=24);return B
SM_=mesh(shoe(),"Туфля");SHO=[inst(SM_,(x,14,0),rz,.92,n="Туфля") for x,rz in((-12.6,.10),(12.6,-.10))];put("shoes",SHO)
# ================================================================ свет
SL=sunto("Солнце слева",(.78,.30,-.55),1.35,(.22,1,.90));SR_=sunto("Солнце справа",(-.78,.30,-.55),1.5,(1,.48,.14));VL=sunto("Пустота слева",(.80,.28,-.55),.62,(.18,.95,.88));VR=sunto("Пустота справа",(-.80,.28,-.55),.72,(1,.46,.12))
WS=light("SPOT","Белый прожектор",(4,-52,36),44000,(1,.97,.90),sh=True,size=.5,spot=.30,blend=.12,at=HS);WF=light("POINT","Отсвет",(0,-30,4.2),620,(1,.96,.90),size=1.5);GF=[light("SPOT","Свет на гигантов",(x*1.0,-40,70),130000,c,size=3,spot=.8,at=(x*26,46,30)) for x,c in((-1,(.55,1,.92)),(1,(1,.70,.42)))]
SHL=light("SPOT","Свет на туфли",(0,-44,40),110000,(.80,.84,1),size=3,spot=1.1,at=(0,12,16));LMPL=[light("POINT","Свет линзы",(LAMPW[0],LAMPW[1]-52,LAMPW[2]-46),260000,(1,.98,.92),size=8)];VFILL=light("POINT","Свет на лампы",(0,-10,190),240000,(.55,.62,.85),size=20)
BUSL=[light("POINT","Свет в кабине",(BUSX+1.2,-6.5,7.0),420,(1,.96,.88),size=1.2)]
# ================================================================ актёры
K_=lambda P:(lambda n,c,D:X_.beast(n,c,D,P));ACT=cast_all(dict(kos=K_(X_.KOS),ryz=K_(X_.RYZ),zel=K_(X_.ZEL)))
TE=[]
for n in("mama","hero"):
    for i in range(4):
        B=MB();k=.085;B.ball((0,0,0),(k,k*.7,k*1.35),'7fd4ff',sub=2);B.cone((0,0,k*.7),(0,0,k*2.5),k*.72,.004,'7fd4ff',k=7);o=B.obj("Слеза "+n,coll("Реквизит"));bonechild(o,ACT[n][0],"head");o["a"]=((1 if i%2 else -1)*.31,-.70,5.40);o["ph"]=i*.27;TE.append((n,o))
camera();sky(("split","void"));G.beat=dict(hit=(60/130,.0),wass=(60/104,.0),popd=(60/140,.0),bugg=(60/100,.0),money=(60/113,.0))
for o in bpy.data.objects:
    if o.name.startswith(("Стекло","Облако","Луч","Белый круг","Глаза","Конфетти","Звёздочка","Полосы")):o.visible_shadow=False
# ================================================================ проигрыватель
ON=lambda q,k:q.get(k) is not None and q.get(k) is not False and q.get(k)!=0
def pre(q,x):
    q.setdefault("light","split");q.setdefault("sky","split")
def hook(q,x):
    f0,n,fr,u,t=x.f0,x.n,x.fr,x.u,x.t;st=q["set"];ln=st=="line";V=bool(q.get("void"));nm=q["name"];D=q["dur"];cr=q.get("cr");rb=q.get("rub") or 0
    vis(GR["line"],f0,ln);vis(GR["sky2"],f0,ln and not V);vis(GR["void"],f0,V);tn=ln and bool(q.get("town") or q.get("vanish"));vis(GR["town"],f0,tn)
    if q.get("roof"):vis([o for (sx,j),o in TW.items() if sx>0 and (j<7 or o.location.y<-20)],f0,False)
    if q.get("piece"):vis([TW[-1,0],TW[-1,7]],f0,False)
    vis(GR["rub1"],f0,ln and rb>=1);vis(GR["rub2"],f0,ln and rb>=2);vis(GR["onehouse"],f0,ln and bool(q.get("onehouse")))
    vis(GR["cr"],f0,ln and cr==1);vis(GR["cr2"],f0,ln and cr==2);vis(GR["hook"],f0,ln and cr=="hook");vis(GR["guards"],f0,bool(q.get("guards")));vis(GR["folkup"],f0,bool(q.get("folkup")));vis(GR["folklow"],f0,bool(q.get("folklow")))
    if cr==2 and nm in("Падал 2","Пришелец упал"):vis([o for o in GR["cr2"] if o.location.x<0 and o.location.y<-3],f0,False)
    for k in("car","roof","piece","eat","lampt","porch","rules","stars","dust","dust2","conf","ufo","busup","bus","beamin","busst","rndc","vanish","cnt","vb","white","whiteb","spot","shoes","school","schoolg"):vis(GR[k],f0,False)
    vis(GR["voidb"],f0,nm in("Не небо","Прожекторы","А белый"))
    for o in UFO:p=o["p"];key(o,"location",2,fr,p[2]+1.2*np.sin((q["t"]+t)*1.3+p[0]));key(o,"rotation_euler",2,fr,(q["t"]+t)*.9)
    # свет
    vis([SL,SR_],f0,not V);vis([VL,VR],f0,V);vis([WS,WF],f0,bool(q.get("spot")));vis(GF,f0,bool(q.get("beams")));vis([SHL],f0,bool(q.get("shoes")));vis(BUSL,f0,st=="bus");wt=q.get("white");vis(LMPL,f0,nm=="А белый");vis([VFILL],f0,nm in("Прожекторы","А белый","Не небо"))
    vis(GR["spotn"],f0,bool(q.get("spot")) and nm!="От радости");vis(GR["spotf"],f0,nm=="От радости")
    if q.get("spot"):vis(GR["spot"],f0,True)
    if wt is not None:
        vis(GR["white"]+(GR["whiteb"] if nm=="А белый" else []),f0,True);z=np.where(t<wt,.0001,1.);[key(L3o,"scale",i,fr,z) for i in range(3)];crv(LMPL[0].data,"energy",0,fr,np.where(t<wt,0,260000.))
        if nm=="А белый":o=GR["whiteb"][0];[key(o,"scale",i,fr,z) for i in range(3)]
    # машина
    if q.get("car"):
        vis(GR["car"],f0,True);xx=-6.4-2.3*t;b=.10*np.abs(np.sin(t*9));key3(CAR,"location",fr,np.stack([xx,-15.6+0*t,5.7+b],1));key(CAR,"rotation_euler",0,fr,.05*np.sin(t*9));key(CAR,"rotation_euler",2,[f0],[pi])
        for i,o in enumerate(CARR):key3(o,"location",fr,np.stack([xx+(-1.9,1.9)[i%2],-15.6+(-1.0,1.0)[i//2]+0*t,.12*np.abs(np.sin(t*9+i))],1))
    if q.get("roof"):
        vis(GR["roof"],f0,True);e=sm(t/.30);key(ROOF,"location",2,fr,9.4+3.4*e+.25*np.sin(t*11)*e);key(ROOF,"rotation_euler",1,fr,.10*np.sin(t*5.5)*e)
        for i,o in enumerate(POPM):e=sm((t-.05*i)/.28);key(o,"location",2,fr,3.6+3.0*e+.35*np.abs(np.sin(t*7+i))*e)
    if q.get("piece"):vis(GR["piece"],f0,True);z=9*sm(t/(D*.95));key(PE,"location",2,fr,z);key(PE,"rotation_euler",0,fr,.05*np.sin(t*2.6)*sm(t));key(PE,"rotation_euler",1,fr,.06*np.sin(t*2.1+1)*sm(t))
    # школа, луч, автобус
    if ln and q.get("school") is not None:
        z=np.array(q["school"],float);vis(GR["school"],f0,True);vis(GR["schoolg"],f0,z.max()>.4);key(SE,"location",2,fr,z);w=np.minimum(1,z/3);key(SE,"rotation_euler",1,fr,.05*np.sin(t*2.6)*w);key(SE,"rotation_euler",0,fr,.04*np.sin(t*2.0+1)*w)
    if q.get("ufo"):vis(GR["ufo"],f0,True)
    if q.get("busup"):vis(GR["busup"],f0,True);z=np.array(q["busup"],float);key3(BF,"location",fr,np.stack([SCH[0]+2+0*t,-3+0*t,z],1));key(BF,"rotation_euler",1,fr,.16*np.sin(t*3));key(BF,"rotation_euler",0,fr,-.22+.1*np.sin(t*2.4));key(BF,"rotation_euler",2,fr,.45+.35*t)
    if st=="bus":
        vis(GR["bus"],f0,True);bi=bool(q.get("beamin"));vis(GR["beamin"],f0,bi);vis(GR["busst"],f0,not bi);key(wh_,"rotation_euler",1,fr,.62*np.sin(t*5))
        if bi:
            z=.25*np.sin(t*3);ro=.05*np.sin(t*2.2);key(STR,"location",2,fr,-13*t);[key(o,"location",2,fr,26-i*7-15*t) for i,o in enumerate(CLB)]
        else:
            td=q["busdrop"];w=np.maximum(0,t-td);z=np.where(t<td,16*(1-(t/td)**2),.9*np.abs(np.sin(w*13))*np.exp(-7*w));ro=.04*np.sin(w*16)*np.exp(-5*w)
        key(BE,"location",2,fr,z);key(BE,"rotation_euler",1,fr,ro)
    # монстр ест
    if q.get("eat"):
        vis(GR["eat"],f0,True)
        for i,o in enumerate(EAT):
            if "h" not in o:o["h"]=list(o.location)
            h_=o["h"]
            if i<3:
                te=q["eat"][i];w=np.clip((t-(te-.36))/.36,0,1);e=w*w*(3-2*w);p=np.stack([h_[0]+(MX-h_[0])*e,h_[1]+(MY-1.0-h_[1])*e-3.2*np.sin(pi*e),(MZ+.4)*e+2.5*np.sin(pi*e)],1);k=np.where(t<te,.66*(1-.42*e),.0001);key3(o,"location",fr,p);key(o,"rotation_euler",1,fr,1.7*e*(1 if i%2 else -1));[key(o,"scale",j,fr,k) for j in range(3)]
            else:key3(o,"location",[f0],np.array([h_]));[key(o,"scale",j,[f0],[.66]) for j in range(3)]
    if q.get("lampt"):vis(GR["lampt"],f0,True);key3(LMP,"location",fr,np.stack([MX+1.5+0*t,MY-1.5+0*t,MZ+.5+.12*np.sin(t*13)],1));key(LMP,"rotation_euler",0,fr,1.05+.10*np.sin(t*13));key(LMP,"rotation_euler",1,fr,.5+.16*np.sin(t*13+1))
    if q.get("porch"):vis(GR["porch"],f0,True)
    if q.get("rules"):vis(GR["rules"],f0,True)
    # арки
    for k,(a_,b_,c_) in ARC.items():vis([a_,b_,c_],f0,False)
    if q.get("rnd"):
        k,to=q["rnd"];vis(ARC[k],f0,True);z=np.where(t<to,.0001,np.where((t<to+.10)&(np.sin(t*90)<0),.0001,1.))
        if k==3 and to>0:key(ARC[3][0],"location",2,fr,14*(1-sm(t/.42)));key(ARC[3][1],"location",2,fr,14*(1-sm(t/.42))+(9.0+2.3*.50))
        [key(ARC[k][2],"scale",i,fr,z) for i in range(3)]
    if q.get("rndc"):
        vis(ARC[3][:1],f0,True);key(ARC[3][0],"location",2,[f0],[0.]);L=q["rndc"]
        for i,o in enumerate(RC):a=L[i][1];b=L[i+1][1] if i+1<len(L) else 99;vis([o],f0,True);k=np.where((t>=a)&(t<b),1+.35*np.exp(-14*np.maximum(0,t-a)),.0001);[key(o,"scale",j,fr,k) for j in range(3)]
    # дома исчезают один за другим
    if q.get("vanish"):
        vis(GR["vanish"]+GR["cnt"]+GR["vb"],f0,True);TT=[.10,.42,.74,1.06,1.38,1.68,1.95];TC=(-1,.42,.95,1.5,2.05)
        for (sx,j),o in TW.items():
            if "h" not in o:o["h"]=list(o.location)
            jj=j%7;T0=TT[6-jj]*(D/2.35)+(.10 if j>6 else 0)+(.12 if sx>0 else 0);w=np.clip((t-T0)/.42,0,1);h_=o["h"]
            if sx<0:key(o,"location",2,fr,58*w**2.2);key(o,"rotation_euler",0,fr,.5*w)
            else:key(o,"scale",2,fr,np.where(t<T0,1,np.maximum(.05,1-7*(t-T0))));k=np.where(t<T0+.45,1,.0001);key(o,"scale",0,fr,1+.25*np.minimum(1,w*3)*(t>T0));key(o,"scale",1,fr,1+.25*np.minimum(1,w*3)*(t>T0))
        for j,o in enumerate(VB):T0=TT[6-j]*(D/2.35);k=np.where((t>T0-.06)&(t<T0+.42),1.,.0001);[key(o,"scale",i,fr,k) for i in range(3)]
        for i,o in enumerate(CNT):a=TC[i]*(D/2.35);b=TC[i+1]*(D/2.35) if i<4 else 99;k=np.where((t>=a)&(t<b),1+.4*np.exp(-12*np.maximum(0,t-a)),.0001);[key(o,"scale",j,fr,k) for j in range(3)]
    elif tn:
        for (sx,j),o in TW.items():
            if "h" in o:key(o,"location",2,[f0],[0.]);key(o,"rotation_euler",0,[f0],[0.]);[key(o,"scale",i,[f0],[1.]) for i in range(3)]
    if q.get("stars"):
        x0,y0,T0=q["stars"];vis(STARS,f0,True)
        for i,o in enumerate(STARS):a=2*pi*i/5+t*4.2;k=np.where(t<T0+.04,.0001,1.);key3(o,"location",fr,np.stack([x0+1.25*np.cos(a),y0+.75*np.sin(a),2.1+.25*np.sin(a*2)],1));[key(o,"scale",j,fr,k) for j in range(3)]
    for kd in("dust","dust2"):
        if q.get(kd):
            x0,y0,T0,sz=q[kd];vis(GR[kd],f0,True);L=GR[kd]
            for i,o in enumerate(L):a=2*pi*i/len(L);tt=np.maximum(0,t-T0-.015*(i%3));R_=sz*(2.4+5.8*(1-np.exp(-2.8*tt)));k=np.where(t<T0,.0001,sz*(.7+1.6*np.minimum(1,tt*2.6))*np.clip(1.4-tt*.95,.0001,1));key3(o,"location",fr,np.stack([x0+R_*cos(a),y0+R_*.75*sin(a),sz*(.35+1.1*tt)],1));[key(o,"scale",j,fr,k*(1,1,.8)[j]) for j in range(3)]
    if q.get("conf"):
        vis(CF,f0,True)
        for i,o in enumerate(CF):key3(o,"location",fr,np.stack([0*t+(i-1)*3,-24+0*t,((15-i*9-5.5*t+12)%27)-3],1));key(o,"rotation_euler",2,fr,.6*t+i)
    for w_,o in TE:
        on=bool(q.get("tears")) and w_ in x.pres;vis([o],f0,on)
        if on:
            if "r0" not in o:o["r0"]=list(o.location)
            a=o["a"];ph=(t*1.15+o["ph"])%1;key3(o,"location",fr,np.stack([a[0]+0*t,a[1]-.02+0*t-.0*ph,a[2]-.95*ph],1)) if 0 else key3(o,"location",fr,np.stack([a[0]+0*t,np.full(n,a[1]),a[2]-.85*ph],1));k=np.where(ph<.9,1.,.0001);[key(o,"scale",i,fr,k) for i in range(3)]
    if q.get("shoes"):
        vis(SHO,f0,True)
        for i,o in enumerate(SHO):
            T0=q["shoes"][i];z=np.zeros(n) if T0<0 else 74*(1-np.clip(t/T0,0,1)**1.6)+np.where(t>T0,.8*np.exp(-9*np.maximum(0,t-T0))*np.abs(np.sin(24*(t-T0))),0);key(o,"location",2,fr,z);ra=np.zeros(n)
            if q.get("tap") and i==1:
                for k in(1.30,1.72,2.14):ra=ra-.16*np.where((t>k-.22)&(t<k),np.sin(pi*(t-k+.22)/.22),0)
            key(o,"rotation_euler",0,fr,ra)
play(hook,pre);save("Town-E08")
