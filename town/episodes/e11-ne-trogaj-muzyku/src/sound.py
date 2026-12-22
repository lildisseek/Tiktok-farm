"""Звук серии 11 «Не трогай музыку»"""
import sys;sys.path.insert(0,"/home/claude/town")
from snd import *
V_="/home/claude/ep11/voice"
E=load(V_,dict(just=("hum/just.mp4",0.,11.5),grid=("hum/grid.mp4",.8,5.1)))
OFF=.98
voice();music(shape={"Выключил":lambda x,t:lpf(x,2600)*1.25*np.interp(t,[0,OFF-.01,OFF+.005],[1,1,0])[:,None]});sh=k_.sh
at_=lambda n,x=0.:sh[n]["t"]+x
melody([(at_("Выключил",OFF),at_("Сестра пошла",.05)),(at_("Дно",.30),at_("Поехало вниз",.10)),(at_("Глаз открылся",-.02),at_("Глаз открылся",.9)),(at_("Кто-то выключил",1.95),at_("Кто-то выключил",sh["Кто-то выключил"]["dur"]))])
r=np.random.default_rng(11)
def vowel(f,F=((700,1.,90),(1100,.6,110),(2500,.25,160))):
    p=np.cumsum(f)/S;s=2*(p%1)-1;return sum(sosfilt(butter(2,[max(60,c-w),c+w],"bandpass",fs=S,output="sos"),s)*a*3 for c,a,w in F)
def gull(d=.34,f=1500):
    x=np.zeros(ix(3*d+.4))
    for k in range(3):u=U(d);c=fade(vowel(f*np.interp(u,[0,d*.25,d],[.75,1.12,.66]),((f*1.1,1.,300),(f*2.1,.6,400),(f*3.1,.3,500))),.02,.08)*(1-.22*k);a=ix(k*d*.92);x[a:a+len(c)]+=c
    return room(x,.7,.35)
def splash(d=1.,big=1.):u=U(d);return room(fade(nz(d,160,1500)*np.exp(-(4.4/big)*u)*1.3+nz(d,1500,8500)*np.exp(-(5.2/big)*u)*.6+boom(44/big**.4,d,5/big)*.9*big,.004,.2),.6,.25)
def wave(d,a=.4,b=.6):u=U(d);return fade((nz(d,140,900)*1.1+nz(d,900,5200)*.4)*np.sin(np.pi*np.clip(u/d,0,1))**.8,a*d*.5,b*d*.5)
def slide(d):u=U(d);return fade(nz(d,180,1500)*(.6+.4*np.sin(tau*17*u))+.5*nz(d,40,140),.06,.10)
def slurp(d=.34):u=U(d);f=np.interp(u,[0,d],[260,820]);x=nz(d,300,3600);return fade(np.sin(tau*np.cumsum(f)/S)*(.5+.5*np.sin(tau*31*u))*.6+x*(.4+.6*np.abs(np.sin(tau*23*u)))*.7,.02,.05)
def bub(f=420,d=.10):u=U(d);return fade(np.sin(tau*np.cumsum(np.interp(u,[0,d],[f,f*2.3]))/S)*np.exp(-20*u),.002,.03)
def zipper(d=.5):u=U(d);return fade(nz(d,1800,9000)*(.5+.5*np.sign(np.sin(tau*np.cumsum(np.interp(u,[0,d],[70,190]))/S)))*np.interp(u,[0,d*.8,d],[.5,1,0]),.01,.03)
def crackle(d):x=np.zeros(ix(d));k=(r.uniform(0,d,int(42*d))*S).astype(int);x[k]=r.uniform(-1,1,len(k));return fade(sosfilt(butter(2,[900,7000],"bandpass",fs=S,output="sos"),x)*3+nz(d,1500,6000)*.05,.03,.05)
def horn(d=1.2,f=98):u=U(d);return room(fade(lpf(sum(np.sign(np.sin(tau*f*m*u))*a for m,a in((1,1),(1.5,.6),(2.01,.4))),520)*np.interp(u,[0,.15,d*.7,d],[0,1,.9,0]),.05,.2),1.,.4)
def yawn(d=1.1,f=78):u=U(d);return room(fade(vowel(np.interp(u,[0,d*.4,d],[f*.9,f*1.35,f*.6]),((430,1.,130),(850,.6,140),(2100,.12,220))),.12,.25),1.,.35)
def snore(d=1.2,f=26):u=U(d);return fade(nz(d,70,620)*(.5+.5*np.sign(np.sin(tau*f*u)))*np.interp(u,[0,d*.7,d],[0,1,0]),.08,.12)
def wipe(d=.2):return fade(nz(d,1400,7800),.03,.06)
def click():u=U(.05);return room(fade(nz(.05,1500,9000)*np.exp(-190*u)+np.sin(tau*320*u)*np.exp(-110*u)*.8,.0004,.01),.3,.2)
def chord(fs,d=1.6):return room(sum(ding(f,d)*a for f,a in fs),.9,.3)
def under(d):u=U(d);return fade(lpf(rng.normal(0,1,ix(d)),170)*6+.5*np.sin(tau*46*u+1.5*np.sin(tau*.21*u)),.12,.4)
def whale(d=1.6):u=U(d);return room(fade(np.sin(tau*np.cumsum(np.interp(u,[0,d*.35,d*.7,d],[150,232,196,118])*(1+.012*np.sin(tau*5*u)))/S)*np.interp(u,[0,d*.3,d*.8,d],[0,1,.7,0]),.1,.3),1.6,.6)
feet=lambda s,g,name="шлёп по воде":[cue(s["t"]+x,splash(.7,.8),g,name,r.uniform(-.3,.3)) for x in steps("hum/just_3d.npz",s["drop"][1],s["dur"])]
for s in E["shots"]:
    a,d,n=s["t"],s["dur"],s["name"]
    if n=="Хук":cue(a,boom(30,1.3,2.4),-6,"великан");cue(a+.10,splash(1.,1.3),-9,"шаг по воде");cue(a+.35,gull(),-19,"чайка",.5)
    if n=="Живём на голове":cue(a+.05,sl(1.5),-14,"отъезд");cue(a+.10,bell(392,1.1),-19,"колокол города");cue(a+1.0,gull(.3,1650),-21,"чайка",-.5)
    if n=="И он танцует":cue(a+.35,wh(.5),-11,"взмах");cue(a+.80,splash(.9,1.2),-9,"шаг по воде")
    if n in("Танец: великан","Танец: великан 2","Танец: все"):feet(s,-12)
    if n=="Всё подпрыгнуло":cue(a+.02,creak(.6,20,40),-15,"дома");[cue(a+x,crash(.4),-15,"всё упало") for x in(.36,)];cue(a+.05,cheer(.6,.05,.2,.4),-17,"люди")
    if n=="Все держатся":cue(a,slide(d),-11,"всё едет");cue(a+.1,creak(.5,24,60),-14,"столб")
    if n=="Вокруг океан":cue(a,wave(d+.3),-11,"океан");cue(a+.3,gull(.36,1400),-20,"чайка",-.3)
    if n=="Суша одна":cue(a+.2,bell(392,1.),-18,"колокол города")
    if n=="День":cue(a+.3,splash(.8,1.),-13,"шаг по воде")
    if n=="И ночь":cue(a+.05,horn(.9),-15,"гудок маяка");cue(a+.35,splash(.8,1.),-15,"шаг по воде")
    if n=="Улицы ездят":cue(a,slide(.85),-9,"улица едет",-.4);cue(a+.85,slide(.9),-9,"улица едет",.4);cue(a+.1,creak(1.4,16,40),-14,"дома")
    if n=="Аптека в пекарню":cue(a,slide(.88),-9,"аптека едет",.5);cue(a+.86,crash(1.1),-4.5,"врезалась");cue(a+.86,bell(784,.7),-15,"колокольчик");[cue(a+.95+.09*k,pop(380+60*k,900+80*k),-17,"булки",r.uniform(-.4,.4)) for k in range(6)]
    if n=="Булочки по рецепту":cue(a+.35,clack(),-12,"печать");cue(a+1.05,ding(1175,.7),-15,"касса")
    if n=="Почтальон":[cue(a+.05+.17*k,step(130),-15,"бежит") for k in range(13)];cue(a+.05,slide(1.0),-13,"дом едет",.4);cue(a+1.15,slide(1.2),-13,"дом едет",-.4);cue(a+1.05,sweep(.3,700,420,1.),-19,"эх")
    if n=="Суп из шланга":[cue(a+x,slurp(.30),-14,"хлюпает",p) for x,p in((.10,-.4),(.45,.1),(.80,.4),(1.05,-.2))]
    if n=="Урок держаться":cue(a+.02,bell(880,.6),-13,"звонок");cue(a+.10,wave(d-.1),-14,"ветер");[cue(a+.3+.4*k,creak(.25,30,60),-18,"столбы") for k in range(4)]
    if n=="Попадает в ритм":cue(a,slide(.9),-14,"все едут",-.4);cue(a+.9,slide(.9),-14,"все едут",.4);[cue(a+.05+.49*k,boom(60,.2,16),-15,"бабушка в ритм") for k in range(4)]
    if n=="Девяносто":cue(a+.40,ding(1568,.7),-12,"подмигнула")
    if n in("Танец: бабушка","Танец: на носу"):[cue(a+x,boom(52,.25),-17,"шаги") for x in steps("hum/grid_3d.npz",s["drop"][1],d)]
    if n=="Одно правило":[cue(a+x,snap(),-19,"грозит пальцем") for x in np.arange(.15,1.7,.314)]
    if n=="Не говорит":cue(a+.30,zipper(.36),-11,"рот на замок");cue(a+1.05,ding(587,.8),-19,"тайна")
    if n=="Не научилась ходить":cue(a+.35,pop(400,900),-15,"встала");cue(a+.95,slide(.6),-14,"земля поехала");cue(a+1.05,sweep(.4,1250,820,1.),-20,"ой");cue(a+1.60,thumpw(),-8,"шлёп")
    if n=="Не научишься":cue(a+.1,slide(1.5),-16,"земля едет");cue(a+.5,sweep(.6,440,300,1.2),-20,"грустно")
    if n=="Полез в ухо":[cue(a+.05+.42*k,creak(.32,18,44),-13,"верёвка") for k in range(4)];cue(a,wave(d),-17,"ветер")
    if n=="Стояло радио":cue(a+.02,crackle(d),-17,"треск");cue(a+.4,bub(700),-20,"капля",.4)
    if n=="Одну песню":cue(a,crackle(d),-19,"треск")
    if n=="Выключил":cue(a,crackle(OFF),-19,"треск");cue(a+OFF,click(),-1.5,"щёлк");cue(a+OFF,sweep(.35,900,60,1.),-9,"погасло")
    if n=="Великан замер":cue(a,boom(26,1.2,2.4),-7,"замер");cue(a+.15,wave(1.0),-19,"вода")
    if n=="Земля встала":cue(a,slide(.45),-13,"дома доехали");cue(a+.30,clack(),-9,"встали");cue(a+.34,creak(.35,12,20),-15,"встали");cue(a+.95,chirp(3300,.10),-18,"птичка",.4)
    if n=="Сестра пошла":[cue(a+.04+.31*k,pop(300+40*k,640+70*k),-14,"шажок") for k in range(4)];cue(a+.05,chord(((659,.5),(988,.4)),1.),-18,"чудо")
    if n=="Сама":cue(a,cheer(.95,.04,.4),-11,"ура");cue(a+.28,braam(.9,36.7),-15,"бабушка поняла")
    if n=="Доел":[cue(a+x,gulp(),-14,"пьют",p) for x,p in((.12,-.4),(.42,.1),(.70,.4),(.95,-.1))]
    if n=="Дно":cue(a+.06,ding(1318,1.1),-12,"дно");cue(a+.50,boom(34,.9,3),-11,"дно")
    if n=="Поехало вниз":cue(a,rumble(d,.5,.1),-8,"земля наклоняется");[cue(a+.30+.14*k,slide(.6),-13,"миски",.3) for k in range(3)];cue(a+1.30,crash(.6),-9,"миски упали",.5);cue(a+.12,creak(1.6,10,34),-12,"дома")
    if n=="Засыпал":cue(a+.05,yawn(1.15),-9,"зевает");cue(a+1.05,rumble(.5,.1,.2),-14,"клюёт носом")
    if n=="Не для танцев":[cue(a+x,wipe(.24),-13,"стирает пыль") for x in(.38,.66)];cue(a+.95,chord(((311,.8),(370,.6),(466,.5)),1.),-10,"будильник")
    if n=="Будила":cue(a+.05,snore(1.1),-10,"храпит")
    if n=="Сто лет не спал":cue(a,rumble(d,.4,.3),-9,"уходит под воду");[cue(a+.15+.16*k,bub(r.uniform(260,520),.12),-16,"пузыри",r.uniform(-.5,.5)) for k in range(14)];cue(a+.2,wave(2.0),-12,"вода")
    if n=="Не включалось":[cue(a+.04+.07*k,click(),-13,"крутит ручку") for k in range(8)];[cue(a+.83+.42*k,thumpw(),-6,"бьёт по радио") for k in range(2)];cue(a+.80,crackle(.5),-14,"искрит")
    if n=="Вода до пекарни":cue(a,splash(1.5,1.7),-7,"вода в городе");cue(a+.3,wave(1.3),-10,"вода в городе");cue(a+.45,sweep(.5,900,1350,1.),-20,"крик",-.4)
    if n=="На нос":[cue(a+.04+.165*k,step(120),-14,"бежит") for k in range(8)];cue(a,snore(1.3,22),-14,"храпит")
    if n=="Перед глазом":cue(a+.05,snore(1.3,22),-10,"храпит");heart(a+.2,2,.55,-11)
    if n=="Чему учила":heart(a+.10,3,.52,-10);cue(a+.45,breathe(.6,True,300,1500),-17,"выдох")
    if n=="Глаз открылся":cue(a+.12,sl(.4),-7,"веко");cue(a+.36,boom(30,1.1,2.6),-5,"глаз");cue(a+.38,chord(((784,.6),(1175,.5),(1568,.4)),1.),-13,"глаз")
    if n=="Великан встал":cue(a+.10,splash(1.7,2.),-3,"встаёт");cue(a+.12,rumble(1.2,.1,.5),-9,"встаёт");cue(a+.45,cheer(1.1,.1,.4),-12,"ура")
    if n=="По очереди":[cue(a+x,thumpw(),-14,"прыгает") for x in(.52,1.20,1.88)]
    if n=="Без выходных":[cue(a+x,boom(64,.2,14),-16,"топчется") for x in(.2,.85)]
    if n=="Танец: смена":cue(a+.02,cheer(1.2,.05,.6),-15,"толпа");[cue(a+x,boom(52,.25),-17,"шаги") for x in steps("hum/just_3d.npz",s["drop"][1],d)]
    if n=="Вторая макушка":[cue(a+.10+.12*k,clack(),-20,"труба") for k in range(3)];cue(a+.5,gull(.4,1350),-19,"чайка",.4);cue(a+1.3,boom(38,1.2,2.6),-13,"увидел")
    if n=="С домами":cue(a+.05,wipe(.14),-18,"фокус");cue(a+.30,wipe(.10),-19,"фокус")
    if n=="По крыши":cue(a,wave(d+.2),-12,"вода");cue(a+.25,bell(262,1.4),-15,"набат",.3);cue(a+.95,bell(262,1.4),-16,"набат",.3)
    if n=="Кто-то выключил":cue(a+.76,splash(1.1,1.2),-9,"ушли под воду");cue(a+.80,under(d-.80),-10,"под водой");[cue(a+.95+.2*k,bub(r.uniform(180,420),.14),-19,"пузыри",r.uniform(-.4,.4)) for k in range(11)];cue(a+1.55,whale(1.6),-11,"спит")
def bg_sea(fn,lev=-23):
    w=np.stack([lpf(hpf(rng.normal(0,1,k_.N),120),1500),lpf(hpf(rng.normal(0,1,k_.N),120),1500)],1);w/=np.sqrt((w**2).mean());k_.A+=w*(env(fn)*(.55+.45*np.sin(tau*.31*k_.t)**2))[:,None]*db(k_.vl+lev)
SET=lambda s:s["set"]
bg_sea(lambda s:1. if SET(s)=="sea" else .5 if s["name"] in("Вторая макушка","По крыши","Вода до пекарни","На нос","Перед глазом","Чему учила") else 0)
bg_people(lambda s:.0 if s["name"] in("Земля встала",) else {"cr":.8}.get(s.get("crowd"),0),-20.5);bg_wind(lambda s:.55 if SET(s)=="town" else .8 if SET(s)=="face" else .1);bg_crickets(lambda s:1. if s["night"] else 0,-20)
master()
