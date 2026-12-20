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
holder=rounded(36,33,5,4).translate([0,-1.5,0])+box(18,7,5,0,-21)
holder=(holder+cyl(10.5,1.8,0,0,4.6))-cyl(8.1,6.2,0,0,-1)-cyl(7.3,9,0,0,-1)
cap=rounded(33,21,2.4,4)-cyl(7.3,5,0,0,-1)
for x in (-12,12):
 holder-=cyl(1.3,8,x,0,-1)
 cap=cap-cyl(1.75,5,x,0,-1)-cyl(3.2,2,x,0,1.2)
mounted=cap.rotate([180,0,0])
for z in (0,.1,.2):
 bearing=cyl(8,5,0,0,z)-cyl(2.5,7,0,0,-1)
 assert abs(((holder+mounted)^bearing).volume())<1e-5
for z in (-4,5):
 assert abs(((holder+mounted)^cyl(5,4,0,0,z)).volume())<1e-5
for x in (-12,12):
 head=cyl(3,1.5,x,0,-2.7)
 assert abs((mounted^head).volume())<1e-5
assert 3.5-2.7>.79
parts=[mesh(holder).apply_translation([-19,4.75,0]),mesh(cap).apply_translation([20.5,0,0])]
plate=trimesh.util.concatenate(parts)
assert plate.is_volume and plate.body_count==2
print(plate.extents,plate.volume,plate.bounds)
plate.export('Falcon-Retainer.stl')
with zipfile.ZipFile('../first/Falcon-Gauge-P1S.3mf') as orig,zipfile.ZipFile('Falcon-Retainer-P1S.3mf','w',8) as z:
 for name in ['[Content_Types].xml','3D/_rels/3dmodel.model.rels','Metadata/project_settings.config','3D/3dmodel.model','3D/Objects/object_1.model','Metadata/model_settings.config']:
  s=orig.read(name).decode()
  if name.endswith('object_1.model'):
   vs=''.join('<vertex x="%.6f" y="%.6f" z="%.6f"/>'%tuple(p) for p in plate.vertices+[0,0,-3.2])
   ts=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(p) for p in plate.faces)
   s=s.split('<mesh>')[0]+'<mesh><vertices>'+vs+'</vertices><triangles>'+ts+'</triangles></mesh>'+s.split('</mesh>')[1]
  if name.endswith('model_settings.config'):s='\n'.join(l for l in s.splitlines() if '.png' not in l).replace('2880',str(len(plate.faces))).replace('value="2.5"','value="3.2"')
  if name.endswith('3dmodel.model') or name.endswith('model_settings.config'):s=s.replace('128 128 2.5','128 128 3.2').replace('Falcon Bearing Gauge','Falcon Retainer').replace('Falcon-Gauge','Falcon-Retainer')
  z.writestr(name,s)
 z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
