import numpy as np, scipy.interpolate as si, trimesh as tm, vtk, json,sys, math, csv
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
 from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
 pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(np.ascontiguousarray(m.vertices,dtype=np.float64),deep=True))
 cells=vtk.vtkCellArray();cells.SetCells(len(m.faces),numpy_to_vtkIdTypeArray(np.c_[np.full(len(m.faces),3,dtype=np.int64),m.faces].ravel(),deep=True))
 data=vtk.vtkPolyData();data.SetPoints(pts);data.SetPolys(cells);o=vtk.vtkCellLocator();o.SetDataSet(data);o.BuildLocator()
 models.append((k,o,m.bounds))
# Control vertices in fixed, yaw, head coordinates at neutral
paths={
 'trunk':(5.4,[[0,0,-12,-37.5,35],[0,0,-12,-40,53],[.15,0,-10,-41,68],[.38,0,-9,-34,87],[.74,0,-11,-29,105],[.90,0,-16,-20,124],[1,0,-18.4,-8,141],[1,0,-18.7,-5,150]]),
 'pitch':(4.3,[[1,0,-18.7,-5,150],[1,.06,-16,-5,165],[1,.26,-13,-3,181],[1,.55,-13,-4,196],[1,.84,-15,-7,212],[1,1,-23,-14,225],[1,1,-32,-26,229]]),
 'left':(3,[[1,1,-32,-26,229],[1,1,-32,-39,227],[1,1,-26,-51,219]]),
 'right':(3,[[1,1,-32,-26,229],[1,1,-31,-44,231],[1,1,-18,-51,231],[1,1,0,-52,231],[1,1,12,-51,229],[1,1,26,-51,222]]),
 'lamp':(1.7,[[1,1,-32,-26,229],[1,1,-46,-42,220],[1,1,-57,-46,202],[1,1,-54,-48,181],[1,1,-38,-60,163],[1,1,-18,-63,155],[1,1,-10,-75,141]]),
 'motor':(2.7,[[1,0,-18.7,-5,150],[1,0,-14,-4,158],[1,0,-8,1,168],[1,0,-7,3,181]])}
def matrix(y,p):
 return tm.transformations.rotation_matrix(math.radians(y),[0,0,1])@tm.transformations.rotation_matrix(math.radians(p),[1,0,0],[0,-35,185])
def sample(n,p,y,debug=False):
 rad,keys=paths[n]
 xyz=np.array([(matrix(a*y,b*p)@np.r_[x,1])[:3] for a,b,*x in keys])
 t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(xyz,axis=0),axis=1))]
 if n in ('trunk','pitch'):
  from scipy.optimize import brentq
  vec=np.zeros_like(xyz)
  if n=='pitch':vec[:,1]=[0,.34,.96,.83,.34,0,0];goal=106.0
  else:vec[:,0]=[0,.21,.66,1,.67,.24,0,0];goal=127.5
  def fit(k):
   x=xyz+k*vec
   t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(x,axis=0),axis=1))]
   return t,si.CubicSpline(t,x,bc_type='natural')
  def residual(k):
   t,c=fit(k)
   return np.linalg.norm(np.diff(c(np.linspace(0,t[-1],120)),axis=0),axis=1).sum()-goal
  t,c=fit(brentq(residual,0,50))
  if n=='pitch':
   from scipy.optimize import minimize
   U=np.linspace(0,t[-1],121)
   z0=c(t)
   rot=matrix(y,0)[:3,:3]
   def poly(w):
    z=z0.copy()
    z[1:-1]+=w.reshape((-1,3)) @ rot.T
    return si.CubicSpline(t,z,bc_type='natural')
   def err(w):
    spline=poly(w)
    return np.linalg.norm(np.diff(spline(U),axis=0),axis=1).sum()-goal
   def cost(w):
    poly1=poly(w);u=poly1(U,1);v=poly1(U,2)
    norm=np.linalg.norm(np.cross(u,v),axis=1)/np.linalg.norm(u,axis=1)**3
    return np.mean((norm*16)**6)+np.sum(w*w)*.002
   if p not in opt:
    solve=minimize(cost,np.zeros(15),method='SLSQP',bounds=[(-1,1),(-3,3),(-3,3)]*5,constraints={'type':'eq','fun':err},options={'maxiter':40})
    opt[p]=solve.x
   c=poly(opt[p])
 else:c=si.CubicSpline(t,xyz,bc_type='natural')
 u=np.linspace(0,t[-1],120)
 radii=np.linalg.norm(c(u,1),axis=1)**3/np.maximum(1e-12,np.linalg.norm(np.cross(c(u,1),c(u,2)),axis=1))
 points=c(np.linspace(0,t[-1],int(np.ceil(t[-1]/3))+1))
 best=1e6;hit='';contacts={}
 step=.6
 pp=c(np.linspace(0,t[-1],int(t[-1]/step)+2))
 rel=[tm.transform_points(pp,np.linalg.inv(matrix(y if g else 0,p if g==2 else 0))) for g in range(3)]
 a=vtk.reference(0);b=vtk.reference(0);ds=vtk.reference(0.0);near=[0.]*3
 for k,o,(mn,ma) in models:
  if k=={'left':'v611','right':'v696'}.get(n):continue
  xyz=rel[group[k]]; cap=rad+min(4,max(1.5,best))
  mask=((xyz>=mn-cap)&(xyz<=ma+cap)).all(axis=1)
  for x in xyz[mask]:
   if not o.FindClosestPointWithinRadius(x,cap,near,a,b,ds):continue
   dist=math.sqrt(float(ds))-rad
   if dist<best:best=dist;hit=k
   if dist<1.2 and (k not in contacts or dist<contacts[k][0]):contacts[k]=(round(float(dist),3),np.round(x,1).tolist())
 if debug or (best<0 and (p in [-8,0,8] and y==0)):print(n,p,y,round(best,3),hit,contacts,round(min(radii),2),round(t[-1],1),flush=True)
 return [n,p,y,rad,round(sum(np.linalg.norm(np.diff(c(u),axis=0),axis=1)),2),round(min(radii),2),round(best,3) if hit else 4,hit],points
opt={};rows=[];neutral={}
for p in ([-8,0,8] if len(sys.argv)==1 else [-8,-6,-4,-2,0,2,4,6,8]):
 for y in ([-15,0,15] if len(sys.argv)==1 else [-15,-12,-9,-6,-3,0,3,6,9,12,15]):
  for n in paths:
   r,pts=sample(n,p,y,y==0 and p==0)
   rows.append(r)
   if p==y==0:neutral[n]=[r[3],np.round(pts,3).tolist()]
for n in paths:
 rr=[r for r in rows if r[0]==n]; print(n,'min gap',min(rr,key=lambda z:z[6]),'min R',min(z[5] for z in rr),'L',min(z[4] for z in rr),max(z[4] for z in rr))
(d/'better.json').write_text(json.dumps(neutral))
with open(d/'betters.csv','w') as fp:csv.writer(fp).writerows([['Branch','Pitch','Yaw','Envelope radius mm','Path length mm','Min radius mm','Min surface gap capped at 4 mm','Closest solid']]+rows)
