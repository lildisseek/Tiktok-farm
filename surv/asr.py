"""Проверка озвучки: распознать и сравнить с текстом; python3 asr.py 1 2 …"""
import sys,glob,subprocess,json,re,numpy as np,difflib
from faster_whisper import WhisperModel
import script
m=WhisperModel("small",device="cpu",compute_type="int8")
N=lambda s:re.sub(r"[^а-я0-9 ]","",s.lower().replace("ё","е")).split()
for n in map(int,sys.argv[1:]):
    tot=0
    for i,t in enumerate(script.text(n)):
        f=f"voice/{n:02d}-{i+1:02d}"
        a=np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-i",f+".mp3","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
        g,_=m.transcribe(a,language="ru",beam_size=5);h=" ".join(x.text.strip() for x in g)
        d=json.load(open(f+".json"));tot+=d["dur"]
        r=difflib.SequenceMatcher(None,N(t),N(h)).ratio()
        print(f"{n}-{i+1} {d['dur']:.1f}s {r:.2f} {'' if r>.9 else '<<<'} {h}")
    print(n,"итого голос",round(tot,1))
