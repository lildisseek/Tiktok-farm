import sys,subprocess,os;sys.path.insert(0,'.')
from clips import C
from concurrent.futures import ThreadPoolExecutor
RAW=set("b002 b010 b018 b018s b060 b096a b096b b099 b106 b108 b116 b117 b036 b021 b066 b082 b107 b104 b119 b052 b122a b122b b070 b009".split())
DEP=set("b010 b106 b108 b118 b128 b052 b025 b027 b017 b102 b083 b092 b030 b001 b004 b005 b095 b087 b093 b112".split())
def f(k):
    if os.path.exists(f"hum/{k}_3d.npz") and k!="b002":return k+" есть"
    r=subprocess.run([sys.executable,"-W","ignore","/home/claude/town/fit3d.py",f"hum/{k}.npz" if k in RAW else f"hum/{k}_s.npz",f"hum/{k}_3d.npz"]+(["--depth"] if k in DEP else []),capture_output=True,text=True)
    L=[l for l in r.stdout.split("\n") if "ошибка в кадре" in l or l.startswith("глубина") or l.startswith("голова")];return k+" | "+" | ".join(L)+(r.stderr[-300:] if r.returncode else "")
with ThreadPoolExecutor(2) as ex:
    for o in ex.map(f,C):print(o,flush=True)
