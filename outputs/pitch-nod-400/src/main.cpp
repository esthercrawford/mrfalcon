// Mr Falcon: one bounded, free pulley pitch-axis test. UART0, 115200 baud.
#include <Arduino.h>
#include <driver/gpio.h>
#include <cstring>
#include <cstdio>
namespace {
constexpr int en=8, step=15, dir=16, button=0;
constexpr unsigned leg=400, limit=2*leg;
// Sample a quintic easing curve at the half-step crossings of a 4.5 s stroke.
// Wait the complete interval after each pulse. Never catch up with a burst.
constexpr unsigned intervals[leg]={231,107,65,51,42,37,32,30,28,25,24,23,21,21,19,19,18,18,17,16,16,16,15,14,15,14,13,14,13,13,13,12,12,12,12,12,11,12,11,11,11,10,11,11,10,10,10,10,10,10,10,9,10,9,9,10,9,9,9,9,9,8,9,9,8,9,8,9,8,8,8,9,8,8,8,8,8,8,8,7,8,8,7,8,8,7,8,7,8,7,7,8,7,7,8,7,7,7,7,7,7,8,7,7,7,6,7,7,7,7,7,7,6,7,7,7,6,7,7,6,7,7,6,7,6,7,6,7,6,7,6,7,6,7,6,6,7,6,7,6,6,7,6,6,6,7,6,6,6,7,6,6,6,7,6,6,6,6,6,7,6,6,6,6,6,6,6,7,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,7,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,7,6,6,6,6,6,6,6,7,6,6,6,6,6,7,6,6,6,7,6,6,6,7,6,6,6,7,6,6,7,6,7,6,6,7,6,7,6,7,6,7,6,7,6,7,6,7,7,6,7,7,6,7,7,7,6,7,7,7,7,7,7,6,7,7,7,8,7,7,7,7,7,7,8,7,7,8,7,7,8,7,8,7,8,8,7,8,8,7,8,8,8,8,8,8,8,9,8,8,8,9,8,9,8,9,9,8,9,9,9,9,9,10,9,9,10,9,10,10,10,10,10,10,10,11,11,10,11,11,11,12,11,12,12,12,12,12,13,13,13,14,13,14,15,14,15,16,16,16,17,18,18,19,19,21,21,23,24,25,28,30,32,37,42,51,65,107};
enum State {idle, armed, pressing, running};
State state=idle;
uint32_t start, pressed, last;
unsigned count;
bool dry;
void report(const char* reason);
char input[16];
size_t used=0;
void halt() {
  digitalWrite(en,HIGH);
  digitalWrite(step,LOW);
  digitalWrite(dir,LOW);
  state=idle;
}
void report(const char* reason) {
  bool seen=state==pressing || state==running;
  halt();
  char line[96];
  snprintf(line,sizeof(line),"%s BOOT=%d PULSES=%u END=%s IDLE",dry?"CHECK":"PITCH",int(seen),count,reason);
  Serial.println(line);
}
void command(uint32_t now) {
  input[used]=0;
  used=0;
  if ((!strcmp(input,"ARM NOD 400") || !strcmp(input,"CHECK BOOT")) && state==idle && digitalRead(button)==HIGH) {
    dry=!strcmp(input,"CHECK BOOT");
    count=0;
    start=now;
    state=armed;
    Serial.println(dry?"CHECK READY 5s":"ARMED NOD 400 5s - hold BOOT");
    return;
  }
  halt();
  Serial.println("IDLE");
}
}
void setup() {
  // Preload disable before enabling output. External inhibit required through reset.
  gpio_set_level(GPIO_NUM_8,1);
  pinMode(en,OUTPUT);
  digitalWrite(en,HIGH);
  pinMode(step,OUTPUT); digitalWrite(step,LOW);
  pinMode(dir,OUTPUT); digitalWrite(dir,LOW);
  pinMode(button,INPUT_PULLUP);
  Serial.begin(115200);
  Serial.println("FALCON PITCH IDLE");
}
void loop() {
  const uint32_t now=millis();
  if (Serial.available()) {
    // No serial output or waiting on UART with windings energized.
    if (state==running || state==pressing) report("SERIAL");
    const int c=Serial.read();
    if (c=='\n' || c=='\r') {
      if(used) command(now);
    } else if(c<32 || c>126 || used>=sizeof(input)-1) {
      halt(); input[0]='!'; used=1;
    } else input[used++]=char(c);
    return;
  }
  if (state==idle) return;
  if(used) {report("SERIAL");return;}
  if(state!=running && now-start>=5000) {report("EXPIRED");return;}
  const bool down=digitalRead(button)==LOW;
  if(state==armed) {
    if(down) {pressed=now;state=pressing;}
    return;
  }
  if(!down) {report(state==pressing?"SHORT_PRESS":"RELEASE");return;}
  if(now-pressed>=10500) {report("TIMEOUT");return;}
  if(state==pressing) {
    if(now-pressed>=80) {
      count=0; last=now; digitalWrite(dir,HIGH); state=running;if(!dry) digitalWrite(en,LOW);
    }
    return;
  }
  if(now-last >= intervals[count%leg]+(count==leg ? 650u : 0u)) {
    last=now;
    digitalWrite(step,HIGH);delayMicroseconds(5);digitalWrite(step,LOW);
    ++count;
    if(count==leg) digitalWrite(dir,LOW);
    if(count==limit) {report("LIMIT");}
  }
}
