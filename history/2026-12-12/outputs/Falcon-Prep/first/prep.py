import json,pathlib
base=pathlib.Path('/Applications/BambuStudio.app/Contents/Resources/profiles/BBL')
def get(k,n):
 d=json.loads((base/k/(n+'.json')).read_text())
 if 'inherits' in d:
  p=get(k,d.pop('inherits'));p.update(d);return p
 return d
for k,n in [('machine','Bambu Lab P1S 0.4 nozzle'),('process','0.20mm Standard @BBL X1C'),('filament','Bambu PLA Basic @BBL P1S 0.4 nozzle')]:
 d=get(k,n)
 if k=="machine":d["nozzle_volume_type"]=d["default_nozzle_volume_type"]
 if k=='process':d.update(wall_loops='4',top_shell_layers='5',bottom_shell_layers='5',sparse_infill_density='30%',sparse_infill_pattern='gyroid',enable_support='0',curr_bed_type='Textured PEI Plate')
 if k=='filament':d.update(filament_colour=['#141414'])
 json.dump(d,open(k+'.json','w'))
