"""Звук серии 25 «Лифт»"""
import sys;sys.path.insert(0,"/home/claude/town")
from sfx import *
import sfx as X
E=mix(25,dict(dee="deepend",los="loser",nas="nasty",hus="huss",mj="mj",got="gotta",got_b="gotta_b",got_c="gotta_c",vou="voudy"),mute=[(("Слушал шахту",.0),("И я повторил",.9)),(("Опять постучали",1.2),("Ниже подвала",3.2))])
S0=lambda s:s["set"].split()[0]
def dong(a,g=-9,f=1046):cue(a,X.ding(f,1.1) if hasattr(X,"ding") else ding(f,1.1),g,"дзынь");cue(a+.16,ding(f*.794,1.2),g-1,"дзынь")
def door(a,g=-13):cue(a,X.slidew(.34) if hasattr(X,"slidew") else sweep(.34,300,900,.5),g,"двери");cue(a+.30,X.metal(.25,240),g-3,"двери")
def shaftknock(a,g=-5,k=1.):cue(a,X.clang(150*k,.9),g,"стук");cue(a+.004,thumpw(),g-2,"стук");cue(a+.16,X.clang(150*k,.8),g-13,"эхо",.4);cue(a+.33,X.clang(150*k,.7),g-20,"эхо",-.4)
def ride(a,d,g=-22,f=62):cue(a,rumble(d,.1,.1,f*2),g,"едет");every(a+.05,d,.42,lambda i:X.metal(.12,520),g-3,"стык",(-.3,.3))
for s in E["shots"]:
    a,d,n=s["t"],s["dur"],s["name"]
    if n=="Хук":dong(a+.0,-9);door(a+s["doors"][0],-11)
    if n=="Нет кнопок":[cue(a+x,X.tick(False,1.),-9,"тык") for x in(.08,.36,.62,.90)];cue(a+1.12,X.whine(.22,520,430),-15,"э-э")
    if n=="Есть танцы":cue(a+s["sgn"]-.02,X.powerup(.45),-11,"включилось");cue(a+s["sgn"]+.10,X.twinkle(),-15,"табличка");cue(a+.44,X.gasp(.3),-15,"о!")
    if n=="Танец: в кабине":feet(s,lambda:step(112),-15);ride(a,d,-20);[cue(a+x,ding(880*2**(i/12),.4),-14,"этаж") for i,x in enumerate((.30,.85,1.40,1.95,2.50))]
    if n=="Какой станцуешь":ride(a,d,-22);[cue(a+x,ding(1174+80*i,.4),-15,"этаж") for i,x in enumerate((.35,.7))]
    if n=="На такой этаж":dong(a+.02);door(a+.12);cue(a+.45,wh(.25),-12,"выпрыгнул");cue(a+.78,step(90),-8,"приземлился");X.tada(a+.80,-13)
    if n=="Гена живёт на втором":[cue(a+.34*i,X.paper(.16),-13,"год") for i in range(6)];cue(a+.1,X.murmur(.3),-26,"вздох")
    if n=="Другого танца он не выучил":z=s["thump"][0];cue(a+.22,wh(.3),-13,"попробовал");cue(a+z-.18,X.whine(.22,700,380),-12,"ой");cue(a+z-.02,X.splat(),-7,"шлёп");cue(a+z,thumpw(),-6,"упал");cue(a+z+.35,X.whine(.3,300,240),-16,"э-эх")
    if n=="Мэр едет на девятый":ride(a,d,-20);[cue(a+x,ding(988+70*i,.35),-15,"этаж") for i,x in enumerate((.35,.7,1.05,1.4,1.75))]
    if n=="И каждый день":cue(a+.0,X.metal(.4,190),-7,"сорвался");cue(a+.05,X.slidew(.7) if hasattr(X,"slidew") else sweep(.7,1500,180,.6),-10,"летит вниз");cue(a+.12,X.whine(.6,900,1250),-9,"а-а-а");[cue(a+x,ding(1400-190*i,.2),-14,"этажи") for i,x in enumerate((.16,.28,.40,.52))]
    if n=="Приезжает в подвал":cue(a+.0,X.boom(46,.8,3) if hasattr(X,"boom") else boom(46,.8,3),-8,"приехали");door(a+.04);dong(a+.0,-16,523);cue(a+.45,X.growl(130,.35,1500),-14,"привет",-.4);cue(a+.8,drip(760),-12,"капля",.3);cue(a+1.15,X.whine(.25,330,250),-16,"опять")
    if n=="Бабушка ездит на крышу":dong(a,-11);door(a+.04,-15);cue(a+s["fly"],X.rustle(.7),-9,"голуби",.2);[cue(a+s["fly"]+.05*i,X.rustle(.16),-13,"крылья",(-.4,.4)[i%2]) for i in range(8)];every(a+.1,d,.17,lambda i:step(125),-17,"пританцовывает");cue(a+.9,X.gull(.3,1200),-21,"птица",-.4)
    if n=="Просто так":cue(a+.42,X.tink(1900,.4),-12,"подмигнула")
    if n=="Танец: на крыше":feet(s,lambda:step(118),-15);[cue(a+x,X.gull(.14,620),-19,"гули-гули",p) for x,p in((.3,-.4),(1.2,.4),(2.1,-.3),(2.9,.3))]
    if n=="Этажей девять":[cue(a+.08+.115*i,X.tink(660*2**(i/12*1.6),.35),-15,"этажи") for i in range(9)];cue(a,wh(.9),-20,"вверх")
    if n=="Десятое окно":cue(a+s["w10"],X.switch(),-8,"щёлк");cue(a+s["w10"]+.02,X.chord(((311,.5),(370,.45),(523,.35)),1.8),-13,"окно");cue(a+s["w10"]+.35,creak(.6,8,14),-17,"кто-то ходит")
    if n=="Слушал шахту":cue(a+.1,X.rustle(.25),-18,"прижался");heart(a+.3,3,.5,-15);cue(a+1.0,X.gasp(.3),-15,"слышит")
    if n=="Сверху стучали":[shaftknock(a+z,-3) for z in s["kn"]];cue(a,X.pad((55,82),d),-20,"шахта")
    if n=="И я повторил":[(cue(a+z+.10,step(78),-3,"топ"),cue(a+z+.10,thumpw(),-6,"топ")) for z in s["kn2"]];cue(a+1.05,X.metal(.5,170),-13,"сверху ответили")
    if n=="Танец: повторил":feet(s,lambda:step(104),-14);ride(a,d,-19,48);[cue(a+x,X.tick(True,.7),-17,"мигает") for x in np.arange(.1,d,.31)]
    if n=="Десятый":
        W=[t for t,_ in s["dig"]];ride(a,d,-18,46);[cue(a+w,ding(784*2**(i*3/12),.7),-9,"этаж") for i,w in enumerate(W)];z=s["ten"];cue(a+z,X.clang(110,1.4),-6,"стоп");cue(a+z+.02,X.powerdown(.6),-12,"встал");cue(a+z+.1,X.chord(((311,.5),(370,.5),(523,.4)),1.6),-12,"десятый")
    if n=="Там жил лифт":cue(a,X.riser(.5,60,240),-15,"ого");cue(a+.45,X.chord(((233,.5),(294,.5),(349,.45)),1.6),-12,"это он");cue(a+.5,X.gasp(.4),-13,"ах",-.4);cue(a+.2,creak(1.0,7,11),-14,"верёвка")
    if n=="Держал верёвку двумя руками":cue(a+.0,creak(d*.9,6,12),-11,"верёвка");every(a+.1,d,.09,lambda i:X.tick(i%2==0,.4),-22,"дрожит");cue(a+.8,X.growl(92,.5,900),-14,"тяжело")
    if n=="Сорок лет":cue(a+.1,X.sob(150,.5),-13,"вздох");cue(a+.45,X.tick(False,.5),-20,"моргнул")
    if n=="Слышал все наши танцы":[cue(a+.10+.353*i,X.tapw(),-14,"притопывает") for i in range(int((d-.1)/.353))];cue(a+.4,X.growl(150,.4,900),-19,"мурлычет");cue(a+1.0,X.growl(180,.4,900),-20,"мурлычет")
    if n=="А сам не мог":z=s["slip"];cue(a+z,X.slidew(.35) if hasattr(X,"slidew") else sweep(.35,1200,300,.6),-9,"верёвка поехала");cue(a+z+.36,X.metal(.6,140),-6,"поймал");cue(a+z+.38,thumpw(),-6,"поймал");cue(a+z+.02,X.gasp(.3),-9,"ой");cue(a+z+.45,creak(.6,8,16),-13,"верёвка")
    if n=="Руки заняты":cue(a+.1,X.sob(140,.5),-11,"всхлип");[cue(a+.25+.3*i,drip(700),-14,"слеза") for i in range(4)];cue(a+.05,X.chord(((262,.4),(311,.4),(392,.35)),1.7),-17,"грустно")
    if n=="Мы взяли верёвку":cue(a+.05,X.rustle(.2),-12,"схватили");cue(a+.12,creak(.6,8,14),-12,"верёвка");cue(a+.40,X.growl(170,.35,1500),-13,"?!")
    if n=="Всем подъездом":[cue(a+x,cheer(.35,.02,.1),-10,"и — раз!") for x in(.10,.80)];cue(a+.3,creak(.8,7,13),-13,"верёвка")
    if n=="Танец: лифт танцует первый раз":feet(s,thumpw,-10);cue(a+.2,cheer(2.6,.2,.8),-17,"соседи");cue(a+.05,X.twinkle(),-15,"впервые");every(a+.3,d,.705,lambda i:creak(.25,9,15),-19,"верёвка",.4)
    if n=="По средам не работает":cue(a+.1,X.murmur(.8),-19,"недоволен",-.3);cue(a+.75,X.tapw(),-11,"стучит по объявлению");cue(a+1.35,X.whine(.3,300,220),-15,"э-эх",.4)
    if n in("Лифт танцует","Танец: во дворе"):feet(s,thumpw,-12);cue(a+.1,cheer(min(2.4,d),.1,.6),-19,"двор")
    if n=="Опять постучали":[shaftknock(a+z,-3,.72) for z in s["kn3"]];cue(a+s["kn3"][0]+.12,X.gasp(.3),-13,"!",-.4);cue(a,X.pad((49,73),d),-19,"тихо")
    if n=="Снизу":cue(a+.05,X.gasp(.5),-11,"снизу?");cue(a+.1,X.growl(120,.3,900),-14,"это не я",.2)
    if n=="Ниже подвала":
        e,p,b=s["deep"][0],s["pull"],s["deep"][2];cue(a,X.pad((36.7,55),3.),-13,"глубина");cue(a+.05,wh(1.2),-17,"вниз");cue(a+e,X.tink(700,.6),-9,"глаза");cue(a+e+.50,X.tink(660,.5),-11,"моргнули");cue(a+p,creak(.7,6,40),-5,"потянули верёвку");cue(a+p,X.slidew(.7) if hasattr(X,"slidew") else sweep(.7,1600,300,.6),-10,"верёвка уходит");cue(a+b-.1,X.riser(.9,40,170),-5,"поднимается");cue(a+b+.1,growl(48,.9,600),-6,"кто там")
bg_hum(lambda s:.7 if S0(s)=="cb" else(.4 if S0(s) in("ld","sh") else 0),-27,50)
bg_wind(lambda s:.5 if S0(s) in("rf","fc") else(.3 if S0(s) in("mr","sh") else 0),-28,320)
bg_people(lambda s:.35 if S0(s)=="fc" and s["light"]=="day" and not s["drop"] else 0,-24)
bg_crickets(lambda s:.6 if s["name"]=="Десятое окно" else 0,-22)
master()
