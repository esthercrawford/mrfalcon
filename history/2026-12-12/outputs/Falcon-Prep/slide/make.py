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
parts=[mesh(holder).apply_translation([-20,4.75,0]),mesh(cap).apply_translation([18,-1.8,0])]
for part,name in zip(parts,['Holder','Slide']):part.export(name+'.stl')
plate=trimesh.util.concatenate(parts)
assert plate.is_volume and plate.body_count==2
print(plate.extents,plate.volume,plate.bounds)
plate.export('Falcon-Slide.stl')
with zipfile.ZipFile('../first/Falcon-Gauge-P1S.3mf') as orig,zipfile.ZipFile('Falcon-Slide-P1S.3mf','w',8) as z:
 for name in ['[Content_Types].xml','3D/_rels/3dmodel.model.rels','Metadata/project_settings.config','3D/3dmodel.model','3D/Objects/object_1.model','Metadata/model_settings.config']:
  s=orig.read(name).decode()
  if name.endswith('object_1.model'):
   vs=''.join('<vertex x="%.6f" y="%.6f" z="%.6f"/>'%tuple(p) for p in plate.vertices+[0,0,-4.6])
   ts=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(p) for p in plate.faces)
   s=s.split('<mesh>')[0]+'<mesh><vertices>'+vs+'</vertices><triangles>'+ts+'</triangles></mesh>'+s.split('</mesh>')[1]
  if name.endswith('model_settings.config'):s='\n'.join(l for l in s.splitlines() if '.png' not in l).replace('2880',str(len(plate.faces))).replace('value="2.5"','value="4.6"')
  if name.endswith('3dmodel.model') or name.endswith('model_settings.config'):s=s.replace('128 128 2.5','128 128 4.6').replace('Falcon Bearing Gauge','Falcon Slide').replace('Falcon-Gauge','Falcon-Slide')
  z.writestr(name,s)
 z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
