from pathlib import Path
import re,json,shutil
d=Path('work/prep')
out=Path('outputs/Falcon-Prep')
def get(n):
 r=json.loads((d/(n+'-created.json')).read_text())['result']
 assert 'added to Part Studio successfully' in str(r['content'][:6])
 return r['content'][1]['text'].split()[-1]
h=get('H')
fit=get('HFit')
for n in ['Eye-strap.stl','Eye-seat.stl']:shutil.copy(d/'new'/n,out/'checks'/n)
for a,b in [('Head.csv','Head.csv'),('Hsweep.txt','sweep.txt'),('Haccess.txt','access.txt'),('Hfine.txt','pitch.txt'),('Hraw.txt','contacts.txt')]:
 shutil.copy(d/a,out/'checks'/b)
def path(n):return out/n
def edit(n,items):
 s=(d/'prior'/n).read_text()
 for a,b in items:
  assert a in s,a
  s=s.replace(a,b)
 path(n).write_text(s)
edit('console/index.html',[('G &nbsp;','H &nbsp;'),('Estimated G','Estimated H'),('443.49','433.67'),('-5.24','0.0896'),('6.96','6.3534'),('ONSHAPE &nbsp;·&nbsp; NEUTRAL VIEW','G REFERENCE · NEUTRAL VIEW')])
edit('console/app.js',[('ONSHAPE · NEUTRAL VIEW','G REFERENCE · NEUTRAL VIEW')])
edit('console/test.cjs',[("assert(id('result').textContent.includes('Over target'));","assert(id('result').textContent.includes('Within'));id('y').value=-5.24;id('balance').oninput();assert(id('result').textContent.includes('Over target'));")])
edit('checks/Measurements.csv',[('443.49 / -5.24 / +6.96','433.67 / +0.09 / +6.35'),('Eye strap,pad gap','Eye strap 7.5 mm above center,pad gap')])
edit('checks/balance.py',[('as in G','as in H'),('5,-51,-51','5,-44.05,-51')])
links=[('CAD_DOCUMENT_ID',h)]
edit('Bench.md',links+[('Work from [G]','Work from [H]'),('Centers are 45.4 mm apart.','Centers are 45.4 mm apart and 7.5 mm above the display center. Check for safe component-free lands at ±15.7 mm across and 7.5 mm up. The H strap relief is 29.4 mm wide.'),('The dot shows pose, the image stays at neutral.','Press Center, wait for the move to finish, then choose Poke poke. The side sketch follows the pitch angle. The neutral front image is the previous G reference.'),('RIGHT and STOP','RIGHT, POKE and STOP'),('New poses during a 2.2 second gesture return ERR.', 'Ordinary moves take 2.2 seconds. POKE requires neutral and lasts 2.81 seconds. New poses during a gesture return ERR.')])
s=(d/'prior/START.md').read_text().replace('CAD_DOCUMENT_ID',fit).replace(*links[0]).replace('Revision G','Revision H').replace('Read back G from Onshape and match the tested source. G','Create H in a new Onshape workspace. G is retained for comparison. H').replace('Update G','Update H')
s=s[:s.index('### 1')]+(d/'review.md').read_text()+s[s.index('### 3'):]
path('START.md').write_text(s)
