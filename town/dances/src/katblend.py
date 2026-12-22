"""Все сцены каталога в одном файле: bl -b --factory-startup -P katblend.py -- выход.blend ширина высота номер[,номер…]"""
import bpy,sys,pickle,os,math,glob
sys.path.insert(0,"/home/claude/town")
import models as M,anim_io as A
a=sys.argv[sys.argv.index("--")+1:];out,W,H=os.path.abspath(a[0]),int(a[1]),int(a[2]);want=a[3].split(",");F=[f for f in sorted(glob.glob("/home/claude/dances/katalog/*.pkl")) if os.path.basename(f)[:2] in want]
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;col=s.collection;f0=1;ST=44.;B=M.MB();SKY=['7fc4ff','ffc46b','9be0b0','ffa9a0','c3b1ff','8fdcea'];FL=['f0c060','e79a55','6fbf86','e98479','9d8be0','62bccb']
cd=bpy.data.cameras.new("c");c=bpy.data.objects.new("c",cd);col.objects.link(c);s.camera=c;cd.sensor_fit='VERTICAL';cd.sensor_height=32;cd.lens=50;K=[];kf=[]
for i,f in enumerate(F):
    P=pickle.load(open(f,"rb"));n=P["n"];x=ST*i;B.box((x,0,-.05),(ST,60,.1),FL[i%6]);B.box((x,20,10),(ST,.5,24),SKY[i%6]);K.append((f0,(x,-P["dist"],P["cz"]),math.pi/2-P.get("tilt",.02)))
    for j,q in enumerate(P["actors"]):
        arm,obs=M.human(f"{q['who']}_{i}_{j}",col,q["D"],M.SPEC[q["who"]]);fr=list(range(f0,f0+n));A.bake(arm,fr,q["poses"],jaw=[.25]*n);l=q.get("loc",(0,0,0));arm.location=(l[0]+x,l[1],l[2]);arm.rotation_euler=(0,0,math.radians(q.get("rz",0)));arm.scale=(q.get("sc",1),)*3
        kb=obs[1].data.shape_keys;kb.animation_data_create();act=bpy.data.actions.new(f"лицо_{i}_{j}");kb.animation_data.action=act
        for k,v in (q.get("face") or {}).items():
            if k in kb.key_blocks:A.addkeys(act,f'key_blocks["{k}"].value',0,fr,v)
        A.slot(kb)
        for o in [arm,*obs]:
            for at in("hide_render","hide_viewport"):
                for fr_,v in((0,True),(f0-1,False),(f0+n+1,True)):setattr(o,at,v);o.keyframe_insert(at,frame=max(0,fr_) if v or f0>1 else 0)
    f0+=n
for t,l,r in K:
    c.location=l;c.rotation_euler=(r,0,0)
    for at in("location","rotation_euler"):c.keyframe_insert(at,frame=t-.5)
from bpy_extras import anim_utils
def curves(o):
    ac=o.animation_data.action
    try:return list(ac.fcurves)
    except Exception:return [f for L in ac.layers for S in L.strips for b in S.channelbags for f in b.fcurves]
for f in curves(c):
    for k in f.keyframe_points:k.interpolation='CONSTANT'
B.obj("g",col);w=bpy.data.worlds.new("w");s.world=w;w.use_nodes=True;b=w.node_tree.nodes["Background"];b.inputs[0].default_value=(.45,.68,1,1);b.inputs[1].default_value=.85
l=bpy.data.lights.new("s","SUN");l.energy=3.3;l.angle=.08;o=bpy.data.objects.new("s",l);o.rotation_euler=(.75,-.38,.3);col.objects.link(o)
s.render.engine='BLENDER_EEVEE_NEXT';s.eevee.taa_render_samples=6;s.eevee.use_shadows=True;s.render.use_motion_blur=True;s.render.motion_blur_shutter=.35;s.render.motion_blur_position='CENTER';s.view_settings.view_transform='Standard'
s.render.resolution_x,s.render.resolution_y=W,H;s.render.resolution_percentage=100;s.render.fps=30;s.frame_start,s.frame_end=1,f0-1;s.render.image_settings.file_format='PNG';bpy.ops.wm.save_as_mainfile(filepath=out,compress=True);print("КАДРОВ",f0-1,"сцен",len(F))
