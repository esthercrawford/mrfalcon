#include "../src/main.cpp"
void wait_ms(unsigned t){while(t--){tick++;loop();}}
void send(std::string s){Serial.q=s;while(Serial.available())loop();}
void stopped(){assert(pins[8]&&!pins[15]&&!pins[16]&&state==idle);}
void arm(){pins[0]=HIGH;rev=fwd=0;send("ARM NOD 400\n");pins[0]=LOW;}
int main(){
 setup();wait_ms(6000);stopped();
 pins[0]=LOW;send("ARM NOD 400\n");wait_ms(500);stopped();
 pins[0]=HIGH;send("ARM NOD 400\n");wait_ms(5001);stopped();
 send("ARM NOD 96\n");stopped();
 for(int dt=1;dt<=11000;dt++)for(bool cancel:{false,true}){
   arm();wait_ms(dt);int n=pulses;
   if(cancel)send("STOP\n");else pins[0]=HIGH;
   wait_ms(2);stopped();assert(n==pulses);
 }
 tick=UINT32_MAX-130;arm();wait_ms(4750);assert(rev==400&&fwd==0);
 wait_ms(6500);stopped();assert(rev==400&&fwd==400);
 assert(Serial.output=="PITCH BOOT=1 PULSES=800 END=LIMIT IDLE");
 arm();wait_ms(200);tick+=11000;loop();stopped();
 puts("PASS 22000 release/stop cases, timeout, pause, rollover, stale command, 400 each way");
}
