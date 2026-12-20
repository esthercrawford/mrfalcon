import json,zipfile,trimesh as tr
from pathlib import Path
m=tr.load('Falcon-Curved-Eye.stl')
zmax=m.extents[2];h=str(zmax/2)
m.apply_translation(-m.bounds.mean(0))
settings=dict(top_surface_speed=['40','40'],top_surface_acceleration=['1000','1000'],overhang_2_4_speed=['40','40'],layer_height='0.12',outer_wall_speed=['45','45'],inner_wall_speed=['100','100'],outer_wall_acceleration=['1000','1000'],initial_layer_speed=['25','25'],sparse_infill_density='6%',sparse_infill_pattern='gyroid',top_shell_layers='6',bottom_shell_layers='5',wall_loops='2',seam_position='back',brim_type='outer_only',brim_width='6',brim_object_gap='0.12',enable_support='1',support_type='normal(auto)',support_style='snug',support_on_build_plate_only='1',support_threshold_angle='38',support_top_z_distance='0.16',support_interface_top_layers='3',support_object_xy_distance='0.35',support_interface_spacing='0.25',resolution='0.008',filament_colour=['#F2DFC4'])
with zipfile.ZipFile('../../../history/2026-12-12/outputs/Falcon-Prep/checks/Falcon-Eyes-Grip-P1S.3mf') as src,zipfile.ZipFile('Falcon-Eye-Light-PLA.3mf','w',8) as out:
 for n in src.namelist():
  s=src.read(n).decode()
  if n.endswith('object_1.model'):
   vs=''.join('<vertex x="%.7f" y="%.7f" z="%.7f"/>'%tuple(q) for q in m.vertices)
   ts=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(q) for q in m.faces)
   s=s.split('<mesh>')[0]+'<mesh><vertices>'+vs+'</vertices><triangles>'+ts+'</triangles></mesh>'+s.split('</mesh>')[1]
  if n.endswith('project_settings.config'):
   d=json.loads(s);d.update(settings);d['different_settings_to_system'][0]=';'.join(sorted(set(settings)-{'filament_colour'}));s=json.dumps(d)
  if n.endswith('model_settings.config') or n.endswith('3dmodel.model'):
   s=s.replace('20040',str(len(m.faces))).replace('value="6.0"','value="'+h+'"').replace('128 128 6.0','128 128 '+h).replace('Falcon Eyes Grip','Curved eye - finish sample').replace('Falcon-Eyes-Grip-P1S','Falcon-Eye-Light-PLA')
  out.writestr(n,s)
 out.writestr('Metadata/layer_heights_profile.txt','object_id=1|0;0.2;0.2;0.2;0.2;0.12;17;0.12;23;0.10;27;0.08;%.6f;0.08\n'%zmax)
