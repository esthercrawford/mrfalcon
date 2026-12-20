#include "../src/control.h"
#include <cassert>
#include <cstdio>
#include <cstring>
#include <cmath>
#include <initializer_list>
int main(int argc,char**argv){
 const bool emit=argc==2&&!strcmp(argv[1],"--json");
 Falcon f;f.canAlign=true;f.level=46;
 uint32_t now=UINT32_MAX-1600;
 assert(!f.command("LOOK 1",now));
 f.chatEnabled=true;
 for(const char *invalid:{"LOOK 8","LOOK -1","LOOK 00","LOOK 1 ","LOOK ","LOOK","LOOK 1 LIGHT 44"})
  assert(!f.command(invalid,now));
 assert(f.command("QUIET",now)&&!f.command("LOOK 2",now));
 assert(f.command("RESUME",now)&&f.command("ALIGN",now)&&!f.command("LOOK 4",now));
 assert(f.command("FACE",now)&&f.command("EYESHOW",now)&&!f.command("LOOK 4",now));
 f.command("FACE",now);
 if(emit)printf("[");
 for(unsigned id=0;id<companion::Count;id++){
  if(emit)printf("%s[",id?",":"");
  char s[]="LOOK 0";s[5]+=id;
  f.tick(now,false);assert(f.command(s,now));
  for(uint32_t ms=0;ms<12000;ms+=50){
   f.tick(now+ms,false);
   if(ms%500==0)assert(f.command(s,now+ms));
   auto v=f.look(now+ms);
   assert(v==companion::image(id,ms)&&!f.moving&&!f.poking&&!f.yaw&&!f.pitch&&f.level==46);
   assert(v.lid>=0&&v.lid<=100&&v.pupil<=51&&v.pupil>=43);
   assert(hypot(v.dx,v.dy)+eyes::radius<78);
   if(id==companion::Sleep&&ms>=900)assert(v.lid==100);
   if(id==companion::Poke&&ms==1000)assert(v.dy==9);
   if(id==companion::Speak&&ms==350)assert(v.pupil==49);
   if(id==companion::Hear&&ms==500)assert(v.pupil==51);
   if(id==companion::Wonder&&ms==500)assert(v.dx==9&&v.dy==-8);
   if(ms>=6000){
    auto ref=companion::image(id,id>=1&&id<=3?ms%6000:5950);
    assert(v==ref);
   }else if(emit)printf("%s[%d,%d,%d,%d]",ms?",":"",v.dx,v.dy,v.lid,v.pupil);
  }
  f.tick(now+12999,false);assert(f.expression==id);
  f.tick(now+13000,false);assert(!f.expression&&f.look(now+13000)==companion::image(0,0));
  now+=14000;if(emit)printf("]");
 }
 if(emit)printf("]\n");
 for(const char* stop:{"QUIET","STOP","FACE"}){
  f.command("RESUME",now);assert(f.command("LOOK 3",now));
  assert(!f.command("POKE",now)&&!f.command("LEFT",now)&&!f.command("LIGHT 99",now));
  assert(f.command(stop,now)&&!f.expression);
 }
 if(!emit)puts("Conversation eye checks passed. 8 cues, 1920 samples, renewal, timeout, command isolation, interruption.");
}
