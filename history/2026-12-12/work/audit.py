import json,numpy as np,manifold3d as md
from scipy.spatial import ConvexHull
from math import *
M=md.Manifold
data=json.load(open('curves.json'))
parts={n:M(md.Mesh(np.array(v,np.float32),np.array(f,np.uint32))) for n,c,g,v,f in data if g!=3}
def merge(which):return M.batch_boolean([parts[n] for n,c,g,v,f in data if g in which],md.OpType.Add)
body=merge([0]); head=merge([1,2])
print('Body',body.bounding_box(),'Head',head.bounding_box())
for label,m in [('body',body),('head',head)]:
 print(label,'area',m.surface_area(),'mm2', 'thin 1.6mm x 1.24 g/cc',m.surface_area()*.0016*1.24)
print('base z<1',(body^M.cube((400,400,2),True)).bounding_box())
v=head.to_mesh().vert_properties[:,:3].copy()
v=v[ConvexHull(v).vertices]-[0,0,181]
low,high=np.array(body.bounding_box()).reshape(2,3)
for p in range(-10,13):
 a=radians(p);x,y,z=v.T;y,z=y*cos(a)-z*sin(a),181+y*sin(a)+z*cos(a)
 for t in range(-15,16):
  r=radians(t); pos=np.array([x*cos(r)-y*sin(r),x*sin(r)+y*cos(r),z])
  low=np.minimum(low,pos.min(1));high=np.maximum(high,pos.max(1))
print('Envelope 1 deg',low,high,high-low)
for p in (-10,0,6,12):
 a=radians(p)
 q=head.translate((0,0,-181)).rotate((p,0,0)).translate((0,0,181))
 print('pitch',p,'overlap cm3',(q^body).volume()/1000,'crown chest cm3',((parts['Crown'].translate((0,0,-181)).rotate((p,0,0)).translate((0,0,181)))^parts['Chest']).volume()/1000)
 f=94*cos(a)-55.8*sin(a);h=181-94*sin(a)-55.8*cos(a)
 print('lamp center forward height from pivot axis',f,h,'hit',f+h*tan(radians(34-p)),'nose',-q.bounding_box()[1])
for z in [42,47,74]:
 b=parts['Chest']^M.cube((300,300,.05),True).translate((0,0,z))
 print(z,b.bounding_box())
