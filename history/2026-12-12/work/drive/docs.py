from pathlib import Path
import re,json,csv
p=Path('outputs/Falcon-Prep')
d=p/'drive'
url=json.load(open('work/drive/create_geometry.json'))['result']['content'][2]['text'].split()[-1]
src=Path('work/light/path.html').read_text()
src=re.sub('<nav>.*?</nav>','<nav><button>04 · Drive gauge</button></nav>',src)
src=src.replace('[44,8,20][n]','12').replace('hidden=n!==0','hidden=true')
src=re.sub(r"\$\('tip'\).textContent=.*?;show", """$('tip').textContent='Check the transition from the motor floor on layer 12 to the open recess on layer 13. Inspect the fill under layers 8, 9 and 21.';show""",src)
(d/'Toolpaths.html').write_text(src.replace('DATAHERE',Path('work/drive/paths.json').read_text()))
f=p/'START.md'
s=f.read_text().replace('Next up is the light test.','Next up are the unpowered drive gauge and light test.').replace('[Open Onshape]','[Open Revision I baseline]')
if '## New · Motor access' not in s:
 s=s.replace('## New · Passive',f'''## New · Motor access with belts fitted

[Current drive study in Onshape]({url}) · [Compare the two layouts](drive/Fit.html) · [Gauge and bench steps](drive/README.md) · [Record the hardware](drive/Measurements.csv)

FalconDrive continues the cradle study and rotates both motors 45° to expose the screws during belt adjustment. Use this study for the drive interfaces. The walkthrough and older assembly tables still show Revision I. Check the small pulley diameter and driver before printing plate 04. Keep both motors disconnected.

## New · Passive''')
f.write_text(s)
f=p/'build/Build.md'
s=f.read_text().replace('Release is limited to the two small, unpowered test plates after a slicer preview.', 'Only fit samples are ready for a printer-specific preview. See the [drive gauge](../drive/README.md) for the revised motor interfaces.').replace('Two screws per motor sit behind a belt span in the assembled position.', 'Revision I blocks two screws per motor. FalconDrive rotates both motor patterns by 45°. Check all four screws per motor before adding plate 02 or the head covers.')
f.write_text(s)
f=p/'build/Print.md'
s=f.read_text()
if '04-Drive' not in s:s=s.replace('The optional trial bezel has its own plate.', 'The optional trial bezel has its own plate. For the revised motor mounts, measure the small pulley and follow the [04-Drive instructions](../drive/README.md) before printing the extra PETG sample.')
f.write_text(s)
with (d/'Measurements.csv').open('w') as fh:
 w=csv.writer(fh)
 w.writerow(['Item','CAD assumption or check','Yaw measured','Pitch measured','Notes / action'])
 for row in [
 ('20T maximum flange OD (mm)','16.0. Check largest flange against actual tool in Fit.html'),
 ('Tool shaft OD (mm)','3.0. Include enlarged portion where it passes the pulley'),
 ('Motor mounting square X and Y (mm)','15.5 both directions. Measure adjacent holes center to center'),
 ('Motor boss OD and height (mm)','14.4 wide slot. Check full travel and axial clearance'),
 ('Motor body (mm) and cable exit','20 x 20 x 27. Record connector projection and bend space'),
 ('Shaft OD and projection (mm)','4 x 10. Record usable flat position from motor face'),
 ('20T bore and hub length (mm)','4 bore and 5.5 hub. Check fit and axial location'),
 ('Set screw position (mm)','Record from motor face and confirm full contact on shaft flat if present'),
 ('M2 head OD and height (mm)','3.7 x 1.8'),
 ('Available thread depth and allowed engagement (mm)','Check motor drawing and physical depth before inserting screws'),
 ('Measured sample floor and screw projection (mm)','2.4 and 2.6 respectively. Verify each screw'),
 ('625 bore / OD / width and pocket (mm)','5 / 16 / 5 in a 16.2 sample bore. Check slip and play'),
 ('60T bore and shaft (mm)','5 and 5. Check both and verify hub access'),
 ('Belt pitch / teeth / width','2 mm / 80 teeth. Check width against both pulleys'),
 ('Center distance at fit (mm)','37.84 nominal. Record adjustment left in each direction'),
 ('Driver seats and turns freely with belt fitted','Check all four, then repeat with real deck or cheek'),
 ('Belt alignment and clearance','Check both pulley planes, screw heads and cable exit by hand')
 ]:w.writerow([*row,'','',''])
(d/'README.md').write_text(f'''# Mr Falcon · Belt drive fit test

[Open FalconDrive in Onshape]({url}) · [Compare screw access](Fit.html) · [Record measurements](Measurements.csv) · [Build index](../START.md)

**First check the outside diameter of each small pulley flange and the diameter of the driver that passes it.** Enter these in the comparison. A 16 mm flange and a 3 mm tool leave 1.46 mm radial clearance. A 20 mm flange would overlap that tool by 0.54 mm. That second size is a sensitivity test, not a measurement of the order.

Both axes use the same motor pattern. Rotating each motor and its four screw positions 45° moves the screws out of the belt spans. The slots still run along the belt adjustment direction. The pulley centers, 3 to 1 ratio and theoretical 160 mm pitch length stay the same. A longer or shorter belt path in the viewer does not establish acceptable running tension.

## Before printing

1. Disconnect both motors. Check each part against [the sheet](Measurements.csv). Confirm the shaft, pulley bores, set screw position, motor mounting square, boss, screw thread and connector exit. Check the motor lead can turn with the new orientation. Stop on mismatches.
2. Use **Drive gauge only** in FalconDrive to isolate the coupon. The linked files reproduce the default dimensions locally. In Onshape, **Motor mounting square** is 15.5 mm, **Motor boss slot width** is 14.4 mm and **625 pocket diameter** is 16.2 mm. If the parts need other values, adjust the study, rerun access checks and export a fresh gauge. Keep the full assembly on hold.
3. [04-Drive STL](04-Drive.stl) · [STEP solid](04-Drive.step) · [Preview the slice](Toolpaths.html) · [Layer data](Toolpaths.csv). Use one gauge for both motors in turn. Preview in Bambu Studio with the actual machine and black PETG profile. Use the broad flat face down, recess up. Confirm 42 × 74 × 5 mm at 100% scale, all six openings clear and first-layer edges free of flare. Check the [bearing samples](../build/Print.md) first if fit compensation is unknown.

Generic PrusaSlicer check at 0.4 mm nozzle, 0.20 mm layers, four walls, five top and bottom layers, 30% gyroid and supports off gave 25 layers, 11.52 g and about 68 minutes. Layers 8, 9 and 21 include bridge infill over the interior. Inspect underlying fill in your profile. Measure the cooled sample. The STL is a closed solid. Its volume differs from the analytic gauge by less than 0.002%. This checks the export, not printer accuracy.

## Dry fit on the bench

1. Put the motor against the flat underside. Check the boss passes freely through the central slot. Start all four M2 × 5 screws by hand from the recessed side. The 2.4 mm floor leaves 2.6 mm nominal thread engagement. Verify actual protrusion against usable thread depth and motor specifications first. Stop if any screw bottoms or binds. Check free travel through ±1 mm without pulling on the leads.
2. Try one 625 bearing in the round hole. Support the gauge and hold an uncut 5 mm shaft square through the bearing. Keep the shaft supported independently. The single bearing and slip-fit hole are only for hand alignment. Leave the assembly unloaded.
3. With centers close together, place both pulleys in the loose belt and offer them to the shafts together. The 20T hub faces the motor and the 60T hub faces away. Never pry the belt over a flange. Check the two toothed tracks line up and the hub screws land on usable shaft. In CAD the 10 mm motor shaft reaches 7 mm into the pulley starting 3 mm from the motor face. Verify on both motors.
4. Slide the motor gently outward to take up slack. Confirm the belt fits within the slot travel with adjustment remaining. Check the driver seats straight and turns on every screw without pushing the belt aside. Check the pulley screws and lead exit, too. Turn the supported drive slowly by hand and watch for rubbing, skew or flange climbing. Repeat with the other set of hardware. Record any interference before modifying parts.
5. Repeat access on the real yaw deck before adding upper plate 02 and on the pitch cheek before head trim. The gauge cannot establish loaded tracking, tension, shaft retention, noise or service life. Keep the head restrained and drives disconnected pending retention, sensing, cutoff and power checks.

## What the CAD checks cover

| Test | Result and limits |
|---|---|
| [Native feature](full.txt) and [gauge](gauge.txt) | 124 bodies including references, or one 11,701.62 mm³ coupon. The saved Onshape source matched the tested design on readback. |
| [Straight tool and motion](trace.txt) | Four Ø3 × 100 mm tools per axis, tested individually at centered slots before covers. Minimum gap 1.46 mm. At five motor settings the closest gaps to selected surrounding parts were 4.47 mm for yaw and 8.67 mm for pitch. Small pulley to its plate was at least 1.34 mm. The pitch drive cleared the selected head parts by at least 5.50 mm at nine nod angles from −13.74° to +13.74°. These are geometry samples only. |
| [Service paths](access.txt) | Two rear tool axes cleared the selected drive parts by 17.71 mm. The rear cover cleared the drive by at least 5.88 mm at 11 removal positions. The face group cleared the selected tilt parts by at least 1.50 mm over 14 removal positions. Check intermediate motion and real driver handles separately. |
| [Wire route screen](Cable.csv) | Six prior routes at 99 angle pairs each, minimum over three motor positions. Smallest modeled gap to either rotated motor box was 1.63 mm at the pitch loop. This only checks earlier route curves against motor bodies. The spring, optics changes, plugs, actual lead stiffness and slack still need a full routing check. |

Measurements in these logs use millimetres, degrees and cubic millimetres. The comparison uses a planar belt envelope and circular flanges. It does not model screw engagement or the actual pulley teeth. The old [Revision I tooling table](../build/Tool-paths-I.csv) remains a record of the earlier layout.
''')
