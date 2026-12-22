"""Снятие 2D+глубина с видео: RTMW3D-x (Apache-2.0), 133 точки. python3 pose2d.py видео t0 t1 выход.npz [x0,y0,x1,y1] [--flip]"""
import os,sys,cv2,numpy as np,onnxruntime as ort,time
IW,IH=288,384;ZR=2.1744869;MEAN=np.array([123.675,116.28,103.53],np.float32);STD=np.array([58.395,57.12,57.375],np.float32)
so=ort.SessionOptions();so.intra_op_num_threads=int(os.environ.get("POSE_THREADS","2"));S=ort.InferenceSession(os.environ.get("POSE_MODEL","/home/claude/mocap/rtmw3d.onnx"),so,providers=["CPUExecutionProvider"]);INN=S.get_inputs()[0].name
# зеркальные пары COCO-WholeBody
FL=np.arange(133)
for a,b in((1,2),(3,4),(5,6),(7,8),(9,10),(11,12),(13,14),(15,16),(17,20),(18,21),(19,22)):FL[a],FL[b]=b,a
for i in range(17):FL[23+i]=23+16-i
for a,b in zip(range(40,45),range(49,44,-1)):FL[a],FL[b]=b,a
for a,b in((59,68),(60,67),(61,66),(62,65),(63,70),(64,69),(54,58),(55,57),(71,77),(72,76),(73,75),(78,82),(79,81),(83,87),(84,86),(88,90)):FL[a],FL[b]=b,a
for i in range(21):FL[91+i],FL[112+i]=112+i,91+i
def peak(h):
    i=h.argmax(-1);n=h.shape[-1];j=np.clip(i,2,n-3);ix=np.arange(len(j));y0,y1,y2=h[ix,j-1],h[ix,j],h[ix,j+1];d=y0-2*y1+y2
    return j+np.where(np.abs(d)>1e-6,np.clip(.5*(y0-y2)/np.where(np.abs(d)>1e-6,d,1),-1,1),0),h.max(-1)
def infer(im,box,flip=False):
    x0,y0,x1,y1=box;cx,cy=(x0+x1)/2,(y0+y1)/2;w,h=(x1-x0)*1.18,(y1-y0)*1.12
    if w/h>IW/IH:h=w*IH/IW
    else:w=h*IW/IH
    M=np.array([[IW/w,0,IW/2-cx*IW/w],[0,IH/h,IH/2-cy*IH/h]],np.float32)
    c=cv2.warpAffine(im,M,(IW,IH),flags=cv2.INTER_AREA if w>IW else cv2.INTER_LINEAR,borderValue=(114,114,114))
    def run(c):
        x=((c[:,:,::-1].astype(np.float32)-MEAN)/STD).transpose(2,0,1)[None];return [q[0] for q in S.run(None,{INN:x})]
    hx,hy,hz=run(c)
    if flip:
        a,b,z=run(c[:,::-1]);hx=(hx+np.roll(a[FL][:,::-1],0,1))/2;hy=(hy+b[FL])/2;hz=(hz+z[FL])/2
    px,s1=peak(hx);py,s2=peak(hy);pz,_=peak(hz);s=np.minimum(s1,s2)
    X=(px/2-M[0,2])/M[0,0];Y=(py/2-M[1,2])/M[1,1];Z=(pz/2/(IH/2)-1)*ZR
    return np.stack([X,Y,Z,s],1)
def main():
    a=[q for q in sys.argv[1:] if not q.startswith("--")];f,t0,t1,out=a[0],float(a[1]),float(a[2]),a[3];c=cv2.VideoCapture(f);W,H=c.get(3),c.get(4)
    box=list(map(float,a[4].split(","))) if len(a)>4 else [W*.05,H*.05,W*.95,H*.97];K=[];T=[];tt=time.time();flip="--flip" in sys.argv;first=True;fr=None
    while c.grab():
        t=c.get(cv2.CAP_PROP_POS_MSEC)/1000
        if t<t0-1e-3:continue
        if t>t1:break
        _,im=c.retrieve()
        for _ in range(3 if first else 1):
            k=infer(im,box,flip);g=k[:23][k[:23,3]>.25]
            if len(g)>8:
                n=[g[:,0].min(),g[:,1].min(),g[:,0].max(),g[:,1].max()];h=n[3]-n[1];n=[n[0]-.06*h,n[1]-.10*h,n[2]+.06*h,n[3]+.04*h];box=n if first else [.6*q+.4*r for q,r in zip(box,n)]
        first=False;K.append(k);T.append(t)
        if fr is None:fr=im
    K=np.array(K);np.savez_compressed(out,K=K,T=np.array(T),wh=(W,H));print(out,K.shape,"уверенность тела",round(float(K[:,5:17,3].mean()),2),"с:",round(time.time()-tt),"| мин.",round(float(K[:,5:17,3].min()),2))
if __name__=="__main__":main()
