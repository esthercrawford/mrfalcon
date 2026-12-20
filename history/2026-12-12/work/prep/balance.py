import re,math,csv
from pathlib import Path
d=Path('outputs/Falcon-Prep/checks')
rows=[]
for line in open("work/prep/mass.txt"):
 if not line.startswith('['):continue
 n,v,xyz=line[2:-3].split(' , ')
 x,y,z=map(float,xyz.strip('() ').split(','))
 v=float(v)/1000
 g,why=v*1.24,'PLA solid'
 if 'pixels' in n or 'clearance' in n:g,why=0,'placeholder'
 elif 'REF_P' in n:g,why=(v*7.9,'steel rod') if 'shaft' in n else (v*2.7,'Al solid proxy')
 elif 'M3' in n:g,why=v*7.85,'steel proxy'
 elif 'GC9' in n:g,why=10,'replace with weighed board'
 elif 'pad' in n:g,why=.02,'pad estimate'
 elif 'Lens' in n:g,why=5,'3 mm acrylic estimate'
 elif 'strap' in n or n.startswith('2'):g,why=v*1.27*.65,'PETG 65% effective'
 elif 'Tuft' in n or 'Brow' in n or 'Nose' in n:g,why=g*.45,'PLA 45% effective'
 elif 'Face' in n:g,why=g*.8,'PLA 80% effective'
 rows.append([n,why,v,g,x,y,z])
rows+=[['Provisional light','plate, LED',0,6,0,-86,134],['Provisional leads','moving wire',0,5,0,-56,177]]
with open(d/'Head.csv','w') as f:
 w=csv.writer(f);w.writerow(['Part','Basis','Solid cm3','Estimated g','X mm','Y mm','Z mm']);w.writerows([[*a[:2],*[round(b,5) for b in a[2:]]] for a in rows])
m=sum(a[3] for a in rows)
y,z=[sum(a[3]*a[i] for a in rows)/m for i in (5,6)]
print(m,y,z)
for deg in [-10,0,12]:
 t=math.radians(deg);print(deg,m*9.80665e-6*((y+35)*math.cos(t)-(z-185)*math.sin(t)))
