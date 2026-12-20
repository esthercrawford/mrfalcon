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
class V:pass
t.Trimesh.translate=t.Trimesh.apply_translation
exec(open('detail.py').read().split('for i,(name')[0])
parts["v78"]=parts["v78"].difference(box(37.3,-35,20,5,100,35),engine="manifold")
for name,b in B.items():
 lo,hi=b.bounds
 for m in [0,.25,.5,1.0,2]:
  o=b if not m else box(*(lo-m),*(hi-lo+2*m))
  collisions=[k for k,p in parts.items() if not ((o.bounds[0]>p.bounds[1]).any() or (o.bounds[1]<p.bounds[0]).any()) and o.intersection(p,engine='manifold').volume>.0001]
  if collisions:break
 print(name,('overlap at +'+str(m)+' mm with '+','.join(collisions) if collisions else 'clear at +2 mm'))
