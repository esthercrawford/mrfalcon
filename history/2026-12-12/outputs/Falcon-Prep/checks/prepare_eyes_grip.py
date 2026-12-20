"""Run in checks with ../../../work/hinge-env/bin/python."""
import trimesh,zipfile,json
parts=[]
for n,y in [('Eye-strap',-47.75),('Eye-seat',-8.25),('09_grip',40.5)]:
 a=trimesh.load(n+'.stl')
 assert a.is_volume and a.body_count==1 and a.bounds[0,2]==0
 a.apply_translation([0,y-a.bounds[:,1].mean(),0])
 if parts:assert a.bounds[0,1]-parts[-1].bounds[1,1]>=9
 print(n,a.bounds)
 parts.append(a)
plate=trimesh.util.concatenate(parts)
assert plate.body_count==3 and plate.is_volume and plate.extents[2]==12
with zipfile.ZipFile('../first/Falcon-Gauge-P1S.3mf') as orig,zipfile.ZipFile('Falcon-Eyes-Grip-P1S.3mf','w',8) as z:
 for name in ['[Content_Types].xml','3D/_rels/3dmodel.model.rels','Metadata/project_settings.config','3D/3dmodel.model','3D/Objects/object_1.model','Metadata/model_settings.config']:
  s=orig.read(name).decode()
  if name.endswith('object_1.model'):
   vs=''.join('<vertex x="%.6f" y="%.6f" z="%.6f"/>'%tuple(p) for p in plate.vertices+[0,0,-6.0])
   ts=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(p) for p in plate.faces)
   s=s.split('<mesh>')[0]+'<mesh><vertices>'+vs+'</vertices><triangles>'+ts+'</triangles></mesh>'+s.split('</mesh>')[1]
  if name.endswith('model_settings.config'):s='\n'.join(l for l in s.splitlines() if '.png' not in l).replace('2880',str(len(plate.faces))).replace('value="2.5"','value="6.0"')
  if name.endswith('3dmodel.model') or name.endswith('model_settings.config'):s=s.replace('128 128 2.5','128 128 6.0').replace('Falcon Bearing Gauge','Falcon Eyes Grip').replace('Falcon-Gauge','Falcon-Eyes-Grip')
  z.writestr(name,s)
 z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
