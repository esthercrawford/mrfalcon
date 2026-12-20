// The eight integer IDs match companion::Expression in the controller.
// The browser never interprets model text as a command.
function makeEyes(){
 const el=id=>document.getElementById(id);
 const button=el('linkEyes'),label=el('eyeLink');
 const names=['Rest','Listening','Thinking','Speaking','Double poke','Sleep','Wake','Head tilt'];
 const clock=()=>performance.now();
 let mode=0,since=0,session=null,pending=false,lastPhase='',special='',began=0;
 const say=text=>label.textContent=text;
 const serialOK=location.origin==='http://127.0.0.1:8794'&&!!navigator.serial;
 button.disabled=!serialOK;
 if(!serialOK)say('Screen preview. To use physical displays, open the local companion in a Web Serial browser.');
 function desired(t){
  if(document.hidden)return 0;
  if(lastPhase==='Recording'||lastPhase==='Listening for wake word'||lastPhase==='Demo · listening')return 1;
  if(['Transcribing','Thinking','Demo · thinking'].includes(lastPhase))return 2;
  const ms=t-began;
  if(special==='sleep')return 5;
  if(special==='poke'&&ms<5260)return 4;
  if(special==='wake'&&ms<1580)return 6;
  if(special==='curious'&&ms<2850)return 7;
  if(lastPhase==='Speaking'||lastPhase==='Demo · speaking')return 3;
  if(lastPhase==='Getting voice ready')return 2;
  if(lastPhase==='Sleeping')return 5;
  return 0;
 }
 function sync(t=clock()){
  const next=desired(t);
  if(mode!==next){mode=next;since=t;el('eyeCue').textContent=names[mode];}
  return mode;
 }
 function set(what,trick,at){
  lastPhase=what;special=trick;began=at;sync();
 }
 function sample(t){
  const cue=sync(t);
  const elapsed=Math.max(0,t-since);
  const frame=Math.floor(elapsed/50);
  return eyeFrames[cue][cue>=1&&cue<=3?frame%120:Math.min(frame,119)];
 }
 function fresh(s,now){
  return s.capable&&s.ready&&now-s.capAt<1000&&now-s.readyAt<1000;
 }
 async function end(s,reason){
  if(!s||session!==s||s.ending)return;
  s.ending=true;clearInterval(s.poll);button.disabled=true;say(reason);
  try{await s.input?.cancel()}catch{}
  try{s.input?.releaseLock()}catch{}
  try{if(s.busy)await s.output?.abort()}catch{}
  try{s.output?.releaseLock()}catch{}
  try{await s.port.close()}catch{}
  if(session===s){session=null;button.textContent='Connect eyes';button.disabled=!serialOK}
 }
 function line(s,row){
  if(s.ending||session!==s)return;
  const t=clock();
  if(row.startsWith('FALCON2 ')){
   // Accept only centered, idle, eyes-only builds reporting no active lamp.
   if(!/^FALCON2 (?:0|[1-9]\d?|100) 0\.00 0\.00 0 0 1 0 0$/.test(row))
    return void end(s,'Incompatible status. Use the eyes-only build at center, with Quiet and alignment off.');
   s.capAt=t;s.capable=true;
  }else if(row.startsWith('FLOOK1 ')){
   const info=row.match(/^FLOOK1 1 ([0-7])$/);
   if(!info)return void end(s,'Eye controller busy or incompatible. End any bench routine and reconnect.');
   s.ready=true;s.readyAt=t;
   if(+info[1]===s.sent)s.confirmed=true;
  }else if(row==='ERR'||row.startsWith('FALCON1 ')||row.startsWith('EYES1 ')){
   return void end(s,'Eye link stopped. Check the board and firmware.');
  }
 }
 function update(s){
  if(session!==s||s.ending)return;
  const now=clock();
  if(document.hidden)return void end(s,'Tab hidden. Eye link closed.');
  if(!fresh(s,now)){
   if(s.linked||now-s.opened>5000)void end(s,'No fresh eyes-only status. Check firmware and reconnect.');
   return;
  }
  if(!s.linked){s.linked=true;say('Eye board connected. Check both panels visually.')}
  if(s.busy){
   if(now-s.written>800)void end(s,'Write stalled. Check the USB connection.');
   return;
  }
  const next=sync(now);
  if(!s.confirmed&&now-s.changed>=950)return void end(s,'Expression not confirmed. Check the eye controller.');
  if(next===s.sent&&now-s.written<450)return;
  if(next!==s.sent){s.confirmed=false;s.changed=now;s.sent=next}
  s.written=now;s.busy=true;
  const packet=['LOOK 0\n','LOOK 1\n','LOOK 2\n','LOOK 3\n','LOOK 4\n','LOOK 5\n','LOOK 6\n','LOOK 7\n'][next];
  if(!packet)return void end(s,'Expression unavailable.');
  s.output.write(new TextEncoder().encode(packet)).catch(()=>end(s,'Eye write failed. Check USB.')).finally(()=>{s.busy=false});
 }
 button.onclick=async()=>{
  if(session)return end(session,'Disconnected. The board returns to rest within 1.5 seconds.');
  if(pending||!serialOK)return;
  pending=true;button.disabled=true;
  let port,s;
  try{
   port=await navigator.serial.requestPort();await port.open({baudRate:115200});
   if(document.hidden){await port.close();return}
   s=session={port,opened:clock(),sent:-1,confirmed:true};
   s.input=port.readable.getReader();s.output=port.writable.getWriter();
   say('Checking board and eye firmware…');button.textContent='Disconnect eyes';button.disabled=false;
   s.poll=setInterval(()=>update(s),80);
   const decoder=new TextDecoder();let buf='',overflow=false;
   while(session===s&&!s.ending){
    const {value,done}=await s.input.read();if(done)break;
    for(const c of decoder.decode(value,{stream:true})){
     if(c==='\n'){if(!overflow)line(s,buf.replace(/\r$/,''));buf='';overflow=false}
     else if(buf.length<110)buf+=c;else overflow=true;
    }
   }
   await end(s,'USB disconnected. Check the board before reconnecting.');
  }catch{
   if(s)await end(s,'USB link unavailable. Close the bench console and retry.');
   else{try{await port?.close()}catch{}say('No connection. Choose the dedicated eye board when ready.')}
  }finally{pending=false;if(!session)button.disabled=!serialOK}
 };
 document.addEventListener('visibilitychange',()=>{if(document.hidden)void end(session,'Tab hidden. Eye link closed.')});
 window.addEventListener('pagehide',()=>void end(session,'Disconnected.'));
 return {sample,set};
}
