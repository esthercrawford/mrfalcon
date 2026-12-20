# Mr Falcon · Design review 01
12 December 2026  /  Mechanical and robotics prototype

**Build decision — bench experiments only.** B is a mechanism study, C defines the approved visual direction for this review and D is a proposed pivot and neck clearance experiment. No integrated release exists. The C miniature and B gauges are useful. Keep the large prints, shaft cutting and adhesive assembly on hold. No purchase change is justified by a dimensional guess.

## 1   What goes on the desk

| Item | Width × depth × height in mm |
|---|---|
| C full size at neutral, ears to ears and nose to tail | 229 × 246 × 273 |
| C torso, legs and tail only | 162 × 208 × 129 |
| C first millimetre above desk, bounding box | 152 × 176 × 1 |
| C at 40% scale, solid appearance sample | 91.5 × 98.4 × 109.2 |
| D moving envelope at 1° steps, rounded outward | 242 × 248 × 275 |

Allow roughly 300 × 300 mm plus space for the notebook and cable. The contact bounding box is not a stability calculation. Pad positions define the actual support polygon. The earlier 210–240 mm height goal was exceeded. The figures here come from the model, not the concept illustration.

## 2   Mechanical mistakes to catch

| Pitfall | What the review found | Required evidence before release |
|---|---|---|
| Designing around the ideal part | B uses 16.20 bearing holes, a 5.05 clamp bore and a 5 mm nominal shaft. A 0.05 difference can disappear in an ordinary print. | Measure several rods, bearings and prints in both orientations. Run 00 and 09 from B. Straight stock must enter both seats without forcing or rocking. Check retention after a warm overnight dwell. |
| Overconstraining a shaft | Two independently located bearings can fight each other. Locking both collars tight can preload them. | Fit one locating support and let the second align before fastening. Verify small free endplay, smooth turning after tightening and no axial creep. Confirm outer race retention and inner race contact independently. |
| Checking items separately | B's 144 mm deck exceeds C’s chest width at Z42 by about 6.5 mm and the available width at Z74 by about 20 mm, even before wall thickness. The 31 mm display pitch misses the 60 mm appearance target by 29 mm. | Repackage around a narrower frame with service openings. Choose eyes after an actual-size face trial. Never shrink everything uniformly to force a fit. |
| Assuming a positive CAD gap is enough | C’s solid crown and chest share 22.9 cm³ at neutral and 40.4 cm³ at full nod. An artistic overlap cannot serve as a moving joint. | D subtracts a clearance tool. Its minimum sampled gap is 2.99 mm across 30 poses. Deduct actual shell error, axle play, misalignment and load deflection. Keep wiring outside this gap. Guard it. |
| Forgetting assembly and maintenance | A screw can fit and still be unreachable. The new head and body are unsplit solids. | In the integrated CAD, model fastener heads, straight driver access, plug removal and belt installation. Demonstrate unplugging the head without removing the eyes and replacing either belt without cutting wires or breaking adhesive. |
| Ignoring the manufacturing process | A watertight mesh can still warp, trap support, break across layers or be too heavy. | Preview every layer, orient clamping loads across strong sections, avoid supports in precision bores and record slicer mass by part. Keep matte PLA clear of hot components. Validate the actual plastic under sustained load. |
| Skipping real loads | Pressing the tag, snagging USB and head motion all apply moments to the feet. | Weigh final assembly, measure force and lever arm. Compare restoring moment about each pad edge with overturning moment. Target ≥2× in intended use. Test push and pull in all directions on the actual desk. |

## 3   Motion and controls mistakes

**Using holding torque to predict motion.** A screening calculation uses 97,460 mm² of exterior head surface, 1.6 mm uniform thickness and assumed density 1.24 g/cm³. That gives 193 g and a surface centroid 35.05 mm forward of C's pitch line, about 0.0665 N·m static. This approximation includes display surfaces and excludes real ribs, boards, optics, harness and fasteners. The provisional 0.016 N·m motor at 3:1 with assumed 75% efficiency gives 0.036 N·m holding torque. Even lossless holding torque is only 0.048 N·m. Do not approve that arrangement.

**Changing motors before balancing.** D locates pitch 35 mm forward and 185 mm up, 4 mm above C. It leaves yaw at the original vertical axis. The surface centroid now nearly aligns with pitch. That is a hypothesis, not a finished joint. It changes the belt, yoke, moment on the yaw bearings and wire path. Balance the complete head on a temporary adjustable shaft. At 250 g, a 2.85 mm horizontal error alone consumes 0.007 N·m. Check every pose for an uncontrolled drop on power loss. Measure running torque at the intended speed, supply and current. Require ≥2× the peak of gravity, acceleration, friction and wire torque combined. Size the motor after this measurement.

**Trusting commanded steps.** No home switches are installed in the CAD. No autonomous startup, wake gesture or periodic movement until both axes have verified position references. Provide independent travel stops outside the commanded range, slow bounded homing with a timeout and switch release check. A reference switch cannot continuously detect missed steps. Add position feedback if a lost position can cause harm. Never intentionally drive into a stop to find home.

**Treating software as the only protection.** Mechanically shield all pinch and belt zones, use strain relief and a disconnectable harness. Provide a reachable motor power disconnect. A power cut must not drop the head. During supervised tests keep clear, and disable autonomous motion. A 3 mm modeled gap says nothing about finger safety. A blocked movement, loss of host, invalid command, power fault or reset must clear queued motion and require an explicit restart after position is re-established.

**Confusing microsteps with smoothness.** Start with a balanced head and light belt tension, then use eased acceleration and deceleration. Test quiet mode on the [TMC2209](https://www.analog.com/en/products/TMC2209.html). Listen for bearing wear, belt chatter, electronics whine and resonant shell panels. Prototype targets are no audible idle buzz, ≤3 dBA rise at 0.5 m if the meter noise floor permits and ≤5 mm beam return error on the page after 100 cycles from both directions. Repeat hot, with cables and shell fitted.

**Letting conversation control the motors directly.** The laptop can request a named pose. Only the local controller enforces bounds, state, timeout and speed. Boot stationary, idle animation off by default, and suppress movement while reading or listening. Wake-word detection requires explicit opt-in, visible microphone state and local mute. With no laptop, no microphone or cloud dependency for basic light functions.

## 4   A light you can actually read by

The [PAUTIX listing manual](https://manuals.plus/asin/B08X1QMRKK) describes an inline dimmer on the 5 V strip. Verify the delivered revision. First try the supplied controls and an appropriate supply. For integrated dimming, evaluate a marked cut section independently with the [ordered MOSFET module](https://www.amazon.com/dp/B07D3PZQ7P) and [ESP32-S3 LED PWM and fade hardware](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/ledc.html). Avoid two dimmers in series. Confirm polarity, cut pitch, 3.3 V control, off state during boot, switching losses, temperature, flicker and audible noise before enclosure. The viewer only changes the appearance of the lens.

**Control proposal, superseding the older gesture table.** Tap the tag for on and off, hold to ramp brightness and release to save it. Reverse the ramp on the next hold. Start off after power loss. Use the same behavior on wall or laptop. Keep push-to-talk on the laptop for now, with optional wake word. Once homing is validated, use double tap for reading pose and allow a short tap to stop a move. A physical power disconnect remains separate.

**Aim.** The C lens center is 125.2 mm above the desk at neutral, 94 mm forward of yaw. If the beam follows the lens normal at 34° from vertical, it reaches 178 mm forward, just 52 mm beyond his nose. In D, a 12° nod brings the hit to 126 mm, roughly 4 mm past his nose. A 10° upward tilt gets to 235 mm. These are axis intersections, not predictions of the illuminated area. For an A5 page starting 20 mm beyond the neutral nose, center is about 252 mm from yaw. That needs approximately 52° at neutral. Prototype an independently angled light engine with a glare shield behind the existing oval.

**Output.** Even taking the advertised 1,200 lm per 2 m at face value, 40 mm would give only about 24 lm by linear scaling. This assumes it can be cut there. At a 201 mm diagonal distance to the example page center, a broad Lambertian source aimed straight at that point would give roughly 118 lux before diffuser loss, from lumens × cosine of incidence divided by π × distance squared. Neither efficacy nor distribution has been measured. Treat the strip as a dimming and accent-light trial. If it misses the page target, evaluate a compact warm-white source with matched optics, current regulation and thermal path.

**Page test.** Mount a sample on aluminum at the proposed position before printing. Measure the extra light with ambient subtracted at center and four A5 corners. Targets are 300 lux center and 150 corners, no direct view of bright emitters from seated height, and a smooth dim range with no resets or objectionable flicker. Log temperatures until stable with motion and audio active. Keep prototype PLA under 40 °C as a project target and stay within individual component ratings. Stop for heat drift, smell, distortion or flicker.

**Power.** Budget peak and sustained current separately for controller, eyes, audio, lamp and two loaded motors including conversion losses. Use an independent current-limited supply for bench motor tests. Do not parallel laptop and wall power. Verify [USB-C source advertisement](https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019.pdf) and actual board input limits before enabling high loads. Test startup, disconnect, reduced available current and undervoltage. Single-cable operation remains unverified.

## 5   What to do first

1. Photograph the delivered labels and measure the interfaces in [the measurement sheet](../Falcon-B/Measurements.csv). Print the small gauges only.
2. Run the page test and balance test independently. Those two results determine the light engine and motor decision.
3. Integrate the revised frame, eye carrier, head joint, stops, wiring and guards. Recheck tolerance, assembly order and travel before the first large print.
4. Run the supervised acceptance tests and record measured values. Release the cosmetic shell only once service, light, noise, heat and fault tests pass.

The D STL files are CAD references only. One is the clearance-cut chest and the other is the volume removed by a CAD Boolean operation. Neither is a production print. The clearance tool uses a rotational envelope of the crown with nominal 3 mm relief. The rest of the moving exterior was tested against the modified body at six pitch and five yaw values. Internal hardware, mounting features, light distribution and manufacturing variation are outside these checks.
