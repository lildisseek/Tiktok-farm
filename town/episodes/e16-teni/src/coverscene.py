"""обложка 16: тень с белыми глазами танцует впереди, герой смотрит на неё в ужасе; на башне полдень. bl -b Town-E16.blend -P coverscene.py -- out.png [ширина] [сэмплы]"""
import sys;sys.path.insert(0,"/home/claude/town")
from coverlib import *
T_=float(a[3]) if len(a)>3 else 1.37
S_=grab("s_hero","Танец: двое",T_);H=grab("hero","Он сбился",1.5);s.frame_set(fr("Танец: двое",T_))
for w in("hero","s_hero"):e=bpy.data.objects["Плоскость "+w];e.animation_data_clear();e.location=(0,0,0);e.rotation_euler=(0,0,0);e.scale=(1,1,1)
freeze("hero",H,(-3.5,-11.4,0),14,1.0,blink=0,wide=1.25,up=1.1,o=.9,op=.3,smile=0,squint=0,sad=.3,lookx=.8)
freeze("s_hero",S_,(1.9,-15.2,0),-6,1.18,nod=-.05,blink=0,winkR=0,winkL=0,wide=.3,up=.5,op=.9,smile=1.4,squint=0,sad=0,angry=.25,lookx=0,lookz=0)
for o in bpy.data.objects:
    if o.name.startswith("Тень стоит"):o.hide_render=False
shoot((.2,-35.4,3.4),(.0,-10,3.5),33.5)
