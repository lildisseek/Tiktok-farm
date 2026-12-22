"""Кадр для обложки: монстр танцует у ворот, герой — перед ним. bl -b Town-E06.blend -P coverscene.py -- out.png [ширина] [сэмплы]"""
import bpy,sys,json,math
from mathutils import Vector
a=sys.argv[sys.argv.index("--")+1:];s=bpy.context.scene;S={x["name"]:x for x in json.load(open("/home/claude/ep06/ep.json"))["shots"]}
def fr(n,t):return S[n]["f0"]+int(round(t*30))
def grab(arm,f):
    s.frame_set(f);kids=[o for o in arm.children if o.type=='MESH'];kb={}
    for o in kids:
        if o.data.shape_keys:kb={k.name:k.value for k in o.data.shape_keys.key_blocks}
    return {p.name:(p.location.copy(),p.rotation_quaternion.copy(),p.scale.copy()) for p in arm.pose.bones},kb
def freeze(arm,pose,kb,loc,rz,sc):
    arm.animation_data_clear()
    for p in arm.pose.bones:p.location,p.rotation_quaternion,p.scale=pose[p.name]
    arm.location=loc;arm.rotation_euler=(0,0,math.radians(rz));arm.scale=(sc,)*3
    for o in arm.children:
        if o.type!='MESH':continue
        o.animation_data_clear();o.hide_render=False
        if o.data.shape_keys:
            o.data.shape_keys.animation_data_clear()
            for k,v in kb.items():o.data.shape_keys.key_blocks[k].value=v
mon=bpy.data.objects["monster риг"];hero=bpy.data.objects["hero риг"]
pm,km=grab(mon,fr("Танец: монстр",float(a[3]) if len(a)>3 else 2.6));ph,kh=grab(hero,fr("Танец: я",float(a[4]) if len(a)>4 else 2.5))
s.frame_set(fr("Дед Мороз",.6))
for o in bpy.data.objects:
    if o.parent and o.parent.name=="moroz риг":o.animation_data_clear();o.hide_render=True
km.update(angry=.55,squint=.10,up=.3,wide=.5);kh.update(blink=0,winkL=0,winkR=0,smile=1.1,op=.75,up=.7,squint=0,sad=0,angry=0)
freeze(mon,pm,km,(0,-6.5,0),0,3.0);freeze(hero,ph,kh,(.2,-19.5,.22),0,1.12)
from mathutils import Quaternion
for b_ in("head","head.lag"):
    if b_ in hero.pose.bones:hero.pose.bones[b_].rotation_quaternion=hero.pose.bones[b_].rotation_quaternion@Quaternion((1,0,0),-.30)
for o in list(hero.children):
    if o.name in("Рюкзак","Фонарик") or o.name.startswith("Слеза"):o.animation_data_clear();o.hide_render=True
cam=s.camera;cam.animation_data_clear();cam.data.animation_data_clear();cam.location=(-1.9,-36.5,2.3);cam.rotation_quaternion=(Vector((.1,-14,5.6))-cam.location).to_track_quat('-Z','Y');cam.data.lens=24.5
w=int(a[1]) if len(a)>1 else 540;s.render.resolution_x,s.render.resolution_y=w,w*16//9;s.eevee.taa_render_samples=int(a[2]) if len(a)>2 else 8;s.render.use_motion_blur=False;s.eevee.shadow_resolution_scale=1.
s.render.image_settings.file_format='PNG';s.render.filepath=a[0];bpy.ops.render.render(write_still=True)
