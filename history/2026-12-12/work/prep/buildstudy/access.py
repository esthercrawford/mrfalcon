import json,csv,math
import numpy as np
from pathlib import Path
R=Path('../../../outputs/Falcon-Prep/build')
parts={int(k[1:]):(name,np.array(points)[np.array(faces)]) for k,name,_,_,points,faces in json.load(open('../../route/model.json'))}
def blocked(s,d,r,F):
 d=np.array(d);u=np.cross(d,[0,0,1] if abs(d[2])<.5 else [1,0,0]);v=np.cross(d,u)
 # exact projection on full triangles, conservative local Z clipping
 P=(F-s)@np.array([u,v,d]).T
 P=P[np.all(P.min(axis=1)<[r,r,100],axis=1)&np.all(P.max(axis=1)>[-r,-r,.2],axis=1),:,:2]
 if not len(P):return False
 Q=np.roll(P,-1,axis=1);A=Q-P
 c=Q[:,:,0]*P[:,:,1]-Q[:,:,1]*P[:,:,0]
 if np.any((c.min(axis=1)>1e-7)|(c.max(axis=1)<-1e-7)):return True
 T=-(P*A).sum(axis=2)/np.maximum(1e-10,(A*A).sum(axis=2))
 proj=P+T.clip(0,1)[:,:,None]*A
 return np.min((proj*proj).sum(axis=2))<r**2
rows=[]
def add(label,s,d,size=4.0,skip=[]):
 hit=[name for k,(name,F) in parts.items() if k not in skip and blocked(np.array(s),d,size/2,F)]
 row=[label,*[round(x,3) for x in s],*[round(x,3) for x in d],size,' / '.join(hit) if hit else 'No screen hits']
 print(label,s,'|',row[-1]);rows.append(row)
for i in [-1,1]:
 x=32*i
 for y in [-19,39]:add('Deck to tray',(x,y,49.8),(0,0,1))
 for y in [-8,26]:add('Cap to deck',(x,y,56.8),(0,0,1))
 for y in [-10,10]:add('Cheek',(32.8*i,y,101),(i,0,0))
 for j in [-1,1]:
  add('Yaw motor',(7.75*i,37.837+j*7.75,46.2),(0,0,1),3)
  add('Pitch motor',(29.2,2.837+j*7.75,185-7.75*i),(1,0,0),3)
  c=math.cos(math.radians(20));sn=math.sin(math.radians(20))
  add('LCD',(i*(27.9+j*22.7*c-9.8*sn),-69.05+j*22.7*sn+9.8*c,201.5),(-i*sn,c,0))
 for z in [170,207]:add('Rear cover',(54*i,4.95,z),(0,1,0),5)
 for y in [-22,47]:add('Chest to tray',(26*i,y,.1),(0,0,-1),5)
 add('Crown',(10*i,-29,234.8),(0,0,1),5)
 add('Pitch clamp proposed',(9*i,-43,172),(0,0,-1))
add('Yaw clamp proposed',(-11,-10,89),(-1,0,0))
add('Yaw stop proposed',(0,32,66),(0,0,-1))
add('Pitch stop proposed',(-33,-35,205),(-1,0,0))
assert len(rows)==39
out=csv.writer(open(R/'Tool-paths-H.csv','w'));out.writerow(['Feature','X','Y','Z','axis X','axis Y','axis Z','shank diameter mm','Possible obstructions in assembled pose. Excludes handle. Verify in Onshape.']);out.writerows(rows)
