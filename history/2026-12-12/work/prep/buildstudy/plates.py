from pathlib import Path
from trimesh import load,util
d=Path('../../../outputs/Falcon-Prep')
base=d/'build'
for label,items in [('01-PETG',['00-bearing-gauge','09_grip','Eye-seat','Eye-strap']),('02-PLA',['Eye-seat','07-finish-sample'])]:
 meshes=[]
 for name in items:
  s=load(d/'checks'/(name+'.stl'))
  print(name,s.is_volume,s.bounds,s.extents)
  assert s.is_volume
  meshes.append(s)
 x=y=maxy=0
 for s in meshes:
  if x+s.extents[0]>210: x=0;y=maxy+10
  s.apply_translation([x,y,0]-s.bounds[0])
  x=s.bounds[1,0]+10;maxy=max(maxy,s.extents[1]+y)
 t=util.concatenate(meshes)
 assert t.is_volume
 t.export(base/(label+'.stl'))
 print(label,t.volume,t.bounds,len(t.split()))
