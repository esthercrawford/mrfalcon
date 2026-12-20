#pragma once
// Run on the isolated spare with only the sensor connected. No register writes.
static int idlePair(uint8_t mode){
 pinMode(dataPin,mode);
 pinMode(clockPin,mode);
 delay(5);
 return 10*digitalRead(dataPin)+digitalRead(clockPin);
}
static int addressOnly(int data,int clock){
 if(!Wire.begin(data,clock,25000))return -1;
 Wire.setTimeOut(15);
 Wire.beginTransmission(probe::address);
 return Wire.endTransmission(true);
}
static void diagnose(){
 if(ready)Wire.end();
 int down=idlePair(INPUT_PULLDOWN);
 int up=idlePair(INPUT_PULLUP);
 int ack=addressOnly(dataPin,clockPin);
 int reversed=-2;
 ready=ack>=0;
 if(ack!=0 && up==11){
  if(ready)Wire.end();
  reversed=addressOnly(clockPin,dataPin);
  if(reversed>=0)Wire.end();
  ready=addressOnly(dataPin,clockPin)>=0;
 }
 Serial.printf("DIAG SDA8/SCL9 down=%02d up=%02d address36=%d swapped=%d\n",down,up,ack,reversed);
}
