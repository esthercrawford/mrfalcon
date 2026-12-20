// Standalone AS5600 probe. One sensor only. No actuator, flash writes or USB commands.
#include <Arduino.h>
#include <Wire.h>
#include "probe.h"
static bool ready=false;
static constexpr int dataPin=21,clockPin=47;
void setup(){
 Serial.begin(115200);
 ready=Wire.begin(dataPin,clockPin,100000);
 if(ready)Wire.setTimeOut(15);
}
void loop(){
 static uint32_t last=0,sequence=0;
 uint32_t now=millis();
 if(now-last<50){delay(1);return;}
 last=now;
 auto r=ready?probe::sample(Wire):probe::Reading{"INIT",-1,-1};
 Serial.printf("FENC1,%lu,%lu,%s,%d,%d\n",(unsigned long)sequence++,(unsigned long)now,r.state,r.raw,r.status);
}
