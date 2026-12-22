"""Несколько персонажей на площадке, черновой рендер: bl -b --factory-startup -P catclip.py -- pkl ширина высота папка"""
import bpy,sys,pickle,os,math
sys.path.insert(0,"/home/claude/town")
import models as M,anim_io as A
a=sys.argv[sys.argv.index("--")+1:];P=pickle.load(open(a[0],"rb"));W,H,out=int(a[1]),int(a[2]),a[3];os.makedirs(out,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;col=s.collection;n=P["n"];fr=list(range(1,n+1))
for i,q in enumerate(P["actors"]):
    arm,obs=M.human(f"{q['who']}{i}",col,q["D"],M.SPEC[q["who"]]);A.bake(arm,fr,q["poses"],jaw=q.get("jaw",[.25]*n));arm.location=q.get("loc",(0,0,0));arm.rotation_euler=(0,0,math.radians(q.get("rz",0)));arm.scale=(q.get("sc",1),)*3
    if q.get("face"):
        kb=obs[1].data.shape_keys;kb.animation_data_create();act=bpy.data.actions.new(f"лицо{i}");kb.animation_data.action=act
        for k,v in q["face"].items():
            if k in kb.key_blocks:A.addkeys(act,f'key_blocks["{k}"].value',0,fr,v)
        A.slot(kb)
B=M.MB();B.box((0,0,-.05),(90,90,.1),P.get("floor",'f0c060'));B.box((0,18,6),(90,.5,16),P.get("back",'7fc4ff'));B.obj("g",col)
w=bpy.data.worlds.new("w");s.world=w;cd=bpy.data.cameras.new("c");c=bpy.data.objects.new("c",cd);col.objects.link(c);s.camera=c;cd.sensor_fit='VERTICAL';cd.sensor_height=32;cd.lens=P.get("lens",50);c.location=(0,-P["dist"],P["cz"]);c.rotation_euler=(math.pi/2-P.get("tilt",.02),0,0)
s.render.resolution_x,s.render.resolution_y=W,H;s.view_settings.view_transform='Standard';s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=90;s.render.fps=30
MODE=a[4] if len(a)>4 else "wb"
if MODE=="ee":
    w.use_nodes=True;b=w.node_tree.nodes["Background"];b.inputs[0].default_value=(.45,.68,1,1);b.inputs[1].default_value=.85;l=bpy.data.lights.new("s","SUN");l.energy=3.3;l.angle=.08;o=bpy.data.objects.new("s",l);o.rotation_euler=(.75,-.38,.3);col.objects.link(o)
    s.render.engine='BLENDER_EEVEE_NEXT';s.eevee.taa_render_samples=6;s.eevee.use_shadows=True;s.render.use_motion_blur=True;s.render.motion_blur_shutter=.35;s.render.motion_blur_position='CENTER'
else:s.render.engine='BLENDER_WORKBENCH';h=s.display.shading;h.light='STUDIO';h.color_type='VERTEX';h.show_shadows=True;h.shadow_intensity=.35;h.show_cavity=True;h.cavity_type='SCREEN';h.curvature_ridge_factor=.6;h.curvature_valley_factor=.8;s.display.render_aa='8';s.view_settings.exposure=.75;s.display.light_direction=(.35,.55,.76)
s.frame_start,s.frame_end=1,n
if out.endswith(".blend"):os.rmdir(out);s.render.filepath="//f_####";bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(out),compress=True);sys.exit()
if P.get("pick"):
    for i in P["pick"]:s.frame_set(i);s.render.filepath=f"{out}/{i:04d}.jpg";bpy.ops.render.render(write_still=True)
else:s.render.filepath=f"{out}/####.jpg";bpy.ops.render.render(animation=True)
