import trimesh,zipfile
plate=trimesh.load('04-Drive.stl').apply_translation([0,-22,0])
assert plate.is_volume and plate.euler_number==-10 and list(plate.extents)==[42,74,5]
with zipfile.ZipFile('../first/Falcon-Gauge-P1S.3mf') as orig,zipfile.ZipFile('Falcon-Drive-P1S.3mf','w',8) as z:
 for name in ['[Content_Types].xml','3D/_rels/3dmodel.model.rels','Metadata/project_settings.config','3D/3dmodel.model','3D/Objects/object_1.model','Metadata/model_settings.config']:
  s=orig.read(name).decode()
  if name.endswith('object_1.model'):
   vs=''.join('<vertex x="%.6f" y="%.6f" z="%.6f"/>'%tuple(p) for p in plate.vertices+[0,0,-2.5])
   ts=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(p) for p in plate.faces)
   s=s.split('<mesh>')[0]+'<mesh><vertices>'+vs+'</vertices><triangles>'+ts+'</triangles></mesh>'+s.split('</mesh>')[1]
  if name.endswith('model_settings.config'):s='\n'.join(l for l in s.splitlines() if '.png' not in l).replace('2880',str(len(plate.faces))).replace('value="2.5"','value="2.5"')
  if name.endswith('3dmodel.model') or name.endswith('model_settings.config'):s=s.replace('128 128 2.5','128 128 2.5').replace('Falcon Bearing Gauge','Falcon Drive').replace('Falcon-Gauge','Falcon-Drive')
  z.writestr(name,s)
 z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
