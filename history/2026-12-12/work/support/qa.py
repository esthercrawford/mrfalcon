import sys,math,json, csv
from pathlib import Path
p=Path('outputs/Falcon-Prep')
sys.path.append(str(p/'support'))
from release import *
m=Model(*load(p/'support/Head.csv'))
for q in [-13.74,-8,-4,0,5,8,13.74]:
 r=rad(q);assert abs((m.U(r+.000001)-m.U(r-.000001))/.000002+m.torque(r))<1e-6
assert abs(m.length(rad(8))-57.4842)<1e-4 and abs(m.bound()-9.788)<.01
assert all(abs(poke(t)[0]-rad(q))<1e-9 for t,q in [(0,0),(1,8),(2,-4),(2.105,-4),(3.105,6),(4.105,-3),(4.26,-3),(5.26,0)])
assert len(list(csv.DictReader(open(p/'fea/Results.csv'))))==30
assert len(list(csv.DictReader(open(p/'fea/Squeeze.csv'))))==4
d=Path('work/support')
assert json.load(open(d/'get_featurescript.json'))['result']['content'][0]['text'].strip()==(d/'cradle.fs').read_text().strip()
for group,col in [('nod',3),('yaw',2)]:
 v=[float(line.split(',')[col].strip(' ]')) for line in (p/'support/Sweep.txt').read_text().splitlines() if line.startswith('[ '+group+' ,')]
 assert min(v)>1;print(group,len(v),min(v))
print('verified spring, CAD, FEA cases')
