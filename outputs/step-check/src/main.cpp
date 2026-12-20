#include <Arduino.h>
#include <driver/gpio.h>
// USB-only, bench output off. Keep active-low enable inactive.
void setup(){
 gpio_set_level(GPIO_NUM_8,1);
 pinMode(8,OUTPUT); digitalWrite(8,HIGH);
 pinMode(16,OUTPUT); digitalWrite(16,LOW);
 pinMode(15,OUTPUT); digitalWrite(15,LOW);
 Serial.begin(115200);
}
void loop(){
 bool high=(millis()/4000)%2;
 digitalWrite(15,high?HIGH:LOW);
 Serial.println(high?"STEP HIGH EN OFF":"STEP LOW EN OFF");
 delay(250);
}
