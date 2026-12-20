import numpy as np, scipy.interpolate as si, trimesh as tm, fcl, json,sys, math, csv
from pathlib import Path
d=Path('work/route')
filename=Path('work/prep/buildstudy/I/model.json')
if not filename.exists():filename=d/'model.json'
print(filename,flush=True)
meshes={};group={}
for k,n,c,g,v,f in json.load(open(filename)):
 if k=='v780' or 'pixel' in n:continue
 meshes[k]=tm.Trimesh(v,f,process=False);group[k]=g
models=[]
for k,m in meshes.items():
 a=fcl.BVHModel();a.beginModel(len(m.faces),len(m.vertices));a.addSubModel(m.vertices,m.faces);a.endModel();models.append((k,fcl.CollisionObject(a)))
# Control vertices in fixed, yaw, head coordinates at neutral
paths={
 'trunk':(5.4,[[0,0,-12,-37.5,35],[0,0,-12,-40,53],[.15,0,-10,-41,68],[.38,0,-9,-34,87],[.74,0,-11,-29,105],[.90,0,-16,-20,124],[1,0,-19,-8,141],[1,0,-19,-5,150]]),
 'pitch':(4.3,[[1,0,-19,-5,150],[1,.06,-16,-5,165],[1,.26,-13,-7,181],[1,.55,-13,-6,196],[1,.89,-17,-6,212],[1,1,-28,-12,222],[1,1,-32,-26,228]]),
 'left':(3,[[1,1,-32,-26,228],[1,1,-32,-39,227],[1,1,-29,-49,222],[1,1,-26,-54,218]]),
 'right':(3,[[1,1,-32,-26,228],[1,1,-31,-44,231],[1,1,-18,-51,231],[1,1,0,-52,231],[1,1,17,-51,231],[1,1,26,-54,218]]),
 'lamp':(1.7,[[1,1,-32,-26,228],[1,1,-44,-40,220],[1,1,-57,-45,202],[1,1,-53,-47,183],[1,1,-34,-54,166],[1,1,-14,-60,156],[1,1,-10,-75,141]]),
 'motor':(2.7,[[1,0,-19,-5,150],[1,0,-14,-4,158],[1,0,-6,1,168],[1,0,-6,3,181]])}
def matrix(y,p):
 return tm.transformations.rotation_matrix(math.radians(y),[0,0,1])@tm.transformations.rotation_matrix(math.radians(p),[1,0,0],[0,-35,185])
def sample(n,p,y,debug=False):
 rad,keys=paths[n]
 xyz=np.array([(matrix(a*y,b*p)@np.r_[x,1])[:3] for a,b,*x in keys])
 t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(xyz,axis=0),axis=1))]
 c=si.CubicSpline(t,xyz,bc_type='natural')
 u=np.linspace(0,t[-1],120)
 radii=np.linalg.norm(c(u,1),axis=1)**3/np.maximum(1e-12,np.linalg.norm(np.cross(c(u,1),c(u,2)),axis=1))
 points=c(np.linspace(0,t[-1],int(np.ceil(t[-1]/3))+1))
 best=1e6;hit='';contacts={}
 for a,b in zip(points,points[1:]):
  direction=b-a;h=np.linalg.norm(direction)
  obj=fcl.CollisionObject(fcl.Capsule(rad,h),fcl.Transform(tm.geometry.align_vectors([0,0,1],direction/h)[:3,:3],(a+b)/2))
  for k,mn,ma,o in obs:
   if ((mn-np.maximum(a,b)>rad+4).any() or (np.minimum(a,b)-ma>rad+4).any()):continue
   dist=fcl.distance(obj,o)
   if dist<best:best=dist;hit=k
   if dist<1.0 and (k not in contacts or dist<contacts[k][0]):contacts[k]=(round(float(dist),3),np.round(a,1).tolist())
 if debug or best<0:print(n,p,y,round(best,3),hit,contacts,round(min(radii),2),round(t[-1],1),flush=True)
 return [n,p,y,rad,round(sum(np.linalg.norm(np.diff(c(u),axis=0),axis=1)),2),round(min(radii),2),round(best,3) if hit else 4,hit],points
rows=[];neutral={}
for p in ([-8,0,8] if len(sys.argv)==1 else [-8,-6,-4,-2,0,2,4,6,8]):
 for y in ([-15,0,15] if len(sys.argv)==1 else [-15,-12,-9,-6,-3,0,3,6,9,12,15]):
  obs=[]
  for k,o in models:
   t=matrix(y if group[k] else 0,p if group[k]==2 else 0)
   o.setTransform(fcl.Transform(t[:3,:3],t[:3,3]))
   bbox=tm.transform_points(tm.bounds.corners(meshes[k].bounds),t)
   obs.append((k,bbox.min(axis=0),bbox.max(axis=0),o))
  for n in paths:
   r,pts=sample(n,p,y,y==0 and p==0)
   rows.append(r)
   if p==y==0:neutral[n]=[r[3],np.round(pts,3).tolist()]
for n in paths:
 rr=[r for r in rows if r[0]==n]; print(n,'min gap',min(rr,key=lambda z:z[6]),'min R',min(z[5] for z in rr),'L',min(z[4] for z in rr),max(z[4] for z in rr))
(d/'route.json').write_text(json.dumps(neutral))
with open(d/'routes.csv','w') as fp:csv.writer(fp).writerows([['Branch','Pitch','Yaw','Envelope radius mm','Path length mm','Min radius mm','Min surface gap capped at 4 mm','Closest solid']]+rows)
