// Desktop / WebAssembly simulator. All sensors are synthetic, with an ideal follower.
#include "guard.h"
using namespace sim;
struct Lab {
 Guard g;
 uint32_t now=0;
 int injection=0;
 float holdY=0,holdP=0;
 Input sample()const{
  Input i;i.y=g.y*Guard::unit;i.p=g.p*Guard::unit;
  if(injection==4){i.y=holdY;i.p=holdP;}
  i.yHome=fabsf(i.y)<.35f;i.pHome=fabsf(i.p)<.35f;
  if(injection==1)i.power=false;
  if(injection==2)i.link=false;
  if(injection==3)i.valid=false;
  if(injection==5)i.yHome=true;
  if(injection==6)i.pHome=false;
  if(injection==8)i.age=21;
  return i;
 }
 void inject(int k){
  if(k==4&&injection!=4){holdY=g.y*Guard::unit;holdP=g.p*Guard::unit;}
  injection=k;
 }
 void advance(unsigned n){
  for(unsigned j=0;j<n&&g.mode!=TRIP;j++){
   now+=injection==7?2:1;
   g.tick(now,sample());
  }
 }
};
static Lab lab;
extern "C" {
int action(int n){
 if(n==0){lab.g.trip(STOPPED);return 1;}
 if(n==1){
  if(lab.injection||(lab.g.mode!=TRIP&&lab.g.mode!=WAIT))return 0;
  lab=Lab{};return 1; // user explicitly returns the virtual fixture to zero
 }
 if(n==2)return lab.g.check(lab.now,lab.sample());
 if(n==3)return lab.g.arm(lab.now,lab.sample());
 if(n>=10&&n<=18)return lab.g.play(n-10,lab.now,lab.sample());
 return 0;
}
void fault(int n){if(n>=0&&n<=8)lab.inject(n);}
void advance(int n){if(n>0&&n<=6000)lab.advance(n);}
int value(int n){
 auto &g=lab.g;
 switch(n){
 case 0:return g.mode;case 1:return g.reason;case 2:return g.y;case 3:return g.p;
 case 4:return g.travelY;case 5:return g.travelP;case 6:return lab.now-g.started;
 case 7:return lab.injection;case 8:return lab.now;
 default:return -1;
 }
}
}
