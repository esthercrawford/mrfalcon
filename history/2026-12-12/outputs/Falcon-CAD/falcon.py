"""Mr Falcon bench layout. Run from this directory with cadquery 2.8 and trimesh."""
import math
import cadquery as cq
import trimesh

# All lengths in mm. Centers derived from the open belt pitch path.
r, R = 20/math.pi, 60/math.pi
def belt(c):
    angle=math.asin((R-r)/c)
    return 2*math.sqrt(c*c-(R-r)**2)+math.pi*(R+r)+2*angle*(R-r)

lo,hi=30,50
for step in range(50):
    mid=(lo+hi)/2
    if belt(mid)>160:
        hi=mid
    else:
        lo=mid
center=(lo+hi)/2
print('Nominal centers',center,'pitch length',belt(center))
def box(x,y,z,a,b,c):
    return cq.Workplane('XY').box(a,b,c).translate((x,y,z))
def cyl(x,y,z,d,h):
    return cq.Workplane('XY').circle(d/2).extrude(h).translate((x,y,z))
def print_part(s,name):
    assert s.val().isValid()
    cq.exporters.export(s,name+'.step')
    cq.exporters.export(s,name+'.stl',tolerance=.02,angularTolerance=.08)
    mesh=trimesh.load(name+'.stl')
    assert mesh.is_watertight and mesh.is_volume and len(mesh.split())==1
    print(name,mesh.extents.round(2),round(mesh.volume), 'mm3')
# Flat bench plate. Through-slots allow 1 mm each way. Bearing seat opens up.
plate=box(18,0,2.5,84,42,5).edges('|Z').fillet(4)
plate=plate.cut(box(0,0,5,28,30,5.2))
plate=plate.cut(cyl(0,0,-1,14,8).union(box(0,0,3,2,14,8)))
for x in (-1,1):
    plate=plate.cut(cyl(x,0,-1,14,8))
for x in (-7.75,7.75):
    for y in (-7.75,7.75):
        slot=cq.Workplane('XY').center(x,y).slot2D(4.5,2.5).extrude(7)
        plate=plate.cut(slot)
for x in (-19,55):
    for y in (-16,16):
        plate=plate.cut(cyl(x,y,-1,3.5,7))
plate=plate.cut(cyl(center,0,-1,16.2,7))
print_part(plate,'01-drive-plate')
strip=box(0,0,2.5,72,26,5).edges('|Z').fillet(2)
for x,d in zip((-24,0,24),(16.05,16.2,16.35)):
    strip=strip.cut(cyl(x,0,-1,d,7))
strip=strip.cut(cyl(-36,0,-1,4,7))
print_part(strip,'00-bearing-gauge')
# Nominal single-axis package envelopes. Axes are local Z and horizontal X.
assembly=cq.Assembly()
def item(part,name,color):
    assembly.add(part,name=name,color=cq.Color(color))
item(plate,'Drive plate','slategray')
motor=box(0,0,-13.5,20,20,27).union(cyl(0,0,0,4,10))
bearing=cyl(center,0,0,16,5).cut(cyl(center,0,-1,5,7))
shaft=cyl(center,0,-32,5,60)
item(motor,'20 mm motor','gray')
item(bearing,'625 bearing','gray')
item(shaft,'Output stock','gray')
# The following cylinders represent pitch surfaces only.
for x,d,bore,name in [(0,2*r,4,'20T'),(center,2*R,5,'60T')]:
    item(cyl(x,0,10,d,6).cut(cyl(x,0,9,bore,8)),name+' pitch reference','orange')
assembly.export('02-bench-layout.step')
# Lower bound on pulley engagement with unmodified plate.
print('Min shaft available past motor recess floor',9.5-2.4)
print('Mount slot to opening nominal web', math.hypot(7.75-2,7.75)-7-1.25)
# Front face down. Pocket is open on top. Separate bridge to test rear hole pitch.
mask=box(0,0,2.4,64,32,4.8).edges('|Z').fillet(6)
mask=mask.cut(box(0,0,4,52,21,5.2).edges('|Z').fillet(3))
bridge=box(0,0,1.2,60,14,2.4).edges('|Z').fillet(3)
for sign in (-1,1):
    mask=mask.cut(cyl(sign*15.5,0,-1,18.8,8))
    bridge=bridge.cut(cyl(sign*20.5,0,-1,2.6,6))
bridge=bridge.cut(box(0,0,2,30,9,6))
print_part(mask,'03-eye-mask')
print_part(bridge,'04-hole-pitch-gauge')
print('Small pulley wrap teeth',20*(math.pi-2*math.asin((R-r)/center))/(2*math.pi))
print('Belt length limits',belt(center-1),belt(center+1))
# Companion bearing support for clamp fixture. Use independent bench clamps.
support=box(center,0,2.5,36,42,5).edges('|Z').fillet(4).cut(cyl(center,0,-1,16.2,7))
for sign in [-1,1]:
    support=support.cut(cyl(center,16*sign,-1,3.5,7))
print_part(support,'05-outboard-support')
# Separate styling volumes, front is negative Y. These deliberately overlap.
dog=cq.Assembly(name='Falcon proportions')
bone=(.94,.90,.81)
sand=(.72,.62,.50)
taupe=(.48,.39,.34)
black=(.08,.065,.06)
blue=(.13,.31,.64)
moving=[]
def add(shape,name,rgb):
    assert shape.isValid(), name
    dog.add(shape,name=name,color=cq.Color(*rgb))
def oval(name,pos,radii,color,mobile=False):
    x,y,z=pos
    a,b,c=radii
    shape=cq.Workplane('XY').sphere(1).val().transformGeometry(cq.Matrix([[a,0,0,x],[0,b,0,y],[0,0,c,z]]))
    add(shape,name,color)
    if mobile: moving.append((name,y,z,b,c))
add(box(0,0,5,150,165,10).edges('|Z').fillet(44).edges('>Z').fillet(3).val(),'Plinth',sand)
oval('Chest',(0,7,61),(51,55,55),bone)
oval('Tail',(37,55,39),(18,22,29),sand)
add(cyl(0,0,102,82,14).edges().fillet(3).val(),'Collar',blue)
oval('Tag',(0,-44,95),(12,5,12),(.44,.19,.35))
add(cyl(0,0,116,43,47).val(),'Neck keepout',taupe)
oval('Crown',(0,0,179),(64,51,48),bone,True)
for s,label in [(-1,'L'),(1,'R')]:
    oval('Haunch '+label,(s*44,21,36),(25,41,28),bone)
    oval('Leg '+label,(s*24,-28,41),(17,18,32),bone)
    oval('Paw '+label,(s*24,-46,21),(21,26,13),bone)
    oval('Ear '+label,(s*61,-3,175),(21,34,36),taupe,True)
    oval('Brow '+label,(s*17,-45,187),(17,7,16),sand,True)
    oval('Eye '+label,(s*15.5,-52,185),(9,3,9),black,True)
    oval('Catchlight '+label,(s*15.5-2,-54.8,188),(1.7,.5,1.7),(.99,.98,.96),True)
    oval('Cheek '+label,(s*10,-50,162),(19,16,14),bone,True)
    oval('Tuft '+label,(s*7,-9,222),(11,15,8-s*3),bone,True)
oval('Nose',(0,-65,169),(11,6,8),black,True)
tray=box(0,0,0,48,24.89,1.59).rotate((0,0,0),(1,0,0),-66).translate((0,-56,147))
add(tray.val(),'Aluminum tray envelope',(.85,.83,.8))
moving.append(('Tray bounding box',-56,147,6,12))
dog.export('06-Falcon-form.step')
# Exact vertical support for ellipsoids, conservative box for tray. Yaw leaves Z invariant.
bounds=[]
for i in range(-100,151):
    t=math.radians(i/10)
    for name,y,z,b,c in moving:
        u,v=math.sin(t),math.cos(t)
        ext=abs(b*u)+abs(c*v) if name.startswith('Tray') else math.hypot(b*u,c*v)
        bounds.append((179+y*u+(z-179)*v-ext-116,name,i/10))
print('Lowest moving envelope gap above body plane mm, part, degrees down',min(bounds))
assert min(bounds)[0]>2
print('Reimported form solids',len(cq.importers.importStep('06-Falcon-form.step').solids().vals()))
# A rolling edge, a cheek-sized dome and thin tabs for light leak tests.
tile=box(0,0,1.2,42,26,2.4)
tile=tile.union(cyl(-7,0,1,18,6).edges('>Z').fillet(4))
for j,h in enumerate([.8,1.2,1.6]):
    tile=tile.union(box(25,8*(1-j),h/2,14,6,h))
print_part(tile,'07-finish-sample')
