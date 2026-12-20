import json,zipfile,trimesh
t=trimesh.load('03-FalconDrive-A1.stl')
plate=t.copy().apply_translation(-t.bounds.mean(axis=0))
with zipfile.ZipFile('../part11/Falcon-Neck-11-PETG.3mf') as orig,zipfile.ZipFile('Falcon-03-Yaw-A1-PETG.3mf','w',8) as z:
 for name in orig.namelist():
  if name.endswith('.png'):continue
  s=orig.read(name).decode()
  if name.endswith('object_1.model'):
   vs=''.join('<vertex x="%.7f" y="%.7f" z="%.7f"/>'%tuple(q) for q in plate.vertices)
   ts=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(q) for q in plate.faces)
   s=s.split('<mesh>')[0]+'<mesh><vertices>'+vs+'</vertices><triangles>'+ts+'</triangles></mesh>'+s.split('</mesh>')[1]
  elif name=='_rels/.rels':s=s.split('<Relationship Target="/Metadata')[0]+'</Relationships>'
  elif name.endswith('model_settings.config'):
   s=s.replace('<metadata key="thumbnail_file" value="Metadata/plate_1.png"/>','').replace('7508',str(len(t.faces))).replace('4.5999999999999996','9.0')
  elif name.endswith('3dmodel.model'):s=s.replace('128 128 4.5999999','128 128 9.0')
  elif name.endswith('project_settings.config'):
   d=json.loads(s)
   opts=dict(enable_support='1',support_type='normal(auto)',support_style='snug',support_on_build_plate_only='1',support_top_z_distance='0.24',support_interface_top_layers='3',support_object_xy_distance='0.4')
   d.update(opts)
   d['different_settings_to_system'][0]+=';'+';'.join(opts)
   s=json.dumps(d)
  z.writestr(name,s.replace('Falcon 11 Motor + 14 Cap PETG','Falcon 03 Yaw A1 PETG').replace('Falcon-11-14','Falcon-03-Yaw-A1-PETG'))
