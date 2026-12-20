import cadquery as cq
from pathlib import Path
d=Path('work/route')
def shape(n):return cq.Shape.importBrep(str(d/('v%d.brep'%n)))
h=shape(686);plates=cq.Compound.makeCompound([shape(161),shape(195)])
def gap(a):return h.rotate((0,-35,185),(1,-35,185),a).distance(plates)
for t in [12,13.74,14,15,16,17,18]:print(t,gap(t),flush=True)
a,b=17,18
for i in range(7):
 t=(a+b)/2
 if gap(t)<.00001:b=t
 else:a=t
print(a,b,flush=True)
