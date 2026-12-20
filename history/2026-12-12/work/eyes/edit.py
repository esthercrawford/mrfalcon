from pathlib import Path
d=Path('work/eyes')
dest=Path('outputs/Falcon-Prep/controller')
s=(d/'control.h').read_text().replace('#include <stdint.h>', '#include <stdint.h>\n#include "eyes.h"')
s=s.replace(' bool align=', ''' eyes::Cue cue=eyes::Normal;
 uint32_t cueAt=0,blinkAt=0,idleAt=0;
 bool blinking=false,idleEyes=false;
 void cancelEyes(){
  cue=eyes::Normal;blink=blinking=idleEyes=false;
 }
 eyes::Frame look(uint32_t now){
  if(quiet||align)return eyes::animation(eyes::Normal,0,yaw,pitch);
  if(blink||(idleEyes&&!blinking&&!moving&&cue==eyes::Normal&&now-idleAt>=5300)){
   blink=false;blinking=true;blinkAt=idleAt=now;
  }
  eyes::Frame result=eyes::animation(cue,now-cueAt,yaw,pitch,poking);
  if(blinking){
   if(now-blinkAt>=380)blinking=false;
   else result.lid=eyes::roundInt(100*eyes::blink(now-blinkAt,0));
  }
  return result;
 }
 bool align=''')
s=s.replace('  if(align && now-alignStart', '''  if(cue!=eyes::Normal && now-cueAt>=(cue==eyes::Show?eyes::showMs:3000)){
   cue=eyes::Normal;idleAt=now;
  }
  if(align && now-alignStart''')
s=s.replace('if(!strcmp(s,"STOP")){','if(!strcmp(s,"STOP")){cancelEyes();').replace('if(!strcmp(s,"QUIET")){','if(!strcmp(s,"QUIET")){cancelEyes();')
s=s.replace('if(!strcmp(s,"BLINK")&&!quiet&&!align)','if(!strcmp(s,"BLINK")&&!quiet&&!align&&cue!=eyes::Show)')
s=s.replace('if(!strcmp(s,"FACE")){align=false;return true;}','''if(!strcmp(s,"FACE")){align=false;cancelEyes();return true;}''')
s=s.replace('  if(!strcmp(s,"ALIGN")&&canAlign){','''  if(cue==eyes::Show)return false;
  if(!strcmp(s,"EYESHOW")&&canAlign){
   cancelEyes();cue=eyes::Show;cueAt=now;return true;
  }
  if(!strcmp(s,"EYEIDLE")&&canAlign){
   cancelEyes();idleEyes=true;idleAt=now;return true;
  }
  if(!strcmp(s,"ALIGN")&&canAlign){
   cancelEyes();''')
s=s.replace('   poking=true;segment(0,now);','   cue=eyes::Normal;poking=true;segment(0,now);')
s=s.replace('  else return false;\n  return true;', '''  else return false;
  cueAt=idleAt=now;
  cue=!strcmp(s,"LISTEN")?eyes::Listen:!strcmp(s,"THINK")?eyes::Think:eyes::Normal;
  return true;''')
(dest/'src/control.h').write_text(s)
s=(d/'main.cpp').read_text()
s=s[:s.index('void eye(')]+'''void paintEyes(const eyes::Frame &image){
 if(!f.canAlign)return;
 auto pixels=face.getBuffer();
 eyes::render(pixels,-1,image);
 leftEye.drawRGBBitmap(24,24,pixels,192,192);
 eyes::render(pixels,1,image);
 rightEye.drawRGBBitmap(24,24,pixels,192,192);
}
'''+s[s.index('// Front view.'):]
s=s.replace('eye(leftEye,-1,false);eye(rightEye,1,false);','paintEyes(f.look(millis()));')
s=s.replace('static uint32_t sent=0,closedAt=0;static bool closed=false;', 'static uint32_t sent=0;')
s=s[:s.index(' static int oldX')]+''' static eyes::Frame previous={0,0,0,46};
 static uint32_t drawn=0;
 static bool showing=false;
 if(f.canAlign){
  if(f.align){
   if(!showing){target(leftEye,true);target(rightEye,false);showing=true;}
  }else if(showing||now-drawn>=eyes::interval){
   const auto image=f.look(now);
   if(showing||!(image==previous))paintEyes(image);
   previous=image;showing=false;drawn=now;
  }
 }
'''+s[s.index(' if(now-sent'):]
(dest/'src/main.cpp').write_text(s)
f=dest/'rehearsal/Adafruit_GC9A01A.h'
s=f.read_text().replace('uint16_t pixel=0;', 'uint16_t pixel[192*192]={};').replace('return &pixel;', 'return pixel;').replace('labels+=text;', 'labels+=text;if(pin==14)text.clear();')
f.write_text(s)
