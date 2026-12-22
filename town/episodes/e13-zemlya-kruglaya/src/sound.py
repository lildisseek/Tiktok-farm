"""Звук серии 13 «Земля круглая»"""
import sys;sys.path.insert(0,"/home/claude/town")
from snd import *
V_="/home/claude/ep13/voice"
E=load(V_,dict(run=("hum/run_boo.mp4",2.6,6.3),ras=("hum/rasp_isaac.mp4",24.4,7.7),sta=("hum/rasp_isaac.mp4",36.8,7.8),tok=("hum/tokyod.mp4",7.2,6.2),whip=("hum/whipnn.mp4",1.0,8.0)))
voice();music();sh=k_.sh;at_=lambda n,x=0.:sh[n]["t"]+x
melody([(at_("Угадай почему",.45),at_("Угадай почему",1.35)),(at_("Наш встал",.55),at_("Кто-то включил музыку",.86)),(at_("Расстроились",1.9),at_("Расстроились",2.6))])
r=np.random.default_rng(13)
def slurp(d=.6):u=U(d);return fade(nz(d,500,3200)*(.5+.5*np.sign(np.sin(tau*(18+14*u)*u)))*np.interp(u,[0,.08,d-.1,d],[0,1,.9,0])+.35*np.sin(tau*np.cumsum(300+500*u/d)/S)*np.interp(u,[0,d],[.2,1]),.01,.04)
def snipf():return np.concatenate([fade(nz(.035,2600,9500)*np.exp(-70*U(.035)),.0005,.008),np.zeros(ix(.045)),fade(nz(.05,1800,8800)*np.exp(-55*U(.05))+.4*np.sin(tau*3100*U(.05))*np.exp(-60*U(.05)),.0005,.01)])
def spring(f=230):u=U(.28);return fade(np.sin(tau*np.cumsum(f*(1+.55*np.sin(tau*13*u)*np.exp(-6*u))*(1+.8*u))/S)*np.exp(-9*u)+.2*nz(.28,1200,4200)*np.exp(-20*u),.002,.03)
def screech(d=.5):u=U(d);return fade((np.sin(tau*np.cumsum(1750+260*np.sin(tau*5*u)+120*np.sin(tau*31*u))/S)*.35+nz(d,1500,3400)*.8)*np.interp(u,[0,.07,d-.14,d],[0,1,.8,0]),.01,.06)
def whine(d=.6,a=760,b=430):u=U(d);f=np.interp(u,[0,d*.25,d],[a*.85,a,b]);return room(fade((np.sin(tau*np.cumsum(f*(1+.02*np.sin(tau*7*u)))/S)+.35*np.sin(tau*np.cumsum(2*f)/S))*np.interp(u,[0,.06,d-.15,d],[0,1,.7,0]),.01,.1),.7,.3)
def crunch(d=.7):u=U(d);x=nz(d,120,3800)*np.exp(-5*u)*.5
def crunch(d=.7):
    u=U(d);x=nz(d,120,2600)*np.exp(-5*u)*.6
    for a in r.uniform(0,d*.75,22):i=ix(a);c=fade(nz(.05,300,6200)*np.exp(-60*U(.05)),.0004,.01)*r.uniform(.4,1.4);m=min(len(c),len(x)-i);x[i:i+m]+=c[:m]
    return room(fade(x,.001,.1),.5,.25)
def chord(fs,d=1.6):return room(sum(ding(f,d)*a for f,a in fs),.9,.3)
def pad(fs,d=2.2):u=U(d);x=sum(np.sin(tau*f*u+f)*(1+.3*np.sin(tau*.7*u+f))*.5+np.sin(tau*f*2.003*u)*.18 for f in fs);return room(fade(x*np.interp(u,[0,.35,d-.5,d],[0,1,.8,0]),.02,.3),.95,.5)
def skid(d=.55):u=U(d);return fade(nz(d,180,2600)*np.interp(u,[0,.05,d*.7,d],[0,1,.6,0])+.5*rumble(d,.02,.1,140),.01,.08)
def servo(d,f0=240,f1=420,g=.35):u=U(d);f=np.interp(u,[0,d*.3,d*.8,d],[f0,f1,f1*.96,f0*.8]);return fade((np.sign(np.sin(tau*np.cumsum(f)/S))*.35+np.sin(tau*np.cumsum(f*2.01)/S)*.4+nz(d,900,4200)*g)*np.interp(u,[0,.04,d-.05,d],[0,1,.9,0]),.01,.04)
def splat():u=U(.4);return fade(nz(.4,160,1500)*np.exp(-13*u)*(1+.6*np.sin(tau*38*u))+np.sin(tau*np.cumsum(np.interp(u,[0,.4],[260,80]))/S)*np.exp(-10*u)*.6,.002,.06)
def wah(f,d=.42):u=U(d);g_=f*np.interp(u,[0,d],[1,.955]);x=sum(np.sin(tau*np.cumsum(g_*m)/S)*a for m,a in((1,1),(2,.6),(3,.42),(4,.25),(5,.15)));return room(fade(lpf(x,1100)*np.interp(u,[0,.04,d*.7,d],[0,1,.8,0])*(1+.12*np.sin(tau*5.5*u)),.006,.08),.7,.3)
MC={"run":"hum/run_3d.npz","ras":"hum/ras1_3d.npz","sta":"hum/ras2_3d.npz","tok":"hum/tok_3d.npz","whip":"hum/whip_3d.npz"}
feet=lambda s,fn,g,name:[cue(s["t"]+x,fn(),g,name,r.uniform(-.2,.2)) for x in steps(MC[s["drop"][0]],s["drop"][1],s["dur"])]
def tread(s,per,fn,g,name,ph=0.,pan=0.):
    x=ph
    while x<s["dur"]-.05:cue(s["t"]+x,fn(),g,name,pan+r.uniform(-.1,.1));x+=per
HOP=.465
for s in E["shots"]:
    a,d,n=s["t"],s["dur"],s["name"]
    if n=="Хук":tread(s,HOP,lambda:boom(34,.5,6),-7,"бежит наш",.05);tread(s,HOP,lambda:boom(26,.8,4),-6,"бежит волк",.25);cue(a+.45,roar(.6,58),-9,"волк")
    if n=="На спине у монстра":tread(s,HOP,lambda:boom(38,.4,8),-12,"бежит",.1);cue(a+.1,cheer(1.0,.1,.3),-20,"жители")
    if n=="От монстра побольше":tread(s,HOP,lambda:boom(27,.7,4),-8,"волк бежит",.1);cue(a+.75,roar(.9,52),-8,"волк")
    if n=="Танец: бег":feet(s,lambda:boom(40,.35,9),-12,"шаги")
    if n=="Тот от ещё большего":tread(s,.60,lambda:boom(22,1.1,3),-4,"большой",.25);cue(a+.95,roar(1.0,40,45,620),-6,"большой")
    if n=="Никто не смотрит":tread(s,HOP,clack,-19,"доски");cue(a+.35,breathe(1.2,True,70,480),-9,"дыхание волка")
    if n=="Только назад":cue(a+.05,breathe(.45,False,260,1500),-14,"ахнули");heart(a+.30,2,.40,-11);tread(s,HOP,clack,-21,"доски")
    if n=="Суп через трубочку":cue(a+.12,slurp(.55),-12,"суп",-.2);cue(a+.85,slurp(.6),-12,"суп",.2);tread(s,HOP,clack,-19,"стол")
    if n=="Стрижёт в прыжке":[(cue(a+x-.30,pop(260,620),-13,"подпрыгнул"),cue(a+x,snipf(),-8,"чик",-.1),cue(a+x+.05,snipf(),-13,"чик",.1),cue(a+x+.38,thumpw(),-15,"приземлился")) for x in(.52,1.34)]
    if n=="Кровати с ремнями":tread(s,HOP,lambda:spring(r.choice([210,240,270])),-11,"пружины",.02);tread(s,HOP,clack,-20,"пряжки",.25)
    if n=="Рулит бабушка":cue(a,rumble(d,.05,.1,140),-14,"ход");cue(a+.30,creak(.4,18,36),-14,"руль")
    if n=="Пирогом на палке":cue(a+.35,breathe(.45,False,300,1700),-11,"нюхает");cue(a+.85,ding(1568,.5),-18,"пирог");tread(s,HOP,lambda:boom(36,.4,8),-13,"бежит")
    if n=="Танец: бабушка":feet(s,lambda:step(120),-15,"шаги");[cue(a+x,screech(.42),-16,"занос",p) for x,p in((.35,-.5),(1.27,.5),(2.18,-.5))]
    if n=="Дом на хвосте":cue(a+.05,sl(.9),-13,"хвост");tread(s,HOP,lambda:boom(36,.4,8),-13,"бежит",.1)
    if n=="Самый дешёвый":cue(a+.62,ding(1319,.8),-14,"цена");cue(a+.1,creak(.9,9,16),-17,"качается")
    if n=="Угадай почему":cue(a+.40,braam(1.2,36.7),-5,"волк");cue(a+.50,roar(.95,50),-6,"волк");cue(a+.20,sl(.6),-12,"отъезд")
    if n=="Был километр":cue(a+.28,clack(),-13,"указка");cue(a+1.5,snap(),-16,"мел");cue(a+1.9,snap(),-16,"мел")
    if n=="Сегодня два дома":cue(a,breathe(1.3,True,60,420),-6,"дыхание волка");cue(a+.70,beep(330,.10),-14,"один");cue(a+1.0,beep(262,.16),-13,"два");tread(s,HOP,lambda:boom(26,.7,4),-9,"волк")
    if n=="Откусил школу":cue(a+.20,sl(.75),-9,"бросок");cue(a+.30,roar(.65,56),-9,"волк");cue(a+.98,crash(1.1),-2.5,"укус");cue(a+.98,crunch(.8),-4,"хруст");cue(a+1.45,crunch(.5),-11,"жуёт")
    if n=="Никто не расстроился":cue(a+.10,chirp(2500,.12,2),-19,"тишина",.4);cue(a+.98,pop(500,1200),-13,"улыбнулись");cue(a+1.05,cheer(.6,.05,.2),-13,"дети")
    if n=="Танец: дети":feet(s,lambda:step(130),-15,"шаги");cue(a,cheer(1.2,.1,.6),-17,"дети")
    if n=="Дедова труба":cue(a+.30,sweep(.25,420,760,2),-17,"труба");cue(a+.62,clack(),-12,"щёлк")
    if n=="Волку в глаза":cue(a+.02,sl(.4),-14,"приблизил");heart(a+.35,3,.48,-11)
    if n=="Не на нас":cue(a+.30,sl(.6),-14,"обернулся");cue(a+.85,whine(.55,620,380),-14,"волк скулит")
    if n=="Он оглядывался":tread(s,HOP,lambda:boom(27,.7,4),-9,"волк бежит");cue(a+.55,whine(.7,680,360),-12,"волк скулит")
    if n=="За ним кто-то больше":tread(s,.575,lambda:boom(20,1.2,2.8),-2.5,"большой",.2);cue(a+.55,roar(1.0,38,40,560),-5,"большой")
    if n=="Тоже оглядывался":tread(s,.575,lambda:boom(22,.9,3.4),-9,"большой");cue(a+.60,whine(.7,380,210),-10,"большой скулит")
    if n=="Насчитал семерых":[(cue(a+.12+.19*i,beep(f,.09),-11,"счёт"),cue(a+.12+.19*i,boom(40-2.6*i,.5,5),-13+.9*i,"счёт")) for i,f in enumerate((523,587,659,784,880,1047,1175))]
    if n=="Закрывал полнеба":cue(a,braam(1.8,30.9),-5,"великан");cue(a,rumble(d,.2,.2,80),-6,"тень")
    if n=="Быстрее всех":[(cue(a+x,crash(.7),-7,"шаг великана"),cue(a+x,boom(22,1.0,3),-2,"шаг великана")) for x in(.26,.52,.78,1.04,1.30)]
    if n=="Чего никто не делал":[cue(a+x,step(110),-14,"шаг героя") for x in np.arange(.10,d-.2,.39)];[cue(a+x,breathe(.35,False,300,1700),-13,"ахнули",p) for x,p in((1.0,-.5),(1.25,.5),(1.75,-.4),(1.95,.4))];cue(a+.8,rumble(d-.8,1.8,.2,90),-13,"нельзя")
    if n=="Посмотрел вперёд":cue(a+.05,creak(.35,16,30),-14,"ящик");cue(a+.45,clack(),-12,"труба");cue(a+.55,wh(.4),-17,"ветер")
    if n=="Там была спина":heart(a+.05,3,.42,-10);cue(a+.35,braam(1.0,41.2),-13,"спина")
    if n=="Самая большая":cue(a,braam(1.5,32.7),-6,"великан");tread(s,.45,lambda:boom(22,1.0,3),-7,"великан",.1)
    if n=="Бежал перед нами":[(cue(a+x,crash(.8),-6,"шаг великана"),cue(a+x,boom(21,1.1,2.8),-1.5,"шаг великана")) for x in(.25,.72,1.18)]
    if n=="Оглядывался на нас":cue(a+.10,creak(.6,8,15),-14,"обернулся");cue(a+.62,whine(.9,300,170),-9,"великан испугался");heart(a+.9,2,.45,-12)
    if n=="Земля круглая":cue(a+.05,sl(1.5),-8,"отлетаем");cue(a+.35,pad((196,294,392,494),1.9),-11,"космос");cue(a+.85,chord(((784,.5),(988,.4),(1175,.35)),1.3),-15,"круглая")
    if n in("Никто не гнался","Убегали по кругу"):cue(a,pad((196,247,370),d+.2),-16,"космос");[cue(a+x,pop(300+40*(i%4),620+60*(i%4)),-21,"мелкие шаги",r.uniform(-.5,.5)) for i,x in enumerate(np.arange(.04,d-.1,.155))]
    if n=="Дёрнул пирог":cue(a+.10,creak(.3,20,34),-16,"схватил");cue(a+.52,wh(.4),-7,"дёрнул");cue(a+.55,creak(.4,14,40),-11,"удочка");cue(a+.62,sweep(.35,300,1100,1.2),-15,"пирог летит")
    if n=="Наш встал":cue(a+.12,skid(.6),-4,"тормозит");cue(a+.14,screech(.5),-13,"тормозит");cue(a+.70,thumpw(),-8,"встал");cue(a+.80,breathe(.3,False,300,1600),-14,"пирог!")
    if n=="Волк врезался":cue(a+.05,skid(.35),-11,"волк");cue(a+.40,crash(.8),-7,"бум");cue(a+.40,boom(32,.9,3.4),-6,"бум");cue(a+.46,whine(.3,900,600),-12,"ай")
    if n=="В волка третий":cue(a+.62,crash(.9),-7.5,"бум");cue(a+.62,boom(27,1.0,3),-6,"бум");cue(a+.68,splat(),-12,"огурец")
    if n=="Все семеро":[(cue(a+.10+.17*i,crash(.5+.05*i),-16+.5*i,"бум",(-1)**i*.3),cue(a+.10+.17*i,boom(36-2.2*i,.6,4),-13+.6*i,"бум")) for i in range(1,8)];cue(a+1.45,nz(1.2,1600,7000)*np.exp(-2.4*U(1.2)),-19,"пыль")
    if n=="Стало тихо":cue(a+.25,wh(.9),-21,"ветер");cue(a+.62,pop(700,900),-22,"моргнули",-.3);cue(a+.90,pop(600,800),-22,"моргнули",.3)
    if n=="Первый раз за сто лет":cue(a+.70,pop(800,1000),-17,"моргнул",.3);cue(a+.95,pop(500,650),-16,"моргнул",-.3);cue(a+1.25,breathe(.5,True,140,800),-16,"выдохнул")
    if n=="Кто-то включил музыку":cue(a+.10,servo(.4,200,260),-17,"робот");cue(a+.78,servo(.12,300,380),-15,"палец");cue(a+.86,clack(),-6,"щёлк");cue(a+.87,beep(988,.08),-11,"включил");cue(a+.96,sweep(.35,240,1200,.8),-15,"разгон")
    if n=="Танец: все семеро":feet(s,lambda:boom(30,.7,4.5),-8,"пляшут");cue(a,cheer(1.4,.1,.6),-17,"все")
    if n=="Танец: город":feet(s,lambda:step(110),-14,"пляшут");cue(a,cheer(2.4,.1,.6),-15,"все")
    if n=="Танец: планета":feet(s,lambda:boom(60,.3,11),-14,"пляшут");cue(a+.1,pad((220,330,440),2.6),-20,"космос")
    if n=="Бегаем по утрам":tread(s,.51,lambda:boom(46,.28,12),-14,"трусцой");[cue(a+x,chirp(f,.10,2),-18,"птицы",p) for x,f,p in((.25,2700,.5),(.45,3000,.5),(1.05,2500,-.5),(1.25,2850,-.5))]
    if n=="Для здоровья":cue(a+.35,ding(1760,.6),-14,"подмигнул");tread(s,.51,lambda:boom(46,.28,12),-16,"трусцой")
    if n=="Школу вернул":cue(a+.10,sl(.9),-11,"опускает");cue(a+1.02,thumpw(),-2.5,"поставил");cue(a+1.02,crash(.8),-6,"поставил");cue(a+1.12,splat(),-8,"слюни");cue(a+1.32,splat(),-13,"слюни",.4)
    if n=="Расстроились":[cue(a+x,wah(f,dd),-9,"расстроились") for x,f,dd in((.80,233,.32),(1.14,220,.32),(1.48,208,.32),(1.82,196,.85))]
bg_people(lambda s:{"pl":.55,"yd":.2}.get(s["set"],.25 if s["name"].startswith("Танец") else 0),-22);bg_wind(lambda s:.12 if s["set"]=="sp" else 1.25 if s.get("v") is None and s["set"] in("g","hd") else .8 if s.get("v") is None else .5);bg_hum(lambda s:.7 if s["set"]=="sp" else 0,-27)
master()
