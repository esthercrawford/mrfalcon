exec(open('audit.py').read().split("print('Body'")[0])
import trimesh as tr
for n in ['Crown','Light','Lip','Chin']:
 print(n,parts[n].bounding_box())
m=head.to_mesh();v=m.vert_properties[:,:3].copy()
v=v[ConvexHull(v).vertices]-[0,-35,185]
low,high=np.array(body.bounding_box()).reshape(2,3)
for p in range(-10,13):
 a=radians(p);x,y,z=v.T;y,z=y*cos(a)-z*sin(a)-35,185+y*sin(a)+z*cos(a)
 for t in range(-15,16):
  r=radians(t);pos=np.array([x*cos(r)-y*sin(r),x*sin(r)+y*cos(r),z])
  low=np.minimum(low,pos.min(1));high=np.maximum(high,pos.max(1))
print('new envelope',low,high,high-low)
