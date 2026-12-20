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
check('side',box(41,-13,10,2,57,54))
check('esp',box(43,-22,10,19,69,29))
check('driver',box(43,-13,39,16,57,25))
check('speaker',box(-14,-47,43,28,10,28))
check('solder',box(37.3,-8,10,3.5,57,54))
check('board',box(40.8,-8,10,1.6,57,54))
check('esp2',box(42.4,-17,9,17,69,30))
check('driver2',box(42.4,-8,39,16,57,25))
check('mic',box(-53,12,30,13,18,18))
check('amp',box(-54,-5,20,14,18,22))
check('s3',box(40.25,-3,10,1.3,57,54))
check('b3',box(41.55,-3,10,1.6,57,54))
check('e3',box(43.15,-12,9,16,69,30))
check('d3',box(43.15,-3,39,14,57,25))
check('e4',box(43.15,-12,9,18,69,30))
check('e5',box(43.15,-14,8,16.5,69,30))
check('d5',box(43.15,-4,38,14,53,23))
check('con',box(43.15,3,58,13,38,5))
check('cap',box(43.15,-5,46,12,38,10))
