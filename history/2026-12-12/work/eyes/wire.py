from pathlib import Path
root=Path('outputs/Falcon-Prep')
c=root/'controller'
p=c/'src/main.cpp'
s=p.read_text().replace('void paintEyes(const eyes::Frame &image){','''// Measure host-side SPI work only. The write-only bus cannot confirm visible scanout.
struct EyeRun{
 bool running=false;
 uint32_t started=0,pairs=0,peakPair=0,peakLeft=0,over=0;
 void update(uint32_t now){
  if(running && (f.cue!=eyes::Show||f.cueAt!=started)){
   Serial.printf("EYES1 %s %lu %lu %lu %lu\\n",now-started>=eyes::showMs?"DONE":"CANCEL",
    (unsigned long)pairs,(unsigned long)peakPair,(unsigned long)peakLeft,(unsigned long)over);
   running=false;
  }
  if(!running && f.cue==eyes::Show){
   started=f.cueAt;running=true;pairs=peakPair=peakLeft=over=0;
   Serial.print("EYES1 START\\n");
  }
 }
} eyeRun;
void paintEyes(const eyes::Frame &image){''')
s=s.replace(' auto pixels=face.getBuffer();',' auto pixels=face.getBuffer();\n const uint32_t begin=micros();')
s=s.replace(' eyes::render(pixels,1,image);',' const uint32_t first=micros()-begin;\n eyes::render(pixels,1,image);')
s=s.replace(' rightEye.drawRGBBitmap(24,24,pixels,192,192);',''' rightEye.drawRGBBitmap(24,24,pixels,192,192);
 if(eyeRun.running){
  const uint32_t elapsed=micros()-begin;
  eyeRun.pairs++;
  if(first>eyeRun.peakLeft)eyeRun.peakLeft=first;
  if(elapsed>eyeRun.peakPair)eyeRun.peakPair=elapsed;
  if(elapsed>=eyes::interval*1000)eyeRun.over++;
 }''')
s=s.replace('  if(f.align){','  eyeRun.update(now);\n  if(f.align){')
p.write_text(s)
p=c/'rehearsal/Arduino.h'
s=p.read_text().replace('uint32_t millis()', 'uint32_t mockUs=0;\nuint32_t micros(){return mockUs;}\nuint32_t millis()');p.write_text(s)
p=c/'rehearsal/Adafruit_GC9A01A.h'
s=p.read_text().replace('  paints++;','  paints++;mockUs+=16000;');p.write_text(s)
p=c/'rehearsal/loop.cpp'
s=p.read_text()
s=s[:s.rfind('}')]+''' int before=paints;
 mockUs=UINT32_MAX-2000;
 cmd("EYESHOW");
 if(ENABLE_LCD){
  assert(eyeRun.running&&Serial.out.find("EYES1 START")!=std::string::npos);
  for(int i=0;i<320;i++)run(50);
  assert(!eyeRun.running&&eyeRun.pairs>90&&eyeRun.over==0);
  assert(Serial.out.find("EYES1 DONE")!=std::string::npos);
  assert(Serial.out.find(" 32000 16000 0")!=std::string::npos);
  assert(paints-before==int(2*eyeRun.pairs));
  assert(!f.level&&!f.moving&&!f.align);
  cmd("EYESHOW");run(750);cmd("FACE");
  assert(Serial.out.find("EYES1 CANCEL")!=std::string::npos);
  cmd("EYEIDLE");assert(f.idleEyes);cmd("QUIET");assert(!f.idleEyes);
 }else assert(!eyeRun.running&&paints==before&&Serial.out.find("ERR")!=std::string::npos);
}
'''
p.write_text(s)
p=c/'rehearsal/run.py'
s=p.read_text().replace(" compile_file('../test.cpp')"," compile_file('pixels.cpp','-O2')\n run(exe)\n compile_file('../test.cpp')");p.write_text(s)
p=root/'console/index.html'
s=p.read_text().replace('<section><h2>Check the eye fit</h2>', '''<section><h2>Watch the eyes</h2>
<video controls muted playsinline preload="metadata" style="display:block;width:100%;border-radius:14px" src="Eyes.mp4" aria-label="16 second offline eye animation"></video>
<small>Video uses firmware pixels on an illustrated face. USB controls below require checked panels and the updated eyes firmware. Leave the lamp and motors disconnected.</small>
<nav><button id="eyeShow" disabled>Run eyes · 16 s</button><button id="eyeIdle" disabled>Start idle blinks</button><button id="eyeEnd" disabled>End eye effects</button></nav>
<small id="eyeStats" role="status">Preview only. The video never sends commands.</small>
</section>
<section><h2>Check the eye fit</h2>''')
p.write_text(s)
p=root/'console/server.py'
s=p.read_text().replace("FILES = {","FILES = {'/Eyes.mp4': ('Eyes.mp4','video/mp4'), ");p.write_text(s)
p=root/'console/app.js'
s=p.read_text().replace('function fitState(on){','''let eyeRunning=false;
function eyeControls(){
 const ready=!!(port&&live&&v2&&panels&&!busy&&!quiet&&!aligning&&!inMotion);
 $('eyeShow').disabled=$('eyeIdle').disabled=!ready||eyeRunning;
 $('eyeEnd').disabled=!ready;
}
for(const [id,c] of [['eyeShow','EYESHOW'],['eyeIdle','EYEIDLE'],['eyeEnd','FACE']]){
 $(id).onclick=()=>{if(!$(id).disabled)dispatch(c)};
}
function fitState(on){''').replace('aligning=on;', 'aligning=on;eyeControls();').replace("$('align').disabled=quiet", "$('align').disabled=eyeRunning||quiet")
s=s.replace(" if(port&&demo.includes(c))", """ if(eyeRunning&&!['STOP','QUIET','FACE'].includes(c)&&!c.startsWith('LIGHT'))return note('End the eye routine before another gesture.');
 if(port&&demo.includes(c))""")
s=s.replace(" if(s==='ERR')", """ if(port&&live&&v2&&panels&&s.startsWith('EYES1 ')){
  if(s==='EYES1 START'){
   eyeRunning=true;$('eyeStats').textContent='Running the 16 second panel check…';fitState(aligning);
  }
  const r=s.match(/^EYES1 (DONE|CANCEL) (\\d{1,5}) (\\d{1,10}) (\\d{1,10}) (\\d{1,5})$/);
  if(r){
   eyeRunning=false;fitState(aligning);
   $('eyeStats').textContent=(r[1]==='DONE'?'Finished':'Canceled')+' · '+r[2]+' changed pairs · peak pair '+(+r[3]/1000).toFixed(1)+' ms · peak first panel '+(+r[4]/1000).toFixed(1)+' ms · '+r[5]+' pairs at or above 50 ms. Check both screens visually.';
  }
  return;
 }
 if(s==='ERR')""")
s=s.replace(" if(modern){\n  if(q", """ if(modern){
  if(q)eyeRunning=false;
  if(q""")
s=s.replace("function stale(){","""function endEyeSession(){
 eyeRunning=false;$('eyeStats').textContent='No current panel report. Check the board directly.';
}
function stale(){
 endEyeSession();""")
s=s.replace('finally{busy=true;reader?.releaseLock();','finally{endEyeSession();busy=true;reader?.releaseLock();')
p.write_text(s)
p=c/'rehearsal/usb.cjs'
s=p.read_text().replace(" await report('quiet');assert.equal", """ assert.equal(id('eyeShow').disabled,!lcd);
 if(lcd){
  click('eyeShow');assert.equal(writes.at(-1),'EYESHOW\\n');
  await receive('EYES1 START\\n');assert(id('eyeShow').disabled&&!id('eyeEnd').disabled);
  await receive('EYES1 DONE 118 32000 16000 0\\n');assert.match(id('eyeStats').textContent,/32.0 ms/);
  click('eyeIdle');assert.equal(writes.at(-1),'EYEIDLE\\n');
  click('eyeEnd');assert.equal(writes.at(-1),'FACE\\n');
 }
 await report('quiet');assert.equal""",1);p.write_text(s)
