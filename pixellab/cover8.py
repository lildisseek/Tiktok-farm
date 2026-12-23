"""Обложка PIXEL LAB: крупный рисунок сцены без мелких подписей + большой вопрос. python3 cover8.py NN [время] → out/PX-NN-oblozhka.jpg"""
from px8 import *
import px8
T={6:1.2,7:2.4,8:2.5,9:.15,10:.12,11:23.14,12:1.0,13:2.0,14:1.4,15:.9}
def cover(V,t,out):
    f=Film(V);im=f.bg.copy();g=G(im);k=max(j for j in range(4) if t>=CUT[j]-1e-6);lab,txt=G.lab,G.text;G.lab=lambda *a,**q:None;G.text=lambda s,x,y,tt,c=WHITE,z=10,a="mm":txt(s,x,y,tt,c,z,a) if z>=12 or tt in("ТЫ ЗДЕСЬ","СТОП","ОПОРЫ НЕТ") else None
    q=random.Random(V["num"]*3)
    for _ in range(26):x,y=q.uniform(12,258),q.uniform(50,470);g.rect(x,y,x+1,y+1,(30,52,62))
    V["scene"](g,t,k,t-CUT[k]);im=g.im;G.lab,G.text=lab,txt
    o=backdrop(0);top=62;o.paste(im.crop((12,97,259,374)),(12,top));g=G(o);[g.rect(x,y,x+1,y+1,(30,52,62)) for x,y in((q.uniform(12,258),q.uniform(348,470)) for _ in range(16))]
    acc=V["acc"]
    for x,sx in((10,1),(261,-1)):
        for y,sy in((top-2,1),(top+278,-1)):g.rect(x,y,x+13*sx,y+sy,acc);g.rect(x,y,x+sx,y+13*sy,acc)
    g.rect(13,22,257,42,(23,40,55),(80,103,119));g.rect(16,25,22,39,acc);g.text(28,32,"PIXEL LAB // %02d"%V["num"],WHITE,10,"lm");g.text(248,32,"REC",RED,10,"rm")
    L=V["title"];z=min(30,*[int(248/(len(l)*.602)) for l in L]);y=372 if z>22 else 374
    for i,l in enumerate(L):
        yy=y+i*(z+7);c=WHITE if i==0 else YEL
        for dx,dy in((-2,0),(2,0),(0,-2),(0,2),(-1,-1),(1,1),(-1,1),(1,-1),(0,3),(1,3),(-1,3)):g.text(135+dx,yy+dy,l,(4,11,19),z)
        g.text(135,yy,l,c,z)
    o.resize((1080,1920),Image.NEAREST).save(out,quality=94,subsampling=0)
if __name__=="__main__":
    L=[]
    for a in sys.argv[1:] or range(6,16):n=int(a);V=load(n);p=f"{HERE}/out/PX-{n:02d}-oblozhka.jpg";cover(V,T[n],p);L.append(p)
    o=Image.new("RGB",(360*5,640*-(-len(L)//5)))
    for i,p in enumerate(L):o.paste(Image.open(p).resize((360,640),Image.BOX),(i%5*360,i//5*640))
    o.save("/tmp/cov8.jpg",quality=90)
