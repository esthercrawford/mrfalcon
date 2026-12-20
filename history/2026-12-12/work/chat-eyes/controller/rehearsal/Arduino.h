#pragma once
// Desktop test doubles. No USB, physical pins or real time are used.
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <string>
#include <cstdarg>
constexpr int OUTPUT=1,INPUT_PULLUP=2,HIGH=1,LOW=0;
uint32_t clockMs=0;
bool pressed=false,attached=false;
int duty=-1,panels=0,paints=0;
std::string text,labels;
uint32_t mockUs=0;
uint32_t micros(){return mockUs;}
uint32_t millis(){return clockMs;}
void delay(unsigned ms){clockMs+=ms;}
int digitalRead(int p){assert(p==5);return pressed?LOW:HIGH;}
void pinMode(int p,int mode){
 assert((p==5&&mode==INPUT_PULLUP)||(mode==OUTPUT&&
       ((ENABLE_LAMP&&p==4)||(ENABLE_LCD&&(p==10||p==13||p==14)))));
}
void digitalWrite(int p,int v){assert((ENABLE_LAMP&&p==4&&v==LOW)||(ENABLE_LCD&&(p==10||p==13||p==14)));}
void ledcSetup(int c,int freq,int depth){assert(ENABLE_LAMP&&c==0&&freq==25000&&depth==10);}
void ledcWrite(int c,int v){assert(ENABLE_LAMP&&c==0&&v>=0&&v<=1023);duty=v;}
void ledcAttachPin(int p,int c){assert(ENABLE_LAMP&&p==4&&c==0&&duty==0);attached=true;}
struct USB {
 std::string in,out;
 void begin(int rate){assert(rate==115200);}
 bool available(){return !in.empty();}
 int read(){auto c=in[0];in.erase(0,1);return c;}
 void print(const char*s){out+=s;}
 void printf(const char*fmt,...){
  char buf[180];va_list args;va_start(args,fmt);
  int n=vsnprintf(buf,sizeof buf,fmt,args);va_end(args);
  assert(n>0&&n<int(sizeof buf));out+=buf;
 }
} Serial;
struct Bus {
 void begin(int clk,int miso,int mosi,int cs){assert(ENABLE_LCD&&clk==12&&miso==-1&&mosi==11&&cs==-1);}
} SPI;
