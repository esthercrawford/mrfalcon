// Optional --raw emits 320 stereo pairs of 192 x 192 native RGB565 images, left first.
#include "../src/control.h"
#include <cassert>
#include <cstdio>
#include <cstring>
#include <algorithm>
int main(int argc,char**argv){
 const bool raw=argc==2&&!strcmp(argv[1],"--raw");
 const uint32_t t0=UINT32_MAX-900;
 Falcon f; f.level=37;
 assert(!f.command("EYESHOW",0)&&!f.command("EYEIDLE",0));
 f.canAlign=true;
 assert(f.command("EYESHOW",t0));
 assert(!f.command("ALIGN",t0)&&!f.command("LEFT",t0)&&!f.command("BLINK",t0));
 int different=0,open=0,closed=0,partial=0;
 eyes::Frame prev={0,0,0,46};
 uint16_t pixels[192*192];
 for(uint32_t t=0;t<eyes::showMs;t+=eyes::interval){
  f.tick(t0+t,false);auto img=f.look(t0+t);
  assert(!f.moving&&!f.poking&&f.level==37&&f.yaw==0&&f.pitch==0);
  assert(img==eyes::animation(eyes::Show,t));
  assert(img.lid>=0&&img.lid<=100&&abs(img.dx)<=10&&abs(img.dy)<=9);
  if(!(img==prev))different++;
  prev=img;
  if(img.lid==100)closed++;else if(img.lid)partial++;else open++;
  for(int side:{-1,1}){
   eyes::render(pixels,side,img);
   if(raw)assert(fwrite(pixels,sizeof(pixels),1,stdout)==1);
   int glints=0,painted=0;
   for(int y=0;y<192;y++)for(int x=0;x<192;x++){
    auto c=pixels[y*192+x];if(c==eyes::black)continue;
    painted++;
    assert(x>0&&y>0&&x<191&&y<191);
    // Frontal projection through nominal 21.6 mm circular opening at 20 deg.
    double mm=1.28*25.4/240, u=(x-96)*mm*.93969262-side*2.1,v=(y-96)*mm;
    assert(u*u+v*v<10.8*10.8);
    if(c==eyes::rgb(255,250,233))glints++;
   }
   if(!img.lid)assert(glints>400&&painted>12000);
   if(img.lid==100)assert(glints==0&&painted>500&&painted<1000);
  }
 }
 f.tick(t0+16000,false);assert(f.cue==eyes::Normal&&f.look(t0+16000)==eyes::animation(eyes::Normal,0));
 assert(partial>20&&closed>=20&&open>=200);
 if(!raw)printf("320 pairs, %d updates, %d open / %d partial / %d closed. Buffer and nominal front aperture checks passed.\n",different,open,partial,closed);
 for(auto c:{"STOP","QUIET","FACE"}){
  Falcon g;g.canAlign=true;assert(g.command("EYESHOW",t0));g.tick(t0+13400,false);
  assert(g.look(t0+13400).lid==100);assert(g.command(c,t0+13400));
  assert(!g.look(t0+13401).lid&&g.cue==eyes::Normal);
 }
 f.yaw=-15;f.pitch=8;
 assert(f.command("EYEIDLE",t0));assert(f.look(t0+5299).lid==0);
 f.look(t0+5300);assert(f.look(t0+5450).lid==100);assert(f.look(t0+5700).lid==0);
 assert(f.command("FACE",t0+5800)&&!f.idleEyes);
 assert(f.command("BLINK",t0)&&f.look(t0).lid==0);
 assert(f.look(t0+100).lid>0&&f.look(t0+150).lid==100&&f.look(t0+390).lid==0);
 for(int a=-15;a<=15;a++)for(int b=-8;b<=8;b++)for(auto cue:{eyes::Listen,eyes::Think,eyes::Normal}){
  auto q=eyes::animation(cue,1000,a,b);
  for(int s:{-1,1}){
   double mm=1.28*25.4/240,u=(s*17+q.dx)*mm*.93969262-s*2.1,v=q.dy*mm;
   assert(sqrt(u*u+v*v)+63*mm<10.8);
  }
 }
}
