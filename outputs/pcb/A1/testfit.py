import trimesh as t,json,sys,numpy as np
from pathlib import Path
base=Path(sys.argv[1])/'work/prep/buildstudy/I'
parts={}
for k,n,_,_,v,f in json.load(open(base/'model.json')):
 x=np.array(v)
 if x[:,2].min()<100:
  m=t.Trimesh(v,f)
  if not m.is_volume:print(k,'invalid')
  parts[k]=m
def check(name,b):
 hits=[]
 for k,p in parts.items():
  if (b.bounds[0]>p.bounds[1]).any() or (b.bounds[1]<p.bounds[0]).any():continue
  vol=b.intersection(p,engine='manifold',check_volume=False).volume
  if abs(vol)>.001:hits.append((k,round(float(vol),2)))
 print(name,hits,flush=True)
def box(x,y,z,w,d,h):return t.creation.box([w,d,h]).apply_translation([x+w/2,y+d/2,z+h/2])
from pack import *
parts['v78']=parts['v78'].difference(box(37.3,-35,20,5,100,35),engine='manifold')
for key,(x,y,z,w,d,h) in B.items():
 for m in [0,.5,1]:
  o=box(x-m,y-m,z-m,w+2*m,d+2*m,h+2*m)
  collisions=[k for k,p in parts.items() if not ((o.bounds[0]>p.bounds[1]).any() or (o.bounds[1]<p.bounds[0]).any()) and o.intersection(p,engine='manifold').volume>.0001]
  if collisions:print('structure',key,m,collisions);break
 for k,b in B.items():
  if k>=key:continue
  q=box(*b)
  lo=np.maximum(q.bounds[0],np.array([x,y,z]));hi=np.minimum(q.bounds[1],np.array([x+w,y+d,z+h]))
  if min(hi-lo)>1e-5:print('collision',key,k,hi-lo)
  if min(hi-lo)>-.49 and min(hi-lo)<-1e-5:print('tight',key,k,round(min(hi-lo),2))
print(len(B),'bodies')
