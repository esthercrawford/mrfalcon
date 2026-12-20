#pragma once
#include <stdint.h>
#include <string>
#include <cassert>
#include <cstdio>
constexpr int LOW=0,HIGH=1,OUTPUT=2,INPUT_PULLUP=3;
bool diagnosticOnly=false;
int pins[17]={HIGH}, pulses=0;
uint32_t tick=0, endFirst=0; int rev=0,fwd=0;
uint32_t millis(){return tick;}
int digitalRead(int pin){return pins[pin];}
void digitalWrite(int pin,int value){
 assert(pin==8||pin==15||pin==16);
 if(pin==15 && value){assert(pins[8]==int(diagnosticOnly)&&!pins[0]);if(pins[16]){++rev;endFirst=tick;}else{if(!fwd)assert(tick-endFirst>=460);++fwd;}++pulses;}
 if(diagnosticOnly && pin==8) assert(value==HIGH);
 pins[pin]=value;
}
void pinMode(int pin,int){if(pin==8)assert(pins[8]);}
void delayMicroseconds(int us){assert(us>=5);}
struct Port {
 std::string q;
 void begin(int b){assert(b==115200);}
 bool available(){return !q.empty();}
 int read(){int c=q.front();q.erase(0,1);return c;}
 std::string output;
 void println(const char* s){assert(pins[8]);output=s;}
} Serial;
