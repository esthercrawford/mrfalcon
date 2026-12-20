// A2 dedicated 16 MHz ATmega328P, no bootloader dependency for runtime.
// No USB or commands to the ESP. Commission only on a motor-free fixture.
#include <avr/io.h>
#include "supervisor.hpp"
static unsigned readADC(unsigned ch){
 ADMUX=_BV(REFS0)|ch;
 ADCSRA|=_BV(ADSC);
 while(ADCSRA&_BV(ADSC)){}
 return ADC;
}
int main(){
 PORTD=0;PORTB=0;
 DDRD=_BV(3)|_BV(4)|_BV(5);DDRB=_BV(2);
 ADCSRA=_BV(ADEN)|7;readADC(5);
 TCCR1B=_BV(CS11); // 2 MHz
 unsigned next=TCNT1;
 Supervisor a;unsigned count=0;
 for(;;){
  while((int16_t)(TCNT1-next)<0){}
  next+=2000;
  Inputs i={readADC(0),readADC(1),readADC(2),readADC(3),readADC(4),readADC(5),
    bool(PIND&_BV(2)),bool(PINB&1),bool(PINB&2),bool(PIND&_BV(6)),bool(PIND&_BV(7)),readADC(6)};
  a.tick(i);
  if((int16_t)(TCNT1-next)>=0){a.trip();next=TCNT1+2000;}
  PORTB=a.allow?_BV(2):0;
  PORTD=((count++&8)?_BV(3):0)|(a.start?_BV(4):0)|(a.go?_BV(5):0);
 }
}
