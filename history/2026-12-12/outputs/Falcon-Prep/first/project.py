import struct,zipfile,json
raw=open('../checks/00-bearing-gauge.stl','rb').read()
v={};t=[]
for row in struct.iter_unpack('<12fH',raw[84:]):
 t.append([v.setdefault(row[i:i+3],len(v)) for i in (3,6,9)])
lo=list(map(min,zip(*v)));hi=list(map(max,zip(*v)));print(lo,hi)
vs=''.join('<vertex x="%g" y="%g" z="%g"/>'%p for p in v)
ts=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(p) for p in t)
with zipfile.ZipFile('Falcon-Gauge-P1S.3mf','w',8) as z:
 z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
 z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
 z.writestr('3D/3dmodel.model',f'''<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021"><metadata name="Application">BambuStudio-02.05.00.66</metadata><metadata name="BambuStudio:3mfVersion">1</metadata><resources><object id="1" type="model" name="Falcon Bearing Gauge"><mesh><vertices>{vs}</vertices><triangles>{ts}</triangles></mesh></object></resources><build><item objectid="1" transform="1 0 0 0 1 0 0 0 1 {128-(lo[0]+hi[0])/2} {128-(lo[1]+hi[1])/2} {-lo[2]}"/></build></model>''')
 d=dict(printer_settings_id='Bambu Lab P1S 0.4 nozzle',printer_model='Bambu Lab P1S',printer_variant='0.4',nozzle_diameter=['0.4'],nozzle_volume_type=['Standard'],filament_settings_id=['Bambu PLA Basic @BBL P1S 0.4 nozzle'],filament_type=['PLA'],filament_colour=['#141414'],print_settings_id='0.20mm Standard @BBL X1C',layer_height='0.2',wall_loops='4',top_shell_layers='5',bottom_shell_layers='5',sparse_infill_density='30%',sparse_infill_pattern='gyroid',enable_support='0',curr_bed_type='Textured PEI Plate')
 z.writestr('Metadata/project_settings.config',json.dumps(d))
