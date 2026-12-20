import numpy as np,json,trimesh as tm
m=[tm.Trimesh(v,f) for k,n,c,g,v,f in json.load(open('work/prep/buildstudy/I/model.json')) if k=='v772'][0]
m.apply_translation([0,89.5,-124.5])
m.apply_transform(tm.transformations.rotation_matrix(np.deg2rad(52),[1,0,0]))
for x in [0,17,20,22.5,24.9,25.1,26,28,31]:
 t=tm.intersections.mesh_plane(m,[1,0,0],[x,0,0])[:,:,1:]
 def cross(y):
  a=t[(t[:,0,0]>y)!=(t[:,1,0]>y)]
  z=a[:,0,1]+(a[:,1,1]-a[:,0,1])*(y-a[:,0,0])/(a[:,1,0]-a[:,0,0])
  return sorted(np.round(z[(z<23)&(z>-6)],1).tolist())
 print(x,[(y,cross(y)) for y in [-8,-6,-4,-3,0,3,4,6,8]])
