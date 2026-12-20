"""Black PLA, unloaded motor and belt fit check only. Run from drive."""
import manifold3d as m, trimesh, zipfile
from math import sqrt
C=m.CrossSection
p=15.5/sqrt(2)
travel=.30
web=p-8.2-1.3-2*travel
assert web>.85
def disc(d):return C.circle(d/2,128)
def slot(d):return disc(d).translate([0,travel])+disc(d).translate([0,-travel])+C.square([d,2*travel],True)
y=37.83678151-22
outline=C.square([34,66],True).offset(4,quality=96)
holes=disc(16.2).translate([0,-22])+slot(16.4).translate([0,y])
for i,j in [(0,p),(0,-p),(p,0),(-p,0)]:
 holes+=slot(2.6).translate([i,y+j])
plate3=(outline-holes).extrude(5)-C.square([28,30],True).extrude(3).translate([0,y,2.4])
mesh=plate3.to_mesh()
plate=trimesh.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts)
assert plate.is_volume and plate.euler_number==-10 and plate.body_count==1 and list(plate.extents)==[42,74,5]
for h,count in [(1,7),(3,3)]:
 assert plate3.slice(h).num_contour()==count
print(plate.bounds,web,plate.volume)
plate.export('Falcon-Drive-V2.stl')
with zipfile.ZipFile('../first/Falcon-Gauge-P1S.3mf') as orig,zipfile.ZipFile('Falcon-Drive-V2-P1S.3mf','w',8) as z:
 for name in ['[Content_Types].xml','3D/_rels/3dmodel.model.rels','Metadata/project_settings.config','3D/3dmodel.model','3D/Objects/object_1.model','Metadata/model_settings.config']:
  s=orig.read(name).decode()
  if name.endswith('object_1.model'):
   vs=''.join('<vertex x="%.6f" y="%.6f" z="%.6f"/>'%tuple(p) for p in plate.vertices+[0,0,-2.5])
   ts=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(p) for p in plate.faces)
   s=s.split('<mesh>')[0]+'<mesh><vertices>'+vs+'</vertices><triangles>'+ts+'</triangles></mesh>'+s.split('</mesh>')[1]
  if name.endswith('model_settings.config'):s='\n'.join(l for l in s.splitlines() if '.png' not in l).replace('2880',str(len(plate.faces))).replace('value="2.5"','value="2.5"')
  if name.endswith('3dmodel.model') or name.endswith('model_settings.config'):s=s.replace('128 128 2.5','128 128 2.5').replace('Falcon Bearing Gauge','Falcon Drive V2').replace('Falcon-Gauge','Falcon-Drive-V2')
  z.writestr(name,s)
 z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
