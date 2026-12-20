from layout import *
from PIL import Image,ImageDraw
import ctypes as c,numpy as np,random,sys
S=16;W=width*S+1;H=height*S+1;N=W*H
solve=c.CDLL('../path.dylib').solve
out=np.zeros(2*N,np.int32)
def grid(a):return round(a[0]*S)+W*round(a[1]*S)
def p(i):return (int(i%W)/S,int((i%N)//W)/S,int(i//N))
jobs=[]
for n,L in nets.items():
 left=L[1:];group=L[:1]
 while left:
  l,a,b=min((dist(a,b),a,b) for a in group for b in left)
  group.append(b);left.remove(b)
  w=.85 if n in ('ARMED','VM','DUMP') else .5 if n=='V5' else .55 if name=='power' and n in ('VIN','GND') else .39 if n=="GND" else .45 if n in ('GND','VIN','VM','SYS5','AMP5','ESP5') else .32 if n in ('DISP3','VIO') or n[1:] in ['A1','B1','A2','B2'] else .21
  jobs.append([l,n,a,b,w])
def attempt():
 tracks=[];vias=[];bad=[]
 for l,n,a,b,w in jobs:
  ims=[Image.new('L',(W,H)) for _ in range(3)]
  ds=[ImageDraw.Draw(z) for z in ims]
  for i,d in enumerate(ds):
   d.rectangle([0,0,W-1,H-1],outline=1,width=int((.56+(w/2 if i<2 else .36))*S)+1)
  def block(i,x,y,r):
   k=int(r*S+.57);u,v=round(x*S),round(y*S)
   ds[i].ellipse([u-k,v-k,u+k,v+k],fill=1)
  for _,_,x,y,t,dr,d in pads:
   if n!=t:
    for i in [0,1]:block(i,x,y,d/2+w/2+(.23 if w<.32 else .207))
   block(2,x,y,d/2+.55)
  for t,x,y in vias:
   if t!=n:
    for i in [0,1]:block(i,x,y,.35+w/2+(.23 if w<.32 else .207))
   block(2,x,y,.9)
  for t,d,L in tracks:
   if t==n:continue
   for u,v in zip(L,L[1:]):
    if u[2]!=v[2]:continue
    for j,r in [(u[2],w/2),(2,.35)]:
     rad=d/2+r+.204
     ds[j].line([round(i*S) for i in u[:2]+v[:2]],fill=1,width=2*int(rad*S+1.1)+1)
     for x,y,_ in [u,v]:block(j,x,y,rad)
  ar=np.stack([np.asarray(z) for z in ims])
  m=solve(W,H,c.c_void_p(ar.ctypes.data),c.c_void_p(ar.ctypes.data+2*N),grid(a),grid(b),c.c_void_p(out.ctypes.data))
  if not m:bad.append((n,a,b));continue
  L=[];last=None
  for j in range(m):
   u=p(out[j])
   if j:
    delta=out[j]-out[j-1]
    if abs(delta)==N:vias.append((n,*u[:2]))
    if delta==last:L.pop()
    last=delta
   L.append(u)
  tracks.append((n,w,L))
 return tracks,vias,bad
jobs.sort(key=lambda j:j[0]/j[-1]*(.22 if j[1] in ['BCK','WS','MIC','SPK'] else 1))
best=999
for it in range(50):
 t,v,b=attempt()
 print(it,len(t),len(v),len(b),b[:2],flush=True)
 if len(b)<best:
  best=len(b);json.dump(([(n,.2 if w==.21 else w,L) for n,w,L in t],v,b),open('routed.json','w'))
 if not b:break
 for j in jobs:
  if tuple(j[1:4]) in b:j[0]*=.32
  j[0]*=random.uniform(.9,1.1)
 jobs.sort(key=lambda j:j[0]/j[-1]*(.22 if j[1] in ['BCK','WS','MIC','SPK'] else 1))
