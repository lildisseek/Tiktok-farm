"""Проба танца на скине: bl -b --factory-startup -P tclip.py -- pkl режим(wb|ee) ширина высота выход_папка"""
import bpy,sys,pickle,os,math
sys.path.insert(0,"/home/claude/town")
import models as M,anim_io as A,cast
a=sys.argv[sys.argv.index("--")+1:];P=pickle.load(open(a[0],"rb"));mode,W,H,out=a[1],int(a[2]),int(a[3]),a[4];os.makedirs(out,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;col=s.collection;n=len(P["poses"]);fr=list(range(1,n+1));name=P["who"]
import beasts as X
arm,obs=(X.beast(name,col,P["D"],getattr(X,name.upper())) if name in("pickle",) else X.ball_man(name,col,P["D"],2.35,3.6,X.MOON) if name=="moon" else M.dog("dog",col,P["D"]) if name=="dog" else M.monster(name,col,P["D"],"vrat",__import__("cast").ex_vrat) if name=="monster" else M.human(name,col,P["D"],M.SPEC[name]))
A.bake(arm,fr,P["poses"],jaw=P.get("jaw",[.3]*n))
if P.get("face"):
    kb=obs[1].data.shape_keys;kb.animation_data_create();act=bpy.data.actions.new("лицо");kb.animation_data.action=act
    for k,v in P["face"].items():
        if k in kb.key_blocks:A.addkeys(act,f'key_blocks["{k}"].value',0,fr,v)
    A.slot(kb)
B=M.MB();B.box((0,0,-.05),(80,80,.1),'f0c060');B.box((0,14,6),(80,.5,14),'7fc4ff');B.obj("g",col)
for i in range(-6,7):
    pass
w=bpy.data.worlds.new("w");s.world=w;w.use_nodes=True;b=w.node_tree.nodes["Background"];b.inputs[0].default_value=(.45,.68,1,1);b.inputs[1].default_value=.8
l=bpy.data.lights.new("s","SUN");l.energy=3.4;l.angle=.08;o=bpy.data.objects.new("s",l);o.rotation_euler=(.75,-.38,.3);col.objects.link(o)
cd=bpy.data.cameras.new("c");c=bpy.data.objects.new("c",cd);col.objects.link(c);s.camera=c;cd.sensor_fit='VERTICAL';cd.sensor_height=32;cd.lens=P.get("lens",50);z=P.get("cz",3.1);c.location=(0,-P.get("dist",15.5),z);c.rotation_euler=(math.pi/2-.02,0,0)
s.render.resolution_x,s.render.resolution_y=W,H;s.view_settings.view_transform='Standard';s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=92;s.render.fps=30
if mode=="wb":
    s.render.engine='BLENDER_WORKBENCH';h=s.display.shading;h.light='STUDIO';h.color_type='VERTEX';h.show_shadows=True;h.shadow_intensity=.35;h.show_cavity=True;h.cavity_type='SCREEN';h.curvature_ridge_factor=.6;h.curvature_valley_factor=.8;h.studio_light='paint.sl' if False else h.studio_light;s.display.render_aa='8';s.view_settings.exposure=.75;s.display.light_direction=(.35,.55,.76)
else:
    s.render.engine='BLENDER_EEVEE_NEXT';s.eevee.taa_render_samples=int(a[5]) if len(a)>5 else 6;s.eevee.use_shadows=True;s.render.use_motion_blur=True;s.render.motion_blur_shutter=.35;s.render.motion_blur_position='CENTER'
s.frame_start,s.frame_end=1,n
pick=P.get("pick")
if pick:
    for i in pick:s.frame_set(i);s.render.filepath=f"{out}/{i:04d}.jpg";bpy.ops.render.render(write_still=True)
else:s.render.filepath=f"{out}/####.jpg";bpy.ops.render.render(animation=True)
