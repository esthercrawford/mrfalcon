from pathlib import Path
p=Path('outputs/Falcon-Prep')
f=p/'START.md';s=f.read_text()
s=s.replace('## First session with parts','''## New · Removable light study

[Inspect the Onshape branch](#private-link-removed) · [Run the five-point light test](optics/Bench.html) · [Fit and balance report](optics/README.md) · [Inspect all 145 sliced layers](build/Toolpaths.html)

Two screws under the chin would release the light. Start with the original strip on a stand. The focused module is still a proposed envelope. Test it at 3° up once a candidate is available. The trial changes the head setback, bezel, spreader, bosses and fastener count. Keep these changes together. The video, controller and general assembly guide below describe the Revision I baseline.

## First session with parts''')
s=s.replace('Bambu Studio exited before it generated a toolpath.', 'An independent slice succeeded. The final Bambu printer and material preview is pending.')
f.write_text(s)
f=p/'build/Print.md';s=f.read_text().replace('**Print only the two fit checks after a layer preview.**','**Start with the two fit plates after a printer-specific preview.** The optional trial bezel has its own plate.').replace('The estimates below do not claim successful slicing.','''An independent PrusaSlicer 2.9.8 run succeeded on all three STLs. [Inspect the extrusion paths](Toolpaths.html) or [open the layer table](Toolpaths.csv). No machine commands are provided.

| Generic slice | Layers | Calculated mass | Generic time | Review |
|---|---:|---:|---:|---|
| PETG gauges | 60 | 37.89 g | 4 h 09 | Inspect shaft roofs on 43–44 |
| PLA samples | 40 | 17.84 g | 1 h 49 | Check coverage over infill on 8 |
| [Trial PETG bezel](../optics/03-Bezel.stl) | 45 | 3.50 g | 27 min | Check screw recesses on 20 |

Use the generic masses for material planning until the actual profile is available. The earlier estimates above come from geometry alone. The generic slice used a 256 mm square bed, 0.4 mm nozzle, 0.20 mm layers including the first layer, four walls, five top and bottom layers, 30% gyroid, no support, no brim and no elephant foot compensation. Machine acceleration, temperature, flow and cooling were not qualified. Slice again in the correct Bambu profile. Review the overhangs, small features and first-layer fit before printing. The bezel is a separate unpowered coupon for the [optical trial](../optics/README.md).''')
f.write_text(s)
f=p/'electrical/README.md';s=f.read_text().replace('## 1   Read','The [removable cartridge study](../optics/README.md) adds a separate 3° test pose and an [interactive measurement sheet](../optics/Bench.html). The 8° geometry below describes Revision I.\n\n## 1   Read')
f.write_text(s)
