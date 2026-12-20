import cadquery as cq,trimesh as tr
def box(x,y,z,w,d,h,r=0):
 a=cq.Workplane('XY').box(w,d,h)
 if r:a=a.edges('|Z').fillet(r)
 return a.translate((x,y,z))
def rod(x,y,z,d,h):return cq.Workplane('XY').circle(d/2).extrude(h).translate((x,y,z-h/2))
a=box(0,3.75,4,56,53.5,8,3).cut(rod(0,0,8,38.9,8)).cut(box(0,19,8,26,16,8)).cut(rod(0,0,4,35,5)).cut(rod(2.24,0,2,21.6,8))
b=box(0,-31,1.5,52,7,3,2.5).cut(box(0,-31,3,33,10,2.6))
for x in [-22.7,22.7]:
 a=a.cut(rod(x,0,5.4,2.6,6.6))
 b=b.cut(rod(x,-31,2,3.5,8))
for n,o in [('Eye-seat',a),('Eye-strap',b)]:
 print(n,o.val().Volume());p='outputs/Falcon-Prep/checks/'+n+'.stl'
 cq.exporters.export(o,p,tolerance=.01,angularTolerance=.05)
 m=tr.load(p);assert m.is_volume and len(m.split())==1 and abs(m.volume-o.val().Volume())<1
 print(m.volume,m.bounds)
