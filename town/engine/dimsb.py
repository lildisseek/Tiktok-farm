"""размеры монстров для сцены (в Blender нет scipy, поэтому dims.py туда не импортируется): D — из ep.pkl и из frozen_dims"""
import pickle
from stage import G
D=dict(G.E["DIM"]);
try:D.update(pickle.load(open(G.ep+"/frozen_dims.pkl","rb")))
except FileNotFoundError:pass
