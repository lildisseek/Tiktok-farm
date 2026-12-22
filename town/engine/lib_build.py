"""Сборка библиотеки танцев с канала @1bisouuuh: движение (3D-скелет), песня, темп, лучшие куски → /home/claude/dances/lib. Запуск: python3 lib_build.py
Источник: /home/claude/bisou (list.json — ролики канала, clips.py — отрезки, opts.json — настройки переноса, hum/*_3d.npz — движение)."""
import sys,os,json,shutil,subprocess,numpy as np
sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/bisou")
from clips import C
B="/home/claude/bisou/";L="/home/claude/dances/lib/";os.makedirs(L+"songs",exist_ok=True)
E=json.load(open(B+"list.json"))["entries"];E.sort(key=lambda e:-(e.get("view_count") or 0));V=lambda n:E[n-1].get("view_count") or 0;URL=lambda n:"https://www.tiktok.com/@1bisouuuh/video/"+E[n-1]["id"]
O=json.load(open(B+"opts.json"));DEP=set(open(B+"dep.txt").read().split())
# песня: (ролик со звуком, название, чей звук, все ролики канала с этим звуком, темп от-до)
S=dict(
 toctoc=(99,"Toc Toc","звук Weird Dude",[1,2,5,9,10,15,18,26,30,34,46,52,53,88,96,99,106,108,121],(120,170)),
 balenci=(60,"Balenci","Playboi Vert",[6,37,60,62,72,74,76,97,116],(80,170)),
 heyhi=(25,"Hey, hi, hello","звук nickdoesedits0r",[11,19,25,27,32],(80,170)),
 gotta=(36,"Широкая стойка","звук GottaGetItGaming",[17,23,28,36,78,80,120,125],(80,170)),
 sloyer=(4,"Прыжок под SLOYER","звук SLOYER",[4],(80,170)),
 nasty=(7,"Nasty, Jersey Remix","prodbysaint",[7],(80,170)),
 aeao=(115,"AEAO (Slowed)","Dynamicduo, DJ Premier",[56,83,93,95,115],(70,150)),
 supa=(16,"Bop House","звук SUPA",[16],(80,170)),
 fikis=(21,"Слёзы","звук Fikis",[21],(80,170)),
 midas=(29,"Midas Dance","звук Osto",[29,94],(80,170)),
 dudu=(43,"Dudu","DUDU MUSIC",[43,79],(80,170)),
 mj=(82,"Ночной, под Майкла","звук michael_jackson_551",[63,82],(80,170)),
 lux=(40,"Широкая стойка 2","звук luxuryxsh",[40],(80,170)),
 deepend=(48,"Deep End (Hardtekk)","aulol 6eats",[48],(80,170)),
 loser=(66,"Take the L","Fortnite",[66],(80,170)),
 nuja=(124,"Куртка нараспашку","звук nujaork",[89,124],(80,170)),
 huss=(70,"Huss huss huss","голос, без музыки",[70],(80,170)),
 tai=(75,"If you jump","звук Tai2Talented",[75],(80,170)),
 voudy=(92,"Локти в стороны","звук voudyclip",[92],(80,170)),
 nifour=(126,"Бразильский фанк","prod.Nifour",[110,126],(100,170)),
 wipe=(100,"Стряхивает с плеч","звук kookiesandcream",[100],(80,170)),
 jaywalk=(102,"Jaywalking","Fortnite",[102],(80,170)),
 tiktok=(104,"Шаги с щелчком","звук TIK TOK",[104],(80,170)),
 allo=(112,"Allo Doudou","Niska",[112],(80,170)),
 xmas=(128,"Подарок","его микс",[118,128],(80,170)),
 toctoc2=(117,"Toc Toc, вторая версия","Miimii KDS",[117],(80,170)))
# танец: (отрезок съёмки, песня, пригодный кусок с,по, что в нём, сорт)
D=dict(
 toctoc=("b099","toctoc",0,11.3,"прыжки на одной ноге, руки в стороны, указывает пальцем","A"),
 toctoc_b=("b001","toctoc",0,10.9,"то же, с оборотом вокруг себя","A"),toctoc_c=("b002","toctoc",0,9.6,"то же, руки низко","A"),toctoc_d=("b009","toctoc",0,11.3,"то же, с поворотами спиной","A"),
 toctoc_e=("b010","toctoc",0,11.5,"то же, хватается за голову","A"),toctoc_f=("b018","toctoc",0,9.6,"то же, ровная нога","A"),toctoc_g=("b030","toctoc",0,11.2,"то же, наклоны ниже","A"),toctoc_h=("b052","toctoc",.6,10.9,"то же, прыжки выше","B"),
 toctoc_i=("b096b","toctoc",.3,10.2,"то же, машет назад","A"),toctoc_j=("b106","toctoc",.4,9.0,"то же, закрывает голову руками","A"),toctoc_k=("b108","toctoc",.6,10.6,"то же, бег на месте","A"),toctoc_s=("b018s","toctoc",.2,10.8,"спокойный шаг — для второго плана","B"),
 balenci=("b060","balenci",0,6.0,"боком, корпус откинут назад, ладонь ко лбу","A"),balenci_b=("b097","balenci",0,5.9,"то же, с разворотом","A"),balenci_c=("b116","balenci",0,5.4,"то же, рука за голову","A"),balenci_d=("b072","balenci",0,7.0,"то же, крупные прыжки","A"),
 balenci_e=("b076","balenci",0,5.4,"то же, с посохом","B"),balenci_f=("b037","balenci",0,5.4,"0% Balenci → сел → 100% Balenci","A"),balenci_g=("b062","balenci",0,5.4,"то же, с оборотом","B"),
 heyhi=("b025","heyhi",0,6.0,"шаг на камеру, руки в стороны, крестит ногами","A"),heyhi_b=("b027","heyhi",0,6.9,"то же, с оборотом","A"),
 gotta=("b036","gotta",0,11.5,"широкая стойка, локоть вбок, пинок назад","A"),gotta_b=("b017","gotta",0,7.1,"то же, размашистее","A"),gotta_c=("b080","gotta",0,9.5,"то же, руки-крылья","A"),
 sloyer=("b004","sloyer",0,10.3,"прыжки на одной ноге с посохом","A"),nasty=("b007","nasty",0,7.4,"идёт боком, щелчок, падает на руку и встаёт","A"),
 aeao=("b115","aeao",.3,8.1,"выпад, волна руками, шаг боком","A"),aeao_b=("b093","aeao",3.2,12.8,"оборачивается и садится в широкую стойку","B"),aeao_c=("b083","aeao",0,5.4,"опирается спиной, пружинит ногой","B"),
 supa=("b016","supa",0,5.1,"медленный разворот, руки у груди","B"),fikis=("b021","fikis",0,9.7,"качается, грозит пальцем, вытирает слёзы","A"),midas=("b029","midas",0,8.4,"удары ногами, кулаки","A"),
 dudu=("b043","dudu",.2,5.0,"рука к плечу наискосок, ноги на месте","A"),dudu_s=("b043s","dudu",.2,5.0,"то же, для второго в паре","A"),mj=("b082","mj",2.0,10.2,"стоит, указывает вдаль, поправляет шляпу","B"),
 lux=("b040","lux",0,8.6,"широкая стойка, пинки назад","A"),deepend=("b048","deepend",0,7.3,"попурри: откидывается назад, широкая стойка, прыжки","B"),loser=("b066","loser",0,8.9,"буква L на лбу, ноги в стороны","A"),nuja=("b124","nuja",.6,6.1,"широкая стойка, распахивает куртку","A"),huss=("b070","huss",0,7.9,"широкая стойка, рука с посохом","A"),
 tai=("b075a","tai",0,3.5,"перекрёстный шаг, руки у груди","A"),tai_b=("b075b","tai",0,3.3,"руки вверх, выпад в сторону","A"),tai_c=("b075c","tai",0,2.7,"ноги крест-накрест, руки волной","A"),
 voudy=("b092","voudy",0,9.5,"прыжки, предплечья в стороны","A"),nifour=("b126","nifour",2.8,8.3,"рука к подбородку, пружинит","B"),wipe=("b100","wipe",.7,11.2,"наклон, рука в сторону, подпрыгивает","A"),jaywalk=("b102","jaywalk",0,6.6,"развязная походка, руки врозь","A"),
 tiktok=("b104","tiktok",0,4.5,"шаги в стороны, щелчок пальцами","B"),allo=("b112","allo",0,11.5,"боком в стойке, тянет руки","A"),xmas=("b128","xmas",0,11.6,"прыжки на одной ноге, размах руками","A"),xmas_b=("b118","xmas",.9,10.8,"то же","A"),toctoc2=("b117","toctoc2",0,11.1,"высокое колено, потом широкая стойка","A"))
SH={1:0,2:0,9:0,30:0,96:0,99:0,108:0,10:-.160,18:-.050,52:-.050,106:.828, 6:.319,37:.319,62:.319,76:.319,116:.319, 83:2.125}      # время песни = время ролика + сдвиг
def onset_fit(f,a,d,lo,hi):
    import beat;return beat.fit(f,a,d,lo,hi)
def motion(f):
    z=np.load(f);X=z["X"];T=z["T"];M=(X[:,11:12]+X[:,12:13])/2;Y=X-M*np.array([1,1,0]);v=np.linalg.norm(np.gradient(Y,T,axis=0),axis=-1)[:,[7,8,9,10,13,14,15,16,0]].mean(1);k=np.hanning(9);return T,np.convolve(v,k/k.sum(),"same")
def main():
    subprocess.run(["true"]);songs={}
    for k,(n,name,by,al,(lo,hi)) in S.items():
        f=L+f"songs/{k}.flac"
        if not os.path.exists(f):subprocess.run(["ffmpeg","-v","error","-y","-i",B+f"v/b{n:03d}.mp4","-vn","-ac","2","-ar","48000","-sample_fmt","s16",f],check=True)
        dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout);songs[k]=dict(name=name,by=by,views=sum(map(V,al)),videos=len(al),url=URL(n),file=f"songs/{k}.flac",dur=round(dur,2))
    out={}
    for k,(c,s,a,b,what,gr) in D.items():
        n,t0,t1,_=C[c];src=B+f"hum/{c}_3d.npz";shutil.copy(src,L+k+".npz");op={q:w for q,w in O.get(c,{}).items() if q not in("t0","t1")}
        if c in DEP:op.setdefault("trend",1.)
        off=round(t0+SH.get(n,0.),3);T,m=motion(src);sf=L+f"songs/{s}.flac"
        if "bpm" not in songs[s]:
            p,bpm,fb=onset_fit(sf,max(0,off+a),b-a,60,210);songs[s].update(bpm=round(float(bpm),1),beat0=round(float((max(0,off+a)+fb)%(60/bpm)),3),power=round(float(p),1))
        P=60/songs[s]["bpm"];b0=songs[s]["beat0"];st=[t for t in (b0+i*P-off for i in range(200)) if a<=t<=b];best=[]
        for nb in(16,12,8,4):
            W=[(float(m[(T>=t)&(T<t+nb*P)].mean()),t) for t in st if t+nb*P<=b+.05]
            if W:
                w=max(W);best=[round(w[1],3),round(nb*P,3),nb]
                if nb*P<=6.6:break
        out[k]=dict(clip=c,song=s,off=off,a=a,b=b,what=what,grade=gr,views=V(n),url=URL(n),opt=op,best=best,energy=round(float(m[(T>=a)&(T<=b)].mean()),2))
    json.dump(dict(songs=songs,dances=out),open(L+"lib.json","w"),ensure_ascii=False,indent=1)
    for k,v in sorted(songs.items(),key=lambda q:-q[1]["views"]):
        print(f'{v["views"]/1e6:6.1f}M {k:9} {v["name"]:26} {v["by"]:26} темп {v["bpm"]:5} сила {v["power"]:5} доля {v["beat0"]:.3f} | '+", ".join(f'{q}[{w["a"]}-{w["b"]} лучший {w["best"]}]' for q,w in out.items() if w["song"]==k)[:200])
if __name__=="__main__":main()
