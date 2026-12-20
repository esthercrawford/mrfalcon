from pathlib import Path
exec(Path('../part11/build11.py').read_text().split('# Coordinates')[0])
# FalconDrive.fs v28–45. Rotate 180 degrees about X for flat top on bed (Zprint=74-Z).
a=rounded(78,70,5,9).translate([0,-4,0])
for x in (-32,32):
 for y in (8,-26):
  a+=cyl(4.75,24,x,y,3)
  a-=cyl(1.75,31,x,y,-1.5)
  a-=cyl(3.5,23,x,y,-3)
a-=cyl(8.1,12,0,0,-3)
a-=cyl(1.3,10,0,-32,-2)
a-=rounded(8,16,12,3).translate([-32,-9,-3])
t=mesh(a)
print(t.extents,t.volume)
assert abs(t.volume-28180)<70 and np.allclose(t.extents,[78,70,27])
for i in range(135):
 s=a.slice(.1+.2*i)
 assert len(s.decompose())==(1 if i<25 else 4)
 if i:
  for r in s.decompose():assert (r^prev).area()>0
 prev=s
t.export('02-Upper-Bearing.stl')
plate=t.copy().apply_translation(-t.bounds.mean(axis=0))
with zipfile.ZipFile('../part11/Falcon-Neck-11-PETG.3mf') as orig,zipfile.ZipFile('Falcon-02-Upper-Bearing-PETG.3mf','w',8) as z:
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
  z.writestr(name,s.replace('Falcon 11 Motor + 14 Cap PETG','Falcon 02 Upper Bearing PETG').replace('Falcon-11-14','Falcon-02-Upper-Bearing-PETG'))
