import json
p='outputs/Falcon-E/'
s=open(p+'Explore.html').read()
off=json.load(open('work/offsets.json'))
data=json.load(open(p+'source/model.json'))
assert set(off)=={r[0] for r in data}
s=s.replace('Mr Falcon · Assembly E','Mr Falcon · Exploded assembly').replace('ASSEMBLY E &nbsp; / &nbsp; DESIGN REVIEW','REV E &nbsp; / &nbsp; 107 MODEL OBJECTS').replace('Drag to orbit. Select a view to see how the two drives fit inside.','Drag to orbit. Slide left to bring the parts together.').replace('<label>Turn','<label id="sep">Separation <output id="distanceRead"></output><input id="spaceAmt" type=range min=0 max=100 value=100></label><label>Turn').replace('uniform vec4 angles;','uniform vec4 angles;uniform vec3 shift;').replace('v.z+=view.x-view.y;', 'v+=shift;v.z+=view.x-view.y;')
s=s.replace('let az=-.64','const offsets='+json.dumps(off)+';let az=-.64').replace('let t=mode===3?1:0;','let t=mode===3?spaceAmt.value/100:0;distanceRead.value=spaceAmt.value+"%";gl.uniform3fv(u("shift"),offsets[n].map(x=>t*x));').replace('t*lift,133+t*100,(166+t*100)','0,133*(1-t),(166+t*310)').replace("k?(mode===1||mode===3?1:0):-1","k?(mode===1?1:0):-1")
s=s.replace('if(i)az=-1.08;draw()','''sep.hidden=i!==3;sep.style.display=i===3?"block":"none";if(i===3){az=-Math.atan2(800,1250);el=Math.atan2(535,Math.hypot(800,1250));pitch.value=0;yaw.value=0;spaceAmt.value=100;zoom.value=100}else if(i)az=-1.08;draw()''').replace('dim.value=75;show(0)','dim.value=75;show(3)').replace('};show(0)','};show(3)').replace('Modules separated for inspection. This is not a removal path.','Parts are spaced for inspection. The diagram includes hardware envelopes and cosmetic details.').replace('>Reset<','>Reset view<')
open(p+'Exploded.html','w').write(s)
open('work/expview.js','w').write(s.split('<script>')[1].split('</script>')[0])
