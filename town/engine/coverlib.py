"""Кадр для обложки: позы берём из готовой сцены и замораживаем. В файле серии: from coverlib import *; …; shoot(…)"""
import bpy,sys,json,math
from mathutils import Vector,Quaternion
sys.path.insert(0,"/home/claude/town")
a=sys.argv[sys.argv.index("--")+1:];s=bpy.context.scene;S={x["name"]:x for x in json.load(open("ep.json"))["shots"]}
def fr(n,t):return S[n]["f0"]+min(S[n]["n"]-1,int(round(t*30)))
def grab(who,n,t):
    """(поза, мимика) персонажа в плане n через t секунд"""
    arm=bpy.data.objects[who+" риг"];s.frame_set(fr(n,t));kb={}
    for o in arm.children:
        if o.type=='MESH' and o.data.shape_keys:kb={k.name:k.value for k in o.data.shape_keys.key_blocks}
    return {p.name:(p.location.copy(),p.rotation_quaternion.copy(),p.scale.copy()) for p in arm.pose.bones},kb
def freeze(who,P,loc,rz,sc,nod=0.,hide=(),**face):
    arm=bpy.data.objects[who+" риг"];pose,kb=P;kb.update(face);arm.animation_data_clear()
    for p in arm.pose.bones:p.location,p.rotation_quaternion,p.scale=pose[p.name]
    arm.location=loc;arm.rotation_euler=(0,0,math.radians(rz));arm.scale=(sc,)*3
    for o in arm.children:
        if o.type!='MESH':continue
        if o.name in(who,) or o.data.shape_keys:
            o.animation_data_clear();o.hide_render=False
            if o.data.shape_keys:
                o.data.shape_keys.animation_data_clear()
                for k,v in kb.items():
                    if k in o.data.shape_keys.key_blocks:o.data.shape_keys.key_blocks[k].value=v
        elif any(o.name.startswith(h) for h in hide):o.animation_data_clear();o.hide_render=True
    if nod:
        for b_ in("head","head.lag"):
            if b_ in arm.pose.bones:arm.pose.bones[b_].rotation_quaternion=arm.pose.bones[b_].rotation_quaternion@Quaternion((1,0,0),nod)
def off(*pre):
    for o in bpy.data.objects:
        if o.name.startswith(pre):o.animation_data_clear();o.hide_render=True
def on(*pre):
    for o in bpy.data.objects:
        if o.name.startswith(pre):o.animation_data_clear();o.hide_render=False
def shoot(p,l,lens):
    cam=s.camera;cam.animation_data_clear();cam.data.animation_data_clear();cam.location=p;cam.rotation_mode='QUATERNION';cam.rotation_quaternion=(Vector(l)-Vector(p)).to_track_quat('-Z','Y');cam.data.lens=lens
    w=int(a[1]) if len(a)>1 else 540;s.render.resolution_x,s.render.resolution_y=w,w*16//9;s.eevee.taa_render_samples=int(a[2]) if len(a)>2 else 8;s.render.use_motion_blur=False;s.eevee.shadow_resolution_scale=1.;s.render.image_settings.file_format='PNG';s.render.filepath=a[0];bpy.ops.render.render(write_still=True)
