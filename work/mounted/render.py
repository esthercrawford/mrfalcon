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
from math import cos,sin,pi,asin
D=37.83678151
mesh('outputs/part11/11-Motor.stl','24669a',(0,0,0),1)
mesh('outputs/part11/14-Cap.stl','f99830',(6.4,0,0),1,1)
def metal(hex,metallic=.76):
 m=mat(hex);p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Metallic'].default_value=metallic;p.inputs['Roughness'].default_value=.29;return m
silver=metal('b3bec9');steel=metal('8796a6');dark=metal('303644',.38);rubber=mat('161a22'); case=metal('384252',.4)
def obj(v,f,m,bevel=0):
 me=b.data.meshes.new('shape');me.from_pydata(v,[],f);me.update();me.materials.append(m)
 o=b.data.objects.new('shape',me);s.collection.objects.link(o)
 if bevel:
  mod=o.modifiers.new('rim','BEVEL');mod.width=bevel;mod.segments=3
 return o
def loop(path,x1,x2,m,bevel):
 n=len(path)
 v=[(x,*p[k]) for x,k in [(x1,0),(x1,1),(x2,1),(x2,0)] for p in path]
 f=[(j*n+i,j*n+(i+1)%n,((j+1)%4)*n+(i+1)%n,((j+1)%4)*n+i) for j in range(4) for i in range(n)]
 return obj(v,f,m,bevel)
def ring(y,x1,x2,r,R,m,bev=.08):
 return loop([[(y+w*cos(i*pi/96),w*sin(i*pi/96)) for w in [r,R]] for i in range(192)],x1,x2,m,bev)
def cyl(y,x1,x2,r,m,z=0):
 b.ops.mesh.primitive_cylinder_add(vertices=80,radius=r,depth=x2-x1,location=((x1+x2)/2,y,z),rotation=(0,pi/2,0))
 o=b.context.object;o.data.materials.append(m);md=o.modifiers.new('edge','BEVEL');md.width=.12;md.segments=3
 return o
def block(x1,x2,w,m):
 b.ops.mesh.primitive_cube_add(size=1,location=((x1+x2)/2,D,0));o=b.context.object;o.dimensions=(x2-x1,w,w);b.ops.object.transform_apply(location=False,rotation=False,scale=True);o.rotation_euler.x=pi/4;o.data.materials.append(m);md=o.modifiers.new('edge','BEVEL');md.width=.75;md.segments=4
for x,x2,w,m in [(-27,-21,20,case),(-21,-5,19.8,rubber),(-5,0,20,steel)]:block(x,x2,w,m)
cyl(D,0,2,7.99,steel);cyl(D,2,10,2,silver)
for dy,z in [(0,10.96),(0,-10.96),(-10.96,0),(10.96,0)]:
 cyl(D+dy,2.4,4.2,1.85,dark,z);cyl(D+dy,4.2,4.24,.8,rubber,z)
 cyl(D+dy,-27.15,-27,1.25,rubber,z)
cyl(0,-40,29,2.5,silver)
for r,R,m in [(2.5,4,steel),(4,6.6,dark),(6.6,8,silver)]:ring(0,1.2,6.2,r,R,m)
R=60/pi;r=20/pi
for y,r0,r1,flange in [(0,2.5,R,21),(D,2,r,8)]:
 ring(y,10,10.85,r0,flange,silver)
 ring(y,10.85,18.15,r0,r1-.15,steel)
 ring(y,18.15,19,r0,flange,silver)
ring(D,4.5,10,2,6,silver)
ring(0,19,25,2.5,10,silver)
for x,y,rad in [(22,0,10),(7,D,6)]:
 b.ops.mesh.primitive_cylinder_add(vertices=32,radius=1.45,depth=.4,location=(x,y,rad));b.context.object.data.materials.append(rubber)
a=math.acos((R-r)/D)
path=[]
for y,rr,t1,t2 in [(0,R,a,2*pi-a),(D,r,-a,a)]:
 for i in range(161):
  t=t1+(t2-t1)*i/160
  path.append([(y+w*cos(t),w*sin(t)) for w in (rr-.15,rr+.92)])
loop(path,11.5,17.5,rubber,.08)
b.ops.object.camera_add();cam=s.camera=b.context.object;cam.data.type='ORTHO';cam.data.clip_end=2000
s.world=b.data.worlds.new('world');s.world.use_nodes=True;s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.34,.38,.44,1)
for xyz,en in [((180,-240,350),900000),((-240,-120,250),700000),((70,220,300),780000)]:
 b.ops.object.light_add(type='AREA',location=xyz);l=b.context.object;l.rotation_euler=(Vector((0,0,60))-l.location).to_track_quat('-Z','Y').to_euler();l.data.energy=en;l.data.size=200
s.render.engine='CYCLES';s.cycles.samples=6;s.cycles.use_denoising=True;s.render.film_transparent=True;s.render.resolution_percentage=100
s.cycles.samples=12
for pt in [(140,90,65),(-130,65,80),(-40,-85,140)]:
 b.ops.object.light_add(type='AREA',location=pt);l=b.context.object;l.rotation_euler=(-l.location).to_track_quat('-Z','Y').to_euler();l.data.energy=230000;l.data.shape='RECTANGLE';l.data.size=33;l.data.size_y=145
for name,eye,target,scale,w,h in [('out',(1,.46,.38),(5,17,-30),145,960,1190),('in',(-1,.68,.36),(-7,16,-30),147,960,1190),('top',(.06,0,1),(-5,17,0),102,960,880)]:
 cam.location=Vector(target)+Vector(eye)*450
 cam.rotation_euler=(-Vector(eye)).to_track_quat('-Z','Y').to_euler()
 cam.data.ortho_scale=scale;s.render.resolution_x=w;s.render.resolution_y=h
 s.render.filepath=os.path.abspath('work/mounted/'+name+'.png');b.ops.render.render(write_still=True)
