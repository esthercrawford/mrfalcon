import cadquery as c,trimesh as t,numpy as np
from pathlib import Path
d=Path(__file__).resolve().parent
m=c.importers.importStep(str(d/'Muzzle-L1.step')).val().translate((0,88.95,-124.5)).rotate((0,0,0),(1,0,0),52)
def mesh(obj):
 v,f=obj.tessellate(.005,.08)
 return t.Trimesh([x.toTuple() for x in v],f)
b=t.load(d.parents[1]/'history/2026-12-12/outputs/Falcon-Prep/optics/03-Bezel.stl').apply_translation((0,0,-2.5))
p=c.Workplane('XY',origin=(0,0,6.5)).box(49,14,1.5,centered=(True,True,False)).edges('|Z').fillet(2).faces('>Z').workplane().pushPoints([(-20.4,0),(20.4,0)]).hole(3.6).val()
w=c.Workplane('XY',origin=(0,0,-1.5)).box(32,10,3,centered=(True,True,False)).edges('|Z').fillet(.8).val()
e=c.Solid.makeBox(10,10,4.25,(-5,-5,2.0))
tape=c.Solid.makeBox(10,10,.25,(-5,-5,6.25))
mm=mesh(m)
print(mm.is_volume,flush=True)
for a in [p,w,e,tape]:
 print(a.Volume(),m.intersect(a).Volume(),mesh(a).intersection(b,engine='manifold',check_volume=False).volume,flush=True)
print('bezel vs muzzle',b.intersection(mm,engine='manifold',check_volume=False).volume)
assert mm.is_volume and b.is_volume
from itertools import combinations
for first,second in combinations([p,w,e,tape],2):
 assert first.intersect(second).Volume()<0.001
assert b.intersection(mm,engine='manifold').volume<0.001
assembly=c.Assembly()
for name,obj in [('plate',p),('window',w),('max_module_envelope',e),('bond',tape)]:
 assert m.intersect(obj).Volume()<0.001
 assert mesh(obj).intersection(b,engine='manifold').volume<0.001
 assembly.add(obj,name=name)
assembly.export(str(d/'Stack-study.step'))
# Reference A5 illuminated area in metres, relative to light exit
from math import pi,cos,sin,radians
for x,y in [(0,.153),(.074,.048),(.074,.258)]:
 h=.1274
 r=(x*x+y*y+h*h)**.5
 print(x,y,round(168/pi*(cos(radians(55))*h+sin(radians(55))*y)*h/r**4))
 # worst-case simple center ray through the 8mm slot, no refraction
 q=(sin(radians(55))*h-cos(radians(55))*y)/(cos(radians(55))*h+sin(radians(55))*y)
 print("max emitter setback in mm",round(4/abs(q),2))
