"""лист кадров роликов: look.py выход видео… (по 16 кадров на ролик)"""
import sys,cv2,numpy as np
R=[]
for v in sys.argv[2:]:
    a,b=None,None
    if "@" in v:v,q=v.split("@");a,b=map(float,q.split("-"))
    c=cv2.VideoCapture(v);d=c.get(7)/max(1,c.get(5));a=a or 0;b=b or d;want=np.linspace(a,b,17)[:16]+(b-a)/40;F=[];j=0
    while j<16 and c.grab():
        t=c.get(0)/1000
        if t>=want[j]-.02:im=c.retrieve()[1];h=210;w=int(im.shape[1]*h/im.shape[0]);im=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA);w0=118;im=im[:,max(0,(w-w0)//2):][:,:w0] if w>w0 else cv2.copyMakeBorder(im,0,0,0,w0-w,0);cv2.putText(im,f"{t:.1f}",(3,12),0,.38,(0,255,255),1);F.append(im);j+=1
    while len(F)<16:F.append(np.zeros((210,118,3),np.uint8))
    r=np.hstack(F);cv2.putText(r,v.split("/")[-1],(3,204),0,.5,(80,255,80),1);R.append(r)
cv2.imwrite(sys.argv[1],np.vstack(R),[1,84]);print(np.vstack(R).shape)
