#include <Arduino.h>
#include <driver/gpio.h>
// USB only. Keep driver disabled. Reproduce the original 6 ms STEP interval.
void setup(){
 gpio_set_level(GPIO_NUM_8,1);
 pinMode(8,OUTPUT); digitalWrite(8,HIGH);
 pinMode(16,OUTPUT); digitalWrite(16,LOW);
 pinMode(15,OUTPUT); digitalWrite(15,LOW);
 Serial.begin(115200);
}
void loop(){
 static uint32_t last=0,report=0,count=0;
 uint32_t now=millis();
 if(now-last>=6){
   last=now;
   digitalWrite(15,HIGH);delayMicroseconds(5);digitalWrite(15,LOW);
   ++count;
 }
 if(now-report>=3000){
   Serial.printf("EN OFF STEP %lu in %lu ms\n",(unsigned long)count,(unsigned long)(now-report));
   count=0; report=now;
 }
}
