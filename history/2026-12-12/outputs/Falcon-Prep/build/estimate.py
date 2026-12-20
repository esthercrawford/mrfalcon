"""Raster material estimate for fit samples, millimetres. Not a toolpath generator."""
from pathlib import Path
import numpy as np
from scipy.ndimage import distance_transform_edt
import trimesh as t
import csv
base=Path(__file__).resolve().parent
def layers(s,step=.1):
 f=s.triangles-s.bounds[0]
 nx,ny,nz=np.ceil(s.extents/[step,step,.1]).astype(int)
 areas=[]
 for i in range(nz):
  z=.1*i+.050001
  F=f[(f[:,:,2].min(axis=1)<z)&(f[:,:,2].max(axis=1)>=z)]
  P=np.roll(F,-1,axis=1)
  ix=(P[:,:,2]<z)^(F[:,:,2]<z)
  A=F[ix];B=P[ix]
  Q=(A+((z-A[:,2])/(B[:,2]-A[:,2]))[:,None]*(B-A)).reshape(-1,2,3)
  row=np.zeros((ny+2,nx+2),dtype=np.uint8)
  for q in Q:
   if q[0,1]>q[1,1]:q=q[::-1]
   x0,y0=q[0,:2]/step;x1,y1=q[1,:2]/step
   j0,j1=int(np.ceil(y0-.5)),int(np.ceil(y1-.5))
   if j1>j0:
    j=np.arange(j0,j1);k=np.round(x0+(j+.5-y0)*(x1-x0)/(y1-y0)).astype(int)
    row[j+1,k+1]^=1
  A=(np.cumsum(row,axis=1)%2).astype(bool)
  assert not np.any(A[:,-1])
  areas.append(A)
 dense=0;solid=0
 for i,A in enumerate(areas):
  if i<10 or i+10>=len(areas): filled=A
  else:
   core=distance_transform_edt(A)*step>1.68
   for j in range(i-10,i+11):core&=areas[j]
   filled=A&~core
  dense+=filled.sum()
  solid+=A.sum()
 return np.array([dense,solid])*.1*step**2
def process(base):
 tests=[]
 for ix,material,names in [(1,'PETG',['00-bearing-gauge','09_grip','Eye-seat','Eye-strap']),(2,'PLA',['Eye-seat','07-finish-sample'])]:
  total=nominal=0
  for name in names:
   s=t.load(base.parent/'checks'/(name+'.stl'))
   full,shell=layers(s)
   fill=full+.30*(shell-full);nominal+=s.volume;total+=fill
   print(name,full,shell,s.volume,flush=True)
   assert abs(shell/s.volume-1)<.015
   tests.append([ix,material,name,round(s.volume,1),round(shell,1),round(full,1),round(fill,1),round(fill*(1.27 if ix==1 else 1.24)/1000,1)])
  print(ix,material,'total volume, solid upper, mass, time high-speed, time low-speed',total,nominal,total*(1.27 if ix==1 else 1.24)/1000,8+total/(60*(5 if ix==1 else 7)),8+total/(60*(2.5 if ix==1 else 3)),flush=True)
 with (base/'Sample-estimates.csv').open('w') as fp:
  w=csv.writer(fp);w.writerow(['Plate','Material','Check','Solid STL mm3','Solid raster mm3','Walls and skins mm3','Total with partial infill mm3','Expected g before waste']);w.writerows(tests)
if __name__=='__main__':process(base)
