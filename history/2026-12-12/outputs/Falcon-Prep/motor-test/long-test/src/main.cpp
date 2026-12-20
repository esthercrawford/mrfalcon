// Mr Falcon: one bounded, unloaded pitch-axis test. UART0, 115200 baud.
#include <Arduino.h>
#include <driver/gpio.h>
#include <cstring>
namespace {
constexpr int en=8, step=15, dir=16, button=0;
constexpr unsigned limit=160;
enum State {idle, armed, pressing, running};
State state=idle;
uint32_t start, pressed, last;
unsigned count;
char input[16];
size_t used=0;
void halt() {
  digitalWrite(en,HIGH);
  digitalWrite(step,LOW);
  state=idle;
}
void command(uint32_t now) {
  input[used]=0;
  used=0;
  if (!strcmp(input,"ARM PITCH 160") && state==idle && digitalRead(button)==HIGH) {
    start=now;
    state=armed;
    Serial.println("ARMED 160 5s - hold BOOT");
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
    if (state==running || state==pressing) halt();
    const int c=Serial.read();
    if (c=='\n' || c=='\r') {
      if(used) command(now);
    } else if(c<32 || c>126 || used>=sizeof(input)-1) {
      halt(); input[0]='!'; used=1;
    } else input[used++]=char(c);
    return;
  }
  if (state==idle) return;
  if (((state==armed || state==pressing) && now-start>=5000) || used) { halt(); return; }
  const bool down=digitalRead(button)==LOW;
  if(state==armed) {
    if(down) {pressed=now;state=pressing;}
    return;
  }
  if(!down || now-pressed>=5300) {halt();return;}
  if(state==pressing) {
    if(now-pressed>=80) {
      count=0; last=now;state=running;digitalWrite(en,LOW);
    }
    return;
  }
  if(now-last>=30) {
    last=now;
    digitalWrite(step,HIGH);delayMicroseconds(5);digitalWrite(step,LOW);
    if(++count==limit) {halt(); Serial.println("160 PULSES SENT - IDLE");}
  }
}
