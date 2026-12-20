'use strict';
const $=id=>document.getElementById(id);
const lines={"greet": "Oh, good! You're here. I've got a plan. How fast can you run?", "poke": "That first poke was a hello. The second was a very small request for roast beef.", "sleep": "Night! If a drone comes by, wake me up.", "wake": "I'm up! Which way did it fly?", "curious": "Both ears are on you. Well, one's on drone duty.", "light": "There you go. A little sunshine for your desk.", "drone": "A drone! I'll chase it. You catch me if I figure out how to fly!", "hungry": "Psst. Any chance of a little roast beef? I brought my own nose.", "beef": "Oh, roast beef! I'll take the little slice. The little slice on top of the big one."};
let phase='Ready',sleep=false,action='',start=-1e5,previous=65,muted=false,historyPairs=[],last,serial=0,abort,player,url,rec,stream,timer,wake,clip;
const expressions=makeEyes();
let rehearsing=false;
const live=()=>$('mode').value!=='demo';
const SR=window.SpeechRecognition||window.webkitSpeechRecognition;
const capture=!!(navigator.mediaDevices?.getUserMedia && window.MediaRecorder);
const note=s=>$('note').textContent=s;
function state(s=''){
 phase=s||(sleep?'Sleeping':'Ready');
 if(!s&&rehearsing){rehearsing=false;note('')}
 expressions.set(phase,action,start);
 $('try').textContent=rehearsing?'End rehearsal':'Try a conversation';
 $('state').textContent=phase;
 const listening=['Recording','Listening for wake word'].includes(phase);
 $('state').classList.toggle('hot',listening);
 $('stop').hidden=['Ready','Sleeping'].includes(phase);
 $('stop').textContent=listening||clip||rec?'Discard':'Stop';
 $('speaker').hidden=!live();
 $('mic').hidden=!live()||!capture;
 $('mic').textContent=clip||rec?'Send voice':'Talk';
 $('listen').hidden=!SR?.available||!('processLocally' in SR.prototype)||!$('stop').hidden;
 $('submit').disabled=!!rec||!!clip||listening;
 $('mic').disabled=phase==='Opening mic' ||phase==='Finishing clip';
}
function add(text,user=false,sources=[]){
 const d=document.createElement('p');d.textContent=text;d.className=user?'you':'';
 for(const {url,title} of sources){
  if(!/^https?:\/\//i.test(url))continue;
  const a=document.createElement('a');a.href=url;a.target='_blank';a.rel='noopener noreferrer';a.textContent=title||url;d.append(a);
 }
 const t=$('thread');t.append(d);if(t.children.length>26)t.firstElementChild.remove();t.scrollTop=t.scrollHeight;
}
function light(level){
 $('lamp').value=level;$('value').textContent=$('lamp').value+'%';
}
$('lamp').oninput=()=>light($('lamp').value);
let hungryAt=Infinity;
function gesture(which){
 hungryAt=performance.now()+300000;
 if(which==='hungry')which='poke';
 if(which==='beef')which='wake';

 action=which;start=performance.now();
 if(which==='sleep'){if(!sleep)previous=+$('lamp').value;sleep=true;light(Math.min(previous,12))}
 else if(sleep){sleep=false;light(previous)}
 if(which==='light')light(85);
 expressions.set(phase,action,start);
}
let render;
try{render=Falcon3D.puppy($('dog'))}catch{
 $('dog').hidden=true;$('flat').style.display='block';
 render=p=>{
 $('face').setAttribute('transform','translate('+(p.yaw+.18)*65+' '+p.pitch*90+') rotate('+(-p.roll*57)+' 220 265)');
 $('lids').setAttribute('transform','translate(0 150) scale(1 '+Math.max(.07,1-p.close)+') translate(0 -150)');
 $('lip').setAttribute('ry',2+p.talk*8);$('pool').setAttribute('opacity',p.level);
 };
}
const smooth=x=>{x=Math.min(1,Math.max(0,x));return x*x*x*(10+x*(-15+6*x))};
function poke(ms){
 const keys=[[0,0],[1000,8],[2000,-4],[2105,-4],[3105,6],[4105,-3],[4260,-3],[5260,0]];
 for(let i=1;i<keys.length;i++){
  let [a,x]=keys[i-1],[b,y]=keys[i];
  if(ms<=b)return (x+(y-x)*smooth((ms-a)/(b-a)))*Math.PI/180;
 }return 0;
}
let prevFrame=-1e4,lids=0,interest=0,speaking=0,thinking=0,tilt=0;
function frame(t){
 requestAnimationFrame(frame);if(document.hidden||t-prevFrame<32)return;
 let dt=Math.min(.2,(t-prevFrame)/1000);prevFrame=t;
 const approach=(x,b,rate=6)=>x+(b-x)*(1-Math.exp(-rate*dt));
 if(t>=hungryAt&&!sleep&&phase==='Ready'&&!$('draft').value&&document.hasFocus()){
  gesture('poke');hungryAt=Infinity;add(lines.hungry);
 }
 const chase=action==='drone'&&t-start<3300?Math.sin(Math.PI*(t-start)/3300):0;
 const ms=t-start,s=t*.001,sin=Math.sin;
 const [gx,gy,closed,pupil]=expressions.sample(t);
 lids=approach(lids,+sleep);interest=approach(interest,+['Recording','Listening for wake word','Demo · listening'].includes(phase));
 speaking=approach(speaking,+['Speaking','Demo · speaking'].includes(phase),16);thinking=approach(thinking,+['Thinking','Transcribing','Getting voice ready','Demo · thinking'].includes(phase));
 tilt=approach(tilt,action==='curious'&&ms<3100?1:0);
 const waking=action==='wake'?Math.exp(-ms*.001)*sin(ms*.004):0;
 const talk=speaking*(.44+.32*sin(s*19)+.21*sin(s*31));
 const blink=Math.max(0,1-Math.abs(t%4520-2800)/126,1-Math.abs(t%11700-4350)/120);
 render({yaw:chase*.45*sin(ms*.004)-.16+.09*sin(s*.84)*(1-lids)+.22*thinking+.04*tilt-.13*interest,
 pitch:-.23*chase+.012*sin(s*1.93)+.148*lids-.105*interest-.18*waking+(action==='poke'?poke(ms):0)+talk*.028,
 roll:-.035-.16*tilt+.088*interest+.064*thinking+.015*sin(s),
 close:Math.max(phase==='Ready'&&ms>1700?blink:0,closed/100),gaze:gx*.0032,glance:-gy*.0035,dilation:pupil/46,
 brow:.069*interest+.07*tilt+.04*thinking,perk:.2*chase+.13*interest+.09*tilt+talk*.08-.07*lids,
 wag:(.24*chase+.11+.25*speaking+.16*interest)*sin(s*6.6)*(1-lids),talk,level:+$('lamp').value/100});
}
requestAnimationFrame(frame);
function stopTracks(){stream?.getTracks().forEach(t=>t.stop());stream=null}
function cancel(){
 serial++;action='';abort?.abort();abort=null;
 if(player){player.onended=player.onerror=null;player.pause();player=null}
 if(url)URL.revokeObjectURL(url);url=null;
 window.speechSynthesis?.cancel();clearTimeout(timer);
 if(rec){rec.onstop=rec.ondataavailable=rec.onerror=null;if(rec.state!=='inactive')rec.stop();rec=null}
 clip=null;stopTracks();if(wake){wake.onend=wake.onresult=wake.onerror=null;wake.abort();wake=null}
 state();note('');return serial;
}
async function request(path,data,kind='application/json'){
 const control=new AbortController();abort=control;
 const timeout=setTimeout(()=>control.abort(),55000);
 try{
  const res=await fetch('/'+path,{method:'POST',signal:control.signal,headers:{'Content-Type':kind},body:kind==='application/json'?JSON.stringify(data):data});
  if(!res.ok)throw Error((await res.json()).error||'Service unavailable.');
  return path==='voice'?res.blob():res.json();
 }catch(e){throw Error(e.name==='AbortError'?'That took too long. Please try again.':e.message||'Please try again.')}
 finally{clearTimeout(timeout)}
}
const spoken=new Map();
$('speaker').onchange=()=>{
 cancel();
 note($('speaker').value==='local'?'Local voice selected.':'Press Replay or Hear his voice to try it. OpenAI speech uses paid API calls.');
};
function segments(text,limit){
 const parts=[];
 while(text.length>limit){
  const head=text.slice(0,limit);
  let cut=Math.max(...['. ','? ','! ','\n'].map(x=>head.lastIndexOf(x)))+1;
  if(cut<limit/3)cut=head.lastIndexOf(' ');
  if(cut<1)cut=limit;
  if(/[\uD800-\uDBFF]/.test(text[cut-1]))cut--;
  parts.push(text.slice(0,cut));text=text.slice(cut).trimStart();
 }
 if(text)parts.push(text);
 return parts;
}
async function speak(id,{text,key}){
 if(serial!==id)return;
 if(muted){
  if(rehearsing){state('Demo · speaking');timer=setTimeout(()=>{if(id===serial)state()},3000);return}
  return state();
 }
 state('Getting voice ready');
 const voice=live()&&!rehearsing?$('speaker').value:'local';
 const clipSrc=voice==='local'&&samples[key];
 const parts=clipSrc?[text]:segments(text,voice==='local'?500:1600);
 async function next(){
  if(id!==serial)return;
  const part=parts.shift();
  let src=clipSrc;
  if(!src){
   const cacheKey=voice+'|'+part;
   try{
    if(!live())throw Error('This offline reply is text only.');
    const blob=spoken.get(cacheKey)||await request('voice',{text:part,voice});
    if(id!==serial)return;
    spoken.set(cacheKey,blob);
    if(spoken.size>24)spoken.delete(spoken.keys().next().value);
    src=url=URL.createObjectURL(blob);
   }catch(e){if(id===serial){state();note('Voice unavailable. '+e.message)}return}
  }
  const a=player=new Audio(src);
  const finish=failed=>{
   if(id!==serial||player!==a)return;
   if(url)URL.revokeObjectURL(url);url=null;player=null;
   if(failed){state();note('Press Replay to hear him, or check browser audio permissions.');return}
   if(parts.length){state('Getting voice ready');next()}else state();
  };
  a.onended=()=>finish(false);a.onerror=()=>finish(true);
  try{await a.play();if(id===serial&&player===a)state(rehearsing?'Demo · speaking':'Speaking')}
  catch{finish(true)}
 }
 await next();
}
function respond(id,text,key,sources){
 if(id!==serial)return;
 add(text,false,sources);last={text,key};$('replay').textContent='Replay';speak(id,last);
}
function run(key){
 const id=cancel();gesture(key);respond(id,lines[key],key);
}
function interpret(t){
 t=t.toLowerCase().trim().replace(/[.!?,]+$/,'').replace(/^(hey[, ]+)?(mr\.? )?falcon[, ]+/,'').replace(/^(could you |would you |can you )?(please )?/,'').replace(/[, ]+please$/,'');
 if(/^(?:are you hungry|hungry|want (?:a snack|some food)|snack time)$/.test(t))return 'hungry';
 if(/^(?:roast beef|(?:have|want|here is|here.s) (?:some |a slice of )?roast beef)$/.test(t))return 'beef';
 if(/^(?:(?:look[, ]+|chase |go get |there.s )?(?:the |a |that )?drones?)$/.test(t))return 'drone';
 if(/^(?:do (?:your |a )?)?(?:little )?(double )?(poke|boop)(?:[ ,]+(?:poke|boop|me|twice|again))?$/.test(t))return 'poke';
 if(/^(good ?night|go to sleep|sleep|bedtime|time for bed)$/.test(t))return 'sleep';
 if(/^(wake(?: up)?|hey falcon|good morning|morning)$/.test(t))return 'wake';
 if(/^(tilt(?: your head)?|head tilt|(?:look |be )?curious)$/.test(t))return 'curious';
 if(/^(?:(?:turn |set |switch |make |dim |lower |raise )?(?:(?:on|off) )?(?:(?:the|your) )?(?:light|lamp|brightness|lights)(?: (?:to |at )?(?:[0-9]{1,3} ?(?:%|percent)|on|off|brighter|darker|down|up|dim))?|dim|brighter|darker|lights out)$/.test(t))return 'light';
 return '';
}
async function ask(text,id){
 if(id!==serial)return;
 if(!text.trim())return state();
 add(text,true);const key=interpret(text);const before=+$('lamp').value;
 gesture(key||'chat');
 if(key==='light'){
  const amount=text.match(/\b(\d{1,3})\s*(?:%|percent)/);
  light(/\b(off|out)\b/i.test(text)?0:amount?Math.min(100,+amount[1]):/dim|darker|lower|down/i.test(text)?Math.floor(before*.5):/brighter|raise|up/i.test(text)?Math.min(100,before+20):85);
  return respond(id,'The preview light is at '+$('lamp').value+' percent.');
 }
 if(key&&(!live()||!['hungry','beef','drone'].includes(key)))return respond(id,lines[key],key);
 if(!live()){
  if(/\b(hi|hello|hey)\b/i.test(text))return respond(id,lines.greet,'greet');
  return respond(id,"I'm rehearsing my tricks. Try “Are you hungry?” or “Chase that drone!”");
 }
 const turns=[...historyPairs,{role:'user',content:text}];state('Thinking');
 try{
  const {reply,sources}=await request('ask',{turns,frontier:$('mode').value==='astra'});if(id!==serial)return;
  historyPairs=[...turns,{role:'assistant',content:reply}].slice(-24);respond(id,reply,null,sources);
 }catch(e){if(id===serial){state();note(e.message+' Your message is back in the box.');if(!$('draft').value)$('draft').value=text}}
}
$('form').onsubmit=e=>{
 e.preventDefault();const text=$('draft').value.trim();if(!text||$('submit').disabled)return;
 $('draft').value='';ask(text,cancel());
};
$('draft').onkeydown=e=>{if(e.key==='Enter'&&!e.shiftKey&&!e.isComposing){e.preventDefault();$('form').requestSubmit()}};
$('try').onclick=()=>{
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
$('art').onclick=()=>run('poke');
for(const el of document.querySelectorAll('[data-act]'))el.onclick=()=>run(el.dataset.act);
$('stop').onclick=()=>{cancel();action=''};
$('replay').onclick=()=>{if(muted)$('mute').click();speak(cancel(),last)};
$('mute').onclick=()=>{
 muted=!muted;$('mute').setAttribute('aria-pressed',muted);$('mute').textContent=muted?'Unmute':'Mute';
 if(muted&&['Speaking','Getting voice ready','Demo · speaking'].includes(phase))cancel();
};
function clearChat(){
 cancel();spoken.clear();hungryAt=Infinity;historyPairs=[];$('thread').replaceChildren();$('draft').value='';last={text:lines.greet,key:'greet'};add(lines.greet);$('replay').textContent='Hear his voice';
 $('privacy').textContent=(live()?'Live chat sends your message and up to 12 recent exchanges to OpenAI. Current questions may use paid web search. Talk records for up to 20 seconds. Only Send voice uploads audio. API charges apply. Astra may cost more. Paid voices send reply text to OpenAI for speech.':'Scripted demo. Gestures and chat stay on this device.')+' AI voice · Lamp and head motion are simulated.';
}
$('reset').onclick=clearChat;
let previousMode='demo';
$('mode').onchange=()=>{
 if(!live()||previousMode==='demo')clearChat();else cancel();
 previousMode=$('mode').value;
};
async function sendClip(){
 const blob=clip;clip=null;
 const id=cancel();state('Transcribing');
 try{
  const {text}=await request('transcribe',blob,blob.type.split(';')[0]);
  if(serial!==id)return;
  if(!text.trim()){state();note('No words heard. Try again or type.');return}
  await ask(text,id);
 }catch(e){if(id===serial){state();note(e.message+' You can type instead.')}}
}
function finish(send){
 if(!rec||rec.state==='inactive')return;
 clearTimeout(timer);rec.wantSend=send;state('Finishing clip');rec.stop();stopTracks();
}
$('mic').onclick=async()=>{
 if(!live())return;
 if(clip)return sendClip();
 if(rec)return finish(true);
 const id=cancel();gesture('chat');state('Opening mic');
 try{
  const s=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:true}});
  if(id!==serial){s.getTracks().forEach(t=>t.stop());return}
  stream=s;
  const type=['audio/webm;codecs=opus','audio/mp4','audio/ogg;codecs=opus','audio/webm'].find(t=>MediaRecorder.isTypeSupported(t));
  if(!type)throw Error();
  const parts=[],r=rec=new MediaRecorder(s,{mimeType:type,audioBitsPerSecond:64000});
  r.ondataavailable=e=>{if(serial===id&&e.data.size)parts.push(e.data)};
  r.onerror=()=>{if(serial===id){cancel();note('Recording interrupted. Please try again.')}};
  r.onstop=()=>{
   if(serial!==id)return;stopTracks();clearTimeout(timer);rec=null;
   clip=new Blob(parts,{type});
   if(!clip.size||clip.size>2500000){cancel();note('Try a shorter recording.');return}
   if(r.wantSend)sendClip();else{state('Clip ready');note('Recording stopped. Send the clip or discard it.')}
  };
  r.start();state('Recording');note('Recording locally for up to 20 seconds. Send voice to share or Discard to delete.');
  timer=setTimeout(()=>{if(serial===id)finish(false)},20000);
 }catch{if(serial===id){cancel();note('Microphone unavailable. Check browser permission or type instead.')}}
};
$('listen').onclick=async()=>{
 const id=cancel();gesture('chat');state('Checking wake word');
 function fail(){if(serial===id){cancel();note('On-device English recognition is unavailable here. Try Wake up instead.')}}
 try{
  if(await SR.available({langs:['en-US'],processLocally:true})!=='available')return fail();
  if(serial!==id)return;
  let w=wake=new SR();w.processLocally=true;if(!w.processLocally)return fail();
  w.continuous=true;w.interimResults=false;w.lang='en-US';
  w.onerror=fail;w.onend=()=>{if(id===serial){cancel();note('Wake word is off.')}};
  w.onresult=e=>{
   if(serial!==id)return;
   for(let n=e.resultIndex;n<e.results.length;n++){
    const m=e.results[n][0].transcript.match(/\bhey[ ,]+(?:mr\.? )?falcon\b[,.! ]*(.*)/i);
    if(m){cancel();gesture('wake');state();if(m[1]&&!$('draft').value)$('draft').value=m[1].slice(0,600);
     note('Awake! Mic off. Review any words in the box before sending.');break}
   }
  };
  w.start();state('Listening for wake word');note('Say “Hey Falcon” within 30 seconds. Local only. Any following words go into the draft.');
  timer=setTimeout(()=>{if(serial===id){cancel();note('Wake word is off.')}},30000);
 }catch{fail()}
};
document.addEventListener('visibilitychange',()=>{if(document.hidden)cancel()});
window.addEventListener('pagehide',cancel);
document.addEventListener('keydown',e=>{if(e.key==='Escape')$('stop').click()});
clearChat();
if(location.origin==='http://127.0.0.1:8794'){
 fetch('/status').then(r=>r.json()).then(info=>{
  if(info.live){$('online').disabled=$('astra').disabled=false;if(serial===1&&!$('draft').value){previousMode=$('mode').value='live';clearChat()}}
  else note('Live chat needs OPENAI_API_KEY in the server environment.');
 }).catch(()=>note('Server unavailable. You can still try the offline demo.'));
}
