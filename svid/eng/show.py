"""Лента серии: реплики → время, планы, лица, камера, титры, рендер."""
import sys,os,json,math,subprocess,time as _time
sys.path.insert(0,"/home/claude/svid/eng");sys.path.insert(0,"/home/claude/svid/txt")
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from gl import *;from chars import *;import rig;from rig import *;import sets as ST;from sets import *;import tex as X;import ui as U2
V="/home/claude/svid/voice/";FT="/home/claude/svid/fonts/";FPS=30
ROLE=dict(M="masha",V="vasya",P="papa",C="cop",D="lida",R="orlova",G="grisha")
SLOT=dict(vasya=0,masha=1,papa=2,cop=3,killer=4,lida=5,orlova=6,grisha=7,lidar=8,masha2=9,papa2=10)
def rdwav(p,sr=48000):return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(sr),"-f","f32le","-"],capture_output=True).stdout,np.float32).copy()
MOOD=dict(fear=dict(lid=1,br=1.,bh=.2,mouth="rest"),panic=dict(lid=1,br=1.1,bh=.9,mouth="o"),think=dict(lid=.85,br=.6,bh=0,mouth="flat"),calm=dict(lid=.92,br=.25,mouth="rest",sweat=False),smile=dict(lid=.70,br=-.15,bh=.1,mouth="smile",sweat=False),cold=dict(lid=.66,br=-.45,bh=-.35,mouth="flat",sweat=False),angry=dict(lid=.75,br=-1.,bh=-.6,mouth="s",sweat=False),
 relief=dict(lid=.9,br=.7,bh=.4,mouth="smile",sweat=False),happy=dict(lid=1,br=.4,bh=.7,mouth="grin",sweat=False),sad=dict(lid=.8,br=1.1,mouth="sad"),weak=dict(lid=.55,br=.9,bh=-.1,mouth="rest",sweat=True),shut=dict(lid=0,br=.6,mouth="flat"),grit=dict(lid=.8,br=-.6,bh=-.1,mouth="s"),sleepy=dict(lid=.42,br=.2,bh=.3,mouth="rest",sweat=False),kind=dict(lid=.86,br=.35,bh=.35,mouth="smile",sweat=False),brave=dict(lid=.9,br=-.4,bh=-.1,mouth="flat",sweat=True))
class Ep:
    def __init__(s,num,title,W=1080,H=1920,ss=4,gaps=None,sgap=None,lead=.15,tail=1.2,only=None):
        import script;s.num,s.title,s.W,s.H=num,title,W,H;s.L=[];g=gaps or {};sg=sgap or {};t=lead;s.pieces=[]
        for i,(r,tag,x) in enumerate(script.E[num][1],1):
            f=f"{V}{num:02d}-{i:02d}"
            if not os.path.exists(f+".mp3"):ws=x.split();du=sum(.10+.062*len(w) for w in ws);k=0;W_=[];
            if os.path.exists(f+".mp3"):
                j=json.load(open(f+".json"));a=rdwav(f+".mp3");W_=[dict(t=w["text"],a=w["startMs"]/1000,b=w["endMs"]/1000) for w in j["words"]];n=len(a)/48000
            else:
                a=np.zeros(1);k=.05
                for w in ws:d=.10+.062*len(w);W_.append(dict(t=w,a=k,b=k+d-.03));k+=d+(.25 if w[-1] in ".!?…" else .0)
                n=k
            t+=g.get(i,.30);L=dict(i=i,role=r,text=x,words=[]);e=np.array([np.abs(a[int(q*480):int(q*480)+960]).max(initial=0) for q in range(max(1,int(n*100)))]) if len(a)>10 else None
            # куски по предложениям: внутри строки можно раздвинуть паузы
            st=[0]+[k+1 for k,w in enumerate(W_[:-1]) if w["t"].rstrip("»")[-1:] in ".!?…"]+[len(W_)];x0=None
            for q,(a0,b0) in enumerate(zip(st[:-1],st[1:])):
                sa=max(0,W_[a0]["a"]-(.06 if q==0 else min(.06,(W_[a0]["a"]-W_[a0-1]["b"])/2)));sb=W_[b0-1]["b"]+(.10 if b0==len(W_) else min(.12,(W_[b0]["a"]-W_[b0-1]["b"])/2));sb=min(sb,n)
                if b0==len(W_) and e is not None:
                    # хвост последнего слова: слышно ли что-то после отметки
                    k=int(sb*100);th=max(.012,.05*float(e.max()))
                    while k<len(e) and e[k]>th and k<int(sb*100)+45:k+=1
                    sb=min(n,k/100+.02)
                if q:t+=max(0.,W_[a0]["a"]-W_[a0-1]["b"]-.18)*0+sg.get((i,q),sg.get(i,.22))
                s.pieces.append((a[int(sa*48000):int(sb*48000)] if len(a)>10 else np.zeros(int((sb-sa)*48000),np.float32),t,r,i))
                for w in W_[a0:b0]:L["words"].append(dict(t=w["t"],a=t+w["a"]-sa,b=t+min(w["b"],sb)-sa))
                if q==0:x0=t
                t+=sb-sa
            L["a"],L["b"]=x0,t;s.L.append(L)
        s.dur=t+tail+g.get("end",0.);s.SH=[];s.fx=[];s.ov=[];s.ss=ss;s.r=None;s.cards=None;s.voice()
    def voice(s):
        n=int(s.dur*48000)+4800;v=np.zeros(n,np.float32);s.stem={}
        for a,t,r,i in s.pieces:
            k=int(t*48000);a=a.copy();m=min(240,len(a)//2)
            if m:a[:m]*=np.linspace(0,1,m);a[-m:]*=np.linspace(1,0,m)
            q=s.stem.setdefault(r,np.zeros(n,np.float32));q[k:k+len(a)]+=a[:max(0,n-k)]
        s.envl={r:np.array([np.sqrt((q[i*480:i*480+1440]**2).mean()) for i in range(n//480-3)]) for r,q in s.stem.items()}
    # --- время
    def T(s,line,word=0,off=0.,end=False):
        """время слова: номер строки (с 1) и номер слова (с 0) или кусок слова"""
        w=s.L[line-1]["words"]
        if isinstance(word,str):
            c=[q["t"].lower().strip("«».,!?…—:") for q in w];x=word.lower();word=c.index(x) if x in c else next(k for k,q in enumerate(c) if x in q)
        return w[word]["b" if end else "a"]+off
    def end(s,line,off=0.):return s.L[line-1]["b"]+off
    def shot(s,t,name=None):
        """@ep.shot(время начала) def f(f,t,u): …"""
        def deco(fn):s.SH.append((float(t),name or fn.__name__,fn));return fn
        return deco
    def sfx(s,t,name,gain=1.,**k):s.fx.append((float(t),name,gain,k))
    # --- рендер
    def init(s):
        if s.r:return
        s.r=R3(s.W,s.H,s.ss);s.tx=Tx(s.r);s.sets={};s.act={};s.SH.sort(key=lambda q:q[0]);s.sp={};s.facekey={}
        s.r.face(4,mask_img());s.r.face(5,mask_img(True))
    def getset(s,name,**k):
        q=name+str(sorted(k.items()))
        if q not in s.sets:d=getattr(ST,name)(s.tx,**k);d["key"]="set:"+q;s.r.mesh(d["key"],d["m"]);s.sets[q]=d
        return s.sets[q]
    def getact(s,kind,**o):
        q=kind+str(sorted(o.items()))
        if q not in s.act:
            sl=SLOT["lidar" if kind=="lida" and (o.get("robe") or o.get("unmask")) else "cop" if kind=="killer" and o.get("unmask") else "masha2" if (o.get("noflower") or o.get("alt")) else kind];m,D=build(kind,sl,**o);s.r.mesh("a:"+q,m);s.act[q]=("a:"+q,D,sl)
        return s.act[q]
    def prop(s,name,mk):
        if "p:"+name not in s.r.va:s.r.mesh("p:"+name,mk())
        return "p:"+name
    def at(s,t):
        k=max(i for i,q in enumerate(s.SH) if q[0]<=t+1e-6) if t>=s.SH[0][0] else 0;t0,n,fn=s.SH[k];t1=s.SH[k+1][0] if k+1<len(s.SH) else s.dur;return k,t0,t1,n,fn
    def frame(s,t,subs=True,post=True):
        s.init();k,t0,t1,n,fn=s.at(t);f=Fr(s,t,t-t0,t1-t0,k);fn(f,t-t0,(t-t0)/max(t1-t0,1e-6));im=f.draw()
        im=np.ascontiguousarray(im).copy()
        if post:
            for q in f.post:q(im)
        if subs:s.overlay(im,t)
        return im
    # --- надписи
    def sprite(s,key,mk):
        if key not in s.sp:
            a=np.asarray(mk().convert("RGBA"));s.sp[key]=(a[...,:3].astype(np.float32)*(a[...,3:]/255.).astype(np.float32),a[...,3:].astype(np.float32)/255.)
        return s.sp[key]
    def blit(s,im,sp,x,y,al=1.):
        c,a=sp;h,w=c.shape[:2];x,y=int(round(x)),int(round(y));X0,Y0=max(0,-x),max(0,-y);X1,Y1=min(w,im.shape[1]-x),min(h,im.shape[0]-y)
        if X1<=X0 or Y1<=Y0 or al<=0:return
        R_=im[y+Y0:y+Y1,x+X0:x+X1];R_[:]=np.clip(R_*(1-a[Y0:Y1,X0:X1]*al)+c[Y0:Y1,X0:X1]*al,0,255).astype(np.uint8)
    def groups(s):
        """субтитры: до трёх слов, новое слово оранжевое; прямая речь в «ёлочках»"""
        if hasattr(s,"_gr"):return s._gr
        G=[]
        for L in s.L:
            q=L["role"] not in "N";W_=[dict(w) for w in L["words"]];W_=[w for w in W_ if w["t"] not in "—-"]
            for w in W_:w["t"]=w["t"].strip("—-") or w["t"]
            if q and W_:W_[0]["t"]="«"+W_[0]["t"];W_[-1]["t"]+="»"
            cur=[]
            for i,w in enumerate(W_):
                if cur and (len(cur)>=3 or sum(len(c["t"])+1 for c in cur)+len(w["t"])>19 or cur[-1]["t"].rstrip("»")[-1] in ".!?…" or (cur[-1]["t"][-1] in ",:" and len(cur)>1)):G.append(cur);cur=[]
                cur.append(w)
            if cur:G.append(cur)
        o=[]
        for i,g in enumerate(G):
            nx=G[i+1][0]["a"] if i+1<len(G) else 1e9
            for k,w in enumerate(g):o.append((w["a"]-.03,(g[k+1]["a"]-.03) if k+1<len(g) else min(nx-.03,g[-1]["b"]+.55),[c["t"] for c in g[:k+1]]))
        s._gr=o;return o
    def subsprite(s,ws,size=70):
        def mk():
            f=ImageFont.truetype(FT+"Inter-900.ttf",size);sp=f.getlength(" ")*.95;L=[f.getlength(w) for w in ws];tw=sum(L)+sp*(len(ws)-1);z=min(1.,960/tw)
            if z<1:f=ImageFont.truetype(FT+"Inter-900.ttf",int(size*z));sp=f.getlength(" ")*.95;L=[f.getlength(w) for w in ws];tw=sum(L)+sp*(len(ws)-1)
            W,H=int(tw)+80,int(size*1.9);a=Image.new("RGBA",(W,H),(0,0,0,0));sh=Image.new("L",(W,H),0);d=ImageDraw.Draw(sh);x=40
            for w,l in zip(ws,L):d.text((x,22),w,font=f,fill=255,stroke_width=5,stroke_fill=255);x+=l+sp
            b=sh.filter(ImageFilter.GaussianBlur(7));al=np.maximum(np.clip(np.asarray(b,float)*1.25,0,255)*.85,np.asarray(sh.filter(ImageFilter.GaussianBlur(1.2)),float)*.55);al=np.maximum(al,np.roll(np.asarray(b,float),6,0)*.8);a.putalpha(Image.fromarray(np.clip(al,0,235).astype(np.uint8)));d=ImageDraw.Draw(a);x=40
            for k,(w,l) in enumerate(zip(ws,L)):d.text((x,22),w,font=f,fill=(255,154,31,255) if k==len(ws)-1 else (243,243,243,255));x+=l+sp
            return a
        return s.sprite(("sub",tuple(ws),size),mk)
    def stamp(s):
        def mk():
            f=ImageFont.truetype(FT+"Inter-900.ttf",112);t="СВИДЕТЕЛЬ";w=int(f.getlength(t));k=.90;a=Image.new("RGBA",(int(w+90),180),(0,0,0,0));d=ImageDraw.Draw(a);d.rounded_rectangle([5,5,w+84,174],16,fill=(12,5,8,225),outline=(255,58,40,255),width=7);d.text((45,22),t,font=f,fill=(255,58,40,255));return a.rotate(3.6,resample=Image.BICUBIC,expand=True)
        return s.sprite("stamp",mk)
    def typed(s,n):
        def mk():
            f=ImageFont.truetype(FT+"FreeMonoBold.ttf",58);t=f"{s.num} СЕРИЯ";w=int(f.getlength(t))+60;a=Image.new("RGBA",(w,110),(0,0,0,0));sh=Image.new("L",a.size,0);ImageDraw.Draw(sh).text((30,20),t[:n],font=f,fill=255,stroke_width=4,stroke_fill=255);a.putalpha(sh.filter(ImageFilter.GaussianBlur(4)));d=ImageDraw.Draw(a);d.text((30,20),t[:n],font=f,fill=(255,246,214,255),stroke_width=1,stroke_fill=(255,246,214,255));return a
        return s.sprite(("typed",n),mk)
    def card(s,let,txt):
        def mk():
            f=ImageFont.truetype(FT+"Inter-900.ttf",92);g=ImageFont.truetype(FT+"Inter-900.ttf",52);t=txt.upper();w=g.getlength(t);z=min(1,680/w);g=ImageFont.truetype(FT+"Inter-900.ttf",int(52*z));a=Image.new("RGBA",(884,176),(0,0,0,0));d=ImageDraw.Draw(a);d.rounded_rectangle([4,4,879,171],26,fill=(8,9,13,236),outline=(255,160,40,255),width=5);b=d.textbbox((0,0),let,font=f);d.text((86-(b[2]+b[0])/2,88-(b[3]+b[1])/2),let,font=f,fill=(255,154,31,255));b=d.textbbox((0,0),t,font=g);d.text((172,88-(b[3]+b[1])/2),t,font=g,fill=(245,245,245,255));return a
        return s.sprite(("card",let,txt),mk)
    def hint(s):
        def mk():
            f=ImageFont.truetype(FT+"Inter-900.ttf",36);t="Пиши А или Б в комментариях";w=int(f.getlength(t));a=Image.new("RGBA",(w+56,72),(0,0,0,0));d=ImageDraw.Draw(a);d.rounded_rectangle([0,0,w+55,71],14,fill=(8,9,13,215));d.text((28,13),t,font=f,fill=(240,240,240,255));return a
        return s.sprite("hint",mk)
    def overlay(s,im,t):
        W,H=s.W,s.H;z=W/1080
        if z!=1:
            big=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_LINEAR);s._ov(big,t);im[:]=cv2.resize(big,(W,H),interpolation=cv2.INTER_AREA)
        else:s._ov(im,t)
    def _ov(s,im,t):
        ce=1e9
        if s.cards:
            tA,tB,a,b=s.cards;y0=996
            for q,(tq,l,x) in enumerate(((tA,"А",a),(tB,"Б",b))):
                p=(t-tq)/.22
                if p>0:p=min(1,p);s.blit(im,s.card(l,x),98,y0+q*202+(1-ease(p))*46,ease(p))
            if t>tB+.35:s.blit(im,s.hint(),(1080-s.hint()[0].shape[1])/2,y0+2*202+20,min(1,(t-tB-.35)/.25))
        for a,b,ws in s.groups():
            if a<=t<b:
                sp=s.subsprite(ws);p=min(1,(t-a)/.07);y=1508 if not(s.cards and t>=s.cards[0]) else 1602;s.blit(im,sp,(1080-sp[0].shape[1])/2,y-22,.35+.65*p);break
        if .25<t<3.5:
            q=ease((t-.25)/.16)*(1-ease((t-3.2)/.3));sp=s.stamp();s.blit(im,sp,(1080-sp[0].shape[1])/2,175,q);n=int((t-.75)/.07)
            if n>0:sp=s.typed(min(n,len(f"{s.num} СЕРИЯ")));s.blit(im,sp,(1080-sp[0].shape[1])/2,398,1-ease((t-3.2)/.3))
    def render(s,out,force=(),crf=19,wav=None,part=None):
        """каждый план — свой отрезок: правка плана перерисовывает только его; force — имена планов, которые нарисовать заново"""
        import inspect,hashlib
        s.init();base=out[:-4]+"_seg";os.makedirs(base,exist_ok=True);n1=int(round(s.dur*FPS));T0=_time.time();L=[];k=[int(round(q[0]*FPS)) for q in s.SH]+[n1];cl=lambda fn:"".join(repr(c.cell_contents) for c in (fn.__closure__ or ()) if isinstance(c.cell_contents,(int,float,str,tuple)))
        own=None
        if part: # часть (i из k): планы раскладываем поровну по кадрам
            q=[0]*part[1];own=set()
            for i in sorted(range(len(s.SH)),key=lambda i:k[i]-k[i+1]):
                j=q.index(min(q));q[j]+=k[i+1]-k[i]
                if j==part[0]:own.add(i)
        for i,(t,n,fn) in enumerate(s.SH):
            a,b=k[i],k[i+1]
            if b<=a or (own is not None and i not in own):continue
            h=hashlib.md5(f"{inspect.getsource(fn)}{cl(fn)}{a}{b}{s.W}{crf}{s.groups() if 0 else ''}".encode()).hexdigest()[:8];p=f"{base}/{i:02d}_{n}_{h}.mp4";L.append(p)
            if os.path.exists(p) and n not in force:continue
            for q in os.listdir(base):
                if q.startswith(f"{i:02d}_") :os.remove(f"{base}/{q}")
            r=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{s.W}x{s.H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","medium","-crf",str(crf),"-maxrate","9M","-bufsize","18M","-tune","animation","-pix_fmt","yuv420p","-video_track_timescale","15360",p[:-4]+".part.mp4"],stdin=subprocess.PIPE)
            for f in range(a,b):r.stdin.write(s.frame(f/FPS).tobytes())
            r.stdin.close();r.wait();os.replace(p[:-4]+".part.mp4",p);print(n,b,n1,round(_time.time()-T0),flush=True)
        if part:return
        open(base+"/list.txt","w").write("".join(f"file '{p}'\n" for p in L));part=out[:-4]+".part.mp4"
        subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",base+"/list.txt"]+(["-i",wav,"-c:a","aac","-b:a","192k","-shortest"] if wav else [])+["-c:v","copy","-movflags","+faststart",part],check=True);os.replace(part,out);print("готово",out,round(_time.time()-T0),"с",flush=True)
    def sheet(s,ts,out,w=300,cols=7):
        s.init();h=w*16//9;R_=(len(ts)+cols-1)//cols;S_=Image.new("RGB",(cols*w,R_*h))
        for k,t in enumerate(ts):im=Image.fromarray(s.frame(t)).resize((w,h),Image.LANCZOS);ImageDraw.Draw(im).text((4,3),f"{t:.1f} {s.at(t)[3]}",fill="#ffee66");S_.paste(im,((k%cols)*w,(k//cols)*h))
        S_.save(out,quality=88);print(S_.size)
    def mids(s,k=1,fr=.5):
        s.SH.sort(key=lambda q:q[0]);o=[]
        for i,q in enumerate(s.SH):
            t1=s.SH[i+1][0] if i+1<len(s.SH) else s.dur;o+=[q[0]+(t1-q[0])*(fr if k==1 else (j+.5)/k) for j in range(k)]
        return o
class Fr:
    """один кадр: набор сеток, лампы, камера"""
    def __init__(f,ep,T_,t,d,k):f.ep,f.T,f.t,f.d,f.k=ep,T_,t,d,k;f.items=[];f.L=[];f.env=dict(ST.NIGHT);f.glow=[];f.cam_=None;f.who={};f.post=[];f.face_={}
    def set(f,name,M=None,**k):
        d=f.ep.getset(name,**k);f.items.append((d["key"],np.eye(4)[None] if M is None else np.asarray(M)[None]))
        if M is None or not f.L:f.env=dict(d["env"])
        return d
    def prop(f,name,mk,M=None,sh=True):f.items.append((f.ep.prop(name,mk),(np.eye(4) if M is None else M)[None],sh))
    def light(f,*a,**k):f.L.append(Light(*a,**k));return f.L[-1]
    def E(f,**k):f.env.update(k)
    def act(f,kind,x=0,y=0,z=0,yaw=0,P=None,mood="fear",face=None,o=None,eyes=None,seed=None,mute=False,hidden=False,**ov):
        """персонаж: P — поза (словарь), ov — правки позы, o — варианты модели"""
        o=o or {};key,D,sl=f.ep.getact(kind,**o);sd=sum(map(ord,kind))%17*.37 if seed is None else seed;p=dict(stand(f.T,seed=sd) if P is None else P);p.update(x=x,y=y,z=z,yaw=yaw);p.update(ov)
        if isinstance(p.get("look"),str):
            q=p["look"]
            if q=="cam":p["look"]=np.asarray(f._eye) if getattr(f,"_eye",None) is not None else None
            else:p["look"]=f.who[q]["face"]
        A,inf=solve(D,p,f.T,sd);f.items.append((key,A));inf.update(D=D,kind=kind,P=p);f.who[kind if not o.get("id") else o["id"]]=inf
        if o.get("black") or (kind in("killer","lida") and not o.get("robe") and not o.get("unmask")):return inf
        if kind=="killer":kind="cop";mute=True
        m=dict(MOOD[mood]);m.update(face or {});bl=(f.T*.31+sd*1.7)%1.;b2=(f.T*.31+sd*1.7+.055)%1.
        if m.get("blink",1) and m.get("lid",1)>.2 and (bl<.030 or (b2<.026 and int(f.T*.31+sd)%3==0)):m["lid"]=0.
        if eyes is not None:m["px"],m["py"]=eyes
        elif p.get("look") is not None:
            h=inf["head"];d=np.asarray(p["look"],float)-inf["face"];d=d/np.linalg.norm(d);l=h[:3,:3].T@d;m["px"]=float(np.clip(l[0]*1.9,-.85,.85));m["py"]=float(np.clip(-l[1]*1.7,-.7,.7))
        else:
            q=int(f.T*.9+sd*3);m["px"]=[0,.35,-.3,.1,-.1][q%5]*.8;m["py"]=[0,.1,0,-.15,.05][q%5]
        if "px" in m:m["px"]+=.05*math.sin(f.T*31+sd) if mood in("panic",) else 0
        rl=next((r for r,k_ in ROLE.items() if k_==kind),None)
        if rl and not mute and rl in f.ep.envl:
            e=f.ep.envl[rl];i=int(f.T*100);v=float(e[i]) if 0<=i<len(e) else 0.;mx=float(np.percentile(e[e>.004],92)) if (e>.004).any() else 1.;v/=max(mx,1e-4)
            if v>.10:m["mouth"]=("s" if v<.28 else ["o","a","rest"][int(f.T*9+sd)%3] if v<.62 else ["a","A","a","o"][int(f.T*8+sd)%4])
        m["sw"]=(f.T*.16+sd)%1.;fk=(round(m.get("lid",1),1),round(m.get("px",0),1),round(m.get("py",0),1),round(m.get("br",0),1),round(m.get("bh",0),1),m.get("mouth"),m.get("sweat"),m.get("tape"),m.get("blush"),round(m["sw"],1))
        f.face_[sl]=(kind,m,fk);return inf
    def cam(f,tgt,az=0,el=4,dist=2.,fov=42,roll=0,push=0.,off=(0,0),hand=1.,orbit=0.,near=.05,rise=0.):
        """tgt — точка или персонаж(и); az — с какой стороны снимаем (0 — спереди, +Z); push — доля наезда за план; off — сдвиг кадра в метрах"""
        if isinstance(tgt,(str,tuple,list)) and (isinstance(tgt,str) or isinstance(tgt[0],str)):
            q=[tgt] if isinstance(tgt,str) else tgt;tgt=np.mean([f.who[n]["hc"] for n in q],0)
        tgt=np.asarray(tgt,float);u=f.t/max(f.d,1e-6);h=hand*.006*dist;T_=f.T;n=lambda a,b:math.sin(T_*a+b)+.5*math.sin(T_*a*2.3+b*1.7);az=np.radians(az+orbit*(u-.5));el=np.radians(el);dist*=1-push*u;d=np.array([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)]);r=np.array([np.cos(az),0,-np.sin(az)]);up=np.array([0,1.,0]);tg=tgt+r*off[0]+up*(off[1]+rise*u);e=tg+d*dist+r*h*n(1.1,1)+up*h*n(1.37,2);f.cam_=dict(eye=e,tgt=tg+r*h*.8*n(.9,4)+up*h*.8*n(1.2,5),fov=fov,roll=roll+hand*.25*n(.8,3),near=near);return f.cam_
    def view(f,eye,tgt,fov=42,roll=0,hand=1.,near=.05):
        e=np.asarray(eye,float);g=np.asarray(tgt,float);h=hand*.006*np.linalg.norm(g-e);n=lambda a,b:math.sin(f.T*a+b)+.5*math.sin(f.T*a*2.3+b*1.7);d=np.array([n(1.1,1),n(1.37,2),n(.9,3)])*h;f.cam_=dict(eye=e+d,tgt=g+d*.4,fov=fov,roll=roll+hand*.25*n(.8,3),near=near);return f.cam_
    def torch(f,pow=9.,cone=24,col="#dcebff",off=(.12,-.12),soft=.55,tgt=None):
        """фонарик от камеры: круг света, как в третьей серии"""
        c=f.cam_;e=np.asarray(c["eye"]);g=np.asarray(c["tgt"] if tgt is None else tgt,float);z=(g-e)/np.linalg.norm(g-e);x=np.cross(z,(0,1.,0));x/=np.linalg.norm(x);y=np.cross(x,z);p=e+x*off[0]+y*off[1];f.L.insert(0,Light(p,col,pow,14,d=(g-p),cone=cone,soft=soft,sh=True,wrap=.05,size=.6))
    def phone(f,inf,side="R",yaw=0,pitch=0,roll=0,layer=None,led=0.,off=(0,-.05,.03),scale=1.):
        """телефон в руке: спинка или экран к −/+Z своей оси"""
        h=inf["hand"+side];w=inf["W"];c=(h@np.array([0,-.075*inf["D"]["sc"],0,1.]))[:3]+w[:3,:3]@np.asarray(off,float);A=np.eye(4);A[:3,:3]=(w[:3,:3]/np.cbrt(np.linalg.det(w[:3,:3])))@R(pitch,yaw,roll)[:3,:3]*scale*inf["D"]["sc"];A[:3,3]=c;f.prop("phone",phone_mesh,A)
        if layer is not None:f.prop(f"scr{layer}",lambda:plane(.098,.206,em=1.25,layer=200+layer),A@T(0,0,.0085),sh=False)
        if led>0:
            q=(A@np.array([-.028,.078,-.012,1.]))[:3];f.glow+=[("spot",q,.34*led,"#dcebff",1.6*led),("spot",q,.085*led,"#ffffff",5.*led)]
        return A
    def mirror(f,z=0.,keep=None,lk=.8,only=()):
        """отразить всё, что уже поставлено, за плоскость z; only — персонажи, которые видны только в зеркале"""
        A=ST.reflect(z);n=len(f.items)
        for it in list(f.items[:n]):f.items.append((it[0],A@np.asarray(it[1]).reshape(-1,4,4),it[2] if len(it)>2 else True))
        f.items=[it for k,it in enumerate(f.items) if not(k<n and any(it[0].startswith("a:"+o) for o in only))]
        for L in list(f.L)[:4]:
            p=L.p.copy();p[2]=2*z-p[2];d=L.d.copy();d[2]=-d[2];f.L.append(Light(p,"#ffffff",1,L.rng,d=d,cone=L.cone,soft=L.soft,sh=False,wrap=L.wrap,size=L.size));f.L[-1].c=L.c*lk
        f.glow+=[(g[0],np.array([g[1][0],g[1][1],2*z-g[1][2]]),*g[2:]) for g in list(f.glow) if g[0]=="spot"]
    def draw(f):
        r=f.ep.r
        for sl,(kind,m,fk) in f.face_.items():
            if f.ep.facekey.get(sl)!=(kind,fk):r.face(sl,face_img(kind,m));f.ep.facekey[sl]=(kind,fk)
        it=[i if len(i)>2 else (*i,True) for i in f.items];return r.frame(it,f.L,f.cam_,f.env,f.glow,f.T)
def phone_mesh():
    P=[loft([ring_rect(.108,.016,.006,-.110),ring_rect(.108,.016,.006,.110)],"#10131b",spec=.3),box(.046,.046,.006,"#aebfda",-.024,.074,-.0095),box(.012,.012,.004,"#0b0d12",-.014,.074,-.0135),box(.012,.012,.004,"#0b0d12",-.034,.074,-.0135),box(.010,.010,.004,"#e8eefc",.008,.074,-.0095)]
    return join(P)
