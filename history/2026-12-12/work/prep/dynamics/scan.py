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
sample('pitch pin',['v218'],['v206'],steps(aP,[18.5]))
sample('pitch relative to yoke',get(2,['v199','v202','v205']),get(1,['v206']),steps(aP,[18.5]))
sample('yaw relative to frame',get(1,['v126','v129','v132']),get(0,['v151']),steps(aY,[20]),'y')
rot=get(2);c=mgr(rot);w=mgr(get(0))
for p in sorted(set([*range(-18,19,3),-aP,aP,-10])):
 for y in [-aY,-15,0,15,aY]:
  transform(c,rot,r(p,y));d,pair=c.min_distance_other(w,return_names=True)
  row=('head against fixed',round(p,5),round(y,5),round(max(d,0),4),*pair)
  log.append(row)
  if d<2:print(row,flush=True)
for a in ['pitch','yaw']:
 print('Drive',a)
 if a=='yaw':screws,motor,pulley=['v286','v294','v302','v310'],'v81','v94'
 else:screws,motor,pulley=['v290','v298','v306','v314'],'v100','v122'
 for y in [-1,0,1]:
  seq=[*screws,motor,pulley]
  m=mgr(seq);transform(m,seq,t.transformations.translation_matrix([0,y,0]))
  w=mgr(get(0 if a=='yaw' else 1,seq+['v78','v195','v224','v239','v233','v248']))
  print(y,m.min_distance_other(w,return_names=True))
 print('M2 vs pulley',mgr(screws).min_distance_other(mgr([pulley]),return_names=True))
for s in [-1,1]:
 k="tool"+str(s);M[k]=t.creation.cylinder(radius=2.5,height=100,sections=48).apply_translation([s*9,-43,122])
 for f in [get(0),get(1),get(2,['v218','bolt1','bolt-1'])]:
  print('tool',s,mgr([k]).min_distance_other(mgr(f),return_names=True),mgr([k]).in_collision_other(mgr(f),return_names=True))
with open(out/'raw.csv','w') as f:
 w=csv.writer(f);w.writerow(['Pair','Tilt_deg','Yaw_deg','Gap_mm','Moving','Other']);w.writerows(log)
