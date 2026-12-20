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
from pack import B
def bore(x,y,z,d,h,v=(0,0,1)):return c.Solid.makeCylinder(d/2,h,(x,y,z),v)
def add(q,*more):return q.fuse(*more).clean()
# Two holes drilled up through existing tray slots. Narrow top pads clear solder tails.
a=box(31,5,7.5,8.6,27,5)
for y in [9,28]:
 a=add(a,box(31,y-3,11,6.6,6,10),bore(36.6,y,17.75,5.8,3,(1,0,0)))
 a=a.cut(bore(38,y,7,2.1,3.3)).cut(bore(33.4,y,17.75,2.1,7,(1,0,0)))
a=a.cut(box(37.6,4,10.5,3,29,4)).cut(box(33,17,6.5,2.6,4,8))
# Bridge under yaw motor, above tray and below its deck.
b=box(-24,58,48,48,3,6)
for s in [-1,1]:
 x=7*s
 b=add(b,box(x-3,25,7.5,6,36,5.5),box(x-3,58,12,6,3,39),bore(21*s,59,51,5.8,4,(0,1,0)))
 b=b.cut(bore(x,28,7,2.1,5.5)).cut(bore(21*s,57,51,2.1,7,(0,1,0))).cut(box(x-1.25,50,6,2.5,4,9))
# Nominal bolt shoulder and 1.15 mm underside lead keepouts
solids={k:box(*v) for k,v in B.items()}
for nm,v in [('Rail',a),('Arch',b)]:
 print(nm,v.isValid(),len(v.Solids()),flush=True)
 c.exporters.export(v,nm+'.step');solids[nm]=v
for board in ['power','control']:
 for r,i,x,y,n,h,d in list(__import__('csv').reader(open(board+'/Pins.csv')))[1:]:
  if r.startswith('H'):continue
  x,y=float(x),float(y)
  p=bore(38.45,y-4,x+9.75,1.25,1.15,(1,0,0)) if board=='control' else bore(x-25,61.85,20+y,1.25,1.15,(0,1,0))
  for nm,q in [('Rail',a),('Arch',b)]:
   if p.intersect(q).Volume()>.001: print('tail overlap',nm,board,r,i,flush=True)
def hit(a,b):
 if any(getattr(a.BoundingBox(),q+'min')>=getattr(b.BoundingBox(),q+'max')-.00001 or getattr(b.BoundingBox(),q+'min')>=getattr(a.BoundingBox(),q+'max')-.00001 for q in 'xyz'):return False
 return a.intersect(b).Volume()>.001
for k,u in [('Rail',a),('Arch',b)]:
 for n,v in solids.items():
  if n!=k and hit(u,v):print('collision',k,n,flush=True)
 for n,(_,v) in parts.items():
  if hit(u,v):print('collision',k,n,flush=True)
ass=c.Assembly()
for k,v in solids.items():
 ass.add(v,name=k,color=c.Color('teal' if k in ['power','board'] else 'orange' if k in ['Rail','Arch'] else 'steelblue'))
for k in ('v27','v78','v81','v445','v443','v126','v45'):
 ass.add(parts[k][1],name=k,color=c.Color(.3,.4,.5,.22))
ass.export('A1-assembly.step')
