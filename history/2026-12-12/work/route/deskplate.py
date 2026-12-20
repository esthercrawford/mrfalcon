from pathlib import Path
p=Path('outputs/Falcon-Prep')
s=['''<svg viewBox="0 0 200 270" width="200mm" height="270mm" xmlns="http://www.w3.org/2000/svg">
<title>Mr Falcon I · A5 illuminance measurement grid</title>
<rect width="200" height="270" fill="white"/>
<g font-family="Arial, Helvetica, sans-serif" fill="#1c3142" text-anchor="middle" font-size="3.6">
<text x="100" y="6" font-size="4.5" font-weight="bold">MR FALCON    /    LIGHT TEST    ·    I</text>
<text x="100" y="13">Print at 100%. Confirm the scale below. Keep the page flat.</text>
<rect x="26" y="25" width="148" height="210" stroke="#839d9f" stroke-width=".35" fill="none"/>
<path d="M100 25V235 M26 130H174" stroke="#94adae" stroke-dasharray="2 2" stroke-width=".2"/>
<text x="100" y="22" fill="#287977">FAR   /   350 mm</text>
<text x="100" y="242" fill="#287977">NEAR   /   140 mm from the turn axis</text>
<text x="100" y="248">Align the dashed centerline with the lamp. The dog faces the far edge.</text>
<path d="M50 260H150 M50 258V262 M150 258V262" stroke="#1c3142" stroke-width=".4"/>
<text x="100" y="266">100 mm</text>
<text x="100" y="60" font-size="5" font-weight="bold">A5    /    148 × 210 mm</text>
<text x="100" y="69">Set the lens center 95 mm forward of the turn axis.</text>
<text x="100" y="75">Start 134 mm above the desk with the head raised 8°.</text>
<text x="100" y="81">Aim the original strip 42° forward from vertical down.</text>
<text x="100" y="169" font-weight="bold">Center the sensor on each cross, facing up.</text>
<text x="100" y="176">Record ambient, then lamp on. Subtract ambient at each point.</text>
<text x="100" y="183">Targets   /   300 lux center    ·    150 lux at every corner</text>
<text x="100" y="197">Optic  ___________________     Setting  ___________</text>''']
for x,y,k in [(26,25,'FL'),(174,25,'FR'),(100,130,'C'),(26,235,'NL'),(174,235,'NR')]:
 s.append(f'<g transform="translate({x} {y})"><circle r="4.5" fill="white" stroke="#287977" stroke-width=".38"/><path d="M-6 0H6M0 -6V6" stroke="#287977" stroke-width=".42"/></g>')
 tx=52 if x==26 else 148 if x==174 else 100
 ty=y+11 if y<235 else y-9
 s.append(f'<text x="{tx}" y="{ty}">{k}   ____ − ____ = ____ lx</text>')
s.append('</g></svg>')
(p/'electrical/Grid.svg').write_text('\n'.join(s))
f=p/'console/index.html'
f.write_text(f.read_text().replace('G REFERENCE · NEUTRAL VIEW','SIDE SKETCH · TILT').replace('<img src="falcon.png" alt="Revision G neutral CAD">','').replace('id="profile" style="display:none','id="profile" style="display:block'))
f=p/'console/app.js'
t=f.read_text()
f.write_text(t[:t.index('function profile(on)')]+t[t.index('function draw()'):].replace('profile(true);draw();','draw();').replace(" if(c==='POKE'||poses[c]||demo.includes(c))profile(true);",''))
f=p/'console/server.py'
f.write_text(f.read_text().replace(", '/falcon.png': ('falcon.png','image/png')",""))
