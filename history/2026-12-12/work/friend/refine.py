from pathlib import Path
d=Path('outputs/Falcon-Prep/friend')
f=d/'app.js'
s=f.read_text()
s=s[:s.index('function interpret(t)')]+r"""function interpret(t){
 t=t.toLowerCase().trim().replace(/[.!?,]+$/,'').replace(/^(hey[, ]+)?(mr\.? )?falcon[, ]+/,'').replace(/^(could you |would you |can you )?(please )?/,'').replace(/[, ]+please$/,'');
 if(/^(?:do (?:your |a )?)?(?:little )?(double )?(poke|boop)(?:[ ,]+(?:poke|boop|me|twice|again))?$/.test(t))return 'poke';
 if(/^(good ?night|go to sleep|sleep|bedtime|time for bed)$/.test(t))return 'sleep';
 if(/^(wake(?: up)?|hey falcon|good morning|morning)$/.test(t))return 'wake';
 if(/^(tilt(?: your head)?|head tilt|(?:look |be )?curious)$/.test(t))return 'curious';
 if(/^(?:(?:turn |set |switch |make |dim |lower |raise )?(?:(?:on|off) )?(?:(?:the|your) )?(?:light|lamp|brightness|lights)(?: (?:to |at )?(?:[0-9]{1,3} ?(?:%|percent)|on|off|brighter|darker|down|up|dim))?|dim|brighter|darker|lights out)$/.test(t))return 'light';
 return '';
}
"""+s[s.index('async function ask'):]
s=s.replace(r'(\d{1,3})\s*%',r'(\d{1,3})\s*(?:%|percent)').replace(r'/\boff\b/i',r'/\b(off|out)\b/i').replace('/dim|darker/i.test(text)?Math.floor(before*.5):85','/dim|darker|lower|down/i.test(text)?Math.floor(before*.5):/brighter|raise|up/i.test(text)?Math.min(100,before+20):85')
s=s.replace("if(!live()){\n  if(key)return respond(id,lines[key],key);","if(key)return respond(id,lines[key],key);\n if(!live()){")
s=s.replace("if(!text.trim())return state();","if(!text.trim())return state();")
s=s.replace("if(muted)return state();","if(muted)return state();")
s=s.replace("state('Getting voice ready');","state('Getting voice ready');")
s=s.replace("add(text);last={text,key};","add(text);last={text,key};")
s=s.replace("if(!type)throw Error();","if(!type)throw Error();")
s=s.replace(" Send voice uploads audio.", " Send voice uploads audio.")
s=s.replace('Send shares your message and up to four recent exchanges with OpenAI. Talk records up to 20 seconds. Only Send voice uploads audio. API charges apply.', 'Live chat sends your message and up to four recent exchanges to OpenAI. Talk records for up to 20 seconds. Only Send voice uploads audio. API charges apply.')
s=s.replace("if(!src&&location.protocol==='http:'","if(!src&&live()&&location.origin==='http://127.0.0.1:8794'")
s=s.replace("gaze:.009", "gaze:.009")
f.write_text(s)
f=d/'puppy.js'
s=f.read_text().replace('0,-.537,.195,.326,.052,.21','0,-.574,.23,.38,.061,.245').replace('beam.position.set(0,-.63,.18)','beam.position.set(0,-.68,.28)').replace('beam.intensity=p.level*1.2','beam.intensity=p.level*2.6').replace('0xffc15f','0xffcd6d').replace('glow.material.opacity=p.level*.78','glow.material.opacity=p.level*.98')
s=s.replace('function resize(){',"""const radiance=new T.Sprite(new T.SpriteMaterial({map:glow.material.map,color:0xffb65c,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));
 radiance.scale.set(1.65,.95,1);radiance.position.set(0,-.57,.48);muzzle.add(radiance);
 function resize(){""").replace('beam.intensity=p.level*2.6','radiance.material.opacity=.67*p.level;beam.intensity=p.level*2.6')
f.write_text(s)
