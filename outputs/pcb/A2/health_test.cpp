#include <cstdint>
#include <cassert>
#include <cstdio>
bool gpio[32];
constexpr int LOW=0,HIGH=1,OUTPUT=1;
void digitalWrite(int pin,int level){gpio[pin]=level;}
void pinMode(int,int){}
#include "esp/src/health.hpp"
int main(){
 Health h; h.begin();h.service(50,true);assert(h.blocked&&!gpio[17]);
 h.qualify(100);
 for(int t=100;t<200;t++){
  h.service(t,true);assert(gpio[17]==bool((t-100)/10%2));
 }
 h.service(200,false);assert(h.blocked&&gpio[8]&&gpio[21]&&!gpio[17]);
 h.service(210,true);assert(h.blocked);
 h.qualify(220);h.service(241,true);assert(h.blocked&&!gpio[17]);
 h.qualify(0xfffffffbu);h.service(5,true);assert(gpio[17]);
 puts("PASS heartbeat mock GPIO, explicit qualification, health loss, late call, clock wrap");
}
