"""Рендер на OpenGL без видеокарты (llvmpipe): плоские грани, до 8 ламп, до 3 теней, туман, свечение, зерно."""
import numpy as np,moderngl
from mesh import *
VS="""#version 430
layout(std430,binding=0) readonly buffer B{mat4 P[];};
uniform mat4 VP;uniform int base;
in vec3 p,n,c;in vec2 uv;in vec4 m;
out vec3 wp;flat out vec3 wn;out vec3 col;out vec2 tc;flat out vec4 mt;
void main(){mat4 A=P[base+int(m.x+.5)];vec4 w=A*vec4(p,1.);wp=w.xyz;mat3 Q=mat3(A);wn=(cross(Q[1],Q[2])*n.x+cross(Q[2],Q[0])*n.y+cross(Q[0],Q[1])*n.z)*sign(dot(Q[0],cross(Q[1],Q[2]))+1e-20);col=c;tc=uv;mt=m;gl_Position=VP*w;}"""
FS="""#version 430
in vec3 wp;flat in vec3 wn;in vec3 col;in vec2 tc;flat in vec4 mt;out vec4 o;
uniform vec3 eye,amb0,amb1,fogc;uniform float fogk,fogh;uniform int nl;
uniform vec4 Lp[8],Lc[8],Ld[8],Lx[8];// Lp: xyz,дальность; Lc: цвет,размер; Ld: направление,cos внешний; Lx: cos внутренний,номер тени,обхват,—
uniform mat4 SV[3];uniform sampler2DShadow S0,S1,S2;uniform sampler2DArray TX,FX,SX;uniform float faceglow;
float sh(int i,vec3 w,float nd){vec4 q=SV[i]*vec4(w,1.);if(q.w<=0.)return 1.;vec3 u=q.xyz/q.w*.5+.5;if(u.x<0.||u.x>1.||u.y<0.||u.y>1.||u.z>1.)return 1.;
 float s=0.,e=1.1/1024.;u.z-=.0006+.0012*(1.-nd);
 for(int k=0;k<4;k++){vec2 d=vec2((k&1)*2-1,(k&2)-1)*e;vec3 v=vec3(u.xy+d,u.z);s+=i==0?texture(S0,v):i==1?texture(S1,v):texture(S2,v);}return s*.25;}
void main(){vec3 N=normalize(wn);vec3 V=normalize(eye-wp);vec3 a=col;float em=mt.z;int L=int(floor(mt.y+.5));
 if(L>=200){vec4 t=texture(SX,vec3(tc,L-200));a*=pow(t.rgb,vec3(2.2));}
 else if(L>=100){vec4 t=texture(FX,vec3(tc,L-100));if(t.a<.02)discard;a=mix(a,pow(t.rgb,vec3(2.2)),1.);em=max(em,step(.6,t.a)*step(t.a,.9)*faceglow);}
 else if(L>=0){vec4 t=texture(TX,vec3(tc,L));if(t.a<.5)discard;a*=pow(t.rgb,vec3(2.2));}
 vec3 E=mix(amb1,amb0,N.y*.5+.5);
 for(int i=0;i<nl;i++){vec3 d=Lp[i].xyz-wp;float r=length(d);d/=r;float nd=dot(N,d),w=Lx[i].z;float k=max((nd+w)/(1.+w),0.);if(k<=0.)continue;
  float c=dot(-d,Ld[i].xyz);k*=smoothstep(Ld[i].w,Lx[i].x,c);if(k<=0.)continue;float f=clamp(1.-pow(r/Lp[i].w,4.),0.,1.);k*=f*f/(r*r+Lc[i].w);
  int s=int(Lx[i].y);if(s>=0&&k>.0005)k*=sh(s,wp+N*.012,max(nd,0.));
  E+=Lc[i].rgb*k;if(mt.w>0.){vec3 h=normalize(d+V);E+=Lc[i].rgb*k*mt.w*4.*pow(max(dot(N,h),0.),32.);}}
 vec3 q=a*mix(E,vec3(1.),clamp(em,0.,1.));if(em>1.)q=a*em;
 float z=length(eye-wp);float g=1.-exp(-z*fogk*(fogh>0.?exp(-max(wp.y,0.)*fogh):1.));q=mix(q,fogc,g*(em>1.?.35:1.));o=vec4(q,1.);}"""
DV="""#version 430
layout(std430,binding=0) readonly buffer B{mat4 P[];};uniform mat4 VP;uniform int base;in vec3 p;in vec4 m;flat out int L;void main(){L=int(m.y);gl_Position=VP*(P[base+int(m.x+.5)]*vec4(p,1.));}"""
DF="#version 430\nflat in int L;void main(){}"
# свечение: квадраты лицом к камере и конусы лучей, складываются
GV="""#version 430
uniform mat4 VP;in vec3 p;in vec4 c;in vec2 u;out vec4 k;out vec2 q;out vec3 w;void main(){k=c;q=u;w=p;gl_Position=VP*vec4(p,1.);}"""
GF="""#version 430
in vec4 k;in vec2 q;in vec3 w;out vec4 o;uniform vec3 eye;uniform float fogk;void main(){float a;if(k.a<0.){a=-k.a*pow(clamp(1.-abs(q.x),0.,1.),1.6)*pow(clamp(1.-q.y,0.,1.),1.4);}else{float r=length(q);a=k.a*pow(max(1.-r,0.),2.2);}o=vec4(k.rgb*a*exp(-length(eye-w)*fogk*.5),0.);}"""
QV="#version 430\nout vec2 t;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);t=p;gl_Position=vec4(p*2.-1.,0.,1.);}"
BF="""#version 430
in vec2 t;out vec4 o;uniform sampler2D A;uniform vec2 d;uniform float th;void main(){vec3 s=vec3(0.);float W=0.;for(int i=-6;i<=6;i++){float w=exp(-float(i*i)/14.);vec3 c=texture(A,t+d*float(i)).rgb;if(th>0.)c=max(c-th,0.);s+=c*w;W+=w;}o=vec4(s/W,1.);}"""
PF="""#version 430
in vec2 t;out vec4 o;uniform sampler2D A,B1,B2;uniform float ex,bl,vg,gr,seed,sat,rain,tm,fl,fade;uniform vec3 tint,lift;uniform vec2 vc;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float st(vec2 u,float s,float v,float sl){u.x+=u.y*sl;u*=vec2(s,s*.055);vec2 c=floor(vec2(u.x,0.));float r=h(c+s);u.y+=tm*v+r*17.;float j=floor(u.y);float a=h(vec2(c.x,j)+s);float y=fract(u.y),x=abs(fract(u.x)-.5-(a-.5)*.6);return step(.62,a)*smoothstep(.055,.0,x)*smoothstep(0.,.25,y)*smoothstep(.75,.3,y);}
void main(){vec3 c=texture(A,t).rgb;c+=(texture(B1,t).rgb*.55+texture(B2,t).rgb*.45)*bl;c*=ex;
 if(rain>0.){vec2 u=vec2(t.x,t.y*1.7778);float r=st(u,34.,2.6,.06)*.55+st(u+.37,22.,2.1,.05)*.8+st(u+.71,55.,3.2,.07)*.35;c+=vec3(.55,.72,.95)*r*rain;}
 vec2 e=(t-vc)*vec2(1.,1.25);float v=1.-vg*smoothstep(.22,.95,length(e)*1.25);c*=v;c=c*tint+lift;c+=fl;
 c=c*(1.+c*.12)/(1.+c*.62);c=max(c,0.);float l=dot(c,vec3(.2126,.7152,.0722));c=max(mix(vec3(l),c,sat),0.);c=pow(c,vec3(1./2.2));
 c+=(h(t*vec2(911.,1571.)+seed)-.5)*gr;o=vec4(c*fade,1.);}"""
def persp(fov,asp,n=.05,f=80.):
    k=1/np.tan(np.radians(fov)/2);A=np.zeros((4,4));A[0,0]=k/asp;A[1,1]=k;A[2,2]=(f+n)/(n-f);A[2,3]=2*f*n/(n-f);A[3,2]=-1;return A
def look(e,t,roll=0,up=(0,1,0)):
    e=np.asarray(e,float);z=e-np.asarray(t,float);z/=np.linalg.norm(z);u=np.asarray(up,float)
    if abs(z@u)>.999:u=np.array([0,0,-1.])
    x=np.cross(u,z);x/=np.linalg.norm(x);y=np.cross(z,x);r=np.radians(roll);x,y=x*np.cos(r)+y*np.sin(r),-x*np.sin(r)+y*np.cos(r);A=np.eye(4);A[0,:3]=x;A[1,:3]=y;A[2,:3]=z;A[:3,3]=-A[:3,:3]@e;return A
class Light:
    """kind: точка (cone=None) или прожектор; pow — яркость; sh — тень"""
    def __init__(s,p,col="#ffffff",pow=1.,rng=12.,d=(0,-1,0),cone=None,soft=.35,sh=False,wrap=.15,size=.25):
        s.p=np.asarray(p,float);s.c=hx(col)*pow;s.rng=rng;s.d=np.asarray(d,float)/np.linalg.norm(d);s.cone=cone;s.soft=soft;s.sh=sh;s.wrap=wrap;s.size=size
class R3:
    def __init__(s,w=1080,h=1920,ss=4,nt=88,ts=512,nf=12,ns=6,sw=768,sh=1536,smap=1024):
        s.w,s.h=w,h;s.g=g=moderngl.create_context(standalone=True,backend="egl",require=430);s.maxp=1600
        s.pr=g.program(vertex_shader=VS,fragment_shader=FS);s.dp=g.program(vertex_shader=DV,fragment_shader=DF);s.gp=g.program(vertex_shader=GV,fragment_shader=GF);s.bp=g.program(vertex_shader=QV,fragment_shader=BF);s.pp=g.program(vertex_shader=QV,fragment_shader=PF)
        s.buf=g.buffer(reserve=s.maxp*64,dynamic=True);s.tx=g.texture_array((ts,ts,nt),4);s.fx=g.texture_array((64,64,nf),4);s.sx=g.texture_array((sw,sh,ns),4);s.ts,s.sw,s.sh=ts,sw,sh
        s.tx.repeat_x=s.tx.repeat_y=True;s.fx.filter=(moderngl.NEAREST,moderngl.NEAREST);s.fx.repeat_x=s.fx.repeat_y=False;s.sx.repeat_x=s.sx.repeat_y=False;s.sx.filter=(moderngl.LINEAR,moderngl.LINEAR)
        s.ms=g.framebuffer([g.renderbuffer((w,h),4,samples=ss,dtype="f2")],g.depth_renderbuffer((w,h),samples=ss));s.t0=g.texture((w,h),4,dtype="f2");s.t0.repeat_x=s.t0.repeat_y=False;s.f0=g.framebuffer([s.t0])
        s.bl=[]
        for q in (4,4,12,12):
            t=g.texture((w//q,h//q),4,dtype="f2");t.repeat_x=t.repeat_y=False;s.bl.append((t,g.framebuffer([t])))
        s.out=g.framebuffer([g.texture((w,h),3)]);s.sm=[]
        for i in range(3):
            t=g.depth_texture((smap,smap));t.compare_func="<=";t.filter=(moderngl.LINEAR,moderngl.LINEAR);t.repeat_x=t.repeat_y=False;s.sm.append((t,g.framebuffer(depth_attachment=t)))
        s.qv=g.vertex_array(s.bp,[]);s.qp=g.vertex_array(s.pp,[]);s.va={};s.names={}
    # --- текстуры
    def tex(s,name,im):
        """im — (ts,ts,3|4) uint8, верх картинки = v 1"""
        if name not in s.names:s.names[name]=len(s.names)
        i=s.names[name];im=np.asarray(im)
        if im.shape[2]==3:im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
        s.tx.write(np.ascontiguousarray(im[::-1]).tobytes(),viewport=(0,0,i,s.ts,s.ts,1));s._mip=True;return i
    def face(s,i,im):s.fx.write(np.ascontiguousarray(im[::-1]).tobytes(),viewport=(0,0,i,64,64,1))
    def screen(s,i,im):
        im=np.asarray(im)
        if im.shape[2]==3:im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
        s.sx.write(np.ascontiguousarray(im[::-1]).tobytes(),viewport=(0,0,i,s.sw,s.sh,1))
    # --- сетки: ключ → VAO
    def mesh(s,key,m):
        if key in s.va:return
        d=np.concatenate([m.p,m.n,m.c,m.uv,m.m],1).astype("f4");b=s.g.buffer(d.tobytes());s.va[key]=(s.g.vertex_array(s.pr,[(b,"3f 3f 3f 2f 4f","p","n","c","uv","m")]),s.g.vertex_array(s.dp,[(b,"3f 32x 4f","p","m")]),b)
    def drop(s,key):
        if key in s.va:
            for x in s.va.pop(key):x.release()
    def frame(s,items,lights,cam,env,glow=None,t=0.):
        """items: [(ключ, матрицы(k,4,4), тень?)]; cam: dict eye,tgt,fov,roll; env: свет среды и постобработка"""
        g=s.g
        if getattr(s,"_mip",0):s.tx.build_mipmaps();s.tx.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);s.tx.anisotropy=4.;s._mip=False
        B=[];A=[];n=0
        for it in items:
            k=np.asarray(it[1],"f4").reshape(-1,4,4);B.append(n);A.append(k.transpose(0,2,1));n+=len(k)
        assert n<=s.maxp,n;s.buf.write(np.ascontiguousarray(np.concatenate(A),dtype="f4").tobytes());s.buf.bind_to_storage_buffer(0)
        g.enable(moderngl.DEPTH_TEST);g.disable(moderngl.BLEND);g.disable(moderngl.CULL_FACE)
        SV=[np.eye(4)]*3;k=0;idx=[]
        for L in lights[:8]:
            if L.sh and k<3:
                f=2*(L.cone or 65);up=(0,1,0) if abs(L.d[1])<.98 else (0,0,-1);V=persp(min(f,150),1,.08,L.rng*1.3)@look(L.p,L.p+L.d,0,up);SV[k]=V;t_,fb=s.sm[k];fb.use();fb.clear(depth=1.);s.dp["VP"].write(V.T.astype("f4").tobytes())
                for it,b in zip(items,B):
                    if len(it)>2 and not it[2]:continue
                    s.dp["base"].value=b;s.va[it[0]][1].render()
                idx.append(k);k+=1
            else:idx.append(-1)
        P=s.pr;asp=s.w/s.h;fov=cam["fov"];VP=persp(fov,asp,cam.get("near",.05),cam.get("far",90.))@look(cam["eye"],cam["tgt"],cam.get("roll",0));s.VP=VP
        def U(p,q,v):
            if q in p:p[q].write(np.asarray(v,"f4").tobytes())
        s.ms.use();s.ms.clear(*[float(v) for v in env["fogc"]],1.);U(P,"VP",VP.T);U(P,"eye",cam["eye"])
        for q in ("amb0","amb1","fogc"):U(P,q,env[q])
        U(P,"fogk",[env.get("fogk",.03)]);U(P,"fogh",[env.get("fogh",0.)]);U(P,"faceglow",[env.get("faceglow",.55)]);P["nl"].value=len(lights[:8])
        lp=np.zeros((8,4),"f4");lc=lp.copy();ld=lp.copy();lx=lp.copy()
        for i,L in enumerate(lights[:8]):
            lp[i]=*L.p,L.rng;lc[i]=*L.c,L.size;co=-2. if L.cone is None else np.cos(np.radians(L.cone));ci=-1.5 if L.cone is None else np.cos(np.radians(L.cone*(1-L.soft)));ld[i]=*L.d,co;lx[i]=ci,idx[i],L.wrap,0
        U(P,"Lp",lp);U(P,"Lc",lc);U(P,"Ld",ld);U(P,"Lx",lx);U(P,"SV",np.array([v.T for v in SV]))
        for i in range(3):s.sm[i][0].use(i);P[f"S{i}"].value=i
        for q,x,i in (("TX",s.tx,3),("FX",s.fx,4),("SX",s.sx,5)):
            x.use(i)
            if q in P:P[q].value=i
        for it,b in zip(items,B):
            P["base"].value=b;cu=isinstance(it[0],str) and it[0].startswith("set:")
            if cu:g.enable(moderngl.CULL_FACE);g.front_face="ccw" if np.linalg.det(np.asarray(it[1]).reshape(-1,4,4)[0][:3,:3])>0 else "cw"
            s.va[it[0]][0].render()
            if cu:g.disable(moderngl.CULL_FACE)
        if glow is not None and len(glow):s._glow(glow,cam,VP,env)
        g.copy_framebuffer(s.f0,s.ms);g.disable(moderngl.DEPTH_TEST);bp=s.bp;bp["A"].value=0
        for j,(src,i,q) in enumerate(((s.t0,0,4),(s.bl[0][0],2,12))):
            a,b=s.bl[i],s.bl[i+1];r=1.6
            b[1].use();src.use(0);bp["d"].value=(r/(s.w//q),0);bp["th"].value=env.get("bth",.75) if j==0 else 0.;s.qv.render(moderngl.TRIANGLES,3)
            a[1].use();b[0].use(0);bp["d"].value=(0,r/(s.h//q));bp["th"].value=0.;s.qv.render(moderngl.TRIANGLES,3)
        p=s.pp;s.out.use();s.t0.use(0);s.bl[0][0].use(1);s.bl[2][0].use(2);p["A"].value=0;p["B1"].value=1;p["B2"].value=2
        for q,v in (("ex",1.),("bl",.8),("vg",.75),("gr",.010),("sat",1.),("rain",0.),("fl",0.),("fade",1.)):p[q].value=float(env.get(q,v))
        p["seed"].value=float((t*7.31)%1.);p["tm"].value=float(t);p["tint"].value=tuple(env.get("tint",(1,1,1)));p["lift"].value=tuple(env.get("lift",(0,0,0)));p["vc"].value=tuple(env.get("vc",(.5,.55)))
        s.qp.render(moderngl.TRIANGLES,3);return np.frombuffer(s.out.read(components=3,alignment=1),np.uint8).reshape(s.h,s.w,3)[::-1]
    def _glow(s,G,cam,VP,env):
        """G: ('spot',p,r,цвет,сила) — пятно к камере; ('beam',a,b,ra,rb,цвет,сила) — луч"""
        g=s.g;e=np.asarray(cam["eye"],float);V=[]
        for q in G:
            if q[0]=="spot":
                _,p,r,c,a=q;p=np.asarray(p,float);z=e-p;z/=np.linalg.norm(z);x=np.cross((0,1,0),z);x/=max(np.linalg.norm(x),1e-6);y=np.cross(z,x);c=hx(c);v=[(*(p+x*r*i+y*r*j),*c,a,i,j) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
            else:
                _,A,B_,ra,rb,c,a=q;A=np.asarray(A,float);B_=np.asarray(B_,float);d=B_-A;d/=np.linalg.norm(d);x=np.cross(d,e-A);x/=max(np.linalg.norm(x),1e-6);c=hx(c);v=[(*(A-x*ra),*c,-a,-1,0),(*(A+x*ra),*c,-a,1,0),(*(B_+x*rb),*c,-a,1,1),(*(B_-x*rb),*c,-a,-1,1)]
            V+=[v[0],v[1],v[2],v[0],v[2],v[3]]
        b=g.buffer(np.array(V,"f4").tobytes());va=g.vertex_array(s.gp,[(b,"3f 4f 2f","p","c","u")]);g.enable(moderngl.BLEND);g.blend_func=moderngl.ONE,moderngl.ONE;s.ms.depth_mask=False;s.gp["VP"].write(VP.T.astype("f4").tobytes());s.gp["eye"].write(np.asarray(cam["eye"],"f4").tobytes());s.gp["fogk"].value=env.get("fogk",.03);va.render();s.ms.depth_mask=True;g.disable(moderngl.BLEND);va.release();b.release()
def project(VP,p,w=1080,h=1920):
    q=VP@np.r_[np.asarray(p,float),1.];return np.array([(q[0]/q[3]*.5+.5)*w,(.5-q[1]/q[3]*.5)*h,q[3]])
