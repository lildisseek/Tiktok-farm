import json,glob,sys,numpy as np
exec(open("/home/claude/svid/vmatch.py").read().split("V=json.load")[0])
sys.path.insert(0,"/home/claude/svid");from fm import F,f0,rd as rd2
def emb(x):return E.embed_utterance(preprocess_wav(x,source_sr=16000))
nar=emb(np.concatenate([rd(f"ref/sep/htdemucs/v{i}/vocals.wav",a,b) for i,a,b in Q["рассказчик"]]));mas=emb(np.concatenate([rd(f"ref/sep/htdemucs/v{i}/vocals.wav",a,b) for i,a,b in Q["Маша"]]))
for f in sorted(glob.glob(sys.argv[1])):
    j=json.load(open(f[:-4]+".json"));x=rd(f);p=f0(x);fm=F(f);print(f.split("/")[-1][:-4].ljust(7),"%.2f с"%j["dur"],"рассказчик %.2f Маша %.2f"%(float(emb(x)@nar),float(emb(x)@mas)),"F0",int(np.median(p)) if len(p) else None,"форманты",np.round(fm) if fm is not None else None,j["voice"][:6],j["model"]," ".join(w["text"] for w in j["words"])[:70])
