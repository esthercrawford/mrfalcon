const {JSDOM}=require('jsdom'),fs=require('fs'),assert=require('node:assert/strict');
let step,ms=1;
const w=new JSDOM(fs.readFileSync(__dirname+'/Lab.html','utf8'),{runScripts:'dangerously',pretendToBeVisual:true,beforeParse(w){w.requestAnimationFrame=f=>step=f}}).window;
const $=x=>w.document.getElementById(x),click=x=>$(x).click(),btn=i=>$('commands').children[i];
const tick=n=>{while(n>0){let dt=Math.min(n,80);step(ms+=dt);n-=dt}};
const fault=k=>{$('fault').selectedIndex=k;$('fault').onchange()};
const state=s=>assert.equal($('state').textContent,s);
const start=()=>{click('check');tick(5600);state('Reference verified');click('arm');state('Ready')};
step(ms);state('Waiting for center');start();btn(0).click();tick(1000);assert.equal($('nod').textContent,'Nod 7.99°');tick(4260);state('Ready');
btn(1).click();tick(1999);state('Left');tick(1);state('Ready');assert(btn(0).disabled);
btn(2).click();tick(1800);fault(1);tick(1);state('Power lost');assert($('reset').disabled);
fault(0);tick(1);state('Power lost');click('reset');state('Waiting for center');assert(btn(0).disabled);
for(const [k,label] of [[2,'Link lost'],[3,'Missing or stale position'],[4,'Position mismatch'],[5,'Switch mismatch'],[6,'Switch mismatch'],[7,'Missed controller tick'],[8,'Missing or stale position']]){
 fault(k);click('check');tick(2000);state(label);fault(0);click('reset')
}
start();btn(0).click();tick(1020);click('stop');state('Stop pressed');click('reset');start();
btn(6).click();tick(1000);state('Ready');btn(5).click();tick(1299);state('Down');tick(1);state('Ready');
console.log('Embedded WebAssembly · reference, arm, gestures, revised pacing, all eight fault inputs, stop and reset passed');w.close();
