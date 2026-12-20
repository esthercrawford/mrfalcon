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
class c:
 def Solid():pass
 def Vector():pass
class S:
 def makeCylinder(r,h,u,v):
  o=t.creation.cylinder(r,h,sections=64)
  return o.apply_transform(t.geometry.align_vectors([0,0,1],v)).apply_translation(np.array(u)+np.array(v)*h/2)
c.Solid=S
exec(open('detail.py').read().split('for i,(name')[0])
for name,b in B.items():check(name,b)
for off in [-1.25,0,.75]:
 print('off',off)
 for key,b in B.items():
  if key in ['mic','amp','speaker','USB service only']:continue
  m=b.copy().apply_translation([0,off,-1])
  for k in ['v27','v443','v445','v470','v474','v78']:
   v=m.intersection(parts[k],engine='manifold').volume
   if v>.0001:print(key,k,round(v,4))
