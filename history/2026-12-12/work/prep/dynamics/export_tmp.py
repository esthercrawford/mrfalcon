from pathlib import Path
from csv import DictReader,DictWriter
src=Path('work/prep/dynamics')
d=Path('outputs/Falcon-Prep/dynamics')
rows=list(DictReader(open(src/'I-checks.csv')))
with open(d/'clearances.csv','w') as f:
 w=DictWriter(f,list(rows[0])+['Zone']);w.writeheader()
 for r in rows:
  t,y=abs(float(r['Tilt_deg'])),abs(float(r['Yaw_deg']))
  zone='beyond pin' if t>13.74 or y>20.106 else 'software envelope' if t<=8 and y<=15 else 'overrun'
  w.writerow({**r,'Zone':zone})
base=list(DictReader(open(d/'mass.csv')))
v={r['Part']:r for r in DictReader(open('work/prep/buildstudy/I/vox0.3333.csv'))}
assert len(v)>25
with open(d/'raster.csv','w') as f:
 w=DictWriter(f,list(base[0]));w.writeheader()
 for r in base:
  if r['part'] in v and r['part']!='Mouth':
   p=v[r['part']]
   assert p['Key']==r['id']
   r.update({'g':p['Planning mass g'],'x':p['Center X'],'y':p['Center Y'],'z':p['Center Z'],'basis':p['Material']+' raster '+p['Build axis proxy']})
  w.writerow(r)
