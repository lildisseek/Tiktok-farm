"""плотный лист кадров черновика: dense.py папка выход c по шаг [столбцов] [ширина]"""
import sys,cv2,numpy as np,os,json
d,out,a,b,st=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]);c=int(sys.argv[6]) if len(sys.argv)>6 else 16;w=int(sys.argv[7]) if len(sys.argv)>7 else 118
S=json.load(open("ep.json"))["shots"];R=[]
for f in range(a,b+1,st):
    p=f"{d}/{f:05d}.jpg"
    if not os.path.exists(p):continue
    im=cv2.imread(p);h=int(im.shape[0]*w/im.shape[1]);im=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA);s=[x for x in S if x["f0"]<=f][-1]
    cv2.putText(im,f"{f}",(2,11),0,.38,(0,0,0),3,16);cv2.putText(im,f"{f}",(2,11),0,.38,(0,255,255) if f-s["f0"]>=st else (80,80,255),1,16);R.append(im)
while len(R)%c:R.append(np.zeros_like(R[0]))
cv2.imwrite(out,np.vstack([np.hstack(R[i:i+c]) for i in range(0,len(R),c)]),[1,86]);print(len(R))
