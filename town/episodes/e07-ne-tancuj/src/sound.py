"""Звук серии 07 «Не танцуй в ответ»"""
import sys;sys.path.insert(0,"/home/claude/town")
from snd import *
V_="/home/claude/tiktok-farm/creatives/town-e07-v-otvet/voice"
E=load(V_,dict(brk=("hum/brk.mp4",1.85,3.5),shoot=("hum/shoot.mp4",3.35),bobo=("hum/bobo.mp4",2.2),zany=("hum/zany.mp4",0.),dfresh=("hum/dfresh.mp4",.8,8)))
voice();music();sh=k_.sh;q=sh["Вот зачем"];melody([(q["t"]+.75,q["t"]+q["dur"])])
r=np.random.default_rng(3)
def crk(n=9,d=.45,lo=1800,hi=9500):
    """стекло трещит: сухие щелчки"""
    u=U(d);x=np.zeros(len(u))
    for a in np.sort(r.uniform(0,d*.8,n)):j=ix(a);w=U(d)[:len(u)-j];x[j:]+=(np.sin(tau*r.uniform(1500,5200)*w)*np.exp(-r.uniform(70,160)*w)+rng.normal(0,1,len(w))*np.exp(-260*w)*.8)*r.uniform(.4,1)
    return room(hpf(x,700),.35,.22)
def tink(f=2300,d=.35):u=U(d);return fade(sum(np.sin(tau*f*m*u)*np.exp(-c*u)*a for m,a,c in((1,1,11),(2.31,.45,17),(4.1,.2,26))),.0008,.05)
def squeak(d=.4,a=1700,b=2600):u=U(d);f=np.interp(u,[0,d*.6,d],[a,b,a*1.2])*(1+.03*np.sin(tau*27*u));return fade(np.sin(tau*np.cumsum(f)/S)*(.5+.5*np.sin(tau*61*u))*np.sin(np.pi*u/d),.02,.05)
def rust(d=.18,lo=700,hi=4200):return fade(nz(d,lo,hi)*np.sin(np.pi*U(d)/d),.02,.05)
def clang():u=U(.9);return room(fade(sum(np.sin(tau*f*u+f)*np.exp(-c*u)*a for f,a,c in((172,1,6),(263,.8,8),(417,.6,10),(688,.4,14),(1130,.25,20)))+nz(.9,200,3000)*np.exp(-50*u)*.8,.0008,.2),.6,.3)
for s in E["shots"]:
    a,d,n=s["t"],s["dur"],s["name"]
    if n=="Хук":cue(a,boom(33,1.1),-8,"монстр в банке");cue(a+.42,squeak(.35,1500,2300),-25,"когти по стеклу")
    if n=="Танец: монстр":[cue(a+x,boom(42,.32),-16,"топот по стеклу") for x in steps("hum/brk_3d.npz",s["drop"][1],d)]
    if n=="Нельзя":cue(a+.05,squeak(.55,1300,2500),-18,"когти по стеклу");cue(a+.95,breathe(.7,True,70,420),-13,"рык")
    if n=="Вдвое больше":[cue(a+x,pop(230*1.32**i,820*1.22**i) if i<3 else boom(58,.4),(-13,-11,-10,-6)[i],"огурец ×2") for i,x in enumerate((.05,.62,1.02,1.40))]
    if n=="Если смотреть":cue(a+.74,sweep(.30,420,1500,5),-19,"взглянул")
    if n=="Ноги сами":[cue(a+.02+.17*k,step(118 if k%2 else 100),-15,"ноги стучат") for k in range(int((d-.1)/.17))]
    if n=="Банка из-под огурцов":[cue(a+x,tink(2500+300*i,.3),-21,"крошечный монстр") for i,x in enumerate((.25,.60,.95))];bg_birds(a,a+d-.3,-13)
    if n=="На свадьбе":cue(a,cheer(1.2,.05,.4),-17,"гости")
    if n=="Дядя Гена":cue(a+.22,wh(.35),-18,"Гена встаёт");cue(a+.95,snap(),-17,"подмигнул")
    if n=="Танец: дядя Гена":cue(a,cheer(d,.1,.6,.4),-21,"гости хлопают")
    if n=="Вся свадьба":cue(a+.35,crk(14,.7),-9,"банка трещит");cue(a+1.05,crk(10,.5),-10,"банка трещит")
    if n=="Лопнула первая":cue(a+.10,shatter(1.0),-4,"банка лопнула");cue(a+.10,boom(38,.7),-7,"банка лопнула");cue(a+.16,roar(.62,88),-8,"рёв")
    if n=="Новую банку":[cue(a+x,fade(nz(.09,3000,11000)*np.exp(-14*U(.09)),.002,.02),-22,"сварка",r.uniform(-.5,.5)) for x in np.sort(r.uniform(.05,d-.4,11))];cue(a+.2,creak(1.3,30,60),-19,"кран с крышкой");cue(a+d*.92,clang(),-7,"крышка встала")
    if n=="Ещё один ответ":cue(a+.20,breathe(.75,True,60,380),-12,"дышит в стекло")
    if n=="И она лопнет":cue(a+.10,crk(16,.6),-7,"трещина");cue(a+.55,crk(5,.3),-13,"трещина")
    if n=="Козырёк до носа":[cue(a+.32+.22*i,snap(),-10,"козырёк",-.4+.27*i) for i in range(4)]
    if n=="Шнурки":cue(a+.12,rust(.22),-16,"шнурок");cue(a+.62,rust(.18),-16,"узел")
    if n=="Мама затягивает":[cue(a+x,rust(.2),-17,"затягивает") for x in(.30,.80)]
    if n=="Никто не смотрит":[cue(a+x,room(fade(np.sin(tau*430*U(.2))*np.exp(-34*U(.2))+nz(.2,300,2200)*np.exp(-60*U(.2)),.001,.05),.3,.3),-13,"стучит в стекло") for x in(.20,.42)];cue(a+1.05,roar(.55,120,150,900),-20,"скулит")
    if n in("Танцует сильнее","Топнул","Перешагнул школу","Ноги сами 2"):
        for x in s["thump"]:big=n in("Топнул","Перешагнул школу");cue(a+x,boom(30 if big else 40,1.2 if big else .45,3.2 if big else 8),-3.5 if big else -8,"топот");n!="Танцует сильнее" or cue(a+x+.02,tink(1900,.3),-19,"банка дрожит")
    if n=="Топнул":cue(a+s["thump"][0]-.42,sl(.5),-13,"замах")
    if n=="Башня упала":cue(a,creak(d+.3,24,70),-8,"башня скрипит");cue(a+.5,rumble(d-.3,.5,.1),-13,"башня падает")
    if n=="На маму":cue(a,sl(.9),-7,"тень накрывает");cue(a+d-.06,crash(1.7),-2.5,"башня упала");cue(a+d-.06,boom(27,1.2,3),-4,"башня упала")
    if n=="Мама жива":[cue(a+.30+.14*k,fade(nz(.08,300,2600)*np.exp(-40*U(.08)),.001,.02),-21-k,"обломки",r.uniform(-.6,.6)) for k in range(5)]
    if n=="Считает до ста":[cue(a+x,room(np.concatenate([snap()*.4,np.zeros(ix(.2))]),.3,.5),-23,"считает") for x in(.25,.75,1.25)]
    if n=="Сорок человек":cue(a,creak(1.5,18,34),-15,"бак скрипит");[cue(a+x,breathe(.34,True,220,1300),-17,"толкают",p) for x,p in((.1,-.3),(.55,.3),(1.0,0),(1.4,.2))]
    if n=="Кран сломался":cue(a,creak(.4,40,90),-12,"кран");cue(a+.24,clack(),-7,"лопнул");cue(a+.44,clang(),-6,"стрела упала");cue(a+.44,boom(44,.5),-9,"стрела упала")
    if n=="На палец":cue(a+.62,tink(1700,.4),-19,"вот столько")
    if n=="Растёт только одно":cue(a+.9,rumble(1.8,.5,.5),-15,"монстр над площадью");cue(a+1.1,breathe(1.3,True,55,320),-12,"дышит")
    if n=="Снял кепку":cue(a+s["voend"]*0+.34,wh(.45),-12,"козырёк улетел")
    if n=="Показал на башню":cue(a+.20,wh(.28),-20,"показал")
    if n=="Кивнул":[cue(a+.36+.52*k,boom(46,.25),-15,"кивок") for k in(0,1)];cue(a+1.25,roar(.75,70,70,600),-14,"оскал")
    if n=="Развязал шнурки":cue(a+.42,rust(.30,500,5200),-11,"шнурки развязаны")
    if n=="Вдвое":cue(a+.10,crk(22,.75),-5,"банка трещит");cue(a,rumble(d,.1,.05),-6,"растёт");cue(a+.05,sweep(d-.1,70,190,.2),-12,"растёт")
    if n=="Банка лопнула":cue(a-.02,shatter(1.6),-4.5,"банка лопнула");cue(a+.10,shatter(1.3),-10,"осколки");cue(a-.02,boom(29,1.5,2.6),-5,"банка лопнула");cue(a+.06,roar(.95,58),-9,"рёв");cue(a+.2,wh(.7),-15,"крышка улетела")
    if n=="Перешагнул школу":cue(a+.15,sl(1.1),-10,"перешагивает");cue(a+s["thump"][0],crash(1.2),-9,"наступил")
    if n=="Двумя пальцами":cue(a+.40,clang(),-8,"взял бак");cue(a+.45,creak(1.3,20,40),-13,"поднимает");cue(a+.55,sl(1.0),-14,"поднимает")
    if n=="Девяносто девять":cue(a+1.15,ding(1320,1.0),-15,"сотый палец")
    if n=="Ура":cue(a,cheer(1.75,.02,.3),-7,"ура");cue(a+.10,wh(.7),-14,"козырьки летят")
    if n=="Без козырьков":[cue(a+x,snap(),-19,"козырёк упал",r.uniform(-.7,.7)) for x in np.sort(r.uniform(.06,d-.05,8))]
    if n=="Четыре тысячи":cue(a,cheer(d,.05,.5,.6),-13,"толпа")
    if n=="Вот зачем":cue(a+s["voend"]-.30,braam(1.1,38.9),-9,"понял");cue(a+.95,roar(.5,64,60,500),-13,"ухмылка")
    if n=="Танец: монстр снова":[cue(a+x,boom(36,.35),-12,"топот") for x in steps("hum/bobo_3d.npz",s["drop"][1],d)]
    if n.startswith("Вдвое ") and n[-1] in"234":i=int(n[-1])-2;cue(a+.03,sweep(.30,120-20*i,420-60*i,1.5),-8,"вырос");cue(a+.10,boom(34-5*i,1.0+.2*i,3.4),-2.5,"вырос вдвое");cue(a+.14,roar(.70,66-12*i),-7+i,"рёв")
    if n=="Вся школа":cue(a,cheer(1.3,.05,.3,.9),-13,"школа")
    if n=="Выше облаков":cue(a,sl(1.5),-9,"сквозь облака")
    if n=="Только Луна":cue(a+.62,ding(1560,1.1),-12,"Луна подмигнула")
    if n=="Станцевала первой":cue(a+.22,pop(260,1100),-9,"руки и ноги");cue(a+.36,wh(.35),-15,"руки и ноги")
    if n=="Танец: Луна":[cue(a+x,ding(f,.8),-22,"звёзды") for x,f in((.3,1980),(1.2,2350),(2.1,2090))]
    if n=="Правило знает":cue(a+.75,wh(.3),-18,"закрыл глаза");cue(a+1.2,roar(.6,105,150,800),-20,"скулит")
    if n=="Вдвое больше Луна":cue(a+s["voend"]-.08,braam(1.9,36.7),-7,"Луна вдвое больше");cue(a+1.75,ding(1175,1.4),-12,"подмигнула");[cue(a+1.93+.353*k,step(92),-15,"нога сама") for k in range(4)]
bg_people(lambda s:dict(wed=.9,school=.6,tower=.30 if s["name"] in("Сорок человек",) else .10).get(s["set"],(1.3 if s["crowd"]=="up" else .55 if s["crowd"] in("down","walk") else .18) if s["set"]=="sq" and not s["night"] else 0))
bg_crickets(lambda s:dict(final=1.,wed=.35).get(s["set"],.8 if s["set"]=="sq" and s["night"] else 0));bg_wind(lambda s:dict(cloud=1.6,final=.5).get(s["set"],.35 if s["name"] in("Вдвое 4","Мама жива","Считает до ста","На палец") else 0));bg_hum(lambda s:.5 if s["set"]=="sq" and s["jar"] else 0,-30)
master()
