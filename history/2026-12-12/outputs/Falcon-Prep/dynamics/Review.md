# Mr Falcon I  /  Motion and stability

**Keep the motors disabled.** The revised stop catches the head before the contact seen in revision H. The model supports trying the slower double poke once the bench checks pass. Two unresolved risks matter first. The head tends to fall away from center when power disappears, and a small forward pull can tip the lamp.

## 1  The design decisions

| Item | Decision | Why it matters |
|---|---|---|
| Tilt stop | Use revision I’s 12.5 mm slot. Retire H’s 16 mm slot. | The H face touched both cheeks by +18° before the pin caught at +18.97°. The new 3 mm pin catches near ±13.74°. |
| Commands | Limit the preview to ±8° nod and ±15° turn. Move one axis at a time. | Allows space for service loops and stopping. Keep the larger CAD range for clearance work. |
| Light | Weigh the complete light insert before locking the head design. | Adding 10 g at the proposed light center exceeds the 7 mN·m static target in both models. |
| Power loss | Test passive support on a captured mock head. | The estimated center of mass is 5.8–6.3 mm above the pivot. Gravity drives the head away from neutral. |
| Base | Secure the tray to a bench fixture for motion trials. Measure forces before choosing the final feet. | With four pads under the tray, a forward force near 0.38 N at pivot height uses the planned 2× tipping margin. This is a calculation, not a tested load rating. |

## 2  What changed at the stop

The pitch stop follows a 20 mm radius inside the clamp. The yaw stop follows a 32 mm radius inside the rear tongue. For these slot shapes the pin contacts the straight side at an angle of asin((slot width − pin diameter) / (2 × radius)). A nominal 3 mm cylindrical pin in the 12.5 and 25 mm slots gives ±13.74° tilt and ±20.11° turn. Actual screw threads, tolerances and deflection change those values. The M3 × 16 proxies leave 11 mm protruding from each 5 mm wall, engaging about 3 mm of the slotted component. Check engagement, retention and thread wear. A hard stop cannot provide a reliable zero reference.

| Local mesh check | Minimum sampled gap |
|---|---:|
| Raised head at −13.74° against yoke | 1.89 mm at display strap |
| Lowered head at +13.74° against yoke | 3.01 mm at face |
| Head against yoke within ±8° | 3.19 mm |
| Fork to fixed frame through both yaw stops | 6.18 mm |
| Head to fixed parts, 60 tilt and yaw pairs through stops | 7.38 mm |
| Yaw pin to slot walls within ±15° | 1.00 mm at center |

[Sample data](clearances.csv) uses local tessellations rebuilt from the I feature, a 31 × 15 × 4 mm semi-axis lens proxy and separate pin checks. Zero gaps beyond pin contact are deliberate probes. Pin-to-slot, pitch-to-yoke and yaw-to-frame sweeps are separate. The latter two omit the corresponding bearing shaft, collars, 60T pulley and stop pin to avoid intended contacts. Head-to-fixed checks include the whole head. Some cosmetic proxies have open or irregular facets. The checks do not certify solid intersections, guards, tolerances, wiring, deformation or unsampled poses. Validate with the actual guard and cable loop installed.

## 3  Weight and drive reserve

| Scenario | Moving head | Center Y, Z relative to pivot | Peak static ±8° | Peak static −10° to +12° |
|---|---:|---:|---:|---:|
| [CAD assumptions](mass.csv) | 437.35 g | −0.019, +6.334 mm | 3.86 mN·m | 5.73 mN·m |
| [Print estimate](raster.csv) | about 393 g | −0.16, +5.83 mm | 3.74 mN·m | 5.28 mN·m |

The second case substitutes rounded mass and center estimates from the [0.25 mm print study](../build/Printed-parts.csv). Both assume a 6 g light plate and LED plus a 5 g lens and 5 g of moving leads. The two cases are examples, not uncertainty bounds. Small changes matter. With the CAD mass and vertical offset, the whole head must balance within **±0.76 mm** of the pivot along Y to stay below 7 mN·m throughout ±8°. A 5 g addition at the muzzle raises the peak to 6.29 mN·m. Weigh the finished parts, cable loops, trim, screws and connectors together. Balance in two orientations and verify at both endpoints. If necessary, change the head setback in Onshape and repeat the collision and screw checks.

### Slower motion

Use a rest-to-rest curve with fraction 10u³ − 15u⁴ + 6u⁵ for normalized time u. Peak velocity is 1.875 × angle / time. Peak acceleration is 5.774 × angle / time². Use at least 1 s per tilt leg and at least 1 s per 12° traveled. Use at least 1.6 s per turn and at least 1.6 s per 15° traveled. This keeps the double poke recognizable while lowering its peak inertial load by about 77%.

| One-axis calculation | Motor speed up to | Output acceleration | Inertia torque | Total output demand | Required motor torque with 2× margin |
|---|---:|---:|---:|---:|---:|
| Earlier 12° return in 0.48 s | 23.44 rpm | 5.25 rad/s² | 5.40 mN·m | 12.26 mN·m | 10.93 mN·m |
| 12° tilt in 1.00 s | 11.25 rpm | 1.21 rad/s² | 1.24 mN·m | 8.11 mN·m | 7.21 mN·m |
| 15° turn in 1.60 s | 8.79 rpm | 0.59 rad/s² | 1.33 mN·m | 4.33 mN·m | 3.85 mN·m |

The model combines peak gravity, peak acceleration and an assumed 3 mN·m of output drag even if peaks occur at different times. It uses a 3:1 reduction, 75% efficiency, input inertia of 10⁻⁶ kg·m² and a level desk. Estimated output inertias are 0.001029 kg·m² tilt and up to 0.002249 kg·m² yaw. The [listed 16 mN·m holding figure](https://www.desertcart.ae/products/780034914-nema-8-stepper-motor-20x27mm-1-6ncm-2-27oz-in) is a reseller claim for the ordered ASIN. Obtain the correct motor curve and check measured running torque across the whole speed band at the actual supply, current, driver mode and operating temperature. [Oriental Motor’s sizing guide](https://www.orientalmotor.com/products/pdfs/SteppingMotors/SectionBIntro_B2-B42.pdf#page=17) explains the importance of pull-out torque and acceleration. A 2× reserve is our project criterion.

### Stopping and loss of power

- Check remaining travel against reaction distance plus braking distance, sensor uncertainty and mechanical tolerances. For speed v and verified braking acceleration a, the ideal constant-deceleration estimate is v × delay + v²/(2a). Assuming a 50 ms delay and braking equal to peak profile acceleration gives **4.78° tilt and 5.45° yaw** from peak speed. Yaw has just 5.11° from the command limit to ideal pin contact. Normal gestures slow near their endpoints. Require a measured speed-dependent stop envelope, independent position reference and fault response before any automatic motion.
- Neutral has about 0.027 N·m/rad of destabilizing gravity slope in the CAD case. Evaluate a centered torsion spring around 0.040 N·m/rad and damping on a supported fixture if the actual assembly falls. Small-angle critical damping estimates of 0.007–0.008 N·m·s/rad lead to required motor torque around 8.0–9.1 mN·m with reserve. This is an experiment, with no hardware, spring preload, package or mounting assumed. Check both directions, temperature and unpowered release from rest and motion. A friction-only fix can introduce stick-slip.
- Enclose both belt runs, pulley entry points and exposed shaft ends behind fastened guards. Review the collar gap at both stops. Keep cables outside the pinch path and provide an independent motor power disconnect. The [OSHA overview of machine guarding](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.212) identifies nip and rotating-part hazards. This study makes no certification claim.

## 4  Belt fit and service

With 20 and 60 teeth at 2 mm pitch, the pitch radii are 6.366 and 19.099 mm. A 160 mm pitch-length belt is 80 teeth. The calculated center distance is 37.837 mm with 35.63 mm free spans and 140.67° wrap on the smaller pulley, about 7.82 tooth pitches. The ±1 mm slots span ideal path lengths from 158.12 to 161.89 mm. These are adjustment limits. Do not stretch a 160 mm belt to the upper value. Slide the belt and both pulleys on as a set. Verify actual tooth profile, 6 mm belt width, flange clearances, hub orientation and tracking before closing the housing.

1. Fit the pitch clamp and tighten its two underside screws before mounting the fork on the base. A Ø5 × 100 mm straight tool clears either cheek by 13.5 mm but passes within 0.54 mm of the face and intersects the fixed chest and collar. Keep the face off for access.
2. For both motor mounts an M2 × 5 through the 2.4 mm floor leaves 2.6 mm nominal engagement. The modeled 1.8 mm head sits in a 2.6 mm recess. Radial clearance to the Ø12 hub is 3.11 mm. Confirm actual head, pilot, thread depth and flat before tightening. A 10 mm motor shaft reaches 7 mm into the small pulley at the modeled placement. Check the set screw fully lands on the flat and the hub has at least 5 mm engagement. Confirm pulley center planes align within the project target of 0.25 mm.
3. Obtain belt installation tension and motor shaft radial-load limits from the actual suppliers. With the quiet tilt load, the ideal tight-to-slack tension difference is only 0.43 N, calculated from 8.11 mN·m divided by 19.10 mm. This gives no installation tension. The 35.63 mm span is shorter than the 40 mm measurement guideline for this pitch in the [Gates sonic meter manual](https://www.gates.com/content/dam/gates/home/knowledge-center/resource-library/operating-manuals/550c-sonic-tension-meter-manual.pdf#page=15). Avoid setting tension from a phone frequency reading. Check tracking, bearing drag, screw retention and witness marks after settling.
4. **The belts block two screw paths on each motor.** The nearest belt line is 1.68 mm from each inner screw axis. The nominal half-thickness leaves about 0.88 mm. Even a bare 1.5 mm across-flats hex tool would have only 0.01 mm nominal corner clearance. Use the [access check](../build/Tool-paths-I.csv) to plan an unpowered trial before fitting covers. Fit all screws loosely before the belt. Set and record center distance using the accessible pair with the motor square and supported. If the belt and pulleys slide axially off together without force, remove them, secure all four screws while holding the setting, refit and confirm tracking and tension. If that sequence fails, add independent tension adjustment before release. Do not pry a belt over the flanges or run on two screws.
5. For service, disconnect power and support the head. Unplug the harness before removing the fork. Remove each belt and both pulleys axially as one unit if they slide freely. Demonstrate that no cable must be cut and that reassembly preserves alignment. Install the yaw stop before closing the upper bearing plate and the pitch stop before the face.

## 5  Resistance to tipping

The body underside is hollow. The model places four Ø8 mm rubber contacts on the rigid tray at X ±32, Y −25 and +47 mm. Aim for 4 mm total compressed stand-off below the tray underside at Z 2.5 to keep the shell about 1.5 mm above the desk. Verify actual pad dimensions and all four contacts. The front pads clear the shell proxy by about 1.93 mm. The rear pair clear screw recesses by 2.5 mm. Contact centers define the support edges. Cosmetic paws carry no assumed load.

The baseline model weighs about 1.11 kg before the remaining fixed electronics, pads, spring and final cabling. The center is about 117 mm above the CAD floor. At the least favorable sampled quiet pose its projection is only 14.8 mm behind the front support edge. With a 2× restoring margin and modeled motion allowance, estimated individual thresholds are 0.38 N forward at the tilt axis, 0.73 N to the right there, and 3.34 N rearward at the tag. A 2 mm loss of contact margin reduces forward capacity to about 0.32 N.

**Secure the test rig.** A future rigid support extending to Y ±50 and X ±48 could raise the forward threshold to about 1.0 N with a 2 mm inset. This assumes unchanged mass and load height. It would require a designed attachment and desk contact. Measure the real support polygon, tag force, cable pull direction and sliding resistance. Assess simultaneous loads, surface slope, assembly changes and movement under restraint. A failed force margin requires a wider support, lower force control or revised mass distribution before free-standing use.

## Reproduce or replace the estimates

Run from this directory using Python 3.9 or newer. All scripts are offline and issue no hardware commands.

```sh
python3 -B review.py
python3 -B review.py --mass raster.csv
python3 -B review.py --head ../checks/Head.csv
python3 -B review.py --grams 10 --drag 5 --eff 0.65
python3 -B review.py --half 48 --front -50 --rear 50 --inset 2
python3 -B test_review.py
```

Use a copy of [mass.csv](mass.csv) for complete measured inputs. Use a copy of the head worksheet to replace head weights and coordinates. Added mass defaults to the light center. X, Y, Z are in millimeters, front along negative Y. J columns are centroidal inertia tensor entries per unit mass in mm², computed on local CAD replicas with uniform effective density. The alternate print model updates mass and center while retaining the shape factors. Lens, leads and lighting have simplified estimates. The script rotates tensors and applies the parallel axis theorem. It assumes negligible simultaneous motion, a horizontal desk and no external loads for motor calculations. Belt elasticity, backlash, resonance, wire hysteresis, driver current and temperature effects still need measurement.

The tipping calculation samples every 0.5° within the command limits. It subtracts a motion allowance based on a conservative 400 mm maximum point-to-edge distance, moving mass M, axis inertia J, angular acceleration α and speed ω. The estimated bound for a rigid single-axis move is 0.4 × √(M J) × √(α² + ω⁴) in N·m. It excludes abrupt stops, impact and external cable loads. Review the [CAD report](screen.txt) and [print scenario](raster-screen.txt) alongside the actual measurements.
