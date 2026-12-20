#include <initializer_list>
#include "interlock.hpp"
#include <cassert>
#include <cstdio>
int main(){
 using I=Interlock;
 for(int st=0;st<5;st++)for(int flags=0;flags<128;flags++)for(int t: {0,49,249,250,2000}){
  I a; a.state=I::State(st);a.ticks=t;
  bool good=flags&1,arm=flags&2,reset=flags&4,p=flags&8,y=flags&16;auto vm=I::Feedback(flags>>5);
  a.step(good,arm,reset,p,y,vm);
  if(vm==I::Invalid||!good||!arm||(st!=I::Live&&(!p||!y)))assert(!a.motor_power()&&!a.closes_w5());
  if(a.closes_w5())assert(vm==I::On&&arm&&good&&!reset&&a.motor_power());
  if(st==I::Locked||st==I::Ready)assert(!a.motor_power());
 }
 I a;
 auto hold=[&](int n,bool reset,bool p,bool vm){while(n--)a.step(true,true,reset,p,true,vm?I::On:I::Discharged);};
 hold(500,true,true,false);assert(a.state==I::Locked);
 hold(300,false,true,false);hold(80,true,true,false);hold(1,false,true,false);assert(a.motor_power()&&!a.closes_w5());
 hold(19,false,true,true);assert(!a.closes_w5());
 a.step(true,true,false,true,true,I::Ramp);hold(19,false,true,true);assert(!a.closes_w5());
 hold(1,false,true,true);assert(a.closes_w5());
 I fault=a;fault.step(true,true,false,true,true,I::Invalid);assert(!fault.motor_power());
 hold(1,false,false,true);assert(a.closes_w5());
 a.step(false,true,false,false,true,I::On);assert(!a.motor_power());
 hold(500,false,false,false);hold(100,true,false,false);hold(500,false,false,false);assert(a.state==I::Locked);
 puts("PASS 3200 supervisor transition samples, held reset, intentional start, logic loss and stuck request. Model only.");
}
