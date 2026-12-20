#pragma once
#include <stdint.h>
// Renderer shared with the desktop pixel test. All coordinates in native panel pixels.
// Screen centers are offset from the face openings by 2.24 mm (~17 pixels).
namespace eyes {
constexpr int width=192, center=96, offset=17, radius=63;
constexpr uint16_t black=0x20e3;
enum Cue { Normal, Listen, Think, Show };
constexpr uint32_t showMs=16000, interval=50;
struct Frame {
 int dx,dy,lid,pupil;
 bool operator==(const Frame &p) const {
  return dx==p.dx && dy==p.dy && lid==p.lid && pupil==p.pupil;
 }
};
inline int bound(int x,int lo,int hi){return x<lo?lo:x>hi?hi:x;}
inline int roundInt(float v){return int(v+(v<0?-.5f:.5f));}
inline float ease(uint32_t t,uint32_t at,uint32_t duration){
 if(t<=at)return 0;
 if(t-at>=duration)return 1;
 float x=float(t-at)/duration;
 return x*x*x*(10+x*(-15+6*x));
}
inline float pulse(uint32_t t,uint32_t at,uint32_t rise,uint32_t release,uint32_t fall){
 return ease(t,at,rise)-ease(t,release,fall);
}
inline float blink(uint32_t t,uint32_t at){return pulse(t,at,130,at+190,190);}
inline Frame animation(Cue cue,uint32_t t,float yaw=0,float pitch=0,bool poking=false){
 float x=yaw*.66f,y=pitch*1.12f,p=46,shut=0;
 if(cue==Listen){
  float w=pulse(t,0,400,2250,650);p+=5*w;y-=3*w;
 }else if(cue==Think){
  float w=pulse(t,0,550,1950,650);x+=9*w;y-=2*w;p-=3*w;
 }else if(cue==Show){
  x=y=0;shut=blink(t,600);
  float hear=pulse(t,1250,450,3050,600),think=pulse(t,3650,500,5250,550);
  x=10*think;y=-6*hear-9*think;p+=5*hear-3*think;
  // Two nod peaks, spaced like the numerical pitch preview. No motor command.
  if(t>=6000 && t<11260){
   uint32_t u=t-6000;
   y=9*ease(u,0,1000)-13*ease(u,1000,1000)+11*ease(u,2105,1000)
        -10*ease(u,3105,1000)+3*ease(u,4260,1000);
   p+=4*(pulse(u,400,600,1000,680)+pulse(u,2505,600,3105,680));
  }
  shut+=pulse(t,11400,950,13750,830)+blink(t,14800);
 }else if(poking)p+=pitch>0?pitch*.5f:0;
 return {bound(roundInt(x),-10,10),bound(roundInt(y),-9,9),
         bound(roundInt(100*shut),0,100),bound(roundInt(p),43,51)};
}
inline uint16_t rgb(int r,int g,int b){return uint16_t((r>>3)<<11|(g>>2)<<5|(b>>3));}
inline int squaredPixel(int n){return n*n;}
inline void render(uint16_t *buf,int sign,const Frame &e){
 const int origin=center+sign*offset;
 const int cx=origin+e.dx,cy=center+e.dy;
 const int opening=100-e.lid;
 for(int row=0;row<width;row++){
  uint16_t *line=buf+row*width;
  const int v=row-cy,py=v+3,vv=squaredPixel(v);
  const int amber=bound(140+v,68,206);
  for(int col=0;col<width;col++){
   int u=col-cx,dist=squaredPixel(u)+vv;
   uint16_t color=black;
   if(dist<=squaredPixel(radius)){
    if(dist>squaredPixel(59))color=rgb(65,36,25);
    else if(squaredPixel(u)+squaredPixel(py)<=squaredPixel(e.pupil)){
     int k=bound((-py-6)/3,0,13);
     color=rgb(21+k,14+k,18+k);
    }else{
     int k=bound((dist-2300)/40,-10,30);
     color=rgb(amber-k,(amber*11)/20-k/2,amber/4-k/4);
    }
    if(squaredPixel(u+19)+squaredPixel(v+26)<=squaredPixel(12))color=rgb(255,250,233);
    if(squaredPixel(u+33)+squaredPixel(v+11)<=squaredPixel(4))color=rgb(251,224,183);
    if(squaredPixel(u-19)+squaredPixel(v-15)<=squaredPixel(5))color=rgb(235,198,153);
   }
   if(e.lid){
    int h=col-origin;
    int arc=8-squaredPixel(h)/255;
    int local=row-center-arc;
    if(local<-(opening*90)/100||local>(opening*82)/100)color=black;
    if(e.lid>60 && squaredPixel(h)<squaredPixel(59) && squaredPixel(local+opening*90/100)<=squaredPixel(3)){
     int k=e.lid-60;color=rgb(19+4*k,12+3*k,14+2*k);
    }
   }
   line[col]=color;
  }
 }
}
}
