#pragma once
struct GFXcanvas16{
 uint16_t pixel[192*192]={};
 GFXcanvas16(int w,int h){assert(w==h&&w==(ENABLE_LCD?192:1));}
 uint16_t*getBuffer(){return pixel;}
 void fillScreen(int){text.clear();}
 void fillCircle(int,int,int,int){}
 void fillRoundRect(int,int,int,int,int,int){}
 void fillRect(int,int,int,int,int){}
 void drawCircle(int,int,int,int){}
 void fillTriangle(int,int,int,int,int,int,int){}
 void setTextColor(int){}
 void setTextSize(int){}
 void setCursor(int,int){}
 void print(const char*s){text=s;}
};
struct Adafruit_GC9A01A{
 int pin;
 Adafruit_GC9A01A(int cs,int dc,int rst):pin(cs){assert(dc==9&&rst==-1);}
 void begin(){assert(ENABLE_LCD);panels++;}
 void fillScreen(int){assert(ENABLE_LCD);}
 void drawRGBBitmap(int x,int y,uint16_t*p,int w,int h){
  assert(ENABLE_LCD&&x==24&&y==24&&p&&w==192&&h==192);
  if(!text.empty()){assert(text==(pin==10?"L":"R"));labels+=text;if(pin==14)text.clear();}
  paints++;mockUs+=16000;
 }
};
