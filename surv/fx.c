// Быстрые операции с кадром: наложение слоёв, свет, свечение, частицы, финальная обработка.
// Все картинки — RGBA8 с премультиплицированной альфой.
#include <immintrin.h>
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#define MIN(a,b) ((a)<(b)?(a):(b))
#define MAX(a,b) ((a)>(b)?(a):(b))
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}

// непрозрачные границы строк слоя: span[2*y], span[2*y+1]
void spans(const uint8_t*S,int w,int h,int32_t*sp){
  for(int y=0;y<h;y++){const uint32_t*p=(const uint32_t*)(S+(size_t)y*w*4);int a=0,b=w-1;while(a<w&&!p[a])a++;while(b>a&&!p[b])b--;sp[2*y]=a;sp[2*y+1]=a<w?b+1:a;}
}

static inline __m128i samp(const uint8_t*S,int w,int fx,int fy){ // координаты 16.16, двулинейно, результат 8 бит в 16-битных ячейках
  int x=fx>>16,y=fy>>16,u=(fx>>10)&63,v=(fy>>10)&63;const uint8_t*p=S+((size_t)y*w+x)*4;
  __m128i a=_mm_loadl_epi64((const __m128i*)p),b=_mm_loadl_epi64((const __m128i*)(p+(size_t)w*4));
  __m128i t=_mm_maddubs_epi16(_mm_unpacklo_epi8(a,b),_mm_set1_epi16((short)((64-v)|(v<<8)))); // до 255*64
  __m128i r=_mm_unpackhi_epi64(t,t);
  t=_mm_mulhrs_epi16(t,_mm_set1_epi16((short)((64-u)<<8)));r=_mm_mulhrs_epi16(r,_mm_set1_epi16((short)(u<<8)));
  return _mm_srli_epi16(_mm_add_epi16(_mm_add_epi16(t,r),_mm_set1_epi16(16)),5);
}

// наложить слой: M — экран→слой (sx=a*x+b*y+c, sy=d*x+e*y+f); mode 0 поверх, 1 сложение, 2 экран; G — сетка смещений (dx,dy в пикселях слоя)
void comp(uint8_t*D,int W,int H,const uint8_t*S,int sw,int sh,const int32_t*sp,const float*M,float al,int mode,const float*tint,const float*G,int gw,int gh,float gm,int cy0,int cy1){
  const float a=M[0],b=M[1],c=M[2],d=M[3],e=M[4],f=M[5];const int A=(int)(cl(al,0,8)*256+.5f);if(A<=0)return;
  const int straight=fabsf(b)<1e-7f&&fabsf(d)<1e-7f;const __m128i Z=_mm_setzero_si128(),K255=_mm_set1_epi16(255);
  const int tr=(int)(tint[0]*256+.5f),tg=(int)(tint[1]*256+.5f),tb=(int)(tint[2]*256+.5f);const int plain=A==256&&tr==256&&tg==256&&tb==256;
  const __m128i MA=_mm_setr_epi16(MIN(32767,tr*A>>8),MIN(32767,tg*A>>8),MIN(32767,tb*A>>8),MIN(32767,A),0,0,0,0);
  float*rx=0,*ry=0;if(G){rx=malloc(W*4);ry=malloc(W*4);}
  const int mg=(int)ceilf(gm)+2;
  for(int y=MAX(0,cy0);y<MIN(H,cy1);y++){
    int x0=0,x1=W;
    if(straight){
      float sy=e*y+f;int i0=(int)floorf(sy)-(G?mg:0),i1=(int)floorf(sy)+1+(G?mg:0);if(i1<0||i0>=sh)continue;i0=MAX(0,i0);i1=MIN(sh-1,i1);
      int l=1<<30,r=0;for(int i=i0;i<=i1;i++)if(sp[2*i+1]>sp[2*i]){l=MIN(l,sp[2*i]);r=MAX(r,sp[2*i+1]);}
      if(r<=l)continue;if(G){l-=mg;r+=mg;}
      x0=MAX(0,(int)floorf((l-1-c)/a));x1=MIN(W,(int)ceilf((r+1-c)/a)+1);if(x1<=x0)continue;
    }
    if(G){ // строка смещений
      float gy=(float)y/H*(gh-1);int j=MIN(gh-2,(int)gy);float v=gy-j;const float*g0=G+(size_t)j*gw*2,*g1=g0+gw*2;float q=(float)(gw-1)/W;
      for(int x=x0;x<x1;x++){float gx=x*q;int i=(int)gx;if(i>gw-2)i=gw-2;float u=gx-i;
        rx[x]=(g0[2*i]*(1-u)+g0[2*i+2]*u)*(1-v)+(g1[2*i]*(1-u)+g1[2*i+2]*u)*v;
        ry[x]=(g0[2*i+1]*(1-u)+g0[2*i+3]*u)*(1-v)+(g1[2*i+1]*(1-u)+g1[2*i+3]*u)*v;}
    }
    uint32_t*q=(uint32_t*)(D+(size_t)y*W*4);const double bx=b*(double)y+c,by=e*(double)y+f;
    const int lx=(sw-1)<<16,ly=(sh-1)<<16;
    for(int x=x0;x<x1;x++){
      double sx=a*(double)x+bx,sy=d*(double)x+by;if(G){sx+=rx[x];sy+=ry[x];}
      int fx=(int)(sx*65536.0),fy=(int)(sy*65536.0);
      if(sx<0||sy<0||fx>=lx||fy>=ly)continue;
      __m128i s=samp(S,sw,fx,fy);
      if(!_mm_cvtsi128_si64(s))continue;
      if(!plain)s=_mm_min_epi16(_mm_packus_epi32(_mm_srli_epi32(_mm_unpacklo_epi16(_mm_mullo_epi16(s,MA),_mm_mulhi_epu16(s,MA)),8),Z),K255);
      __m128i o=_mm_unpacklo_epi8(_mm_cvtsi32_si128((int)q[x]),Z);
      if(mode==0){int av=_mm_extract_epi16(s,3);if(av<255){__m128i t=_mm_add_epi16(_mm_mullo_epi16(o,_mm_set1_epi16((short)(255-av))),_mm_set1_epi16(128));o=_mm_srli_epi16(_mm_add_epi16(t,_mm_srli_epi16(t,8)),8);s=_mm_add_epi16(s,o);}}
      else if(mode==1)s=_mm_add_epi16(s,o);
      else{__m128i t=_mm_add_epi16(_mm_mullo_epi16(_mm_sub_epi16(K255,s),_mm_sub_epi16(K255,o)),_mm_set1_epi16(128));t=_mm_srli_epi16(_mm_add_epi16(t,_mm_srli_epi16(t,8)),8);s=_mm_sub_epi16(K255,t);}
      s=_mm_packus_epi16(s,Z);if(mode)s=_mm_or_si128(s,_mm_cvtsi32_si128((int)0xff000000));
      q[x]=(uint32_t)_mm_cvtsi128_si32(s);
    }
  }
  if(G){free(rx);free(ry);}
}

// размытие одноканальной картинки ящиком в два прохода
static void blur1(float*A,int w,int h,int r,float*T){
  if(r<1)return;float k=1.f/(2*r+1);
  for(int it=0;it<2;it++){
    for(int y=0;y<h;y++){float*p=A+(size_t)y*w,s=0;for(int i=-r;i<=r;i++)s+=p[MIN(w-1,MAX(0,i))];for(int x=0;x<w;x++){T[x]=s*k;s+=p[MIN(w-1,x+r+1)]-p[MAX(0,x-r)];}memcpy(p,T,w*4);}
    float*C=calloc(w,4);for(int i=-r;i<=r;i++){float*p=A+(size_t)MIN(h-1,MAX(0,i))*w;for(int x=0;x<w;x++)C[x]+=p[x];}
    float*O=malloc((size_t)w*h*4);
    for(int y=0;y<h;y++){float*o=O+(size_t)y*w,*n=A+(size_t)MIN(h-1,y+r+1)*w,*p=A+(size_t)MAX(0,y-r)*w;for(int x=0;x<w;x++){o[x]=C[x]*k;C[x]+=n[x]-p[x];}}
    memcpy(A,O,(size_t)w*h*4);free(O);free(C);
  }
}

// осветить плитку w×h: пиксель (i,j) соответствует точке (ox+i*q, oy+j*q) экрана.
// amb: верх rgb, низ rgb; sun: dx,dy,r,g,b,k; lamps: x,y,rad,r,g,b,k; rims: dx,dy,r,g,b,k,w (в пикселях плитки); fog: r,g,b,k
// add=1 — отдельный слой «только свет ламп» (альфа 0)
void lit(uint8_t*S,int w,int h,float ox,float oy,float q,float FW,float FH,const float*amb,const float*sun,int nl,const float*lp,int nr,const float*rm,const float*fog,int add){
  float*A=0,*T=0,**E=0;
  if(nr){A=malloc((size_t)w*h*4);T=malloc(MAX(w,h)*4);E=malloc(nr*sizeof(float*));for(size_t i=0;i<(size_t)w*h;i++)A[i]=S[4*i+3]/255.f;
    for(int r=0;r<nr;r++){const float*m=rm+7*r;int dx=(int)lrintf(m[0]),dy=(int)lrintf(m[1]);float*e=E[r]=malloc((size_t)w*h*4);
      for(int y=0;y<h;y++){int yy=MIN(h-1,MAX(0,y-dy));for(int x=0;x<w;x++){int xx=MIN(w-1,MAX(0,x-dx));float v=A[(size_t)y*w+x]-A[(size_t)yy*w+xx];e[(size_t)y*w+x]=v>0?v:0;}}
      blur1(e,w,h,(int)lrintf(m[6]),T);}}
  for(int y=0;y<h;y++){
    float Y=oy+y*q,t=cl(Y/FH,0,1);float l0[3];for(int k=0;k<3;k++)l0[k]=amb[k]*(1-t)+amb[3+k]*t;
    uint8_t*p=S+(size_t)y*w*4;
    for(int x=0;x<w;x++,p+=4){
      if(!p[3])continue;
      float X=ox+x*q,L0=l0[0],L1=l0[1],L2=l0[2];
      if(sun[5]!=0){float g=cl(.5f+((X/FW-.5f)*sun[0]+(Y/FH-.5f)*sun[1]),0,1)*sun[5];L0+=g*sun[2];L1+=g*sun[3];L2+=g*sun[4];}
      for(int i=0;i<nl;i++){const float*l=lp+7*i;float dx=X-l[0],dy=Y-l[1],f=1.f/(1.f+(dx*dx+dy*dy)/(l[2]*l[2]));f=f*sqrtf(f)*l[6];L0+=f*l[3];L1+=f*l[4];L2+=f*l[5];}
      float a=p[3]/255.f,c0=p[0]/255.f*L0,c1=p[1]/255.f*L1,c2=p[2]/255.f*L2;
      if(!add){
        if(c0>.7f)c0=.7f+.3f*(1-expf(-(c0-.7f)/.3f));if(c1>.7f)c1=.7f+.3f*(1-expf(-(c1-.7f)/.3f));if(c2>.7f)c2=.7f+.3f*(1-expf(-(c2-.7f)/.3f));
      }
      c0=MIN(c0,a);c1=MIN(c1,a);c2=MIN(c2,a);
      if(nr){float lum=.35f+.9f*((p[0]+p[1]+p[2])/765.f)/MAX(.05f,a);
        for(int r=0;r<nr;r++){float e=E[r][(size_t)y*w+x];if(e>0){const float*m=rm+7*r;e*=a*m[5]*lum;c0+=e*m[2];c1+=e*m[3];c2+=e*m[4];}}}
      if(fog[3]>0){float k=fog[3];c0=c0*(1-k)+fog[0]*a*k;c1=c1*(1-k)+fog[1]*a*k;c2=c2*(1-k)+fog[2]*a*k;}
      p[0]=(uint8_t)(MIN(c0,add?1.f:a)*255+.5f);p[1]=(uint8_t)(MIN(c1,add?1.f:a)*255+.5f);p[2]=(uint8_t)(MIN(c2,add?1.f:a)*255+.5f);if(add)p[3]=0;
    }
  }
  if(nr){for(int r=0;r<nr;r++)free(E[r]);free(E);free(A);free(T);}
}

// круглое свечение, режим «экран»; ey — сплющивание по вертикали
void glow(uint8_t*D,int W,int H,float x,float y,float r,float ey,const float*col,float k,float p){
  if(k<=0||r<=0)return;float lut[513];for(int i=0;i<=512;i++)lut[i]=powf(1-sqrtf(i/512.f),p)*k;lut[512]=0;
  int y0=MAX(0,(int)(y-r*ey)),y1=MIN(H,(int)(y+r*ey)+2),x0=MAX(0,(int)(x-r)),x1=MIN(W,(int)(x+r)+2);float ir=1/(r*r)*512,ie=ir/(ey*ey);
  uint32_t s=2166136261u;
  for(int j=y0;j<y1;j++){float dy=(j-y)*(j-y)*ie;uint8_t*q=D+((size_t)j*W+x0)*4;for(int i=x0;i<x1;i++,q+=4){float d=(i-x)*(i-x)*ir+dy;if(d>=512)continue;int n=(int)d;float f=lut[n]+(lut[n+1]-lut[n])*(d-n);
      s=s*1664525u+1013904223u;float dt=(s>>24)/255.f;
      for(int c=0;c<3;c++){float g=MIN(1.f,f*col[c]);float v=q[c]+(255-q[c])*g+dt*.999f;q[c]=(uint8_t)MIN(255.f,v);}}}
}

// мягкие точки: x,y,r,R,G,B,a — снег, искры, пыль, звёзды; add=1 — свечение
void dots(uint8_t*D,int W,int H,int n,const float*P,int add,float hard){
  for(int k=0;k<n;k++,P+=7){float x=P[0],y=P[1],r=P[2],a=P[6];if(a<=0||r<=0||x<-r-1||y<-r-1||x>W+r+1||y>H+r+1)continue;
    float R=r+.7f;int y0=MAX(0,(int)floorf(y-R)),y1=MIN(H-1,(int)ceilf(y+R)),x0=MAX(0,(int)floorf(x-R)),x1=MIN(W-1,(int)ceilf(x+R));
    for(int j=y0;j<=y1;j++)for(int i=x0;i<=x1;i++){float d=sqrtf((i-x)*(i-x)+(j-y)*(j-y));float f=cl((R-d)/(hard>0?1.4f:MAX(1.f,R)),0,1);if(f<=0)continue;if(hard<=0)f=f*f*(3-2*f);f*=a;uint8_t*q=D+((size_t)j*W+i)*4;
      if(add)for(int c=0;c<3;c++)q[c]=(uint8_t)MIN(255.f,q[c]+(255-q[c])*MIN(1.f,f*P[3+c])+.5f);
      else for(int c=0;c<3;c++)q[c]=(uint8_t)(q[c]+(P[3+c]*255-q[c])*MIN(1.f,f)+.5f);}}
}

// штрихи дождя: x,y,dx,dy,ширина,альфа
void streaks(uint8_t*D,int W,int H,int n,const float*P,const float*col,const uint8_t*mask){
  for(int k=0;k<n;k++,P+=6){float x=P[0],y=P[1],dx=P[2],dy=P[3],w=P[4],a=P[5];int y0=MAX(0,(int)ceilf(y)),y1=MIN(H-1,(int)floorf(y+dy));if(dy<=1)continue;
    for(int j=y0;j<=y1;j++){float t=(j-y)/dy,cx=x+dx*t,f=a*4*t*(1-t)*.75f+a*.25f*t;float hw=w*.5f;int i0=(int)floorf(cx-hw-.5f),i1=(int)ceilf(cx+hw+.5f);
      for(int i=MAX(0,i0);i<=MIN(W-1,i1);i++){float cv=cl(hw+.5f-fabsf(i-cx),0,1)*f;if(cv<=0)continue;if(mask&&mask[(size_t)j*W+i])continue;uint8_t*q=D+((size_t)j*W+i)*4;for(int c=0;c<3;c++)q[c]=(uint8_t)(q[c]+(col[c]*255-q[c])*cv+.5f);}}}
}

// финал: свечение ярких мест, насыщенность, контраст, тон, карта (виньетка×бумага), дизеринг → RGB24
void post(const uint8_t*D,int W,int H,const float*map,float sat,float con,const float*warm,const float*lift,float bk,float bth,float fade,const float*noise /*256x256*/,int seed,uint8_t*O){ // выход RGBA
  const int q=8,w=W/q,h=H/q;float*B=0;
  if(bk>0){B=calloc((size_t)w*h*3,4);float*T=malloc((size_t)w*h*3*4);
    for(int y=0;y<h;y++)for(int x=0;x<w;x++){float s[3]={0,0,0};for(int j=1;j<q;j+=2)for(int i=1;i<q;i+=2){const uint8_t*p=D+((size_t)(y*q+j)*W+x*q+i)*4;float m=MAX(p[0],MAX(p[1],p[2]))/255.f;float g=m>bth?(m-bth)/(1-bth):0;g*=g;for(int c=0;c<3;c++)s[c]+=p[c]/255.f*g;}for(int c=0;c<3;c++)B[((size_t)y*w+x)*3+c]=s[c]/16;}
    static const int R[3]={2,5,9};float*S=calloc((size_t)w*h*3,4);
    for(int k=0;k<3;k++){int r=R[k];float n=1.f/(2*r+1);
      for(int y=0;y<h;y++)for(int c=0;c<3;c++){float s=0;float*p=B+(size_t)y*w*3+c;for(int i=-r;i<=r;i++)s+=p[MIN(w-1,MAX(0,i))*3];for(int x=0;x<w;x++){T[((size_t)y*w+x)*3+c]=s*n;s+=p[MIN(w-1,x+r+1)*3]-p[MAX(0,x-r)*3];}}
      for(int x=0;x<w*3;x++){float s=0;for(int i=-r;i<=r;i++)s+=T[(size_t)MIN(h-1,MAX(0,i))*w*3+x];for(int y=0;y<h;y++){B[(size_t)y*w*3+x]=s*n;s+=T[(size_t)MIN(h-1,y+r+1)*w*3+x]-T[(size_t)MAX(0,y-r)*w*3+x];}}
      for(size_t i=0;i<(size_t)w*h*3;i++)S[i]+=B[i]*(k==0?.5f:k==1?.7f:.9f);}
    free(T);free(B);B=S;}
  float*rb=malloc(W*3*4);
  for(int y=0;y<H;y++){const uint8_t*p=D+(size_t)y*W*4;uint8_t*o=O+(size_t)y*W*4;const float*m=map+(size_t)y*W;const float*nz=noise+((y+seed*37)&255)*256;
    if(B){float fy=cl((y+.5f)/q-.5f,0,h-1.001f);int j=(int)fy;float v=fy-j;const float*b0=B+(size_t)j*w*3,*b1=b0+(j+1<h?w*3:0);
      for(int x=0;x<W;x++){float fx=cl((x+.5f)/q-.5f,0,w-1.001f);int i=(int)fx;float u=fx-i;for(int c=0;c<3;c++)rb[x*3+c]=((b0[i*3+c]*(1-u)+b0[i*3+3+c]*u)*(1-v)+(b1[i*3+c]*(1-u)+b1[i*3+3+c]*u)*v)*bk;}}
    for(int x=0;x<W;x++,p+=4,o+=4){float c[3]={p[0]/255.f,p[1]/255.f,p[2]/255.f};
      if(B)for(int k=0;k<3;k++)c[k]=1-(1-c[k])*(1-MIN(1.f,rb[x*3+k]));
      float g=(c[0]+c[1]+c[2])/3;float n=(nz[(x+seed*101)&255]-.5f);
      for(int k=0;k<3;k++){float z=g+(c[k]-g)*sat;z=(z-.5f)*con+.5f;z=(z*warm[k]+lift[k])*m[x]*fade;o[k]=(uint8_t)cl(z*255+.5f+n*1.6f,0,255);}o[3]=255;}}
  free(rb);if(B)free(B);
}

// общий множитель кадра (сумерки, затемнение): верх rgb → низ rgb
void tone(uint8_t*D,int W,int H,const float*t){
  for(int y=0;y<H;y++){float v=(float)y/H;int k[3];for(int c=0;c<3;c++)k[c]=(int)(cl(t[c]*(1-v)+t[3+c]*v,0,4)*256);uint8_t*p=D+(size_t)y*W*4;for(int x=0;x<W;x++,p+=4)for(int c=0;c<3;c++)p[c]=(uint8_t)MIN(255,p[c]*k[c]>>8);}
}

// смешать два кадра RGBA: D = D*(1-u)+S*u
void mixf(uint8_t*D,const uint8_t*S,int n,float u){int k=(int)(cl(u,0,1)*256+.5f);for(int i=0;i<n;i++)D[i]=(uint8_t)((D[i]*(256-k)+S[i]*k+128)>>8);}
// смешать по маске u8 (0…255) одного канала
void mixm(uint8_t*D,const uint8_t*S,const uint8_t*M,int n){for(int i=0;i<n;i++){int k=M[i]+(M[i]>>7);if(!k)continue;for(int c=0;c<3;c++)D[4*i+c]=(uint8_t)((D[4*i+c]*(256-k)+S[4*i+c]*k+128)>>8);}}

// RGBA → I420, BT.709, ограниченный диапазон
void yuv(const uint8_t*D,int W,int H,uint8_t*O){
  uint8_t*Y=O,*U=O+(size_t)W*H,*V=U+(size_t)W*H/4;
  for(int y=0;y<H;y++){const uint8_t*p=D+(size_t)y*W*4;for(int x=0;x<W;x++,p+=4)Y[(size_t)y*W+x]=(uint8_t)((p[0]*11966+p[1]*40254+p[2]*4064+(16<<16)+32768)>>16);}
  for(int y=0;y<H/2;y++){const uint8_t*p=D+(size_t)y*2*W*4,*q=p+W*4;for(int x=0;x<W/2;x++,p+=8,q+=8){int r=p[0]+p[4]+q[0]+q[4],g=p[1]+p[5]+q[1]+q[5],b=p[2]+p[6]+q[2]+q[6];
    U[y*(W/2)+x]=(uint8_t)((-r*6596-g*22189+b*28784+(128<<18)+131072)>>18);V[y*(W/2)+x]=(uint8_t)((r*28784-g*26145-b*2639+(128<<18)+131072)>>18);}}
}
// горизонтальная шторка: левее границы старый кадр, правее новый; edge[y] — граница по строкам, soft — ширина размытия
void wipe(uint8_t*A,const uint8_t*B,int W,int H,const float*edge,float soft,int dir){
  for(int y=0;y<H;y++){uint8_t*p=A+(size_t)y*W*4;const uint8_t*q=B+(size_t)y*W*4;for(int x=0;x<W;x++,p+=4,q+=4){float u=cl((x-edge[y])/soft+.5f,0,1);if(dir<0)u=1-u;if(u<=0)continue;for(int c=0;c<3;c++)p[c]=(uint8_t)(p[c]+(q[c]-p[c])*u+.5f);}}
}
