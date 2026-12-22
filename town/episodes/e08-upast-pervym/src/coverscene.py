"""обложка 08: гиганты нависли, герой танцует на линии. bl -b Town-E08.blend -P coverscene.py -- out.png [ширина] [сэмплы]"""
import sys;sys.path.insert(0,"/home/claude/town")
from coverlib import *
K=grab("kos","Самые большие",.5);Z=grab("zel","Самые большие",.5);H=grab("hero","Танец: я",2.9);s.frame_set(fr("Между их ног",.5))
freeze("kos",K,(15.5,8,0),-52,9,angry=.7,squint=.1,wide=.4,blink=0);freeze("zel",Z,(-15.5,8,0),52,9,angry=.5,squint=.0,wide=.4,blink=0);freeze("hero",H,(0,-38,0),0,1.15,nod=-.20,blink=0,winkL=0,winkR=0,smile=1.1,op=.75,up=.7,squint=0,sad=0,angry=0)
shoot((-.6,-55.5,2.3),(0,-6,18.5),21)
