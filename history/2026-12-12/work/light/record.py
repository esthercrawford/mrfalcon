from pathlib import Path
from results import get
import csv,json,re
from collections import Counter
p=Path('outputs/Falcon-Prep/optics')
for k in ['final','access','angles','pose']:
 s=get(k)
 if k=='access':
  for m in re.finditer(r'pair(\d+)\n(.*)',s):
   pairs=['Muzzle vs face','Bezel vs plate','Plate vs muzzle','Plate vs module','Module vs window','Window vs bezel','Screws vs bezel','Screws vs plate','Bezel vs muzzle']
   c=Counter(re.findall(r'type : (\w+)',m[2]));assert all(i.startswith('ABUT') for i in c)
   s=s.replace(m[0],pairs[int(m[1])]+'    '+(str(dict(c)) if c else 'no contact'))
 if k=='angles':
  for g in ['drive','fork','body','sight']:
   ar=[float(l.split(',')[-1].strip(' ]')) for l in s.splitlines() if '[ '+g+' ,' in l];print(g,len(ar),min(ar))
 (p/(k+'.txt')).write_text(s)
print(s[-530:])
