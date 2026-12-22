"""Звук серии 14 «Опять 31 декабря»"""
import sys;sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep14")
from snd import *
from world import *
exec(open("/home/claude/ep14/cuts.py").read())
V_="/home/claude/ep14/voice"
E=load(V_,dict(skib=("hum/lb_rom.mp4",3.0,6.2),jbr=("hum/jbr_dtw.mp4",4.2,8.6),tree=("hum/xmas_vibes.mp4",3.6,6.2),beast=("hum/rock_beast.mp4",19.9,4.3),last=("hum/xmas_jj.mp4",3.4,8.2)))
voice();music();sh=k_.sh;at_=lambda n,x=0.:sh[n]["t"]+x
melody([(at_("Потом спина",.05),at_("Потом спина",.75)),(at_("Переглянулись",.10),at_("Переглянулись",.95))])
r=np.random.default_rng(14)
def tick(hi=True,k=1.):u=U(.09);f=2350 if hi else 1750;return fade(nz(.09,1800,8200)*np.exp(-95*u)*.8+np.sin(tau*f*u)*np.exp(-70*u)*.8+np.sin(tau*f*.31*u)*np.exp(-46*u)*.7*k,.0004,.02)
def crunchs(d=.16):          # скрип снега под ногой
    x=np.zeros(ix(d))
    for a in np.sort(r.uniform(0,d*.7,14)):i=ix(a);c=fade(nz(.03,700,5200)*np.exp(-90*U(.03)),.0004,.008)*r.uniform(.4,1.2);m=min(len(c),len(x)-i);x[i:i+m]+=c[:m]
    return fade(x+nz(d,300,1500)*.35*np.exp(-14*U(d)),.002,.03)
def rip(d=.32):
    u=U(d);return fade(nz(d,1300,8800)*(.35+.65*(r.random(len(u))>.6))*np.interp(u,[0,.03,d*.8,d],[0,.8,1,0])*(.6+.4*np.sin(tau*38*u)),.002,.03)
def sleigh(d=.5,n=7):
    x=np.zeros(ix(d))
    for i in range(n):a=i*d/n;k=ix(a);u=U(.16);c=sum(np.sin(tau*f*u+f)*np.exp(-26*u) for f in(5200,6350,7480,8900))*.25;m=min(len(c),len(x)-k);x[k:k+m]+=c[:m]*(1 if i%2==0 else .6)
    return fade(x,.001,.05)
def firework():
    u=U(1.1);x=boom(52,.7,7);y=fade(nz(1.1,900,7800)*np.exp(-4.6*u)*(.35+.65*(r.random(len(u))>.86)),.002,.2);y[:len(x)]+=x*1.4;return room(y,.7,.3)
def splat():u=U(.34);return fade(nz(.34,160,1500)*np.exp(-13*u)*(1+.6*np.sin(tau*38*u))+np.sin(tau*np.cumsum(np.interp(u,[0,.34],[240,90]))/S)*np.exp(-11*u)*.5,.002,.06)
def wah(f,d=.42):u=U(d);g_=f*np.interp(u,[0,d],[1,.955]);x=sum(np.sin(tau*np.cumsum(g_*m)/S)*a for m,a in((1,1),(2,.6),(3,.42),(4,.25),(5,.15)));return room(fade(lpf(x,1100)*np.interp(u,[0,.04,d*.7,d],[0,1,.8,0])*(1+.12*np.sin(tau*5.5*u)),.006,.08),.7,.3)
def whine(d=.6,a=760,b=430):u=U(d);f=np.interp(u,[0,d*.25,d],[a*.85,a,b]);return room(fade((np.sin(tau*np.cumsum(f*(1+.02*np.sin(tau*7*u)))/S)+.35*np.sin(tau*np.cumsum(2*f)/S))*np.interp(u,[0,.06,d-.15,d],[0,1,.7,0]),.01,.1),.7,.3)
def chord(fs,d=1.6):return room(sum(ding(f,d)*a for f,a in fs),.9,.3)
def pad(fs,d=2.2):u=U(d);x=sum(np.sin(tau*f*u+f)*(1+.3*np.sin(tau*.7*u+f))*.5+np.sin(tau*f*2.003*u)*.18 for f in fs);return room(fade(x*np.interp(u,[0,.35,d-.5,d],[0,1,.8,0]),.02,.3),.95,.5)
def howl(d=1.6):u=U(d);f=np.interp(u,[0,d*.45,d],[310,520,360]);n=nz(d,200,1500);return room(fade((np.sin(tau*np.cumsum(f*(1+.015*np.sin(tau*3*u)))/S)*.35+n*.6)*np.interp(u,[0,d*.4,d],[0,1,.1]),.05,.3),.95,.5)
def quack():u=U(.20);f=np.interp(u,[0,.05,.20],[520,760,430]);return fade(lpf(np.sign(np.sin(tau*np.cumsum(f)/S)),2600)*np.interp(u,[0,.02,.15,.2],[0,1,.7,0]),.002,.03)
def sob(d=.5,f=430):u=U(d);return room(fade((np.sin(tau*np.cumsum(f*(1+.06*np.sin(tau*9*u)))/S)+.4*np.sin(tau*np.cumsum(2*f*(1+.06*np.sin(tau*9*u)))/S))*(.55+.45*np.sign(np.sin(tau*9*u)))*np.interp(u,[0,.05,d-.12,d],[0,1,.6,0]),.01,.08),.7,.3)
MC={"skib":"hum/skib_3d.npz","jbr":"hum/jbr_3d.npz","tree":"hum/vib_3d.npz","beast":"hum/tree2_3d.npz","last":"hum/jj_3d.npz"}
feet=lambda s,fn,g,name:[cue(s["t"]+x,fn(),g,name,r.uniform(-.2,.2)) for x in steps(MC[s["drop"][0]],s["drop"][1],s["dur"])]
for s in E["shots"]:
    a,d,n=s["t"],s["dur"],s["name"]
    if n=="Хук":[cue(a+x,tick(i%2==0),-12,"часы") for i,x in enumerate((.05,.55,1.0))];cue(a+.45,roar(.6,52),-13,"старый год")
    if n=="Сам не уходит":[cue(a+x,crunchs(.22),-11,"буксуют",-.4) for x in(.12,.45,.80,1.15,1.45)];cue(a+.35,roar(.9,50,60,620),-13,"не уйду")
    if n=="Надо перетанцевать":[(cue(a+x,clack(),-9,"хлопок"),cue(a+x,boom(52,.4,9),-7,"хлопок")) for x in(.362,.846,1.329) if x<d-.05]
    if n=="До полуночи":[cue(a+x,tick(i%2==0),-10+.4*i,"стрелка") for i,x in enumerate(np.arange(.04,d-.05,.115))]
    if n in("Танец: старый год","Танец: как сумасшедший"):feet(s,lambda:boom(32,.7,4.8),-7.5,"великан");cue(a,cheer(1.0,.1,.5),-20,"город")
    if n=="Не успели":cue(a+.01,bell(147,2.6),-5,"куранты");[cue(a+x,firework(),-13,"салют",p) for x,p in((.08,-.5),(.30,.5))]
    if n=="Опять тридцать первое":[(cue(a+x-.06,rip(),-9,"сорвал лист"),cue(a+x+.12,wh(.35),-16,"лист")) for x in(.50,1.12)]
    if n=="Девятый раз подряд":cue(a+.56,clack(),-8,"шлёп");cue(a+.58,nz(.12,900,5200)*np.exp(-30*U(.12)),-14,"шлёп");cue(a+1.05,breathe(.5,True,240,1500),-14,"вздох")
    if n=="Мандарины кончились":cue(a+.20,clack(),-15,"ящик",-.2);cue(a+.45,clack(),-17,"ящик",.2);cue(a+1.0,wah(247,.45),-14,"пусто")
    if n=="Оливье лопатой":[cue(a+x,splat(),-11,"оливье") for x in(.06,1.12)];cue(a+.62,ding(2100,.25),-21,"лопата")
    if n=="Бабушке подарили носки":cue(a+1.00,pop(260,700),-13,"крышка");cue(a+1.28,sl(.35),-15,"носки");cue(a+1.55,wah(262,.26),-15,"носки");cue(a+1.80,wah(247,.36),-15,"носки")
    if n=="Мэр читает поздравление":cue(a+.04,fade(np.sin(tau*2850*U(.32))*np.interp(U(.32),[0,.1,.32],[0,1,0]),.01,.1),-21,"микрофон");[cue(a+x,nz(.10,1800,7600)*np.exp(-30*U(.10)),-20,"бумага",-.3) for x in(.5,1.1,1.6)]
    if n=="Он уже плачет":cue(a+.10,sob(.5,440),-13,"плачет");cue(a+.68,sob(.42,410),-13,"плачет")
    if n=="Выходили все":[(cue(a+.42+.22*i,thumpw(),-8,"вышли",(i-1)*.4),cue(a+.42+.22*i,ding(784*(1.19**i),.5),-17,"вышли",(i-1)*.4)) for i in range(3)];cue(a+.05,sleigh(.9,9),-17,"бубенцы")
    if n=="Снегурочка":cue(a+.36,chord(((1568,.6),(2093,.5)),.7),-12,"подмигнула");cue(a+.40,sleigh(.35,5),-16,"бубенцы")
    if n=="Танец: Снегурочка":feet(s,crunchs,-13,"шаги");cue(a,cheer(1.2,.1,.6),-18,"город")
    if n=="Ёлка":cue(a+.30,thumpw(),-4,"встала");cue(a+.31,nz(.9,1800,8800)*np.exp(-4.5*U(.9)),-11,"иголки")
    if n=="Танец: ёлка":feet(s,crunchs,-13,"шаги");[cue(a+x,nz(.18,2200,9000)*np.exp(-16*U(.18)),-20,"иголки",r.uniform(-.4,.4)) for x in np.arange(.13,d-.2,.52)]
    if n=="Дед Мороз дольше всех":[cue(a+x,crunchs(.2),-11,"шаг") for x in(.10,.53,.93)];[cue(a+x,clack(),-15,"посох",.2) for x in(.10,.93)];cue(a+1.20,snap(),-10,"размял шею",-.2);cue(a+1.45,snap(),-10,"размял шею",.2)
    if n=="Танец: Дед Мороз":feet(s,crunchs,-12,"шаги");cue(a+.9,thumpw(),-11,"прыжок");cue(a,cheer(1.6,.1,.6),-17,"город")
    if n=="Потом спина":cue(a+.13,snap(),-4,"спина");cue(a+.15,creak(.45,26,60),-8,"спина");cue(a+.17,snap(),-7,"спина");cue(a+.50,whine(.65,300,180),-12,"ой")
    if n=="Без минуты двенадцать":[cue(a+x,tick(i%2==0),-6,"часы") for i,x in enumerate((.04,.34,.64,.94))];cue(a+.02,boom(36,.8,4),-9,"часы")
    if n in("Как сумасшедший","Ближе всех"):[cue(a+x,boom(32,.7,4.8),-11,"великан") for x in (steps(MC["skib"],SB0,d) if n[0]=="К" else np.arange(.02,d-.1,.952))]
    if n=="Он не смеётся":cue(a+.35,braam(1.1,49),-15,"не смеётся");cue(a+.95,whine(.7,210,150),-15,"старый год")
    if n=="Косится на дверь":cue(a+.42,creak(.95,7,15),-8,"дверь",.4);cue(a+.50,howl(.95),-17,"сквозняк",.4)
    if n=="Куда уходят годы":cue(a+.10,rumble(.9,.2,.4,120),-13,"наклонился");cue(a+1.05,breathe(.6,True,90,620),-13,"дыхание")
    if n=="Пожал плечами":cue(a+.38,sl(.55),-13,"плечи");cue(a+.95,breathe(.5,True,90,560),-13,"вздох")
    if n=="Никто не возвращался":cue(a+.05,creak(1.5,6,13),-8,"дверь");cue(a+.02,howl(1.9),-9,"темнота");cue(a+.10,braam(1.5,30.9),-14,"темнота")
    if n=="Не вредный":[cue(a+x,pop(f,f*1.6),-19,"дети",p) for x,f,p in((.10,620,-.4),(.28,760,.4),(.62,680,-.3))]
    if n=="Ему было страшно":[cue(a+x,snap(),-19,"зубы",r.uniform(-.2,.2)) for x in np.arange(.55,d-.05,.066)];heart(a+.30,3,.40,-9)
    if n=="Не стал перетанцовывать":[cue(a+x,crunchs(.2),-13,"шаг") for x in(.08,.44,.80,1.16)]
    if n=="За велосипед":[cue(a+x,ding(2093,.55),-12,"звонок") for x in(.72,.86)]
    if n=="За каникулы":cue(a+.58,quack(),-12,"утка");cue(a+.84,quack(),-14,"утка")
    if n=="Все дома":cue(a+.30,chord(((523,.6),(659,.5),(784,.45)),1.6),-16,"все дома")
    if n=="Бабушка подумала":[cue(a+x,tick(i%2==0),-13,"думает") for i,x in enumerate((.10,.52,.94,1.32))]
    if n=="За носки":cue(a+.24,chord(((784,.6),(988,.5),(1319,.4)),1.1),-13,"носки!");cue(a+.35,cheer(.8,.1,.4),-16,"город")
    if n=="Растрогался":cue(a+.30,pop(1500,700),-15,"слеза");cue(a+.48,breathe(.38,False,420,2600),-9,"шмыгнул");cue(a+.10,pad((262,330,392),1.6),-17,"тепло")
    if n=="Последнюю минуту":cue(a+.35,rumble(.8,.2,.3,130),-10,"встаёт");cue(a+1.02,thumpw(),-6,"встал")
    if n.startswith("Танец: все вместе"):feet(s,lambda:boom(46,.4,8),-13,"пляшут");feet(s,crunchs,-14,"пляшут");cue(a,cheer(2.2,.1,.8),-16,"город")
    if n=="Двенадцать":cue(a+.01,bell(147,3.4),-3,"куранты");[cue(a+x,firework(),-12,"салют",p) for x,p in((.10,-.5),(.42,.5),(.75,-.1))]
    if n=="Снял шапку":cue(a+.46,sl(.55),-11,"снял шапку");[cue(a+x,firework(),-15,"салют",p) for x,p in((.05,.5),(.55,-.4))]
    if n=="Сам пошёл к двери":[(cue(a+x,boom(29,1.0,3.4),-4,"шаг великана"),cue(a+x,crunchs(.3),-12,"шаг великана")) for x in(.35,.85,1.35)];[cue(a+x,firework(),-17,"салют",p) for x,p in((.10,-.5),(.9,.4))];cue(a+.2,cheer(1.3,.2,.6),-19,"город")
    if n=="Стоял новый":cue(a+.06,pad((294,370,440,587),2.6),-13,"тепло");cue(a+.95,chord(((1175,.5),(1480,.4)),.8),-16,"новый");cue(a+1.32,pop(900,1300),-19,"моргнул")
    if n=="Мне по колено":cue(a+.42,pop(420,880),-15,"опустил глаза");cue(a+.62,chirp(1500,.10,1.5),-18,"новый")
    if n=="Посмотрел на нас":[cue(a+x,pop(700,1000),-19,"смотрит",p) for x,p in((.04,-.4),(.72,.4),(1.22,0))]
    if n=="Тоже выгоните":cue(a+1.30,whine(.42,960,760),-15,"новый")
    if n=="Переглянулись":[cue(a+x,pop(f,f*1.35),-17,"переглянулись",p) for x,f,p in((.24,520,-.4),(.60,440,.4),(.92,390,0))];cue(a+.1,howl(.9),-22,"тишина")
    if n=="Через год поговорим":cue(a+.95,chord(((587,.6),(740,.5),(880,.45),(1175,.35)),2.2),-13,"поговорим");cue(a+1.2,chirp(1700,.10,2),-17,"смеётся");cue(a+1.36,chirp(1900,.10,2),-17,"смеётся")
    if n=="Часы пошли":[cue(a+x,tick(i%2==0,.6),-7,"часики") for i,x in enumerate((.04,.34,.64,.94))];cue(a+.94,ding(1568,.5),-15,"часики")
bg_people(lambda s:{"Хук":.6,"Сам не уходит":.7,"Не успели":.9,"Ближе всех":.4,"Последнюю минуту":.4,"Снял шапку":.8,"Сам пошёл к двери":.7}.get(s["name"],.3 if s["name"].startswith(("Танец","Выход","Дед","Мэр")) else 0),-22)
bg_wind(lambda s:.5 if s["set"]=="cal" else 1.6 if s["name"] in("Никто не возвращался","Косится на дверь") else .9)
bg_hum(lambda s:.7 if s["name"] in("Никто не возвращался","Без минуты двенадцать") else 0)
master()
