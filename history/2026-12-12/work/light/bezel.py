from pathlib import Path
import cadquery as cq,numpy as np
def box(x,y,z,u,v,w,r=0):
 a=cq.Workplane('XY').box(x,y,z)
 if r:a=a.edges('|Z').fillet(r)
 return a.val().translate((u,v,w))
def rod(x,d,z,l):return cq.Solid.makeCylinder(d*.5,l,(x,0,z))
p=Path('outputs/Falcon-Prep/optics')
frame=box(49,14,9,0,0,2,2).cut(box(32.6,10.6,9,0,0,3),box(29,8,4,0,0,-2),box(5,5,6,-10,-6,4.5))
plate=box(49,14,1.5,0,0,7.25,2)
for x in [-20.4,20.4]:
 frame=frame.cut(rod(x,6.8,-3.8,5),rod(x,3.6,-1,9))
 plate=plate.cut(rod(x,3.6,5.25,4))
print(frame.Volume(),plate.Volume())
assert abs(frame.Volume()-2727.478)<.01 and abs(plate.Volume()-993.313)<.01
for part,name in [(frame,'Bezel'),(plate,'Plate')]:
 assert part.isValid() and len(part.Solids())==1
 cq.exporters.export(part,str(Path('work/light')/(name+'.step')))
cq.exporters.export(frame.translate((0,0,2.5)),str(p/'03-Bezel.stl'),tolerance=.01,angularTolerance=.08)
