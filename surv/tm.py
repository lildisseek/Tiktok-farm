"""Тайминг слов серии: python3 tm.py 6 [7 ...]"""
import json, sys
for n in map(int, sys.argv[1:]):
    for i in range(1, 10):
        d = json.load(open(f"voice/{n:02d}-{i:02d}.json"))
        w = d["words"]; o = w[0]["startMs"]
        print(f"{n}.{i} ({(w[-1]['endMs']-o)/1000:.1f})", " ".join(f"{x['text']}{(x['startMs']-o)/1000:.1f}" for x in w))
