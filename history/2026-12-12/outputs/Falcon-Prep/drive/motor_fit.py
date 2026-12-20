"""Unpowered gauge for 20HB105Y-10B7. Run in drive with work/hinge-env/bin/python."""
import manifold3d as m, numpy as np, trimesh, zipfile
from math import sqrt
def disc(x,y,d):
 return m.CrossSection.circle(d/2,128).translate([x,y])
p=15.5/sqrt(2)
holes=[(p,0),(-p,0),(0,p),(0,-p)]
shape=m.CrossSection.square([26,26],True).offset(2, quality=64)-disc(0,0,16.4)
for x,y in holes: shape=shape-disc(x,y,2.6)
assert p-8.2-1.3>1.4
for pitch in [15.4,15.5]:
 assert abs(pitch/sqrt(2)-p)+1 < 1.3
solid=shape.extrude(2.4).to_mesh()
plate=trimesh.Trimesh(solid.vert_properties[:,:3],solid.tri_verts)
assert plate.is_volume and plate.euler_number==-8 and plate.body_count==1
print(plate.bounds,plate.volume,plate.extents)
plate.export('Falcon-Motor-Fit.stl')
with zipfile.ZipFile('../first/Falcon-Gauge-P1S.3mf') as orig,zipfile.ZipFile('Falcon-Motor-Fit-P1S.3mf','w',8) as z:
 for name in ['[Content_Types].xml','3D/_rels/3dmodel.model.rels','Metadata/project_settings.config','3D/3dmodel.model','3D/Objects/object_1.model','Metadata/model_settings.config']:
  s=orig.read(name).decode()
  if name.endswith('object_1.model'):
   vs=''.join('<vertex x="%.6f" y="%.6f" z="%.6f"/>'%tuple(p) for p in plate.vertices+[0,0,-1.2])
   ts=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(p) for p in plate.faces)
   s=s.split('<mesh>')[0]+'<mesh><vertices>'+vs+'</vertices><triangles>'+ts+'</triangles></mesh>'+s.split('</mesh>')[1]
  if name.endswith('model_settings.config'):s='\n'.join(l for l in s.splitlines() if '.png' not in l).replace('2880',str(len(plate.faces))).replace('value="2.5"','value="1.2"')
  if name.endswith('3dmodel.model') or name.endswith('model_settings.config'):s=s.replace('128 128 2.5','128 128 1.2').replace('Falcon Bearing Gauge','Falcon Motor Fit').replace('Falcon-Gauge','Falcon-Motor-Fit')
  z.writestr(name,s)
 z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
