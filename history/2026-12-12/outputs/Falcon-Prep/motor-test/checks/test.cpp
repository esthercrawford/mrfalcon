#include "../src/main.cpp"
void wait_ms(int t){while(t--){tick++;loop();}}
void send(std::string s){Serial.q=s;while(Serial.available())loop();}
void stopped(int n){assert(pulses==n&&pins[8]&&!pins[15]&&state==idle);}
int main(){
 setup();wait_ms(6000);stopped(0);
 pins[0]=LOW;send("ARM PITCH\n");wait_ms(500);stopped(0);
 pins[0]=HIGH;send("ARM PITCH\n");wait_ms(5001);stopped(0);
 send("ARM PITCH\nSTOP\n");stopped(0);
 send("too-long-invalid-commandARM PITCH\n");stopped(0);
 send("ARM PITCH\r\n");pins[0]=LOW;wait_ms(60);pins[0]=HIGH;wait_ms(5);stopped(0);
 send("ARM PITCH\n");pins[0]=LOW;wait_ms(150);pins[0]=HIGH;wait_ms(1);stopped(2);
 send("ARM PITCH\n");pins[0]=LOW;wait_ms(150);send("STOP\n");stopped(4);
 tick=UINT32_MAX-130; pins[0]=HIGH;send("ARM PITCH\n");pins[0]=LOW;wait_ms(10000);stopped(20);
 puts("PASS boot, held button, expiry, cancel, malformed command, debounce, release, stop, rollover, pulse limit, no repeat");
}
