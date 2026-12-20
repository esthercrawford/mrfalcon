#pragma once
#include <stdint.h>
#include <string.h>
#include <stdio.h>
#include <math.h>
struct Falcon {
 int level=0,saved=55,direction=1;
 bool raw=false,down=false,held=false,inhibit=true,blink=false;
 uint32_t changed=0,press=0,last=0,start=0;
 float yaw=0,pitch=0,y0=0,p0=0,y1=0,p1=0;
 bool moving=false,poking=false;
 unsigned phase=0;
 uint32_t duration=2200;
 void segment(unsigned i,uint32_t when){
  static const int targets[]={8,-4,-4,6,-3,-3,0};
  static const unsigned times[]={620,480,105,440,410,155,600};
  phase=i;pose(0,targets[i],when);duration=times[i];
 }
 // All poses are numerical previews. There is no motor output.
 void tick(uint32_t now,bool button){
  if(raw!=button){raw=button;changed=now;}
  if(inhibit){if(!raw && now-changed>=40)inhibit=false;}
  else if(raw!=down && now-changed>=30){
   down=raw;
   if(down){press=now;held=false;last=now;}
   else if(held)direction=-direction;
   else if(level){saved=level;level=0;}else level=saved;
  }
  if(!inhibit && down && raw && now-press>=450 && now-last>=24){
   if(!level)direction=1;
   held=true;last=now;level+=direction;
   if(level>100)level=100;
   if(level<3)level=3;
   saved=level;
  }
  while(moving && poking && now-start>=duration){
   pitch=p1;yaw=y1;
   if(phase==6){poking=moving=false;break;}
   segment(phase+1,start+duration);
  }
  if(moving){
   float u=(now-start)/float(duration);
   if(u>=1){u=1;moving=false;}
   float k=u*u*u*(10+u*(-15+6*u));
   yaw=y0+(y1-y0)*k;pitch=p0+(p1-p0)*k;
  }
 }
 void pose(int y,int p,uint32_t now){
  duration=2200;y0=yaw;p0=pitch;y1=y;p1=p;start=now;moving=true;
 }
 bool command(const char *s,uint32_t now){
  if(!strcmp(s,"STOP")){
   moving=poking=false;level=0;blink=false;inhibit=true;changed=now;down=false;held=false;return true;
  }
  if(!strcmp(s,"STATUS"))return true;
  if(!strcmp(s,"BLINK")){blink=true;return true;}
  if(!strncmp(s,"LIGHT ",6)){
   const char *p=s+6;int n=0;
   if(!*p||strlen(p)>3)return false;
   while(*p){if(*p<'0'||*p>'9')return false;n=n*10+*p++-'0';}
   if(n>100||down)return false;
   level=n;if(n)saved=n;return true;
  }
  if(moving)return false;
  if(!strcmp(s,"POKE")){
   if(yaw!=0||pitch!=0)return false;
   poking=true;segment(0,now);
  }
  else if(!strcmp(s,"CENTER"))pose(0,0,now);
  else if(!strcmp(s,"READ"))pose(0,12,now);
  else if(!strcmp(s,"LEFT"))pose(-15,0,now);
  else if(!strcmp(s,"RIGHT"))pose(15,0,now);
  else if(!strcmp(s,"UP"))pose(0,-10,now);
  else return false;
  return true;
 }
};
struct Parser {
 char buf[32];unsigned n=0;bool bad=false;
 int feed(char c,Falcon &f,uint32_t ms){
  if(c=='\n'){
   buf[n]=0;bool ok=!bad&&f.command(buf,ms);bad=false;n=0;return ok?1:-1;
  }
  if(c<32||c>126||n>=sizeof(buf)-1)bad=true;
  else buf[n++]=c;
  return 0;
 }
};
