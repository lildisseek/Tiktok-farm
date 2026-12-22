"""обложка 17: бабушка вприсядку перед окошком с тенью чудовища, герой в ужасе. bl -b Town-E17.blend -P coverscene.py -- out.png [ширина] [сэмплы]"""
import sys;sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep17")
from coverlib import *
from world import *
T_=float(a[3]) if len(a)>3 else 1.8
Gp=grab("gran","Танец: бабушка",T_);H=grab("hero","Живая пока",1.5);s.frame_set(fr("Хук",.9))
freeze("gran",Gp,(3.35,-12.6,0),-4,1.14,blink=0,wide=.2,up=.7,op=.9,smile=1.4,squint=0,sad=0)
freeze("hero",H,(-3.95,-10.4,0),22,1.12,blink=0,wide=1.25,up=1.1,o=.9,op=.3,smile=0,squint=0,sad=.4,lookx=.9)
def hide(o):o.animation_data_clear();o.hide_render=True
for w in("mayor","cop","dama"):[hide(o) for o in bpy.data.objects[w+" риг"].children_recursive]
for o in list(bpy.data.objects):
    if o.name.startswith("Табуретка") or (o.type in("FONT","MESH") and abs(o.matrix_world.translation.x-PX_)<.3 and abs(o.matrix_world.translation.z-PZ)<1.3) or o.name.startswith("Объявление"):hide(o)
e=bpy.data.objects["Тень в окошке"];e.animation_data_clear();e.location=(0,FY+.33,WZ0-.2);e.scale=(1.02,1,1.02)
shoot((-.1,-33.5,4.2),(-.1,0,6.1),34)
