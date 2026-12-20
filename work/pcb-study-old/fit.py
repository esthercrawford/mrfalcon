import cadquery as c,json,sys,numpy as np
from pathlib import Path
base=Path(sys.argv[1])/'work/prep/buildstudy/I'
parts={}
for k,n,_,_,v,*a in json.load(open(base/'model.json')):
 x=np.array(v)
 if x[:,2].min()<100:parts[k]=(n,c.Shape.importBrep(str(base/(k+'.brep'))))
def check(name,b):
 hits=[]
 for k,(n,p) in parts.items():
  if not b.BoundingBox().isInside(p.BoundingBox()) and any(getattr(b.BoundingBox(),a+'min')>getattr(p.BoundingBox(),a+'max') or getattr(p.BoundingBox(),a+'min')>getattr(b.BoundingBox(),a+'max') for a in 'xyz'):continue
  vol=b.intersect(p).Volume()
  if vol>.001:hits.append((k,round(vol,2)))
 print(name,hits,flush=True)
def box(x,y,z,w,d,h):return c.Solid.makeBox(w,d,h,(x,y,z))
check('side',box(41,-13,10,2,57,54))
check('esp',box(43,-22,10,19,69,29))
check('driver',box(43,-13,39,16,57,25))
check('speaker',c.Solid.makeCylinder(14,10,(0,-47,57),(0,1,0)))
print([(k,n) for k,(n,p) in parts.items() if k in ['v445','v443']])
