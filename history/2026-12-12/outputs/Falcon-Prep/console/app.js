const $=id=>document.getElementById(id),note=s=>$('msg').textContent=s;
function balance(){
 const [m,y,z]=['mass','y','z'].map(k=>$(k).valueAsNumber);
 if(!(m>0&&Number.isFinite(y+z)))return $('result').textContent='Check all three values.';
 const a=Math.atan2(-z,y)*180/Math.PI;
 const values=[-10,12,a,a-180,a+180].filter(d=>d>=-10&&d<=12).map(d=>{
 const t=d*Math.PI/180;return Math.abs(y*Math.cos(t)-z*Math.sin(t))*m*.00980665});
 const maximum=Math.max(...values);
 $('result').textContent=maximum.toFixed(2)+' mN·m peak  /  '+(maximum>7?'Over target. Hold powered tests.':'Within static target only.');
}
$('balance').oninput=balance;balance();
let yaw=0,pitch=0,light=0,move=null,port,reader,writer,busy=false,last=0,live=false;
let v2=false,panels=false,aligning=false,inMotion=false,alignTimer=0;
let eyeRunning=false;
function eyeControls(){
 const ready=!!(port&&live&&v2&&panels&&!busy&&!quiet&&!aligning&&!inMotion);
 $('eyeShow').disabled=$('eyeIdle').disabled=!ready||eyeRunning;
 $('eyeEnd').disabled=!ready;
}
for(const [id,c] of [['eyeShow','EYESHOW'],['eyeIdle','EYEIDLE'],['eyeEnd','FACE']]){
 $(id).onclick=()=>{if(!$(id).disabled)dispatch(c)};
}
function fitState(on){
 aligning=on;eyeControls();$('targets').hidden=!on;
 $('align').disabled=eyeRunning||quiet||busy||!!move||!!(port&&(!live||!v2||!panels||inMotion));
 $('align').textContent=on?'Restore eyes':(port?'Align screens · 10 s':'Preview targets · 10 s');
 $('fitInfo').textContent=port?(live&&v2&&panels?'Check both panels from the front. The pattern clears after ten seconds.':'Requires a live connection with updated eye firmware.'):'Preview only. Use the eyes firmware to check physical panels.';
}
$('align').onclick=()=>dispatch(aligning?'FACE':'ALIGN');
let quiet=false,auto=false,fade=null,effect=0;
const poses={LEFT:[-15,0],RIGHT:[15,0],CENTER:[0,0],READ:[0,-8],UP:[0,-5],DOWN:[0,8],THINK:[0,-6],LISTEN:[0,-3]};
const demo=['MORNING','SLEEPY','NIGHT'];
function draw(){
 fitState(aligning);
 $('head').setAttribute('transform','rotate('+pitch+')');
 $('readout').textContent='Yaw '+yaw.toFixed(1)+'°    /    Nod '+pitch.toFixed(1)+'°';
 $('dot').style.left=(50+3*yaw)+'%';$('dot').style.top=(50+5*pitch)+'%';
 $('pct').textContent=light+'%';if(!$('level').matches(':active'))$('level').value=light;
 $('pupil').setAttribute('transform','translate('+(yaw*.16)+' '+(pitch*.2)+')');
 $('lamp').style.opacity=.28+.0072*light;
 $('quiet').textContent=quiet?'Resume gestures':'Quiet mode';
 $('auto').textContent=auto?'Idle blinks on':'Idle blinks off';
 document.querySelector('figure').style.background='radial-gradient(ellipse at 50% 70%,rgba(255,191,90,'+light/150+'),transparent 65%),#243d53';
}
function lids(closed){
 $('eyes').textContent=closed?'— —':'● ●';
 $('openEye').style.display=closed?'none':'';
 $('closedEye').style.display=closed?'':'none';
}
function blink(ms=150){
 clearTimeout(effect);lids(true);effect=setTimeout(()=>lids(false),ms);
}
function idle(){
 if(auto&&!aligning&&!quiet&&!port&&!move&&!document.hidden)blink(125+Math.random()*60);
 setTimeout(idle,3600+Math.random()*4900);
}
$('auto').onclick=()=>{if(!quiet&&!port){auto=!auto;draw()}};
$('quiet').onclick=()=>dispatch(quiet?'RESUME':'QUIET');
draw();idle();
function interpolate(t){const u=Math.min(1,Math.max(0,t));return u**3*(10-15*u+6*u*u)}
function animate(t){
 if(!move)return;
 while(move.seq.length && t>=move.start+move.ms){
  const [x,y,ms]=move.seq.shift();move.a=move.x;move.b=move.y;move.x=x;move.y=y;move.start+=move.ms;move.ms=ms;
 }
 const {a,b,x,y,start,ms}=move,k=interpolate((t-start)/ms);
 yaw=a+(x-a)*k;pitch=b+(y-b)*k;
 if(fade)light=Math.round(fade.from+(fade.to-fade.from)*interpolate((t-fade.start)/fade.ms));
 draw();
 if(t-start<ms)requestAnimationFrame(animate);
 else {if(fade?.to===0)lids(true);fade=null;move=null;fitState(false);}
}
function preview(c){
 if(move)return note('Finish this gesture first.');
 const seq=[];let a=yaw,b=pitch;
 function add(x,y,d){
  if(x!==a&&y!==b){if(b!==0)add(a,0);if(x!==a&&y!==b)add(x,b);}
  const ms=d||Math.ceil(x!==a?Math.max(1600,1600*Math.abs(x-a)/15):Math.max(1000,1000*Math.abs(y-b)/12));
  seq.push([x,y,ms]);a=x;b=y;
 }
 if(c==='POKE'){
  if(yaw||pitch)return note('Center first, then try Poke poke.');
  for(const [y,d] of [[8,1000],[-4,1000],[-4,105],[6,1000],[-3,1000],[-3,155],[0,1000]])add(0,y,d);
 }else if(c==='MORNING'){add(0,-5);add(0,0);blink(370)}
 else if(c==='NIGHT'||c==='SLEEPY'){add(0,7);blink(c==='NIGHT'?590:720)}
 else if(poses[c])add(...poses[c]);else return;
 const start=performance.now();
 if(c==='MORNING'||c==='NIGHT')fade={start,ms:seq.reduce((s,v)=>s+v[2],0),from:light,to:c==='MORNING'?55:0};
 if(!demo.includes(c))lids(false);
 const [x,y,ms]=seq.shift();move={a:yaw,b:pitch,x,y,ms,start,seq};requestAnimationFrame(animate);
}
async function dispatch(c){
 note('');
 if(busy)return note('USB connection changing.');
 if(c==='QUIET'||c==='STOP'){
  clearTimeout(alignTimer);fitState(false);auto=false;move=null;fade=null;clearTimeout(effect);lids(false);stopMic();window.speechSynthesis?.cancel();
 }
 if(port&&live&&performance.now()-last>1500)stale();
 if(port&&!live&&c!=='STOP')return note('Waiting for board status.');
 if(aligning&&!['QUIET','STOP','FACE'].includes(c)&&!c.startsWith('LIGHT'))return note('Restore eyes before a gesture.');
 if(c==='QUIET')quiet=true;
 if(c==='RESUME')quiet=false;
 if(quiet&&!['QUIET','STOP','RESUME'].includes(c)&&!c.startsWith('LIGHT'))return note('Resume gestures to move or blink.');
 if(eyeRunning&&!['STOP','QUIET','FACE'].includes(c)&&!c.startsWith('LIGHT'))return note('End the eye routine before another gesture.');
 if(port&&demo.includes(c))return note('This routine is available offline only.');

 if(port){
  if(!writer||(!live&&c!=='STOP'))return note('Waiting for board status.');
  try{await writer.write(new TextEncoder().encode(c+'\n'));
   if(eyeRunning&&['FACE','STOP','QUIET'].includes(c)){
    eyeRunning=false;
    if($('eyeStats').textContent.startsWith('Running'))$('eyeStats').textContent='End requested. Check the panels for confirmation.';
   }
   draw()}catch{note('USB error. Verify the board directly.')}return;
 }
 if(c==='ALIGN'||c==='FACE'){
  if(move)return note('Finish this gesture first.');
  clearTimeout(alignTimer);fitState(c==='ALIGN');
  if(aligning)alignTimer=setTimeout(()=>fitState(false),10000);
  return;
 }
 if(c==='STOP')light=0;
 if(c.startsWith('LIGHT')){fade=null;light=Number(c.slice(6));lids(false)}
 if(c==='BLINK')blink();
 if(poses[c]||demo.includes(c)||c==='POKE')preview(c);
 draw();
}
document.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>dispatch(b.dataset.c));
$('level').onchange=e=>dispatch('LIGHT '+e.target.value);
function statusLine(s){
 s=s.replace(/\r$/,'');
 if(port&&live&&v2&&panels&&s.startsWith('EYES1 ')){
  if(s==='EYES1 START'){
   eyeRunning=true;$('eyeStats').textContent='Running the 16 second panel check…';fitState(aligning);
  }
  const r=s.match(/^EYES1 (DONE|CANCEL) (\d{1,5}) (\d{1,10}) (\d{1,10}) (\d{1,5})$/);
  if(r){
   eyeRunning=false;fitState(aligning);
   $('eyeStats').textContent=(r[1]==='DONE'?'Finished':'Canceled')+' · '+r[2]+' changed pairs · peak pair '+(+r[3]/1000).toFixed(1)+' ms · peak first panel '+(+r[4]/1000).toFixed(1)+' ms · '+r[5]+' pairs at or above 50 ms. Check both screens visually.';
  }
  return;
 }
 if(s==='ERR')return note('Command rejected by controller.');
 const parts=s.split(' '),version=parts.shift(),modern=version==='FALCON2';
 if(!modern&&version!=='FALCON1')return;
 if(parts.length!==(modern?8:6)||!/^\d{1,3}$/.test(parts[0])||
   !parts.slice(1,3).every(x=>/^-?\d{1,2}(?:\.\d{1,2})?$/.test(x))||
   !parts.slice(3).every(x=>/^[01]$/.test(x)))return;
 const [l,a,b,m,lamp,lcd,q,align]=parts.map(Number);
 if(l>100||Math.abs(a)>15||Math.abs(b)>8||align&&(!lcd||q||m)||q&&m)return;
 live=true;last=performance.now();light=l;yaw=a;pitch=b;v2=modern;panels=!!lcd;inMotion=!!m;
 if(modern){
  if(q)eyeRunning=false;
  if(q&&!quiet){stopMic();window.speechSynthesis?.cancel()}
  quiet=!!q;aligning=!!align;
 }
 $('linkState').textContent=(modern?'USB v2':'USB v1')+' · '+(quiet?'Quiet':m?'Pose in progress':align?'Targets active':'Ready');
 $('mode').textContent='USB · Lamp '+(lamp?'enabled':'sim')+' · Eyes '+(lcd?'enabled':'sim');draw();
}
function endEyeSession(){
 eyeRunning=false;$('eyeStats').textContent='No current panel report. Check the board directly.';
}
function stale(){
 endEyeSession();
 live=false;fitState(false);$('linkState').textContent='Status expired';
 $('mode').textContent='Stale USB data · check board';
}
setInterval(()=>{if(port&&live&&performance.now()-last>1500)stale()},250);
$('connect').onclick=async()=>{
 if(busy)return;
 if(port){await reader?.cancel();return}
 if(!navigator.serial)return note('Use a Web Serial browser on localhost.');
 busy=true;move=null;fade=null;auto=false;quiet=false;stopMic();
 live=v2=panels=inMotion=false;clearTimeout(alignTimer);fitState(false);clearTimeout(effect);lids(false);
 try{
 port=await navigator.serial.requestPort();await port.open({baudRate:115200});
 reader=port.readable.getReader();writer=port.writable.getWriter();busy=false;
 $('connect').textContent='Disconnect';$('mode').textContent='Waiting for board';
 $('linkState').textContent='Waiting for status';fitState(false);
 const decoder=new TextDecoder();let pending='',discard=false;
 while(true){
 const {value,done}=await reader.read();if(done)break;
 for(const ch of decoder.decode(value,{stream:true})){
  if(ch==='\n'){
   if(!discard)statusLine(pending);
   pending='';discard=false;
  }else if(pending.length<128)pending+=ch;
  else discard=true;
 }
 }
 }catch{note('USB unavailable or disconnected. Check lamp locally.')}
 finally{endEyeSession();busy=true;reader?.releaseLock();writer?.releaseLock();await port?.close().catch(()=>{});port=reader=writer=null;live=busy=quiet=false;
 v2=panels=inMotion=aligning=false;$('linkState').textContent='No device connected';
 $('connect').textContent='Connect USB';$('mode').textContent='Offline simulation';light=yaw=pitch=0;draw()}
};
const SR=window.SpeechRecognition||window.webkitSpeechRecognition;
let mic=null,turn=0,wakeClock=0;
const notice=s=>$('notice').textContent=s;
function stopMic(message){
 turn++;clearTimeout(wakeClock);
 const r=mic;mic=null;
 if(r)try{r.onend=r.onresult=r.onerror=null;r.abort()}catch{}
 $('mute').disabled=true;$('dictate').disabled=!SR;$('wake').disabled=!SR;
 if(typeof message==='string')notice(message);else if(r)notice('Microphone stopped.');
}
function wakePhrase(s){return /^\s*(?:hey[ ,]+)?(?:mister |mr\.? )?falcon\b[ ,.!?]*(.*)$/i.exec(s)}
async function listen(wake){
 if(quiet)return notice('Quiet mode is on.');
 if(!SR||mic||document.hidden)return;
 stopMic();const token=turn;
 const r=new SR();mic=r;r.lang='en-US';r.continuous=wake;r.interimResults=false;
 $('mute').disabled=false;$('dictate').disabled=$('wake').disabled=true;
 try{
  if(wake){
   if(!('processLocally' in r)||!SR.available)throw Error();
   r.processLocally=true;
   const availability=await SR.available({langs:['en-US'],processLocally:true});
   if(token!==turn)return;
   if(!r.processLocally||availability!=='available')throw Error();
  }
  r.onerror=()=>stopMic('No speech received or microphone unavailable.');
  r.onend=()=>stopMic('Listening stopped.');
  r.onresult=e=>{
   if(token!==turn)return;
   for(let i=e.resultIndex||0;i<e.results.length;i++){
    if(!e.results[i].isFinal)continue;
    const s=e.results[i][0].transcript.trim(),m=wake?wakePhrase(s):null;
    if(wake&&!m)continue;
    const text=wake?m[1]:s;
    if(wake&&!port&&!move&&!aligning){blink();preview('LISTEN')}
    $('question').value=text.slice(0,600);
    stopMic(text?'Review the text, then Send.':'I heard you. Dictate or type your question.');return;
   }
  };
  r.start();notice(wake?'Local mic on for up to 30 seconds. Say “Hey Falcon” followed by your question.':'Listening once. Press Mic off to cancel.');
  wakeClock=setTimeout(()=>stopMic('Microphone timed out.'),30000);
 }catch{stopMic(wake?'Local wake needs on-device US English recognition. No cloud fallback.':'Dictation unavailable. Type instead.')}
}
$('dictate').onclick=()=>listen(false);$('wake').onclick=()=>listen(true);$('mute').onclick=()=>stopMic('Microphone off.');
document.addEventListener('visibilitychange',()=>{if(document.hidden){stopMic();window.speechSynthesis?.cancel()}});
window.addEventListener('pagehide',()=>stopMic());stopMic();
$('ask').disabled=location.protocol!=='http:';if($('ask').disabled)$('notice').textContent='Run server.py for optional replies.';
$('ask').onclick=async()=>{
 stopMic();const q=$('question').value.trim();if(!q)return;
 $('ask').disabled=true;$('speak').disabled=true;$('answer').textContent='';$('notice').textContent='Thinking…';
 try{const r=await fetch('/ask',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({q})});
 const data=await r.json();$('answer').textContent=data.reply;$('notice').textContent=data.error||'';$('speak').disabled=!r.ok||!window.speechSynthesis}
 catch{$('notice').textContent='Check local server.'}finally{$('ask').disabled=false}
};
$('speak').onclick=()=>{if(quiet)return;stopMic();speechSynthesis.cancel();speechSynthesis.speak(new SpeechSynthesisUtterance($('answer').textContent))};
