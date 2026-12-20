#include "src/probe.h"
#include <cassert>
#include <cstdio>
struct Bus {
 int state=32,raw=0,failedRegister=-1;
 int reg=-1,offset=0;
 void beginTransmission(int a){assert(a==0x36);reg=-1;offset=0;}
 int write(int x){assert(reg==-1&&(x==11||x==12));reg=x;return 1;}
 int endTransmission(bool stop){assert(!stop);return reg==failedRegister?2:0;}
 size_t requestFrom(uint8_t a,size_t n,bool stop){assert(a==54&&stop&&n==(reg==11?1:2));return failedRegister==0?n-1:n;}
 int read(){if(failedRegister==-2)return -1;return reg==11?state:offset++==0?raw>>8:raw&255;}
};
int main(){
 Bus b;
 for(int k=0;k<4096;k++){b.raw=k;auto r=probe::sample(b);assert(r.raw==k&&r.status==32);}
 b.raw=4096;assert(probe::sample(b).raw==-1);b.raw=5;
 for(int s=0;s<256;s++){
  b.state=s;auto r=probe::sample(b);assert((r.raw>=0)==((s&56)==32));
 }
 b.state=32;
 for(int n=-2;n<=12;n++)if(n==-2||n==0||n==11||n==12){
  b.failedRegister=n;assert(probe::sample(b).raw==-1);
 }
 puts("4096 counts, 256 status combinations and 4 I2C failures passed on simulated bus");
}
