"""PIXEL LAB → Диск (8BitStories) и карточки в «Описание» одной веткой: python3 deliver8.py 6 7 … . Ничего не публикует."""
import subprocess,sys,os,json,shutil,datetime
R="/home/claude/tiktok-farm";O="/home/claude/px8/out"
C={6:("Как наушники глушат шум","В метро грохот, а в наушниках тихо. Шум гасят ещё одним шумом, только перевёрнутым. У тебя наушники с шумодавом?","наушники"),
7:("Почему Луна не падает","Луна падает на Землю прямо сейчас и каждый раз промахивается. Ты знал?","луна"),
8:("Как микроволновка греет еду","В микроволновке нет огня. Суп греет вода, которая есть в самом супе. Что ты разогревал последним?","микроволновка"),
9:("Почему кот падает на лапы","Кот разворачивается прямо в воздухе: сначала перед, потом зад. Только не проверяй на своём. Как зовут твоего?","кот"),
10:("Как экран чувствует палец","Экран не чувствует нажим, он чувствует тебя. Поэтому в обычных перчатках телефон молчит. Чем ты тыкаешь в экран зимой?","телефон"),
11:("Откуда берётся молния","Молния нагревает воздух до 30 000 градусов. Это в пять раз горячее поверхности Солнца. Боишься грозы?","молния"),
12:("Как GPS находит тебя","Спутник не знает, где ты. Телефон сам считает это по времени, пока шёл сигнал. Куда тебя заводил навигатор?","gps"),
13:("Почему в чипсах полпачки воздуха","В пачке чипсов не воздух, а азот. Без него ты купил бы крошки. Какие чипсы берёшь?","чипсы"),
14:("Как холодильник делает холод","Холодильник не делает холод, он выносит тепло на кухню. Поэтому сзади у него всегда тепло. Замечал?","холодильник"),
15:("Что держит самолёт в небе","Самолёт весит 70 тонн и держится за воздух. Боишься летать?","самолет")}
def sh(*a,cwd=R,ok=True):
    r=subprocess.run(a,cwd=cwd,capture_output=True,text=True)
    if ok and r.returncode:raise SystemExit(r.stderr[-600:])
    return r.stdout
N=[int(x) for x in sys.argv[1:]] or list(C);D=datetime.date.today().isoformat();tag=f"{N[0]:02d}-{N[-1]:02d}";sh("git","fetch","-q","origin","main")
for kind in("drop","card"):
    W=f"/tmp/{kind}8";b=f"{kind}/bit8-{tag}";sh("git","worktree","remove","--force",W,ok=False);sh("git","branch","-D",b,ok=False);sh("git","worktree","add","-q","-b",b,W,"origin/main")
    for n in N:
        t,cap,h=C[n];v,c=f"{O}/PX-{n:02d}.mp4",f"{O}/PX-{n:02d}-oblozhka.jpg";i=f"bit8_px{n:02d}"
        if kind=="drop":os.makedirs(W+"/drop",exist_ok=True);shutil.copy(v,f"{W}/drop/{D} {i} {t}.mp4");shutil.copy(c,f"{W}/drop/{D} {i} {t} обложка.jpg")
        else:
            d=f"{W}/card/{n:02d}";os.makedirs(d);shutil.copy(v,d+"/video.mp4");shutil.copy(c,d+"/cover.jpg");json.dump(dict(id=i,title=t+"?",caption=f"{cap}\n\n#8BitStories #8bit #pixelart #наука #{h}",lines=[f"🧪 PIXEL LAB // {n:02d}"],has_banner=False),open(d+"/meta.json","w"),ensure_ascii=False,indent=1)
    sh("git","add","-f",kind,cwd=W);sh("git","commit","-qm",f"PIXEL LAB {tag}: "+("на Диск" if kind=="drop" else "карточки в «Описание»"),cwd=W);sh("git","push","-q","origin",b,cwd=W);sh("git","worktree","remove","--force",W);sh("git","branch","-D",b);print("отправлено",b)
