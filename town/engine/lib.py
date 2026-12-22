"""Библиотека готовых танцев с музыкой (/home/claude/dances/lib, сборка — lib_build.py). Снимать движение заново не нужно.

Список:            python3 lib.py            (или python3 lib.py toctoc — все варианты одной песни)
В timeline серии:  start(папка, озвучка, 1.28, dict(toc="lib:toctoc", toc2="lib:toctoc_d"), ...)
                   t0, d = lib.win("toctoc")                 # лучший кусок, ровно по долям; lib.win("toctoc", beats=8, at=2.) — своё
                   mdance("танец", "toc", t0, d, кто, камера, лицо)
В sound серии:     load(V_, dict(toc="lib:toctoc"))          # песня уже выровнена под движение
Новая машина:      python3 lib.py --restore  — движение из репозитория (town/dances/lib), песни скачает заново.
Толпа в такт:      варианты одной песни идут на одном времени песни: lib.same("toctoc", t0, "toctoc_d") — какой t0 дать второму танцору."""
import json,sys
L="/home/claude/dances/lib/"
_J=None
def _j():
    global _J
    if _J is None:_J=json.load(open(L+"lib.json",encoding="utf-8"))
    return _J
def item(k):
    k=k[4:] if k.startswith("lib:") else k;D=_j()["dances"]
    if k not in D:raise KeyError(f"нет танца {k}; есть: "+", ".join(D))
    return dict(D[k],id=k)
def npz(k):return L+item(k)["id"]+".npz"
def opt(k):return dict(item(k)["opt"])
def song(k):
    """(файл, время песни в начале съёмки, длина) — для sound.load"""
    d=item(k);s=_j()["songs"][d["song"]];return (L+s["file"],d["off"],round(min(d["b"],s["dur"]-d["off"]),2))
def beat(k):return 60/_j()["songs"][item(k)["song"]]["bpm"]
def win(k,beats=None,at=None):
    """(t0, длина) в секундах съёмки: лучший кусок или beats долей, начиная с ближайшей к at доли"""
    d=item(k);P=beat(k);b0=_j()["songs"][d["song"]]["beat0"];t0,n=d["best"][0],beats or d["best"][2]
    if at is not None:i=round((at+d["off"]-b0)/P);t0=b0+i*P-d["off"]
    while t0<d["a"]-1e-3:t0+=P
    while t0+n*P>d["b"]+.05 and t0-P>=d["a"]-1e-3:t0-=P
    if t0+n*P>d["b"]+.2:raise ValueError(f"{k}: {n} долей ({n*P:.1f} с) не помещаются, есть {d['a']}–{d['b']} с")
    return round(t0,3),round(n*P,3)
def same(k,t0,k2):
    """время съёмки k2, которое звучит одновременно с t0 у k (одна и та же песня)"""
    a,b=item(k),item(k2)
    if a["song"]!=b["song"]:raise ValueError(f"{k} и {k2} — разные песни")
    t=round(t0+a["off"]-b["off"],3)
    if t<b["a"]-.05 or t>b["b"]:raise ValueError(f"{k2} в этот момент песни ещё не танцует: его кусок — с {round(b['a']+b['off']-a['off'],2)} по {round(b['b']+b['off']-a['off'],2)} с по времени {k}")
    return t
def variants(k):s=item(k)["song"];return [q for q,d in _j()["dances"].items() if d["song"]==s]
def restore(repo="/home/claude/tiktok-farm/town/dances/lib"):
    """Пустая машина: движение и список — из репозитория, песни — заново со страниц роликов (в репозитории их нет, он публичный)."""
    import os,glob,shutil,subprocess,tempfile
    os.makedirs(L+"songs",exist_ok=True)
    for f in glob.glob(repo+"/*"):
        if os.path.isfile(f) and not os.path.exists(L+os.path.basename(f)):shutil.copy(f,L)
    for k,v in _j()["songs"].items():
        if os.path.exists(L+v["file"]):continue
        t=tempfile.mkdtemp();subprocess.run(["yt-dlp","-q","--no-warnings","-f","bv*+ba/b","-o",t+"/v.%(ext)s",v["url"]],check=True)
        subprocess.run(["ffmpeg","-v","error","-y","-i",glob.glob(t+"/v.*")[0],"-vn","-ac","2","-ar","48000","-sample_fmt","s16",L+v["file"]],check=True);print("песня",k,flush=True)
if __name__=="__main__" and sys.argv[1:]==["--restore"]:restore();sys.exit()
if __name__=="__main__":
    J=_j();only=sys.argv[1:]
    for s,v in sorted(J["songs"].items(),key=lambda q:-q[1]["views"]):
        if only and s not in only and not set(only)&{q for q,d in J["dances"].items() if d["song"]==s}:continue
        print(f'\n{v["views"]/1e6:.0f} млн  {v["name"]} ({v["by"]}), {v["bpm"]:.0f} уд/мин')
        for q,d in J["dances"].items():
            if d["song"]==s:print(f'   lib:{q:11} {d["grade"]} {d["b"]-d["a"]:4.1f} с  {d["what"]}   лучший кусок {d["best"][0]:.2f}+{d["best"][1]:.2f}  {d["url"]}')
