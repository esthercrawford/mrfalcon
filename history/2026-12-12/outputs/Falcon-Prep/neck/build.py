from pathlib import Path
src=Path('../slide/make.py').read_text()
exec(src.split('parts=[mesh')[0])
# Plate coordinates relative to tilt axis, X toward front (-Y of assembly), Y up.
base=rounded(36,80,5,5).translate([-35,-50,0])+rounded(74,54,5,5).translate([-18,0,0])
for x in [-45,-25]:base-=cyl(1.75,8,x,-84,-1)
base-=rounded(16,18,8,4).translate([-35,-53,-1])
for x in [-23,-37]:base-=rounded(2.6,4.8,8,1).translate([x,-35,-1])
base-=cyl(1.3,8,0,20,-1)
base-=cyl(7.3,9,0,0,-1)+cyl(8.1,7,0,0,1.2)
# Keep the pad inside the cheek and off the end stop pilot.
padTop=rounded(33,29,1.6,2).translate([0,0,4.8])-cyl(8.1,8,0,0,0)
body=base+padTop+(holder^box(36,33,4,0,0,6.1))
clear(body,mounted)
for dy in np.arange(0,31,.25):clear(body,released.translate([0,dy,6.4]))
for dz in [1.2,1.4]:clear(body+mounted,cyl(8,5,0,0,dz))
assert (body^mounted.translate([0,1,0])).volume()>.1
parts=[mesh(body),mesh(cap).apply_translation([0,-52,0])]
for part,name in zip(parts,['12-Idler','13-Cap']):part.export(name+'.stl')
plate=trimesh.util.concatenate(parts)
plate.apply_translation([-plate.bounds[:,0].mean(),-plate.bounds[:,1].mean(),0])
assert plate.is_volume and plate.body_count==2
print(plate.bounds,plate.volume)
plate.export('Falcon-Idler.stl')
exec(Path('../first/prep.py').read_text().split('for k,n in')[0])
petg=get('filament','Generic PETG')
print(petg.get('filament_id'),petg.get('nozzle_temperature'),petg.get('textured_plate_temp'))
writer=src[src.index('with zipfile.ZipFile'):].replace('Falcon-Slide','Falcon-Idler-PETG').replace('Falcon Slide','Falcon Idler PETG')
writer=writer.replace('  z.writestr(name,s)',"""  if name.endswith('project_settings.config'):
   d=json.loads(s)
   for key,value in petg.items():
    if key in d and key not in ['name','version','from','type','setting_id','compatible_printers','inherits','instantiation']: d[key]=value
   d.update(filament_settings_id=['Generic PETG'],filament_ids=[petg['filament_id']],filament_type=['PETG'],filament_colour=['#141414'],filament_vendor=['Generic'])
   s=json.dumps({key:d[key] for key in 'printer_settings_id printer_model printer_variant nozzle_diameter nozzle_volume_type filament_settings_id filament_ids filament_type filament_colour print_settings_id layer_height wall_loops top_shell_layers bottom_shell_layers sparse_infill_density sparse_infill_pattern enable_support curr_bed_type'.split()})
  z.writestr(name,s)""")
exec(writer)
