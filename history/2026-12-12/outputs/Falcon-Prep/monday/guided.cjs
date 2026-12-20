const fs=require('fs'),{JSDOM}=require('jsdom'),assert=require('node:assert/strict');
const page=fs.readFileSync(__dirname+'/Probe.html','utf8');
let clock=0,timer,release,w,download,blob;
function setup(axis){
 w=new JSDOM(page,{runScripts:'dangerously',pretendToBeVisual:true,beforeParse(x){
  x.TextDecoder=TextDecoder;x.performance.now=()=>clock;x.setInterval=f=>timer=f;
  x.navigator.serial={requestPort:async()=>({open:async()=>{},readable:{getReader:()=>({read:()=>new Promise(r=>release=r),cancel:async()=>release({done:true}),releaseLock(){}})},close:async()=>{}})};
  x.URL.createObjectURL=b=>{blob=b;return 'blob:fake'};
  x.HTMLAnchorElement.prototype.click=function(){download=this.download};
 }}).window;
 $('unit').value=axis;$('unit').onchange();
}
const $=s=>w.document.getElementById(s),tick=()=>new Promise(r=>setImmediate(r));
async function getReport(){
 $('report').click();
 const file=new w.FileReader();
 const t=await new Promise(resolve=>{file.onload=()=>resolve(file.result);file.readAsText(blob)});
 const rows=t.split('\n').map(r=>r.split(','));
 assert(rows.every(r=>r.length===rows[0].length));return rows;
}
let seq=0,t=0;
async function hold(offset=0,count=21){
 let s='';for(let i=0;i<count;i++){
  t=(t+50)>>>0;s+='FENC1,'+seq+++','+t+',OK,'+((4090+offset+4096)%4096)+',32\n';
 }
 release({value:new TextEncoder().encode(s),done:false});await tick()
}
function capture(){assert.equal($('mark').disabled,false);$('mark').click()}
(async()=>{
 for(const [axis,angle] of [['Nod','7.998'],['Turn','15.029']]){
  setup(axis);$('practice').click();for(let j=0;j<15;j++)capture();
  assert($('mark').disabled);const r=await getReport();assert.equal(r.length,4);
  assert.equal(r[3][1],'Practice');assert.equal(r[3][5],angle);assert.equal(r[3][7],'-'+angle);
  assert.equal(r[3][8],'0.000');assert.equal(r[3][11],'Follows marks');assert.equal(download,'Trials-Falcon-Practice-'+axis+'.csv');w.close()
 }
 setup('Turn');$('connect').click();await tick();
 t=4294967000;await hold(0,20);assert($('mark').disabled);await hold(0,1);capture();
 assert($('zero').disabled);assert($('mark').disabled);
 for(const offset of [-171,1,171,-2]){await hold(offset);capture()}
 await hold();capture();seq++;await hold(1,1);assert($('mark').disabled);
 await hold();capture();t+=200;await hold(1,1);assert($('mark').disabled);
 await hold();capture();clock+=550;timer();assert($('mark').disabled);
 await hold();capture();release({value:new TextEncoder().encode('FENC1,'+seq+++','+(t+=50)+',WEAK,-1,48\n'),done:false});await tick();
 await hold();capture();$('connect').click();await tick();
 const r=await getReport();assert.equal(r[1][11],'Reversed sign');assert.equal(r[1][6],'0.088');assert.equal(r[1][8],'-0.176');
 assert.deepEqual(r.slice(2).map(a=>a[9]),['Sequence break','Board time gap','No fresh reading','Field too weak','USB disconnected']);
 assert(r.slice(2).every(a=>a[2]==='2'));assert.equal(download,'Trials-Falcon-USB-Turn.csv');
 console.log('Passed both axes, rehearsal labels, CSV, reversed direction, two signed returns, wraparound, minimum dwell, sequence, board time, stale, field and disconnect interruptions.');
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>w.close());
