import trimesh,numpy as np,zipfile,json
pieces=[]
for side,y in [('L',-9),('R',9)]:
 a=trimesh.load('Falcon-Strap-'+side+'-PETG.stl')
 assert a.is_volume and a.body_count==1 and np.allclose(a.extents,[52,7,3],atol=.002)
 a.apply_translation([0,y,0])
 pieces.append(a)
t=trimesh.util.concatenate(pieces)
assert t.body_count==2 and t.is_volume
plate=t.copy().apply_translation(-t.bounds.mean(axis=0))
with zipfile.ZipFile('../part11/Falcon-Neck-11-PETG.3mf') as orig,zipfile.ZipFile('Falcon-LCD-Straps-PETG.3mf','w',8) as z:
 for name in orig.namelist():
  if name.endswith('.png'):continue
  s=orig.read(name).decode()
  if name.endswith('object_1.model'):
   vs=''.join('<vertex x="%.7f" y="%.7f" z="%.7f"/>'%tuple(q) for q in plate.vertices)
   ts=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(q) for q in plate.faces)
   s=s.split('<mesh>')[0]+'<mesh><vertices>'+vs+'</vertices><triangles>'+ts+'</triangles></mesh>'+s.split('</mesh>')[1]
  elif name=='_rels/.rels':s=s.split('<Relationship Target="/Metadata')[0]+'</Relationships>'
  elif name.endswith('model_settings.config'):
   s=s.replace('<metadata key="thumbnail_file" value="Metadata/plate_1.png"/>','').replace('7508',str(len(t.faces))).replace('4.5999999999999996','1.500566')
  elif name.endswith('3dmodel.model'):s=s.replace('128 128 4.5999999','128 128 1.500566')
  z.writestr(name,s.replace('Falcon 11 Motor + 14 Cap PETG','Falcon LCD straps L and R PETG').replace('Falcon-11-14','Falcon-LCD-Straps-PETG'))
