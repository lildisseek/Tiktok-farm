"""Великаны и городки на них (серии 11, 13): домик mh, городок на диске minitown, трёхъярусный город townhill, моряк с городом на голове ex_mor."""
import random,math,models as M
cos,sin,pi=math.cos,math.sin,math.pi
WALL=['e98a63','f2c46b','8fb8c9','d9736a','b8cf8a','f0a58a','f6e2b8'];ROOF=['8a4238','b3553c','2f7f9a','6a4a8a']
def mh(B,x,y,z,a,w,d,h,wl,rf,W=None,lit=True):
    c,s=cos(a),sin(a);T=lambda p:(x+p[0]*c-p[1]*s,y+p[0]*s+p[1]*c,z+p[2]);B.box((x,y,z+h/2),(w,d,h),wl,W,(0,0,a));e=.07*w
    v=[(-w/2-e,-d/2-e,h),(w/2+e,-d/2-e,h),(w/2+e,d/2+e,h),(-w/2-e,d/2+e,h),(0,-d/2-e,h+.64*w),(0,d/2+e,h+.64*w)];B.add([T(p) for p in v],[(0,1,4),(2,3,5),(1,2,5,4),(3,0,4,5),(0,3,2,1)],[wl,wl,rf,rf,rf],W)
    for i in(-1,1):
        for j in range(4):
            zz=h*.26+j*w*.60
            if zz<h*.92:B.box(T((i*w*.23,-d/2-.01,zz)),(w*.20,w*.05,w*.30),'ffe9a0' if lit else 'bfe3f2',W,(0,0,a),m=1 if lit else 0)
def minitown(B,z,W,R=1.3,seed=3,lit=True):
    q_=random.Random(seed);k=R/1.3
    B.cone((0,0,z-.20*k),(0,0,z),R*.74,R*.98,'8a5a34',W,k=36);B.cone((0,0,z),(0,0,z+.08*k),R*1.0,R*.97,'74c456',W,k=36);B.cone((0,0,z+.08*k),(0,0,z+.092*k),.40*R,.40*R,'dfcfa4',W,k=26)
    for i in range(54):a=2*pi*i/54+q_.uniform(-.04,.04);l=q_.uniform(.10,.30)*k;B.cone((R*.98*cos(a),R*.98*sin(a),z+.06*k),(R*(1.03+.06*q_.random())*cos(a),R*(1.03+.06*q_.random())*sin(a),z+.02*k-l),.062*k,.006,q_.choice(['5fae45','74c456','8ad468','4f9a3a']),W,k=4)
    z+=.08*k
    for rr,n,s in((.56,9,.30),(.80,16,.25)):
        for i in range(n):
            a=2*pi*(i+.5*(n>10))/n+q_.uniform(-.06,.06);h=s*q_.uniform(1.05,1.9)*k;w=s*.80*k;mh(B,rr*R*cos(a),rr*R*sin(a),z,a+pi/2,w,w*.9,h,q_.choice(WALL),q_.choice(ROOF),W,lit)
    for i in range(16):
        a=q_.uniform(0,2*pi);rr=q_.uniform(.66,.70) if i%2 else q_.uniform(.91,.95);p=(rr*R*cos(a),rr*R*sin(a),z+.11*k);B.ball(p,(.075*k,.075*k,.10*k),q_.choice(['3f8f3a','57a846','2f7a3e']),W,1,sm=False)
    x,y=-.20*R,.16*R                                              # маяк
    for i in range(5):B.cone((x,y,z+i*.17*k),(x,y,z+(i+1)*.17*k),(.125-.010*i)*k,(.115-.010*i)*k,['f6f4ee','e23b32'][i%2],W,k=14)
    B.cone((x,y,z+.85*k),(x,y,z+.89*k),.13*k,.13*k,'2a2f45',W,k=14);B.cone((x,y,z+.89*k),(x,y,z+1.02*k),.075*k,.075*k,'fff0a0',W,k=12,m=1);B.cone((x,y,z+1.02*k),(x,y,z+1.16*k),.11*k,.01,'e23b32',W,k=12)
    x,y=.27*R,.10*R;B.box((x,y,z+.30*k),(.26*k,.26*k,.60*k),'c9705a',W);B.box((x,y-.135*k,z+.47*k),(.17*k,.02*k,.17*k),'fffaf0',W);B.cone((x,y,z+.60*k),(x,y,z+.92*k),.21*k,.01,'2f7f9a',W,k=4)     # ратуша
# ================================================================ великан-моряк
def ex_mor(beard=('3f9a5a','2f7f4a','57b56a'),stripe='2f5fb8',nose='d98f66',seed=3,skin='e6a67c'):
    def f(B,q_):
        t=q_["top"];hw,hd=q_["hw"],q_["hd"];R=q_["R"];D=q_["D"];tw,td=q_["tw"],q_["td"];y=-hd/2;cz=q_["c"].z;z=q_["z"];hz=q_["hz"];rr=random.Random(seed);aw,lw=.80,1.04
        minitown(B,t+.10,"head",1.36,seed);B.box((0,.03,t+.0),(hw+.10,hd+.08,.20),'6fbf55',"head",b=.06)
        B.ball((0,y-.12,cz-.05),(.20,.19,.16),nose,"head",sub=3)
        for i in range(19):
            x=-.62+i*1.24/18;L=.34+.62*(1-abs(x)/.70)**.8+rr.uniform(-.07,.09);B.cone((x,y+.02-.07*(1-abs(x)),cz-.43),(x*1.06+rr.uniform(-.06,.06),y-.14-.05*(1-abs(x)),cz-.43-L),.095,.012,rr.choice(beard),{"head":.65,"head.lag":.35},k=6)
        for sx in(-1,1):
            B.cone((sx*.03,y-.18,cz-.19),(sx*.46,y-.08,cz-.33),.075,.012,beard[0],"head",k=6)
            for i in range(6):B.cone((sx*(hw/2+.02),-.50+i*.13,cz+.02),(sx*(hw/2+.09),-.52+i*.13,cz-.70-rr.uniform(0,.2)),.085,.012,rr.choice(beard),{"head":.7,"head.lag":.3},k=5)
            for i in range(5):B.cone((sx*.45*cos(i*.9),.55+.05*i%2,t-.05),(sx*(.70+.05*i),.62,t-.75-rr.uniform(0,.3)),.12,.012,rr.choice(['5fae45','74c456','4f9a3a']),{"head":.6,"head.lag":.4},k=5)
        for i in range(12):a,b=2*pi*i/12,2*pi*(i+1)/12;B.cone((hw/2+.12,.06+.10*cos(a),cz-.30+.10*sin(a)),(hw/2+.12,.06+.10*cos(b),cz-.30+.10*sin(b)),.026,.026,'ffcf45',"head",k=5)
        wt=lambda p:(lambda u:{"chest":u,"hips":1-u})(M.smooth(z+D["waist"]-.62,z+D["waist"]+.62,p[2]))
        for i in range(6):
            zz=z+.40+i*.30
            if zz+.15<hz-.02:B.limb(0,0,zz+.15,zz,tw+.03,td+.03,lambda _:stripe,wt,ch=.13,step=.2)
        for n,sx in(("R",-1),("L",1)):
            s=R["ua"+n];e=R["fa"+n][2];h=e-D["fa"];off=sx*(tw/2+aw/2)
            for i in range(5):
                zz=s[2]+.14-i*.30
                if zz-.15>h+.80:B.limb(off,0,zz,zz-.15,aw+.03,aw+.09,lambda _:stripe,M.armw(n,e,h),ch=.13,step=.2)
            lx=sx*(lw/2+.01);[B.box((lx+(-.38+i*.19)*1.,-.80,.11),(.165,.22,.20),skin,"ft"+n,b=.05) for i in range(5)]
        B.box((0,0,z+.10),(tw+.06,td+.06,.22),'5a3a22',{"hips":1},b=.03);B.box((0,-td/2-.05,z+.10),(.44,.08,.34),'ffcf45',"hips",b=.04)
        k_=R["faL"][2];ox=(tw/2+aw/2);yy=-aw/2-.045                                       # якорь на предплечье
        for p,d_ in(((ox,yy,k_-.62),(.06,.03,.40)),((ox,yy,k_-.50),(.26,.03,.06)),((ox-.12,yy,k_-.78),(.18,.03,.06)),((ox+.12,yy,k_-.78),(.18,.03,.06))):B.box(p,d_,'2f4f9a',{"faL":.6,"hdL":.4})
    return f
BASE_=dict(skin='e6a67c',top='f6f4ee',pants='2f4f9a',shoe='e6a67c',sole='c98a62',leg2='e6a67c',sock='e6a67c',short=1.30,tw=2.3,td=1.2,lw=1.04,aw=.80,cuff=.75,brow='2f7f4a')
def merge(B,b,f=lambda p:p):
    """прибавить меш b к B, передвинув точки функцией f"""
    o=len(B.v);B.v+=[tuple(f(p)) for p in b.v];B.f+=[tuple(i+o for i in q) for q in b.f];B.c+=b.c;B.m+=b.m;B.s+=b.s;B.w+=b.w
def townhill(z,W,R=2.5,seed=5,lit=True):
    """город-горка: три яруса домов, маяк наверху; возвращает MB вокруг (0,0)"""
    B=M.MB();r=random.Random(seed);T=[(R,0.,20,.40),(R*.68,.62,13,.44),(R*.36,1.24,5,.46)]
    B.cone((0,0,z-.75),(0,0,z-.02),R*.52,R*.98,'8a5a34',W,k=30)
    for i in range(12):a=2*pi*i/12;B.cone((R*.55*cos(a),R*.55*sin(a),z-.74),(R*1.0*cos(a),R*1.0*sin(a),z-.03),.06,.06,'6a4526',W,k=5)
    for j,(Rj,dz,n,s) in enumerate(T):
        zz=z+dz;c=['74c456','82cf5e','90d96a'][j];B.cone((0,0,zz),(0,0,zz+.10),Rj*1.0,Rj*.985,c,W,k=36);B.cone((0,0,zz-(.0 if j==0 else .52)),(0,0,zz),Rj*1.0 if j else Rj,Rj*1.0,['8a5a34','c9a878','c9a878'][j],W,k=36)
        for i in range(int(26*Rj)):a=2*pi*i/int(26*Rj);l=r.uniform(.10,.26);B.cone((Rj*.99*cos(a),Rj*.99*sin(a),zz+.08),(Rj*1.04*cos(a),Rj*1.04*sin(a),zz+.04-l),.075,.006,r.choice(['5fae45','74c456','8ad468','4f9a3a']),W,k=4)
        for i in range(n):a=2*pi*(i+.3*j)/n+r.uniform(-.05,.05);h=s*r.uniform(1.0,1.55);w=s*.86;mh(B,(Rj-.30)*cos(a),(Rj-.30)*sin(a),zz+.10,a+pi/2,w,w*.9,h,r.choice(WALL),r.choice(ROOF),W,lit)
    for i in range(14):a=r.uniform(0,2*pi);Rj,dz=T[i%2][:2];B.ball(((Rj-.62)*cos(a),(Rj-.62)*sin(a),z+dz+.22),(.13,.13,.17),r.choice(['3f8f3a','57a846','2f7a3e']),W,1,sm=False)
    zz=z+1.34
    for i in range(5):B.cone((0,0,zz+i*.22),(0,0,zz+(i+1)*.22),.20-.015*i,.185-.015*i,['f6f4ee','e23b32'][i%2],W,k=16)
    B.cone((0,0,zz+1.10),(0,0,zz+1.16),.21,.21,'2a2f45',W,k=16);B.cone((0,0,zz+1.16),(0,0,zz+1.34),.11,.11,'fff0a0',W,k=12,m=1);B.cone((0,0,zz+1.34),(0,0,zz+1.52),.17,.01,'e23b32',W,k=12);return B
