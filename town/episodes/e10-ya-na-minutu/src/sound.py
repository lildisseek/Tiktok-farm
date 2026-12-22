"""Звук серии 10 «Я на минуту»"""
import sys;sys.path.insert(0,"/home/claude/town")
from snd import *
V_="/home/claude/tiktok-farm/creatives/town-e10-minuta/voice"
E=load(V_,dict(cosi=("hum/cosi.mp4",3.6,6.4),blin=("hum/blin.mp4",4.4,6.3)))
voice();music();sh=k_.sh
def span(a,b,x=0.,y=0.):return(sh[a]["t"]+x,sh[b]["t"]+sh[b]["dur"]+y)
melody([span("У меня","У меня",.42,.0),span("Лапа над нами","Лапа над нами"),span("Я на минуту","Я на минуту",-.05,.10)])
r=np.random.default_rng(10)
def vowel(f,F=((700,1.,90),(1100,.6,110),(2500,.25,160))):
    p=np.cumsum(f)/S;s=2*(p%1)-1;return sum(sosfilt(butter(2,[max(60,c-w),c+w],"bandpass",fs=S,output="sos"),s)*a*3 for c,a,w in F)
def cluck(f0=620,d=.13):
    """«ко»"""
    u=U(d);return fade(vowel(f0*np.interp(u,[0,d*.35,d],[.8,1.25,.7]),((950,1.,170),(1900,.8,240),(3300,.35,300)))*np.interp(u,[0,.012,d*.5,d],[0,1,.7,0]),.003,.03)
def hen(n=3,loud=False):
    """ко-ко-ко, в конце — кудах"""
    x=np.zeros(ix(.19*n+.6));t=0.
    for i in range(n):c=cluck(r.uniform(560,680),r.uniform(.10,.14));a=ix(t);x[a:a+len(c)]+=c;t+=r.uniform(.15,.2)
    if loud:c=cluck(760,.42)*1.5;a=ix(t);x[a:a+len(c)]+=c
    return room(x,.35,.2)
def giant(d,seed=0,f=82):
    """великан говорит невнятно, низко"""
    q=np.random.default_rng(seed);u=U(d);n=max(2,int(d/.21));k=np.interp(u,np.linspace(0,d,n),f*q.uniform(.82,1.28,n));F1=np.interp(u,np.linspace(0,d,n),q.uniform(330,720,n));e=.45+.55*np.abs(np.sin(np.pi*u/.23))
    x=vowel(k,((420,1.,150),(820,.7,170),(1900,.18,240)))+vowel(k,((640,1.,150),(1150,.7,190),(2300,.18,240)))*np.clip((F1-330)/390,0,1);return room(fade(x*e,.04,.1),.9,.3)
def splash(d=2.2):u=U(d);return room(fade(nz(d,120,1400)*np.exp(-2.6*u)*1.5+nz(d,1400,8000)*np.exp(-3.4*u)*.55+boom(30,d,2.6)*1.6+sum(np.interp(u,[a,a+.01,a+.10],[0,1,0])*np.sin(tau*f*u)*.35 for a,f in zip(r.uniform(.3,1.7,16),r.uniform(500,1500,16))),.002,.4),.9,.3)
def drip(f=900):u=U(.12);return room(fade(np.sin(tau*np.cumsum(np.interp(u,[0,.12],[f,f*1.9]))/S)*np.exp(-34*u),.001,.03),.4,.3)
def chop(hard=1.):u=U(.6);return room(fade(nz(.6,500,4200)*np.exp(-55*u)*1.1+nz(.6,120,480)*np.exp(-17*u)*1.7+np.sin(tau*(74*u+1.8*(1-np.exp(-50*u))))*np.exp(-11*u)*1.5*hard,.0006,.1),.5,.3)
def gold(n=9,d=.7):
    x=np.zeros(ix(d+.7))
    for a in np.sort(r.uniform(0,d,n)):c=ding(r.uniform(2100,4200),.5)*r.uniform(.3,1);i=ix(a);x[i:i+len(c)]+=c[:len(x)-i]
    return x
def paper(d=.45):u=U(d);return fade(nz(d,1200,7500)*(.35+.65*np.abs(np.sin(tau*5*u+np.sin(tau*3*u))))*np.interp(u,[0,.06,d*.7,d],[0,1,.6,0]),.01,.08)
def twinkle():return room(sum(np.pad(ding(f,.7),(ix(.07*i),ix(.28)-ix(.07*i)))*a for i,(f,a) in enumerate(((1568,.7),(1976,.6),(2349,.6),(3136,.4)))),.8,.35)
def snore(d=1.2):u=U(d);return fade(nz(d,90,700)*(.5+.5*np.sign(np.sin(tau*27*u)))*np.interp(u,[0,d*.7,d],[0,1,0]),.08,.1)
def tag():return room(np.r_[pop(900,1500),np.zeros(ix(.05)),snap()*.7],.3,.2)
GS=lambda a,g=-9:cue(a,boom(33,.9,4)+nz(.9,60,260)*np.exp(-6*U(.9))*.5,g,"шаг великана")
for s in E["shots"]:
    a,d,n=s["t"],s["dur"],s["name"]
    if n=="Хук":cue(a,boom(30,1.3,2.4),-6,"великан над городом");cue(a+.02,creak(1.05,12,20),-10,"стебель гнётся");cue(a+.05,breathe(1.0,True,60,300),-13,"дышит")
    if n=="Каждый день":[GS(a+x,-5) for x in(.42,1.12)];cue(a+.44,crash(.7),-15,"стёкла");cue(a+.2,sweep(.5,900,1400,1.),-21,"крик")
    if n=="Слезает по стеблю":[cue(a+x,creak(.4,14,30),-12,"стебель") for x in(.05,.5,.95)];cue(a,sl(1.5),-14,"спускается")
    if n=="Берёт одну вещь":cue(a+.05,wh(.4),-12,"лапа");cue(a+.42,clack(),-12,"взял чайник");cue(a+.46,ding(1480,.5),-17,"чайник");cue(a+.5,sweep(.35,700,1300,1.),-19,"бабушка")
    if n=="И танцует":GS(a+.16,-7);cue(a+.18,crash(.5),-17,"мешок")
    if n=="Танец: великан":[cue(a+x,boom(44,.45,8),-11,"топает") for x in steps("hum/cosi_3d.npz",s["drop"][1],d)]
    if n=="Школьную курицу":cue(a+.10,hen(3),-16,"курица");cue(a+.42,creak(.8,18,44),-9,"крыша");cue(a+.44,clack(),-9,"крыша сорвалась");cue(a+1.15,hen(3,True),-11,"курица")
    if n=="Не отпустил":cue(a+.12,wh(.5),-11,"поднял");cue(a+.55,hen(4,True),-13,"курица");cue(a+.5,giant(.7,3),-15,"удивился")
    if n=="Тимка не отпускает":[cue(a+x,creak(.35,30,60),-18,"тянут") for x in(.2,.8,1.4)]
    if n=="Триста лет назад":cue(a+.02,paper(.5),-10,"бумажный театр")
    if n=="Прапрадед срубил":cue(a+.62,clack(),-6,"рубит");cue(a+.95,creak(.6,16,40),-13,"стебель")
    if n=="И всех спас":cue(a,cheer(d+.1,.03,.4),-12,"ура");cue(a+.05,paper(.4),-14,"бумажные люди")
    if n=="Ему памятник":cue(a+.05,ding(1175,1.),-15,"золото")
    if n=="Почему-то с курицей":cue(a+.35,ding(1568,.9),-17,"золото");cue(a+.8,hen(2),-19,"курица")
    if n=="Вырос снова":cue(a+.02,rumble(d,.1,.3),-8,"земля");cue(a+.18,sweep(1.2,60,300,.4),-9,"стебель растёт");cue(a+.2,creak(1.3,20,60),-10,"стебель растёт")
    if n=="Золото под кровать":cue(a+.10,gold(9),-15,"золото");cue(a+.3,snore(1.2),-19,"храпит")
    if n=="Поправил одеяло":cue(a+.05,rumble(1.2,.3,.3),-13,"лапа в доме");cue(a+.64,paper(.6),-13,"одеяло");cue(a+1.4,snore(.8),-21,"храпит");cue(a+1.5,wh(.5),-15,"лапа ушла")
    if n=="Золото не берёт":cue(a+.10,rumble(.8,.2,.2),-14,"лапа");cue(a+.35,gold(8,.5),-15,"золото")
    if n=="Только старьё":cue(a+.10,clack(),-18,"старьё");cue(a+.42,ding(620,.4),-20,"старьё")
    if n=="Чайник":cue(a+.18,pop(300,900),-10,"чайник");cue(a+.20,ding(1480,.5),-14,"чайник")
    if n=="Тапок":cue(a+.18,pop(260,760),-10,"тапок");cue(a+.20,snap(),-16,"тапок")
    if n=="Курицу не несётся":cue(a+.12,hen(4),-13,"курица");cue(a+.9,ding(392,.5),-17,"1826")
    if n=="В мешке Тимка":cue(a+.02,paper(.5),-13,"мешок");cue(a+.55,hen(3,True),-13,"курица");cue(a+.1,rumble(d,.1,.2),-18,"мешок качается")
    if n=="Прыгнул следом":cue(a+.25,wh(.6),-7,"прыжок");cue(a+.86,clack(),-14,"ухватился");cue(a+.3,sweep(.6,500,900,1.),-21,"прыжок")
    if n=="Дом с гору":[GS(a+x,-9) for x in(.12,.82)];cue(a+.2,creak(1.0,10,22),-15,"дом скрипит")
    if n=="Внутри старьё":cue(a+.05,creak(.9,9,20),-12,"дверь");cue(a+.7,ding(780,.6),-22,"вещи")
    if n=="Чистое":cue(a+.10,twinkle(),-9,"чистое")
    if n=="Бирка":[cue(a+x,tag(),-14,"бирка") for x in(.15,.6,1.05)]
    if n=="Посадил в гнездо":cue(a+.10,rumble(.8,.2,.2),-14,"лапа");cue(a+.66,thumpw(),-9,"поставил");cue(a+.75,hen(3),-12,"курица")
    if n=="Снесла яйцо":cue(a+.28,hen(2,True),-10,"курица");cue(a+.60,pop(260,1100),-9,"яйцо")
    if n=="Золотое":cue(a+.06,twinkle(),-7,"золотое")
    if n=="У нас так не делала":cue(a+.8,hen(3),-16,"курица")
    if n=="На стене рисунок":cue(a+.1,paper(.4),-18,"рисунок");[cue(a+.1+.3*k,step(120),-18,"подходит") for k in range(4)]
    if n=="Танцуют":cue(a+.05,paper(.7),-14,"рисунок ожил")
    if n=="Знаю это лицо":cue(a+.10,boom(40,1.,3),-13,"узнал")
    if n=="На памятнике":cue(a+.04,ding(988,1.),-13,"памятник")
    if n=="У меня":cue(a+.42,boom(36,1.2,2.4),-7,"узнал");heart(a+.55,1,.5,-10)
    if n=="Посмотрел на рисунок":cue(a+.05,breathe(1.2,False,60,420),-14,"дышит");cue(a+.1,creak(1.,8,16),-17,"повернул голову")
    if n=="Потом на меня":cue(a+.28,boom(32,1.,2.8),-8,"посмотрел")
    if n=="Протянул лапу":cue(a+.05,rumble(1.2,.4,.1),-9,"лапа");cue(a+.2,creak(1.,10,18),-14,"стол")
    if n=="Схватил Тимку":[cue(a+.05+.18*k,step(130),-12,"бегут") for k in range(9)];cue(a+.1,hen(5,True),-14,"курица");cue(a+.35,giant(1.1,5),-13,"кричит")
    if n=="Он что-то кричал":cue(a+.02,giant(d-.05,7,92),-8,"кричит")
    if n=="Я кричал громче":cue(a+.05,giant(1.2,9,88),-17,"кричит сверху")
    if n in("Раз","Два"):cue(a+.20,chop(),-3.5,"рубит");cue(a+.30,creak(.5,14,34),-14,"стебель")
    if n=="Лапа над нами":cue(a,rumble(d,.1,.1),-14,"лапа");cue(a+.08,giant(.9,11,90),-17,"кричит");[cue(a+.1+.22*k,creak(.18,40,70),-19,"съезжают") for k in range(5)];cue(a+.62,sweep(.5,60,130,.2),-13,"лапа всё ближе")
    if n=="Три":cue(a+.18,chop(1.3),-2.5,"рубит");cue(a+.26,crash(.5),-9,"треск")
    if n=="Стебель упал":cue(a+.02,creak(1.1,10,60),-6,"падает");cue(a+.05,sweep(1.0,320,70,.4),-10,"падает");[cue(a+.05+.18*k,step(130),-17,"бегут") for k in range(6)]
    if n=="Вместе с ним":cue(a+.05,sweep(1.0,1100,180,.3),-13,"летит");cue(a+.2,giant(.85,13,120),-14,"летит");cue(a+1.10,splash(),-1.5,"плюх")
    if n=="Все хлопали":cue(a,cheer(d+.4,.04,.5),-6,"хлопают");[cue(a+x,pop(500,1200),-18,"конфетти",p) for x,p in((.1,-.5),(.35,.4),(.6,0))]
    if n=="Сидел в пруду":[cue(a+x,drip(f),-17,"капает",p) for x,f,p in((.1,900,-.3),(.42,1100,.4),(.8,760,0))];cue(a+.1,breathe(.9,True,80,460),-15,"вздох")
    if n=="Тимкин ботинок":cue(a+.10,rumble(1.0,.3,.3),-16,"лапа");[cue(a+x,drip(f),-18,"капает",p) for x,f,p in((.3,1000,.2),(.9,840,-.4),(1.4,1150,.3))]
    if n=="Вы забыли":cue(a+.70,pop(380,700),-14,"палец в носке");cue(a+1.2,hen(2),-18,"курица")
    if n=="На обороте":cue(a+.72,paper(.6),-8,"перевернул")
    if n=="Я на минуту":cue(a+.12,ding(660,1.6),-20,"записка")
    if n=="Не грабил":cue(a+.2,breathe(.9,True,70,360),-15,"вздох")
    if n=="Триста лет искал":[cue(a+x,boom(50,.35,9),-16,"топает один") for x in steps("hum/blin_3d.npz",1.2,d)]
    if n=="Танец: на двоих":[cue(a+x,boom(46,.4,8),-13,"топают") for x in steps("hum/blin_3d.npz",s["drop"][1],d)];cue(a+.02,cheer(1.5,.05,.7),-15,"толпа")
    if n=="Не отдал":[cue(a+x,creak(.35,24,50),-15,"тянет") for x in(.1,.85,1.6)];cue(a+.4,hen(3),-13,"курица");cue(a+1.5,giant(.55,15,84),-13,"просит");cue(a+2.25,hen(3,True),-10,"курица");cue(a+2.7,ding(1175,.6),-16,"подмигнул")
CR={"peek":.35,"lite":.3,"run":1.,"shore":.6,"shoreup":1.,"dance":.8}
bg_people(lambda s:CR.get(s.get("crowd"),0),-20)
bg_wind(lambda s:1. if s["set"]=="cloud" or s["name"] in("Я кричал громче","Слезает по стеблю") else .45 if s["set"]=="town" else .12);bg_birds(sh["Ему памятник"]["t"],sh["Почему-то с курицей"]["t"]+1.3,-16)
master()
