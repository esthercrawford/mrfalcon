from layout import *
from shapely.geometry import Point,LineString
from shapely.ops import unary_union
import shapely as sh
tracks,vias,bad=json.load(open('routed.json'));assert not bad
objs=[];holes=[]
for r,i,x,y,n,dr,d in pads:
 for layer in [0,1]:objs.append((n if n!='-' else r+str(i)+'NC',layer,Point(x,y),d/2,r+'.'+str(i)))
 holes.append((x,y,dr))
for n,x,y in vias:
 for layer in [0,1]:objs.append((n,layer,Point(x,y),.35,'via'))
 holes.append((x,y,.3))
for n,w,L in tracks:
 for u,v in zip(L,L[1:]):
  if u[2]==v[2]:objs.append((n,u[2],LineString([u[:2],v[:2]]),w/2,'line'))
print(len(pads),'pads',len(vias),'vias',len(tracks),'routed pairs')
gaps=[]
for j,(n,layer,o,r,label) in enumerate(objs):
 for t,l,p,d,desc in objs[:j]:
  if n==t or layer!=l:continue
  gaps.append((o.distance(p)-r-d,n,t,label,desc))
print('copper min gap',sorted(gaps)[:3])
print('drill min gap',min(dist(a[:2],b[:2])-(a[2]+b[2])/2 for i,a in enumerate(holes) for b in holes[:i]))
for n,pins in nets.items():
 pads2=[(*z,l) for z in pins for l in (0,1)]+[(x,y,l) for t,x,y in vias if t==n for l in (0,1)]
 group=[unary_union([o.buffer(w) for t,j,o,w,_ in objs if j==l and t==n]) for l in [0,1]]
 sub=[(l,g) for l,u in enumerate(group) for g in sh.get_parts(u)]
 sets=[{(x,y) for x,y,k in pads2 if k==l and g.contains(Point(x,y))} for l,g in sub]
 a=sets.pop()
 while sets:
  for b in sets:
   if a&b:a|=b;sets.remove(b);break
  else:raise ValueError(n)
 assert set(pins)<=a
print('connected',len(nets),'nets')
