# Mr Falcon · Belt drive fit test

## Current PLA test · V2

The 20HB105Y-10B7 motor fit the small coupon with a 16.4 mm opening for the measured 15.98 mm boss, 15.5 mm nominal mounting square and 2.6 mm holes. Screw depth remains unverified.

Use [V2 P1S project](Falcon-Drive-V2-P1S.3mf) or [V2 mesh](Falcon-Drive-V2.stl) for the next hand fit. The center and screw slots permit ±0.30 mm adjustment, leaving 0.86 mm minimum plastic between openings. Check the slice and actual belt fit. Keep power disconnected. If the belt needs more travel, stop and revisit adjustment. The original gauge and Onshape geometry below retain the undersized opening.

## Original study

**18 Dec · Head tilt revision** — [Test the removable bearing caps](../retention/README.md) before printing the fork. Add two PETG caps and four low-head M3 × 6 screws to earlier estimates.

Open FalconDrive in Onshape · Compare screw access · [Record measurements](Measurements.csv) · [Build index](../START.md)

**First check the outside diameter of each small pulley flange and the diameter of the driver that passes it.** Enter these in the comparison. A 16 mm flange and a 3 mm tool leave 1.46 mm radial clearance. A 20 mm flange would overlap that tool by 0.54 mm. That second size is a sensitivity test, not a measurement of the order.

Both axes use the same motor pattern. Rotating each motor and its four screw positions 45° moves the screws out of the belt spans. The slots still run along the belt adjustment direction. The pulley centers, 3 to 1 ratio and theoretical 160 mm pitch length stay the same. A longer or shorter belt path in the viewer does not establish acceptable running tension.

## Before printing

1. Disconnect both motors. Check each part against [the sheet](Measurements.csv). Confirm the shaft, pulley bores, set screw position, motor mounting square, boss, screw thread and connector exit. Check the motor lead can turn with the new orientation. Stop on mismatches.
2. Use **Drive gauge only** in FalconDrive to isolate the coupon. The linked files reproduce the default dimensions locally. In Onshape, **Motor mounting square** is 15.5 mm, **Motor boss slot width** is 14.4 mm and **625 pocket diameter** is 16.2 mm. If the parts need other values, adjust the study, rerun access checks and export a fresh gauge. Keep the full assembly on hold.
3. [04-Drive STL](04-Drive.stl) · [STEP solid](04-Drive.step) · Preview the slice · [Layer data](Toolpaths.csv). Use one gauge for both motors in turn. Preview in Bambu Studio with the actual machine and black PETG profile. Use the broad flat face down, recess up. Confirm 42 × 74 × 5 mm at 100% scale, all six openings clear and first-layer edges free of flare. Check the [bearing samples](../build/Print.md) first if fit compensation is unknown.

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
