import numpy as np, json, trimesh as t, csv,math
from pathlib import Path
path=Path("work/route")
out=Path("work/prep/dynamics")
M={};names={};group={}
for k,n,c,g,v,f in json.loads((path/'model.json').read_text()):
 M[k]=t.Trimesh(v,f);names[k]=n;group[k]=g
 if not M[k].is_volume:print('volume',k)
M['v780']=t.creation.icosphere(subdivisions=4).apply_scale([31,15,4]).apply_transform(t.transformations.rotation_matrix(np.deg2rad(-34),[1,0,0])).apply_translation([0,-87.05,126])
for sign in [-1,1]:
 k='bolt'+str(sign);M[k]=t.creation.cylinder(radius=2.8,height=3,sections=48).apply_translation([sign*9,-43,173.5]);group[k]=2
C=t.collision.CollisionManager
def mgr(keys):
 c=C()
 for k in keys:c.add_object(k,M[k])
 return c
def transform(c,keys,T):
 for k in keys:c.set_transform(k,T)
def r(p=0,y=0):
 return t.transformations.rotation_matrix(np.deg2rad(y),[0,0,1])@t.transformations.rotation_matrix(np.deg2rad(p),[1,0,0],[0,-35,185])
aP=math.degrees(math.asin(6.5/20))
aY=math.degrees(math.asin(11/32))
def steps(a,extra):return sorted(set(round(v,5) for v in [*(np.arange(-int(a),int(a)+1,1)),*extra,-a,a,-a-.1,a+.1]))
def sample(kind,rot,fixed,angles,axis='p'):
 c=mgr(rot);w=mgr(fixed)
 for a in angles:
  transform(c,rot,r(**{axis:a}))
  d,pair=c.min_distance_other(w,return_names=True)
  if d<0:d=0
  row=(kind,a if axis=='p' else 0,a if axis=='y' else 0,round(d,4),*pair)
  log.append(row)
  if d<.25 or abs(a) in [15,12,10,0]:print(row,flush=True)
def get(g,skip=[]):return [k for k in group if group[k]==g and k not in skip]
log=[]
sample('yaw pin',['v150'],['v151'],steps(aY,[20]),'y')
sample('pitch pin',['v218'],['v206'],steps(aP,[18.5,13.74,14.75,-13.74,-14.75]))
sample('pitch relative to yoke',get(2,['v199','v202','v205','v114']),get(1,['v206']),steps(aP,[18.5,13.74,14.75,-13.74,-14.75]))
sample('yaw relative to frame',get(1,['v126','v129','v132','v89']),get(0,['v151']),steps(aY,[20]),'y')
rot=get(2);c=mgr(rot);w=mgr(get(0))
for p in sorted(set([*range(-15,16,3),-13.74,13.74,-10])):
 for y in [-aY,-15,0,15,aY]:
  transform(c,rot,r(p,y));d,pair=c.min_distance_other(w,return_names=True)
  row=('head against fixed',round(p,5),round(y,5),round(max(d,0),4),*pair)
  log.append(row)
  if d<2:print(row,flush=True)
with open(out/'other.csv','w') as f:
 w=csv.writer(f);w.writerow(['Pair','Tilt_deg','Yaw_deg','Gap_mm','Moving','Other']);w.writerows(log)
