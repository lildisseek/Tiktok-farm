import bpy,sys,pickle,math
sys.path.insert(0,"/home/claude/ep03")
import models as M,anim_io as A
P=pickle.load(open("/tmp/lineup.pkl","rb"))
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
for n,(D,pose,x,y,sc,rz,face) in P.items():
    c=bpy.data.collections.new(n);s.collection.children.link(c)
    arm,obs=M.dog(n,c,D) if n=="dog" else M.monster(n,c,D) if n=="monster" else M.human(n,c,D,M.SPEC[n])
    A.bake(arm,[1,2],[pose,pose],jaw=[.3,.3]);arm.location=(x,y,0);arm.scale=(sc,)*3;arm.rotation_euler.z=rz
    if len(obs)>1:
        for k,v in face.items():obs[1].data.shape_keys.key_blocks[k].value=v
B=M.MB();B.box((0,0,-.5),(200,200,1),'ffcf6a');B.obj("Пол",s.collection)
w=bpy.data.worlds.new("w");s.world=w;w.use_nodes=True;b=w.node_tree.nodes["Background"];b.inputs[0].default_value=(.35,.66,1,1);b.inputs[1].default_value=.95
l=bpy.data.lights.new("s","SUN");l.energy=3.2;l.color=(1,.93,.8);l.angle=.06;o=bpy.data.objects.new("s",l);o.rotation_euler=(.78,-.42,.25);s.collection.objects.link(o)
cd=bpy.data.cameras.new("c");c=bpy.data.objects.new("c",cd);s.collection.objects.link(c);s.camera=c;cd.lens=44;c.location=(0,-47,8.5);c.rotation_euler=(math.radians(88.3),0,0)
s.render.engine='BLENDER_EEVEE_NEXT';e=s.eevee;e.taa_render_samples=24;e.use_fast_gi=True;e.fast_gi_method='AMBIENT_OCCLUSION_ONLY';s.view_settings.view_transform='Standard'
s.render.resolution_x,s.render.resolution_y=1920,1080;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=92;s.render.filepath="/home/claude/ep03/Modeli-seriya-05.jpg"
bpy.ops.wm.save_as_mainfile(filepath="/home/claude/ep03/Modeli-seriya-05.blend",compress=True);bpy.ops.render.render(write_still=True)
