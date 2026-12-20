#include "../src/main.cpp"
void wait_ms(int t){while(t--){tick++;loop();}}
void send(std::string s){Serial.q=s;while(Serial.available())loop();}
void stopped(int n){assert(pulses==n&&pins[8]&&!pins[15]&&state==idle);}
int main(){
 setup();wait_ms(6000);stopped(0);
 pins[0]=LOW;send("ARM PITCH 160\n");wait_ms(500);stopped(0);
 pins[0]=HIGH;send("ARM PITCH 160\n");wait_ms(5001);stopped(0);
 send("ARM PITCH 160\nSTOP\n");stopped(0);
 send("too-long-invalid-commandARM PITCH 160\n");stopped(0);
 send("ARM PITCH 160\r\n");pins[0]=LOW;wait_ms(60);pins[0]=HIGH;wait_ms(5);stopped(0);
 send("ARM PITCH 160\n");pins[0]=LOW;wait_ms(150);pins[0]=HIGH;wait_ms(1);stopped(2);
 send("ARM PITCH 160\n");pins[0]=LOW;wait_ms(150);send("STOP\n");stopped(4);
 pins[0]=HIGH;send("ARM PITCH\n");pins[0]=LOW;wait_ms(6000);stopped(4);
 pins[0]=HIGH;send("ARM PITCH 160\n");wait_ms(4500);pins[0]=LOW;wait_ms(6000);stopped(164); pulses=4;
 tick=UINT32_MAX-130; pins[0]=HIGH;send("ARM PITCH 160\n");pins[0]=LOW;wait_ms(10000);stopped(164);
 assert(Serial.output=="PITCH BOOT=1 PULSES=160 END=LIMIT IDLE");
 diagnosticOnly=true; pins[0]=HIGH;send("CHECK BOOT\n");wait_ms(5100);
 assert(Serial.output=="CHECK BOOT=0 PULSES=0 END=EXPIRED IDLE");
 send("CHECK BOOT\n");pins[0]=LOW;wait_ms(150);pins[0]=HIGH;wait_ms(1);
 assert(Serial.output=="CHECK BOOT=1 PULSES=2 END=RELEASE IDLE");
 send("CHECK BOOT\n");pins[0]=LOW;wait_ms(6000);stopped(326);
 assert(Serial.output=="CHECK BOOT=1 PULSES=160 END=LIMIT IDLE");
 puts("PASS disabled diagnostic, timeout, partial and complete reports");
 puts("PASS boot, held button, expiry, cancel, malformed command, debounce, release, stop, rollover, pulse limit, no repeat");
}
