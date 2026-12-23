"""Обложки «Свидетеля»: ключевой кадр без субтитров, штамп, номер серии, короткая фраза-крючок."""
import sys;sys.path.insert(0,"/home/claude/svid")
N={4:("А ПАРОЛЬ?",24.6),5:("МАСОК ДВЕ",0),6:("ПОЧЕМУ ОН|В ТАПОЧКАХ?",0),7:("НАЙДИ|ОТЛИЧИЕ",0),8:("ВЫ ЗДЕСЬ|НЕ ОДНИ",2.6),9:("ОТКУДА|ОН ЗНАЕТ?",37.2),10:("КРАСНЫЙ|ЗОНТ",11.6),11:("ТЕНЕЙ|ПЯТЬ",44.75),12:("ЛОВИТЕ!",26.75),13:("ОН ЖЕ|СПАЛ",62.35)}
DY={7:80,9:250,11:185,12:70,13:20,5:60}
if __name__=="__main__":
    import importlib
    nums=[int(x.split(":")[0]) for x in sys.argv[1:]];tm={int(x.split(":")[0]):float(x.split(":")[1]) for x in sys.argv[1:] if ":" in x}
    sys.argv=["x","none"]
    from common import *
    F9=lambda s:ImageFont.truetype(FT+"Inter-900.ttf",s)
    for n in nums:
        m=importlib.import_module(f"ep{n:02d}");ep=m.ep;ep.init();hook,t=N[n];t=tm.get(n,t);im=ep.frame(t,subs=False,post=n!=9);q=DY.get(n,0);im=(np.vstack([np.repeat(im[:1],q,0),im[:-q]]) if q else im).astype(np.float32);y=np.linspace(0,1,1920)[:,None,None];k=1-.62*np.clip((y-.60)/.25,0,1)-.35*np.clip((.26-y)/.26,0,1);im=np.clip(im*1.10*k,0,255).astype(np.uint8);im=np.ascontiguousarray(im)
        sp=ep.stamp();ep.blit(im,sp,(1080-sp[0].shape[1])/2,262);P=Image.fromarray(im);d=ImageDraw.Draw(P);f=F9(74);t_=f"СЕРИЯ {n}";d.text((540,505),t_,font=f,fill=(255,246,214),anchor="mm",stroke_width=9,stroke_fill=(6,6,10))
        L=hook.split("|");s=min([200]+[int(200*940/F9(200).getlength(l)) for l in L]);g=int(s*1.06);y0=1500-(len(L)-1)*g/2
        sh=Image.new("L",P.size,0);ds=ImageDraw.Draw(sh)
        for i,l in enumerate(L):ds.text((540,y0+i*g+10),l,font=F9(s),fill=255,anchor="mm",stroke_width=20,stroke_fill=255)
        P.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.82)));d=ImageDraw.Draw(P)
        for i,l in enumerate(L):d.text((540,y0+i*g),l,font=F9(s),fill=(255,154,31) if i==len(L)-1 else (255,255,255),anchor="mm",stroke_width=8,stroke_fill=(8,8,12))
        P.save(f"/home/claude/svid/out/SVID-{n:02d}-oblozhka.jpg",quality=93);print(n,t)
