from layout import *
import sexpdata
t,via,bad=json.load(open('routed.json'));assert not bad
N={n:i+1 for i,n in enumerate(nets)}
F=open(f'Falcon-{name}-A2.kicad_pcb','w')
def line(s):print(s,file=F)
line('''(kicad_pcb (version 20221018) (generator falcon)
(general (thickness 1.6)) (paper "A4")
(layers (0 "F.Cu" signal) (31 "B.Cu" signal) (36 "B.SilkS" user "b.silkscreen") (37 "F.SilkS" user "f.silkscreen") (38 "B.Mask" user "b.mask") (39 "F.Mask" user "f.mask") (44 "Edge.Cuts" user) (47 "F.CrtYd" user) (49 "F.Fab" user))
(setup (pad_to_mask_clearance 0.04))
(net 0 "")''')
for n,i in N.items():line(f'(net {i} "/{n}")')
import re
nc={}
for v,ref,pin in re.findall(r'name "((?:unconnected-[(])([A-Z0-9]+)-[^"]*-Pad([0-9]+)[)])"',Path("circuit.net").read_text()):
 idx=len(N)+1+len(nc);nc[ref,int(pin)]=f'(net {idx} "{v}")';line(nc[ref,int(pin)])
def pt(x,y):return f'{90+x:.5f} {65+y:.5f}'
def font(s):return f'(effects (font (size {s} {s}) (thickness 0.13))))'
for r,desc in bom.items():
 P=[p for p in pads if p[0]==r]
 X,Y=P[0][2:4]
 attr="attr through_hole board_only" if r.startswith("H") else "attr through_hole"
 line(f'(footprint "Falcon:{r}" (layer "F.Cu") (at {pt(X,Y)}) ({attr})')
 x0,y0,x1,y1,h=boxes[r]
 line(f'(fp_rect (start {x0-X-.1:.5f} {y0-Y-.1:.5f}) (end {x1-X+.1:.5f} {y1-Y+.1:.5f}) (layer "F.CrtYd") (width 0.05) (fill none))')
 line(f'(fp_text reference "{r}" (at 0 -1.6) (layer "F.Fab") '+font(.8))
 line(f'(fp_text value "{desc}" (at 0 0) (layer "F.Fab") hide '+font(.75))
 for _,i,x,y,n,h,d in P:
  if r.startswith('H'):
   line(f'(pad "" np_thru_hole circle (at 0 0) (size {h} {h}) (drill {h}) (layers "*.Cu" "*.Mask"))')
   continue
  if i==1 and d<1.9:line('(fp_circle (center 0 0) (end 1.04 0) (layer "F.SilkS") (width 0.13) (fill none))')
  net=f'(net {N[n]} "/{n}")' if n!='-' else nc[r,i]
  line(f'(pad "{i}" thru_hole {"rect" if i==1 and d>=1.9 else "circle"} (at {x-X:.5f} {y-Y:.5f}) (size {d} {d}) (drill {h}) (layers "*.Cu" "*.Mask") {net})')
 line(')')
for n,w,L in t:
 for a,b in zip(L,L[1:]):
  if a[2]!=b[2]:continue
  s='FB'[a[2]]
  line(f'(segment (start {pt(*a[:2])}) (end {pt(*b[:2])}) (width {w}) (layer "{s}.Cu") (net {N[n]}))')
for n,x,y in via:line(f'(via (at {pt(x,y)}) (size 0.7) (drill 0.3) (layers "F.Cu" "B.Cu") (net {N[n]}))')
line(f'(gr_rect (start 90 65) (end {90+width} {65+height}) (layer "Edge.Cuts") (width 0.05) (fill none))')
tags=[(10,14,'A2 POD'),(12,24,'TX END'),(15,85,'J1 SENSE'),(51,85,'J2'),(106,89,'J3'),(97,9,'J4 DC'),(78,17,'COIL 5V'),(105,57,'REVIEW')]
if name!="pod":tags=[(13,1.4,'A2 CTRL'),(39,16,'PITCH'),(39,44,'YAW'),(16,48,'EYES'),(18,43,'I2S'),(23,54.8,'USB'),(41.25,1,'+'),(41.25,29,'+')] if name=='control' else [(20,4,'A2 POWER'),(25,18,'3V3'),(10,18,'AMP'),(40,18,'5V'),(29,35,'LIGHT')]
for x,y,txt in tags:
 line(f'(gr_text "{txt}" (at {pt(x,y)}) (layer "F.SilkS") '+font(.85))
for layer in 'FB':
 line(f'(zone (net {N["GND"]}) (net_name "/GND") (layer "{layer}.Cu") (hatch edge 0.5) (connect_pads yes (clearance 0.22)) (min_thickness 0.2) (fill yes (thermal_gap 0.25) (thermal_bridge_width 0.35)) (polygon (pts (xy 90.55 65.55) (xy {89.45+width} 65.55) (xy {89.45+width} {64.45+height}) (xy 90.55 {64.45+height}))))')
line(')');F.close()
doc=sexpdata.loads(open(F.name).read());print(len(doc),'KiCad entries')
import re
lib=Path('Falcon.pretty');lib.mkdir(exist_ok=True)
for r in bom:
 q=open(F.name).read().split('(footprint "Falcon:'+r+'"')[1].split('\n)')[0]
 q=re.sub(r' \(net [0-9]+ "[^"]*"\)','',q)
 q=re.sub(r' \(at [^)]*\)','',q,count=1)
 (lib/(r+'.kicad_mod')).write_text('(footprint "'+r+'" (version 20221018) (generator falcon)'+q+'\n)')
Path('fp-lib-table').write_text('(fp_lib_table (version 7) (lib (name "Falcon")(type "KiCad")(uri "${KIPRJMOD}/Falcon.pretty")(options "")(descr "Falcon A1")))') 
