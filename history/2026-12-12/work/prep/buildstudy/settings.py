import json, pathlib
root=pathlib.Path("/Applications/BambuStudio.app/Contents/Resources/profiles/BBL")
def flat(m,n):
 j=json.loads((root/m/(n+'.json')).read_text())
 if j.get('inherits'): return {**flat(m,j.pop('inherits')),**j}
 return j
def save(k,d):
 open(k+'.json','w').write(json.dumps(d,indent=2))
save('machine',flat("machine","Bambu Lab A1 0.4 nozzle"))
for material in ['PETG','PLA']:
 save(material,flat('filament','Generic '+material+' @BBL A1'))
 d=flat('process','0.20mm Standard @BBL A1')
 d.update(wall_loops='4',bottom_shell_layers='5',top_shell_layers='5',sparse_infill_density='30%',sparse_infill_pattern='gyroid',enable_support='0',brim_type='no_brim',xy_hole_compensation='0',xy_contour_compensation='0')
 save('process'+material,d)
