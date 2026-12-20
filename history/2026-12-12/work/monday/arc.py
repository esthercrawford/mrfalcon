from math import sin,cos,radians
from pathlib import Path
a=['''<svg xmlns="http://www.w3.org/2000/svg" width="180mm" height="240mm" viewBox="0 0 180 240">
<rect x="0" y="0" width="180" height="240" fill="white"/>
<style>text{font-family:Arial,sans-serif;fill:#192f3e;font-size:3.8px}.k{font-size:3.2px;font-weight:bold;letter-spacing:.5px;fill:#1e645a}.h{font-size:7.5px;font-weight:bold}.b{font-size:4.3px;font-weight:bold}</style>
<text x="5" y="8" class="k">MR FALCON   /   SHAFT SENSOR   /   HAND CHECK</text>
<text x="5" y="19" class="h">Return to the same mark</text>
<text x="5" y="27">Print at actual size. Check the 100 mm line before use. This is a rough direction and repeatability check.</text>
<text x="90" y="39" class="k" text-anchor="middle">CENTER</text>
''']
def coord(angle,r):return 90+r*sin(radians(angle)),164-r*cos(radians(angle))
def line(x,y,u,v,w=.25,c='#223845'):
 a.append(f'<line x1="{x:.3f}" y1="{y:.3f}" x2="{u:.3f}" y2="{v:.3f}" stroke="{c}" stroke-width="{w}"/>')
def record(x,y,t,c=''):
 a.append(f'<text class="{c}" x="{x}" y="{y}">{t}</text>')
for i in range(-20,21):
 bold=abs(i) in (0,8,15)
 line(*coord(i,8 if bold else 100),*coord(i,112 if bold else 106),.38 if bold else .22,'#186758' if bold else '#556679')
 if bold or abs(i)==20:
  x,y=coord(i,118)
  a.append(f'<text x="{x}" y="{y+1.2}" text-anchor="middle" class="b">{i}°</text>')
for r in (100,106):
 x,y=coord(-20,r);u,v=coord(20,r)
 a.append(f'<path d="M{x} {y} A{r} {r} 0 0 1 {u} {v}" fill="none" stroke="#344754" stroke-width=".28"/>')
for r in (2.5,5.0):
 a.append(f'<circle cx="90" cy="164" r="{r}" fill="none" stroke="#1c4152" stroke-width=".25"/>')
line(83,164,97,164);line(90,157,90,171)
record(99,165,'Pivot axis')
record(4,97,'Nod trial','b');record(4,104,'0 → +8 → 0');record(4,111,'0 → −8 → 0')
record(142,97,'Turn trial','b');record(142,104,'0 → +15 → 0');record(142,111,'0 → −15 → 0')
record(5,181,'Use an isolated, supported shaft and a light paper pointer. Align the shaft with the pivot, viewed end-on.')
record(5,188,'Secure the sensor and magnet in a fixture. Rotate by hand with no motor attached. Never use a loose magnet.')
record(5,195,'Set zero in the reader, hold each mark briefly and return. Repeat three times. Keep the same viewing angle.')
record(5,202,'Record the sign and return error. A reversed sign can reflect mounting orientation. Check for field warnings.')
record(5,209,'Use an independent calibrated reference for accuracy. This print cannot verify a fraction of a degree.')
line(40,222,140,222,.35);line(40,219,40,225,.35);line(140,219,140,225,.35)
a.append('<text x="90" y="231" text-anchor="middle" class="b">100 mm</text></svg>')
Path('outputs/Falcon-Prep/monday/Arc.svg').write_text('\n'.join(a))
