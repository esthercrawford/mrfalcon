"""Mr Falcon E. mm, global Z up, looking toward -Y. Coordinates in assembly frame."""
import cadquery as cq, math, trimesh, csv, os, itertools, numpy as np
from math import sin,cos,radians,pi
V=cq.Vector
C=37.83678151 # 160-2GT-6, 20/60
SEAT=16.20
GRIP=5.05
P=185
E=15.5
W=2.0
S=[-1,1]
X=(1,0,0)
Y=(0,1,0)
Z=(0,0,1)
def b(x,y,z,w,d,h,f=0,axis='Z'):
 a=cq.Workplane().box(w,d,h)
 if f:a=a.edges('|'+axis).fillet(f)
 return a.translate((x,y,z)).val()
def c(x,y,z,d,l,a=Z):
 v=V(*a)
 return cq.Solid.makeCylinder(d/2,l,V(x,y,z)-v*l/2,v)
def rr(x,y,z,w,d,h,f):
 return cq.Workplane(obj=b(x,y,z,w,d,h)).edges().fillet(f).val()
def union(*a):return a[0].fuse(*a[1:]).clean()
def cut(a,*tools):return a.cut(*tools).clean()
def turn(a,axis,t,pt=(0,0,0)):return a.rotate(pt,V(*pt)+V(*axis),t)
def to(a,x,y,z):return a.translate((x,y,z))
colors=dict(ivory='F3E8D5',sand='C4A784',ear='997964',ink='29262A',blue='395780',berry='702945',metal='92999F',brass='C89043',led='FFDB89',brown='472F24',green='26685A')
assy=cq.Assembly(name='Falcon E')
parts={}
rows=[]
def add(n,a,col='ink',g=0,ori='Z'):
 a=a.clean()
 assert a.isValid() and len(a.Solids())==1,n
 rgb=tuple(int(colors[col][i:i+2],16)/255 for i in (0,2,4))
 assy.add(a,name=n,color=cq.Color(*rgb,srgb=True))
 parts[n]=(a,g)
def ref(n,a,col='metal',g=0):add('REF_'+n,a,col,g,None)
A=[(i*32,y) for i in S for y in (-19,39)]
B=[(i*32,y) for i in S for y in (-8,26)]
base=b(0,12,5,87,88,5,13)
base=union(base,*[c(x,y,24,9,36) for x,y in A])
base=cut(base,*[c(x,y,36,2.6,16) for x,y in A],*[c(i*26,j,5,3.5,10) for i in S for j in [-22,47]],*[b(i*x,y,5,2.8,6,10) for i in S for x in (7,38) for y in (-10,9,28)])
add('01_tray',base)
lid=union(b(0,4,71.5,78,70,5,9),*[c(x,y,59,9.5,24) for x,y in B])
lid=cut(lid,c(0,0,71,SEAT,12),*[c(x,y,60,3.5,31) for x,y in B],*[c(x,y,67,7,20) for x,y in B],c(0,32,71,2.6,10),b(-32,9,71,8,16,12,3))
add('02_upper_bearing',lid)
# motor opening, slots along local Y
def drive(a):
 tools=[b(0,C,47,28,30,5.2),b(0,C,44,14,2,12)]
 tools.extend(c(0,C+i,44,14,12) for i in S)
 for i,j in itertools.product(S,S):
  tools.append(cq.Workplane().center(i*7.75,C+j*7.75).slot2D(4.5,2.5,90).extrude(10).translate((0,0,40)).val())
 return cut(a,c(0,0,45,SEAT,10),*tools)
# floor at 44.4
def mount(a):return turn(to(a,0,0,-42),Y,90).translate((25,-35,P))
deck=drive(b(0,13,44.5,80,88,5,10))
deck=cut(deck,*[c(x,y,45,3.5,10) for x,y in A],*[c(x,y,45,2.6,10) for x,y in B],b(-32,9,44,8,16,10,3))
add('03_yaw_deck',deck)
def mech(fn,name,g):
 def put(s,a,col='metal',group=g):ref(name+s,fn(a),col,group)
 put('motor',union(b(0,C,28.5,20,20,27),c(0,C,47,4,10)),'ink')
 put('bearing',cut(c(0,0,44.5,16,5),c(0,0,44,5,8)))
 # Axial mockups. Hub toward motor, output hub away from plate
 for y,d,hole,label in [(0,42,5,'60T'),(C,16,4,'20T')]:
  shell=union(c(0,y,55,d,9),c(0,y,62.5 if not y else 47.75,20 if not y else 12,6 if not y else 5.5))
  put(label,cut(shell,c(0,y,55,hole,30)),'brass',g+1 if not y else g)
 # GT2 pitch line and tangencies, belt envelope outside pulley flanges omitted
mech(lambda x:x,'Y_',0)
mech(mount,'P_',1)
def ann(x,y,z,d,h,a=Z):return cut(c(x,y,z,d,h,a),c(x,y,z,5,h+1,a))
ref('Y_upper625',ann(0,0,71.5,16,5))
ref('Y_shaft',c(0,0,66,5,74),'metal',1)
for z in [39,77]:ref('Y_lock'+str(z),ann(0,0,z,10,6),'metal',1)
# Yaw pinch and stop tongue. M3 from negative X, pilot right jaw.
hub=union(b(0,0,94,50,36,24),b(0,26,86,38,22,8,3))
hub=cut(hub,c(0,0,94,GRIP,30),b(0,-10,94,1.4,20,30),b(0,31,86,25,7,12,2),c(-18,-10,89,7,20,X),c(-4,-10,89,3.5,10,X),c(6,-10,89,2.6,14,X))
for i,j in itertools.product(S,S):hub=cut(hub,c(20*i,10*j,101,2.6,16,X))
add('10_yaw_clamp',hub,'ink',1)
ref('yaw_limit_pin',c(0,32,81,3,14))
for i in S:
 a=union(b(i*27.5,0,135,5,36,80,5,'X'),b(i*27.5,-17,185,5,74,54,5,'X'))
 a=cut(a,*[c(27.5*i,j*10,101,3.5,10,X) for j in S])
 if i>0:
  a=mount(drive(to(turn(to(a,-25,35,-P),Y,-90),0,0,42)))
 else:a=cut(a,c(-27.5,-35,P,SEAT,10,X),c(-27.5,-35,205,2.6,10,X),b(-27.5,0,132,10,16,18,4,'X'))
 add('11_motor_cheek' if i>0 else '12_idler_cheek',a,'ink',1,'X' if i>0 else '-X')
ref('P_left625',ann(-27.5,-35,P,16,5,X),'metal',1)
ref('P_shaft',c(0,-35,P,5,100,X),'metal',2)
ref('P_left_lock',ann(-33,-35,P,10,6,X),'metal',2)
ref('P_inner_lock',ann(22,-35,P,10,6,X),'metal',2)
ref('pitch_limit_pin',c(-19.5,-35,205,3,11,X),'metal',1)
# Pitch hub. Slit faces forward, two vertical clamp screws entered from below.
head= b(0,0,198.8,34,28,47.6)
head=cut(head,c(0,0,P,GRIP,40,X),b(0,-8,P,40,16,1.4),
 b(-14,0,205,12,16,7,2,'X'),*[c(i*9,-8,180,3.5,12) for i in S],*[c(i*9,-8,191,2.6,13) for i in S],*[c(i*10,6,218,2.6,14) for i in S])
add('20_pitch_clamp',to(head,0,-35,0),'ink',2,'-Z')
# Belt outside envelope between tangent points, trimmed at flange envelopes
for i in S:
 t=math.asin((60-20)/(pi*C))
 p1=np.array([i*cos(t),sin(t)])*60/pi
 p2=np.array([i*cos(t),sin(t)])*20/pi+[0,C]
 path=to(turn(b(0,0,55,1.6,float(np.linalg.norm(p2-p1)),6),Z,i*math.degrees(t)),*((p1+p2)/2),0)
 path=cut(path,c(0,0,55,42.1,20),c(0,C,55,16.1,20))
 ref('Y_belt'+str(i),path,'ink')
 ref('P_belt'+str(i),mount(path),'ink',1)

# crown bridge and paired fasteners
bridge=cut(b(0,-29,225.1,39,19,5,4),*[c(i*10,-29,225,3.6,11) for i in S])
add('21_head_bridge',bridge,'slate' if False else 'ink',2)
for i in S:
 ref('Crown_M3_'+str(i),union(c(i*10,-29,221.6,2.5,12),c(i*10,-29,229,5.6,2.8)),'metal',2)
for j,(x,y) in enumerate(A+B):
 top=47 if j<4 else 57
 ref('Deck_M3_'+str(j),union(c(x,y,top-6,2.5,12),c(x,y,top+1.4,5.5,2.8)))
for i in S:
 for j in S:
  ref('Cheek_M3_'+str(i)+str(j),union(c(24*i,10*j,101,2.5,12,X),c(31.4*i,10*j,101,5.5,2.8,X)),'metal',1)
  ref('Motor_Y_M2_'+str(i)+str(j),c(i*7.75,C+j*7.75,45.3,3.7,1.8))
  ref('Motor_P_M2_'+str(i)+str(j),mount(c(i*7.75,C+j*7.75,45.3,3.7,1.8)),'metal',1)
# board packages, mounting bed above cable ties
ref('Controller',b(0,-15,15,54,24,13,1),'green')
for i in range(2):
 ref('Driver_'+str(i),b(42*i-21,12,16.5,17,22,18,1),'blue')
 ref('Sink_'+str(i),b(42*i-21,12,28,10,12,5),'metal')
ref('USB_power',b(0,65,13,24,28,11,1),'green')
ref('Port',b(0,86,13,12,14,6,1))
ref('Switch',b(0,-44,86,21,11,8),'ink')
ref('Speaker',ann(0,0,0,40,10).rotate((0,0,0),X,90).translate((0,-44,58)),'ink')
for i in S:
 ref('Display_'+str(i),c(i*30,-77,194,22,7,Y),'green',2)
ref('Heat_spreader',turn(b(0,0,0,46,18,1.6),X,-52).translate((0,-86,134)),'metal',2)
assy.export('../Drive.step')
import json
data=[]
for n,(a,g) in parts.items():
 v,f=a.tessellate(.05,.18)
 m=trimesh.Trimesh([p.toTuple() for p in v],f)
 if not m.is_volume:print('mesh check',n)
 data.append([n,list(assy.objects[n].color.toTuple())[:3],g,m.vertices.tolist(),m.faces.tolist()])
json.dump(data,open('core.json','w'))
print('Core',len(data),len(cq.importers.importStep('../Drive.step').solids().vals()))
