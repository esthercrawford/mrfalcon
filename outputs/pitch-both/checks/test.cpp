#include "../src/main.cpp"
void wait_ms(unsigned t){while(t--){tick++;loop();}}
void send(std::string s){Serial.q=s;while(Serial.available())loop();}
void stopped(int a,int b){assert(rev==a&&fwd==b&&pins[8]&&!pins[15]&&!pins[16]&&state==idle);}
void arm(){pins[0]=HIGH;rev=fwd=0;send("ARM BOTH 640\n");pins[0]=LOW;}
int main(){
 setup();wait_ms(6000);stopped(0,0);
 pins[0]=LOW;send("ARM BOTH 640\n");wait_ms(500);stopped(0,0);
 pins[0]=HIGH;send("ARM BOTH 640\n");wait_ms(5001);stopped(0,0);
 send("ARM PITCH 1600\n");stopped(0,0);
 arm();wait_ms(60);pins[0]=HIGH;wait_ms(1);stopped(0,0);
 for(int dt:{150,4200,5000,9000}){
  for(bool cancel:{false,true}){
   arm();wait_ms(dt);
   if(cancel)send("STOP\n");else pins[0]=HIGH;
   wait_ms(12000);
   stopped(dt==150?11:640,dt==5000?47:dt==9000?640:0);
  }
 }
 tick=UINT32_MAX-130;arm();wait_ms(11000);stopped(640,640);
 assert(Serial.output=="PITCH BOOT=1 PULSES=1280 END=LIMIT IDLE");
 arm();wait_ms(200);tick+=11000;loop();stopped(19,0);
 puts("PASS both directions, pause, release, cancel, timeout, rollover, no repeat");
}
