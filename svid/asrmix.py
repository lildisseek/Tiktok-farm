"""разборчивость готового звука: доля слов сценария, которые слышит распознавание в сведённой дорожке"""
import sys,subprocess,re,importlib,difflib,numpy as np
from faster_whisper import WhisperModel
sys.path.insert(0,"/home/claude/svid");A=sys.argv[1:];sys.argv=["x","none"]
M=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2);nr=lambda s:re.sub(r"[^а-яё0-9 ]"," ",s.lower().replace("ё","е")).split()
for n in A:
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"/home/claude/svid/out/SVID-{n}.mp4","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
    m=importlib.import_module("ep"+n);y=nr(" ".join(s.text for s in M.transcribe(x,language="ru",beam_size=3,condition_on_previous_text=False,vad_filter=False)[0]));bad=[];tot=ok=0
    w=[(q,l["i"]) for l in m.ep.L for q in nr(" ".join(z["t"] for z in l["words"]))];S=difflib.SequenceMatcher(None,[a for a,_ in w],y,autojunk=False);hit=set()
    for b in S.get_matching_blocks():hit|=set(range(b.a,b.a+b.size))
    miss=[w[i] for i in range(len(w)) if i not in hit and not any(difflib.SequenceMatcher(None,w[i][0],z).ratio()>.72 for z in y)]
    print(n,f"{100*(1-len(miss)/len(w)):.0f}%","не расслышано:",miss,flush=True)
