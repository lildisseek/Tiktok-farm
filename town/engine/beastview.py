"""лист существ: bl -b -P beastview.py -- выход.png имя:функция …"""
import bpy,sys,math
sys.path.insert(0,"/home/claude/town")
import pickle,models as M,beasts as X,anim_io as A
PO=pickle.load(open('/tmp/preposes.pkl','rb'))
from mathutils import Vector
a=sys.argv[sys.argv.index("--")+1:];bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;col=s.collection;x=0
import numpy as np
for q in a[1:]:
    nm=q
    if nm=="moon":arm,obs=X.ball_man(nm,col,X.D_MOON,2.35,1.95+1.65,X.MOON);D=X.D_MOON;w=6.5
    elif hasattr(X,nm.upper()):D=getattr(X,"D_"+(getattr(X,nm.upper()).get("D") or (nm if hasattr(X,"D_"+nm.upper()) else nm[:4])).upper());arm,obs=X.beast(nm,col,D,getattr(X,nm.upper()));w=5.2
    po=[v for k,v in PO.items() if getattr(X,k) is D][0];A.bake(arm,[1,2,3,4,5,6],po,jaw=[.35]*6)
    kb=obs[1].data.shape_keys.key_blocks
    if "smile" in kb and nm in("moon","nov"):kb["smile"].value=1;kb["op"].value=.5
    arm.location=(x,0,0);x+=w
B=M.MB();B.box((x/2,0,-.05),(80,80,.1),'e8c98a');B.obj("g",col);wd=bpy.data.worlds.new("w");s.world=wd;wd.use_nodes=True;b=wd.node_tree.nodes["Background"];b.inputs[0].default_value=(.45,.68,1,1);b.inputs[1].default_value=.8
l=bpy.data.lights.new("s","SUN");l.energy=3.3;l.angle=.06;o=bpy.data.objects.new("s",l);o.rotation_euler=(.78,-.42,.25);col.objects.link(o)
cd=bpy.data.cameras.new("c");c=bpy.data.objects.new("c",cd);col.objects.link(c);s.camera=c;W=x;cd.lens=50;cx=(x-w)/2;c.location=(cx+1.5,-max(18,W*1.75),5.2);c.rotation_euler=(Vector((cx,0,4.1))-c.location).to_track_quat('-Z','Y').to_euler();s.frame_set(4)
s.render.engine='BLENDER_EEVEE_NEXT';s.eevee.taa_render_samples=8;s.eevee.use_fast_gi=True;s.render.resolution_x,s.render.resolution_y=int(max(700,W*105)),900;s.view_settings.view_transform='Standard';s.render.filepath=a[0];s.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)
