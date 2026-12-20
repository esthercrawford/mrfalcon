from pathlib import Path
p=Path('outputs/Falcon-Prep/console')
s=Path('work/soft/console/index.html').read_text()
s=s.replace('<section id="balance">','''<section><h2>Check the eye fit</h2>
<small id="fitInfo" role="status">Preview the display targets offline. In USB mode use the eyes build after checking the panels.</small>
<nav><button id="align">Preview targets · 10 s</button><span id="linkState">No device connected</span></nav>
<div id="targets" hidden>
<svg viewBox="0 0 520 240" style="width:min(100%,460px);display:block;margin:8px auto" role="img" aria-label="Front view. Left turquoise and right gold alignment rings with upright arrows and center crosses.">
<defs><g id="mark"><circle r="120" fill="#100c10"/><circle r="68.5" fill="none" stroke="currentColor" stroke-width="2"/><path stroke="white" stroke-width="3" d="M-19 0H19 M0 -19V19"/><path fill="currentColor" d="M0 -57L-10 -41H10Z"/></g></defs>
<g text-anchor="middle" font-size="22" font-family="monospace" font-weight="bold"><g transform="translate(120 120)" color="#58dbde"><use href="#mark"/><text y="48" fill="currentColor">L</text></g><g transform="translate(400 120)" color="#ffca38"><use href="#mark"/><text y="48" fill="currentColor">R</text></g></g></svg>
<small>Face Mr Falcon. L should be on your left. Check both arrows point up and compare the ring margins around each opening. This diagram shows the intended pattern. It cannot detect a disconnected or rotated screen.</small></div></section>
<section id="balance">''').replace('Disconnecting leaves lamp settings in place.', 'USB data loss does not turn the light off. A board reset starts dark.')
(p/'index.html').write_text(s)
s=Path('work/soft/console/app.js').read_text()
s=s.replace('let quiet=false',"""let v2=false,panels=false,aligning=false,inMotion=false,alignTimer=0;
function fitState(on){
 aligning=on;$('targets').hidden=!on;
 $('align').disabled=quiet||busy||!!move||!!(port&&(!live||!v2||!panels||inMotion));
 $('align').textContent=on?'Restore eyes':(port?'Align screens · 10 s':'Preview targets · 10 s');
 $('fitInfo').textContent=port?(live&&v2&&panels?'Check both panels from the front. The pattern clears after ten seconds.':'Requires a live connection with updated eye firmware.'):'Preview only. Use the eyes firmware to check physical panels.';
}
$('align').onclick=()=>dispatch(aligning?'FACE':'ALIGN');
let quiet=false""")
s=s.replace(" $('head').setAttribute", " fitState(aligning);\n $('head').setAttribute")
s=s.replace('fade=null;move=null;}', 'fade=null;move=null;fitState(false);}')
s=s.replace("  auto=false;move=null;", "  clearTimeout(alignTimer);fitState(false);auto=false;move=null;")
s=s.replace(" if(c==='QUIET')quiet=true;", """ if(port&&live&&performance.now()-last>1500)stale();
 if(port&&!live&&c!=='STOP')return note('Waiting for board status.');
 if(aligning&&!['QUIET','STOP','FACE'].includes(c)&&!c.startsWith('LIGHT'))return note('Restore eyes before a gesture.');
 if(c==='QUIET')quiet=true;""")
s=s.replace(" if(c==='STOP')light=0;", """ if(c==='ALIGN'||c==='FACE'){
  if(move)return note('Finish this gesture first.');
  clearTimeout(alignTimer);fitState(c==='ALIGN');
  if(aligning)alignTimer=setTimeout(()=>fitState(false),10000);
  return;
 }
 if(c==='STOP')light=0;""")
s=s.replace('if(auto&&!quiet','if(auto&&!aligning&&!quiet').replace('if(wake&&!port&&!move)','if(wake&&!port&&!move&&!aligning)')
a=s.index('function statusLine(')
b=s.index("$('connect').onclick",a)
s=s[:a]+r"""function statusLine(s){
 s=s.replace(/\r$/,'');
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
  if(q&&!quiet){stopMic();window.speechSynthesis?.cancel()}
  quiet=!!q;aligning=!!align;
 }
 $('linkState').textContent=(modern?'USB v2':'USB v1')+' · '+(quiet?'Quiet':m?'Pose in progress':align?'Targets active':'Ready');
 $('mode').textContent='USB · Lamp '+(lamp?'enabled':'sim')+' · Eyes '+(lcd?'enabled':'sim');draw();
}
function stale(){
 live=false;fitState(false);$('linkState').textContent='Status expired';
 $('mode').textContent='Stale USB data · check board';
}
setInterval(()=>{if(port&&live&&performance.now()-last>1500)stale()},250);
""" +s[b:]
s=s.replace('busy=true;move=null;fade=null;auto=false;quiet=false;stopMic();',"""busy=true;move=null;fade=null;auto=false;quiet=false;stopMic();
 live=v2=panels=inMotion=false;clearTimeout(alignTimer);fitState(false);clearTimeout(effect);lids(false);""")
s=s.replace("const decoder=new TextDecoder();let pending='';","""$('linkState').textContent='Waiting for status';fitState(false);
 const decoder=new TextDecoder();let pending='',discard=false;""")
a=s.index(' const lines=')
b=s.index(' }catch{note(',a)
s=s[:a]+r""" for(const ch of decoder.decode(value,{stream:true})){
  if(ch==='\n'){
   if(!discard)statusLine(pending);
   pending='';discard=false;
  }else if(pending.length<128)pending+=ch;
  else discard=true;
 }
 }
"""+s[b:]
s=s.replace(" $('connect').textContent='Connect USB';", """ v2=panels=inMotion=aligning=false;$('linkState').textContent='No device connected';
 $('connect').textContent='Connect USB';""")
(p/'app.js').write_text(s)
