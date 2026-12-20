import bpy as b, math,os,json
from mathutils import Vector,Matrix
from bpy_extras.object_utils import world_to_camera_view
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
def mat(hex):
 m=b.data.materials.new(hex);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs[0].default_value=tuple((v/255)**2.2 for v in bytes.fromhex(hex))+(1,);p.inputs['Roughness'].default_value=.42;return m
parts=[]
def mesh(file,col,xyz,sign=0,lift=0):
 b.ops.wm.stl_import(filepath=os.path.abspath(file))
 o=b.context.object;o.data.materials.append(mat(col))
 if lift: o.data.transform(Matrix.Translation((10 if sign==1 else 0,52,0)))
 if sign:o.rotation_euler=Matrix(((0,0,sign),(sign,0,0),(0,1,0))).to_euler()
 o.location=xyz
 md=o.modifiers.new('edge','BEVEL');md.width=.22;md.segments=3
 parts.append((o,Vector(xyz),sign,lift))

mesh('../../2026-12-12/i-w/outputs/Falcon-Prep/neck/12-Idler.stl','00a492',(-110,18,0))
mesh('outputs/part11/11-Motor.stl','277ec4',(25,-11,0))
for (o,*_),angle in zip(parts,[88,60]):o.rotation_euler.z=math.radians(angle)
b.ops.object.camera_add();cam=s.camera=b.context.object;cam.data.type='ORTHO';cam.data.clip_end=2000
s.world=b.data.worlds.new('world');s.world.use_nodes=True;s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.62,.65,.71,1)
for xyz,en in [((180,-240,350),900000),((-240,-120,250),700000),((70,220,300),780000)]:
 b.ops.object.light_add(type='AREA',location=xyz);l=b.context.object;l.rotation_euler=(Vector((0,0,60))-l.location).to_track_quat('-Z','Y').to_euler();l.data.energy=en;l.data.size=200
s.render.engine='CYCLES';s.cycles.samples=6;s.cycles.use_denoising=True;s.render.film_transparent=True;s.render.resolution_percentage=100

cam.location=(0,-65,450);cam.rotation_euler=(Vector((0,-6,0))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=288
s.render.resolution_x=1440;s.render.resolution_y=620;s.render.filepath=os.path.abspath('work/puzzle/pair.png');b.ops.render.render(write_still=True)
