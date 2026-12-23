import json,numpy as np
exec(open("vmatch.py").read().split("V=json.load")[0])
z=np.load("voices/emb.npz")
S={}
for n,L in Q.items():
    for i,a,b in L:S[(n,i,a)]=E.embed_utterance(preprocess_wav(rd(f"ref/sep/htdemucs/v{i}/vocals.wav",a,b),source_sr=16000))
nar=np.mean([v for k,v in S.items() if k[0]=="рассказчик"],0);nar/=np.linalg.norm(nar)
for k,v in S.items():
    if k[0]!="рассказчик":print(k,"к рассказчику %.3f"%float(v@nar),"к Artur %.3f"%float(v@z["vpUqfpCIn34tjFW4KHjt"]))
k=[v for q,v in S.items() if q[0]=="рассказчик"];print("рассказчик сам к себе",round(float(np.mean([a@nar for a in k])),3))
