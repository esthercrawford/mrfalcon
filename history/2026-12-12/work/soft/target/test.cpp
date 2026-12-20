#include "src/control.h"
#include <cassert>
#include <string>
int main(){
 Falcon f;Parser p;
 auto send=[&](std::string s,uint32_t t=0){int r=0;for(char c:s+"\n")r=p.feed(c,f,t);return r;};
 f.tick(0,true); f.tick(900,true);f.tick(901,false);f.tick(950,false);assert(!f.level&&!f.inhibit);
 auto tap=[&](unsigned t){f.tick(t,true);f.tick(t+31,true);f.tick(t+65,false);f.tick(t+99,false);};
 tap(1000);assert(f.level==55);tap(1200);assert(!f.level);
 f.tick(1400,true);for(int i=1431;i<5500;i++)f.tick(i,true);assert(f.level==100);
 assert(send("LIGHT 1")<0);f.tick(5500,false);f.tick(5531,false);assert(f.direction==-1);
 f.tick(6000,true);for(int i=6031;i<10000;i++)f.tick(i,true);assert(f.level==3);
 assert(send("STOP",10000)>0);f.tick(11000,true);assert(!f.level);f.tick(11001,false);f.tick(11050,false);
 for(auto s:{"","LIGHT ","LIGHT -1","LIGHT 101","LIGHT 1000","LIGHT 55.0","LIGHT 2\r","RIGHT ","MOVE","light 1"})assert(send(s)<0);
 assert(send(std::string(60,'x')+"LEFT")<0&&send(std::string("LEFT\0",5))<0&&!f.moving);
 for(int n=0;n<=100;n++)assert(send("LIGHT "+std::to_string(n))>0&&f.level==n);
 assert(send("BLINK")>0&&f.blink&&send("STATUS")>0);
 uint32_t t=UINT32_MAX-800;
 for(auto s:{"LEFT","RIGHT","UP","READ","CENTER"}){
 assert(send(s,t)>0&&send("UP",t)<0);
 for(unsigned j=0;j<=4000;j++){f.tick(t+j,false);assert(fabs(f.yaw)<15.001&&f.pitch>=-8.001&&f.pitch<=8.001);}
 assert(!f.moving&&f.yaw==f.y1&&f.pitch==f.p1);t+=4500;
 }
 t=UINT32_MAX-310;
 assert(send("POKE",t)>0);
 for(unsigned j=0;j<=5260;j++){
   f.tick(t+j,false);assert(f.pitch>=-4.001&&f.pitch<=8.001&&f.yaw==0);
   if(j==1000)assert(f.pitch==8);
   if(j==2000)assert(f.pitch==-4);
   if(j==3105)assert(f.pitch==6);
   if(j==4105)assert(f.pitch==-3);
 }
 assert(!f.moving&&!f.poking&&f.pitch==0);
 t+=6000;assert(send("POKE",t)>0);f.tick(t+400,false);assert(send("STOP",t+400)>0);
 float frozen=f.pitch;f.tick(t+5000,false);assert(f.pitch==frozen&&!f.poking&&send("POKE",t+5000)<0);
 t+=6000;assert(send("LEFT",t)>0);f.tick(t+1000,false);f.tick(t+1800,false);assert(f.yaw==-7.5);
 assert(send("STOP",t+1800)>0);f.tick(t+6000,false);assert(!f.level&&!f.moving&&!f.blink&&f.yaw==-7.5);
 assert(send("QUIET",t+6001)>0&&send("POKE",t+6001)<0&&send("RIGHT",t+6001)<0);
 assert(send("LIGHT 37",t+6001)>0&&send("RESUME",t+6010)>0&&!f.moving);
 t+=7000;
 for(auto s:{"READ","UP","DOWN","LISTEN","THINK","LEFT","RIGHT","CENTER"}){
  assert(send(s,t)>0);
  for(unsigned j=0;j<=4100;j++){
   float y=f.yaw,pitch=f.pitch;f.tick(t+j,false);
   assert(fabsf(f.yaw-y)<.0177f&&fabsf(f.pitch-pitch)<.0227f);
   assert(f.yaw==y||f.pitch==pitch);
   assert(fabsf(f.yaw)<=15.001&&fabsf(f.pitch)<=8.001);
  }
  assert(!f.moving&&!f.pending);
  if(!strcmp(s,"READ"))assert(f.pitch==-8);
  t+=4200;
 }
 assert(send("DOWN",t)>0);f.tick(t+1100,false);assert(send("LEFT",t+1101)>0&&f.pending);
 assert(send("STOP",t+1110)>0&&!f.pending);f.tick(t+9000,false);assert(!f.moving&&f.yaw==0);
 puts("Controller checks passed");
}
