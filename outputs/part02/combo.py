import trimesh,zipfile
t=trimesh.load('02-Upper-Bearing.stl')
strap=trimesh.load('../face/Falcon-Strap-L-PETG.stl')
strap.apply_translation([0,-55,0])
assert t.bounds[0,1]-strap.bounds[1,1]>10
t=trimesh.util.concatenate([t,strap])
assert t.is_volume and t.body_count==2
plate=t.copy().apply_translation(-t.bounds.mean(axis=0))
with zipfile.ZipFile('../part11/Falcon-Neck-11-PETG.3mf') as orig,zipfile.ZipFile('Falcon-02-Plus-One-Strap-PETG.3mf','w',8) as z:
 for name in orig.namelist():
  if name.endswith('.png'):continue
  s=orig.read(name).decode()
  if name.endswith('object_1.model'):
   vs=''.join('<vertex x="%.7f" y="%.7f" z="%.7f"/>'%tuple(q) for q in plate.vertices)
   ts=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(q) for q in plate.faces)
   s=s.split('<mesh>')[0]+'<mesh><vertices>'+vs+'</vertices><triangles>'+ts+'</triangles></mesh>'+s.split('</mesh>')[1]
  elif name=='_rels/.rels':s=s.split('<Relationship Target="/Metadata')[0]+'</Relationships>'
  elif name.endswith('model_settings.config'):
   s=s.replace('<metadata key="thumbnail_file" value="Metadata/plate_1.png"/>','').replace('7508',str(len(t.faces))).replace('4.5999999999999996','13.5')
  elif name.endswith('3dmodel.model'):s=s.replace('128 128 4.5999999','128 128 13.5')
  z.writestr(name,s.replace('Falcon 11 Motor + 14 Cap PETG','Falcon 02 Upper Bearing + 1 LCD Strap PETG').replace('Falcon-11-14','Falcon-02-Plus-One-Strap-PETG'))
