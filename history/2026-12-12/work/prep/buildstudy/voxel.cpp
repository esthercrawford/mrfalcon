#include <algorithm>
#include <cmath>
#include <vector>
#include <cstdint>
using namespace std;
extern "C" void voxel(int n,double* raw,double* b,double dx,int ax,double wall,double skin,double infill,double *result) {
 int uax=(ax+1)%3,vax=(ax+2)%3;
 int w=ceil((b[uax+3]-b[uax])/dx)+3,h=ceil((b[vax+3]-b[vax])/dx)+3,count=ceil((b[ax+3]-b[ax])/dx)+3;
 vector<uint8_t>vol(w*h*count,0);
 for(int i=0;i<n;i++,raw+=9) {
  double t[9];
  for(int j=0;j<9;j++){
   int f=(j+ax+1)%3;
   t[j]=(raw[f+(j/3)*3]-b[f])/dx+1.000311*(1+f*.0001);
  }
  double a=t[0],c=t[1],u=t[3]-a,v=t[4]-c,p=t[6]-a,q=t[7]-c;
  double det=u*q-v*p;
  if(abs(det)<1e-8)continue;
  int x0=max(0,int(min(a,min(t[3],t[6])))),x1=min(w-1,int(max(a,max(t[3],t[6]))));
  int y0=max(0,int(min(c,min(t[4],t[7])))),y1=min(h-1,int(max(c,max(t[4],t[7]))));
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){
   double xx=x-a+.5,yy=y-c+.5;
   double k=(xx*q-yy*p)/det,l=(u*yy-v*xx)/det;
   if(k<0||l<0||k+l>1)continue;
   double z=(1-k-l)*t[2]+k*t[5]+l*t[8];
   vol[(int(round(z))*h+y)*w+x]^=1;
  }
 }
 int odd=0,st=w*h;
 for(int i=0;i<st;i++){
   for(int z=1;z<count;z++)vol[z*st+i]^=vol[(z-1)*st+i];
   odd+=vol[(count-1)*st+i];
 }
 int nskin=round(skin/dx),nwall=round(wall/dx);
 vector<int> offsets;
 for(int j=-nwall;j<=nwall;j++)for(int i=-nwall;i<=nwall;i++)if(i*i+j*j<=nwall*nwall)offsets.push_back(j*w+i);
 for(int j=1;j<=nskin;j++){offsets.push_back(st*j);offsets.push_back(-st*j);}
 for(int z=1;z<count-1;z++)for(int y=1;y<h-1;y++)for(int x=1;x<w-1;x++){
  int i=(z*h+y)*w+x;
  if(!vol[i])continue;
  bool solid=z<nskin||z+nskin>=count||y<nwall||x<nwall||x+nwall>=w||y+nwall>=h;
  if(!solid)for(int o:offsets)if(!vol[i+o]){solid=true;break;}
  double m=solid?1:infill;
  result[0]++;result[1]+=m;
  result[uax+2]+=m*(b[uax]+(x-.5)*dx);
  result[vax+2]+=m*(b[vax]+(y-.5)*dx);
  result[ax+2]+=m*(b[ax]+(z-.5)*dx);
 }
 result[5]=odd;
}
