const fs=require('fs'),{JSDOM}=require('jsdom'),assert=require('node:assert/strict');
const page=fs.readFileSync(__dirname+'/index.html','utf8');
const wait=()=>new Promise(r=>setImmediate(r));
let w,$,now=0,read,step,timers,writes,closed,requests,audio,voice,lastPose;
const good='FALCON2 0 0.00 0.00 0 0 1 0 0\n';
function setup(){
 now=0;timers={};writes=[];closed=0;requests=[];audio=null;
 w=new JSDOM(page,{runScripts:'outside-only',pretendToBeVisual:true,url:'http://127.0.0.1:8794/'}).window;
 $=s=>w.document.getElementById(s);
 w.performance.now=()=>now;w.TextDecoder=TextDecoder;w.TextEncoder=TextEncoder;
 w.Falcon3D={puppy:()=>p=>lastPose=p};
 w.requestAnimationFrame=fn=>{w.frame=fn};w.setInterval=f=>{step=f};
 w.setTimeout=(f,ms)=>{timers[ms]=f;return ms};w.clearTimeout=n=>delete timers[n];
 w.Audio=class {async play(){audio=this}pause(){audio=null}};
 w.navigator.serial={requestPort:async()=>({
  open:async o=>assert.equal(o.baudRate,115200),close:async()=>closed++,
  readable:{getReader:()=>({read:()=>new Promise(r=>read=r),cancel:async()=>read({done:true}),releaseLock(){}})},
  writable:{getWriter:()=>({write:async b=>{writes.push(new TextDecoder().decode(b))},releaseLock(){}})}
 })};
 w.fetch=async (url,opt)=>{
  if(url==='/status')return {json:async()=>({live:true})};
  requests.push(url);
  if(url==='/voice')return {ok:true,blob:async()=>new w.Blob(['sound'])};
  await new Promise(r=>voice=r);
  return {ok:true,json:async()=>({reply:'LOOK 4\nLIGHT 99\nPOKE'})}
 };
 w.URL.createObjectURL=()=>'/mock.wav';w.URL.revokeObjectURL=()=>{};
 w.eval(page.split('<script>').at(-1).split('</script>')[0]);
}
async function open(){
 await wait();$('linkEyes').click();await wait();assert(!writes.length);
}
async function feed(data){
 for(let i=0;i<data.length;i+=9){read({value:new TextEncoder().encode(data.slice(i,i+9)),done:false});await wait();if(closed)break}
}
async function clock(ms){
 now=ms;w.frame(ms);step();await wait();
}
async function echo(t){
 now=t;
 await feed(good+'FLOOK1 1 '+(writes.at(-1)?.[5]||0)+'\r\n');await clock(now);
}
(async()=>{
 setup();await open();await feed(good);await clock(80);assert(!writes.length);
 await echo(160);assert.equal(writes.at(-1),'LOOK 0\n');
 $('try').click();await echo(240);assert.equal(writes.at(-1),'LOOK 1\n');
 await echo(640);assert(lastPose.dilation>1);await echo(1200);await echo(1800);
 now=2310;timers[2150]();await echo(2400);assert.equal(writes.at(-1),'LOOK 2\n');
 await echo(3000);assert(lastPose.gaze>0&&lastPose.glance>0);await echo(3550);
 now=4060;timers[1750]();await wait();await echo(4160);
 assert.equal(writes.at(-1),'LOOK 3\n');assert(audio);assert(!requests.length);
 $('stop').click();await echo(4250);assert.equal(writes.at(-1),'LOOK 0\n');assert(!audio);
 $('draft').value='Say hello';$('submit').click();await echo(4400);assert.equal(writes.at(-1),'LOOK 2\n');
 voice();await wait();await echo(4560);assert.equal(writes.at(-1),'LOOK 3\n');assert.deepEqual(requests,['/ask','/voice']);
 audio.onended();await echo(4740);assert.equal(writes.at(-1),'LOOK 0\n');
 assert(!writes.includes('LOOK 4\n'));assert(writes.every(t=>/^LOOK [0-7]\n$/.test(t)));
 for(const [key,id] of [['poke',4],['sleep',5],['wake',6],['curious',7]]){
  w.document.querySelector('[data-act="'+key+'"]').click();await wait();await echo(now+120);assert.equal(writes.at(-1),'LOOK '+id+'\n')
 }
 const n=writes.length;await clock(now+1200);assert.equal(closed,1);assert.equal(writes.length,n);w.close();
 for(const invalid of [good.replace('0 0 1 0 0','0 1 1 0 0'),good.replace('1 0 0','1 1 0'),'FLOOK1 0 0\n','FALCON1 0 0 0 0 0 1\n','ERR\n']){
  setup();await open();await feed(invalid);assert(closed&&!writes.length);w.close();
 }
 setup();await open();await echo(50);await clock(510);await clock(1020);
 assert(closed);w.close();
 setup();await open();await echo(50);$('try').click();await echo(150);$('stop').click();assert(!timers[2150]);
 Object.defineProperty(w.document,'hidden',{value:true});w.document.dispatchEvent(new w.Event('visibilitychange'));await wait();assert(closed);w.close();
 console.log('Passed conversation rehearsal, live mock, injected reply text isolation, gestures, expired / unconfirmed / wrong board, cancellation and hidden tab.');
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>w.close());
