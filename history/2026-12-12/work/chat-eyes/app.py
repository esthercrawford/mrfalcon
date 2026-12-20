from pathlib import Path
p=Path('outputs/Falcon-Prep/friend/app.js')
s=p.read_text().replace("const live=()", """const expressions=makeEyes();
let rehearsing=false;
const live=()""")
s=s.replace("phase=s||(sleep?'Sleeping':'Ready');", """phase=s||(sleep?'Sleeping':'Ready');
 if(!s)rehearsing=false;
 expressions.set(phase,action,start);
 $('try').textContent=rehearsing?'End rehearsal':'Try a conversation';
 """)
s=s.replace("if(which==='light')light(85);","if(which==='light')light(85);\n expressions.set(phase,action,start);")
s=s.replace("lids=approach(lids,+sleep);interest=approach(interest,+['Recording','Listening for wake word'].includes(phase));", """const [gx,gy,closed,pupil]=expressions.sample(t);
 lids=approach(lids,+sleep);interest=approach(interest,+['Recording','Listening for wake word','Demo · listening'].includes(phase));""")
s=s.replace("+(phase==='Speaking')", "+['Speaking','Demo · speaking'].includes(phase)").replace("+['Thinking','Transcribing'].includes(phase)", "+['Thinking','Transcribing','Getting voice ready','Demo · thinking'].includes(phase)")
s=s.replace("close:Math.max(blink,lids),gaze:.009*sin(s*1.6)+.01*thinking,glance:.015*thinking,", """close:Math.max(phase==='Ready'&&ms>1700?blink:0,closed/100),gaze:gx*.0032,glance:-gy*.0035,dilation:pupil/46,""")
s=s.replace("serial++;abort?.abort();","serial++;action='';abort?.abort();")
s=s.replace("if(muted)return state();", """if(muted){
  if(rehearsing){state('Demo · speaking');timer=setTimeout(()=>{if(id===serial)state()},3000);return}
  return state();
 }""")
s=s.replace("await a.play();if(id===serial)state('Speaking');","await a.play();if(id===serial&&player===a)state(rehearsing?'Demo · speaking':'Speaking');")
s=s.replace("if(muted&&['Speaking','Getting voice ready'].includes(phase))cancel();", "if(muted&&['Speaking','Getting voice ready','Demo · speaking'].includes(phase))cancel();")
s=s.replace("$('art').onclick=()=>run('poke');", """$('try').onclick=()=>{
 if(rehearsing){cancel();return}
 const id=cancel();gesture('chat');rehearsing=true;
 note('Local rehearsal · No microphone or API call.');
 add('Mr Falcon, are you listening?',true);
 state('Demo · listening');
 timer=setTimeout(()=>{
  if(id!==serial)return;state('Demo · thinking');
  timer=setTimeout(()=>{
   if(id!==serial)return;
   respond(id,lines.curious,'curious');
  },1750);
 },2150);
};
$('art').onclick=()=>run('poke');""")
s=s.replace("if(!s)rehearsing=false;", """if(!s&&rehearsing){rehearsing=false;note('')}""")
s=s.replace("if(!live())return;\n if(clip)", "if(!live())return;\n if(clip)")
s=s.replace("const id=cancel();state('Opening mic');","const id=cancel();gesture('chat');state('Opening mic');")
s=s.replace("const id=cancel();state('Checking wake word');","const id=cancel();gesture('chat');state('Checking wake word');")
s=s.replace("AI voice · On-screen lamp only.", "AI voice · Lamp and head motion are simulated.")
p.write_text(s)
