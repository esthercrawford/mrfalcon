# Mr Falcon · Power-off head support

Onshape cradle study · Try a power cut · [Finite element results](../fea/README.md) · [Build status](../START.md)

**Keep the motors disconnected.** A spring can make the head return toward center. It cannot hold any arbitrary angle or dissipate the energy in a swing. Try Free pivot, Spring and Spring + damping in the offline demo. With an 8° release and no damping, even a balanced return could reach about 50°/s. The illustrated damper has no selected hardware. The design still needs a restrained power-loss test.

## What changed

The [optics study](../optics/README.md) put the center of mass above the pitch axis. A counterweight 50 mm below that axis would need about 52 g just to approach neutral stability. A friction hinge could hold a pose but would introduce a breakaway load during the double poke. This experiment uses a central extension spring pulling down on a short lever. Both ends turn with the head during side-to-side movement. The lever moves relative to the lower mount during nodding.

The straight prototype touched the shell at 12° down. Moving both eyes along a line 6° toward the back preserves the spring leverage and clears the interference in the sampled poses. The study uses 124 solids including reference bodies. It has its own Onshape workspace. Revision I remains the master.

| Item | Trial configuration |
|---|---|
| Upper support | Integrated in pitch clamp 20. Eye center 32 mm from pitch axis. |
| Lower support | Integrated in yaw clamp 10. Eye center 89 mm from pitch axis. |
| Spring | Closed parallel eyes, Ø4.4 mm inside, Ø5.8 mm outside. Ø5.2 mm nominal body envelope with 6 mm reserved at each end. Measure the assembled spring on Ø4 mm sleeves. |
| Force | 1.22 N at 57.0 mm between pins, 0.10 N/mm trial rate. Nominal 1.27 N at 8° and 1.36 N near the stop. This is a selection target, not a qualified part. |
| Per end | One M3 × 16 from the left, one smooth Ø4 × 3.2 bore × 7 mm sleeve and two Ø6 × 4.2 bore × 3 mm spacers. The tapped ear has a Ø2.6 pilot and 4.4 mm nominal engagement. |
| Axial fit | Two 3 mm spacers and a 0.7 mm eye in a 7.6 mm opening leave 0.9 mm total side play if centered. The 7 mm sleeve leaves a 0.6 mm gap across the ears. It cannot prevent squeezing at the onset of tightening. Check a fitted shoulder or length-matched spacer before releasing hardware. |

These dimensions are provisional. Do not order a spring by free length alone. No additional parts have been ordered. The CAD spring is a variable-length envelope with eye references. It does not model helix pitch, hook stress, lateral bow or wear. Threads are represented by a reduced cylinder. No printed spring is intended.

## How far can it move?

The [rigid sweep](Sweep.txt) checks 15 nod positions through ±13.74° and nine turns through ±20.1°. Minimum sampled spring-to-structure clearance was 1.23 mm. The 0.20 mm nominal sleeve-to-eye radial gap and 0.45 mm centered eye-to-spacer gaps need checking with purchased hardware. There is 5 mm between the sampled head skin and the support assemblies. The envelope test uses centered eyes. A loaded eye will seat against its sleeve.

The updated [mass worksheet](Head.csv) allocates 445 g to the moving head and estimates its center 5.48 mm above the pivot. The spring weight uses half the assumed mass as an equivalent upper load. The [release calculation](release.py) samples 5,261 possible power-cut times in the preview gesture. With no damping, the largest nominal energy is at the first 8° dip. The predicted opposing excursion is about 9°. A deliberately conservative combination of peak commanded speed and worst endpoint reaches 9.79°. Both are inside the 13.74° nominal mechanical stop. This is conditional on the assumed geometry, energy and wire pull.

**The design is sensitive to a small bias.** The [32 combined cases](Corners.csv) vary spring force, slope, vertical balance, inertia and added constant torque. Worst predicted travel is 12.06°. Peak net static demand reaches 7.03 mN·m in one case, marginal against a 7 mN·m goal if applied to total static torque. An adverse bias of 1.5 mN·m alone can reach a stop in the nominal energy screen. Rebalance with the harness connected. Hold powered trials if it hits a stop or binds. The estimate of 10.32 mN·m minimum running motor torque includes a 2× allowance and assumed drag. Recalculate if adding damping.

The model assumes a level desk, taut spring, no slip, no extra energy from motor or drivetrain, and a constant bias. The demo uses a 1 ms numerical step, while the release script compares energy with the stop barrier. The damper example is hypothetical. Damping trades lower rebound for more running torque. Neither model tests impact, faults, breakage, cable snap-back or actual friction.

## First mechanical checks

1. Use an unpowered fixture with a restrained dummy head. Weigh and balance it with the real wires attached. Check both pivots and their retaining hardware. The two straight driver paths meet the closed shell. Assemble the spring before the chest and face. Support both ends before opening for service.
2. Check the actual 7.6 mm fork width and pin alignment with a loose dummy pin. Dry-fit the smooth sleeve, spacer pair and eye. A tight screw must not be the means of setting friction. Verify positive retention and free motion with a measured shoulder or spacer. Replace the temporary stack if it clamps the eye or rocks.
3. Measure spring force on a fixture at 57.0, 57.5 and 58.4 mm center distance. Verify manufacturer working travel and hook clearance. Keep the head captured while attaching the spring. Check the harness and any guard across the full manual motion. The old wire paths need rechecking with these new parts.
4. With a catcher in place, start with small displacements. Compare release from both directions and watch for hard contact, rebound, rubbing or creep. Record rest angle and peak travel with and without the harness. Increase toward ±8° only after smaller releases are controlled. Any contact, uncontrolled swing or binding is a failed trial.
5. Confirm the offset [face installation path](Access.txt) with real leads. The nominal CAD approach still has 1.5 mm minimum prior to seating. Validate the cutoff, homing, guards, drive reserve and stability separately before powered motion.

Reproduce the [results](results.txt) with Python 3.9 or newer by running `python3 release.py Head.csv` from this folder. The command takes no hardware actions.
