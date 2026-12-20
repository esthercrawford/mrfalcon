#pragma once
#include "interlock.hpp"
struct Inputs{
 unsigned vp,vy,pr,yr,reset,ref;
 bool safe,arm,window,run,live; unsigned off;
};
struct Supervisor{
 Interlock m;
 unsigned hold=50,settle=0;
 bool start=false,go=false,allow=false;
 static bool in(unsigned v,unsigned a,unsigned b){return v>=a&&v<=b;}
 static Interlock::Feedback feedback(unsigned a,unsigned b,bool ok){
  if(!in(a,59,865)||!in(b,59,865))return Interlock::Invalid;
  if(a<=92&&b<=92&&!ok)return Interlock::Discharged;
  if(a>=620&&b>=620&&ok&&a<=b+22&&b<=a+22)return Interlock::On;
  return Interlock::Ramp;
 }
 void trip(){m.go(Interlock::Locked);hold=50;settle=0;start=go=allow=false;}
 void tick(Inputs i){
  start=go=false;
  if(hold){--hold;allow=false;return;}
  allow=true;
  auto old=m.state;
  bool down=in(i.reset,120,205),up=in(i.reset,470,555);
  bool coherent=i.run==m.motor_power()&&i.live==m.closes_w5();
  bool contact=i.live?(settle>0||i.off<50):in(i.off,490,720);
  if(settle)--settle;
  bool good=contact&&i.safe&&in(i.ref,488,537)&&coherent&&(down||up);
  auto f=feedback(i.vp,i.vy,i.window);
  auto s=m.step(good,i.arm,down,in(i.pr,520,760),in(i.yr,520,760),f);
  if(!coherent||(s==Interlock::Locked&&old!=Interlock::Locked)){trip();return;}
  start=s==Interlock::Starting&&old==Interlock::Pressed;
  go=s==Interlock::Live&&old==Interlock::Starting;
  if(go)settle=5;
 }
};
