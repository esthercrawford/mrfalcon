import csv,math
from pathlib import Path
p=Path('outputs/Falcon-Prep')
a=list(csv.reader(open(p/'checks/Head.csv')))
a=[row for row in a if row[0] not in ['REF Lens','Provisional light']]
a+=[['Boss pair','solid PLA',.604,.749,0,-81,131],['Bezel','generic slice PETG',2.736,3.51,.124,-87.885,125.665],['Window','3 mm PMMA assumption',.96,1.133,0,-89.5,124.5],['Module incl shims','trial allocation',1.26,3,0,-86.348,126.963],['Spreader','Al solid proxy',.993,2.682,0,-83.787,128.964],['Pair M3x12','full steel cylinders',.31743,2.492,0,-86.578,126.783]]
with open(p/'optics/Trial-head.csv','w') as f: csv.writer(f).writerows(a)
for mass in [0,1,2,3,4,5]:
 a[-3][3]=mass
 v=[(float(t[3]),float(t[5])+35,float(t[6])-185) for t in a[1:]]
 m=sum(t[0] for t in v);u=sum(t[0]*t[1] for t in v);h=sum(t[0]*t[2] for t in v)
 def mx(vs):return max(abs((u*math.cos(math.radians(d))-h*math.sin(math.radians(d)))*.00980665) for d in vs)
 print(mass,*[round(k,3) for k in [m,u/m,h/m,mx([-8,8]),mx([-10,12])]])
