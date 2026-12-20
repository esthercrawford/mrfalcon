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
// Measure host-side SPI work only. The write-only bus cannot confirm visible scanout.
struct EyeRun{
 bool running=false;
 uint32_t started=0,pairs=0,peakPair=0,peakLeft=0,over=0;
 void update(uint32_t now){
  if(running && (f.cue!=eyes::Show||f.cueAt!=started)){
   Serial.printf("EYES1 %s %lu %lu %lu %lu\n",now-started>=eyes::showMs?"DONE":"CANCEL",
    (unsigned long)pairs,(unsigned long)peakPair,(unsigned long)peakLeft,(unsigned long)over);
   running=false;
  }
  if(!running && f.cue==eyes::Show){
   started=f.cueAt;running=true;pairs=peakPair=peakLeft=over=0;
   Serial.print("EYES1 START\n");
  }
 }
} eyeRun;
void paintEyes(const eyes::Frame &image){
 if(!f.canAlign)return;
 auto pixels=face.getBuffer();
 const uint32_t begin=micros();
 eyes::render(pixels,-1,image);
 leftEye.drawRGBBitmap(24,24,pixels,192,192);
 const uint32_t first=micros()-begin;
 eyes::render(pixels,1,image);
 rightEye.drawRGBBitmap(24,24,pixels,192,192);
 if(eyeRun.running){
  const uint32_t elapsed=micros()-begin;
  eyeRun.pairs++;
  if(first>eyeRun.peakLeft)eyeRun.peakLeft=first;
  if(elapsed>eyeRun.peakPair)eyeRun.peakPair=elapsed;
  if(elapsed>=eyes::interval*1000)eyeRun.over++;
 }
}
// Front view. Ring is a screen datum, not the nominal printed aperture.
void target(Adafruit_GC9A01A &panel,bool left){
 auto &d=face;
 if(!d.getBuffer())return;
 d.fillScreen(eyes::black);
 uint16_t ink=left?0x5EDB:0xFE47;
 d.drawCircle(96,96,68,ink);d.drawCircle(96,96,69,ink);
 d.fillRect(95,77,3,39,0xFFFF);d.fillRect(77,95,39,3,0xFFFF);
 d.fillTriangle(96,39,86,55,106,55,ink);
 d.setTextSize(3);d.setTextColor(ink);d.setCursor(88,125);d.print(left?"L":"R");
 panel.drawRGBBitmap(24,24,d.getBuffer(),192,192);
}
void report(){
 Serial.printf("FALCON2 %d %.2f %.2f %d %d %d %d %d\n",f.level,f.yaw,f.pitch,f.moving,ENABLE_LAMP,f.canAlign,f.quiet,f.align);
 if(f.chatEnabled)Serial.printf("FLOOK1 %d %u\n",int(f.availableForChat()),f.expression);
}
void setup(){
 if(ENABLE_LAMP){pinMode(lamp,OUTPUT);digitalWrite(lamp,LOW);ledcSetup(0,25000,10);ledcWrite(0,0);ledcAttachPin(lamp,0);}
 pinMode(tag,INPUT_PULLUP);Serial.begin(115200);
 f.chatEnabled=ENABLE_LCD&&!ENABLE_LAMP;
 f.canAlign=ENABLE_LCD && face.getBuffer()!=nullptr;
 if(f.canAlign){
  for(int i:{10,14,13}){pinMode(i,OUTPUT);digitalWrite(i,HIGH);}
  digitalWrite(13,LOW);delay(25);digitalWrite(13,HIGH);delay(150);
  SPI.begin(12,-1,11,-1);leftEye.begin();rightEye.begin();leftEye.fillScreen(eyes::black);rightEye.fillScreen(eyes::black);paintEyes(f.look(millis()));
 }
 report();
}
void loop(){
 static uint32_t sent=0;
 uint32_t now=millis();f.tick(now,digitalRead(tag)==LOW);
 for(int i=0;i<48&&Serial.available();i++){
  int r=parser.feed(Serial.read(),f,now);
  if(r<0)Serial.print("ERR\n");
  if(r>0)report();
 }
 if(ENABLE_LAMP)ledcWrite(0,duty10(f.level));
 static eyes::Frame previous={0,0,0,46};
 static uint32_t drawn=0;
 static bool showing=false;
 if(f.canAlign){
  eyeRun.update(now);
  if(f.align){
   if(!showing){target(leftEye,true);target(rightEye,false);showing=true;}
  }else if(showing||now-drawn>=eyes::interval){
   const auto image=f.look(now);
   if(showing||!(image==previous))paintEyes(image);
   previous=image;showing=false;drawn=now;
  }
 }
 if(now-sent>=200){sent=now;report();}
 delay(1);
}
