// Standalone AS5600 probe. One sensor only. No actuator, flash writes or USB commands.
#include <Arduino.h>
#include <Wire.h>
#include "probe.h"
static bool ready=false;
#ifdef SENSOR_BREADBOARD
static constexpr int dataPin=8,clockPin=9;
#else
static constexpr int dataPin=21,clockPin=47;
#endif
#ifdef SENSOR_DIAGNOSTIC
#include "diagnostic.h"
#endif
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
#ifdef SENSOR_DIAGNOSTIC
 static unsigned failures=0;
 if(!strcmp(r.state,"BUS")||!ready){if(++failures>=20){diagnose(); failures=0;}}else failures=0;
#endif
 Serial.printf("FENC1,%lu,%lu,%s,%d,%d\n",(unsigned long)sequence++,(unsigned long)now,r.state,r.raw,r.status);
}
