from pathlib import Path
d=Path('outputs/Falcon-Prep/controller')
base=Path('work/prep/prior/controller')
s=(base/'src/control.h').read_text().replace('620,480,105,440,410,155,600','1000,1000,105,1000,1000,155,1000')
s=s.replace('bool moving=false,poking=false;','''bool moving=false,poking=false,quiet=false;
 bool pending=false;
 int targetY=0,targetP=0;''')
s=s.replace('if(u>=1){u=1;moving=false;}','if(u>=1){u=1;moving=false;}').replace('pitch=p0+(p1-p0)*k;', '''pitch=p0+(p1-p0)*k;
   if(!moving){
    pitch=p1;yaw=y1;
    if(pending){pending=false;pose(targetY,targetP,now);}
   }''')
s=s.replace('duration=2200;y0=yaw;p0=pitch;y1=y;p1=p;start=now;moving=true;', '''y0=yaw;p0=pitch;y1=y;p1=p;
  if(yaw!=y && pitch!=p){
   pending=true;targetY=y;targetP=p;
   if(pitch!=0)p1=0,y1=yaw;
   else p1=pitch;
  }
  duration=(uint32_t)ceilf(yaw!=y1 ? fmaxf(1600,1600*fabsf(y1-yaw)/15) : fmaxf(1000,1000*fabsf(p1-pitch)/12));
  start=now;moving=true;''').replace('moving=poking=false;level','moving=poking=pending=false;level')
s=s.replace('if(!strcmp(s,"BLINK")){blink=true;return true;}','''if(!strcmp(s,"QUIET")){quiet=true;moving=poking=pending=blink=false;return true;}
  if(!strcmp(s,"RESUME")){quiet=false;return true;}
  if(!strcmp(s,"BLINK")&&!quiet){blink=true;return true;}''').replace('if(moving)return false;','if(moving||quiet)return false;')
s=s.replace('pose(0,12,now);','pose(0,-8,now);').replace('pose(0,-10,now);','''pose(0,-5,now);
  else if(!strcmp(s,"DOWN"))pose(0,8,now);
  else if(!strcmp(s,"LISTEN"))pose(0,-3,now);
  else if(!strcmp(s,"THINK"))pose(0,-6,now);''')
(d/'src/control.h').write_text(s)
s=(base/'test.cpp').read_text()
s=s.replace('j<=2200','j<=4000').replace('>=-10.001','>=-8.001').replace('<=12.001','<=8.001').replace('t+=2500','t+=4500').replace('2810','5260').replace('j==620','j==1000').replace('j==1100','j==2000').replace('j==1645','j==3105').replace('j==2055','j==4105').replace('t+=3000','t+=6000').replace('t+1100','t+800')
s=s.replace('puts("Controller checks passed");','''assert(send("QUIET",t+6001)>0&&send("POKE",t+6001)<0&&send("RIGHT",t+6001)<0);
 assert(send("LIGHT 37",t+6001)>0&&send("RESUME",t+6010)>0&&!f.moving);
 t+=7000;
 for(auto s:{"READ","UP","DOWN","LISTEN","THINK","LEFT","RIGHT","CENTER"}){
  assert(send(s,t)>0);
  for(unsigned j=0;j<=4100;j++){
   float y=f.yaw,pitch=f.pitch;f.tick(t+j,false);
   assert(fabsf(f.yaw-y)<.0177f&&fabsf(f.pitch-pitch)<.0227f);
   assert(f.yaw==y||f.pitch==pitch);
   assert(fabsf(f.yaw)<=15.001&&fabsf(f.pitch)<=8.001);
  }
  assert(!f.moving&&!f.pending);
  if(!strcmp(s,"READ"))assert(f.pitch==-8);
  t+=4200;
 }
 assert(send("DOWN",t)>0);f.tick(t+1100,false);assert(send("LEFT",t+1101)>0&&f.pending);
 assert(send("STOP",t+1110)>0&&!f.pending);f.tick(t+9000,false);assert(!f.moving&&f.yaw==0);
 puts("Controller checks passed");''')
(d/'test.cpp').write_text(s)
s=(base/'src/main.cpp').read_text().replace('void eye(Adafruit_GC9A01A &d,int sign,bool closed){','''// Redraw only the visible square. One buffer is shared between displays.
GFXcanvas16 face(192,192);
void eye(Adafruit_GC9A01A &panel,int sign,bool closed){
 auto &d=face;
 if(!d.getBuffer())return;''').replace('int x=120+sign*17;', 'int x=96+sign*17+int(f.yaw*.7f),y=96+int(f.pitch*1.35f);')
s=s.replace('if(closed){d.fillRoundRect(46,116,148,8,4,0xBB88);return;}','if(closed){d.fillRoundRect(22,92,148,8,4,0xBB88);}else{').replace('x,120,67','x,y,61').replace('x,120,61','x,y,56').replace('x,117,48','x,y-3,43').replace('x-21,90','x-18,y-26').replace('x+19,139,4,0xE54A);','''x+17,y+17,4,0xE54A);}
 panel.drawRGBBitmap(24,24,d.getBuffer(),192,192);''')
s=s.replace('rightEye.begin();eye','rightEye.begin();leftEye.fillScreen(0x1062);rightEye.fillScreen(0x1062);eye')
s=s.replace('if(f.blink&&!closed){','''static int oldX=0,oldY=0;
 static uint32_t gazeLast=0;
 if(f.blink&&!closed){''').replace('closed=false;\n }','''closed=false;
 }else if(ENABLE_LCD&&!closed&&!f.quiet&&now-gazeLast>=90){
  int dx=int(f.yaw*.7f),dy=int(f.pitch*1.35f);
  if(dx!=oldX||dy!=oldY){
   oldX=dx;oldY=dy;eye(leftEye,-1,false);eye(rightEye,1,false);
  }
  gazeLast=now;
 }''')
s=s.replace('closedAt=millis();','closedAt=millis();').replace('static uint32_t sent=0','static uint32_t sent=0')
s=s.replace('GFXcanvas16 face(192,192);','GFXcanvas16 face(ENABLE_LCD?192:1,ENABLE_LCD?192:1);')
(d/'src/main.cpp').write_text(s)
