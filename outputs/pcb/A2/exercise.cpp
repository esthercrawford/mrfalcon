#include "pod/src/supervisor.hpp"
#include <cassert>
#include <cstdio>
static Inputs normal={73,73,625,625,512,512,true,true,false,false,false,566};
void tick(Supervisor &a, Inputs &i,int n){
 while(n--){
  a.tick(i);
  if(!a.allow||!i.safe||!i.arm||(i.live&&!i.window))i.run=i.live=false;
  if(a.start&&a.allow&&i.safe)i.run=true;
  if(a.go&&i.run&&i.window)i.live=true;
  if(i.live&&a.go)i.off=0;
 }
}
int main(){
 using I=Interlock;
 for(int fault=0;fault<19;fault++){
 Supervisor a;Inputs i=normal;
 i.reset=155;tick(a,i,400);assert(a.m.state==I::Locked);
 i.reset=512;tick(a,i,300);assert(a.m.state==I::Ready);
 i.reset=155;tick(a,i,80);i.reset=512;tick(a,i,1);assert(i.run&&!i.live);
 i.vp=i.vy=400;tick(a,i,12);assert(!i.live);
 i.vp=i.vy=730;i.window=true;tick(a,i,19);assert(!i.live);
 i.window=false;tick(a,i,1);i.window=true;tick(a,i,19);assert(!i.live);
 tick(a,i,1);assert(i.live);i.pr=0;tick(a,i,10);assert(i.live);
 switch(fault){
 case 0:i.safe=false;break;case 1:i.arm=false;break;case 2:i.reset=0;break;
 case 3:i.reset=1023;break;case 4:i.vp=1023;break;case 5:i.vy=1023;break;
 case 6:i.vp=0;break;case 7:i.vy=0;break;case 8:i.live=false;break;
 case 9:i.run=false;break;case 10:i.window=false;break;case 11:i.ref=0;break;
 case 12:i.ref=540;break;case 13:i.reset=155;break;case 14:i.vp=650;break;
 case 15:i.vy=866;break;case 16:i.vp=599;break;case 17:i.vy=598;break;default:i.off=555;
 }
 tick(a,i,1);assert(!i.run&&!i.live&&!a.allow);
 i=normal;tick(a,i,600);assert(!i.run&&!i.live);
 }
 {Supervisor a;Inputs i=normal;i.off=0;tick(a,i,500);assert(a.m.state==I::Locked);}
 for(int code=0;code<1024;code++){
  Supervisor a; Inputs i=normal;i.vp=code;tick(a,i,350);
  assert((a.m.state==I::Ready)==(code>=59&&code<=92));
  i=normal;a=Supervisor();i.pr=code;tick(a,i,350);
  assert((a.m.state==I::Ready)==(code>=520&&code<=760));
 }
 puts("PASS 19 live faults and recovery, held reset, staged enable, 2048 ADC startup cases");
}
