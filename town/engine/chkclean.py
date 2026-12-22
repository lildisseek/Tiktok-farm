"""chkclean.py финал.mp4 без_титров.mp4 — тот же ролик, только без субтитров? Кадры, длина, картинка, звук."""
import sys,cv2,numpy as np,subprocess,json
a,b=sys.argv[1:3];pr=lambda f:json.loads(subprocess.run(["ffprobe","-v","error","-select_streams","v","-count_packets","-show_entries","stream=nb_read_packets,width,height:format=duration","-of","json",f],capture_output=True,text=True).stdout)
A,B=pr(a),pr(b);n=int(A["streams"][0]["nb_read_packets"]);m=int(B["streams"][0]["nb_read_packets"]);ca,cb=cv2.VideoCapture(a),cv2.VideoCapture(b);want=set(np.linspace(3,min(n,m)-4,24).astype(int).tolist());bad=[];cap=0;M=[]
for i in range(min(n,m)):
    ca.grab();cb.grab()
    if i in want:
        x,y=[cv2.resize(c.retrieve()[1],(270,480),interpolation=cv2.INTER_AREA).astype(np.int16) for c in(ca,cb)];d=np.abs(x-y).mean(2);r=np.sort(d.mean(1));M.append(float(np.median(r)));cap+=r[-20:].mean()>25
        if np.median(r)>12:bad.append(i)
au=lambda f:subprocess.run(["ffmpeg","-v","error","-i",f,"-map","0:a","-f","md5","-"],capture_output=True,text=True).stdout.strip()
print(a.split("/")[-1],"| кадры",n,m,"| длина",A["format"]["duration"],B["format"]["duration"],"| разница картинки: медиана",round(float(np.median(M)),1),"макс",round(max(M),1),"| кадров с титром в финале",int(cap),"из 24 | чужих кадров:",bad,"| звук тот же:",au(a)==au(b),"| ОК" if n==m and not bad and au(a)==au(b) else "| ПРОВЕРИТЬ")
