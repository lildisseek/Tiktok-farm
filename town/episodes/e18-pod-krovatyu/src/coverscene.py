"""обложка 18: я и мой монстр с тапком под кроватью, сверху прогнулся матрас. bl -b Town-E18.blend -P coverscene.py -- out.png [ширина] [сэмплы]"""
import sys;sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/ep18")
from coverlib import *
from world import *
Tp=grab("tap","Как меч",.80);H=grab("hero","Должен быть я",1.75);s.frame_set(fr("Скрипнула пружина",1.0))
freeze("tap",Tp,(UB+4.35,2.2,0),-10,.82,blink=0,wide=1.0,up=1.0,angry=.2,squint=0,sad=.4,lookz=.5,lookx=-.2)
freeze("hero",H,(UB+.35,2.0,0),8,1.02,blink=0,wide=1.3,up=1.2,o=1.,op=.3,smile=0,squint=0,sad=.5,lookz=.9,lookx=.3)
for g in("Бирка tap","Тапок"):
    for o in bpy.data.objects:
        if o.name.startswith(g):o.animation_data_clear();o.hide_render=False
for o in bpy.data.objects["tap риг"].children:
    if o.type=='FONT':o.animation_data_clear();o.hide_render=False
e=bpy.data.objects["Глаза под кроватью"] if "Глаза под кроватью" in bpy.data.objects else None
for o in bpy.data.objects:
    if o.name.startswith("Глаза под кроватью"):
        o.animation_data_clear();o.hide_render=False
        if o.type=='EMPTY':o.location=(UB+1.83,7.9,3.78);o.scale=(.66,.66,.66)
for n,k in(("Мягко внутри",3.6),("Отсвет пола",3.2),("Лунный свет снаружи",1.5)):
    for o in bpy.data.objects:
        if o.name.startswith(n):l=o.data;v=l.energy;l.animation_data_clear();l.energy=v*k
shoot((UB+2.4,-11.2,2.5),(UB+2.4,4,2.05),27)
