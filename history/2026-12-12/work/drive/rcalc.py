import numpy as np, scipy.interpolate as si, trimesh as tm, vtk, json,sys, math, csv
from pathlib import Path
d=Path('work/drive')
filename=Path('work/prep/buildstudy/I/model.json')
if not filename.exists():filename=d/'model.json'
print(filename,flush=True)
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

 pp=c(np.linspace(0,t[-1],int(t[-1]/.3)+2))
 def gap(points,pitch,delta):
  x,yy,z=points.T
  if pitch:
   x,yy,z=185-z,yy+35,x+17
  yy=yy-37.83678151-delta
  local=np.stack([(x+yy)/np.sqrt(2),(yy-x)/np.sqrt(2),z-28.5],axis=1)
  D=np.abs(local)-[10,10,13.5]
  sd=np.minimum(D.max(axis=1),0)+np.linalg.norm(np.maximum(D,0),axis=1)
  return sd.min()-rad
 pitchLocal=tm.transform_points(pp,np.linalg.inv(matrix(y,0)))
 return [round(float(min(gap(pp,False,delta) for delta in [-1,0,1])),3),round(float(min(gap(pitchLocal,True,delta) for delta in [-1,0,1])),3)]
opt={}
with open('outputs/Falcon-Prep/drive/Cable.csv','w') as fp:
 w=csv.writer(fp);w.writerow(['Trial branch','Nod','Turn','Yaw motor box gap mm','Pitch motor box gap mm'])
 for n in paths:
  rows=[]
  for p in range(-8,9,2):
   for y in range(-15,16,3):
    v=sample(n,p,y);rows.append(v);w.writerow([n,p,y]+v)
  print(n,np.min(rows,axis=0))
