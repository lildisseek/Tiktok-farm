"""Звук серии 20 «Пол — это лава»"""
import sys;sys.path.insert(0,"/home/claude/town")
from sfx import *
import sfx as X
E=mix(20,dict(toc="toctoc",toc_b="toctoc_b",toc_d="toctoc_d",toc_f="toctoc_f",toc_g="toctoc_g",toc_i="toctoc_i",slo="sloyer",xm="xmas",got="gotta"),mute=[(("И промахнулся",.55),("Двумя ногами",1.0)),(("Где у тебя ноги",1.35),("Где у тебя ноги",2.4))])
sh=k_.sh;S1=lambda s:s["set"].split()[0];r=np.random.default_rng(20)
def sizzle(d=.7):u=U(d);return fade(nz(d,2600,10500)*np.exp(-3.2*u)+.5*nz(d,900,3000)*np.exp(-8*u),.004,.12)
def blub(a,n=6,g=-17,p=0.):
    for i in range(n):cue(a+.09*i+r.uniform(0,.05),X.bub(r.uniform(140,360),r.uniform(.10,.18)),g+r.uniform(-3,1),"булькает",p+r.uniform(-.3,.3))
def lavaon(a,g=-10):cue(a,X.riser(.42,50,210),g,"лава пришла");cue(a+.12,rumble(.9,.1,.5,120),g-1,"лава пришла");cue(a+.22,sizzle(.8),g-8,"лава пришла")
def bells(a,n=2,g=-12,per=.30):[cue(a+per*i,bell(262,1.6),g-i,"часы бьют") for i in range(n)]
for s in E["shots"]:
    a,d,n=s["t"],s["dur"],s["name"]
    if n=="Хук":bells(a+.02,3,-13,.34);lavaon(a+.22,-9);cue(a+.68,wh(.4),-12,"прыгнул")
    if n=="Пол это лава":cue(a+.42,X.spring(200),-13,"на диван");blub(a+.5,6);cue(a+.15,X.murmur(1.0),-20,"крики")
    if n=="Ровно в восемь":bells(a+s["hopat"]-.62,3,-14,.34);cue(a+s["hopat"]-.10,X.riser(.3,60,200),-14,"лава пришла");[cue(a+s["hopat"]+.30+x,X.spring(f),-14,"сели",p) for x,f,p in((0,210,-.3),(.03,170,.3))];cue(a+s["hopat"]+.05,X.sweep(.22,300,620,1.) if hasattr(X,"sweep") else sweep(.22,300,620,1.),-19,"хоп");cue(a+.30,X.rustle(.3),-19,"газета",-.3)
    if n=="Диваны везде":cue(a,wh(1.6),-15,"пролёт");blub(a+.2,9,-18)
    if n=="На остановке":cue(a+.05,X.horn(.3,330),-18,"автобус",.4);blub(a+.1,4,-19)
    if n=="В школе":cue(a+.02,ding(1568,.8),-14,"звонок")
    if n=="В бассейне":blub(a,8,-15);cue(a+.3,X.splash(.6,.6),-18,"плюх")
    if n=="Живёт на шкафу":cue(a,creak(.8,12,24),-15,"шкаф скрипит");blub(a+.1,6,-18)
    if n=="Говорит привык":cue(a+.08,X.slurp(.34),-12,"чай");cue(a+.62,breathe(.5),-16,"аах")
    if n=="Под музыку твёрдая":cue(a+s["click"],X.click(),-9,"кнопка",.3);cue(a+s["click"]+.12,sizzle(.9),-13,"застывает");[cue(a+s["click"]+x,X.crunch(.22),-14,"корка",p) for x,p in((.22,-.3),(.40,.3),(.62,0))]
    if n=="Только одну ногу":z=s["sizz"];cue(a+z,sizzle(.8),-8,"обжёгся");cue(a+z+.04,X.whine(.26,900,1500),-13,"ай");cue(a+z+.12,wh(.2),-14,"отдёрнул")
    if n in("Танец: на одной ноге","Танец: почта и бабушка"):feet(s,lambda:step(105),-14);cue(a+.1,cheer(1.8,.1,.6),-21,"толпа")
    if n=="Почту носят прыжками":feet(s,lambda:step(120),-13);[cue(a+x,X.rustle(.16),-18,"письма") for x in(.3,.8)]
    if n=="Бабушка вяжет":[cue(a+x,X.tick(i%2==0,.3),-14,"спицы",(-.15,.15)[i%2]) for i,x in enumerate(np.arange(.04,d-.03,.125))]
    if n=="Музыка кончилась":z=s["brk"];cue(a+z-.02,X.scratchdisc(.34),-8,"зажевало плёнку",.3);cue(a+z+.10,zap(.3),-11,"замкнуло",.3);cue(a+z+.18,X.powerdown(.6,700,60),-11,"сел",.3);cue(a+z+.30,sizzle(.8),-14,"лава тает");cue(a+z+.25,X.gasp(.35),-14,"ах")
    if n=="Стояла моя сестра":cue(a+.0,X.pad((55,82.4,116.5),d+.2),-15,"тревога");blub(a+.2,12,-14);cue(a+.9,X.whine(.4,900,700),-17,"боится")
    if n in("Диван","Шкаф"):cue(a+.12,wh(.42),-11,"прыжок");cue(a+s["land"],X.spring(190) if n=="Диван" else thumpw(),-9,"приземлился");cue(a+s["land"]+.02,X.creak(.2,20,40) if hasattr(X,"creak") else creak(.2,20,40),-16,"скрипнул")
    if n=="Дядя Гена":cue(a+.0,wh(.4),-12,"летит");cue(a+s["land"],X.boing(.9,150),-9,"по дяде Гене");cue(a+s["land"]+.02,X.growl(180,.28,1800),-11,"ой");cue(a+.60,wh(.35),-11,"дальше")
    if n=="Прыгал как никогда":cue(a,wh(1.4),-12,"летит");cue(a+.1,X.pad((131,196,262,330),1.7),-14,"полёт");cue(a+.2,sweep(1.4,300,760,.2),-20,"полёт")
    if n=="И промахнулся":z=s["splash"];cue(a+.02,sweep(z,900,260,.2),-14,"падает");cue(a+z,X.splash(1.2,1.4),-6,"плюх");cue(a+z+.02,splat(),-10,"плюх") if "splat" in globals() else None;cue(a+z+.05,sizzle(.6),-15,"пшш")
    if n=="Двумя ногами":blub(a+.1,7,-15)
    if n=="Как ванна":blub(a+.1,9,-15);cue(a+.62,breathe(.7),-15,"тепло");cue(a+.95,X.whine(.12,1500,1200),-15,"утка",-.3);cue(a+1.45,X.whine(.12,1500,1250),-17,"утка",-.2)
    if n=="Держит за пятку":cue(a+.36,X.bub(110,.3),-10,"поднимается");cue(a+.60,X.gasp(.4),-10,"замер");X.heart if 0 else heart(a+.62,2,.42,-11)
    if n=="Маленький оранжевый":cue(a+s["pop"],pop(180,640),-9,"вынырнул",.3);cue(a+s["pop"]+.04,X.splash(.6,.6),-13,"вынырнул",.3);cue(a+1.05,X.growl(640,.2,5200),-14,"буль",.3)
    if n=="Попался":z=s["tagt"];cue(a+z,pop(300,900),-9,"попался");cue(a+z+.05,X.giggle(620,6,.10,6500),-11,"хохочет",.2);cue(a+z+.02,ding(1046,.8),-13,"попался")
    if n=="Играли с нами в салки":[(cue(a+x,pop(200+60*i,560+90*i),-11,"вынырнул",p),cue(a+x+.12,X.giggle(520+70*i,3,.09,6500),-17,"смеётся",p)) for i,(x,p) in enumerate(zip((.10,.38,.50,.62,.86),(0,-.4,.4,.3,-.4)))]
    if n=="А мы не знали":[cue(a+x,pop(f,f*1.4),-16,"пожал плечами",p) for x,f,p in((.34,300,.2),(.5,480,-.2))]
    if n=="Танец: салки":feet(s,lambda:X.splat() if r.random()<.4 else step(110),-16);cue(a+.2,X.giggle(600,7,.12,6500),-19,"хохочут")
    if n=="Позвали ужинать":cue(a+.05,X.clang(420,.5),-13,"половником");cue(a+.35,X.clang(420,.5),-14,"половником");cue(a+.5,X.growl(150,.7,1400),-12,"зовёт")
    if n=="И лава ушла":cue(a+.12,rumble(1.0,.1,.3,130),-12,"уходит");cue(a+.15,X.powerdown(.9,420,60),-13,"стекает");cue(a+.75,X.slurp(.3),-13,"глоток");cue(a+.2,X.giggle(620,3,.1,6500),-17,"пока")
    if n=="Теперь вожу я":cue(a+.10,X.chord(((622,.5),(740,.45),(932,.4)),1.3),-15,"светится");cue(a+.12,sizzle(.5),-19,"пятка");cue(a+.95,X.pad((55,82.4,98),1.2),-15,"поднял глаза")
    if n=="Где у тебя ноги":cue(a+.0,X.pad((49,73.4,104),2.0),-15,"тревога");cue(a+s["rise"],X.riser(1.2,45,260),-10,"лава поднимается");cue(a+s["rise"]+.3,rumble(1.5,.3,.2,120),-10,"лава поднимается");blub(a+.9,10,-14);heart(a+.2,4,.45,-12)
bg_people(lambda s:.35 if S1(s)=="st" and s["light"]!="night" and not s["drop"] else 0,-22)
bg_hum(lambda s:.7 if s["on"] and "lava" in s["on"] else 0,-27,49)
bg_wind(lambda s:.45 if s["on"] and "lava" in s["on"] else 0,-26,160)
bg_crickets(lambda s:.8 if s["light"]=="night" else 0,-20)
master()
