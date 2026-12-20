from pathlib import Path
p=Path('outputs/Falcon-Prep/controller/src')
f=p/'control.h'
s=f.read_text().replace('#include "eyes.h"','#include "conversation.h"')
s=s.replace(' void cancelEyes(){',''' bool chatEnabled=false;
 unsigned expression=companion::Rest;
 uint32_t expressionAt=0,refreshAt=0;
 bool availableForChat()const{
  return chatEnabled&&canAlign&&!quiet&&!align&&!moving&&!poking&&!pending&&
      !idleEyes&&!blink&&!blinking&&cue==eyes::Normal&&yaw==0&&pitch==0;
 }
 void cancelEyes(){
  expression=companion::Rest;''')
s=s.replace('  if(quiet||align)return','  if(expression!=companion::Rest&&availableForChat())return companion::image(expression,now-expressionAt);\n  if(quiet||align)return')
s=s.replace('  if(cue!=eyes::Normal && now-cueAt', '''  if(expression!=companion::Rest&&(!availableForChat()||now-refreshAt>=companion::lease))
    expression=companion::Rest;
  if(cue!=eyes::Normal && now-cueAt''')
s=s.replace('  if(!strcmp(s,"STATUS"))return true;', '''  if(!strcmp(s,"STATUS"))return true;
  if(!strncmp(s,"LOOK ",5)){
   if(!availableForChat()||strlen(s)!=6||s[5]<'0'||s[5]>='0'+companion::Count)return false;
   unsigned next=unsigned(s[5]-'0');
   if(expression!=next){expressionAt=now;expression=next;}
   refreshAt=now;
   return true;
  }
  if(expression!=companion::Rest&&strcmp(s,"FACE")&&strcmp(s,"QUIET"))return false;''')
f.write_text(s)
f=p/'main.cpp'
s=f.read_text().replace('void setup(){','void setup(){').replace(' f.canAlign=ENABLE_LCD', ' f.chatEnabled=ENABLE_LCD&&!ENABLE_LAMP;\n f.canAlign=ENABLE_LCD')
s=s.replace('f.canAlign,f.quiet,f.align);','''f.canAlign,f.quiet,f.align);
 if(f.chatEnabled)Serial.printf("FLOOK1 %d %u\\n",int(f.availableForChat()),f.expression);''')
f.write_text(s)
