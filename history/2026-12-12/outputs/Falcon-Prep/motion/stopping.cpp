// Sweep the actual normalized planner, not the derivative of the staircase.
// Model assumes constant velocity until braking starts and constant deceleration after.
#include "lab.cpp"
#include <cassert>
#include <algorithm>
#include <cstdio>
int main(){
 const char *name[]={"Poke","Left","Right","Center","Read","Down","Up","Listen","Think"};
 puts("Origin,Destination,Axis,Delay ms,Brake deg per s2,Allowance deg,Time ms,Angle deg,Speed deg per s,Minimum margin deg");
 Lab start;
 assert(start.g.check(0,start.sample()));start.advance(5600);assert(start.g.arm(start.now,start.sample()));
 for(int a:{1,2,3,4,5,6,7,8})for(int k=0;k<9;k++){
  Lab origin=start;assert(origin.g.play(a,origin.now,origin.sample()));origin.advance(6000);
  assert(origin.g.mode==ARMED);
  if(!origin.g.play(k,origin.now,origin.sample())){assert(!k&&a!=3);continue;}
  for(int axis:{0,1})for(int stress:{0,1}){
   Lab b=origin;
   const double stop=axis?13.74:20.11;
   double brake=(axis?69.28:33.83)*(stress?.5:1),delay=stress?.1:.05,allowance=1;
   double worst=100,pos=0,vel=0;
   unsigned at=0;
   while(b.g.mode==PLAY){
    const Falcon&f=b.g.plan;
    unsigned t=b.now-b.g.started;
    double x=axis?f.pitch:f.yaw;
    double delta=axis?f.p1-f.p0:f.y1-f.y0;
    double u=double(b.now-f.start)/f.duration;
    double v=30000*u*u*(1-u)*(1-u)*delta/f.duration;
    if(fabs(v)>1e-6){
     double margin=stop-allowance-Guard::unit/2-(v<0?-x:x)-fabs(v)*delay-v*v/(2*brake);
     if(margin<worst){worst=margin;at=t;vel=v;pos=x;}
    }
    b.advance(1);
   }
   assert(b.g.mode==ARMED);
   if(worst<100)printf("%s,%s,%s,%.0f,%.3f,%.1f,%u,%.4f,%.4f,%.4f\n",name[a],name[k],axis?"Nod":"Turn",delay*1000,brake,allowance,at,pos,vel,worst);
  }
 }
}
