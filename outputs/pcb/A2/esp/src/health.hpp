#pragma once
// Cooperative foreground task only. Repeated health confirmation is required.
// Call at least every 5ms from a nonblocking control loop. No free-running timer.
struct Health {
 uint32_t then=0;
 bool level=false,blocked=true;
 void begin(){digitalWrite(17,LOW);pinMode(17,OUTPUT);digitalWrite(17,LOW);blocked=true;level=false;}
 void qualify(uint32_t now){then=now;blocked=false;level=false;digitalWrite(17,LOW);}
 void service(uint32_t now,bool healthy){
  if(!healthy||blocked||now-then>20){
   digitalWrite(8,HIGH);digitalWrite(21,HIGH);digitalWrite(17,LOW);
   blocked=true;level=false;return;
  }
  if(now-then>=10){level=!level;digitalWrite(17,level);then=now;}
 }
};
