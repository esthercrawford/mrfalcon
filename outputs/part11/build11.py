import manifold3d as m, numpy as np,trimesh,zipfile,json
from pathlib import Path
M=m.Manifold
def box(x,y,z,a=0,b=0,h=0):return M.cube([x,y,z],True).translate([a,b,h+z/2])
def cyl(r,h,x,y,z=0):return M.cylinder(h,r,r,160).translate([x,y,z])
def rounded(x,y,h,r):return M.hull_points(np.array([[i*(x/2-r)+r*np.cos(t),j*(y/2-r)+r*np.sin(t),z] for i in (-1,1) for j in (-1,1) for z in (0,h) for t in np.arange(32)*np.pi/16]))
def mesh(a):
 assert a.status()==m.Error.NoError
 q=a.to_mesh();t=trimesh.Trimesh(q.vert_properties[:,:3],q.tri_verts)
 assert t.is_volume and t.body_count==1
 return t
# Coordinates in mm. Back of fixture at z=0. Cap slides down in -Y.
def section(xz,y0,y1):
 return M.hull_points(np.array([(x,y,z) for x,z in xz for y in (y0,y1)],float))
holder=rounded(36,33,6.4,3).translate([0,-1.5,0])+box(18,7,5,0,-21)
holder=holder-cyl(7.3,9,0,0,-1)-cyl(8.1,7,0,0,1.2)
# Rails with 45 degree overhangs. Hook opening on the right.
rail=section([(13.4,6.2),(15.5,6.2),(15.5,9.2),(10.4,9.2),(12.6,7)],-11.6,11.5)
holder+=rail.mirror([1,0,0])+(rail-box(10,4.8,5,15,-5,6.4))
holder+=box(24,2,2.2,0,-12.4,6.4)
slider=section([(-12.25,0),(12.25,0),(12.25,.6),(10.45,2.4),(-10.45,2.4),(-12.25,.6)],-11.4,12.6)
slider+=box(26,3,2.4,4.6,13.5)
slider-=cyl(7.3,5,0,0,-1)
# Cantilever with ramp on entry, square return face and outward release pad.
beam=box(1.6,21.8,2.4,16.8,3.6)
hook=m.CrossSection([[(16.3,-7),(16.3,-3),(14.75,-3),(14.75,-4.1)]]).extrude(2.4)
pad=rounded(3,5,2.4,1).translate([17.8,-5,0])
cap=slider+beam+hook+pad
assert hook.volume()>2
# Clearance through installation with arm deliberately pulled out by 1.1 mm at hook.
def clear(a,b): assert abs((a^b).volume())<1e-5
mounted=cap.translate([0,0,6.4])
clear(holder,mounted)
assert (holder^mounted.translate([0,1,0])).volume()>.1
assert (holder^mounted.translate([0,-.5,0])).volume()>.1
assert (holder^mounted.translate([0,0,.6])).volume()>.1
released=slider+beam+(hook+pad).translate([1.1,0,0])
for y in np.arange(0,30,.25):
 clear(holder,released.translate([0,y,6.4]))
for z in (1.2,1.3,1.4):
 bearing=cyl(8,5,0,0,z)-cyl(2.5,7,0,0,-1)
 clear(holder+mounted,bearing)
clear(holder+mounted,cyl(5,15,0,0,-2))
assert 3.5-2.8>.69
# Falcon right cheek. Local X is assembly +Y, local Y is up, Z is out.
# Origin in assembly [25,-35,185]. Base and mounting holes mirror part 12.
from math import sqrt
from xml.etree import ElementTree as ET
import sys
base=rounded(36,80,5,5).translate([35,-50,0])+rounded(74,54,5,5).translate([18,0,0])
for x in (25,45):base-=cyl(1.75,8,x,-84,-1)
base-=cyl(7.3,9,0,0,-1)+cyl(8.1,7,0,0,1.2)
padTop=rounded(33,29,1.6,2).translate([0,0,4.8])-cyl(8.1,8,0,0,0)
body=base+padTop+(holder^box(36,33,4,0,0,6.1))
D=37.83678151
p=15.5/sqrt(2)
def slot(r,x,y):
 return cyl(r,8,x-.3,y,-1)+cyl(r,8,x+.3,y,-1)+box(.6,2*r,8,x,y,-1)
body-=slot(8.2,D,0)+box(30,28,4,D,0,2.4)
holes=[(D-p,0),(D+p,0),(D,p),(D,-p)]
for x,y in holes:body-=slot(1.3,x,y)
clear(body,mounted)
for dy in np.arange(0,31,.25):clear(body,released.translate([0,dy,6.4]))
for dz in (1.2,1.3,1.4):clear(body+mounted,cyl(8,5,0,0,dz))
for vec in ([0,1,0],[0,-.5,0],[0,0,.6]):assert (body^mounted.translate(vec)).volume()>.1
clear(body+mounted,cyl(5,20,0,0,-4))
for x in (25,45):clear(body,cyl(1.5,8,x,-84,-1))
# Axial origin at motor face. CAD pulley pair shifted together by 1.50 mm.
outer=body+mounted
large=cyl(21,9,0,0,10)+cyl(10,6,0,0,19)
clear(outer,large)
for dx in (-.30,0,.30):
 x=D+dx
 clear(outer,cyl(15.98/2,4,x,0,0))
 small=cyl(8,9,x,0,10)+cyl(6,5.5,x,0,4.5)
 clear(outer+large,small)
 for a,b in holes:
  clear(outer,cyl(1,6,a+dx,b,-3)+cyl(1.85,1.8,a+dx,b,2.4))
  clear(outer+small+large,cyl(1.5,100,a+dx,b,4.2))
assert p-8.2-1.3-.6>.85
parts=[mesh(body),mesh(cap).apply_translation([-10,-52,0])]
for part,name in zip(parts,['11-Motor','14-Cap']):
 part.export(name+'.stl')
 print(name,part.extents,part.volume)
 assert trimesh.load(name+'.stl').is_volume
plate=trimesh.util.concatenate(parts)
assert plate.is_volume and plate.body_count==2
plate.apply_translation(-plate.bounds.mean(axis=0))
plate.copy().apply_translation([0,0,4.6]).export("Falcon-11-14.stl")
template=Path(sys.argv[1]) if len(sys.argv)>1 else Path('./history/2026-12-12/outputs/Falcon-Prep/neck/Falcon-Neck-12-PETG.3mf')
with zipfile.ZipFile(template) as orig,zipfile.ZipFile('input.3mf','w',8) as z:
 for name in ['[Content_Types].xml','3D/_rels/3dmodel.model.rels','Metadata/project_settings.config','3D/3dmodel.model','3D/Objects/object_1.model','Metadata/model_settings.config']:
  s=orig.read(name).decode()
  if name.endswith('object_1.model'):
   vs=''.join('<vertex x="%.7f" y="%.7f" z="%.7f"/>'%tuple(q) for q in plate.vertices)
   ts=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(q) for q in plate.faces)
   s=s.split('<mesh>')[0]+'<mesh><vertices>'+vs+'</vertices><triangles>'+ts+'</triangles></mesh>'+s.split('</mesh>')[1]
  if name.endswith('model_settings.config'):s='\n'.join(l for l in s.splitlines() if '.png' not in l).replace('5332',str(len(plate.faces)))
  if name.endswith('3dmodel.model') or name.endswith('model_settings.config'):s=s.replace('Falcon Idler PETG','Falcon 11 Motor + 14 Cap PETG').replace('Falcon-Idler-PETG-P1S','Falcon-11-14')
  if name.endswith('project_settings.config'):
   d=json.loads(s)
   s=json.dumps(d)
  z.writestr(name,s)
 z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
assert parts[0].is_watertight and parts[1].is_watertight
# Verify spacing and continuity of each 0.2 mm layer and cap separation.
loose=cap.translate([-10,-52,0])
assert (body^loose).is_empty()
for i in range(46):
 a=body.slice(.1+i*.2)
 b=loose.slice(.1+i*.2)
 assert a.area()>0 and (b.area()>0)==(i<12)
 assert (a.offset(5)^b).area()==0
 if i:
  for region in (a+b).decompose():
   assert (region^last).area()>0
 last=a+b
print('46 layers, no disconnected starts or gaps under islands')
target='Falcon-Neck-11-PETG.3mf'
with zipfile.ZipFile('input.3mf') as src,zipfile.ZipFile(target,'w',8) as dst:
 for name in src.namelist():
  data=src.read(name)
  if name=='_rels/.rels':
   data=data.replace(b'</Relationships>',b'<Relationship Target="/Metadata/plate_1.png" Id="rel1" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/thumbnail"/></Relationships>')
  if name=='Metadata/model_settings.config':
   data=data.replace(b'</plate>',b'<metadata key="thumbnail_file" value="Metadata/plate_1.png"/></plate>')
  dst.writestr(name,data)
 dst.write('../../work/part11/plate.png','Metadata/plate_1.png')
with zipfile.ZipFile(target) as z:
 assert z.testzip() is None
 r=ET.fromstring(z.read('3D/Objects/object_1.model'))
 v=[[float(q.get(i)) for i in 'xyz'] for q in r.findall('.//{*}vertex')]
 f=[[int(q.get(i)) for i in ('v1','v2','v3')] for q in r.findall('.//{*}triangle')]
 t=trimesh.Trimesh(v,f)
 assert t.is_volume and t.body_count==2 and abs(t.volume-plate.volume)<.01
 print('3MF validated',t.bounds,t.volume)
