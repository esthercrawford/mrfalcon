import numpy as np,trimesh as t
from PIL import Image,ImageDraw,ImageFont
p='./history/2026-12-12/outputs/Falcon-Prep/'
parts=[]
def add(m,c):parts.append((m.triangles.copy(),np.array(c)))
nav=(58,73,94); steel=(192,206,220);black=(38,44,55);teal=(12,180,167);gold=(247,167,38)
for file,cap in [('12-Idler',False),('13-Cap',True)]:
 m=t.load(p+'neck/'+file+'.stl');x,y,z=m.vertices.T.copy()
 m.vertices=np.c_[-36-z-6.4*cap,-x,y+52*cap];add(m,teal if cap else nav)
m=t.load(p+'drive/Falcon-Drive-V2.stl');x,y,z=m.vertices.T.copy();m.vertices=np.c_[36+z,-x,-y-22];add(m,nav)
def cyl(a,b,r,c,h=0,z=0):
 m=t.creation.annulus(r_min=h,r_max=r,height=b-a,sections=72) if h else t.creation.cylinder(radius=r,height=b-a,sections=72)
 m.apply_transform(t.transformations.rotation_matrix(np.pi/2,[0,1,0]));m.apply_translation([(a+b)/2,0,z]);add(m,c)
def box(size,loc,c):add(t.creation.box(size).apply_translation(loc),c)
for a in [-42.3,36]:
 for ri,ro,col in [(2.5,4,steel),(4,4.4,black),(4.4,6.5,(149,165,185)),(6.5,8,steel)]:cyl(a,a+5,ro,col,ri)
cyl(-42.5,57.5,2.5,steel)
for a,b,col in [(7,10,nav),(10,32,black),(32,36,nav)]:box([b-a,20,20],[(a+b)/2,0,-37.84],col)
cyl(36,52,2,steel,z=-37.84)
for z,r in [(0,19.1),(-37.84,6.37)]:
 for a,b,R,c in [(44,45,r+1.3,steel),(45,51,r+1,black),(51,52,r+1.3,steel),(52 if not z else 41,55 if not z else 44,r*.47,(136,157,179))]:cyl(a,b,R,c,2.5 if not z else 2,z)
for j in [1,-1]:
 m=t.creation.box([6,1.3,36]);m.apply_transform(t.transformations.rotation_matrix(-j*.343,[1,0,0]));m.apply_translation([48,j*12.6,-14.5]);add(m,black)
I=Image.new('RGB',(1800,1120),'#eef3f7');d=ImageDraw.Draw(I)
def txt(x,y,s,n,c='#16334b'):
 d.text((x,y),s,font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',n),anchor='mm',fill=c)
txt(900,57,'Mr Falcon   /   Two views of the same hand-fit test',44)
for i,sign in enumerate([-1,1]):
 X=20+890*i;d.rounded_rectangle((X,118,X+870,941),24,'white')
 txt(X+435,170,['1    From the cap side','2    From the belt side'][i],37)
 txt(X+435,220,['Teal cap outside  •  Long leg down','Belt outside  •  Motor between plates'][i],26,'#007469')
 v=np.array([sign*.74,-.82,.37]);v/=np.linalg.norm(v);u=np.cross([0,0,1],v);u/=np.linalg.norm(u);R=np.array([u,np.cross(u,v),v]).T
 N=2;H=680*N;W=858*N;Z=np.full((H,W),-1e8);im=np.full((H,W,3),255,dtype=np.uint8)
 pp=np.concatenate([a for a,c in parts])@R;lo=pp.min((0,1));hi=pp.max((0,1));s=min((W-55)/(hi[0]-lo[0]),(H-65)/(hi[1]-lo[1]))
 for a,c in parts:
  A=(a@R-(hi+lo)/2)*s+[W/2,H/2,0]
  normal=np.cross(A[:,1]-A[:,0],A[:,2]-A[:,0]);normal/=np.maximum(np.linalg.norm(normal,axis=1)[:,None],1e-10)
  cols=np.clip((.68+.52*np.maximum(0,normal@[-.38,.62,-.68]))[:,None]*c,0,255).astype('uint8')
  for tri,col in zip(A,cols):
   x0,y0=np.floor(tri.min(0)[:2]).astype(int);x1,y1=np.ceil(tri.max(0)[:2]).astype(int)
   a,b,e=tri;b=b-a;e=e-a;det=b[0]*e[1]-b[1]*e[0]
   if det>=-1e-8:continue
   Y,x=np.ogrid[y0:y1,x0:x1];x=x-a[0];Y=Y-a[1]
   f=(x*e[1]-Y*e[0])/det;g=(Y*b[0]-x*b[1])/det;z=a[2]+f*b[2]+g*e[2]
   z0=Z[y0:y1,x0:x1];mask=(f>=0)&(g>=0)&(f+g<=1)&(z>z0);z0[mask]=z[mask];im[y0:y1,x0:x1][mask]=col
 I.paste(Image.fromarray(im).resize((858,680),Image.Resampling.LANCZOS),(X+6,245))
txt(900,990,'Use an intact cap. Seat the bearing and latch the cap before inserting the rod.',32)
txt(900,1051,'Motor disconnected   •   Hand pressure only   •   Plate spacing and shaft overhang are illustrative',26,'#546675')
I.save('outputs/Falcon-two-views.png');I.resize((810,504)).save('work/look.png')
