import bpy as B, json, math
from mathutils import Vector
B.ops.wm.read_factory_settings(use_empty=True)
s=B.context.scene
s.unit_settings.system='METRIC'
s.unit_settings.scale_length=.001
s.render.engine='CYCLES'
s.cycles.samples=10
s.cycles.use_denoising=True
s.render.resolution_x=1080;s.render.resolution_y=1080
s.render.resolution_percentage=100
s.world=B.data.worlds.new('Soft pearl')
s.world.color=(.52,.46,.43)
def mat(c,n):
 m=B.data.materials.new(n);m.use_nodes=True
 bs=m.node_tree.nodes.get('Principled BSDF')
 col=[(int(c[i:i+2],16)/255)**2.2 for i in [0,2,4]]+[1.]
 m.diffuse_color=col;bs.inputs['Base Color'].default_value=col
 bs.inputs['Roughness'].default_value=.2 if any(x in n for x in ('Nose','Iris','Pupil','Eye')) else .62
 if n=='Light':
  bs.inputs['Emission Color'].default_value=(1,.56,.21,1);bs.inputs['Emission Strength'].default_value=6
 return m
B.ops.object.empty_add(location=(0,0,0));yaw=B.context.object;yaw.name='01 Turn'
B.ops.object.empty_add(location=(0,-35,185));pivot=B.context.object;pivot.name='02 Nod';pivot.parent=yaw
inside=[];outside=[]
for n,c,g,k,v,f in json.load(open('model.json')):
 me=B.data.meshes.new(n);me.from_pydata(v,[],f);me.update()
 col=''.join('%02x'%round(x*255) for x in c)
 if k=='core':
  if col=='29262a':col='394656'
  if 'belt' in n:col='191920'
  if 'motor' in n:col='202631'
  if 'T' in n and n.startswith('REF_'):col='DEA748'
 o=B.data.objects.new(n,me);s.collection.objects.link(o);o.data.materials.append(mat(col,n))
 for p in me.polygons:p.use_smooth=k=='outer' and n not in ('Chest','Tag','Collar')
 if g==2:o.parent=pivot;o.location=(0,35,-185)
 if g==1:o.parent=yaw
 (inside if k=='core' else outside).append(o)
pivot.rotation_euler.x=math.radians(5)
for i,t in enumerate(['Mr','Falcon']):
 B.ops.object.text_add(location=(0,-61.2,89.6-6.3*i),rotation=(math.pi/2,0,0))
 o=B.context.object;o.data.body=t;o.data.align_x='CENTER';o.data.align_y='CENTER';o.data.size=6.6;outside.append(o);o.data.extrude=.16;o.data.materials.append(mat('FFEBCD','Tag lettering'))
B.ops.mesh.primitive_plane_add(size=12000,location=(0,2300,0),rotation=(math.pi/2,0,0));B.context.object.data.materials.append(mat('E8CBB0','Backdrop'))
B.ops.mesh.primitive_plane_add(size=12000);B.context.object.data.materials.append(mat('DCBBA1','Studio'))
def aim(o,pt):o.rotation_euler=(Vector(pt)-o.location).to_track_quat('-Z','Y').to_euler()
for loc,power,size in [((-350,-330,490),2700000,340),((240,-130,390),1200000,300),((20,270,400),3000000,220)]:
 B.ops.object.light_add(type='AREA',location=loc);o=B.context.object;aim(o,(0,0,125));o.data.energy=power;o.data.shape='DISK';o.data.size=size
B.ops.object.camera_add(location=(460,-670,302));s.camera=B.context.object;aim(s.camera,(0,-7,133));s.camera.data.clip_end=5000;s.camera.data.type='ORTHO';s.camera.data.ortho_scale=321
B.ops.object.light_add(type='POINT',location=(0,-93,106));o=B.context.object;o.data.energy=2800;o.data.color=(1,.55,.21);o.data.shadow_soft_size=17
import os
s.render.filepath='//Portrait.png'
B.context.view_layer.update()
B.ops.wm.save_as_mainfile(filepath=os.path.abspath('../Mr-Falcon-E.blend'))
# A second copy of the internal assembly for a side-by-side mechanical plate
offset=Vector((.825,.566,0))
dups=[]
for o in inside:
 d=o.copy();s.collection.objects.link(d);d.parent=None;d.matrix_world=o.matrix_world.copy();d.location+=offset*126;dups.append(d)
for o in [yaw]+[ob for ob in inside+outside if not ob.parent]:o.location-=offset*104
s.camera.data.ortho_scale=513
s.render.resolution_x=1536;s.render.resolution_y=972
s.render.filepath=os.path.abspath('../Assembly.png')
B.ops.render.render(write_still=True)
