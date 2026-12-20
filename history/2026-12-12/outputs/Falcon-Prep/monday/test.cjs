const {JSDOM}=require('jsdom'),assert=require('node:assert/strict'),fs=require('fs');
const page=fs.readFileSync(__dirname+'/Probe.html','utf8');
let release,timer,clock=0;
function open(){
 return new JSDOM(page,{runScripts:'dangerously',pretendToBeVisual:true,beforeParse(w){
  w.TextDecoder=TextDecoder;w.performance.now=()=>clock;w.setInterval=f=>{timer=f};
  w.navigator.serial={requestPort:async()=>({open:async o=>assert.equal(o.baudRate,115200),
  readable:{getReader:()=>({read:()=>new Promise(r=>release=r),cancel:async()=>release({done:true}),releaseLock(){}})},close:async()=>{}})};
 }}).window
}
let w=open(),$=s=>w.document.getElementById(s);
$('demo').click();assert.equal($('angle').textContent,'1.05°');assert.equal($('valid').textContent,'32');assert.equal($('range').textContent,'0.000° span');assert($('connect').disabled);w.close();
w=open();$('paste').value='FENC1,0,100,OK,6,32\nFENC1,1,150,OK,4090,32';$('load').click();assert.equal($('angle').textContent,'-1.05°');w.close();
const next=()=>new Promise(r=>setImmediate(r));
async function send(data){release({value:new TextEncoder().encode(data),done:false});await next()}
(async()=>{
 w=open();$('connect').click();await next();
 await send('boot\r\nFENC1,0,100,OK,4');await send('090,32\r\nFENC1,1,150,OK,6,32\n');
 assert.equal($('angle').textContent,'1.05°');$('zero').click();assert.equal($('angle').textContent,'0.00°');
 await send('FENC1,3,250,OK,4090,32\n');assert.equal($('gaps').textContent,'1');assert.equal($('angle').textContent,'0.00°');
 await send('FENC1,4,300,WEAK,-1,48\n');assert.equal($('field').textContent,'Field too weak');assert($('zero').disabled);
 await send('FENC1,5,350,OK,4096,32\nFENC1,6,400,OK,10,0\n');assert.equal($('bad').textContent,'3');
 await send('FENC1,7,450,OK,1024,32\n');clock=501;timer();assert.equal($('field').textContent,'No fresh reading');assert($('zero').disabled);
 await send('FENC1,8,500,OK,2048,32\n');assert.equal($('angle').textContent,'0.00°');
 $('connect').click();await next();assert.equal($('field').textContent,'USB disconnected');assert(!$('save').disabled);
 console.log('Demo, paste, simulated USB, wraparound, zero, dropped readings, bad status, stale data and disconnect passed.');
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>w.close());
