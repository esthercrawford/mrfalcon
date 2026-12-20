import json,numpy as np,trimesh
import manifold3d as md
M=md.Manifold
items=json.load(open('curves.json'))
def mesh(v,f):return M(md.Mesh(np.asarray(v,np.float32),np.asarray(f,np.uint32)))
parts={n:mesh(v,f) for n,c,g,v,f in items if g!=3}
m=M.batch_boolean(list(parts.values()),md.OpType.Add)
print('islands',[(round(a.volume()),a.bounding_box()) for a in m.decompose() if a.volume()>1])
a=max(m.decompose(),key=lambda x:x.volume()).scale(.4).to_mesh()
mm=trimesh.Trimesh(a.vert_properties[:,:3],a.tri_verts,process=False)
print(mm.is_volume,mm.is_watertight,mm.extents)
if mm.is_volume:mm.export('Shape-sample.stl')
for n in ('Chin','Lip','Light','Crown'):
 for angle in [-10,0,10,12,15]:
  q=parts[n].translate((0,0,-181)).rotate((angle,0,0)).translate((0,0,181))
  print(n,angle,[(target,round(q.min_gap(parts[target],20),2)) for target in ('Collar','Tag')])
from itertools import product
gaps=[]
for n,p,y,target in product(['Crown','Lip','Chin','Light'],[-10,0,6,10,12],[-15,-7.5,0,7.5,15],['Tag','Collar']):
 q=parts[n].translate((0,0,-181)).rotate((p,0,y)).translate((0,0,181))
 gaps.append((q.min_gap(parts[target],20),n,p,y,target))
print('min sampled mm / part / pitch / yaw / target',min(gaps))
