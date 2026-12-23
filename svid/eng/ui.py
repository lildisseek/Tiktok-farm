"""Экраны телефона (768×1536) и картинки поверх кадра."""
import numpy as np,cv2,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FT="/home/claude/svid/fonts/";REF="/home/claude/svid/ref/"
F9=lambda s:ImageFont.truetype(FT+"Inter-900.ttf",s);F7=lambda s:ImageFont.truetype(FT+"Inter-700.ttf",s)
W,H=768,1536
def ctext(d,x,y,t,f,c,anchor="mm"):d.text((x,y),t,font=f,fill=c,anchor=anchor)
def base(clock="03:15",a=(24,48,92),b=(9,20,42),bar=True):
    y=np.linspace(0,1,H)[:,None,None];A=np.zeros((H,W,3))+np.array(a)*(1-y)+np.array(b)*y;im=Image.fromarray(A.astype(np.uint8));d=ImageDraw.Draw(im)
    if bar:
        ctext(d,120,66,clock,F7(38),(225,235,250));d.rounded_rectangle([274,34,494,94],30,fill=(4,7,14))
        for i in range(4):d.rounded_rectangle([568+i*13,78-8-i*7,577+i*13,78],2,fill=(225,235,250))
        for r in (22,14,6):d.arc([644-r,74-r,644+r,74+r],225,315,fill=(225,235,250),width=5)
        d.rounded_rectangle([676,52,724,78],7,outline=(225,235,250),width=3);d.rounded_rectangle([680,56,712,74],3,fill=(225,235,250));d.rectangle([726,60,729,70],fill=(225,235,250))
    d.rounded_rectangle([264,1500,504,1510],5,fill=(225,235,250));return im,d
def phoneicon(d,x,y,s,c,down=False):
    """трубка"""
    a=135 if down else 0;P=[(-.9,-.55),(-.45,-.95),(-.1,-.45),(-.35,-.18),(.18,.35),(.45,.10),(.95,.45),(.55,.9),(.0,.75),(-.72,.02)];r=np.radians(a);Q=[(x+s*(p*np.cos(r)-q*np.sin(r)),y+s*(p*np.sin(r)+q*np.cos(r))) for p,q in P];d.polygon(Q,fill=c)
def ava(d,x,y,r,t="П"):d.ellipse([x-r,y-r,x+r,y+r],fill=(74,140,214));ctext(d,x,y-r*.02,t,F7(int(r*1.15)),(240,247,255))
def chat(photo,text=("Мы с полицией.","Вы где?"),clock="03:15"):
    im,d=base(clock);d.rectangle([0,112,W,214],fill=(21,42,80));d.line([58,136,36,163,58,190],fill=(120,190,250),width=7,joint="curve");ava(d,124,163,38);ctext(d,182,163,"Папа",F7(46),(236,243,252),"lm");phoneicon(d,612,163,24,(120,190,250));[d.ellipse([692+i*18,158,702+i*18,168],fill=(120,190,250)) for i in range(3)]
    p=photo.convert("RGB");w,h=700,int(700*p.height/p.width);h=min(h,820);p=p.resize((700,int(700*p.height/p.width)),Image.LANCZOS).crop((0,0,700,h));im.paste(p,(34,238));d.rectangle([32,236,736,240+h],outline=(70,120,190),width=4);y=262+h
    if text:
        d.rounded_rectangle([36,y,650,y+70+62*len(text)],34,fill=(42,84,140));[ctext(d,72,y+48+62*i,t,F7(48),(240,246,255),"lm") for i,t in enumerate(text)];ctext(d,612,y+46+62*len(text),clock,F7(28),(160,190,226),"rm")
    d.rounded_rectangle([34,1390,620,1466],38,outline=(60,96,150),width=3);ctext(d,70,1428,"Сообщение",F7(32),(110,144,190),"lm");return np.asarray(im)
def photo2(crop=None):
    """та самая фотография из второй серии"""
    p=Image.open(REF+"g_2_52.5.png").convert("RGB");return p.crop(crop or (60,330,1080,1470))
def incoming(name="Папа",sub="входящий вызов",clock="03:21",t=0.,let="П"):
    im,d=base(clock,(26,56,108),(7,14,30))
    for k in range(3):r=170+((t*70+k*60)%180);d.ellipse([384-r,520-r,384+r,520+r],outline=tuple(int(v*(1-(r-170)/180)+16*((r-170)/180)) for v in (80,150,224)),width=4)
    ava(d,384,520,160,let);ctext(d,384,780,name,F7(110),(243,248,255));ctext(d,384,872,sub,F7(42),(160,192,232))
    for x,c,dn in ((190,(226,58,52),True),(578,(40,196,110),False)):d.ellipse([x-92,1180-92,x+92,1180+92],fill=c);phoneicon(d,x,1180,42,(255,255,255),dn)
    return np.asarray(im)
def dialing(num="112",sub="Экстренная служба",clock="03:21",t=0.,on=False):
    im,d=base(clock,(20,40,78),(6,12,26));ctext(d,384,470,num,F9(230),(255,255,255));ctext(d,384,640,sub,F7(46),(168,196,232));ctext(d,384,724,f"00:{int(t):02d}" if on else "вызов"+"."*(int(t*3)%4),F7(44),(110,230,160) if on else (150,176,212));d.ellipse([292,1088,476,1272],fill=(226,58,52));phoneicon(d,384,1180,42,(255,255,255),True)
    if on:
        for i in range(21):h=16+70*abs(math.sin(t*9+i*1.7)*math.sin(t*4.1+i));d.rounded_rectangle([174+i*20,900-h/2,184+i*20,900+h/2],5,fill=(110,230,160))
    return np.asarray(im)
def recorder(t=0.,dur=3.2,paused=False):
    """диктофон на полу: одна запись по кругу (лежит боком, рисуем вертикально повёрнутым)"""
    w,h=1536,768;im=Image.new("RGB",(w,h),(8,10,16));d=ImageDraw.Draw(im);q=(t%dur)/dur;d.rounded_rectangle([20,20,w-20,h-20],50,outline=(40,48,66),width=6);d.ellipse([110,90,230,210],fill=(232,56,58));[d.rectangle([145+x*32,120,157+x*32,180],fill=(255,255,255)) for x in (0,1)] if not paused else d.polygon([(150,118),(150,182),(204,150)],fill=(255,255,255));ctext(d,w/2,150,f"00:{int(t%dur):02d}",F7(120),(240,244,250));d.arc([1290,100,1400,200],20,320,fill=(110,200,255),width=12);d.polygon([(1385,120),(1425,150),(1370,172)],fill=(110,200,255));r=np.random.RandomState(5);n=84
    for i in range(n):
        x=120+i*(w-240)/n;v=(20+210*abs(math.sin(i*.33)*math.sin(i*.11+1))*r.uniform(.4,1.));d.rounded_rectangle([x,430-v/2,x+8,430+v/2],3,fill=(232,72,72) if i/n<q else (150,160,180))
    d.line([110,650,w-110,650],fill=(60,68,86),width=8);d.line([110,650,110+(w-220)*q,650],fill=(232,72,72),width=8);d.ellipse([110+(w-220)*q-18,632,110+(w-220)*q+18,668],fill=(255,255,255));return np.asarray(im.rotate(90,expand=True))
def video(pic,t=0.,name="КАМЕРА ЛИФТА",stamp="22.12  23:47:"):
    """проигрыватель: pic — кадр (PIL) записи с камеры"""
    im,d=base("03:34",(10,14,22),(4,6,10));p=pic.convert("RGB").resize((768,1024),Image.LANCZOS);im.paste(p,(0,190));d=ImageDraw.Draw(im);d.rectangle([0,1230,W,1500],fill=(8,11,18));q=min(1,t/9.);d.line([60,1300,708,1300],fill=(70,78,96),width=8);d.line([60,1300,60+648*q,1300],fill=(255,70,60),width=8);d.ellipse([60+648*q-16,1284,60+648*q+16,1316],fill=(255,255,255));ctext(d,60,1366,f"0:{int(t):02d}",F7(34),(200,208,222),"lm");[d.rectangle([366+x*26,1344,378+x*26,1392],fill=(255,255,255)) for x in (0,1)];return np.asarray(im)
def cctv(im,t,label="КАМЕРА 1 · ЛИФТ",stamp="22.12.2026  23:47:"):
    """поверх кадра: запись с камеры наблюдения"""
    h,w=im.shape[:2];z=w/1080;g=cv2.cvtColor(im,cv2.COLOR_RGB2GRAY);im[:]=np.clip(g[...,None]*np.array([.80,1.0,.92])*1.12+im*.16,0,255).astype(np.uint8);im[::max(2,int(4*z))]=(im[::max(2,int(4*z))]*.72).astype(np.uint8);n=np.random.RandomState(int(t*30)).randint(-9,10,(h//2,w//2,1));im[:]=np.clip(im.astype(np.int16)+cv2.resize(n.astype(np.int16),(w,h),interpolation=cv2.INTER_NEAREST)[...,None],0,255).astype(np.uint8);y=int((t*.23%1)*h);im[y:y+int(26*z)]=np.clip(im[y:y+int(26*z)].astype(np.int16)+16,0,255).astype(np.uint8)
    P=Image.fromarray(im);d=ImageDraw.Draw(P);f=ImageFont.truetype(FT+"FreeMonoBold.ttf",int(44*z));d.text((60*z,250*z),label,font=f,fill=(225,240,232));d.text((60*z,304*z),stamp+f"{12+int(t):02d}",font=f,fill=(225,240,232))
    if int(t*2)%2==0:d.ellipse([930*z,258*z,962*z,290*z],fill=(255,60,50))
    im[:]=np.asarray(P)
def paste(im,pic,x,y,w,h=None,al=1.,rot=0.,border=0,bc=(255,255,255),shadow=.0):
    """картинка (np RGB) поверх кадра; координаты для 1080×1920"""
    z=im.shape[1]/1080;h=h or w*pic.shape[0]/pic.shape[1];W_,H_=max(2,int(w*z)),max(2,int(h*z));p=cv2.resize(pic,(W_,H_),interpolation=cv2.INTER_AREA if W_<pic.shape[1] else cv2.INTER_LINEAR);b=int(border*z)
    if b:p=cv2.copyMakeBorder(p,b,b,b,b,cv2.BORDER_CONSTANT,value=bc);H_,W_=p.shape[:2]
    c=(x*z,y*z);M=cv2.getRotationMatrix2D((W_/2,H_/2),rot,1.);M[0,2]+=c[0]-W_/2;M[1,2]+=c[1]-H_/2;m=cv2.warpAffine(np.full((H_,W_),255,np.uint8),M,(im.shape[1],im.shape[0]),flags=cv2.INTER_AREA).astype(np.float32)/255*al;q=cv2.warpAffine(p,M,(im.shape[1],im.shape[0]),flags=cv2.INTER_LINEAR)
    if shadow:s=cv2.GaussianBlur(cv2.warpAffine(m,np.float32([[1,0,10*z],[0,1,18*z]]),(m.shape[1],m.shape[0])),(0,0),16*z)*shadow;im[:]=(im*(1-s[...,None])).astype(np.uint8)
    im[:]=(im*(1-m[...,None])+q*m[...,None]).astype(np.uint8)
def label(im,t,x,y,size=56,col=(255,255,255),bg=(8,9,13),al=1.,rot=0.,pad=(26,14),bw=0,bc=(255,58,40)):
    f=F9(size);w=int(f.getlength(t))+pad[0]*2;h=int(size*1.18)+pad[1]*2;a=Image.new("RGB",(w,h),bg);d=ImageDraw.Draw(a);d.text((w/2,h/2),t,font=f,fill=col,anchor="mm")
    if bw:d.rectangle([bw/2,bw/2,w-1-bw/2,h-1-bw/2],outline=bc,width=bw)
    paste(im,np.asarray(a),x,y,w,h,al,rot)
def big(im,t,x,y,size=300,col=(255,154,31),al=1.,sw=14):
    """крупная надпись с тёмной обводкой"""
    z=im.shape[1]/1080;P=Image.fromarray(im);L=Image.new("RGBA",P.size,(0,0,0,0));d=ImageDraw.Draw(L);d.text((x*z,y*z),t,font=F9(int(size*z)),fill=(*col,int(255*al)),anchor="mm",stroke_width=int(sw*z),stroke_fill=(5,6,10,int(230*al)));P.paste(L,(0,0),L);im[:]=np.asarray(P)

def files(sel=0,clock="03:21",t=0.):
    """диктофон: список записей"""
    im,d=base(clock,(16,20,30),(8,10,16));ctext(d,60,190,"Записи",F9(76),(245,247,252),"lm")
    for i,(n,s,c) in enumerate((("папа.m4a","00:03 · по кругу",(232,72,72)),("сирена.m4a","00:41 · по кругу",(90,150,240)))):
        y=330+i*330;on=i<=sel;d.rounded_rectangle([40,y,728,y+280],34,fill=(34,40,56) if on else (20,24,34),outline=c if i==sel else (50,58,78),width=5);d.ellipse([74,y+44,164,y+134],fill=c if on else (60,66,84));d.polygon([(108,y+66),(108,y+112),(146,y+89)],fill=(255,255,255));ctext(d,196,y+70,n,F9(54),(245,247,252) if on else (110,118,140),"lm");ctext(d,196,y+124,s,F7(34),(150,160,184),"lm");r=np.random.RandomState(i+3);q=(t%3.)/3.
        for k in range(46):h=(10+72*abs(math.sin(k*.4+i)*math.sin(k*.13+1))*r.uniform(.4,1)) if i==0 else 20+50*(.5+.5*math.sin(k*.55));d.rounded_rectangle([80+k*13.4,y+206-h/2,87+k*13.4,y+206+h/2],3,fill=c if (on and k/46<q) else (92,100,122))
    return np.asarray(im)
