from pathlib import Path
import csv,shutil,json,re,hashlib
d=Path('work/route');p=Path('outputs/Falcon-Prep');c=p/'checks'
def get(n):
 r=json.load(open(d/(n+'.json')))['result']['content']
 return json.loads(next(x['text'] for x in r if "Result:" in x['text']).split('Result:')[1])['console']
for old,n in [('Head.csv','Head.csv'),('betters.csv','Routes.csv'),('better.json','Neutral.json')]:
 shutil.copy(d/old,c/n)
for a,b in [('fit','fit-I.txt'),('offset','offset-I.txt')]:
 (c/b).write_text(get(a))
t=get('approach').splitlines()
with open(c/'Approach.csv','w') as f:
 w=csv.writer(f);w.writerow(['Offset mm','Group','Number of contacts','Interferences','Trial'])
 for i in range(11):
  for j,title in enumerate(['Chest rear','Chest front','Face straight approach','Head rear']):
   m=t[i*5+1+j]
   w.writerow([i+1 if i<4 else 4+10*(i-3),title,m.count('ABUT_NO_CLASS'),m.count('INTERFERE'),'Rejected path' if j==2 else 'Sampled'])
for n in ['access.txt','contacts.txt','pitch.txt','yaw.txt','sweep.txt']:
 if (c/n).exists(): (c/n).unlink()
s=(c/'Measurements.csv').read_text().replace('433.67 / +0.09 / +6.35','437.35 / -0.019 / +6.334')
(c/'Measurements.csv').write_text(s+'''Harness,Trunk OD / pitch OD / actual min moving bend radius,10.8 / 8.6 / verify,,
Anchor,Measured tie width / insulation and sleeve fit,2.6 x 4.8 slot,,
Seams,Front to rear gap at four head lands / chest / collar,0.4 each,,
Tray,Pad thickness under load / desk clearance,4 / 1.5 nominal,,
Assembly,Offset for face approach X Y Z,6 / -7 / 1.5 before centering,,
''')
s=(c/'balance.py').read_text().replace('origin as in H','origin as in I')
(c/'balance.py').write_text(s)
s=(p/'Bench.md').read_text().replace('[H]','[I]').replace('CAD_DOCUMENT_ID','CAD_DOCUMENT_ID').replace('The H strap','The I strap')
s=s.replace('The side sketch follows the pitch angle. The neutral front image is the previous G reference. The two dots below it illustrate blinking.', 'The side sketch follows tilt. The dot shows turn and tilt. The offline Morning, Sleepy and Goodnight routines illustrate eyelids and brightness. Idle blinks are opt-in. Quiet mode cancels simulated gestures and microphone capture. STOP also sets the lamp command to zero. Both leave the physical eye displays powered in the optics build.')
s=s.replace('No wake word, background listening or AI control of USB.', '''Local wake is off by default. Select Local wake and say “Hey Falcon” followed by a question. It checks for [on-device recognition](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/processLocally) with an installed US English model. The local listener stops on a match, after 30 seconds, when hidden or when you press Mic off. No automatic cloud fallback. The separate Dictate once option can use a remote provider. Wake only fills the draft and can trigger an offline listening preview. It cannot send a request or operate USB. No autonomous physical motion.''')
s=s.replace('CENTER, UP, READ, LEFT, RIGHT, POKE and STOP','CENTER, UP, DOWN, READ, LEFT, RIGHT, POKE, LISTEN, THINK, QUIET, RESUME and STOP').replace('Ordinary moves take 2.2 seconds. POKE requires neutral and lasts 2.81 seconds.', 'Start at center for POKE. The new 5.26 s sequence uses four one-second strokes, 105 and 155 ms pauses and a one-second return. Normal preview moves run one axis at a time. Allow at least 1 s per 12° of tilt and 1.6 s per 15° of turn, including a minimum of 1 s and 1.6 s respectively. READ raises the head 8°. QUIET cancels the current pose and holds its angle. RESUME allows a new instruction without restarting the canceled one.')
(p/'Bench.md').write_text(s)
s=(p/'build/Print.md').read_text().replace('The installed Bambu Studio','''[Inspect the independent model cross sections](Layers.html) or [download the layer table](layers.csv). All 100 sections at 0.20 mm spacing were closed, with zero new detached regions after layer one. Check PETG layers 40–44 around the horizontal bores. Layer 44 has about 92 mm² outside a 0.20 mm expansion of the preceding section. The integral of the sections agreed with both mesh volumes within 0.4%. This check cannot predict bridging success, extrusion paths, compensation, flow or surface finish.

The installed Bambu Studio''').replace('Hold for revised geometry and switch trial','Hold for switch trial and retention details')
(p/'build/Print.md').write_text(s)
s=(p/'electrical/README.md').read_text().replace('Keep that angle separate from any command named READ until the gesture map is verified.','The I console maps READ to −8° for preview only.')
(p/'electrical/README.md').write_text(s)
print(hashlib.sha256((d/'final.fs').read_bytes()).hexdigest())
