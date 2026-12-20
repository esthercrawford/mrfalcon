from pathlib import Path
import csv,math
p=Path('outputs/Falcon-Prep')
r=list(csv.reader((p/'optics/Trial-head.csv').open()))
row=next(x for x in r if x[0]=='20_pitch_clamp')
row[2:]=[43.552055,43.552055*1.27*.65,.72954,-34.236225,196.181022]
r.extend([['Upper spring pin','steel full 3mm shank',.187,1.468,4.98,-31.655089,153.175299],['Upper sleeve','brass proxy',.031667,.269,8.8,-31.655089,153.175299],['Upper spacers x2','acetal proxy',.08652,.122,8.8,-31.655089,153.175299],['Moving spring fraction','half of 1.6 g equivalent weight',0,.8,8.8,-31.655089,153.175299]])
with open(p/'support/Head.csv','w') as f:csv.writer(f).writerows(r)
