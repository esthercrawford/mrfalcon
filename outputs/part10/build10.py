from pathlib import Path
exec(Path('../part11/build11.py').read_text().split('# Coordinates')[0])
# FalconDrive.fs v133-v150 in local coordinates, bed at assembly z=82.
def cross(d,l,x,y,z):
 return cyl(d/2,l,0,0,-l/2).rotate([0,90,0]).translate([x,y,z])
body=box(50,36,24)+rounded(38,22,8,3).translate([0,26,0])
body-=cyl(2.525,30,0,0,-3)+box(1.4,20,30,0,-10,-3)+rounded(25,7,12,2).translate([0,31,-2])
body-=cross(7,20,-18,-10,7)+cross(3.5,10,-4,-10,7)+cross(2.6,14,6,-10,7)
for s in (-1,1):
 for y in (-10,10):
  body-=cross(2.6,16,20*s,y,19)
  assert (body^cross(2.5,14,20*s,y,19)).is_empty()
for s,path in [(1,'../part11/11-Motor.stl'),(-1,'../../history/2026-12-12/outputs/Falcon-Prep/neck/12-Idler.stl')]:
 t=trimesh.load(path)
 cheek=M(m.Mesh(np.ascontiguousarray(t.vertices,dtype=np.float32),np.ascontiguousarray(t.faces,dtype=np.uint32)))
 for y in (-10,10):
  assert (cheek^cyl(1.5,8,s*(35+y),-84,-1)).is_empty()
  assert (cheek^cyl(2,8,s*(35+y),-84,-1)).volume()>1
for i in range(120):
 a=body.slice(.1+.2*i)
 if i:
  for r in a.decompose():assert (r^last).area()>0
 last=a
t=mesh(body)
print(t.extents,t.volume)
assert abs(t.volume-45510)<100
t.export('10-Yaw-Clamp.stl')
plate=t.copy().apply_translation(-t.bounds.mean(axis=0))
with zipfile.ZipFile('../part11/Falcon-Neck-11-PETG.3mf') as orig,zipfile.ZipFile('Falcon-10-PETG.3mf','w',8) as z:
 for name in orig.namelist():
  if name.endswith('.png'):continue
  s=orig.read(name).decode()
  if name.endswith('object_1.model'):
   vs=''.join('<vertex x="%.7f" y="%.7f" z="%.7f"/>'%tuple(q) for q in plate.vertices)
   ts=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(q) for q in plate.faces)
   s=s.split('<mesh>')[0]+'<mesh><vertices>'+vs+'</vertices><triangles>'+ts+'</triangles></mesh>'+s.split('</mesh>')[1]
  elif name=='_rels/.rels':s=s.split('<Relationship Target="/Metadata')[0]+'</Relationships>'
  elif name.endswith('model_settings.config'):
   s=s.replace('<metadata key="thumbnail_file" value="Metadata/plate_1.png"/>','').replace('7508',str(len(t.faces))).replace('4.5999999999999996','12')
  elif name.endswith('3dmodel.model'):s=s.replace('128 128 4.5999999','128 128 12')
  z.writestr(name,s.replace('Falcon 11 Motor + 14 Cap PETG','Falcon 10 Yaw Clamp PETG').replace('Falcon-11-14','Falcon-10-PETG'))
