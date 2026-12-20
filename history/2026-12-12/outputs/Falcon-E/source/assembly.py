import manifold3d as md, numpy as np,json,trimesh as tr,itertools,sys
from pathlib import Path
M=md.Manifold
def mesh(v,f):
 a=M(md.Mesh(np.asarray(v,np.float32),np.asarray(f,np.uint32)))
 assert a.status()==md.Error.NoError,a.status()
 return a
def join(l):return M.batch_boolean(list(l),md.OpType.Add)
def scale(a,k,p=None):
 l=np.array(a.bounding_box()).reshape(2,3).mean(0) if p is None else np.array(p)
 return a.translate(-l).scale(k).translate(l)
def box(x,y,z,w,d,h):return M.cube((w,d,h),True).translate((x,y,z))
def cy(x,y,z,r,h):return M.cylinder(h,r,quality=60,center=True).translate((x,y,z))
def rd(x,y,z,r,h):return cy(0,0,0,r,h).rotate((90,0,0)).translate((x,y,z))
def pose(a,g,p,y):
 if g==2:a=a.translate((0,35,-185)).rotate((p,0,0)).translate((0,-35,185))
 if g:a=a.rotate((0,0,y))
 return a
pieces={}
def put(n,c,g,m,kind='core'):
 if isinstance(c,str):c=[int(c[i:i+2],16)/255 for i in [0,2,4]]
 assert m.status()==md.Error.NoError and m.volume()>0,n
 pieces[n]=(c,g,m,kind)
for n,c,g,v,f in json.load(open('core.json')):
 put(n,c,g,mesh(v,f))
def check(group):
 k=0
 for n,m in itertools.combinations(group,2):
  a,b=pieces[n][2],pieces[m][2]
  l,h=np.array(a.bounding_box()).reshape(2,3);q,t=np.array(b.bounding_box()).reshape(2,3)
  if np.any(np.minimum(h,t)-np.maximum(l,q)<.001):continue
  vol=(a^b).volume()
  if vol>.01:print('overlap',n,m,round(vol,2));k+=1
 print('overlap count',k,flush=True)
check(pieces)
if 'test' in sys.argv:quit()
a=tr.load("Forward-pivot-clearance-tool.stl")
tool=mesh(a.vertices,a.faces)
raw={n:mesh(v,f) for n,c,g,v,f in json.load(open('curves.json')) if g!=3}
cols={n:c for n,c,g,v,f in json.load(open('curves.json'))}
body=raw['Chest'].scale((1.075,1,1))-tool
# Compound torso cavity with a flat removable underside, throat and cable exit
inside=scale(body,(.96,.965,.96),(0,15,64))+cy(0,0,111,40,43)+box(0,11,5,95,93,15)+box(0,95,13,17,39,10)
# Port seats and optical modules
crown=raw['Crown']
hood=scale(crown,(.978,.977,.975))
throat=cy(0,0,123,43,58)
guard=cy(0,0,125,39.9,36)-cy(0,0,125,37.3,40)
put('Neck sleeve','F2E1CA',0,guard,'outer')
# Remove the fixed sleeve envelope, transformed into the pitch frame
throat=M.hull_points(np.vstack([pose(cy(0,0,125,41.7,40),2,p,0).to_mesh().vert_properties[:,:3] for p in range(-12,11,2)]))
hood+=throat
for i in [-1,1]:
 hood+=rd(i*30,-77,194,11.15,7.2)
# core structure for the optical bridge
shoe=(box(0,-29,242,37,17,28.8)^hood)
shoe-=join(cy(x,-29,233,3.4,15) for x in [-10,10])
put('Crown saddle','425866',2,shoe)
# hollow the parts, retain common mating surfaces
def skin(n,m,g):
 put(n,cols.get(n,'F1DFCA'),g,m,'outer')
collar=raw['Collar']-body
tag=raw['Tag']
stem=rd(0,-53,86,3,7)
body=body-(rd(0,-57,86,3.5,15)+tag)
skin('Tag',tag+stem,0)
skin('Collar',collar-tag,0)
case=body-inside-rd(0,-44,58,20.6,11)-box(0,77,6.5,32,31,3)
# lower access opening
skin('Chest',case,0)
for n in ['Tail','L Haunch','R Haunch','L Hind paw','R Hind paw','L Foreleg','R Foreleg','L Paw','R Paw']:
 obj=raw[n]-body
 if 'paw' in n.lower():obj-=raw[n[0]+' Foreleg'] if 'Paw' in n else raw[n[0]+' Haunch']
 if 'Foreleg' in n:obj-=raw[n[0]+' Haunch']
 skin(n,obj,0)
# Decorative volumes remain separable at the colour breaks
holes=join(rd(i*30,-85,194,10.4,19) for i in [-1,1])
lightway=box(0,-88,130,49,23,28)
muzzle=join(raw[n] for n in ['Chin','Cheek1','Cheek-1'])
chinVoid=scale(muzzle,(.96,.95,.92))
cavity=hood+chinVoid+lightway
skin('Crown',crown-cavity-holes,2)
for i,k in [(-1,'L'),(1,'R')]:
 e=raw[k+' Ear']
 skin(k+' Ear',e-scale(e,(.9,.92,.935))-crown,2)
 skin(k+' Brow',raw[k+' Brow']-crown,2)
 for label in ['Socket','Eye','Iris','Pupil','Spark']:
  n=k+'2 '+label
  skin(n,raw[n]-hood,2)
for j in range(3):
 n='Tuft'+str(j)
 skin(n,raw[n]-crown,2)
for n in ('Nose','Mouth','Lip','Light'):
 skin(n,raw[n],2)
skin('Muzzle',muzzle-crown-cavity-raw['Nose']-raw['Light']-raw['Lip'],2)
# add component volumes
put('LED bar','FFD994',2,box(0,0,0,40,9,1.8).rotate((-52,0,0)).translate((0,-87.4,132.9)))
put('USB seat','273849',0,box(0,77,6.5,31,30,2))
# inspect
# Component carriers and light guides in the new shell
ink='465568'
bridge=box(0,-72,194,84,3,9)
for i in [-1,1]:
 bridge+=rd(i*30,-72,194,12.8,3)
 bridge+=rd(i*30,-77,194,12.8,7)-rd(i*30,-77,194,11.15,9)
 bridge-=rd(i*30,-72,194,5.5,6)
bridge=bridge^hood
put('Optical carrier',ink,2,bridge)
put('Luminaire cradle',ink,2,(box(0,0,0,46,18,3).rotate((-52,0,0)).translate((0,-84.17,135.41))^cavity))
put('Speaker bezel',ink,0,rd(0,-44,58,20.48,10)-rd(0,-44,58,20.1,11))
put('Switch seat',ink,0,box(0,-44,80.5,24,12,2.9))
data=[]
for n,(c,g,a,k) in pieces.items():
 o=a.to_mesh()
 data.append([n,c,g,k,o.vert_properties[:,:3].tolist(),o.tri_verts.tolist()])
json.dump(data,open('model.json','w'))
print('objects',len(data))
for n,(c,g,a,k) in pieces.items():
 if k!='core':continue
 for m,(d,h,b,j) in pieces.items():
  if j=='core':continue
  l,r=np.array(a.bounding_box()).reshape(2,3);q,t=np.array(b.bounding_box()).reshape(2,3)
  if np.any(np.minimum(r,t)-np.maximum(l,q)<.001):continue
  vol=(a^b).volume()
  if vol>.01:print('inside',n,m,round(vol,2))
