"""Звук серии 17 «Живая очередь»"""
import sys;sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep17")
from snd import *
from world import *
V_="/home/claude/ep17/voice"
# музыка танцев: начало куска сдвинуто так, чтобы доли совпали с движением (см. cuts.py)
E=load(V_,dict(maca=("hum/maca_ikim.mp4",10.95,8.6),cot=("hum/cotton3.mp4",1.48,8.6),kaz=("hum/kaz1.mp4",33.23,5.6),cha=("hum/chacha_jj.mp4",3.6,5.2)))
voice();music();sh=k_.sh;at_=lambda n,x=0.:sh[n]["t"]+x
melody([(at_("Сбился в конец",.10),at_("Все сбиваются",.05)),(at_("Окошко открылось",.25),at_("Был худой",.40)),(at_("Подчеркнул",.40),at_("Поднял глаза",1.70))])
r=np.random.default_rng(17)
def tick(hi=True,k=1.):u=U(.09);f=2350 if hi else 1750;return fade(nz(.09,1800,8200)*np.exp(-95*u)*.8+np.sin(tau*f*u)*np.exp(-70*u)*.8+np.sin(tau*f*.31*u)*np.exp(-46*u)*.7*k,.0004,.02)
def crunchs(d=.16):
    x=np.zeros(ix(d))
    for a in np.sort(r.uniform(0,d*.7,14)):i=ix(a);c=fade(nz(.03,700,5200)*np.exp(-90*U(.03)),.0004,.008)*r.uniform(.4,1.2);m=min(len(c),len(x)-i);x[i:i+m]+=c[:m]
    return fade(x+nz(d,300,1500)*.35*np.exp(-14*U(d)),.002,.03)
def paper(d=.32):
    x=np.zeros(ix(d))
    for a in np.sort(r.uniform(0,d*.75,13)):i=ix(a);c=fade(nz(.035,1500,8800)*np.exp(-95*U(.035)),.0006,.01)*r.uniform(.4,1.)*np.exp(-3*a);m=min(len(c),len(x)-i);x[i:i+m]+=c[:m]
    return x
def scratch(d=.3,f=11.):u=U(d);return fade(nz(d,2100,7600)*(.35+.65*np.abs(np.sin(tau*f*.5*u)))**1.5*np.interp(u,[0,.03,d-.05,d],[0,1,.9,0]),.004,.03)       # карандаш по бумаге
def whine(d=.6,a=760,b=430):u=U(d);f=np.interp(u,[0,d*.25,d],[a*.85,a,b]);return room(fade((np.sin(tau*np.cumsum(f*(1+.02*np.sin(tau*7*u)))/S)+.35*np.sin(tau*np.cumsum(2*f)/S))*np.interp(u,[0,.06,d-.15,d],[0,1,.7,0]),.01,.1),.7,.3)
def sob(d=.5,f=430):u=U(d);return room(fade((np.sin(tau*np.cumsum(f*(1+.06*np.sin(tau*9*u)))/S)+.4*np.sin(tau*np.cumsum(2*f*(1+.06*np.sin(tau*9*u)))/S))*(.55+.45*np.sign(np.sin(tau*9*u)))*np.interp(u,[0,.05,d-.12,d],[0,1,.6,0]),.01,.08),.7,.3)
def chord(fs,d=1.6):return room(sum(ding(f,d)*a for f,a in fs),.9,.3)
def pad(fs,d=2.2):u=U(d);x=sum(np.sin(tau*f*u+f)*(1+.3*np.sin(tau*.7*u+f))*.5+np.sin(tau*f*2.003*u)*.18 for f in fs);return room(fade(x*np.interp(u,[0,.35,d-.5,d],[0,1,.8,0]),.02,.3),.95,.5)
def shutter(d=.55):u=U(d);return room(fade(nz(d,260,2600)*(.5+.5*np.abs(np.sin(tau*17*u)))*np.interp(u,[0,.05,d-.1,d],[0,.8,1,0])+np.sin(tau*np.cumsum(np.interp(u,[0,d],[90,190]))/S)*.3*np.sin(np.pi*u/d),.004,.04),.5,.25)
def buzzer(d=.45):u=U(d);return fade(np.sign(np.sin(tau*146*u))*.5+np.sign(np.sin(tau*151*u))*.5,.004,.04)
def shiver(d=.8):                                 # стучат зубами
    x=np.zeros(ix(d))
    for a in np.arange(0,d-.03,.052):i=ix(a);c=fade(nz(.02,1500,6500)*np.exp(-220*U(.02)),.0003,.006)*r.uniform(.6,1.);m=min(len(c),len(x)-i);x[i:i+m]+=c[:m]
    return x
def sizzle(d):u=U(d);return fade(nz(d,2600,9500)*(.35+.65*(r.random(len(u))>.93))*.8+nz(d,1200,5200)*.3,.1,.15)
def shout(f=300,d=.34):u=U(d);g_=f*np.interp(u,[0,.06,d],[.85,1.12,.8]);x=sum(np.sin(tau*np.cumsum(g_*m)/S)*a for m,a in((1,1),(2,.8),(3,.6),(4,.45),(6,.2)));return room(fade(lpf(np.tanh(x*1.3),2400)*np.interp(u,[0,.03,d*.7,d],[0,1,.8,0]),.004,.05),.6,.25)
MC={k:f"hum/{k}_3d.npz" for k in("maca","cot","kaz","cha")}
feet=lambda s,fn,g,name:[cue(s["t"]+x,fn(),g,name,r.uniform(-.2,.2)) for x in steps(MC[s["dance"][0]],s["dance"][1],s["dur"])]
for s in E["shots"]:
    a,d,n=s["t"],s["dur"],s["name"]
    if n=="Хук":cue(a+.02,boom(40,.8,5),-8,"удар");cue(a+.05,rumble(1.2,.2,.4,130),-12,"урчит за стеклом");[cue(a+x,tick(i%2==0),-20,"часы") for i,x in enumerate(np.arange(.1,1.2,.5))]
    if n=="Строго по очереди":[cue(a+x,crunchs(),-13,"шаг вперёд",p) for x,p in((.30,-.3),(.38,.2),(.46,.4))];cue(a+.62,paper(.3),-15,"талончики")
    if n=="Один в день":cue(a+.35,ding(1175,.6),-15,"одного");cue(a+.80,gulp(),-10,"в день")
    if n=="Живая пока":cue(a+.98,creak(.22,30,70),-6,"гвоздь");cue(a+1.02,clack(),-3,"доска сорвалась");[cue(a+1.05+x,creak(.18,26,52),-13-3*i,"качается") for i,x in enumerate((.22,.46,.70))]
    if n=="Откроется в девять":[cue(a+x,tick(i%2==0),-12,"часы") for i,x in enumerate(np.arange(.1,d-.05,.5))];cue(a+.75,bell(196,1.6),-15,"шесть утра")
    if n=="Заняла с шести":cue(a+.05,creak(.25,24,44),-13,"стульчик");cue(a+1.0,fade(nz(.30,700,3600)*np.sin(np.pi*U(.30)/.30),.02,.1),-12,"отхлебнула");cue(a+.2,shiver(1.2),-19,"мёрзну",-.4)
    if n=="Четыреста человек":cue(a+.35,wh(1.1),-13,"вдоль очереди")
    if n=="Только спросить":cue(a+.45,pop(420,980),-13,"палец");cue(a+.95,whine(.5,260,180),-15,"мэр вздохнул")
    if n=="Не замёрзнуть":cue(a+.05,shiver(1.2),-13,"стучат зубами");[cue(a+x,crunchs(),-13,"подпрыгивают",r.uniform(-.4,.4)) for x in np.arange(1.3,d,.29)]
    if n=="Танец: очередь":feet(s,lambda:crunchs(.14),-15,"снег");cue(a,cheer(2.0,.1,.6),-19,"очередь")
    if n=="Сбился в конец":cue(a+.14,buzzer(.32),-17,"сбился");cue(a+.20,boom(60,.35,9),-13,"штамп");cue(a+1.0,chord(((784,.6),(988,.5),(1175,.45)),.9),-16,"рад")
    if n=="Все сбиваются":[cue(a+x,crunchs(.12),-12,"бегут в конец",.6-1.0*x) for x in np.arange(.02,d-.02,.072)];cue(a+.3,wh(.5),-15,"бегут")
    if n=="Гена сбивается":cue(a,sizzle(d+1.3),-20,"шашлык",-.4);cue(a+.55,whine(.35,420,300),-16,"ой");cue(a+1.0,pop(500,360),-14,"сбился")
    if n=="Там уже дача":cue(a+.10,wh(.9),-14,"отъезд");cue(a+.55,chord(((523,.6),(659,.5),(784,.45)),1.0),-15,"дача")
    if n=="Танец: дача":feet(s,lambda:crunchs(.14),-14,"снег");cue(a+.3,sizzle(2.6),-23,"шашлык",.4)
    if n=="Не умеет сбиваться":cue(a+.60,crash(.4)*.6,-16,"руки в боки");cue(a+1.15,ding(1568,.8),-14,"взгляд")
    if n=="В ансамбле":cue(a+.02,snap(),-8,"вспышка");cue(a+.05,nz(1.9,2500,8000)*(.25+.75*(r.random(ix(1.9))>.9985)),-23,"старая плёнка");cue(a+.3,cheer(1.6,.2,.6),-19,"зал")
    if n=="Танец: бабушка":feet(s,lambda:step(120),-11,"присядка");feet(s,lambda:crunchs(.14),-15,"снег");cue(a+.1,cheer(3.0,.1,.6),-17,"очередь")
    if n=="К обеду первая":cue(a+.05,bell(262,2.2),-9,"полдень");cue(a+.72,bell(262,1.6),-11,"полдень");cue(a+.9,rumble(1.2,.4,.3,130),-13,"за стеклом")
    if n=="Я побежал":[cue(a+x,crunchs(.12),-10,"бегу") for x in np.arange(.02,d,.18)]
    if n=="Тут очередь":[cue(a+x,crunchs(.12),-13,"бегу") for x in np.arange(.02,d,.18)];[cue(a+x,shout(f,.30),-15,"кричат",p) for x,f,p in((.45,210,-.5),(.72,330,.4),(1.05,240,-.2),(1.32,360,.5),(1.60,225,-.4))]
    if n=="Только спросить я":[cue(a+x,crunchs(.12),-11,"бегу") for x in np.arange(.02,d,.18)]
    if n=="Окошко открылось":cue(a+.34,shutter(.50),-8,"ставня");cue(a+.82,clack(),-9,"открылось");cue(a+.40,braam(1.3,41.2),-13,"открылось");heart(a+.02,1,.5,-13)
    if n=="Был худой":cue(a+.30,whine(.35,520,700),-17,"поднялся");cue(a+.55,creak(.2,30,60),-17,"худой")
    if n=="В очках":cue(a+.30,ding(2637,.7),-12,"очки")
    if n=="И плакал":[cue(a+x,sob(.42,f),-9,"плачет") for x,f in((.10,440),(.55,400))]
    if n=="Никто не дошёл":[cue(a+x,scratch(.10,20),-15,"засечки") for x in(.25,.40,.55,.70)];cue(a+1.05,chord(((392,.6),(466,.5),(587,.4)),1.2),-16,"торт в пыли");cue(a+1.65,sob(.4,380),-15,"всхлип")
    if n=="Никого не ел":[cue(a+x,wh(.13),-17,"мотает головой",p) for x,p in((.15,.3),(.48,-.3),(.81,.3))]
    if n=="Висело объявление":cue(a+.35,wh(.8),-14,"вверх")
    if n=="Та самая женщина":cue(a+.50,ding(988,.8),-15,"посмотрела вверх");cue(a+1.02,wh(.35),-10,"спрыгнула");cue(a+1.50,crunchs(.25),-7,"приземлилась",.5);cue(a+1.52,creak(.25,26,50),-13,"табуретка")
    if n=="Запись на танцы":cue(a+.10,chord(((1047,.7),(1319,.6),(1568,.5),(2093,.35)),1.5),-9,"объявление")
    if n=="Записалась первая":[cue(a+x,scratch(.22,12),-10,"карандаш") for x in(.10,.42,.75,1.05)];cue(a+.80,cheer(1.0,.1,.5),-17,"ура")
    if n=="Танец: запись":feet(s,lambda:crunchs(.14),-15,"снег");cue(a+.05,cheer(3.4,.1,.8),-16,"весь город")
    if n=="Весь город":[cue(a+x,crunchs(),-15,"прыгают",r.uniform(-.4,.4)) for x in np.arange(.1,d,.3)];cue(a+.1,cheer(1.3,.1,.5),-17,"город")
    if n=="В тетрадку":[cue(a+x,scratch(.20,13),-9,"карандаш") for x in np.arange(.05,.85,.27)];cue(a+.90,ding(2349,.8),-12,"очки блеснули")
    if n=="Имя рост вес":[(cue(a+t0,scratch(.42,12),-13,"пишет"),) for t0 in s["rows"]]
    if n=="Подчеркнул":cue(a+s["und"][0],scratch(.32,3.),-10,"подчеркнул");cue(a+s["und"][0]+.02,boom(44,.6,5),-13,"подчеркнул");heart(a+.75,1,.5,-10)
    if n=="Два раза":cue(a+s["und"][1],scratch(.32,3.),-10,"второй раз");cue(a+s["und"][1]+.02,boom(38,.9,4),-11,"второй раз");heart(a+.62,1,.5,-9)
    if n=="Поднял глаза":cue(a+.02,pad((98,138.6,185),1.9),-13,"тишина");[cue(a+x,zap(.09),-16,"лампа мигает") for x in(.55,.70)];cue(a+.72,ding(2794,.9),-11,"очки");cue(a+.88,braam(1.2,36.7),-7,"тень с рогами");cue(a+.9,roar(.8,58,60,700),-12,"тень с рогами")
bg_people(lambda s:{"Хук":.6,"Строго по очереди":.8,"Живая пока":.6,"Четыреста человек":1.,"Только спросить":.7,"Не замёрзнуть":.6,"К обеду первая":.6,"Я побежал":.8,"Тут очередь":.9,"Только спросить я":.8,"Весь город":.9}.get(s["name"],.4 if s["name"].startswith("Танец") else 0),-21)
bg_wind(lambda s:0 if s["set"]!="st" else 1. if s["name"] in("Откроется в девять","Заняла с шести","Не замёрзнуть","Живая пока") else .55)
bg_hum(lambda s:.8 if s["name"] in("Подчеркнул","Два раза","Поднял глаза") else 0)
master()
