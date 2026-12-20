# Mr Falcon · First build

**18 Dec · Head tilt revision** — [Test the removable bearing caps](retention/README.md) before printing the fork. Add two PETG caps and four low-head M3 × 6 screws to earlier estimates.

**Revision I  /  12 December 2026**  
**Start with the Monday checklist.** Run the encoder reader and choose **Rehearse a trial** for a guided dry run. See [setup and board selection](monday/Setup.md) before flashing anything. Hold the complete drive gauge test for the small pulleys and the full lamp test for the strip. Keep the neck unpowered.

Open Revision I baseline · Watch the 38-second walkthrough · Explore the parts · [Try the controls](console/index.html) · [Read the assembly sequence](build/Build.md)

[Meet Mr Falcon](friend/README.md) · Offline personality demo · [Live chat on this laptop](http://127.0.0.1:8794/)

## Conversation and eyes · December 13

[Open the companion](http://127.0.0.1:8794/) · Start on Mac · Offline rehearsal · [How to test physical eyes](friend/README.md)

Click **Try a conversation** to rehearse without a microphone or billable request. The optional USB link is for the verified eyes-only build, after standalone panel checks. The lamp and neck remain simulated in chat.

## Eye rehearsal

Watch the eye routine · [Two bench trials](controller/Eyes.md) · [Record timing and fit](controller/Eye-trials.csv)

You can play the video offline. The separate USB test requires checked displays and the eyes-only firmware. No changes to Onshape or the hardware order.

## New · Receiving and shaft sensors

Latest Onshape sensor study · Order changes and returns · Receiving sheet

Keep the 1.28 inch Teyleten screens. Set aside the 0.71 inch Waveshare module. The encoder boards and targets in FalconSense are reference volumes. Mounts, connectors, isolation and wiring still need design work.

## New · Head motion lab

Run a virtual power cut · [Review the revised timing](motion/README.md) · [Test results](motion/Test-results.txt)

The drive simulation adds a center check and manual arming. The new timing slows turns and longer nods, keeping the double poke unchanged. A fault cancels the gesture. The physical controller has no motor output. The ordinary console still uses the original pose timing.

## New · Test the controls

[Try the console](console/index.html) · [First power sequence](Bench.md) · [Software checks](controller/Checks.md) · [Dimmer recording sheet](controller/Dimmer.csv)

Try Poke poke, wait for the preview to finish and choose Preview targets to see the alignment pattern. The laptop can rehearse this without a board. Start with the bare-board bench build when the hardware arrives. No motors are enabled.

## New · Motor access with belts fitted

Current drive study in Onshape · Compare the two layouts · [Gauge and bench steps](drive/README.md) · [Record the hardware](drive/Measurements.csv)

FalconDrive continues the cradle study and rotates both motors 45° to expose the screws during belt adjustment. Use this study for the drive interfaces. The walkthrough and older assembly tables still show Revision I. Check the small pulley diameter and driver before printing plate 04. Keep both motors disconnected.

## New · Passive head return and mount stiffness

Open the cradle in Onshape · Simulate a power cut · [Inspect the FEA](fea/README.md) · [Check assembly and hardware](support/README.md)

The cradle branches from the optics study. It adds an angled spring and two pivot mounts. The local bending estimate is small. The screw stack, damping and cable torque remain unverified. The STEP cutouts are analysis geometry only. Keep the head restrained and motors disconnected.

## Removable light study

Inspect the Onshape branch · Run the five-point light test · [Fit and balance report](optics/README.md) · Inspect all 145 sliced layers

Two screws under the chin would release the light. Start with the original strip on a stand. The focused module is still a proposed envelope. Test it at 3° up once a candidate is available. The trial changes the head setback, bezel, spreader, bosses and fastener count. Keep these changes together. The video, controller and general assembly guide below describe the Revision I baseline.

## First session with parts

1. **Identify the hardware.** Check receiving against the 40 order lines. Record board variants, connector locations, shaft diameters, screw sizes and weights on the [measurement sheet](checks/Measurements.csv). Photograph the labels and board edges alongside a ruler. Orders total $542.90 before any credits against the $575 cap. See receiving decisions.
2. **Test the light before committing to a muzzle.** Print the test grid at actual size on Letter or A4. Verify the 100 mm bar. Start with the intact strip on its own controls. Use an external stand and a lux meter. Check the permitted segment length before any cut. For a representative test, isolate the output from the intended segment and lens. The whole roll cannot predict a small module's performance. Measure the light added at all five marks and record temperature and mass. See the optics and power review and calculator.
3. **Preview two sample plates.** Start with [black PETG](build/01-PETG.stl) for bearing, shaft and eye fit. Follow with [bone PLA](build/02-PLA.stl) for the face material. The 100 cross sections show closed regions. Inspect the horizontal bores around PETG layers 40–44 in the actual slicer. An independent slice succeeded. The final Bambu printer and material preview is pending. Follow [the print guide](build/Print.md) before printing.
4. **Dry-fit and weigh.** Work from [Build](build/Build.md), [the fastener list](build/Fasteners.csv) and [the cable layout](checks/Routing.md). Check the display seats, both lead exits, screw access and stops. Restrain a dummy head while checking the arc and cable pull. Use a copy of [Head.csv](checks/Head.csv) with measured grams and absolute center coordinates, then run `python3 checks/balance.py my-copy.csv` from this directory.
5. **Bring up the electronics in stages.** Follow [Bench](Bench.md) and the [electrical checklist](electrical/bench.csv). Start with a bare, identified board. Keep motor drivers disconnected and use one verified power source at a time. All four controller builds leave the motors disabled. Check the real pinout and loads before enabling the eyes and dimmer.

## Decisions that still depend on tests

| Question | Current evidence | Decision |
|---|---|---|
| Will it light a notebook? | The proposed strip and diffuser at the reading angle predict 91 lux at center and 26 at either far corner. The project targets are 300 and 150. | Try a more focused optic on the stand if the strip falls short. Confirm glare, temperature, power and mass before choosing a module or cutting the face. |
| Is the head too heavy? | The baseline estimate is 437 g and 3.86 mN·m peak gravity torque over the commanded nod. Across the wider −10° to +12° check, 5.73 mN·m rises to 7.32 with just 5 g added at the lamp. | Keep added mass near the pivot. Rebalance in Onshape if measured static torque exceeds 7 mN·m. Check [running loads and stability](dynamics/Review.md) separately. |
| Will he stay upright? | The estimated mass center sits about 6.3 mm above the pivot. The head can fall toward a stop on loss of power. The base is sensitive to a pull. | Develop and verify passive support and a stable base. Restrain the mockup. Resolve homing, guards, driver current, independent cutoff and loss of power before powered motion. |
| Can the face be serviced? | A straight slide hits the drive. Fourteen sampled positions along the revised approach left at least 1.5 mm before seating. | Fit the eyes to the face first. Approach 6 mm to the right and 1.5 mm high, recenter 7 mm short, slide home and lower. Verify by hand with leads and tools. Fit removable hair last. |

## What changed in the CAD

The Revision I workspace is the source of truth. It contains a parametric Part Studio with 110 solids including hardware references. Assembly mates are still outstanding. The saved feature was read back and matched the tested source. Keep edits there and regenerate downstream files after changes. The separate display gauge is unchanged.

- Corrected the head and chest seam overlaps to nominal 0.4 mm gaps. Moved the tray fasteners, relieved the heads and narrowed the adjacent ribs. Split the collar for service and moved the tag forward 7 mm. The tag still needs a physical mount and switch interface.
- Added clamp screw and stop references. The narrower slot now catches at about ±13.74° in the nominal model, ahead of the earlier collision. Check pin engagement and strength on real parts.
- The [Onshape sweep](checks/sweep-I.txt) sampled 99 head/body combinations at ±8° nod and ±15° turn. Minimum gaps were 7.24 mm to the body, 3.20 mm to the fork at nine nod positions and 2.45 mm to selected drive parts at neutral. These are sampled rigid gaps. Wiring, tolerances and flex require separate checks. Compare the [original approach](checks/Approach.csv) and [new offset path](checks/offset-I.txt).
- The video, tool study, dynamics and cable calculations use the 109-body study before the collar split and tag move. The video is captioned and silent. Its exploded offsets illustrate part groups. Use the assembly guide for installation. The local viewer uses a reconstructed 110-body mesh with approximate trim and lens. Its script was syntax-checked. Live WebGL interaction remains unverified.

## Try his personality offline

Open [the console](console/index.html) and try Morning, Poke, Read and Quiet. The double poke moves the whole head on an arc over 5.26 seconds. Reading raises the head 8°. A future tag tap toggles light and a hold adjusts brightness. The offline preview and firmware use one motion axis at a time. Eye animations and poses are simulated until tested on the bench.

The bench, lamp, eyes and optics firmware compiled. The [simulated bench checks](controller/Checks.md) passed in each configuration. Controller logic, console simulation, mocked server requests, mechanical calculations and electrical checks passed. Microphone, USB, live conversation, real dimming, motion and acoustic performance remain untested. The optional wake phrase prepares a draft. It cannot command a motor. Keep automatic motion off.

## Before releasing full prints

- [ ] Record measured interfaces, verified optics and the head mass distribution in the Onshape design. Recheck [critical fits](build/Stack-checks.csv), [driver access](build/Tool-paths-I.csv) and [failure risks](build/Risks.md).
- [ ] Close the remaining design work on the lens seat, wiring restraints, tag, trim, guards, passive head support, base stability and power isolation. Demonstrate assembly and service without trapped wires or inaccessible fasteners.
- [ ] Under supervision, finish the [acceptance log](checks/Bench.csv) on a restrained test fixture after the protection and current-limit checks. Verify quiet starts, low-speed motion, stopping and power loss. Recheck the final material and printer profiles before releasing the enclosure.
