import json,numpy as np,subprocess,glob,os
import torch;_l=torch.load;torch.load=lambda *a,**k:_l(*a,**dict(k,weights_only=False))  # веса лежат в самом пакете resemblyzer
from resemblyzer import VoiceEncoder,preprocess_wav
E=VoiceEncoder("cpu",verbose=False)
def rd(p,a=None,b=None):
    c=["ffmpeg","-v","error"]+(["-ss",str(a),"-t",str(b-a)] if a is not None else [])+["-i",p,"-ac","1","-ar","16000","-f","f32le","-"];return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32)
Q={"рассказчик":[(1,0,5.7),(1,7.7,11.7),(1,12.8,19.8),(1,23,28.7),(1,30,42.6),(1,60.9,65.7),(2,1.2,7.1),(2,8.3,16),(2,16.3,20.6),(2,33.5,36.2),(2,40.7,45),(2,47.3,52.4),(2,60,62.3),(3,.0,3.3),(3,16.7,24.1),(3,25.4,37),(3,44.3,54.4),(3,58.2,71.9),(3,80.6,84)],
"Маша":[(1,49.5,53.1),(2,20.8,24.2),(2,45.1,46.6),(2,57.6,59.7),(3,7.2,9),(3,12.4,16),(3,55.5,57.2)],"папа":[(1,70.1,72.7),(2,68.7,70.6),(3,3.8,5.8),(3,9.8,11.8),(3,79,80.4)],"коп":[(3,72.6,74.4)],"Вася":[(2,32,33.3)],"смс":[(2,53.5,55.4)]}
V=json.load(open("voices/ru.json"));B={}
if os.path.exists("voices/emb.npz"):z=np.load("voices/emb.npz");B={k:z[k] for k in z.files}
for i in V:
    if i in B:continue
    try:B[i]=E.embed_utterance(preprocess_wav(rd(f"voices/{i}.mp3"),source_sr=16000))
    except Exception as e:print(i,e)
np.savez("voices/emb.npz",**B)
for n,L in Q.items():
    x=np.concatenate([rd(f"ref/sep/htdemucs/v{i}/vocals.wav",a,b) for i,a,b in L]);e=E.embed_utterance(preprocess_wav(x,source_sr=16000));S=sorted(((float(e@B[i]),V[i][0],i,V[i][1]) for i in B),reverse=True)[:7];print("==",n,round(len(x)/16000,1),"с");[print("  %.3f %-46s %s %s"%(s,nm[:46],i,g)) for s,nm,i,g in S]
