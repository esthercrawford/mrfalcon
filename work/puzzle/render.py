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
mesh('outputs/part10/10-Yaw-Clamp.stl','39465d',(0,0,0))
for a,folder,side,cap,col in [(1,'outputs/part11/','11-Motor','14-Cap','277ec4'),(-1,'../../2026-12-12/i-w/outputs/Falcon-Prep/neck/','12-Idler','13-Cap','00a492')]:
 mesh(folder+side+'.stl',col,(25*a,-35,103),a)
 mesh(folder+cap+'.stl','ff9927',(31.4*a,-35,103),a,39)
 for r1,r2,width,cc in [(6.5,8,5,'acb7c6'),(2.5,4.1,5,'becad4'),(4.1,6.5,4.3,'596779')]:
  import bmesh
  vs=[(x*width/2,math.cos(i*math.pi/48)*r,math.sin(i*math.pi/48)*r) for x,r in [(-1,r1),(-1,r2),(1,r2),(1,r1)] for i in range(96)]
  fs=[(j*96+i,j*96+(i+1)%96,((j+1)%4)*96+(i+1)%96,((j+1)%4)*96+i) for j in range(4) for i in range(96)]
  m=b.data.meshes.new('ring');m.from_pydata(vs,[],fs);m.update();m.materials.append(mat(cc));o=b.data.objects.new('625',m);s.collection.objects.link(o);parts.append((o,Vector((a*28.7,-35,103)),a,-1))
  md=o.modifiers.new('edge','BEVEL');md.width=.12;md.segments=2
b.ops.object.camera_add();cam=s.camera=b.context.object;cam.data.type='ORTHO';cam.data.clip_end=2000
s.world=b.data.worlds.new('world');s.world.use_nodes=True;s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.62,.65,.71,1)
for xyz,en in [((180,-240,350),900000),((-240,-120,250),700000),((70,220,300),780000)]:
 b.ops.object.light_add(type='AREA',location=xyz);l=b.context.object;l.rotation_euler=(Vector((0,0,60))-l.location).to_track_quat('-Z','Y').to_euler();l.data.energy=en;l.data.size=200
s.render.engine='CYCLES';s.cycles.samples=6;s.cycles.use_denoising=True;s.render.film_transparent=True;s.render.resolution_percentage=100
for name,eye,target,scale,w,h in [('spread',(.58,-1,.47),(0,-10,77),254,1100,1000),('motor',(1,-.75,.46),(0,-10,61),174,510,510),('idler',(-1,-.67,.44),(0,-10,61),174,510,510)]:
 for o,v,a,lift in parts:o.location=v+(Vector((a*(28+(55 if lift<0 else 0)),0,max(0,lift))) if name=='spread' else Vector((0,0,0)))
 cam.location=Vector(target)+Vector(eye)*450;cam.rotation_euler=(-Vector(eye)).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale
 s.render.resolution_x=w;s.render.resolution_y=h;b.context.view_layer.update()
 def xy(x,y,z):
  p=world_to_camera_view(s,cam,Vector((x,y,z)));return (round(w*p.x),round(h*(1-p.y)))
 if name=='spread':
  print('POINTS',[[xy(a*x,-35,z) for x,z in [(59,142),(112,103),(61,103),(61,125)]]+[xy(a*x,y,19) for y in (-10,10) for x in (52,25)] for a in [-1,1]],flush=True)
 s.render.filepath=os.path.abspath('work/puzzle/'+name+'.png');b.ops.render.render(write_still=True)
