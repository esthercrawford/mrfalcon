#include <algorithm>
#include <cmath>
using namespace std;
extern "C" void render(int w,int h,int n,float* t,unsigned char* c,float* depth,unsigned char *canvas){
for(int i=0;i<n;i++,t+=9,c+=3){
 float a=t[0],b=t[1],u=t[3]-a,v=t[4]-b,p=t[6]-a,q=t[7]-b;
 float det=u*q-v*p;
 if(abs(det)<1e-6)continue;
 int x0=max(0,int(min(a,min(t[3],t[6])))),x1=min(w-1,int(max(a,max(t[3],t[6]))));
 int y0=max(0,int(min(b,min(t[4],t[7])))),y1=min(h-1,int(max(b,max(t[4],t[7]))));
 for(int y=y0;y<=y1;y++)
 for(int x=x0;x<=x1;x++){
 float xx=x-a+.5,yy=y-b+.5;
 float k=(xx*q-yy*p)/det,l=(u*yy-v*xx)/det;
 if(k<0||l<0||k+l>1)continue;
 float z=(1-k-l)*t[2]+k*t[5]+l*t[8];int a1=y*w+x;
 if(depth[a1]<z){depth[a1]=z;for(int k=0;k<3;k++) canvas[3*a1+k]=c[k];}
 }
}
}
