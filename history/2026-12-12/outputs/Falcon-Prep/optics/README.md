# Mr Falcon · A removable light

Open the Onshape study · Set up the light test · Inspect the toolpaths · [Return to the build plan](../START.md)

**Decision on 12 December 2026** — Keep Revision I as the master. FalconOptics is a separate 115-solid parametric Part Studio, including references. Its saved feature source matched the test source. The design allows the light to come out under the chin without taking the eyes apart. Optical output, heat, harness release and real part fit determine whether to adopt it. Keep full prints and powered motion on hold.

## First test

1. Start with the unmodified PAUTIX strip on its supplied controls. Use the original strip setting in the test sheet. Check the real cut marks and the intended segment's contribution without cutting. Avoid using the whole strip's output as the short sample's reading. Record a separate run with the proposed window. The original 40 mm estimate exceeds the trial module's 28 mm length. The strip is a baseline experiment only.
2. For a focused test module, use a stand with its output center **92 mm forward of the vertical pivot and 127.4 mm above the horizontal meter sensor**. Aim 55° forward from straight down. This represents a 52° optic and 3° chin lift. Print the A5 target on Letter or A4 at actual size. With the page centered, its near edge sits 48 mm ahead of the light center.
3. Use off and on readings at every mark. Save each run from the test sheet. Repeat after temperatures stabilize. Seek at least 300 added lux in the center and 150 at every corner. Check the brightest spot, visible emitters, glare, dim-end flicker and temperature as well. Follow the electrical test sequence. Keep the high-power light off the controller until the driver and power budget are verified.
4. If the chosen window spreads the beam too far, test with and without it. Evaluate a clear protective window or a larger optic on the stand. Do not cut metal, order a replacement or print the muzzle on the strength of the model alone.

## Why 3° is worth testing

| Configuration | Center | Near corners | Far corners |
|---|---:|---:|---:|
| Original 40 mm strip assumption at 8° up | 91 lx | 150 lx | 26 lx |
| Trial geometry, hypothetical 60 lm module at 8° up | 617 lx | 180 lx | 178 lx |
| Same module at 3° up | 644 lx | 295 lx | 160 lx |

At 8° the nominal far edge is slightly brighter, but a narrow beam can miss a near corner if the notebook moves closer. The [13-pose comparison](Poses.csv) found the lowest worst-case required flux at 3° up. Even there, one sampled corner falls to **111 lux** at 60 lm. Test an adjustable module capable of about **60 lumens at the final exit**, equivalent to 82 source lumens only if throughput is 73%. This is a screening target. At nominal conditions and 82 lm, center illuminance could reach 880 lux. Check glare before increasing output.

The calculator uses an ideal point emitter. Select Trial cartridge. The [repeatable sweep](screen.cjs) varies yaw by ±2°, actual pitch by ±1° within command limits, mounting aim from 50° to 54°, beam width from 55° to 65°, page distance from 130 to 150 mm and sensor elevation from 0 to 8 mm. These are design assumptions. It samples 486 combinations per pose, 324 at the upper travel limit. It cannot predict scattering, finite emitter size, true beam shape, reflections or thermal throttling. The 3° setting applies to this optical trial. Revision I's READ preview still lifts 8°.

## How it goes together

| From the desk side inward | Trial dimensions in mm | Check before use |
|---|---|---|
| [PETG bezel sample](03-Bezel.stl) | 49 × 14 × 9, 29 × 8 clear opening, 1 lip | Print this small sample alone, broad outer face on the plate, large screw head recesses down. Inspect layer 20. |
| Window | 32 × 10 × 3 | Seat 32.6 × 10.6. Check the 0.30 gap on each side and any coating. |
| Optical module and shims | 28 × 9 × 5 allocation, 3 g target | No production emitter selected. Check lead bends, insulation, thermal interface, diffuser separation and actual lens thickness. |
| Rear spreader | 49 × 14 × 1.5 with R2 corners and Ø3.6 holes | Verify stock thickness and heat path before fabrication. |
| Two additional M3 × 12 screws | 40.8 centers, Ø6.8 × 3.7 recesses | Verify inventory and actual head size. Check pilot size and thread pullout on a coupon. |

**Bench assembly.** With the assembly unpowered and upside down, seat a dummy window and module, route the leads through the side opening, then place the spreader. Support the stack and bring it to the two new muzzle bosses. Start both screws from outside. Check retention before tightening. The fasteners should clamp the bezel rails and plate, avoiding pressure on the optical window. Reverse for service while supporting the loose parts. Disconnect the light before pulling the cartridge away. A reachable disconnect, strain relief and slack still require design work.

The nominal stack has **zero axial allowance**. The distance from lip to spreader is 8 mm. Measure this on the printed part and subtract actual window and module thickness. A negative result needs a new stack. A positive result needs a controlled seat or shim that leaves the optical path clear. Do not force the window. The screw stack is 5.3 mm of bezel plus 1.5 mm of plate. Nominal engagement is 5.2 mm in a 6.5 mm boss. The modeled Ø3 screw intentionally occupies a Ø2.6 pilot that will need suitable threads. The study omits threads, thread relief, tool handle, flexible parts and retention testing.

## Evidence and limitations

- [Fit and service](access.txt) — nine selected contact pairs showed only abutment or no contact. The two Ø5 × 100 mm driver paths have 0.90 mm radial clearance. A short Ø3.4 wire proxy has 0.50 mm minimum clearance. The plate touches the bosses when seated. After removing the screws, 20 sampled offsets between 0.25 and 100 mm cleared the rigid parts. Check the actual connector and lead path separately.
- [Motion](angles.txt) — sampled minimums are 7.46 mm between head and body over 99 combinations, 2.89 to the fork at nine pitches and 2.14 to selected drive parts at neutral. [Reading pose and face installation](pose.txt) — five Ø0.2 rays from the window center toward the measurement points have at least 1.79 mm to surrounding solids at 3° up. This checks central lines of sight only. The 14-position offset approach in [Build](../build/Build.md) retains 1.50 mm minimum before seating.
- [Balance](Trial-head.csv) — the new bosses, fasteners and cartridge push the estimate to 440 g including 3 g allocated to the module and shims. A 7.50 mm setback instead of 6.95 mm brings calculated peak gravity torque to 3.69 mN·m at ±8° and 5.10 mN·m over −10° to +12°. At the previous setback the wider-range estimate approached 7.0 mN·m. [Native volumes and centroids](final.txt) use the order bezel, window, module, spreader and screw pair before setback, then face, cover and muzzle after setback. Run `python3 checks/balance.py optics/Trial-head.csv` from the package root for the baseline. The script's hypothetical 5 g add-on still uses the original lamp location.
- This branch omits the old wire sketches. Check cable routing again with actual leads, including the weight of the service loop. The mass center remains above the pivot. A passive restraint, stable base, verified power design and motor protections are still required. The [physical checks](../checks/Bench.csv) remain pending.
