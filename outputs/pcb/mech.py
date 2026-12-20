import cadquery as c,json,sys,numpy as np
from pathlib import Path
base=Path(sys.argv[1])/'work/prep/buildstudy/I'
parts={}
for k,n,_,_,v,*a in json.load(open(base/'model.json')):
 x=np.array(v)
 if x[:,2].min()<100:parts[k]=(n,c.Shape.importBrep(str(base/(k+'.brep'))))
def box(x,y,z,w,d,h):return c.Solid.makeBox(w,d,h,(x,y,z))
deck=parts["v78"][1].cut(box(37.3,-35,20,5,100,35))
assert deck.isValid() and len(deck.Solids())==1
parts["v78"]=("03 envelope proposal",deck)
c.exporters.export(deck,"03-Right-clearance-study.step")
exec(open("detail.py").read())
ass=c.Assembly()
for key,b in B.items():
 hits=[]
 for k,(n,p) in parts.items():
  if any(getattr(b.BoundingBox(),a+'min')>getattr(p.BoundingBox(),a+'max') or getattr(p.BoundingBox(),a+'min')>getattr(b.BoundingBox(),a+'max') for a in 'xyz'):continue
  vol=b.intersect(p).Volume()
  if vol>.001:hits.append((k,round(vol,2)))
 print(key,hits,flush=True)
 ass.add(b,name=key,color=c.Color('teal' if key=='PCB' else 'orange'))
for k in ('v27','v78','v81','v445','v443','v126'):
 ass.add(parts[k][1],name=k,color=c.Color(.3,.4,.5,.2))
ass.save('Falcon-A0-packaging.step')
