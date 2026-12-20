exec(open('audit.py').read().split("print('Body'")[0])
import trimesh as tr
t=head.to_mesh()
m=tr.Trimesh(t.vert_properties[:,:3],t.tri_verts,process=False)
print('surface center and radius',m.centroid,np.linalg.norm(m.vertices-[0,0,181],axis=1).max(),flush=True)
def pose(a,p,y):return a.translate((0,0,-181)).rotate((p,0,y)).translate((0,0,181))
# carve an axially symmetric keepout, rotate each vertex over all yaw, take convex hull
vs=parts['Crown'].to_mesh().vert_properties[:,:3].copy()-[0,0,181]
print('max R',np.linalg.norm(vs,axis=1).max())
from scipy.spatial import ConvexHull
cloud=[]
for a in np.radians(np.arange(-10,12.1,.5)):
 x,y,z=vs.T
 cloud.append(np.array([np.hypot(x,y*cos(a)-z*sin(a)),181+y*sin(a)+z*cos(a)]).T)
q=np.vstack(cloud);q=q[ConvexHull(q).vertices]
ang=np.arange(0,2*pi,pi/32)
offset=np.stack((np.cos(ang),np.sin(ang)),axis=1)*3.0
q=(q[:,None,:]+offset).reshape(-1,2)
q=q[ConvexHull(q).vertices]
a=np.arange(120)*(pi/60)
xyz=np.vstack([np.column_stack([r*np.cos(a),r*np.sin(a),np.full(len(a),z)]) for r,z in q if r>0 and z<142])
tool=M.hull_points(xyz)
torso=parts['Chest']-tool
print('trim',torso.volume(),torso.bounding_box(),len(torso.decompose()),flush=True)
check=M.batch_boolean([torso]+[parts[n] for n,c,g,v,f in data if g==0 and n!='Chest'],md.OpType.Add)
for n,o in [('Chest-cut-study',torso),('Keepout',tool)]:
 a=o.to_mesh();mesh=tr.Trimesh(a.vert_properties[:,:3],a.tri_verts,process=False)
 assert mesh.is_volume
 mesh.export('../outputs/Review/'+n+'.stl')
d=[]
for p in [-10,-5,0,5,10,12]:
 for y in [-15,-7.5,0,7.5,15]:
  h=pose(head,p,y)
  d.append((h.min_gap(check,20),p,y))
print('minimum sample',min(d),flush=True)
print('estimated surface torque neutral',m.centroid[1]*.19336*.00981)
