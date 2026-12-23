"""«Свидетель» → Диск (ветка drop/…) и карточки в «Описание» (ветка card/…). Ничего не публикует."""
import json,os,subprocess,sys,shutil,datetime as dt
R="/home/claude/tiktok-farm";O="/home/claude/svid/out";D=dt.date.today().isoformat();TAG="#свидетель #страшнаяистория #анимация #shm_project"
S={4:("Пароль","Папа придумал пароль на случай, если придёт чужой. Полицейский его не знает.","На лифт или на балкон?"),
5:("Зеркало","Ключи только у папы. А они торчат в вашей двери. Снаружи.","Обернуться или сделать вид, что не заметил?"),
6:("Тапочки","Он стоит у вас за спиной. В розовых тапочках. С ушами.","Отдать куртку или сначала проверить?"),
7:("Найди отличие","Две одинаковые фотографии. У тебя три секунды. Нашёл?","Под кровать или на балкон?"),
8:("Под кроватью","Под кроватью вы не одни. И звонит какой-то шеф.","На лифте или по лестнице?"),
9:("Диспетчер","Ты сказал только «лифт застрял». Откуда он знает, что вас двое?","Схватиться за руку или зажать двери?"),
10:("Красный зонт","Её убили у тебя на глазах. И она знает пароль.","Сказать Орловой или промолчать?"),
11:("Пять теней","Вас четверо. А теней на стене пять.","Бежать на крышу или включить папин голос?"),
12:("Крыша","Крыша. Ливень. Им нужна только куртка.","К полиции или дождаться шефа?"),
13:("Пуговица","Он проспал всю ночь. Тогда откуда он знает про лифт?","Отдать пуговицу или сделать вид?")}
def sh(*a,c=R):return subprocess.run(a,cwd=c,capture_output=True,text=True)
def branch(b,fill,msg):
    w="/tmp/dl_"+b.replace("/","_");sh("git","worktree","remove","--force",w);sh("git","branch","-D",b);sh("git","fetch","-q","origin","main");r=sh("git","worktree","add","-q","-b",b,w,"origin/main");assert r.returncode==0,r.stderr;fill(w);sh("git","add","-f",b.split("/")[0],c=w);r=sh("git","commit","-qm",msg,c=w);assert r.returncode==0,r.stdout+r.stderr;r=sh("git","push","-q","origin",b,c=w);print(b,"отправлено" if r.returncode==0 else r.stderr[-300:]);sh("git","worktree","remove","--force",w);sh("git","branch","-D",b)
def cap(n):t,a,q=S[n];return f"{a}\n{q} Пиши А или Б.\n\n{TAG}"
if __name__=="__main__":
    mode=sys.argv[1];N=[int(x) for x in sys.argv[2:]];name="-".join((f"{N[0]:02d}",f"{N[-1]:02d}"))
    if mode=="drop":
        def f(w):
            os.makedirs(w+"/drop",exist_ok=True)
            for n in N:shutil.copy(f"{O}/SVID-{n:02d}.mp4",f"{w}/drop/{D} svid_{n:02d} {S[n][0]}.mp4");shutil.copy(f"{O}/SVID-{n:02d}-oblozhka.jpg",f"{w}/drop/{D} svid_{n:02d} {S[n][0]} обложка.jpg")
        branch("drop/svid-"+name,f,"На Диск: «Свидетель» "+name)
    if mode=="card":
        def f(w):
            for n in N:
                d=f"{w}/card/{n:02d}";os.makedirs(d,exist_ok=True);shutil.copy(f"{O}/SVID-{n:02d}.mp4",d+"/video.mp4");shutil.copy(f"{O}/SVID-{n:02d}-oblozhka.jpg",d+"/cover.jpg");json.dump(dict(id=f"svid_{n:02d}",title=f"Свидетель — серия {n}, «{S[n][0]}»",caption=cap(n),lines=[f"🕯 Свидетель · серия {n}"],has_banner=False),open(d+"/meta.json","w"),ensure_ascii=False,indent=1)
        branch("card/svid-"+name,f,"card: «Свидетель» "+name+" → «Описание»")
    if mode=="show":[print(n,len(cap(n)),"\n"+cap(n)+"\n") for n in N]
