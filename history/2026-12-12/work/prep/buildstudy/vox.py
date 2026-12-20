import math,csv,ctypes as C,json,numpy as np,sys
from pathlib import Path
R=C.CDLL('./voxel.dylib').voxel
P=C.c_void_p;I=C.c_int;D=C.c_double
R.argtypes=[I,P,P,D,I,D,D,D,P]
R.restype=None
def mass(folder,dx=.33):
 rows=[]
 out={}
 for k,name,c,g,vertices,faces in json.load(open(folder+'/model.json')):
  if 'REF' in name or 'pixels' in name: continue
  key=int(k[1:])
  if key in (777,):continue
  petg=key<300 or key in [624,709]
  v=np.array(vertices,dtype='float64')
  box=np.ascontiguousarray(np.r_[v.min(axis=0),v.max(axis=0)])
  t=np.ascontiguousarray(v[np.array(faces)])
  if key in [161,195,218,742,749,745,752,755,758,761]:ax=0
  elif key in [443,445,449,553,624,686,709,772,776]:ax=1
  else:ax=2
  buf=np.zeros(6)
  R(len(t),t.ctypes.data,box.ctypes.data,dx,ax,1.68 if petg else 1.26,1,.3 if petg else .1,buf.ctypes.data)
  core=buf[1]*dx**3/1000
  solid=buf[0]*dx**3/1000
  m=core*(1.27 if petg else 1.24)
  centroid=buf[2:5]/buf[1]
  vol=abs(np.sum(np.einsum('ij,ij->i',np.cross(t[:,0],t[:,1]),t[:,2])))/6000
  rows.append([k,name,'PETG' if petg else 'PLA','XYZ'[ax],*[round(a,2) for a in [vol,solid,core,m,*centroid]],int(buf[-1])])
  if g==2:out[name]=(m,*centroid)
  print(k,name,round(m,2),round(vol,2),round(solid,2),buf[-1],flush=True)
 with open(folder+'/vox'+str(dx)+'.csv','w') as f:
  w=csv.writer(f); w.writerow(['Key','Part','Material','Build axis proxy','Mesh cm3','Solid raster cm3','Planning plastic cm3','Planning mass g','Center X','Center Y','Center Z','Open ray count']);w.writerows(rows)
 mass=0;Y=0;Z=0
 for r in csv.DictReader(open('../../route/Head.csv')):
  n=r['Part']
  if n in out: m,x,y,z=out[n]
  else:m,x,y,z=[float(r[k]) for k in ['Estimated g','X mm','Y mm','Z mm']]
  mass+=m;Y+=m*(y+35);Z+=m*(z-185)
 print('mass',mass,'y',Y/mass,'z',Z/mass)
 for a in [-10,0,12]:
  d=math.radians(a);print(a,abs(Y*math.cos(d)-Z*math.sin(d))*.00980665)
mass(sys.argv[1],float(sys.argv[2]))
