from pathlib import Path
exec(Path('../part11/build11.py').read_text().split('# Coordinates')[0])
# FalconDrive.fs v207..218 and v249..252. origin on pitch shaft
clamp=box(34,28,47.6,0,0,-10)
clamp-=cyl(2.525,40,0,0,-20).rotate([0,90,0])
clamp-=box(40,16,1.4,0,-8,-.7)
clamp-=rounded(7,12.5,12,2).rotate([0,90,0]).translate([-20,0,20])
clamp-=rounded(16,11,18,3).rotate([-90,0,0]).translate([3,-17,20.5])
for x in [-9,9]:
 clamp-=cyl(1.75,12,x,-8,-11)+cyl(1.30,13,x,-8,-.5)
bridge=rounded(39,19,5,4).translate([0,6,37.6])
for x in [-10,10]:
 clamp-=cyl(1.30,14,x,6,26)
 bridge-=cyl(1.8,11,x,6,34.5)
 assert ((clamp+bridge)^cyl(1.25,16,x,6,31)).is_empty()
assert (clamp^bridge).volume()<1e-5
assert (clamp^cyl(2.49,100,0,0,-50).rotate([0,90,0])).is_empty()
for deg in np.arange(-10,12.1,.5):
 c=(clamp+bridge).rotate([deg,0,0])
 assert (c^box(50,100,100,50,0,-25)).is_empty()
 assert (c^box(50,100,100,-50,0,-25)).is_empty()
 assert (c^cyl(5,6,0,0,19).rotate([0,90,0])).is_empty()
 assert (c^cyl(1.5,11,0,0,-24.5).rotate([0,90,0]).translate([0,0,20])).is_empty()
A=clamp.rotate([0,90,0]).translate([-13.8,0,17])
B=bridge.translate([0,26,-37.6])
for i in range(170):
 sl=(A+B).slice(i*.2+.1)
 if i:
  for region in sl.decompose():assert (region^last).area()>0
 last=sl
parts=[mesh(A),mesh(B)]
for t,name in zip(parts,['20-Pitch-Clamp','21-Head-Bridge']):
 print(name,t.extents,t.volume)
 t.copy().apply_translation(-t.bounds.mean(axis=0)+[0,0,t.extents[2]/2]).export(name+'.stl')
assert abs(parts[0].volume-40380)<100 and abs(parts[1].volume-3530)<30
t=trimesh.util.concatenate(parts)
assert t.body_count==2 and t.is_volume
plate=t.copy().apply_translation(-t.bounds.mean(axis=0))
with zipfile.ZipFile('../part11/Falcon-Neck-11-PETG.3mf') as orig,zipfile.ZipFile('Falcon-20-21-PETG.3mf','w',8) as z:
 for name in orig.namelist():
  if name.endswith('.png'):continue
  s=orig.read(name).decode()
  if name.endswith('object_1.model'):
   vs=''.join('<vertex x="%.7f" y="%.7f" z="%.7f"/>'%tuple(q) for q in plate.vertices)
   ts=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(q) for q in plate.faces)
   s=s.split('<mesh>')[0]+'<mesh><vertices>'+vs+'</vertices><triangles>'+ts+'</triangles></mesh>'+s.split('</mesh>')[1]
  elif name=='_rels/.rels':s=s.split('<Relationship Target="/Metadata')[0]+'</Relationships>'
  elif name.endswith('model_settings.config'):
   s=s.replace('<metadata key="thumbnail_file" value="Metadata/plate_1.png"/>','').replace('7508',str(len(t.faces))).replace('4.5999999999999996','17')
  elif name.endswith('3dmodel.model'):s=s.replace('128 128 4.5999999','128 128 17')
  z.writestr(name,s.replace('Falcon 11 Motor + 14 Cap PETG','Falcon 20 Pitch Clamp + 21 Head Bridge PETG').replace('Falcon-11-14','Falcon-20-21-PETG'))
