import bpy as b, zipfile,xml.etree.ElementTree as E, math, os
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
z=zipfile.ZipFile('outputs/part11/input.3mf')
r=E.fromstring(z.read('3D/Objects/object_1.model'))
v=[tuple(float(q.get(i))*.01 for i in 'xyz') for q in r.iter('{*}vertex')] if False else [tuple(float(q.get(i))*.01 for i in 'xyz') for q in r.findall('.//{*}vertex')]
f=[tuple(int(q.get(i)) for i in ['v1','v2','v3']) for q in r.findall('.//{*}triangle')]
m=b.data.meshes.new('neck');m.from_pydata(v,[],f);m.update()
mat=b.data.materials.new('graphite');mat.diffuse_color=(.052,.066,.083,1);mat.roughness=.47;mat.use_nodes=True; mat.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(.048,.072,.095,1);m.materials.append(mat)
for x in [-.62,.58]:
 o=b.data.objects.new('idler',m);s.collection.objects.link(o);o.location.x=x
 if x>0:o.rotation_euler=(.69,-.27,-.44)
 mod=o.modifiers.new('edges','BEVEL');mod.width=.0016;mod.segments=2
b.ops.object.camera_add(location=(0,0,5));s.camera=b.context.object;s.camera.data.type='ORTHO';s.camera.data.ortho_scale=2.43
s.world=b.data.worlds.new('world');s.world.use_nodes=True;s.world.node_tree.nodes.get('Background').inputs[0].default_value=(1.6,1.7,1.8,1)
for xyz,en in [((-2,2,3),160),((2,1,1),60),((0,-3,1),40)]:
 b.ops.object.light_add(type='AREA',location=xyz);l=b.context.object;l.rotation_euler=(-l.location).to_track_quat('-Z','Y').to_euler();l.data.energy=en;l.data.size=2
s.render.engine='CYCLES';s.cycles.samples=8;s.cycles.use_denoising=True;s.render.resolution_x=1280;s.render.resolution_y=764;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath('outputs/part11/Preview.png');b.ops.render.render(write_still=True)
