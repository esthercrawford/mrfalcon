#include <cstring>
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <vector>
#include <string>
using namespace std;
struct V{
 float x=0,y=0,z=0;
 V operator+(V b)const{return{x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};}
 V operator*(float k)const{return{x*k,y*k,z*k};}
 V cross(V b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
 float dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 V norm()const{return (*this)*(1.f/sqrtf(dot(*this)+1e-16f));}
 V pitch(float c,float s)const{return{x,y*c-z*s,y*s+z*c};}
 V yaw(float c,float s)const{return{x*c-y*s,y*c+x*s,z};}
};
struct Tri{int a,b,c;};
struct Part{int k,g;V color;vector<V>v,n;vector<Tri>t;};
vector<Part> parts;
struct RGB{unsigned char r,g,b;};
constexpr int W=1280,H=720,A=790,B=580,R=20;
RGB slides[8][H*W],frame[H*W],pix[A*B];
float zbuf[A*B];
struct Pt{float x,y,z,l;};
Pt p[100000];
float rad(float a){return a*.01745329252f;}
float ease(float a){a=max(0.f,min(1.f,a));return a*a*a*(10+a*(-15+a*6));}
inline int bound(int x,int b){return min(max(x,0),b-1);}
inline RGB rgb(V c){return {(unsigned char)bound(c.x,256),(unsigned char)bound(c.y,256),(unsigned char)bound(c.z,256)};}
void draw(int f,int total){
 float time=float(f)/R;int s=min(7,int(time/4.5f));float t=time-4.5f*s;
 memcpy(frame,slides[s],sizeof(frame));fill(zbuf,zbuf+A*B,-9999.f);
 float ang=0,el=13,scale=1.86,cz=134,cy=-5,e=0,pitch=0,yaw=0;
 switch(s){
 case 0:ang=-22+56*ease(t/4.5f);break;
 case 1:ang=34+26*ease(t/4.5f);e=ease(t/2.8f);scale-=.69*e+.16*sin(rad(180*e));cz+=25*e;break;
 case 2:ang=25+93*ease(t/4.5f);scale=2.95;el=34;cz=49;cy=9;e=1-ease((t-.6f)/3);break;
 case 3:ang=120-100*ease(t/4.5f);scale=2.7;cz=161;cy=-14;e=1-ease((t-.5)/3);break;
 case 4:ang=137+35*ease(t/4.5f);scale=3.5;el=6;cz=192;cy=-40;e=1-ease((t-.5)/3.2f);break;
 case 5:ang=-35+108*ease(t/4.5f);scale=2.05;cz=136;cy=-21;break;
 case 6:ang=65-36*ease(t/4.5f);e=1-ease(t/3.5f);scale=1.65-.50*e+.18*ease((t-3.3)/1.1);cz+=25*e;break;
 case 7:ang=29+15*ease(t/6);yaw=-10*ease(t/1.4f)+10*ease((t-3.6)/2);pitch=8*ease(t-.3)-12*ease(t-1.3)+10*ease(t-2.405)-9*ease(t-3.405)+3*ease(t-4.56);break;
 }
 float sa=sinf(rad(ang)),ca=cosf(rad(ang)),sb=sinf(rad(el)),cb=cosf(rad(el)),sp=sinf(rad(pitch)),cp=cosf(rad(pitch)),sy=sinf(rad(yaw)),yc=cosf(rad(yaw));
 V light=V{-.35,.62,.77}.norm();
 for(auto &q:parts){
  int k=q.k;bool base=q.g==0&&(k<400||(k>=559&&k<=568)),core=k<400||k>=822&&k<900||base;
  bool eyes=(k>=608&&k<=738&&k!=686),cover=k==553,back=k==514||k==528||k==542||k==556;
  if(k==901&&s!=5)continue;
  V off={};float dir=q.v[0].x>0?1:-1;
  if(s==2){
   if(!(base||k==89||k==126||k==129||k==132))continue;
   if(k==27||k>=559)off.z=-22;
   else if(k==45||k==125||k==132)off.z=28;
   else if(k>=261&&k<=282)off.z=46;
   else if(k==81)off.y=35;
   else if(k==89||k==94||k==224||k==239)off.z=10;
  }else if(s==3){
   if(!core||base||k==89||k==126||k==129||k==132)continue;
   if(k==161||k==198||k==202||k==206)off.x=-50;
   else if(k==114||k==122||k==233||k==248)off.x=76;
   else if(k==195||k==106||k==100||k==205||k==290||k==298||k==306||k==314)off.x=40;
   else if(k==252||k==255||k==258)off.z=19;
  }else if(s==4){
   if(!eyes&&k!=686)continue;
   if(eyes){
    int j=(k>=693?k-693:k-608);
    off.y=(j==26||j==36)?93:(j==16||j==19||j==29)?59:29;
   }
  }else if(s==5){
   if(!core&&!eyes&&k!=901)continue;
  }else if(s==1||s==6){
   if(cover||back)off={0,back?217.f:166.f,45};
   else if(eyes||k==686||k==745||k==752)off={0,-101,48};
   else if(k==742||k==749)off={k==742?-104.f:104.f,0,53};
   else if(k>=755&&k<=761)off={0,-57,114};
   else if(k>=772&&k<=780)off={0,-191,25};
   else if(k==443||k==452)off={0,146,-20};
   else if(k==445||k==449)off={0,-134,-20};
   else if(k==448)off={0,18,38};
   else if(k>=455&&k<=482)off={k<470?-77.f:77.f,k==467||k==482?-115.f:15.f,-22};
   if(s==6&&k>=755&&k<=761)off=off*(.16+.84*e)*(1-ease((t-3.3)/1.1));else off=off*e;
  }
  if(s>=2&&s<=4)off=off*e;
  V color=q.color*255;
  for(size_t i=0;i<q.v.size();i++){
   V u=q.v[i]+off,n=q.n[i];
   if(s==7){
    if(q.g==2){V o{0,-35,185};u=(u-o).pitch(cp,sp)+o;n=n.pitch(cp,sp);}
    if(q.g>0){u=u.yaw(yc,sy);n=n.yaw(yc,sy);}
   }
   u=u-V{0,cy,cz};
   float depth=u.x*sa-u.y*ca;
   float nd=n.x*sa-n.y*ca;
   V v{n.x*ca+n.y*sa,n.z*cb-nd*sb,nd*cb+n.z*sb};
   if(v.z<0)v=v*(-1);
   float lum=.56+.51*max(0.f,v.dot(light))+.05*v.z;
   p[i]={A*.5f+(u.x*ca+u.y*sa)*scale,B*.5f-(u.z*cb-depth*sb)*scale,depth*cb+u.z*sb,lum};
  }
  for(auto tri:q.t){
   Pt a=p[tri.a],b=p[tri.b],c=p[tri.c];
   float x1=b.x-a.x,x2=c.x-a.x,y1=b.y-a.y,y2=c.y-a.y;
   float den=x1*y2-x2*y1;if(fabsf(den)<.0002)continue;
   int xlo=max(0,(int)ceilf(min(a.x,min(b.x,c.x)))),xhi=min(A-1,(int)max(a.x,max(b.x,c.x)));
   int ylo=max(0,(int)ceilf(min(a.y,min(b.y,c.y)))),yhi=min(B-1,(int)max(a.y,max(b.y,c.y)));
   float dx=y2/den,ex=-y1/den;
   for(int y=ylo;y<=yhi;y++){
    float r=(xlo-a.x)*dx-(y-a.y)*x2/den,h=(xlo-a.x)*ex+(y-a.y)*x1/den;
    for(int x=xlo;x<=xhi;x++,r+=dx,h+=ex){
      if(r<-.0001||h<-.0001||r+h>1.0001)continue;
      float z=a.z+(b.z-a.z)*r+(c.z-a.z)*h;int i=y*A+x;
      if(z<=zbuf[i])continue;
      zbuf[i]=z;float l=a.l+(b.l-a.l)*r+(c.l-a.l)*h;
      pix[i]=rgb(color*l+V{3,4,6});
    }
   }
  }
 }
 for(int y=1;y<B-1;y++)for(int x=1;x<A-1;x++){
  int i=x+y*A;if(zbuf[i]<-9900)continue;
  float mult=1;
  for(int j:{-1,1,-A,A})if(zbuf[i]-zbuf[i+j]>3)mult-=.17;
  RGB c=pix[i];frame[(y+66)*W+x+480]=rgb(V{float(c.r),float(c.g),float(c.b)}*mult);
 }
 for(int x=0;x<W*f/total;x++)for(int y=714;y<720;y++)frame[y*W+x]={62,169,163};
}
int main(int ac,char**av){
 FILE *f=fopen("cad","rb");int k;
 while(fread(&k,4,1,f)){
  Part q;q.k=k;fread(&q.g,4,1,f);fread(&q.color,12,1,f);int a,b;fread(&a,4,1,f);fread(&b,4,1,f);
  q.v.resize(a);q.n.resize(a);q.t.resize(b);fread(q.v.data(),12,a,f);fread(q.t.data(),12,b,f);
  for(auto t:q.t){V n=(q.v[t.b]-q.v[t.a]).cross(q.v[t.c]-q.v[t.a]).norm();for(auto j:{t.a,t.b,t.c})q.n[j]=q.n[j]+n;}
  for(auto &n:q.n)n=n.norm();parts.push_back(move(q));
 }
 for(int i=0;i<8;i++){f=fopen(("card"+to_string(i)+".ppm").c_str(),"rb");char buf[64];for(int j=0;j<3;j++)fgets(buf,64,f);fread(slides[i],3,W*H,f);fclose(f);}
 int total=38*R;
 for(int i=0;i<total;i++){
  if(i/90!=1&&i/90!=2&&i/90!=6)continue;
  draw(i,total);
  if(ac>1){int lo=B,hi=0;for(int k=0;k<A*B;k++)if(zbuf[k]>-9900){lo=min(lo,k/A);hi=max(hi,k/A);}if(lo<2||hi>B-3)fprintf(stderr,"edge %d %d %d\n",i,lo,hi);FILE* out=fopen(("shot"+to_string(i)+".ppm").c_str(),"wb");fprintf(out,"P6\n1280 720\n255\n");fwrite(frame,3,W*H,out);fclose(out);}
  else fwrite(frame,3,W*H,stdout);
 }
}
