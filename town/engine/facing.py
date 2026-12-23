"""facing.py клип t0 длина [варианты…] — доля времени лицом к зрителю у каждого варианта танца (1 — всё время лицом)"""
import sys,numpy as np;sys.path.insert(0,"/home/claude/town")
import lib,rigmap as R,dances as d
def face(k,t0,dur):
    H=R.load(lib.npz(k));o=lib.opt(k);P=R.clip(H,d.D_H,0,float(H["T"][-1]),**o)[int(max(0,t0)*30):int((t0+dur)*30)];v=np.array([(p["chest"][1]@np.array([0,-1.,0]))[1] for p in P]);return float((v<-.45).mean()),float(v.mean())
if __name__=="__main__":
    m,t0,dur=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
    for k in sys.argv[4:] or lib.variants(m):
        try:t=lib.same(m,t0,k) if k!=m else t0;print(k,round(t,2),*[round(x,2) for x in face(k,t,dur)])
        except Exception as e:print(k,"—",str(e)[:70])
