"""обложка 15: разрез — город подпрыгнул от удара, снизу сосед-великан бьёт шваброй в потолок. bl -b Town-E15.blend -P coverscene.py -- out.png [ширина] [сэмплы]"""
import sys;sys.path.insert(0,"/home/claude/town")
from coverlib import *
W=["hero","gran","mayor","cop"]
P={w:grab(w,"Снизу постучат",.40) for w in W if any(k in w for k in("hero","gran","mayor"))}
F_=float(a[3]) if len(a)>3 else .72
s.frame_set(fr("Хук",.98))
KP=grab("krot","Шваброй",F_);s.frame_set(fr("Хук",.98))
for w,x,y,z,r in(("gran",-15.4,-27,1.5,8),("hero",-5.4,-29,3.0,0),("mayor",4.4,-27,1.3,-8)):
    freeze(w,P[w],(x,y,z),r,1.5,wide=1.2,up=1.1,o=.9,op=.3,smile=0,squint=0)
freeze("krot",KP,(-6,-12,-63),0,6.2,squint=.25,angry=.5,o=.7,op=.9)
for w in("mama","timka","sister","cop","gena","dog"):
    if w+" риг" in bpy.data.objects:
        for c in bpy.data.objects[w+" риг"].children_recursive:c.animation_data_clear();c.hide_render=True
for o in bpy.data.objects:
    if o.name.lower().startswith(("швабра","mop")):print(o.name,o.location[:],o.hide_render)
def burst(x,y,z,R,col,n=11,k=.52,e=2.2):
    v=[(x,y,z)]+[(x+math.sin(math.pi*i/n)*(R if i%2==0 else R*k)*(1+.18*math.sin(i*2.7)),y,z+math.cos(math.pi*i/n)*(R if i%2==0 else R*k)*.8*(1+.18*math.sin(i*2.7))) for i in range(2*n)]
    m=bpy.data.meshes.new("удар");m.from_pydata(v,[],[(0,i+1,(i+1)%(2*n)+1) for i in range(2*n)]);o=bpy.data.objects.new("удар",m);s.collection.objects.link(o)
    t=bpy.data.materials.new("удар");t.use_nodes=True;nt=t.node_tree;nt.nodes.clear();em=nt.nodes.new("ShaderNodeEmission");em.inputs[0].default_value=(*col,1);em.inputs[1].default_value=e;ou=nt.nodes.new("ShaderNodeOutputMaterial");nt.links.new(em.outputs[0],ou.inputs[0]);m.materials.append(t)
burst(-14.2,-30.0,-9.2,6.4,(1.,.62,.05),e=1.3);burst(-14.2,-30.1,-9.2,4.4,(1.,.93,.55),e=1.5)
shoot((-6,-104,-17),(-6,0,-19.5),36)
