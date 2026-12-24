// Макет: треугольники с текстурой, z-буфер, тень от одного источника, контуры, сглаживание 2×2. Ортографическая камера.
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#define MIN(a,b) ((a)<(b)?(a):(b))
#define MAX(a,b) ((a)>(b)?(a):(b))
typedef struct{int w,h,nl;const uint8_t*l[8];int lw[8],lh[8];}Tex;static Tex TX[64];
void r3_tex(int i,int w,int h,const uint8_t*p){ // RGBA, с уровнями детализации
  Tex*t=&TX[i];t->w=w;t->h=h;t->l[0]=p;t->lw[0]=w;t->lh[0]=h;t->nl=1;
  while(t->nl<8&&w>8&&h>8){int W=w/2,H=h/2;uint8_t*q=malloc((size_t)W*H*4);const uint8_t*s=t->l[t->nl-1];
    for(int y=0;y<H;y++)for(int x=0;x<W;x++)for(int c=0;c<4;c++)q[(y*W+x)*4+c]=(s[(2*y*w+2*x)*4+c]+s[(2*y*w+2*x+1)*4+c]+s[((2*y+1)*w+2*x)*4+c]+s[((2*y+1)*w+2*x+1)*4+c]+2)>>2;
    t->l[t->nl]=q;t->lw[t->nl]=W;t->lh[t->nl]=H;t->nl++;w=W;h=H;}
}
static inline void samp(const Tex*t,int L,float u,float v,float*o){
  int w=t->lw[L],h=t->lh[L];const uint8_t*p=t->l[L];u=u*w-.5f;v=v*h-.5f;int x=(int)floorf(u),y=(int)floorf(v);float a=u-x,b=v-y;
  int x0=((x%w)+w)%w,x1=(x0+1)%w,y0=((y%h)+h)%h,y1=(y0+1)%h;const uint8_t*A=p+(y0*w+x0)*4,*B=p+(y0*w+x1)*4,*C=p+(y1*w+x0)*4,*D=p+(y1*w+x1)*4;
  for(int c=0;c<4;c++)o[c]=((A[c]*(1-a)+B[c]*a)*(1-b)+(C[c]*(1-a)+D[c]*a)*b)/255.f;
}
// вершины: x,y,z(экран, больше — ближе), lx,ly,lz(свет, пиксели карты; больше — ближе к свету), nx,ny,nz, u,v  → 11 чисел; T: tex,id,r,g,b,a,emis,kind
#define NV 11
void r3_draw(int W,int H,uint8_t*O,int n,const float*V,const float*T,const float*Ld,const float*amb0,const float*amb1,const float*sun,int SM,float shk,float line,const float*lcol,int nlamp,const float*lamp){
  const int S=2,w=W*S,h=H*S;float*Z=malloc((size_t)w*h*4);float*C=calloc((size_t)w*h*4,4);int32_t*I=malloc((size_t)w*h*4);for(size_t i=0;i<(size_t)w*h;i++){Z[i]=-1e9f;I[i]=-1;}
  float*M=malloc((size_t)SM*SM*4);for(int i=0;i<SM*SM;i++)M[i]=-1e9f;
  for(int k=0;k<n;k++){const float*a=V+k*3*NV,*b=a+NV,*c=b+NV,*t=T+8*k;if(t[7]==2||t[5]<.5f)continue; // карта тени
    float ax=a[3],ay=a[4],bx=b[3],by=b[4],cx=c[3],cy=c[4],D=(bx-ax)*(cy-ay)-(by-ay)*(cx-ax);if(fabsf(D)<1e-6f)continue;float iD=1/D;
    int x0=MAX(0,(int)floorf(MIN(ax,MIN(bx,cx)))),x1=MIN(SM-1,(int)ceilf(MAX(ax,MAX(bx,cx)))),y0=MAX(0,(int)floorf(MIN(ay,MIN(by,cy)))),y1=MIN(SM-1,(int)ceilf(MAX(ay,MAX(by,cy))));
    const Tex*tx=t[0]>=0?&TX[(int)t[0]]:0;int alp=t[7]==1;
    for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float px=x+.5f,py=y+.5f,u=((px-ax)*(cy-ay)-(py-ay)*(cx-ax))*iD,v=((bx-ax)*(py-ay)-(by-ay)*(px-ax))*iD;if(u<-.001f||v<-.001f||u+v>1.001f)continue;
      if(alp&&tx){float q[4];samp(tx,0,a[9]+(b[9]-a[9])*u+(c[9]-a[9])*v,a[10]+(b[10]-a[10])*u+(c[10]-a[10])*v,q);if(q[3]<.5f)continue;}
      float z=a[5]+(b[5]-a[5])*u+(c[5]-a[5])*v;if(z>M[y*SM+x])M[y*SM+x]=z;}}
  for(int pass=0;pass<2;pass++)for(int k=0;k<n;k++){const float*a=V+k*3*NV,*b=a+NV,*c=b+NV,*t=T+8*k;int soft=t[7]==2||t[5]<.999f;if(soft!=pass||t[5]<=.003f)continue;
    float ax=a[0]*S,ay=a[1]*S,bx=b[0]*S,by=b[1]*S,cx=c[0]*S,cy=c[1]*S,D=(bx-ax)*(cy-ay)-(by-ay)*(cx-ax);if(fabsf(D)<1e-4f)continue;float iD=1/D;
    int x0=MAX(0,(int)floorf(MIN(ax,MIN(bx,cx)))),x1=MIN(w-1,(int)ceilf(MAX(ax,MAX(bx,cx)))),y0=MAX(0,(int)floorf(MIN(ay,MIN(by,cy)))),y1=MIN(h-1,(int)ceilf(MAX(ay,MAX(by,cy))));
    const Tex*tx=t[0]>=0?&TX[(int)t[0]]:0;int L=0;
    if(tx){float A=fabsf((b[9]-a[9])*(c[10]-a[10])-(b[10]-a[10])*(c[9]-a[9]))*tx->w*tx->h/MAX(1e-3f,fabsf(D));float l=.5f*log2f(MAX(1.f,A));L=MIN(tx->nl-1,(int)(l+.35f));}
    for(int y=y0;y<=y1;y++){float py=y+.5f;for(int x=x0;x<=x1;x++){float px=x+.5f,u=((px-ax)*(cy-ay)-(py-ay)*(cx-ax))*iD,v=((bx-ax)*(py-ay)-(by-ay)*(px-ax))*iD;if(u<-.0005f||v<-.0005f||u+v>1.0005f)continue;
      size_t q=(size_t)y*w+x;float z=a[2]+(b[2]-a[2])*u+(c[2]-a[2])*v;if(z<=Z[q])continue;
#define IP(i) (a[i]+(b[i]-a[i])*u+(c[i]-a[i])*v)
      float tc[4]={1,1,1,1};if(tx){samp(tx,L,IP(9),IP(10),tc);if(t[7]==1&&tc[3]<.5f)continue;}
      float nx=IP(6),ny=IP(7),nz=IP(8),nl=1/sqrtf(MAX(1e-9f,nx*nx+ny*ny+nz*nz));nx*=nl;ny*=nl;nz*=nl;
      float lx=IP(3),ly=IP(4),lz=IP(5),nd=nx*Ld[0]+ny*Ld[1]+nz*Ld[2],sh=0;
      {float bias=1.2f+3.2f*(1-MAX(0,nd));int cnt=0;for(int j=-2;j<=2;j++)for(int i=-2;i<=2;i++){int X=(int)(lx+i*1.3f),Y=(int)(ly+j*1.3f);cnt++;if(X<0||Y<0||X>=SM||Y>=SM||M[Y*SM+X]<=lz+bias)sh++;}sh/=cnt;}
      if(t[7]==2){float al=(1-sh)*t[5]*shk;float*o=C+4*q;for(int c=0;c<3;c++)o[c]*=1-al;o[3]=o[3]+(1-o[3])*al;continue;} // ловец тени
      float df=MAX(0,nd)*sh,hm=.5f+.5f*nz;float wr=.18f*MAX(0,.5f+.5f*nd);float E[3];for(int c=0;c<3;c++)E[c]=amb0[c]*hm+amb1[c]*(1-hm)+sun[c]*(df+wr);
      for(int i=0;i<nlamp;i++){const float*l=lamp+7*i;float dx=IP(0)-l[0],dy=IP(1)-l[1],f=1/(1+(dx*dx+dy*dy)/(l[2]*l[2]));f=f*f*l[6];for(int c=0;c<3;c++)E[c]+=l[3+c]*f;}
      float r[3];for(int c=0;c<3;c++){r[c]=tc[c]*t[2+c]*(E[c]*(1-t[6])+t[6]*1.25f);if(r[c]>.72f)r[c]=.72f+.28f*(1-expf(-(r[c]-.72f)/.28f));}
      float*o=C+4*q,al=t[5];if(al>=.999f){Z[q]=z;I[q]=(int)t[1];o[0]=r[0];o[1]=r[1];o[2]=r[2];o[3]=1;}else{for(int c=0;c<3;c++)o[c]=o[c]*(1-al)+r[c]*al;o[3]=o[3]+(1-o[3])*al;}
    }}}
  if(line>0)for(int y=1;y<h-1;y++)for(int x=1;x<w-1;x++){size_t q=(size_t)y*w+x;if(I[q]<0)continue;float e=0;
      if(I[q+1]!=I[q]||I[q+w]!=I[q]||I[q-1]!=I[q]||I[q-w]!=I[q])e=1;
      if(e>0){float k=line;C[4*q]=C[4*q]*(1-k)+lcol[0]*k;C[4*q+1]=C[4*q+1]*(1-k)+lcol[1]*k;C[4*q+2]=C[4*q+2]*(1-k)+lcol[2]*k;}}
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){float s[4]={0,0,0,0};for(int j=0;j<S;j++)for(int i=0;i<S;i++){const float*o=C+4*((size_t)(y*S+j)*w+x*S+i);for(int c=0;c<4;c++)s[c]+=o[c];}
    uint8_t*p=O+4*((size_t)y*W+x);float a=s[3]/(S*S);p[3]=(uint8_t)(a*255+.5f);for(int c=0;c<3;c++)p[c]=(uint8_t)(MIN(a,s[c]/(S*S))*255+.5f);}
  free(Z);free(C);free(I);free(M);
}
