from pathlib import Path
import json,trimesh as tr,numpy as np
root=Path('../../../../2026-12-12/i-w')
data=json.loads((root/'work/prep/buildstudy/I/model.json').read_text())
parts={int(k[1:]):tr.Trimesh(v,f) for k,n,c,i,v,f in data}
for i in [686,553,624,709,693]:
 m=parts[i]; print(i,m.is_volume,m.volume,m.bounds,m.body_count)
import manifold3d as md
def solid(m):
 a=md.Manifold(md.Mesh(np.array(m.vertices,np.float32),np.array(m.faces,np.uint32)))
 assert a.status()==md.Error.NoError
 return a
def save(m,name,angle=-90):
 m=m.copy().apply_transform(tr.transformations.rotation_matrix(np.radians(angle),[1,0,0]))
 m.apply_translation(-m.bounds.mean(0)+[0,0,m.extents[2]/2])
 assert m.is_volume and m.body_count==1
 m.export(name+'.stl')
 print(name,m.extents,round(m.volume),tr.load(name+'.stl').is_volume)
face=solid(parts[686])
for i in [608,693,624,709,611,696]:
 print('Overlap',i,(face^solid(parts[i])).volume())
save(parts[686],'Falcon-Face-PLA')
save(parts[553],'Falcon-Back-PLA',90)
for i,angle,side in [(624,20,'L'),(709,-20,'R')]:
 m=parts[i].copy().apply_transform(tr.transformations.rotation_matrix(np.radians(angle),[0,0,1]))
 save(m,'Falcon-Strap-'+side+'-PETG')
cut=face^md.Manifold.cube([61,51,61]).translate([0,-100,166])
for a in cut.decompose():print('cut',a.volume(),a.bounding_box())
a=max(cut.decompose(),key=lambda a:a.volume()).to_mesh()
save(tr.Trimesh(a.vert_properties[:,:3],a.tri_verts),'TEST-Eye-Cutaway-PLA',0)
