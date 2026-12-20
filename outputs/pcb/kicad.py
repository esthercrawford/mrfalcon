from layout import *
import sexpdata
t,via,bad=json.load(open('routed.json'));assert not bad
N={n:i+1 for i,n in enumerate(nets)}
F=open('Falcon-A0.kicad_pcb','w')
def line(s):print(s,file=F)
line('''(kicad_pcb (version 20221018) (generator falcon)
(general (thickness 1.6)) (paper "A4")
(layers (0 "F.Cu" signal) (31 "B.Cu" signal) (36 "B.SilkS" user "b.silkscreen") (37 "F.SilkS" user "f.silkscreen") (38 "B.Mask" user "b.mask") (39 "F.Mask" user "f.mask") (44 "Edge.Cuts" user) (49 "F.Fab" user))
(setup (pad_to_mask_clearance 0.04))
(net 0 "")''')
for n,i in N.items():line(f'(net {i} "{n}")')
def pt(x,y):return f'{90+x:.5f} {65+y:.5f}'
def font(s):return f'(effects (font (size {s} {s}) (thickness 0.13))))'
for r,desc in bom.items():
 P=[p for p in pads if p[0]==r]
 X,Y=P[0][2:4]
 line(f'(footprint "Falcon:{r}" (layer "F.Cu") (at {pt(X,Y)}) (attr through_hole)')
 a,b=(1.6,1.25) if r.startswith('J') else (0,-1.55)
 if r=='J2':a=-1.6
 if r in ('J4','J6'):a=-1.65
 if r in ['M1','M2','P1']:a,b=0,-2
 if r.startswith('C'):a,b=0,-1.68
 if r in ['R1','LK2']:a,b=0,-1.42
 line(f'(fp_text reference "{r}" (at {a} {b}) (layer "F.SilkS") '+font(.72))
 line(f'(fp_text value "{desc}" (at 0 0) (layer "F.Fab") hide '+font(.75))
 for _,i,x,y,n,h,d in P:
  net=f'(net {N[n]} "{n}")' if n!='-' else ''
  line(f'(pad "{i}" thru_hole circle (at {x-X:.5f} {y-Y:.5f}) (size {d} {d}) (drill {h}) (layers "*.Cu" "*.Mask") {net})')
 line(')')
for n,w,L in t:
 for a,b in zip(L,L[1:]):
  if a[2]!=b[2]:continue
  s='FB'[a[2]]
  line(f'(segment (start {pt(*a[:2])}) (end {pt(*b[:2])}) (width {w}) (layer "{s}.Cu") (net {N[n]}))')
for n,x,y in via:line(f'(via (at {pt(x,y)}) (size 0.7) (drill 0.3) (layers "F.Cu" "B.Cu") (net {N[n]}))')
line('(gr_rect (start 90 65) (end 144 122) (layer "Edge.Cuts") (width 0.05) (fill none))')
for x,y,txt in [(13,4,'FALCON  A0'),(38.8,14,'PITCH'),(38.8,42,'YAW'),(16,48,'EYES'),(15,36,'I2S'),(15,16,'WIFI'),(17,54.8,'USB END')]:
 line(f'(gr_text "{txt}" (at {pt(x,y)}) (layer "F.SilkS") '+font(.9))
for layer in 'FB':
 line(f'(zone (net {N["GND"]}) (net_name "GND") (layer "{layer}.Cu") (hatch edge 0.5) (connect_pads (clearance 0.22)) (min_thickness 0.2) (fill yes (thermal_gap 0.25) (thermal_bridge_width 0.35)) (polygon (pts (xy 90.55 65.55) (xy 143.45 65.55) (xy 143.45 121.45) (xy 90.55 121.45))))')
line(')');F.close()
doc=sexpdata.loads(open(F.name).read());print(len(doc),'KiCad entries')
