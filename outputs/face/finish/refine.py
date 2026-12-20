import cadquery as cq, trimesh as tr, numpy as np
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRepTools import BRepTools
q=cq.Shape.importBrep('../../../../../2026-12-12/i-w/work/prep/buildstudy/I/v686.brep')
q=q.intersect(cq.Solid.makeBox(61,51,61,(0,-100,166)))
print(q.Volume(),len(q.Solids()),q.isValid())
BRepTools.Clean_s(q.wrapped)
BRepMesh_IncrementalMesh(q.wrapped,.012,False,.055,True).Perform()
v,f=q.tessellate(.022,.08)
m=tr.Trimesh([p.toTuple() for p in v],f)
print(m,m.is_volume,m.volume,m.bounds,m.body_count)
assert m.is_volume and m.body_count==1 and abs(m.volume/q.Volume()-1)<.001
m.apply_transform(tr.transformations.rotation_matrix(-np.pi/2,[1,0,0]))
m.apply_translation(-m.bounds.mean(0)+[0,0,m.extents[2]/2])
m.export('Falcon-Curved-Eye.stl')
print(tr.load('Falcon-Curved-Eye.stl').is_volume,m.extents)
