#pragma once
// Numeric study only. One call per virtual millisecond. No drivers or pins.
#include "../controller/src/control.h"
namespace sim {
enum Mode { WAIT, CHECK, VERIFIED, ARMED, PLAY, TRIP };
enum Reason { NONE, STOPPED, POWER, LINK, SENSOR, TRACK, SWITCH, CLOCK, LIMIT, TIMEOUT, RATE };
struct Input {
 bool power=true,link=true,valid=true;
 unsigned age=0;
 float y=0,p=0;
 bool yHome=true,pHome=true; // logical active, not raw continuity
};
struct Guard {
 Falcon plan;
 Mode mode=WAIT;
 Reason reason=NONE;
 uint32_t previous=0,started=0;
 int y=0,p=0,deltaY=0,deltaP=0;
 unsigned travelY=0,travelP=0;
 bool awayY=false,awayP=false;
 static constexpr float unit=360.f/(200*16*3);
 static int nearest(float x){return int(x/unit+(x>=0?.5f:-.5f));}
 static int absI(int a){return a<0?-a:a;}
 void trip(Reason r){
  if(mode!=TRIP)reason=r;
  mode=TRIP;deltaY=deltaP=0;
  plan.moving=plan.pending=plan.poking=false;
 }
 bool inputs(const Input &i){
  if(!i.power)trip(POWER);
  else if(!i.link)trip(LINK);
  else if(!i.valid||i.age>20||!__builtin_isfinite(i.y)||!__builtin_isfinite(i.p))trip(SENSOR);
  else if(fabsf(i.y)>15.25f||fabsf(i.p)>8.25f)trip(LIMIT);
  else if(fabsf(i.y-y*unit)>.25f||fabsf(i.p-p*unit)>.25f)trip(TRACK);
  else if((i.yHome&&fabsf(i.y)>.55f)||(!i.yHome&&fabsf(i.y)<.15f)||
          (i.pHome&&fabsf(i.p)>.55f)||(!i.pHome&&fabsf(i.p)<.15f))trip(SWITCH);
  return mode!=TRIP;
 }
 bool centered(const Input&i){
  if(!inputs(i))return false;
  if(!i.yHome||!i.pHome||fabsf(i.y)>.1f||fabsf(i.p)>.1f){trip(SWITCH);return false;}
  return true;
 }
 bool check(uint32_t now,const Input&i){
  if(mode!=WAIT||!centered(i))return false;
  mode=CHECK;previous=started=now;return true;
 }
 bool arm(uint32_t now,const Input&i){
  if(mode!=VERIFIED)return false;
  if(now!=previous){trip(CLOCK);return false;}
  if(!centered(i))return false;
  mode=ARMED;return true;
 }
 void pace(){
#ifndef STUDY_ORIGINAL
  // The preview starts a new segment at most once per tick.
  if(plan.moving && plan.y0!=plan.y1)
   plan.duration=static_cast<uint32_t>(ceilf(fmaxf(2000.f,2000.f*fabsf(plan.y1-plan.y0)/15.f)));
  else if(plan.moving && !plan.poking)
   plan.duration=static_cast<uint32_t>(ceilf(fmaxf(1000.f,100.f*fabsf(plan.p1-plan.p0))));
#endif
 }
 bool play(int k,uint32_t now,const Input&i){
  static const char *const names[]={"POKE","LEFT","RIGHT","CENTER","READ","DOWN","UP","LISTEN","THINK"};
  if(mode!=ARMED||k<0||k>=9)return false;
  if(now!=previous){trip(CLOCK);return false;}
  if(!inputs(i)||!plan.command(names[k],now))return false;
  pace();started=now;mode=PLAY;return true;
 }
 // A deliberate reference proof from a known fixture position, never a blind seek.
 static float excursion(unsigned t,unsigned leg){
  if(t>=2*leg+100)return 0;
  float u=(t<leg?t:(t<leg+100?leg:2*leg+100-t))/float(leg);
  return 1.5f*u*u*u*(10+u*(-15+6*u));
 }
 void tick(uint32_t now,const Input&i){
  deltaY=deltaP=0;
  if(mode==TRIP||mode==WAIT)return;
  if(now-previous!=1){trip(CLOCK);return;}
  previous=now;
  if(!inputs(i))return;
  unsigned t=now-started;
  float a=0,b=0;
  if(mode==CHECK){
   if(t>5600){trip(TIMEOUT);return;}
   if(t<=3300){
    a=excursion(t,1600);
    if(t>=1600&&t<=1700&&!i.yHome)awayY=true;
   }else{
    if(!awayY){trip(SWITCH);return;}
    if(t>=3400)b=excursion(t-3400,1000);
    if(t>=4400&&t<=4500&&!i.pHome)awayP=true;
   }
   if(t==5600){
    if(!awayP||!awayY){trip(SWITCH);return;}
    if(!centered(i))return;
    mode=VERIFIED;
   }
  }else if(mode==PLAY){
   if(t>6000){trip(TIMEOUT);return;}
   bool queued=plan.pending;plan.tick(now,false);if(queued&&!plan.pending)pace();a=plan.yaw;b=plan.pitch;
   if(!plan.moving)mode=ARMED;
  }else return;
  if(!__builtin_isfinite(a)||!__builtin_isfinite(b)||fabsf(a)>15.0001f||fabsf(b)>8.0001f){
   trip(LIMIT);return;
  }
  int ny=nearest(a),np=nearest(b);
  if(absI(ny)>400||absI(np)>213){trip(LIMIT);return;}
  int dy=ny-y,dp=np-p;
  if(absI(dy)+absI(dp)>1){trip(RATE);return;}
  y=ny;p=np;deltaY=dy;deltaP=dp;
  travelY+=absI(dy);travelP+=absI(dp);
 }
};
}
