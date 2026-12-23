"""Место титров без ручного просмотра: bl -b Town-ENN.blend -P autotop.py  → top.txt (планы, где титр наверху).
Проецирует лица и надписи сцены на кадр и ставит титр туда, где он их не закрывает (по умолчанию — вниз)."""
import bpy,json,sys,unicodedata
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as W2C
s=bpy.context.scene;s.render.resolution_x,s.render.resolution_y=1080,1920;dg=bpy.context.evaluated_depsgraph_get
E=json.load(open("ep.json"));SH=E["shots"];HX=(.5-.30,.5+.30)
BOT,TOP=(951/1280+.018,1061/1280-.014),(253/1280+.018,363/1280-.014)
RIGS=[o for o in bpy.data.objects if o.type=='ARMATURE' and "head" in o.data.bones]
MESH={r.name:next((c for c in r.children if c.type=='MESH' and c.data.shape_keys),None) or next((c for c in r.children if c.type=='MESH'),None) for r in RIGS}
TXT=[o for o in bpy.data.objects if o.type=='FONT' or o.name.startswith(("Текст","текст","Надпись"))]
def headbox(r):
    """вершины группы head в осях кости — один раз на персонажа"""
    m=MESH[r.name];g=m.vertex_groups.get("head")
    if g is None:return None
    b=r.data.bones["head"].matrix_local.inverted();P=[b@v.co for v in m.data.vertices if any(q.group==g.index and q.weight>.8 for q in v.groups)]
    if not P:return None
    xs,ys,zs=([p[i] for p in P] for i in range(3));q=lambda a,k:sorted(a)[int(k*(len(a)-1))]
    return [Vector((x,y,z)) for x in(q(xs,.04),q(xs,.96)) for y in(q(ys,.04),q(ys,.96)) for z in(q(zs,.04),q(zs,.96))]
HB={}
def rect(P,cam):
    Q=[W2C(s,cam,p) for p in P]
    if min(q.z for q in Q)<=.1:return None
    return min(q.x for q in Q),max(q.x for q in Q),1-max(q.y for q in Q),1-min(q.y for q in Q)
def cover(R,Z):
    """какую долю высоты лица закрывает полоса титра"""
    x0,x1,y0,y1=R
    if x1<HX[0] or x0>HX[1] or y1<=y0:return 0.
    hx=(min(x1,HX[1])-max(x0,HX[0]))/max(x1-x0,1e-6);return max(0.,min(y1,Z[1])-max(y0,Z[0]))/(y1-y0)*min(1.,hx*1.4)
words=[(w["a"],w["b"]) for v in E["voice"] for w in v["words"] if w["t"].strip("—- ")]
top=[];log=[]
for x in SH:
    a,b=x["t"],x["t"]+x["dur"];ts=sorted({round(min(b-.04,max(a+.02,(p+q)/2)),3) for p,q in words if q>a+.05 and p<b-.05})
    if not ts:continue
    if len(ts)>5:ts=[ts[int(i*(len(ts)-1)/4)] for i in range(5)]
    lo=hi=0.
    for t in ts:
        s.frame_set(int(t*30)+1);cam=s.camera;d=dg()
        for r in RIGS:
            m=MESH[r.name]
            if m is None or m.hide_render:continue
            if r.name not in HB:HB[r.name]=headbox(r)
            if not HB[r.name]:continue
            re=r.evaluated_get(d);M=re.matrix_world@re.pose.bones["head"].matrix;R=rect([M@p for p in HB[r.name]],cam)
            if not R or R[1]<.02 or R[0]>.98:continue
            big=min(1.,(R[3]-R[2])/.05);lo+=cover(R,BOT)*big/len(ts);hi+=cover(R,TOP)*big/len(ts)
        for o in TXT:
            if o.hide_render:continue
            oe=o.evaluated_get(d);R=rect([oe.matrix_world@Vector(c) for c in oe.bound_box],cam)
            if not R or R[3]-R[2]<.012 or R[1]-R[0]<.12:continue
            lo+=.8*cover(R,BOT)/len(ts);hi+=.8*cover(R,TOP)/len(ts)
    if lo>.22 and hi<lo-.10:top.append(x["name"])
    log.append(f'{x["name"]:32s} низ {lo:.2f} верх {hi:.2f}'+("  ← наверх" if x["name"] in top else ""))
open("top.txt","w").write(",".join(top));print("\n".join(log));print("TOP:",",".join(top))
