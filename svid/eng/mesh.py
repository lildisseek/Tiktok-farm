"""Сетки: плоские грани, цвет на вершину, слой текстуры. Y вверх, персонаж смотрит в +Z."""
import numpy as np
PI=np.pi
def hx(s):
    """'#rrggbb' (sRGB) → линейный цвет"""
    if not isinstance(s,str):return np.asarray(s,float)
    s=s.lstrip("#");c=np.array([int(s[i:i+2],16) for i in (0,2,4)])/255.;return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def one_col(c):return isinstance(c,str) or (len(c)==3 and not isinstance(c[0],str) and np.ndim(c[0])==0)
class M:
    """p,n,c — (N,3); uv — (N,2); m — (N,4): часть, слой, свечение, блеск"""
    __slots__=("p","n","c","uv","m")
    def __init__(s,p=None,n=None,c=None,uv=None,m=None):
        z=np.zeros;s.p=z((0,3)) if p is None else p;k=len(s.p);s.n=z((k,3)) if n is None else n;s.c=np.ones((k,3)) if c is None else c;s.uv=z((k,2)) if uv is None else uv;s.m=np.tile([0.,-1,0,0],(k,1)) if m is None else m
    def copy(s):return M(s.p.copy(),s.n.copy(),s.c.copy(),s.uv.copy(),s.m.copy())
    def __add__(s,o):return join([s,o])
    def tf(s,A):
        r=s.copy();r.p=s.p@A[:3,:3].T+A[:3,3];n=s.n@np.linalg.inv(A[:3,:3]);l=np.linalg.norm(n,axis=1,keepdims=True);r.n=n/np.maximum(l,1e-9)
        if np.linalg.det(A[:3,:3])<0:
            k=np.arange(len(r.p)).reshape(-1,3)[:,::-1].ravel();r.p=r.p[k];r.n=r.n[k];r.c=r.c[k];r.uv=r.uv[k];r.m=r.m[k]
        return r
    def at(s,x=0,y=0,z=0):return s.tf(T(x,y,z))
    def rot(s,x=0,y=0,z=0):return s.tf(R(x,y,z))
    def scl(s,x,y=None,z=None):y=x if y is None else y;z=x if z is None else z;return s.tf(np.diag([x,y,z,1.]))
    def col(s,c):r=s.copy();r.c=np.tile(hx(c),(len(r.p),1));return r
    def part(s,i):r=s.copy();r.m[:,0]=i;return r
    def layer(s,i):r=s.copy();r.m[:,1]=i;return r
    def em(s,e):r=s.copy();r.m[:,2]=e;return r
    def spec(s,e):r=s.copy();r.m[:,3]=e;return r
    def jit(s,a,seed=0):
        """разброс цвета по граням — как у рубленой графики"""
        r=s.copy();g=np.random.RandomState(seed);k=1+a*(g.rand(len(r.p)//3)-.5)*2;r.c=r.c*np.repeat(k,3)[:,None];return r
def join(L):
    L=[x for x in L if x is not None and len(x.p)]
    if not L:return M()
    return M(*[np.concatenate([getattr(x,k) for x in L]) for k in ("p","n","c","uv","m")])
def T(x=0,y=0,z=0):
    if np.ndim(x):x,y,z=x
    A=np.eye(4);A[:3,3]=x,y,z;return A
def Rx(a):a=np.radians(a);c,s=np.cos(a),np.sin(a);A=np.eye(4);A[1,1]=c;A[1,2]=-s;A[2,1]=s;A[2,2]=c;return A
def Ry(a):a=np.radians(a);c,s=np.cos(a),np.sin(a);A=np.eye(4);A[0,0]=c;A[0,2]=s;A[2,0]=-s;A[2,2]=c;return A
def Rz(a):a=np.radians(a);c,s=np.cos(a),np.sin(a);A=np.eye(4);A[0,0]=c;A[0,1]=-s;A[1,0]=s;A[1,1]=c;return A
def R(x=0,y=0,z=0):return Ry(y)@Rx(x)@Rz(z)
def S(x,y=None,z=None):y=x if y is None else y;z=x if z is None else z;return np.diag([x,y,z,1.])
def faces(F,col="#ffffff",uvs=None,**k):
    """F — список выпуклых многоугольников (k,3), обход против часовой снаружи"""
    P=[];N=[];C=[];U=[];one=one_col(col)
    for i,f in enumerate(F):
        f=np.asarray(f,float);n=np.zeros(3);q=np.roll(f,-1,0);n=np.cross(f,q).sum(0);l=np.linalg.norm(n)
        if l<1e-12:continue
        n/=l;c=hx(col if one else col[i]);u=np.zeros((len(f),2)) if uvs is None or uvs[i] is None else np.asarray(uvs[i],float)
        for a in range(1,len(f)-1):
            P+=[f[0],f[a],f[a+1]];N+=[n]*3;C+=[c]*3;U+=[u[0],u[a],u[a+1]]
    if not P:return M()
    m=M(np.array(P),np.array(N),np.array(C),np.array(U));m.m[:,1]=k.get("layer",-1);m.m[:,2]=k.get("em",0);m.m[:,3]=k.get("spec",0);return m
def box(w,h,d,col="#ffffff",cx=0,cy=0,cz=0,tex=None,uvs=1.,**k):
    """коробка; tex — слой текстуры на все грани, uvs — повторов на метр"""
    x,y,z=w/2,h/2,d/2;p=np.array([[-x,-y,z],[x,-y,z],[x,y,z],[-x,y,z],[-x,-y,-z],[x,-y,-z],[x,y,-z],[-x,y,-z]])+[cx,cy,cz]
    I=[(0,1,2,3),(5,4,7,6),(1,5,6,2),(4,0,3,7),(3,2,6,7),(4,5,1,0)];U=None
    if tex is not None:
        S_=[(w,h),(w,h),(d,h),(d,h),(w,d),(w,d)];U=[np.array([[0,0],[a,0],[a,b],[0,b]])*uvs for a,b in S_];k["layer"]=tex
    return faces([p[list(i)] for i in I],col,U,**k)
def ring_rect(w,d,ch,y,cx=0,cz=0):
    """восьмиугольник: прямоугольник со срезанными углами, обход против часовой сверху"""
    x,z=w/2,d/2;ch=min(ch,x*.98,z*.98);q=[(-x+ch,z),(x-ch,z),(x,z-ch),(x,-z+ch),(x-ch,-z),(-x+ch,-z),(-x,-z+ch),(-x,z-ch)];return np.array([[a+cx,y,b+cz] for a,b in q])
def ring_ell(rx,rz,y,n=8,cx=0,cz=0,ph=0):
    a=PI/2-(np.arange(n)+ph)*2*PI/n;a=PI/2+PI/n-(np.arange(n)+ph)*2*PI/n;return np.c_[rx*np.cos(a)+cx,np.full(n,float(y)),rz*np.sin(a)+cz]
def loft(rings,col="#ffffff",cap=(1,1),**k):
    """кольца снизу вверх, у всех одинаковое число точек; col — цвет или список по поясам"""
    F=[];C=[];multi=not one_col(col)
    g=lambda i:col[min(i,len(col)-1)] if multi else col
    for i in range(len(rings)-1):
        a,b=rings[i],rings[i+1];n=len(a)
        for j in range(n):
            e=(j+1)%n;q=[a[j],a[e],b[e],b[j]];q=[v for t,v in enumerate(q) if np.linalg.norm(v-q[t-1])>1e-9]
            if len(q)>2:F.append(q);C.append(g(i))
    if cap[0]:F.append(rings[0][::-1]);C.append(g(0))
    if cap[1]:F.append(rings[-1]);C.append(g(len(rings)-2))
    return faces(F,C,**k)
def cyl(r0,r1,h,n=8,col="#ffffff",cap=(1,1),y0=0,**k):return loft([ring_ell(r0,r0,y0,n),ring_ell(r1,r1,y0+h,n)],col,cap,**k)
def ball(rx,ry=None,rz=None,nu=8,nv=5,col="#ffffff",**k):
    ry=rx if ry is None else ry;rz=rx if rz is None else rz;v=np.linspace(-PI/2,PI/2,nv+1);e=1e-4
    return loft([ring_ell(rx*max(np.cos(a),e),rz*max(np.cos(a),e),ry*np.sin(a),nu) for a in v],col,(0,0),**k)
def tube(pts,r,n=6,col="#ffffff",**k):
    """трубка по точкам"""
    P=np.asarray(pts,float);L=[]
    for a,b in zip(P[:-1],P[1:]):
        d=b-a;l=np.linalg.norm(d)
        if l<1e-6:continue
        L.append(cyl(r,r,l,n,col,**k).tf(frame(a,d/l)))
    return join(L)
def frame(o,y,hint=(0,0,1)):
    """матрица: начало o, ось Y вдоль y, Z ближе к hint"""
    y=np.asarray(y,float);y=y/np.linalg.norm(y);h=np.asarray(hint,float);z=h-y*(h@y)
    if np.linalg.norm(z)<1e-4:h=np.array([1.,0,0]);z=h-y*(h@y)
    z/=np.linalg.norm(z);x=np.cross(y,z);A=np.eye(4);A[:3,0]=x;A[:3,1]=y;A[:3,2]=z;A[:3,3]=o;return A
def quad(p0,p1,p2,p3,col="#ffffff",uv=((0,0),(1,0),(1,1),(0,1)),**k):return faces([[p0,p1,p2,p3]],col,[uv],**k)
def plane(w,h,col="#ffffff",tex=None,uvs=None,**k):
    """вертикальная картинка лицом в +Z, центр в нуле"""
    x,y=w/2,h/2;u=((0,0),(1,0),(1,1),(0,1)) if uvs is None else [(a*w*uvs,b*h*uvs) for a,b in ((0,0),(1,0),(1,1),(0,1))]
    if tex is not None:k["layer"]=tex
    return faces([[(-x,-y,0),(x,-y,0),(x,y,0),(-x,y,0)]],col,[u],**k)

def inner(m,c,amin=.6):
    """убрать большие грани, отвёрнутые от точки c: стены прозрачны снаружи"""
    t=m.p.reshape(-1,3,3);n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);a=np.linalg.norm(n,axis=1)/2;k=(a<amin)|(((np.asarray(c,float)-t.mean(1))*n).sum(1)>0);i=np.repeat(k,3);return M(m.p[i],m.n[i],m.c[i],m.uv[i],m.m[i])
