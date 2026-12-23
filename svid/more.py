import json,glob,subprocess,os,concurrent.futures as cf,numpy as np
V=json.load(open("voices/ru.json"));N={}
for f in glob.glob("/tmp/claude-tool-results/*/*.txt"):
    try:d=json.load(open(f))
    except Exception:continue
    if not isinstance(d,dict):continue
    for v in d.get("voices",[]):
        if v["voice_id"] not in V and v.get("preview_url"):N[v["voice_id"]]=(v["name"].strip(),v["labels"].get("gender",""),v["preview_url"],(v.get("description") or "")[:160])
print("новых",len(N));json.dump(N,open("voices/other.json","w"),ensure_ascii=False)
def dl(i):
    p=f"voices/{i}.mp3"
    if os.path.exists(p) and os.path.getsize(p)>5000:return 1
    subprocess.run(["curl","-sfL","--max-time","30","-o",p,N[i][2]]);return int(os.path.exists(p) and os.path.getsize(p)>5000)
with cf.ThreadPoolExecutor(8) as ex:print("скачано",sum(ex.map(dl,N)))
exec(open("vmatch.py").read().split("V=json.load")[0])
B={}
for i in N:
    try:B[i]=E.embed_utterance(preprocess_wav(rd(f"voices/{i}.mp3"),source_sr=16000))
    except Exception as e:print(i,e)
np.savez("voices/emb2.npz",**B)
z=np.load("voices/emb.npz");A={**{k:z[k] for k in z.files},**B};NM={**{k:v[:2] for k,v in V.items()},**{k:v[:2] for k,v in N.items()}}
S=[E.embed_utterance(preprocess_wav(rd(f"ref/sep/htdemucs/v{i}/vocals.wav",a,b),source_sr=16000)) for i,a,b in Q["Маша"]]
print("Маша между собой");print(np.round(np.array([[float(a@b) for a in S] for b in S]),2))
for n in Q:
    x=np.concatenate([rd(f"ref/sep/htdemucs/v{i}/vocals.wav",a,b) for i,a,b in Q[n]]);e=E.embed_utterance(preprocess_wav(x,source_sr=16000))
    T=sorted(((float(e@A[i]),*NM[i],i) for i in A),reverse=True)[:6];print("==",n);[print("   %.3f %-42s %-7s %s"%(s,a[:42],g,i)) for s,a,g,i in T]
