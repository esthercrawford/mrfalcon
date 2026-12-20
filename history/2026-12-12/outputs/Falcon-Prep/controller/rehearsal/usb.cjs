// Replay reports captured from the native controller loop through a fake Web Serial connection.
const fs=require('fs'),{JSDOM}=require('jsdom'),assert=require('node:assert/strict');
const [name,lcd,lamp,f]=JSON.parse(fs.readFileSync(0,'utf8'));
const dir=__dirname+'/../../console/';
const w=new JSDOM(fs.readFileSync(dir+'index.html','utf8'),{runScripts:'outside-only',pretendToBeVisual:true,url:'http://127.0.0.1:8787/'}).window;
w.TextEncoder=TextEncoder;w.TextDecoder=TextDecoder;
let now=0,read,watch;
const writes=[],wait=()=>new Promise(resolve=>setImmediate(resolve));
w.performance.now=()=>now;w.setInterval=fn=>{watch=fn};
const reader={read:()=>new Promise(resolve=>{read=resolve}),cancel:async()=>read({done:true}),releaseLock(){}};
const writer={write:async data=>writes.push(new TextDecoder().decode(data)),releaseLock(){}};
w.navigator.serial={requestPort:async()=>({open:async opts=>assert.equal(opts.baudRate,115200),close:async()=>{},
 readable:{getReader:()=>reader},writable:{getWriter:()=>writer}})};
const id=k=>w.document.getElementById(k),click=k=>id(k).click();
async function receive(data){
 for(let i=0;i<data.length;i+=7){
  read({done:false,value:new TextEncoder().encode(data.slice(i,i+7))});await wait();
 }
}
const report=key=>receive(f[key]+'\n');
w.eval(fs.readFileSync(dir+'app.js','utf8'));
(async()=>{
 click('align');assert(!id('targets').hidden);click('align');assert(id('targets').hidden);
 click('connect');await wait();
 assert(id('align').disabled);await w.dispatch('LIGHT 55');assert(!writes.length);
 await receive('x'.repeat(240)+f.tap+'\nFALCON2 95 0 0 1 1 1 0 1\nFALCON2 55 0 0 0 2 1 0 0\n');
 assert.equal(id('mode').textContent,'Waiting for board');
 await report('boot');
 assert.equal(id('mode').textContent,'USB · Lamp '+(lamp?'enabled':'sim')+' · Eyes '+(lcd?'enabled':'sim'));
 await report('tap');assert.equal(id('pct').textContent,'55%');
 await receive(f.error+'\r\n');assert.match(id('msg').textContent,/rejected/);
 await report('stopped');assert.equal(id('pct').textContent,'0%');
 assert.equal(id('align').disabled,!lcd);click('align');
 if(lcd){
  assert.equal(writes.at(-1),'ALIGN\n');await report('align');assert(!id('targets').hidden);
  await w.dispatch('POKE');assert.equal(writes.at(-1),'ALIGN\n');
  click('align');assert.equal(writes.at(-1),'FACE\n');await report('restored');assert(id('targets').hidden);
 }else assert.equal(writes.length,0);
 assert.equal(id('eyeShow').disabled,!lcd);
 if(lcd){
  click('eyeShow');assert.equal(writes.at(-1),'EYESHOW\n');
  await receive('EYES1 START\n');assert(id('eyeShow').disabled&&!id('eyeEnd').disabled);
  await receive('EYES1 DONE 118 32000 16000 0\n');assert.match(id('eyeStats').textContent,/32.0 ms/);
  click('eyeIdle');assert.equal(writes.at(-1),'EYEIDLE\n');
  click('eyeEnd');assert.equal(writes.at(-1),'FACE\n');
 }
 await report('quiet');assert.equal(id('quiet').textContent,'Resume gestures');
 click('connect');await wait();assert.equal(id('mode').textContent,'Offline simulation');
 click('connect');await wait();await report('quiet');assert.equal(id('quiet').textContent,'Resume gestures');
 click('quiet');assert.equal(writes.at(-1),'RESUME\n');await report('ready');
 await w.dispatch('LIGHT 55');assert.equal(writes.at(-1),'LIGHT 55\n');
 now+=1600;await w.dispatch('LIGHT 80');assert.equal(writes.at(-1),'LIGHT 55\n');
 assert(id('align').disabled);click('stop');assert.equal(writes.at(-1),'STOP\n');
 await report('ready');now+=1600;watch();assert.match(id('mode').textContent,/Stale/);
 await receive('FALCON1 20 0 0 0 1 1\r\n');assert(id('align').disabled);
 click('connect');await wait();assert.equal(id('pct').textContent,'0%');
 console.log(name+' · native loop and simulated USB checks passed');
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>w.close());
