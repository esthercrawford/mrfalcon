#include "lab.cpp"
#include <cassert>
#include <limits>
#include <cstdio>
#include <algorithm>
using namespace sim;
static int injections=0,transitions=0;
static void locked(Lab &b,Reason r){
 assert(b.g.mode==TRIP&&b.g.reason==r);
 auto y=b.g.travelY,p=b.g.travelP;
 b.inject(0);b.advance(100);
 assert(!b.g.arm(b.now,b.sample())&&!b.g.check(b.now,b.sample()));
 for(int k=0;k<9;k++)assert(!b.g.play(k,b.now,b.sample()));
 assert(!b.g.deltaY&&!b.g.deltaP&&b.g.travelY==y&&b.g.travelP==p);
 assert(!b.g.plan.moving&&!b.g.plan.pending&&!b.g.plan.poking);
}
static void interrupt(const Lab&src){
 for(int k:{0,1,2,3,7,8}){
  Lab b=src;auto y=b.g.travelY,p=b.g.travelP;
  if(k==0)b.g.trip(STOPPED);
  else {b.inject(k);b.advance(1);}
  locked(b,k==0?STOPPED:k==1?POWER:k==2?LINK:k==7?CLOCK:SENSOR);
  assert(b.g.travelY==y&&b.g.travelP==p);injections++;
 }
}
static Lab zero(uint32_t t=0){
 Lab b;b.now=t;assert(!b.g.play(0,t,b.sample()));assert(!b.g.arm(t,b.sample()));
 assert(b.g.check(t,b.sample()));b.advance(5599);assert(b.g.mode==CHECK);
 assert(!b.g.arm(b.now,b.sample()));b.advance(1);assert(b.g.mode==VERIFIED);
 assert(b.g.travelY==80&&b.g.travelP==80&&!b.g.y&&!b.g.p);
 assert(!b.g.play(0,b.now,b.sample()));assert(b.g.arm(b.now,b.sample()));
 return b;
}
static int finish(Lab &b,int k,bool inject=false){
 static int Y[]={0,-400,400,0,0,0,0,0,0};
 static int P[]={0,0,0,0,-213,213,-133,-80,-160};
 bool ok=b.g.play(k,b.now,b.sample());
 if(k==0&&(b.g.y||b.g.p)){assert(!ok);return -1;}
 assert(ok);assert(!b.g.play(1,b.now,b.sample()));
 int t=0;
 while(b.g.mode==PLAY){
  if(inject)interrupt(b);
  b.advance(1);t++;assert(t<=6000);
  assert(abs(b.g.y)<=400&&abs(b.g.p)<=213&&abs(b.g.deltaY)+abs(b.g.deltaP)<=1);
  if(k==0){
   if(t==1000)assert(b.g.p==213);
   if(t==2000||t==2105)assert(b.g.p==-107);
   if(t==3105)assert(b.g.p==160);
   if(t==4105||t==4260)assert(b.g.p==-80);
  }
 }
 assert(b.g.mode==ARMED&&b.g.y==Y[k]&&b.g.p==P[k]);return t;
}
int main(){
 Lab a=zero(),b=zero(UINT32_MAX-3500);assert(finish(b,0)==5260);
 b=zero(UINT32_MAX-5800);assert(finish(b,0,true)==5260);interrupt(b);
 printf("Double poke: %u ms, %u pitch increments, %d interruption cases\n",5260u,b.g.travelP-80,injections);
 int maxTime=0;
 for(int i=0;i<9;i++){
  Lab start=a;finish(start,i);
  for(int j=0;j<9;j++){
   Lab c=start;int elapsed=finish(c,j);
   if(elapsed>0){maxTime=std::max(maxTime,elapsed);transitions++;}
  }
 }
 printf("Ordered gesture pairs: %d completed, %d refused away from center, longest second command %d ms\n",transitions,81-transitions,maxTime);
 assert(transitions==74);
 Lab ref;assert(ref.g.check(0,ref.sample()));
 for(int i=0;i<5600;i++){interrupt(ref);ref.advance(1);}
 assert(ref.g.mode==VERIFIED);
 for(int k:{4,5,6}){
  Lab c;c.inject(k);c.g.check(0,c.sample());c.advance(5600);locked(c,k==4?TRACK:SWITCH);
 }
 for(int k:{0,1,2,4,5,6,7,8}){
  Lab c=a;c.inject(4);assert(c.g.play(k,c.now,c.sample()));c.advance(2000);locked(c,TRACK);
 }
 for(int k=0;k<4;k++){
  Lab c=a;auto i=c.sample();
  if(k==0)i.p=std::numeric_limits<float>::quiet_NaN();
  if(k==1)i.y=std::numeric_limits<float>::infinity();
  if(k==2)i.y=-15.4f;
  if(k==3)i.p=8.3f;
  assert(!c.g.play(0,c.now,i));locked(c,k<2?SENSOR:LIMIT);
 }
 Lab turn=a;finish(turn,1);assert(turn.g.play(4,turn.now,turn.sample()));
 assert(turn.g.plan.pending);turn.advance(900);turn.inject(2);turn.advance(1);locked(turn,LINK);
 assert(action(2));advance(5600);assert(action(3));assert(action(10));advance(1400);fault(1);advance(1);
 assert(!action(1));fault(0);assert(!action(3)&&!action(10));assert(action(1));
 assert(value(0)==WAIT&&!action(10));assert(action(2));advance(5600);assert(action(3)&&action(10));
 printf("Total timed interruptions including reference check: %d. All assertions passed.\n",injections);
}
