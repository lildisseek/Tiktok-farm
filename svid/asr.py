import json,glob,re,sys,subprocess
import numpy as np
from faster_whisper import WhisperModel
sys.path.insert(0,"/home/claude/svid/txt");import script
M=WhisperModel("large-v3" if len(sys.argv)<2 else sys.argv[1],device="cpu",compute_type="int8",cpu_threads=2)
rd=lambda p:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
n=lambda s:re.sub(r"[^а-яё0-9 ]"," ",s.lower().replace("ё","е")).split()
for k,(t,L) in script.E.items():
    for i,(r,tag,x) in enumerate(L,1):
        try:y=" ".join(s.text for s in M.transcribe(rd(f"/home/claude/svid/voice/{k:02d}-{i:02d}.mp3"),language="ru",beam_size=3)[0])
        except Exception as e:print(k,i,"нет файла");continue
        a,b=n(x),n(y)
        if a!=b:print(f"{k:02d}-{i:02d}",r,"|",x,"|",y.strip(),flush=True)
print("конец")
