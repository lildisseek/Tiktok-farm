"""Звук серии 18 «Под кроватью»"""
import sys;sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep18")
from snd import *
from world import *
V_="/home/claude/ep18/voice"
E=load(V_,dict(thr=("hum/dn_thriller.mp4",7.0,6.6),bad=("hum/dn_badrom.mp4",6.0,6.6),bsb=("hum/bsb1.mp4",16.0,6.6),bm=("hum/bloodym.mp4",4.4,10.1)))
voice();music();sh=k_.sh;at_=lambda n,x=0.:sh[n]["t"]+x
melody([(at_("Должен быть я",1.30),at_("Ещё один",.15)),(at_("Борька",.62),at_("Борька",1.68)),(at_("Проверь",.05),at_("Помнит как тебя зовут",2.55))])
r=np.random.default_rng(18)
def tick(hi=True,k=1.):u=U(.09);f=2350 if hi else 1750;return fade(nz(.09,1800,8200)*np.exp(-95*u)*.8+np.sin(tau*f*u)*np.exp(-70*u)*.8+np.sin(tau*f*.31*u)*np.exp(-46*u)*.7*k,.0004,.02)
def paper(d=.32):
    x=np.zeros(ix(d))
    for a in np.sort(r.uniform(0,d*.75,13)):i=ix(a);c=fade(nz(.035,1500,8800)*np.exp(-95*U(.035)),.0006,.01)*r.uniform(.4,1.)*np.exp(-3*a);m=min(len(c),len(x)-i);x[i:i+m]+=c[:m]
    return x
def scratch(d=.3,f=11.):u=U(d);return fade(nz(d,2100,7600)*(.35+.65*np.abs(np.sin(tau*f*.5*u)))**1.5*np.interp(u,[0,.03,d-.05,d],[0,1,.9,0]),.004,.03)
def drag(d=.6):u=U(d);return fade(nz(d,180,1700)*(.6+.4*np.sin(tau*23*u))*np.interp(u,[0,.08,d-.12,d],[0,1,.8,0]),.01,.08)
def whine(d=.6,a=760,b=430):u=U(d);f=np.interp(u,[0,d*.25,d],[a*.85,a,b]);return room(fade((np.sin(tau*np.cumsum(f*(1+.02*np.sin(tau*7*u)))/S)+.35*np.sin(tau*np.cumsum(2*f)/S))*np.interp(u,[0,.06,d-.15,d],[0,1,.7,0]),.01,.1),.7,.3)
def chord(fs,d=1.6):return room(sum(ding(f,d)*a for f,a in fs),.9,.3)
def pad(fs,d=2.2):u=U(d);x=sum(np.sin(tau*f*u+f)*(1+.3*np.sin(tau*.7*u+f))*.5+np.sin(tau*f*2.003*u)*.18 for f in fs);return room(fade(x*np.interp(u,[0,.35,d-.5,d],[0,1,.8,0]),.02,.3),.95,.5)
def snore(d=1.0):u=U(d);e=np.sin(np.pi*np.clip(u/d,0,1))**1.4;return room(fade(nz(d,90,900)*(.5+.5*np.sign(np.sin(tau*31*u)))*e+np.sin(tau*72*u)*(.5+.5*np.sin(tau*31*u))*e*.6,.02,.1),.5,.2)
def shiver(d=.8):
    x=np.zeros(ix(d))
    for a in np.arange(0,d-.03,.052):i=ix(a);c=fade(nz(.02,1500,6500)*np.exp(-220*U(.02)),.0003,.006)*r.uniform(.6,1.);m=min(len(c),len(x)-i);x[i:i+m]+=c[:m]
    return x
def growl(f=300,d=.34,b=2400):u=U(d);g_=f*np.interp(u,[0,.06,d],[.85,1.12,.8]);x=sum(np.sin(tau*np.cumsum(g_*m)/S)*a for m,a in((1,1),(2,.8),(3,.6),(4,.45),(6,.2)));return room(fade(lpf(np.tanh(x*1.3)*(.75+.25*np.sin(tau*29*u)),b)*np.interp(u,[0,.03,d*.7,d],[0,1,.8,0]),.004,.05),.6,.25)
def boing(d=1.1,f0=118):u=U(d);f=f0*(1+.9*np.exp(-5*u))*(1+.16*np.sin(tau*13*u)*np.exp(-1.6*u));x=np.sin(tau*np.cumsum(f)/S)+.5*np.sin(tau*np.cumsum(2.76*f)/S)*np.exp(-3*u)+.3*np.sin(tau*np.cumsum(5.4*f)/S)*np.exp(-6*u);return room(fade(x*np.exp(-2.6*u),.001,.1),.8,.35)
def shing(d=.9):u=U(d);return room(fade(sum(np.sin(tau*f*u*(1+.004*np.sin(tau*5*u)))*np.exp(-k*u)*a for f,k,a in((3120,4,1),(4680,5,.7),(6240,7,.5),(7900,9,.35)))+nz(d,4000,11000)*np.exp(-22*u)*1.2,.0008,.1),.9,.35)
def gasp(d=.32):u=U(d);return fade(nz(d,700,4600)*np.sin(np.pi*np.clip(u/d,0,1)**.7)**1.4,.01,.05)
MC={k:f"hum/{k}_3d.npz" for k in("thr","bad","bsb","bm")}
feet=lambda s,fn,g,name:[cue(s["t"]+x,fn(),g,name,r.uniform(-.2,.2)) for x in steps(MC[s["dance"][0]],s["dance"][1],s["dur"])]
for s in E["shots"]:
    a,d,n=s["t"],s["dur"],s["name"]
    if n=="Хук":cue(a,boom(40,.8,5),-10,"ночь");cue(a+.30,pop(300,700),-11,"глаза открылись",-.1);cue(a+.34,ding(1175,.6),-15,"глаза");cue(a+.62,creak(.35,18,34),-13,"кровать")
    if n=="Под каждой кроватью":[cue(a+x,snore(.8),-15-2*i,"храп",p) for i,(x,p) in enumerate(((.1,-.3),(1.1,.4)))];cue(a+.3,wh(1.5),-14,"отъезд");[cue(a+x,pop(f,f*1.6),-17,"жильцы",p) for x,f,p in((.9,420,-.4),(1.15,520,.4),(1.4,360,-.3),(1.62,600,.3),(1.82,470,0))]
    if n=="Выдают в роддоме":cue(a+.02,ding(1568,1.0),-10,"звонок на стойке");cue(a+.45,thumpw(),-13,"поставили");cue(a+.60,chirp(1500,.12,3),-14,"пискнул")
    if n=="С биркой":cue(a+.12,paper(.25),-13,"бирка");cue(a+.45,chirp(1700,.14,3),-13,"пискнул")
    if n=="Вылезает и танцует":cue(a+.05,drag(.9),-11,"вылезает");cue(a+.5,creak(.4,20,38),-13,"половица");cue(a+.9,growl(92,.55,900),-13,"потянулся");cue(a+.2,snore(.9),-17,"храп",-.4)
    if n=="Танец: ночь":feet(s,lambda:step(100),-14,"шаги");[cue(a+x,snore(.8),-20,"храп",-.4) for x in(.5,2.1)]
    if n=="Испугался и растёт":cue(a+.14,gasp(),-9,"проснулся",-.4);cue(a+.50,sweep(.75,60,340,.4),-16,"растёт");cue(a+.52,rumble(1.1,.2,.4,140),-15,"растёт");cue(a+1.16,thumpw(),-10,"головой в потолок")
    if n=="С хомяка":cue(a+.35,growl(900,.42,6000),-10,"рык хомяка",.2)
    if n=="Не боится":cue(a+.50,snap(),-11,"щелбан");cue(a+.54,chirp(1900,.22,2),-10,"пискнул");cue(a+.95,pop(420,300),-15,"руки на груди")
    if n=="Танец: хомяк":feet(s,lambda:step(190),-15,"лапки по столу");[cue(a+x,chirp(f,.10,2),-20,"писк") for x,f in((1.0,1500),(2.0,1800),(3.0,1600))]
    if n=="Не влез в дом":cue(a+.05,creak(.7,12,24),-8,"дом трещит");cue(a+.35,crash(.8),-12,"кирпичи");cue(a+.45,growl(58,.9,600),-9,"чудище")
    if n=="Боится щекотки":[cue(a+x,growl(f,.13,3200),-14,"хохочет") for x,f in zip(np.arange(.05,1.25,.155),(330,360,390,350,410,370,430,390))];cue(a,rustle(d) if "rustle" in globals() else drag(d),-19,"щекочет")
    if n in("Бабушкин вяжет","Она его заставила"):[cue(a+x,tick(i%2==0,.3),-12,"спицы",(-.15,.15)[i%2]) for i,x in enumerate(np.arange(.04,d-.03,.145 if n[0]=="Б" else .115))]
    if n=="Она его заставила":cue(a+.40,wh(.22),-14,"погрозила");cue(a+.80,wh(.16),-16,"погрозила");cue(a+.72,whine(.3,300,240),-17,"вздохнул")
    if n=="Третья ночь":[cue(a+x,tick(i%2==0),-17,"часы") for i,x in enumerate(np.arange(.1,d-.05,.5))];cue(a+s["cal"][2]-.02,scratch(.10,20),-9,"крестик");cue(a+s["cal"][2]+.10,scratch(.10,20),-9,"крестик")
    if n=="Заглянул под кровать":cue(a+.10,creak(.3,20,36),-13,"половица");cue(a+.55,snap(),-11,"фонарик")
    if n=="Сидел в углу":cue(a+.05,shiver(.95),-12,"дрожит",.3)
    if n=="Мой тапок":cue(a+.30,wh(.22),-14,"достал",.3);cue(a+.45,chirp(1250,.10,3),-15,"тапок")
    if n=="Как меч":cue(a+.10,shing(.9),-9,"как меч",.2);cue(a+.14,wh(.20),-12,"замах")
    if n=="Залез к нему":[cue(a+x,drag(.22),-13,"ползёт",-.3+.3*x) for x in(.05,.35,.65)];cue(a+.95,thumpw(),-17,"сел")
    if n=="Ты чего":cue(a+.1,shiver(.5),-19,"дрожит",.3)
    if n=="Показал вверх":cue(a+.42,wh(.3),-14,"палец вверх",.2);cue(a+.62,ding(330,1.2),-13,"вверх")
    if n=="На кровать":cue(a+.0,rumble(1.0,.3,.3,110),-13,"над головой");cue(a+.35,creak(.4,14,24),-13,"доски")
    if n=="Должен быть я":heart(a+.15,3,.62,-10);cue(a+1.30,pad((98,138.6,185),1.1),-13,"должен быть я")
    if n=="Скрипнула пружина":cue(a+.40,boing(1.1),-10,"пружина");cue(a+.42,creak(.7,16,40),-13,"скрип");cue(a+.45,rumble(.9,.05,.4,120),-14,"прогнулась");cue(a+.6,crunchs() if "crunchs" in globals() else paper(.4),-17,"пыль")
    if n=="Ещё один":cue(a,pad((55,82.4,116.5),d+.3),-11,"темнота");cue(a+.55,ding(880,1.),-13,"глаза");cue(a+.60,growl(48,.6,400),-13,"дышит")
    if n=="Большой старый":cue(a+.08,snap(),-9,"свет");cue(a+.70,breathe(.8),-13,"вздохнул");cue(a+.62,creak(.5,14,26),-14,"кровать")
    if n=="Папино имя":cue(a+.45,paper(.3),-14,"бирка");cue(a+1.05,chord(((523,.6),(622,.5),(784,.4)),1.4),-14,"имя папы")
    if n=="Папа маленький":cue(a+.45,scratch(.3,3.),-11,"отметка");cue(a+.1,chord(((784,.5),(988,.45),(1175,.4)),1.2),-17,"детство")
    if n=="Папа вырос":cue(a+.02,sweep(.32,240,720,.3),-14,"вырос");cue(a+.34,pop(300,420),-13,"вырос")
    if n=="Перестал бояться":cue(a+.10,growl(84,.75,1400),-9,"бу!",.2);[cue(a+x,step(85),-13,"папа идёт мимо",-.5+.6*x) for x in(.12,.42,.72,1.02)];cue(a+.62,fade(nz(.25,700,3600)*np.sin(np.pi*U(.25)/.25),.02,.08),-16,"отхлебнул")
    if n=="Про монстра забыл":cue(a+.2,whine(.9,330,220),-13,"грустно");cue(a+.75,breathe(.6),-16,"вздох")
    if n=="Он искал":[cue(a+x,step(70),-9,"тяжёлые шаги",-.4+.35*x) for x in np.arange(.10,d-.05,.42)];[cue(a+x+.2,creak(.12,30,50),-17,"чемодан") for x in(.1,.94)]
    if n=="Есть место":[cue(a+x,growl(f,.28,b),-13,"занято",p) for x,f,b,p in((.05,130,1500,-.4),(.25,95,1100,.1),(.45,820,6000,0),(.68,150,1500,-.3))]
    if n=="Позвал папу":[cue(a+x,growl(410,.16,4200),-17,"пап!",.3) for x in(.30,.62)]
    if n=="Долго смотрел":[cue(a+x,tick(i%2==0),-12,"часы") for i,x in enumerate(np.arange(.12,d,.5))];cue(a+1.10,chirp(1900,.07,2),-17,"очки")
    if n=="Борька":cue(a+.68,chord(((523,.7),(659,.6),(784,.55),(1047,.45)),1.4),-9,"узнал");cue(a+.86,growl(118,.5,1800),-13,"обрадовался")
    if n=="Танец: папа и Борька":feet(s,lambda:step(95),-13,"шаги");cue(a+.1,cheer(2.2,.1,.6),-21,"радость")
    if n=="Теперь тесно":[cue(a+x,creak(.25,18,36),-13,"тесно",p) for x,p in((.1,-.3),(.7,.3),(1.4,0))];cue(a+.4,drag(.4),-16,"толкаются");cue(a+1.65,chirp(1500,.12,3),-15,"пискнул")
    if n=="Танец: все":feet(s,lambda:step(100),-14,"шаги")
    if n=="А твой где":cue(a,pad((73.4,110,155.6),d+.6),-16,"тишина");cue(a+.55,creak(.5,10,18),-14,"дом скрипнул",.4)
    if n=="Проверь":heart(a+.05,1,.5,-10)
    if n=="Помнит как тебя зовут":cue(a+.13,pop(260,520),-14,"глаза");cue(a+.18,pad((61.7,92.5,130.8,185),2.4),-14,"он помнит");cue(a+.70,drag(.95),-8,"лапа по полу",.2);cue(a+1.62,clack(),-11,"бирка",.2);cue(a+1.66,ding(1568,1.2),-13,"ТЫ");cue(a+1.70,boom(36,1.1,2.6),-10,"ТЫ")
bg_crickets(lambda s:.8 if s["set"] in("nt","my") else .30 if s["name"] in("Под каждой кроватью","А твой где") else 0,-20)
bg_wind(lambda s:.5 if s["set"] in("nt","my","dh") else .7 if s["name"]=="Про монстра забыл" else .25 if s["set"]=="yb" else 0)
bg_hum(lambda s:.8 if s["name"] in("Ещё один","А твой где","Проверь","Помнит как тебя зовут") else .4 if s["set"]=="ub" else 0)
master()
