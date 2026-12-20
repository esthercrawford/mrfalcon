#include <Arduino.h>
#include "control.h"
#include <Adafruit_GC9A01A.h>
// Validate actual pins, power, polarity and display revisions first.
#ifndef ENABLE_LAMP
#define ENABLE_LAMP 0
#endif
#ifndef ENABLE_LCD
#define ENABLE_LCD 0
#endif
constexpr int tag=5,lamp=4;
Falcon f;Parser parser;
// Hardware SPI, independent CS, shared reset pulsed once before both panels.
Adafruit_GC9A01A leftEye(10,9,-1),rightEye(14,9,-1);
// Redraw only the visible square. One buffer is shared between displays.
GFXcanvas16 face(ENABLE_LCD?192:1,ENABLE_LCD?192:1);
void eye(Adafruit_GC9A01A &panel,int sign,bool closed){
 auto &d=face;
 if(!d.getBuffer())return;
 int x=96+sign*17+int(f.yaw*.7f),y=96+int(f.pitch*1.35f);
 d.fillScreen(0x1062);
 if(closed){d.fillRoundRect(22,92,148,8,4,0xBB88);}else{
 d.fillCircle(x,y,61,0x69A3);d.fillCircle(x,y,56,0x9B86);
 d.fillCircle(x,y-3,43,0x1082);d.fillCircle(x-18,y-26,13,0xFFDE);
 d.fillCircle(x+17,y+17,4,0xE54A);}
 panel.drawRGBBitmap(24,24,d.getBuffer(),192,192);
}
// Front view. Ring is a screen datum, not the nominal printed aperture.
void target(Adafruit_GC9A01A &panel,bool left){
 auto &d=face;
 if(!d.getBuffer())return;
 d.fillScreen(0x1062);
 uint16_t ink=left?0x5EDB:0xFE47;
 d.drawCircle(96,96,68,ink);d.drawCircle(96,96,69,ink);
 d.fillRect(95,77,3,39,0xFFFF);d.fillRect(77,95,39,3,0xFFFF);
 d.fillTriangle(96,39,86,55,106,55,ink);
 d.setTextSize(3);d.setTextColor(ink);d.setCursor(88,125);d.print(left?"L":"R");
 panel.drawRGBBitmap(24,24,d.getBuffer(),192,192);
}
void report(){
 Serial.printf("FALCON2 %d %.2f %.2f %d %d %d %d %d\n",f.level,f.yaw,f.pitch,f.moving,ENABLE_LAMP,f.canAlign,f.quiet,f.align);
}
void setup(){
 if(ENABLE_LAMP){pinMode(lamp,OUTPUT);digitalWrite(lamp,LOW);ledcSetup(0,25000,10);ledcWrite(0,0);ledcAttachPin(lamp,0);}
 pinMode(tag,INPUT_PULLUP);Serial.begin(115200);
 f.canAlign=ENABLE_LCD && face.getBuffer()!=nullptr;
 if(f.canAlign){
  for(int i:{10,14,13}){pinMode(i,OUTPUT);digitalWrite(i,HIGH);}
  digitalWrite(13,LOW);delay(25);digitalWrite(13,HIGH);delay(150);
  SPI.begin(12,-1,11,-1);leftEye.begin();rightEye.begin();leftEye.fillScreen(0x1062);rightEye.fillScreen(0x1062);eye(leftEye,-1,false);eye(rightEye,1,false);
 }
 report();
}
void loop(){
 static uint32_t sent=0,closedAt=0;static bool closed=false;
 uint32_t now=millis();f.tick(now,digitalRead(tag)==LOW);
 for(int i=0;i<48&&Serial.available();i++){
  int r=parser.feed(Serial.read(),f,now);
  if(r<0)Serial.print("ERR\n");
  if(r>0)report();
 }
 if(ENABLE_LAMP)ledcWrite(0,duty10(f.level));
 static int oldX=0,oldY=0;
 static uint32_t gazeLast=0;
 static bool showing=false;
 if(f.align){
  if(!showing){target(leftEye,true);target(rightEye,false);showing=true;closed=false;}
 }else if(showing){
  showing=false;eye(leftEye,-1,false);eye(rightEye,1,false);
 }else if(f.blink&&!closed){
  f.blink=false;closed=true;
  if(ENABLE_LCD){eye(leftEye,-1,true);eye(rightEye,1,true);}
  closedAt=millis();
 }else if(closed&&now-closedAt>=125){
  if(ENABLE_LCD){eye(leftEye,-1,false);eye(rightEye,1,false);}
  closed=false;
 }else if(ENABLE_LCD&&!closed&&!f.quiet&&now-gazeLast>=90){
  int dx=int(f.yaw*.7f),dy=int(f.pitch*1.35f);
  if(dx!=oldX||dy!=oldY){
   oldX=dx;oldY=dy;eye(leftEye,-1,false);eye(rightEye,1,false);
  }
  gazeLast=now;
 }
 if(now-sent>=200){sent=now;report();}
 delay(1);
}
