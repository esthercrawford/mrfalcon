#include "../src/main.cpp"
#include <iostream>
void run(unsigned ms,const std::string &bytes=""){
 clockMs+=ms;Serial.out.clear();Serial.in+=bytes;loop();
}
void cmd(const std::string& s){run(1,s+"\n");}
void capture(const char*name){
 auto n=Serial.out.find('\n');assert(n!=std::string::npos);
 std::cout<<name<<" "<<Serial.out.substr(0,n)<<"\n";
}
int main(){
 pressed=true;setup();capture("boot");run(1000);assert(!f.level);
 assert(panels==2*ENABLE_LCD&&attached==bool(ENABLE_LAMP));
 assert(duty==(ENABLE_LAMP?0:-1));
 pressed=false;run(1);run(50);assert(!f.inhibit&&!f.level);
 // Ignore a short bounce, then respond to a deliberate tap.
 pressed=true;run(1);pressed=false;run(12);run(40);assert(!f.level);
 pressed=true;run(1);run(32);pressed=false;run(44);run(32);
 assert(f.level==55);cmd("STATUS");capture("tap");
 int prev=-1;
 for(unsigned i=0;i<=100;i++){
  cmd("LIGHT "+std::to_string(i));unsigned expected=duty10(i);
  assert(f.level==int(i)&&duty==(ENABLE_LAMP?int(expected):-1));
  assert(int(expected)>=prev&&expected<=1023&&bool(expected)==bool(i));prev=expected;
 }
 assert(prev==1023&&duty10(50)==256&&duty10(101)==0);
 pressed=true;run(1);run(42);run(460);cmd("STOP");run(900);
 assert(!f.level&&(!ENABLE_LAMP||!duty));
 pressed=false;run(1);run(50);
 run(1,"LIG");assert(!f.level);run(1,"HT 25\n");assert(f.level==25);
 cmd("POKE");run(1000);assert(f.pitch==8);
 cmd("ALIGN");assert(Serial.out.find("ERR\n")==0);capture("error");
 cmd("STOP");capture("stopped");assert(!f.level&&!f.moving);
 cmd("CENTER");run(1800);assert(!f.moving);
 clockMs=UINT32_MAX-80;cmd("ALIGN");capture("align");
 assert(f.align==bool(ENABLE_LCD));
 if(ENABLE_LCD){
  assert(labels=="LR");cmd("BLINK");assert(Serial.out.find("ERR\n")==0);
  run(9950);assert(f.align);int old=paints;run(55);
  assert(!f.align&&paints==old+2);cmd("STATUS");capture("restored");
  cmd("ALIGN");cmd("FACE");assert(!f.align);
  cmd("LIGHT 55");cmd("ALIGN");cmd("STOP");assert(!f.align&&!f.level);
  cmd("ALIGN");
 }else assert(!paints&&labels.empty()&&Serial.out.find("ERR\n")==0);
 cmd("QUIET");capture("quiet");assert(!f.align&&f.quiet);
 cmd("RESUME");capture("ready");assert(!f.quiet);
 cmd("POKE");run(5260);assert(!f.moving&&f.pitch==0);
 cmd("STOP");assert(!f.level&&(!ENABLE_LAMP||!duty));
 int before=paints;
 mockUs=UINT32_MAX-2000;
 cmd("EYESHOW");
 if(ENABLE_LCD){
  assert(eyeRun.running&&Serial.out.find("EYES1 START")!=std::string::npos);
  for(int i=0;i<320;i++)run(49); // loop adds a 1 ms delay
  assert(!eyeRun.running&&eyeRun.pairs>90&&eyeRun.over==0);
  assert(Serial.out.find("EYES1 DONE")!=std::string::npos);
  assert(Serial.out.find(" 32000 16000 0")!=std::string::npos);
  assert(paints-before==int(2*eyeRun.pairs));
  assert(!f.level&&!f.moving&&!f.align);
  cmd("EYESHOW");run(750);cmd("FACE");
  assert(Serial.out.find("EYES1 CANCEL")!=std::string::npos);
  cmd("EYEIDLE");assert(f.idleEyes);cmd("QUIET");assert(!f.idleEyes);
 }else assert(!eyeRun.running&&paints==before&&Serial.out.find("ERR")!=std::string::npos);
 cmd("RESUME");cmd("STATUS");
 if(ENABLE_LCD&&!ENABLE_LAMP){
  assert(Serial.out.find("FLOOK1 1 0")!=std::string::npos);
  cmd("LOOK 1");assert(Serial.out.find("FLOOK1 1 1")!=std::string::npos);
  run(500);cmd("LOOK 2");assert(f.expression==2&&!f.moving);
  cmd("LOOK 3");assert(f.expression==3&&!f.level);
  run(1501);assert(!f.expression);
 }else{
  assert(Serial.out.find("FLOOK1")==std::string::npos);
  cmd("LOOK 1");assert(Serial.out.find("ERR")==0);
 }
}
