from pathlib import Path
exec(Path('../part11/build11.py').read_text().split('# Coordinates')[0])
# FalconDrive v1-v27 and v801-v804. Bed at Z2.5 in assembly.
body=rounded(87,88,5,13).translate([0,12,0])
for x in (-32,32):
 for y in (-19,39):
  body+=cyl(4.5,36,x,y,3.5)
  body-=cyl(1.3,16,x,y,25.5)
for x in (-22,22):
 for y in (-22,47):
  body-=cyl(1.75,10,x,y,-2.5)+cyl(3.5,3,x,y,-2)
for x in (-38,-7,7,38):
 for y in (-10,9,28):
  body-=box(2.8,6,10,x,y,-2.5)
for i in range(198):
 a=body.slice(min(39.45,.1+.2*i))
 assert a.area()>0
 if i:
  for r in a.decompose(): assert (r^last).area()>0
 last=a
t=mesh(body)
print(t.extents,t.volume)
assert abs(t.volume-44700)<100
t.export('01-Tray.stl')
plate=t.copy().apply_translation(-t.bounds.mean(axis=0))
with zipfile.ZipFile('../part11/Falcon-Neck-11-PETG.3mf') as orig,zipfile.ZipFile('Falcon-01-Tray-PETG.3mf','w',8) as z:
 for name in orig.namelist():
  if name.endswith('.png'):continue
  s=orig.read(name).decode()
  if name.endswith('object_1.model'):
   vs=''.join('<vertex x="%.7f" y="%.7f" z="%.7f"/>'%tuple(q) for q in plate.vertices)
   ts=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(q) for q in plate.faces)
   s=s.split('<mesh>')[0]+'<mesh><vertices>'+vs+'</vertices><triangles>'+ts+'</triangles></mesh>'+s.split('</mesh>')[1]
  elif name=='_rels/.rels':s=s.split('<Relationship Target="/Metadata')[0]+'</Relationships>'
  elif name.endswith('model_settings.config'):
   s=s.replace('<metadata key="thumbnail_file" value="Metadata/plate_1.png"/>','').replace('7508',str(len(t.faces))).replace('4.5999999999999996','19.75')
  elif name.endswith('3dmodel.model'):s=s.replace('128 128 4.5999999','128 128 19.75')
  z.writestr(name,s.replace('Falcon 11 Motor + 14 Cap PETG','Falcon 01 Base Tray PETG').replace('Falcon-11-14','Falcon-01-Tray-PETG'))
