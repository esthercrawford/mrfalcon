const fs=require('fs'),{JSDOM}=require('jsdom'),assert=require('assert');
process.chdir(__dirname);
let w=new JSDOM(fs.readFileSync('index.html','utf8'),{runScripts:'outside-only',pretendToBeVisual:true,url:'file:///index.html'}).window,frame;
w.requestAnimationFrame=f=>frame=f;
class Mic{
 constructor(){this.processLocally=false;w.device=this;}
 static async available(){return 'available'}
 start(){this.on=true}abort(){this.on=false}
}
w.SpeechRecognition=Mic;
w.eval(fs.readFileSync('app.js','utf8'));
const id=k=>w.document.getElementById(k),click=c=>w.document.querySelector('[data-c="'+c+'"]').click();
console.log(id('result').textContent);
assert(id('result').textContent.includes('Within'));id('y').value=-5.24;id('balance').oninput();assert(id('result').textContent.includes('Over target'));
id('y').value=0;id('balance').oninput();assert(id('result').textContent.includes('Within'));
click('POKE');const t=w.performance.now();frame(t+1000);assert(id('readout').textContent.includes('8.0'));
frame(t+2010);assert(id('readout').textContent.includes('-4.0'));
frame(t+3106);assert(id('readout').textContent.includes('6.0'));
frame(t+4110);assert(id('readout').textContent.includes('-3.0'));
frame(t+5270);assert(id('readout').textContent.includes('0.0')&&id('head').getAttribute('transform')==='rotate(0)');
click('LIGHT 55');assert.equal(id('pct').textContent,'55%');
click('LEFT');frame(w.performance.now()+2400);assert(id('readout').textContent.includes('-15.0'));
click('READ');frame(w.performance.now()+3200);assert(id('readout').textContent.includes('-8.0'));
click('STOP');assert.equal(id('pct').textContent,'0%');assert(id('ask').disabled);
w.statusLine('FALCON1 35 1.25 -2.13 1 0 0');assert.equal(id('pct').textContent,'35%');
w.statusLine('FALCON1 999 1 2 0 0 0');assert.equal(id('pct').textContent,'35%');
(async()=>{
id('quiet').click();click('LEFT');assert(id('msg').textContent.includes('Resume'));id('quiet').click();
click('MORNING');frame(w.performance.now()+6000);assert.equal(id('pct').textContent,'55%');
click('NIGHT');frame(w.performance.now()+5000);assert.equal(id('pct').textContent,'0%');
id('wake').click();await new Promise(res=>setTimeout(res,5));
assert(w.device.processLocally&&w.device.on);
const say=t=>w.device.onresult({results:[{isFinal:true,0:{transcript:t}}]});
say('unrelated');assert(w.device.on);say('Hey Falcon, what time is it?');
assert.equal(id('question').value,'what time is it?');assert(!w.device.on);
id('wake').click();id('mute').click();await new Promise(res=>setTimeout(res,5));assert(!w.device.on);
Mic.available=async()=>'unavailable';id('wake').click();await new Promise(res=>setTimeout(res,5));assert(!w.device.on&&id('notice').textContent.includes('No cloud'));
console.log('DOM checks passed')
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>w.close())
