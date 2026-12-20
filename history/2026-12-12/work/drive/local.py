import cadquery as cq, numpy as np, trimesh, math
from pathlib import Path
p=Path('outputs/Falcon-Prep/drive')
def prism(x,y,z,w,d,h):
 return cq.Workplane("XY").box(w,d,h).val().translate((x,y,z))
def slot(x,y,d):
 return cq.Workplane('XY',origin=(x,y,-1)).slot2D(2+d,d,90).extrude(8).val()
plate=cq.Workplane('XY').box(42,74,5).edges('|Z').fillet(4).val().translate((0,22,2.5))
reach=15.5/math.sqrt(2)
C=37.83678151
g=plate.cut(prism(0,C,5,28,30,5.2),slot(0,C,14.4),cq.Solid.makeCylinder(8.1,8,(0,0,-1)),*[slot(u,C+v,2.5) for u,v in [(0,-reach),(-reach,0),(reach,0),(0,reach)]]).clean()
assert g.isValid() and len(g.Solids())==1
print(g.Volume(),g.Center().toTuple())
cq.exporters.export(g,str(p/'04-Drive.step'))
cq.exporters.export(g,str(p/'04-Drive.stl'),tolerance=.005,angularTolerance=.065)
m=trimesh.load(p/'04-Drive.stl')
print(m.extents,m.bounds,m.is_volume,m.volume,m.euler_number,len(m.faces))
assert m.is_volume and m.euler_number==-10 and abs(m.volume-g.Volume())<1
