"""позы для проверок в Blender (там нет scipy)"""
import sys,pickle,numpy as np
sys.path.insert(0,"/home/claude/town")
import dances as d,dims,re
out={k:getattr(dims,k) for k in dir(dims) if k.startswith("D_") and k not in("D_MON0",)}
o={}
for k,D in out.items():
    b=dict(d.BASE,Rx=-2.2,Rz=3.4,Lx=2.2,Lz=5.2,rx=-.7,lx=.7);o[k]=d.solve_seq(lambda t:{a:(0. if v is None else v) for a,v in b.items()},D,np.arange(6)/30)
pickle.dump(o,open("/tmp/preposes.pkl","wb"));print(list(o))
