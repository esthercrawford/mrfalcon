import cadquery as cq, math,csv,os,sys,json,zipfile,trimesh
from pathlib import Path
p=Path.cwd()
a1=(p/'../pcb/A1').resolve()
def box(x,y,z,w,d,h):return cq.Solid.makeBox(w,d,h,(x,y,z))
def rounded(plane,x,y,z,w,d,h,r):
 return cq.Workplane(plane).box(w,d,h).edges('|'+('Z' if plane=='XY' else 'Y')).fillet(r).val().translate((x,y,z))
def hole(x,y,d):return cq.Solid.makeCylinder(d/2,10,(x,y,40))
def slot(x,y,d):return cq.Workplane('XY',origin=(x,y,40)).slot2D(2+d,d,90).extrude(10).val()
C=37.83678151
R=15.5/math.sqrt(2)
M=[(0,C-R),(0,C+R),(R,C),(-R,C)]
# FalconDrive v46-78 including the v833-836 tab
g=rounded('XY',0,13,44.5,80,88,5,10).cut(box(-14,C-15,44.4,28,30,6),hole(0,0,16.2),slot(0,C,14.4),*[slot(x,y,2.5) for x,y in M])
g=g.fuse(rounded('XZ',-12,-28.5,36.5,24,15,5,2)).cut(*[rounded('XZ',x,-28.5,35,2.6,4.8,10,1) for x in (-19.5,-4.5)],rounded('XY',-32,9,44,8,16,10,3),*[hole(x,y,d) for x in [-32,32] for y,d in [(-19,3.5),(39,3.5),(-8,2.6),(26,2.6)]]).clean()
deck=g.cut(box(37.3,-35,20,5,100,35)).clean()
assert deck.isValid() and len(deck.Solids())==1
print('original, revised mm3',g.Volume(),deck.Volume())
cq.exporters.export(deck,'03-FalconDrive-A1.step')
bed=deck.rotate((0,0,0),(1,0,0),180).translate((0,0,47))
cq.exporters.export(bed,'03-FalconDrive-A1.stl',tolerance=.003,angularTolerance=.06)
t=trimesh.load('03-FalconDrive-A1.stl')
print('extents, Euler, vol',t.extents,t.euler_number,t.volume)
assert t.is_volume and t.body_count==1 and abs(t.volume-deck.Volume())<3
os.chdir(a1);sys.path.insert(0,str(a1))
from pack import B
D={n:box(*v) for n,v in B.items()}
for n in ['Rail','Arch']:D[n]=cq.importers.importStep(n+'.step').val()
for b in ['control','power']:
 for r,i,x,y,*rest in list(csv.reader(open(b+'/Pins.csv')))[1:]:
  if r.startswith('H'):continue
  x,y=float(x),float(y)
  D[b+r+'.'+i]=cq.Solid.makeCylinder(.625,1.15,(38.45,y-4,x+9.75),(1,0,0)) if b=='control' else cq.Solid.makeCylinder(.625,1.15,(x-25,61.85,20+y),(0,1,0))
print('board overlap before',g.intersect(D['board']).Volume())
dist={n:deck.distance(v) for n,v in D.items()}
print('studied',len(dist),'minima',sorted(dist.items(),key=lambda x:x[1])[:9])
for n in ['Arch','Rail','board','power','M1 turn','M2 turn','feed turn','power exit']:print(n,dist[n])
assert min(dist.values())>=.999
for x,y in M:
 for delta in [-1,0,1]:
  h=cq.Solid.makeCylinder(1.85,1.8,(x,y+delta,44.4))
  assert deck.intersect(h).Volume()<.001
  assert deck.intersect(cq.Solid.makeCylinder(1,5,(x,y+delta,41))).Volume()<.001
  contact=deck.intersect(cq.Solid.makeCylinder(1.85,2.4,(x,y+delta,42))).Volume()/2.4
  print("M2 head seat area mm2",x,y+delta,contact)
  # Infinite slot is a conservative lower bound on overlap for a finite slot.
  assert contact>=2*(1.85**2*math.acos(1.25/1.85)-1.25*math.sqrt(1.85**2-1.25**2))-1e-6
for x in [-32,32]:
 for y,r in [(-19,4.5),(39,4.5),(-8,4.75),(26,4.75)]:
  ring=cq.Solid.makeCylinder(r,5,(x,y,42))
  assert abs(g.intersect(ring).Volume()-deck.intersect(ring).Volume())<.001
print('post lands retained; motor screw checks passed')
