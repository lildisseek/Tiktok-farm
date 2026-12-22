"""Звук серии 15 «Соседи снизу»"""
import sys;sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep15")
from snd import *
from world import *
exec(open("/home/claude/ep15/cuts.py").read())
V_="/home/claude/ep15/voice"
E=load(V_,dict(shuf=("hum/shuf_five.mp4",7.0,4.35),love=("hum/lovenw.mp4",2.2,7.8),stomp=("hum/stomperz.mp4",0,7.6),cwalk=("hum/cwalk.mp4",8.4,6.0),beat=("hum/beatit.mp4",6.6,8.3)))
voice();music();sh=k_.sh;at_=lambda n,x=0.:sh[n]["t"]+x
BT=.434
melody([(at_("Гараж подпрыгнул",.12),at_("Обратно не вернулся",.30)),(at_("Погас весь город",.38),at_("Попадал в такт",.55)),(at_("В полночь постучали",0.),at_("В полночь постучали",1.30)),(at_("Уже сверху",.95),at_("Уже сверху",2.5))])
r=np.random.default_rng(15)
def knock(big=1.,f=46):          # удар швабры в землю снизу: глухой, деревянный
    u=U(.6);return room(fade(np.sin(tau*(f*u+2.2*(1-np.exp(-34*u))))*np.exp(-8.5*u)*1.3+nz(.6,120,620)*np.exp(-24*u)*.9*big+nz(.6,900,3600)*np.exp(-90*u)*.30,.001,.08),.55,.22)
def debris(d=.7):
    x=np.zeros(ix(d))
    for a in np.sort(r.uniform(.02,d*.8,26)):i=ix(a);c=fade(nz(.03,1400,7800)*np.exp(-120*U(.03)),.0004,.008)*r.uniform(.3,1.)*np.exp(-2.2*a);m=min(len(c),len(x)-i);x[i:i+m]+=c[:m]
    return x
def tock():u=U(.12);return fade(nz(.12,1500,7600)*np.exp(-85*u)*.8+np.sin(tau*1180*u)*np.exp(-60*u)*.9+np.sin(tau*410*u)*np.exp(-42*u)*.7,.0004,.03)      # каблук
def soft():u=U(.16);return fade(nz(.16,180,1500)*np.exp(-26*u),.004,.05)                                # тапочек
def tick(hi=True):u=U(.09);f=2350 if hi else 1750;return fade(nz(.09,1800,8200)*np.exp(-95*u)*.8+np.sin(tau*f*u)*np.exp(-70*u)*.8,.0004,.02)
def pdown(d=1.1):u=U(d);f=np.interp(u,[0,d],[420,38]);return fade((np.sin(tau*np.cumsum(f)/S)+.5*np.sign(np.sin(tau*np.cumsum(f)/S))*.4)*np.interp(u,[0,.02,d*.7,d],[0,1,.6,0]),.004,.1)
def muffl(d=.7):u=U(d);x=sum(np.sin(tau*np.cumsum(f*(1+.05*np.sin(tau*5*u)))/S)*a for f,a in((210,1),(330,.6),(440,.4)));return fade(lpf(x*(.6+.4*np.sin(tau*3.2*u)),420)*np.interp(u,[0,.06,d-.1,d],[0,1,.8,0]),.01,.06)
def whine(d=.6,a=760,b=430):u=U(d);f=np.interp(u,[0,d*.25,d],[a*.85,a,b]);return room(fade((np.sin(tau*np.cumsum(f*(1+.02*np.sin(tau*7*u)))/S)+.35*np.sin(tau*np.cumsum(2*f)/S))*np.interp(u,[0,.06,d-.15,d],[0,1,.7,0]),.01,.1),.7,.3)
def chord(fs,d=1.6):return room(sum(ding(f,d)*a for f,a in fs),.9,.3)
def pad(fs,d=2.2):u=U(d);x=sum(np.sin(tau*f*u+f)*(1+.3*np.sin(tau*.7*u+f))*.5+np.sin(tau*f*2.003*u)*.18 for f in fs);return room(fade(x*np.interp(u,[0,.35,d-.5,d],[0,1,.8,0]),.02,.3),.95,.5)
def bark():u=U(.22);f=np.interp(u,[0,.04,.22],[420,640,260]);return fade((np.sign(np.sin(tau*np.cumsum(f)/S))*.5+nz(.22,400,2600)*.8)*np.interp(u,[0,.02,.12,.22],[0,1,.6,0]),.002,.04)
MC={k:f"hum/{k}_3d.npz" for k in("shuf","love","stomp","cwalk","beat")}
feet=lambda s,fn,g,name:[cue(s["t"]+x,fn(),g,name,r.uniform(-.2,.2)) for x in steps(MC[s["drop"][0]],s["drop"][1],s["dur"])]
ls=lambda v:list(v) if isinstance(v,(list,tuple)) else [v] if v is not None else []
for s in E["shots"]:
    a,d,n=s["t"],s["dur"],s["name"]
    if n=="Хук":cue(a,cheer(1.1,.05,.3),-15,"праздник");cue(a+.96,knock(1.2,40),-2,"швабра");cue(a+1.0,debris(.5),-14,"штукатурка")
    if n=="Нельзя танцевать":cue(a+.02,bell(220,2.4),-9,"десять");cue(a+.20,breathe(.35,False,300,1700),-13,"ахнули");[cue(a+x,tick(i%2==0),-15,"часы") for i,x in enumerate((.6,.95,1.3))]
    if n=="Снизу постучат":[(cue(a+x,knock(),-3,"стук снизу"),cue(a+x+.03,clack(),-15,"плитка")) for x in(.24,.50,.76)]
    if n=="Из-под земли":cue(a+.35,sl(1.2),-10,"вниз");cue(a+.6,rumble(1.1,.3,.4,130),-14,"земля")
    if n=="Шваброй":cue(a+.30,knock(1.3,42),-2.5,"швабра");cue(a+.33,debris(.6),-11,"штукатурка")
    if n=="Новый гараж":cue(a+1.62,chord(((784,.6),(988,.5),(1175,.45)),1.0),-14,"гараж");cue(a+1.7,cheer(1.1,.1,.5),-17,"гости")
    if n=="Танец: гараж":feet(s,lambda:step(120),-14,"шаги");cue(a,cheer(1.6,.1,.6),-17,"гости")
    if n=="Гараж подпрыгнул":cue(a+.17,knock(1.4,36),-1.5,"удар снизу");cue(a+.17,crash(.9),-9,"гараж");cue(a+.24,sweep(.8,240,1300,.8),-14,"полетел")
    if n=="Обратно не вернулся":cue(a+.05,sweep(1.0,1300,2600,1.0),-20,"улетает");cue(a+d-.42,ding(2637,.6),-13,"звёздочка")
    if n=="Мы шёпотом":[cue(a+x,soft(),-14,"на цыпочках",p) for x,p in zip(np.arange(.08,d,.21),(-.3,.1,-.1,.3)*3)];cue(a+.4,fade(nz(.45,2600,8200),.05,.2),-17,"тс-с")
    if n=="Горько в подушку":cue(a+.75,muffl(.75),-10,"горько");cue(a+1.45,muffl(.7),-10,"горько",.3);cue(a+.10,muffl(.5),-14,"горько",-.3)
    if n=="Все в тапочках":[cue(a+x,soft(),-12,"шарк",r.uniform(-.3,.3)) for x in np.arange(.05,d-.1,.18)]
    if n=="Собакам две пары":[cue(a+x,soft(),-13,"лапа") for x in(.10,.28)];cue(a+.52,pop(500,1100),-15,"тапочки");cue(a+1.2,muffl(.3),-13,"гав шёпотом")
    if n=="Дискотека в наушниках":[cue(a+x,soft(),-13,"шарканье",r.uniform(-.4,.4)) for x in np.arange(.06,d-.05,.235)]
    if n=="Танец: в наушниках":cue(a-.03,clack(),-13,"в наушники");feet(s,soft,-15,"шарканье")
    if n=="Сестре пять":cue(a+.72,breathe(.4,True,500,3200),-11,"задула");cue(a+1.05,muffl(.5),-14,"ура шёпотом")
    if n=="Подарили туфли":cue(a+.42,pop(260,700),-13,"крышка");cue(a+.50,chord(((1047,.6),(1319,.5),(1568,.45),(2093,.35)),1.3),-12,"туфли")
    if n=="С каблуками":[(cue(a+x,tock(),-5,"каблук"),cue(a+x,step(90),-13,"каблук")) for x in(.52,.92)]
    if n=="Десять ноль одна":[cue(a+x,tick(i%2==0),-12,"часы") for i,x in enumerate((.08,.35))];cue(a+.64,clack(),-7,"щёлкнула стрелка");cue(a+.66,braam(1.0,49),-15,"десять ноль одна")
    if n=="Танец: сестра":feet(s,tock,-8,"каблуки");feet(s,lambda:boom(52,.3,12),-12,"каблуки");cue(a+.1,breathe(.35,False,300,1700),-16,"ужас")
    if n=="Он постучал":[(cue(a+x,knock(),-3,"стук снизу"),cue(a+x+.02,debris(.4),-16,"штукатурка")) for x in(.22,.44,.66)]
    if n=="Топнула в ответ":[(cue(a+x,tock(),-3,"топнула"),cue(a+x,boom(48,.4,9),-7,"топнула"),cue(a+x+.03,debris(.4),-15,"штукатурка")) for x in(.52,.92,1.30)]
    if n=="Постучал громче":cue(a+.12,creak(.35,12,26),-16,"присел");cue(a+.42,wh(.25),-13,"замах");cue(a+.62,knock(1.6,34),1,"ещё громче");cue(a+.62,crash(1.0),-8,"ещё громче");cue(a+.66,debris(.7),-10,"штукатурка")
    if n=="Погас весь город":cue(a+.14,boom(30,1.0,3),-3,"город подпрыгнул");cue(a+.16,crash(.8),-10,"город подпрыгнул");cue(a+.40,pdown(.85),-8,"свет погас");cue(a+.40,clack(),-9,"рубильник")
    if n=="Все легли на пол":[cue(a+x,thumpw(),-10-i,"легли",p) for i,(x,p) in enumerate(((.22,0),(.28,-.4),(.34,.4),(.40,-.6),(.46,.6)))]
    if n=="Я послушал":heart(a+.10,2,.44,-11);cue(a+.5,knock(1.,44),-15,"слышно снизу")
    if n=="Три удара":[(cue(a+.16+k*BT,knock(1.1,46),-3 if k!=4 else -3,"такт"),cue(a+.16+k*BT+.02,debris(.3),-19,"штукатурка")) for k in(0,1,2,4,5,6)];[cue(a+.16+(k+.5)*BT,snap(),-19,"такт") for k in range(7)]
    if n=="Попадал в такт":[cue(a+k*BT-.02,knock(1.,46),-9,"такт") for k in(0,1,2) if k*BT<d-.1];cue(a+.55,ding(1568,.7),-13,"понял!")
    if n=="Стучит тише":cue(a+.10,creak(.7,8,15),-17,"табличка");[cue(a+x,chirp(2500,.10,2),-21,"сверчок",.5) for x in(.4,.6,1.4,1.6)]
    if n=="Стучал громче":cue(a+.62,wh(.35),-9,"перевернул");cue(a+.95,clack(),-6,"перевернул");cue(a+1.0,chord(((659,.6),(831,.5),(988,.45),(1319,.35)),1.4),-13,"громче!")
    if n=="Поднял люк":cue(a+.10,creak(.35,14,30),-11,"люк");cue(a+.34,clack(),-8,"люк");cue(a+.58,thumpw(),-8,"люк")
    if n in("Внизу великан","Один со шваброй"):[cue(a+x,soft(),-11,"тапочки великана") for x in np.arange(.2,d-.1,.52)]
    if n=="Один со шваброй":cue(a+.75,whine(.6,330,220),-15,"один")
    if n=="Танец: сосед":feet(s,lambda:boom(44,.4,8),-9,"сосед");feet(s,soft,-9,"тапочки")
    if n=="Сняли тапочки":cue(a+.48,wh(.4),-10,"тапочек");cue(a+.95,soft(),-12,"тапочек",.4)
    if n=="Весь город":[cue(a+x,wh(.35),-15,"тапочки",p) for x,p in((.05,-.4),(.14,.4),(.22,0))];cue(a+.1,cheer(.8,.05,.3),-13,"город")
    if n=="Даже собаки":[cue(a+x,pop(300+70*i,700+90*i),-13,"тапочек") for i,x in enumerate((.42,.48,.54,.60))];cue(a+.85,bark(),-9,"гав!");cue(a+1.05,bark(),-9,"гав!")
    if n=="Так громко":cue(a,cheer(2.1,.1,.5),-10,"город");[cue(a+x,boom(40,.5,7),-9,"топают") for x in np.arange(.2,d-.1,.43)]
    if n=="Танец: весь город":feet(s,lambda:step(110),-12,"топают");cue(a,cheer(2.6,.1,.6),-14,"город")
    if n=="Танец: город и сосед":feet(s,lambda:boom(38,.6,6),-8,"все вместе");cue(a,cheer(2.4,.1,.6),-15,"город")
    if n=="В полночь постучали":cue(a+.02,bell(147,3.0),-7,"полночь");[(cue(a+x,knock(1.2,52),-4,"опять стучат")) for x in(1.36,1.62,1.88)];cue(a+1.45,breathe(.35,False,300,1700),-14,"ахнули");cue(a+2.05,whine(.3,420,520),-15,"это не я")
    if n=="Уже сверху":[(cue(a+x,knock(1.6,30),0,"стук сверху"),cue(a+x,crash(.9),-9,"стук сверху"),cue(a+x+.04,creak(.3,16,34),-15,"гараж")) for x in(1.05,1.50,1.95)];cue(a+.10,rumble(2.3,.4,.4,90),-12,"небо")
bg_crickets(lambda s:.8 if s["name"] in("Мы шёпотом","Все в тапочках","Собакам две пары","Стучит тише","Я послушал","Десять ноль одна") else .5 if s["name"] in("Сестре пять","Все легли на пол","Попадал в такт") else 0,-22)
bg_people(lambda s:{"Хук":.8,"Новый гараж":.6,"Так громко":.9}.get(s["name"],.3 if s["name"] in("Танец: гараж","Танец: весь город","Танец: город и сосед") else 0),-21)
bg_wind(lambda s:.4 if s["set"]=="up" else .15);bg_hum(lambda s:.35 if s["set"]=="room" else .25 if s["set"]=="cut" else 0)
master()
