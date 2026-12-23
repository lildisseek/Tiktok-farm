"""картинка удостоверения: снимок — пиксельное лицо Орловой"""
import sys;sys.path.insert(0,"/home/claude/svid/eng")
from chars import face_img
from PIL import Image,ImageDraw,ImageFont
import numpy as np
F=lambda n,s:ImageFont.truetype("/home/claude/svid/fonts/"+n,s)
def badge_img():
    im=Image.new("RGB",(1024,680),"#efe6d2");d=ImageDraw.Draw(im);d.line([512,0,512,680],fill="#b9ad92",width=6)
    fc=Image.fromarray(face_img("orlova",dict(lid=.9,px=0,py=0,br=-.1,bh=0,mouth="flat",sweat=False))[...,:3]).resize((210,210),Image.NEAREST);d.rectangle([90,60,422,480],fill="#8fa9c4",outline="#5a6b80",width=5);d.rectangle([130,110,382,420],fill="#33241f");im.paste(fc,(151,160));d.rectangle([110,404,402,476],fill="#26324e");d.rectangle([216,370,296,410],fill="#e5bfa6");d.polygon([(216,404),(256,452),(296,404)],fill="#e8edf5")
    c=(256,570);P=[(c[0]+(52 if k%2==0 else 24)*np.sin(k*np.pi/5),c[1]-(52 if k%2==0 else 24)*np.cos(k*np.pi/5)) for k in range(10)];d.polygon(P,fill="#c9a24a",outline="#7a5a1c")
    t=lambda y,s,z,f="Inter-900.ttf",co="#1b2338":d.text((768,y),s,font=F(f,z),fill=co,anchor="mm")
    t(92,"ПОЛИЦИЯ",82,co="#7c1a22");d.line([570,150,966,150],fill="#7c1a22",width=5);t(238,"КАПИТАН",66);t(342,"ОРЛОВА",92);t(428,"АННА",60);d.line([570,500,966,500],fill="#b9ad92",width=4);t(566,"№ 0714",58,co="#5a5146");return im
if __name__=="__main__":badge_img().save("/tmp/badge.png")
def tex512():return np.asarray(badge_img().resize((512,512),Image.LANCZOS))
