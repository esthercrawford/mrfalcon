#include <Arduino.h>
#include <driver/gpio.h>
// USB-only diagnostic. No STEP pulses. One bounded window per serial request.
bool testing=false;
uint32_t began;
void setup(){
 gpio_set_level(GPIO_NUM_8,1);
 pinMode(8,OUTPUT); digitalWrite(8,HIGH);
 pinMode(16,OUTPUT); digitalWrite(16,LOW);
 pinMode(15,OUTPUT); digitalWrite(15,LOW);
 Serial.begin(115200);
}
void loop(){
 if(Serial.available()){
   int ch=Serial.read();
   testing=(!testing && ch=='?');
   began=millis();
 }
 uint32_t elapsed=millis()-began;
 if(elapsed>=120000) testing=false;
 bool low=testing && (elapsed/4000)%2;
 digitalWrite(8,low?LOW:HIGH);
 Serial.println(!testing?"IDLE EN HIGH":low?"CHECK EN LOW":"CHECK EN HIGH");
 delay(100);
}
