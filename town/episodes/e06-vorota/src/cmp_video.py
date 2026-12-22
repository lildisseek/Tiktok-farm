"""Сверка танцев по готовому файлу: слева человек, справа наш персонаж. cmp_video.py готовое.mp4 микс.wav выход.mp4"""
import json,sys,subprocess,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
E=json.load(open("ep.json"));FONT="/home/claude/yoshi/demo/RubikBlack.ttf"
SRC=dict(huss=("u_red","u_red","HUSS HUSS HUSS"),jingle=("j_yj1","j_yj1","JINGLE BELL × BRAZIL"),evan=("e_walk","e_walk","EVAN WALK"),dougie=("d_vincent","d_vincent","DOUGIE"),dougie2=("d_v2","d_vincent","DOUGIE, ЧАСТЬ 2"))
W,H,TH=540,960,120
def box(n,ar=W/H):
    z=np.load(f"hum/{n}.npz");K=z["K"][:,:17];w,h=z["wh"];x0,x1=np.percentile(K[...,0],1),np.percentile(K[...,0],99);y0,y1=np.percentile(K[...,1],.5),np.percentile(K[...,1],99.5);cx,cy=(x0+x1)/2,(y0+y1)/2;hh=min(max((y1-y0)*1.22,(x1-x0)*1.2/ar),h,w/ar);ww=hh*ar;xa=min(max(cx-ww/2,0),w-ww);ya=min(max(cy-hh/2,0),h-hh);return int(xa),int(ya),int(xa+ww),int(ya+hh)
def label(a,b):
    im=Image.new("RGB",(W*2,TH),"#16121c");d=ImageDraw.Draw(im);d.text((W,38),a,font=ImageFont.truetype(FONT,44),anchor="mm",fill="#ffd84a");f=ImageFont.truetype(FONT,30);d.text((W//2,90),"ЧЕЛОВЕК",font=f,anchor="mm",fill="#ffffff");d.text((W+W//2,90),b,font=f,anchor="mm",fill="#ffffff");return np.array(im)[:,:,::-1]
out=sys.argv[3];enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pixel_format","bgr24","-s",f"{W*2}x{H+TH}","-r","30","-i","-","-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p","/tmp/cmpv.mp4"],stdin=subprocess.PIPE)
O=cv2.VideoCapture(sys.argv[1]);k=0;segs=[]
for s in E["shots"]:
    if not s["drop"]:continue
    c,t0,_=s["drop"];nz,vid,name=SRC[c];z=np.load(f"hum/{nz}_3d.npz");sp,T0=float(z["speed"]),float(z["T0"]);b=box(nz);A=cv2.VideoCapture(f"hum/{vid}.mp4");last=None;L=label(name,"НАШ ПЕРСОНАЖ");n=s["n"]
    while k<s["f0"]-1:O.grab();k+=1
    for i in range(n):
        want=T0+(t0+i/30)/sp
        while True:
            p=A.get(cv2.CAP_PROP_POS_MSEC)/1000
            if last is not None and p>=want-.012:break
            if not A.grab():break
            last=A.retrieve()[1]
        ok,o=O.read();k+=1;h=cv2.resize(last[b[1]:b[3],b[0]:b[2]],(W,H),interpolation=cv2.INTER_AREA);enc.stdin.write(np.vstack([L,np.hstack([h,cv2.resize(o,(W,H),interpolation=cv2.INTER_AREA)])]).tobytes())
    segs.append((s["t"],s["t"]+s["dur"]))
enc.stdin.close();enc.wait()
f=";".join(f"[1:a]atrim={a:.4f}:{b:.4f},asetpts=PTS-STARTPTS[a{i}]" for i,(a,b) in enumerate(segs))+";"+"".join(f"[a{i}]" for i in range(len(segs)))+f"concat=n={len(segs)}:v=0:a=1[a]"
subprocess.run(["ffmpeg","-v","error","-y","-i","/tmp/cmpv.mp4","-i",sys.argv[2],"-filter_complex",f,"-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-aac_pns","0","-movflags","+faststart",out],check=True);print(out,[round(b-a,2) for a,b in segs])
