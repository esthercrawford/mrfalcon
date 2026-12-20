import bpy as B,json,math,os
from mathutils import Vector
root=os.getcwd()+'/outputs/Falcon-E/'
src=root+'source/'
exec(open(src+'studio.py').read().split('B.ops.object.empty_add')[0])
s.render.resolution_x=1800;s.render.resolution_y=2080
s.cycles.samples=6;s.view_settings.view_transform='Standard'
s.world.color=(.42,.42,.42)
B.ops.object.camera_add(location=(800,-1250,535));cam=B.context.object;s.camera=cam
cam.rotation_euler=(-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO';cam.data.ortho_scale=1040;cam.data.clip_end=4500
B.context.view_layer.update()
R=cam.matrix_world.to_3x3()
def xyz(x,y,z=0):return R@Vector((x-450,520-y,z))
for pos,w in [((-420,560,750),5700000),((1120,100,680),3600000),((450,-80,-440),3000000)]:
 B.ops.object.light_add(type='AREA',location=xyz(*pos));o=B.context.object;o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler();o.data.energy=w;o.data.shape='DISK';o.data.size=670
def ink(col):
 m=B.data.materials.new(col);m.use_nodes=True;nodes=m.node_tree.nodes;e=nodes.new('ShaderNodeEmission');e.inputs[0].default_value=tuple((int(col[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,);m.node_tree.links.new(e.outputs[0],nodes.get('Material Output').inputs[0]);return m
dark=ink('243A49');red=ink('893749');line=ink('95A7AB');paper=ink('F8F6F1')
def plane(x,y,w,d,m,z=-590,a=0):
 B.ops.mesh.primitive_plane_add(size=1,location=xyz(x,y,z));o=B.context.object;o.rotation_euler=cam.rotation_euler;o.rotation_euler.rotate_axis('Z',a);o.scale=(w,d,1);o.data.materials.append(m);o.visible_diffuse=False;o.visible_glossy=False;o.visible_shadow=False
plane(450,520,1000,1200,paper,-650)
fonts=[B.data.fonts.load('/System/Library/Fonts/Supplemental/Arial'+k+'.ttf') for k in ('',' Bold')]
def label(x,y,t,size,m=dark,bold=0,align='LEFT'):
 B.ops.object.text_add(location=xyz(x,y,510),rotation=cam.rotation_euler);o=B.context.object;o.data.body=t;o.data.font=fonts[bold];o.data.align_x=align;o.data.align_y='CENTER';o.data.size=size;o.data.materials.append(m);o.visible_shadow=False;o.visible_diffuse=False
def dashed(a,b):
 x,y=a;i,j=b;l=math.hypot(i-x,j-y)
 for u in range(0,int(l),7):
  f=(u+1.5)/l;plane(x+f*(i-x),y+f*(j-y),3.8,.85,line,-480,math.atan2(y-j,i-x))
label(37,37,'Mr Falcon',34,dark,1);label(863,37,'EXPLODED ASSEMBLY     /     REV E',14,red,1,'RIGHT')
plane(450,66,826,1,line);plane(450,988,826,1,line)
label(37,1010,'107 modeled objects    /    Hardware envelopes included',13,dark)
label(863,1010,'Layout study    •    Spacing illustrative',13,red,0,'RIGHT')
# group name, destination in drawing space
groups={}
def where(n):
 if n.startswith('Tuft'):return (450,111)
 if n in ['Crown','L Brow','R Brow']:return (450,223)
 if n.endswith('Ear'):return (294 if n[0]=='L' else 611,224)
 if n[1:2]=='2' and n[0] in 'LR':return (277 if n[0]=='L' else 340,301)
 if n in ('Mouth','Muzzle'):return (255,367)
 if n=='Nose':return (178,355)
 if n in ['Lip','Light']:return (250,424)
 if n in ['LED bar','Luminaire cradle','REF_Heat_spreader']:return (313,462)
 if n in ['Optical carrier']:return (362,265)
 if 'Display' in n:return (296 if '-' in n else 351,329)
 if n in ['Crown saddle','21_head_bridge'] or 'Crown_M3' in n:return (450,339)
 if n=='20_pitch_clamp':return (450,402)
 if n in ['12_idler_cheek','REF_pitch_limit_pin'] or 'Cheek_M3_-' in n:return (371,474)
 if n in ['11_motor_cheek'] or 'Cheek_M3_1' in n or 'Motor_P' in n:return (523,449)
 if n=='REF_P_motor':return (447,468)
 if n.startswith('REF_P_'):
  if 'belt' in n or 'T' in n:return (617,414)
  if 'left' in n:return (355,398)
  if 'bearing' in n:return (561,403)
  if 'inner' in n:return (506,401)
  return (450,401)
 if n=='Neck sleeve':return (615,535)
 if n=='10_yaw_clamp':return (450,544)
 if n in ('02_upper_bearing','REF_Y_upper625','REF_yaw_limit_pin','REF_Y_lock77') or ('Deck_M3' in n and int(n[-1])>3):return (450,613)
 if n in ['Speaker bezel','REF_Speaker']:return (266,608)
 if n in ['Switch seat','REF_Switch']:return (239,550)
 if n=='Tag':return (181,550)
 if n=='Collar':return (265,720)
 if n=='Chest':return (261,862)
 if n=='Tail':return (139,838)
 if n.endswith('Haunch'):return (609 if n[0]=='L' else 714,776)
 if n.endswith('Hind paw'):return (598 if n[0]=='L' else 712,841)
 if n.endswith('Foreleg'):return (584 if n[0]=='L' else 686,911)
 if n.endswith(' Paw'):return (534 if n[0]=='L' else 744,944)
 if n in ['REF_USB_power','REF_Port','USB seat']:return (625,661)
 if n=='01_tray':return (450,921)
 if n.startswith(('REF_Controller','REF_Driver','REF_Sink')):return (450,851)
 if n=='REF_Y_motor':return (450,789)
 if n in ['REF_Y_shaft','REF_Y_60T','REF_Y_20T','REF_Y_belt-1','REF_Y_belt1']:return (450,681)
 if n in ['03_yaw_deck','REF_Y_lock39','REF_Y_bearing'] or 'Motor_Y' in n or 'Deck_M3' in n:return (450,738)
 raise ValueError(n)
rows=json.load(open(src+'model.json'))
offsets={}
for n,c,g,k,v,f in rows:
 dest=where(n)
 if n=='Optical carrier':dest=(238,277)
 me=B.data.meshes.new(n);me.from_pydata(v,[],f);me.update();o=B.data.objects.new(n,me);s.collection.objects.link(o)
 col=''.join('%02x'%round(x*255) for x in c)
 if col=='29262a':col='394656'
 if 'belt' in n:col='191920'
 if 'motor' in n:col='202631'
 if 'T' in n and n.startswith('REF_'):col='DEA748'
 o.data.materials.append(mat(col,n))
 for p in me.polygons:p.use_smooth=k=='outer' and n not in ('Chest','Tag','Collar')
 groups.setdefault(dest,[]).append(o)
B.context.view_layer.update()
for (x,y),objs in groups.items():
 q=[R.transposed()@Vector(pt) for o in objs for pt in o.bound_box]
 center=Vector([(min(p[j] for p in q)+max(p[j] for p in q))/2 for j in range(3)])
 delta=xyz(x,y)-R@center
 for o in objs:o.location=delta;offsets[o.name]=list(delta)
json.dump(offsets,open('work/offsets.json','w'))
for p,q in [((450,111),(450,958)),((296,224),(611,224)),((352,398),(624,414)),((450,544),(610,535)),((181,550),(450,544)),((266,608),(450,613)),((265,720),(261,862)),((265,720),(450,681)),((139,838),(718,776)),((450,681),(625,661)),((255,367),(250,424)),((250,424),(313,462)),((255,367),(423,251)),((178,355),(255,367)),((532,945),(606,903)),((689,909),(744,944)),((608,776),(598,841)),((716,776),(712,841))]:dashed(p,q)
def call(idx,x,y,tx,ty,name,side=0):
 label(x,y-11,'%02d'%idx,11,red,1,'RIGHT' if side else 'LEFT')
 label(x,y+6,name,15,dark,1,'RIGHT' if side else 'LEFT')
 dashed((x-135 if side else x+134,y),(tx,ty))
for r in [(1,37,112,407,112,'Crown tufts'),(2,37,215,260,221,'Floppy ears'),(3,37,299,261,302,'Eyes & displays'),(4,37,389,203,368,'Nose & muzzle'),(5,37,448,221,428,'Chin lamp'),(6,37,523,171,543,'Tag & switch'),(7,37,607,247,608,'Speaker'),(8,37,715,206,719,'Collar'),(9,37,785,206,820,'Chest shell'),(10,37,932,134,873,'Tail'),(11,863,153,505,189,'Head shell',1),(12,863,326,481,339,'Head mount',1),(13,863,407,651,412,'Tilt drive',1),(14,863,479,555,473,'Support fork',1),(15,863,547,660,536,'Neck sleeve',1),(16,863,615,494,613,'Bearing plate',1),(17,863,668,644,662,'USB-C power',1),(18,863,716,486,684,'Turn drive',1),(19,863,884,706,902,'Legs & paws',1),(20,37,974,422,924,'Electronics tray')]:call(*r)
s.render.filepath=root+'Exploded.png'
B.ops.render.render(write_still=True)
