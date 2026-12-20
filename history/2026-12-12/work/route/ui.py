from pathlib import Path
d=Path("outputs/Falcon-Prep/console")
s=(d/'app.js').read_text()
s=s[:s.index('const poses=')]+Path('work/route/front.js').read_text()+s[s.index("document.querySelectorAll('[data-c]"):s.index("$('dictate').disabled=!SR;")]+Path('work/route/speech.js').read_text()+s[s.index("$('ask').disabled=location"):]
s=s.replace("busy=true;move=null;","busy=true;move=null;fade=null;auto=false;quiet=false;stopMic();").replace("port=reader=writer=null;live=busy=false;","port=reader=writer=null;live=busy=quiet=false;").replace("b< -10||b>12","b< -8||b>8").replace("const q=$('question')","stopMic();const q=$('question')").replace("()=>{speechSynthesis.cancel()","()=>{if(quiet)return;stopMic();speechSynthesis.cancel()")
s=s.replace("if(!move)return;","if(!move)return;").replace("else move=null;","else move=null;")
(d/'app.js').write_text(s)
p=d/'index.html'
s=p.read_text().replace('H &nbsp;','I &nbsp;').replace('Estimated H','Estimated I').replace('433.67','437.35').replace('0.0896','-0.019').replace('6.3534','6.334')
s=s.replace('<circle cx="31"', '<path id="closedEye" d="M21 -10 Q31 0 41 -10" stroke="#352219" stroke-width="4" fill="none" style="display:none"/><g id="openEye"><circle cx="31"').replace('<circle cx="33"','<g id="pupil"><circle cx="33"').replace('r="3" fill="white"/>','r="3" fill="white"/></g></g>').replace('<ellipse cx="54"', '<ellipse id="lamp" cx="54"')
s=s.replace('>Read</button>', '>Read</button><button data-c="DOWN">Down</button>').replace('<small>Pose preview only.', '''<nav><button data-c="LISTEN">Listen pose</button><button data-c="THINK">Think</button><button id="quiet">Quiet mode</button></nav>
<details><summary>Offline routines</summary><nav><button data-c="MORNING">Morning</button><button data-c="SLEEPY">Sleepy</button><button data-c="NIGHT">Goodnight</button><button id="auto">Idle blinks off</button></nav></details>
<small>Use Center before Poke poke. The dot shows both axes. Read lifts the beam toward the page. Pose preview only.''')
s=s.replace('Optional. Dictation may','Local wake listens for “Hey Falcon” for up to 30 seconds on supported devices. It fills the text box and never sends automatically. Dictation may').replace('<button id="dictate">','<button id="wake">Local wake</button><button id="mute">Mic off</button><button id="dictate">')
s=s.replace('position:relative;margin:15px','position:relative;margin:15px').replace('height:96px','height:76px').replace('height:284px','height:334px')
p.write_text(s)
p=d/'test.cjs'
s=p.read_text().replace('url:',"pretendToBeVisual:true,url:").replace('w.eval(','''class Mic{
 constructor(){this.processLocally=false;w.device=this;}
 static async available(){return 'available'}
 start(){this.on=true}abort(){this.on=false}
}
w.SpeechRecognition=Mic;
w.eval(''')
s=s.replace('t+630','t+1000').replace('t+1110','t+2010').replace('t+1646','t+3106').replace('t+2065','t+4110').replace('t+2820','t+5270').replace("click('READ');frame(w.performance.now()+2400)","click('READ');frame(w.performance.now()+3200)").replace("includes('12.0')","includes('-8.0')")
s=s.replace("w.close();console.log('DOM checks passed')",'''(async()=>{
id('quiet').click();click('LEFT');assert(id('msg').textContent.includes('Resume'));id('quiet').click();
click('MORNING');frame(w.performance.now()+4500);assert.equal(id('pct').textContent,'55%');
click('NIGHT');frame(w.performance.now()+5000);assert.equal(id('pct').textContent,'0%');
id('wake').click();await new Promise(res=>setTimeout(res,5));
assert(w.device.processLocally&&w.device.on);
const say=t=>w.device.onresult({results:[{isFinal:true,0:{transcript:t}}]});
say('unrelated');assert(w.device.on);say('Hey Falcon, what time is it?');
assert.equal(id('question').value,'what time is it?');assert(!w.device.on);
id('wake').click();id('mute').click();await new Promise(res=>setTimeout(res,5));assert(!w.device.on);
Mic.available=async()=>'unavailable';id('wake').click();await new Promise(res=>setTimeout(res,5));assert(!w.device.on&&id('notice').textContent.includes('No cloud'));
console.log('DOM checks passed')
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>w.close())''')
p.write_text(s)
