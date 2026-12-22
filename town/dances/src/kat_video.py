"""Каталог: слева человек, справа наш персонаж, сверху номер, название, просмотры. python3 kat_video.py выход.mp4"""
import sys,json,cv2,numpy as np,subprocess,pyloudnorm as pyln
sys.path.insert(0,"/home/claude/town");sys.path.insert(0,"/home/claude/bisou")
from clips import C
import lib
from PIL import Image,ImageDraw,ImageFont
O="/home/claude/dances/katalog/";I=json.load(open(O+"idx.json"));S=48000;FB="/home/claude/yoshi/demo/RubikBlack.ttf";FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf";out=sys.argv[1];only=sys.argv[2].split(",") if len(sys.argv)>2 else None
f1,f2=ImageFont.truetype(FB,44),ImageFont.truetype(FR,25)
pl=lambda n:"вариант" if n%10==1 and n%100!=11 else "варианта" if n%10 in(2,3,4) and n%100 not in(12,13,14) else "вариантов"
def head(x):
    im=Image.new("RGB",(1080,120),"#121826");d=ImageDraw.Draw(im)
    if x["id"]=="tolpa":a,b,c="Толпа в такт","шесть разных вариантов Toc Toc под одну песню",""
    else:a=f'{x["n"]}. {x["name"]}';b=x["by"]+(f' · {x["variants"]} {pl(x["variants"])}' if x["variants"]>1 else "")+f' · код {x["id"]}';c=f'{x["views"]/1e6:.0f} млн'
    d.text((28,12),a,font=f1,fill="#ffffff");d.text((30,74),b,font=f2,fill="#9fb0c8")
    if c:w=d.textlength(c,font=f1);d.text((1052-w,12),c,font=f1,fill="#ffd447");q="просмотров на канале";d.text((1052-d.textlength(q,font=f2),74),q,font=f2,fill="#9fb0c8")
    return cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2BGR)
def cover(im,W,H):
    h,w=im.shape[:2];k=max(W/w,H/h);im=cv2.resize(im,(int(np.ceil(w*k)),int(np.ceil(h*k))),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);y,x=(im.shape[0]-H)//2,(im.shape[1]-W)//2;return im[y:y+H,x:x+W]
def aud(f,a,n):
    r=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","2","-ar",str(S),"-f","f32le","-"],capture_output=True).stdout;x=np.frombuffer(r,"<f4").reshape(-1,2).astype(float);i=int(round(a*S));x=x[max(0,i):i+n];x=np.vstack([x,np.zeros((n-len(x),2))]);x=x*10**((-16-pyln.Meter(S).integrated_loudness(x))/20);k=int(.012*S);x[:k]*=np.linspace(0,1,k)[:,None];x[-k:]*=np.linspace(1,0,k)[:,None];return x
A=[];enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1080","-r","30","-i","-","-c:v","libx264","-preset","medium","-crf","22","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p",O+"nem.mp4"],stdin=subprocess.PIPE)
K=cv2.VideoCapture(O+"r/katalog.mp4");DOP=cv2.VideoCapture(O+"r/dop.mp4");done=0
for x in I:
    H=head(x);n=x["frames"]
    if x["id"]=="tolpa":
        T=cv2.VideoCapture(O+"r/tolpa.mp4")
        for i in range(n):
            ok,im=T.read();assert ok,("толпа",i);enc.stdin.write(np.vstack([H,im]).tobytes())
        a=x["t0"]
    else:
        c=cv2.VideoCapture(f"/home/claude/bisou/v/b{C[x['clip']][0]:03d}.mp4");t=C[x["clip"]][1]+x["t0"];last=None;pend=None
        def grab(want):
            global last,pend
            while True:
                if pend is None:
                    if not c.grab():return last
                    pend=c.get(cv2.CAP_PROP_POS_MSEC)/1000
                if pend<=want+.017:ok,im=c.retrieve();last=im if ok else last;pend=None
                else:return last if last is not None else c.retrieve()[1]
        for i in range(n):
            ok,im=(DOP if x.get("src")=="dop" else K).read();assert ok,(x["id"],i)
            if only and str(x["n"]) not in only:continue
            enc.stdin.write(np.vstack([H,np.hstack([cover(grab(t+i/30),540,960),cv2.resize(im,(540,960),interpolation=cv2.INTER_CUBIC)])]).tobytes())
        a=x["t0"]
    if only and str(x["n"]) not in only:continue
    s=lib.song(x["id"] if x["id"]!="tolpa" else "toctoc");A.append(aud(s[0],s[1]+a,int(round(n/30*S))));done+=n
enc.stdin.close();assert enc.wait()==0
y=np.vstack(A);subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(S),"-ac","2","-i","-","-i",O+"nem.mp4","-map","1:v","-map","0:a","-c:v","copy","-c:a","aac","-b:a","192k","-aac_pns","0","-movflags","+faststart",out],input=np.clip(y,-1,1).astype("<f4").tobytes(),check=True);print(out,done,"кадров",round(done/30,1),"с")
