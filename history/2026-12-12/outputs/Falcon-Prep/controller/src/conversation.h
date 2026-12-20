#pragma once
#include "eyes.h"
// Screen-only expressions. The laptop sends a fixed numeric cue, never prose.
namespace companion {
enum Expression { Rest, Hear, Wonder, Speak, Poke, Sleep, Wake, Curious, Count };
constexpr unsigned lease=1500;
inline eyes::Frame image(unsigned id,uint32_t elapsed){
 const uint32_t cycle=elapsed%6000;
 float x=0,y=0,p=46,lid=0;
 using eyes::ease;using eyes::pulse;
 switch(id){
 case Hear:{
  float up=pulse(cycle,0,320,5200,800);
  y=-6*up+2*pulse(cycle,1900,460,3050,550);
  p+=5*up;lid=eyes::blink(cycle,4650);break;
 }
 case Wonder:{
  float away=pulse(cycle,0,460,5080,920);
  x=9*away-6*pulse(cycle,2050,650,3900,680);
  y=-8*away;p-=3*away;lid=eyes::blink(cycle,3060);break;
 }
 case Speak:{
  float accent=pulse(cycle,0,300,600,480)+pulse(cycle,1850,380,2470,640)
   +pulse(cycle,3900,460,4640,550);
  p+=3*accent;y=-3*accent;x=-3*pulse(cycle,1500,460,2620,530);
  lid=eyes::blink(cycle,3440);break;
 }
 case Poke:
  if(elapsed<5260)return eyes::animation(eyes::Show,6000+elapsed);
  break;
 case Sleep:lid=ease(elapsed,20,870);break;
 case Wake:lid=1-ease(elapsed,0,680)+eyes::blink(elapsed,960);
  p+=4*pulse(elapsed,120,420,960,570);break;
 case Curious:
  x=-6*pulse(elapsed,0,520,2170,620);
  y=-5*pulse(elapsed,0,420,2050,680);
  p+=5*pulse(elapsed,0,500,2300,620);break;
 default:break;
 }
 return {eyes::roundInt(x),eyes::roundInt(y),eyes::bound(eyes::roundInt(lid*100),0,100),eyes::roundInt(p)};
}
}
