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
void eye(Adafruit_GC9A01A &d,int sign,bool closed){
 int x=120+sign*17;
 d.fillScreen(0x1062);
 if(closed){d.fillRoundRect(46,116,148,8,4,0xBB88);return;}
 d.fillCircle(x,120,67,0x69A3);d.fillCircle(x,120,61,0x9B86);
 d.fillCircle(x,117,48,0x1082);d.fillCircle(x-21,90,13,0xFFDE);
 d.fillCircle(x+19,139,4,0xE54A);
}
void report(){
 Serial.printf("FALCON1 %d %.2f %.2f %d %d %d\n",f.level,f.yaw,f.pitch,f.moving,ENABLE_LAMP,ENABLE_LCD);
}
void setup(){
 if(ENABLE_LAMP){pinMode(lamp,OUTPUT);digitalWrite(lamp,LOW);ledcSetup(0,25000,10);ledcWrite(0,0);ledcAttachPin(lamp,0);}
 pinMode(tag,INPUT_PULLUP);Serial.begin(115200);
 if(ENABLE_LCD){
  for(int i:{10,14,13}){pinMode(i,OUTPUT);digitalWrite(i,HIGH);}
  digitalWrite(13,LOW);delay(25);digitalWrite(13,HIGH);delay(150);
  SPI.begin(12,-1,11,-1);leftEye.begin();rightEye.begin();eye(leftEye,-1,false);eye(rightEye,1,false);
 }
 report();
}
void loop(){
 static uint32_t sent=0,closedAt=0;static bool closed=false;
 uint32_t now=millis();f.tick(now,digitalRead(tag)==LOW);
 for(int i=0;i<48&&Serial.available();i++){
  int r=parser.feed(Serial.read(),f,now);
  if(r<0)Serial.println("ERR");
  if(r>0)report();
 }
 if(ENABLE_LAMP)ledcWrite(0,(f.level*f.level*1023UL+5000)/10000);
 if(f.blink&&!closed){
  f.blink=false;closed=true;
  if(ENABLE_LCD){eye(leftEye,-1,true);eye(rightEye,1,true);}
  closedAt=millis();
 }else if(closed&&now-closedAt>=125){
  if(ENABLE_LCD){eye(leftEye,-1,false);eye(rightEye,1,false);}
  closed=false;
 }
 if(now-sent>=200){sent=now;report();}
 delay(1);
}
