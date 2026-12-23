"""Звук серии 21 «Питомцы»"""
import sys;sys.path.insert(0,"/home/claude/town")
from sfx import *
import sfx as X
E=mix(21,dict(toc="toctoc",toc_b="toctoc_b",toc_d="toctoc_d",toc_f="toctoc_f",toc_g="toctoc_g",toc_i="toctoc_i",got="gotta",got_b="gotta_b",got_c="gotta_c",los="loser",bal="balenci",bal_c="balenci_c",bal_e="balenci_e",bal_f="balenci_f"),mute=[(("Всё забыл",.62),("В приют",.05)),(("Он думает",2.1),("Он думает",3.3))])
S0=lambda s:s["set"].split()[0]
def bark(f=430):return growl(f,.17,3200)
def pat(i=0):return tapw()
def crowdaah(d=1.2):return X.murmur(d)
for s in E["shots"]:
    a,d,n=s["t"],s["dur"],s["name"]
    if n=="Хук":
        z=s["yank"];every(a+.02,z-.05,.17,lambda i:step(120),-15,"скачет");cue(a+.1,bark(520),-15,"гав",-.1);cue(a+.38,bark(560),-15,"гав",-.1);cue(a+z,X.boing(.8,170),-8,"поводок натянулся");cue(a+z+.02,X.whine(.20,900,600),-13,"ай")
    if n=="Домашние животные":every(a+.05,d,.48,lambda i:thumpw(),-13,"шаги монстров",(-.3,.3));every(a+.1,d,.18,lambda i:step(125),-19,"шажки")
    if n=="Это мы":cue(a+.05,bark(540),-13,"гав",0);cue(a+.24,bark(760),-15,"гав",-.4);cue(a+.36,bark(640),-15,"гав",.4)
    if n=="Рык":z=s["roar"];cue(a+z-.06,roar(1.0,58),-6,"рык");cue(a+z,rumble(.9,.05,.4,120),-10,"рык")
    if n=="Пуся":every(a+.10,d-.1,.42,lambda i:tapw(),-12,"гладит по голове");cue(a+.95,ding(1568,.8),-15,"медальон");cue(a+.15,X.snore(.9),-22,"урчит")
    if n=="Гуляют с нами":cue(a+.0,wh(.3),-15,"мячик");every(a+.05,d,.14,lambda i:step(120),-17,"бежит");cue(a+.3,bark(520),-14,"гав");cue(a+.75,bark(700),-16,"гав",-.4);[cue(a+x,tapw(),-14,"хлопает",.3) for x in(.25,.6,.95,1.3,1.6)]
    if n.startswith("Танец"):feet(s,lambda:step(105),-14)
    if n=="Танец: прогулка":cue(a+.4,bark(560),-17,"гав",.3);cue(a+1.7,bark(700),-18,"гав",-.3)
    if n=="Гена в наморднике":
        for i,b in enumerate(s["barks"]):cue(a+b-.02,growl(170+20*i,.26,1700),-6,"гавкает");cue(a+b,X.rustle(.12),-16,"поводок")
        cue(a+.3,X.whine(.35,900,1300),-15,"боится",-.4);cue(a+.05,creak(d*.9,14,22),-20,"поводок скрипит",.3)
    if n=="Мэра стригут":[(cue(a+z-.02,X.shing(.25),-13,"ножницы"),cue(a+z,X.paper(.12),-15,"щёлк")) for z in s["snip"] if z<d]
    if n=="Ему идёт":cue(a+s["shine"],X.twinkle(),-9,"сияет");cue(a+s["shine"]+.15,X.chord(((1046,.5),(1318,.45),(1568,.4)),1.),-15,"сияет")
    if n=="Выставка людей":X.tada(a,-10);cue(a+.2,cheer(1.8,.1,.6),-17,"трибуны")
    if n=="Зубы":cue(a+.05,X.growl(210,.6,1500),-15,"а-а-а",-.2);cue(a+.35,X.tink(2400,.3),-13,"золотой зуб")
    if n=="Шерсть":cue(a+.10,X.whine(.12,1500,1900),-12,"скрипит лысина");cue(a+.25,X.whine(.12,1900,1500),-13,"скрипит лысина");cue(a+.20,X.tink(2900,.3),-13,"блестит")
    if n=="Чемпион породы":cue(a+.05,cheer(1.7,.08,.6),-15,"трибуны");cue(a+.9,X.sob(210,.4),-18,"хозяин растроган",.4)
    if n=="Одиннадцать лет":[cue(a+z,X.tink(1500*2**(i/12*1.0),.5),-12,"кубки",-.5+.1*i) for i,z in enumerate(s["ting"])];cue(a+.1,cheer(1.4,.1,.6),-19,"трибуны")
    if n in("Танец: бабушка","Танец: вдвоём"):cue(a+.05,cheer(2.6,.1,.8),-17,"трибуны")
    if n=="Вышел первый раз":every(a+.05,d-.2,.23,lambda i:step(110),-13,"шаги");cue(a+.1,X.murmur(1.6),-17,"шёпот");cue(a+.02,X.switch(),-12,"софит")
    if n=="Всё забыл":z=s["forgot"];cue(a+z-.02,X.scratchdisc(.36),-8,"музыка оборвалась");cue(a+z+.55,gulp(),-13,"сглотнул");heart(a+z+.45,3,.34,-11);[cue(a+z+x,chirp(4300,.05,3),-22,"сверчок",.4) for x in(.35,.45,.55,.95,1.05,1.15)]
    if n=="В приют":z=s["sign"];cue(a+z-.10,wh(.25),-12,"табличка");cue(a+z+.06,thumpw(),-7,"бум");cue(a+z+.10,X.gasp(.5),-12,"трибуны ахнули");X.sadch(a+z+.35,-13)
    if n=="В приюте":cue(a,X.pad((55,82.4,98),d+.2),-15,"приют");cue(a+.2,X.clang(260,1.2),-18,"решётка",-.3);[cue(a+x,drip(700),-19,"капает",.4) for x in(.5,1.3)]
    if n=="Линяет":cue(a+.1,X.scratch(.6,9.),-14,"чешется");cue(a+.8,X.scratch(.5,9.),-15,"чешется")
    if n=="Храпит":cue(a+.02,X.snore(.75),-8,"храпит");cue(a+.2,X.metal(.5,240),-20,"решётка дрожит")
    if n=="Вырос":cue(a+.0,creak(.5,14,26),-13,"клетка мала");cue(a+.35,X.bonk(),-12,"головой о потолок");cue(a+.6,breathe(.5),-16,"вздохнул")
    if n=="Вышел мой хозяин":
        for i,z in enumerate(s["steps"]):cue(a+z,thumpw(),-6,"шаг хозяина",.5-.2*i);cue(a+z,boom(40,.6,6),-8,"шаг хозяина",.5-.2*i)
        cue(a+.45,X.gasp(.6),-11,"трибуны ахнули");cue(a+.9,X.murmur(1.),-16,"шёпот")
    if n=="Монстры не танцуют":cue(a+.1,X.scratch(.45,8.),-15,"чешет затылок",.3);cue(a+.45,X.whine(.4,240,200),-14,"мнётся",.3)
    if n=="Им нельзя":[cue(a+x,growl(f,.28,1700),-10,"нельзя",p) for x,f,p in((.02,150,-.5),(.18,190,0),(.36,130,.5),(.52,170,-.2))]
    if n in("Танцевал он ужасно","Танец: ужасный"):
        for i,z in enumerate(s.get("thump") or [.3,.9]):cue(a+z,thumpw(),-9,"топот");cue(a+z+.05,X.tink(1400+130*(i%5),.4),-15,"кубки падают",(-.4,.4)[i%2]);cue(a+z+.10,X.clang(420+40*i,.4),-20,"кубки падают",(.4,-.4)[i%2])
        if n=="Танец: ужасный":cue(a+.8,X.gasp(.5),-15,"ах")
    if n=="Судья плакал":[cue(a+x,X.sob(f,.38),-8,"рыдает",.2) for x,f in((.05,330),(.42,360),(.80,320))];cue(a+.95,X.squelch(.25),-13,"высморкался",.2)
    if n=="Последнее место":X.tada(a,-9);cue(a+.1,cheer(1.6,.08,.7),-16,"радуются");[cue(a+x,thumpw(),-13,"прыгает") for x in(.45,.85,1.25)]
    if n=="Нёс на руках":every(a+.1,d,.5,lambda i:thumpw(),-12,"шаги",(-.1,.1));cue(a+.1,X.pad((131,196,247,330),d+.2),-17,"тепло");cue(a+.4,breathe(.8),-18,"урчит")
    if n=="Всем показывал":cue(a,wh(.35),-12,"поднял");cue(a+.30,X.chord(((523,.5),(659,.45),(784,.45),(1046,.3)),1.6),-11,"поднял");cue(a+.35,growl(140,.5,1500),-12,"смотрите");cue(a+.55,X.gasp(.5),-14,"соседи",.4)
    if n=="Спит на коврике":[cue(a+x,X.snore(.85),-9,"храпит",-.2) for x in(.05,.95)]
    if n=="На кровати я":cue(a+.05,X.rustle(.4),-17,"одеяло");cue(a+.45,breathe(.7),-15,"хорошо");cue(a+.5,X.twinkle(),-17,"хорошо")
    if n=="Кормит":cue(a+.05,sweep(.4,300,700,1.),-14,"ложка летит");cue(a+.54,X.slurp(.25),-9,"ам");cue(a+.72,gulp(),-13,"проглотил")
    if n=="Чешет":cue(a+.0,X.scratch(.55,13.),-10,"чешет");every(a+.02,d,.12,lambda i:step(140),-13,"дрыгает ногой")
    if n=="Приносит тапки":every(a+.05,d,.35,lambda i:thumpw(),-14,"ползёт");cue(a+.2,X.snore(.5),-16,"сопит");cue(a+.75,X.whine(.25,520,700),-13,"неси-неси")
    if n=="Он думает":
        z=s["wink"];cue(a+.15,X.rustle(.2),-19,"поводок");cue(a+1.95,creak(.25,18,30),-17,"повернул голову",.4);cue(a+z,X.tink(2093,.7),-8,"подмигнул",.3);cue(a+z+.05,ding(1046,1.2),-13,"подмигнул",.3);cue(a+z+.35,X.giantlaugh(3,92,.17),-13,"хе-хе",.3)
bg_birds(E["shots"][0]["t"]+.2,[s for s in E["shots"] if s["name"]=="Мэра стригут"][0]["t"],-24)
bg_people(lambda s:1. if S0(s) in("ring","jury") and not s["drop"] and s["name"] not in("Всё забыл",) else .25 if S0(s)=="st" and s["light"]=="day" else 0,-21)
bg_hum(lambda s:1. if S0(s)=="shel" else 0,-25,50)
bg_crickets(lambda s:.6 if S0(s)=="bed" else 0,-23)
master()
