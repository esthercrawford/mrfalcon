from results import get
import csv,math,json,re
from pathlib import Path
p=Path('outputs/Falcon-Prep')
a=list(csv.reader(open(p/'checks/Head.csv')))
a=[row for row in a if row[0] not in ['REF Lens','Provisional light']]
rows={r[0]:r for r in a}
for r in a[11:]:
 if r[0]!='Provisional leads':r[5]=round(float(r[5])+.55,6)
def read(prefix):
 return [list(map(float,re.findall(r'-?\d+\.?\d*(?:e[+\-]?\d+)?',r.split(' , ',1)[1]))) for r in get('final').splitlines() if r.startswith('[ '+prefix)]
for key,(v,x,y,z),fact in zip(['Face - crown mount','Head - service cover','Muzzle'],read('revised'),[.992,1.24,1.24]):
 rows[key][2:]=[v/1000,v/1000*fact,x,y,z]
for (v,x,y,z),n,base,mass in zip(read('volume'),['Bezel','Window','Module incl shims','Spreader','Pair M3x12'],['generic slice PETG','PMMA estimate','trial allocation','aluminum proxy','steel proxy'],[3.5,1.133,3,2.682,2.492]):
 a.append([n,base,round(v/1000,6),mass,x,y+7.5,z])
with open(p/'optics/Trial-head.csv','w') as f: csv.writer(f).writerows(a)
for mass in [0,1,2,3,4,5]:
 a[-3][3]=mass
 v=[(float(t[3]),float(t[5])+35,float(t[6])-185) for t in a[1:]]
 m=sum(t[0] for t in v);u=sum(t[0]*t[1] for t in v);h=sum(t[0]*t[2] for t in v)
 def mx(vs):return max(abs((u*math.cos(math.radians(d))-h*math.sin(math.radians(d)))*.00980665) for d in vs)
 print(mass,*[round(k,3) for k in [m,u/m,h/m,mx([-8,8]),mx([-10,12])]])
