#include "../src/main.cpp"
void wait_ms(unsigned t){while(t--){tick++;loop();}}
void send(std::string s){Serial.q=s;while(Serial.available())loop();}
void stopped(int a,int b){assert(rev==a&&fwd==b&&pins[8]&&!pins[15]&&!pins[16]&&state==idle);}
void arm(){pins[0]=HIGH;rev=fwd=0;send("ARM FAST 640\n");pins[0]=LOW;}
int main(){
 setup();wait_ms(6000);stopped(0,0);
 pins[0]=LOW;send("ARM FAST 640\n");wait_ms(500);stopped(0,0);
 pins[0]=HIGH;send("ARM FAST 640\n");wait_ms(5001);stopped(0,0);
 send("ARM PITCH 1600\n");stopped(0,0);
 arm();wait_ms(60);pins[0]=HIGH;wait_ms(1);stopped(0,0);
 for(int dt:{200,3900,5500,8000}){
  for(bool cancel:{false,true}){
   arm();wait_ms(dt); int r=rev,f=fwd; assert((dt==200 && r>0 && r<640 && !f)||(dt==3900 && r==640 && !f)||(dt==5500 && r==640 && f>0 && f<640)||(dt==8000 && r==640 && f==640));
   if(cancel)send("STOP\n");else pins[0]=HIGH;
   wait_ms(12000);
   stopped(r,f);
  }
 }
 tick=UINT32_MAX-130;arm();wait_ms(11000);stopped(640,640);
 assert(Serial.output=="PITCH BOOT=1 PULSES=1280 END=LIMIT IDLE");
 arm();wait_ms(200);int r=rev;tick+=11000;loop();stopped(r,0);
 puts("PASS both directions, pause, release, cancel, timeout, rollover, no repeat");
}
