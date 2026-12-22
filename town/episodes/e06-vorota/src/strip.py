"""лист: человек сверху, наш снизу. strip.py видео 3d.npz папка t0 t1 n выход [crop x0,y0,x1,y1]"""
import sys,cv2,numpy as np
v,npz,fd,t0,t1,n,out=sys.argv[1:8];t0,t1,n=float(t0),float(t1),int(n);z=np.load(npz);sp=float(z["speed"]);T0=float(z["T0"]);c=cv2.VideoCapture(v);W,H=c.get(3),c.get(4)
cr=list(map(int,sys.argv[8].split(","))) if len(sys.argv)>8 else [0,0,int(W),int(H)];N=int(round((t1-t0)*30));ids=np.linspace(0,N-1,n).astype(int);want=[T0+(t0+i/30)/sp for i in ids];A=[];j=0
while j<n and c.grab():
    p=c.get(cv2.CAP_PROP_POS_MSEC)/1000
    while j<n and p>=want[j]-.018:_,im=c.retrieve();A.append(cv2.resize(im[cr[1]:cr[3],cr[0]:cr[2]],(118,210),interpolation=cv2.INTER_AREA));j+=1
B=[cv2.resize(cv2.imread(f"{fd}/{i+1:04d}.jpg"),(118,210),interpolation=cv2.INTER_AREA) for i in ids];R=[]
for q in range(0,n,16):
    a,b=A[q:q+16],B[q:q+16];pad=[np.zeros((210,118,3),np.uint8)]*(16-len(a));R+=[np.hstack(a+pad),np.hstack(b+pad),np.full((6,118*16,3),255,np.uint8)]
cv2.imwrite(out,np.vstack(R),[1,86]);print(np.vstack(R).shape)
