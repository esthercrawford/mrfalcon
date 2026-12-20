"""Mr Falcon B. mm, global Z up, looking toward -Y. Coordinates in assembly frame."""
import cadquery as cq, math, trimesh, csv, os, itertools, numpy as np
from math import sin,cos,radians,pi
V=cq.Vector
C=37.83678151 # 160-2GT-6, 20/60
SEAT=16.20
GRIP=5.05
P=174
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
assy=cq.Assembly(name='Falcon B')
parts={}
rows=[]
def add(n,a,col='ink',g=0,ori='Z'):
 a=a.clean()
 assert a.isValid() and len(a.Solids())==1,n
 rgb=tuple(int(colors[col][i:i+2],16)/255 for i in (0,2,4))
 assy.add(a,name=n,color=cq.Color(*rgb,srgb=True))
 parts[n]=(a,g)
 if ori:
  ax,deg={'Z':(X,0),'-Z':(X,180),'X':(Y,-90),'-X':(Y,90),'Y':(X,90),'-Y':(X,-90)}[ori]
  p=turn(a,ax,deg)
  bb=p.BoundingBox()
  p=to(p,-bb.xmin,-bb.ymin,-bb.zmin)
  path='STL/'+n+'.stl'
  p.exportStl(path,.025,.10,relative=False)
  m=trimesh.load(path)
  print(n,round(a.Volume()/1000,2),m.is_volume,flush=True)
  assert m.is_volume and len(m.split())==1,n
  rows.append([n,['base','yaw','head'][g],col,ori,*m.extents.round(2),round(a.Volume()/1000,2)])
def ref(n,a,col='metal',g=0):add('REF_'+n,a,col,g,None)
# Lower electronics tub, strain relief slots and cable escape
A=[(i*38,j*38) for i in S for j in S]
B=[(i*54,j*21) for i in S for j in S]
base=cut(c(0,0,21,144,42),c(0,0,25,138,44))
base=union(base,*[c(x,y,22,12,40) for x,y in A])
base=cut(base,*[c(x,y,36,2.6,16) for x,y in A],b(0,71,18,19,14,12,3,'Y'))
# cable ties, rear and two side rails
base=cut(base,*[b(x,y,1.5,3,8,8) for x in [-55,-30,30,55] for y in [-22,0,22]],*[b(i*8,55,2,3,7,8) for i in S])
# speaker grille under chest, facing down
base=cut(base,*[c(x,y-39,2,3,8) for x in range(-15,16,5) for y in range(-15,16,5) if x*x+y*y<260],*[b(i*23,-39,2,3,7,8) for i in S])
# tag plunger and switch wire
base=cut(base,c(0,-70,29,8.6,16,Y))
base=union(base,*[c(i*16,-53,13,8,20) for i in S])
base=cut(base,*[c(i*16,-53,20,2.6,12) for i in S])
shelf=cut(b(0,-51,24.5,40,18,3,3),*[c(i*16,-53,24,3.5,8) for i in S],*[b(i*8,-51,24,3,9,8) for i in S])
add('08_switch_shelf',shelf)
ref('speaker_space',c(0,-33,13,40,20),'ink')
add('01_tub',base,'ivory')
# ring on lid, tapped posts, yaw stop screw and harness port
lid=cut(c(0,0,60.5,144,27),c(0,0,57,138,24))
lid=union(lid,*[c(x,y,59,12,24) for x,y in B])
lid=cut(lid,c(0,0,71,SEAT,12),*[c(x,y,60,3.5,31) for x,y in B],*[c(x,y,67,7,20) for x,y in B],c(0,32,71,2.6,10),b(-40,0,71,13,24,12,5))
add('02_collar_lid',lid,'blue',0,'-Z')
# motor opening, slots along local Y
def drive(a):
 tools=[b(0,C,47,28,30,5.2),b(0,C,44,14,2,12)]
 tools.extend(c(0,C+i,44,14,12) for i in S)
 for i,j in itertools.product(S,S):
  tools.append(cq.Workplane().center(i*7.75,C+j*7.75).slot2D(4.5,2.5,90).extrude(10).translate((0,0,40)).val())
 return cut(a,c(0,0,45,SEAT,10),*tools)
# floor at 44.4
def mount(a):return turn(turn(to(a,0,0,-42),X,-90),Z,-90).translate((25,0,P))
# local z->X, y->-Z, x->-Y
deck=drive(c(0,0,44.5,144,5))
deck=cut(deck,*[c(x,y,45,3.5,10) for x,y in A],*[c(x,y,45,2.6,10) for x,y in B],b(-40,0,44,13,24,10,5),b(0,-41,44,42,22,10,5))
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
 a=b(i*27.5,0,147,5,38,104,4,'X')
 a=cut(a,c(i*27.5,0,P,SEAT,10,X),*[c(i*27.5,j*10,101,3.5,10,X) for j in S])
 if i>0:
  # transform cutters using a plate machined before rotation
  a=mount(drive(b(0,27,44.5,38,104,5,4)))
  a=cut(a,*[c(27.5,j*10,101,3.5,10,X) for j in S])
 else:a=cut(a,c(-27.5,0,194,2.6,10,X),b(-27.5,0,132,10,16,18,4,'X'))
 add('11_motor_cheek' if i>0 else '12_idler_cheek',a,'ink',1,'X' if i>0 else '-X')
ref('P_left625',ann(-27.5,0,P,16,5,X),'metal',1)
ref('P_shaft',c(0,0,P,5,100,X),'metal',2)
ref('P_left_lock',ann(-33,0,P,10,6,X),'metal',2)
ref('P_inner_lock',ann(22,0,P,10,6,X),'metal',2)
ref('pitch_limit_pin',c(-19.5,0,194,3,11,X),'metal',1)
# Pitch hub. Slit faces forward, two vertical clamp screws entered from below.
head= b(0,0,187.8,34,28,47.6)
head=cut(head,c(0,0,P,GRIP,40,X),b(0,-8,P,40,16,1.4),
 b(-14,0,194,12,16,7,2,'X'),*[c(i*9,-8,169,3.5,12) for i in S],*[c(i*9,-8,180,2.6,13) for i in S],*[c(i*10,6,207,2.6,14) for i in S])
add('20_pitch_clamp',head,'ink',2,'-Z')
# inverted shell, open underside
def bell(w,d,h,r,t):
 return cq.Workplane(obj=b(0,0,t-h/2,w,d,h,r)).edges('>Z').fillet(r-4.8).val()
shell=cut(bell(128,104,83,21,214),bell(124,100,86,19,211.6),*[c(i*10,6,213,3.6,10) for i in S],
 *[c(i*E,-51,186,18.8,12,Y) for i in S],*[c(i*29,-51,186,2.6,12,Y) for i in S],
 *[c(i*18,-51,148,3.5,10,Y) for i in S],b(0,-51,148,10,12,6,2,'Y'))
# ear fasteners
shell=cut(shell,*[c(i*16,51,172,3.5,10,Y) for i in S],*[c(i*63,j*10,172,3.5,12,X) for i,j in itertools.product(S,S)])
add('21_hood',shell,'ivory',2,'-Z')
# screen, mounting bar at rear with pads at the outside, plug window
ref('LCD_pair',b(0,-47,186,51,6,20,8,'Y'),'ink',2)
bar=union(b(0,-42.8,186,64,2.4,18,3,'Y'),*[b(i*29,-46.5,186,6,7,15) for i in S])
bar=cut(bar,b(0,-43,186,32,10,12,2,'Y'),*[c(i*x,-46,186,d,14,Y) for i in S for x,d in [(20.5,2.6),(29,1.75)]])
add('22_eye_bridge',bar,'ink',2,'-Y')
# front button, retaining ring, switch fitting pad
tag=union(c(0,-76,29,23,4,Y),c(0,-68,29,8,14,Y))
add('04_tag',tag,'berry',0,'Y')
add('05_button_keeper',cut(c(0,-67,29,14,3,Y),c(0,-67,29,8.25,6,Y)),'ink',0,'Y')
# lamp wedge. slope runs towards desk. Face 25.3 long.
def prism(points,w):
 return cq.Workplane('YZ').polyline(points).close().extrude(w/2,both=True).val()
wedge=prism([(-52,133),(-52,159),(-70,159),(-70,156),(-59,133)],52)
wedge=cut(wedge,*[c(i*18,-55,148,2.6,12,Y) for i in S],c(0,-61,148,5,26,Y),b(0,-66,154,6,14,13))
add('23_light_shoe',wedge,'ink',2,'-Y')
alpha=-math.degrees(math.atan2(23,11))
def panel(z,w,d,h):
 return to(turn(b(0,0,z,w,d,h),X,alpha),0,-64.5,144.5)
ref('Al_48x24.89',panel(-.795,48,24.89,1.59),'metal',2)
ref('COB_zone',panel(-2.6,42,10,2),'led',2)
# cosmetic mouldings use clipped rounded solids
for i,k in zip(S,['L','R']):
 ear=cq.Workplane(obj=b(i*73,0,168,18,54,65,24,'X')).edges('>X' if i>0 else '<X').fillet(12).val()
 ear=cut(ear,*[c(i*66,j*10,172,2.6,12,X) for j in S])
 ear=cut(ear,b(i*62,0,168,26,38,50,16,'X').cut(*[c(i*69,j*10,172,11,30,X) for j in S]))
 add('24_drop_'+k,ear,'ear',2,'X' if i>0 else '-X')
 paw=cq.Workplane(obj=b(i*41,-78,15,50,46,30,20)).edges('>Z').fillet(14).val()
 paw=cut(paw,c(0,0,20,144.6,60),b(0,-75,-5,200,100,10))
 add('06_paw_'+k,paw,'ivory')
 haunch=cq.Workplane(obj=b(i*68,9,23,40,74,46,19)).edges('>Z').fillet(17).val()
 haunch=cut(haunch,c(0,0,20,144.6,90),b(0,0,-5,200,200,10))
 add('07_leg_'+k,haunch,'ivory')
# muzzle and nose
muzzle=cq.Workplane(obj=b(0,-59,168,54,14,17,8,'Y')).edges('<Y').fillet(6).val()
add('25_muzzle',muzzle,'ivory',2,'-Y')
nose=cq.Workplane(obj=b(0,-70,171,18,8,11,5,'Y')).edges('<Y').fillet(4).val()
add('26_nose',nose,'brown',2,'-Y')
tuft=cq.Workplane(obj=b(0,-14,218,26,27,8,11)).edges('>Z').fillet(6).val()
add('27_tuft',tuft,'ivory',2)
# Belt outside envelope between tangent points, trimmed at flange envelopes
for i in S:
 t=math.asin((60-20)/(pi*C))
 p1=np.array([i*cos(t),sin(t)])*60/pi
 p2=np.array([i*cos(t),sin(t)])*20/pi+[0,C]
 path=to(turn(b(0,0,55,1.6,float(np.linalg.norm(p2-p1)),6),Z,i*math.degrees(t)),*((p1+p2)/2),0)
 path=cut(path,c(0,0,55,42.1,20),c(0,C,55,16.1,20))
 ref('Y_belt'+str(i),path,'ink')
 ref('P_belt'+str(i),mount(path),'ink',1)
assy.export('Falcon-B.step')
with open('print.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['piece','motion','finish','up','X','Y','Z','CAD cm3'])
 w.writerows(rows)
print('Reimport solids',len(cq.importers.importStep('Falcon-B.step').solids().vals()),len(parts))
def check(a,b):
 u,v=a.BoundingBox(),b.BoundingBox()
 if any(getattr(u,k+'max')<getattr(v,k+'min')+.0001 or getattr(v,k+'max')<getattr(u,k+'min')+.0001 for k in 'xyz'):return 0
 return a.intersect(b).Volume()
for (n,(a,g)),(m,(q,h)) in itertools.combinations(parts.items(),2):
 v=check(a,q)
 if v>.001:print('CLASH',n,m,round(v,3))
print('neutral checked',len(parts)*(len(parts)-1)//2)
# Check cross-group pairs in each distinct local frame.
for angle in [-10,-5,5,10,15]:
 count=0
 for n,(a,g) in parts.items():
  if g!=2:continue
  q=turn(a,X,angle,(0,0,P))
  for m,(t,h) in parts.items():
   if h!=1:continue
   v=check(q,t)
   count+=1
   if v>.001:print('CLASH pitch',angle,n,m,round(v,4))
 print('pitch',angle,count)
for angle in [-15,-7.5,7.5,15]:
 count=0
 for n,(a,g) in parts.items():
  if g!=1:continue
  q=turn(a,Z,angle)
  for m,(t,h) in parts.items():
   if h!=0:continue
   v=check(q,t)
   count+=1
   if v>.001:print('CLASH yaw',angle,n,m,round(v,4))
 print('yaw',angle,count)
for angle in [-10,0,15]:
 print('lowest head Z',angle,min(turn(a,X,angle,(0,0,P)).BoundingBox().zmin for n,(a,g) in parts.items() if g==2))
print('max fixed Z',max(a.BoundingBox().zmax for n,(a,g) in parts.items() if g==0))
