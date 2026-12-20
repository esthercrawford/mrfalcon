import cadquery as cq,trimesh
p=cq.Workplane().box(68,24,12,centered=(True,True,False)).edges('|Z').fillet(2)
for x,d in [(-34,5),(-24,5),(-12,5.05),(0,5.15),(12,5.25),(24,5.35)]:
 p=p.cut(cq.Workplane().center(x,5).circle(d/2).extrude(15))
for x,d in zip([-24,-12,0,12,24],[1.75,2.6,3.5,2.5,2.6]):
 p=p.cut(cq.Workplane().center(x,-6).circle(d/2).extrude(15))
for x,d in zip([-18,-6,6,18],[5.05,5.15,5.25,5.35]):
 p=p.cut(cq.Workplane('XZ').center(x,6).circle(d/2).extrude(16,both=True))
p.val().exportStl('First/09_grip.stl',.02,.08,relative=False)
m=trimesh.load('First/09_grip.stl')
assert m.is_volume and len(m.split())==1
print(m.extents)
