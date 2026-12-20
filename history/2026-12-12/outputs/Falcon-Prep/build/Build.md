# Mr Falcon · Assembly and manufacturing review

**18 Dec · Head tilt revision** — [Test the removable bearing caps](../retention/README.md) before printing the fork. Add two PETG caps and four low-head M3 × 6 screws to earlier estimates.

**Revision I · 12 December 2026 · dry-fit plan**  
Only fit samples are ready for a printer-specific preview. See the [drive gauge](../drive/README.md) for the revised motor interfaces. The main parts still need measured interfaces, assembly checks and design updates. Use [the project index](../START.md) to open the current Onshape workspace. Tool paths and material estimates refer to the 109-body I study before splitting the collar and relocating the tag. Keep these trim parts off during fit trials. Check current Onshape geometry before using any placement below.

[Plate instructions](Print.md) · Receiving list · [39 fasteners](Fasteners.csv) · [Driver paths](Tool-paths-I.csv) · [Tolerance study](Stack-checks.csv) · [Failure review](Risks.md)

Exploded yaw stack, pitch assembly, displays and head service

**Secure the base to a bench fixture for mechanical trials.** The four-foot layout below is a fit study. Its predicted forward tipping margin is too small to rely on during operation. See the [stability and drive review](../dynamics/Review.md) and electrical release checks.

### First session

1. Check the 40 order lines against the day plan. Separate return candidates before opening anything. Check the metric screw kit by **under-head length**. The model calls for 8 M2 × 5, 4 M3 × 8, 16 M3 × 12 and 11 M3 × 16. The two stops and three pinch screws are included. Set aside two spares of each size if available. Pulley grub screws, shaft-collar hardware, electrical supports, guards, service covers for new features and future trim retainers are additional.
2. Check calipers, square, straight hex drivers, suitable taps including a bottoming tap if needed, files, clamps for a supported test fixture, and a scale. Check shop supplies for thin insulating pads, nonconductive shims, ties, strain relief and four matching feet. The order list alone does not establish supply or suitability.
3. Print the [samples](Print.md), record dimensions in [Measurements](../checks/Measurements.csv) and dry-fit both LCDs without force. Fit each real screw to a matching coupon first. Use no torque value until screw, thread type and printed joint have been proved. Seat to contact by hand. Stop on bottoming, cracking, spinning threads or bending.
4. Check motor shafts, tapped depths, bearing fit, collars, pulley hubs, belt path and wiring with loose parts. Return measured values to Onshape. Cut neither shaft until the complete stack is checked. Drive electronics stay disconnected during these checks.

### Before hand assembly

All dimensions are millimetres. +X points toward the pitch motor cheek, +Y toward the rear and +Z up. Driver directions below refer to that frame. Use a separate support to hold the head or fork during service. Keep the wire ends free and identified until a physical routing rehearsal confirms connector passage. Avoid permanent bonds on access joints.

| I design correction | Evidence and remaining work |
|---|---|
| Chest and head shell splits | H had 0.40 overlap at each split. I has 0.40 nominal air gap. Preserve the gap with measured, removable lands at the rear head bolts. Check shell fit on a flat plate. |
| Tray posts against body ribs | I moves lug centers to X ±22 and narrows them to 9.4. Next to the Ø9 posts at X ±32 this leaves 0.80 in X. Check both slide paths before mounting electronics. |
| Tray bolt heads | Ø7 reliefs raise the under-head seats to Z3.5. A 3 mm head ends at Z0.5 before adding feet. Verify actual heads, warp, screw access and pad compression. |
| Clamp and stop screws | I includes all five. The stops have 11 mm of exposed shank. Inspect real projection and contact depth. The independent travel sensing and motor cutoff still require hardware development. |

### Dry assembly after design release

**1 · Prepare both motors.** Fit the yaw motor below deck 03 and the pitch motor inside right cheek 11. Start the four M2 × 5 screws per motor from the recessed side. A 2.4 floor leaves 2.6 nominal engagement. Compare actual usable thread depth with measured protrusion. Revision I blocks two screws per motor. FalconDrive rotates both motor patterns by 45°. Check all four screws per motor before adding plate 02 or the head covers. Prove tool access and plan the pulley sequence before tensioning. If a fastener becomes inaccessible, stop and revise the tension procedure or tool access. Do not force a belt over a flange.

**2 · Build the yaw stack.** Seat the two yaw bearings in deck 03 and upper plate 02. Confirm outer-race retention and check for inner-race drag. Trial the lower collar, yaw shaft, 60T and 20T with belt as a loose assembly. The small hub faces the motor, the large hub points away. Check pulley screw location against the actual shaft flat. Align the belt planes, then check tracking by hand. Use the four outer M3 × 12 screws at X ±32, Y −19 and +39 to seat the deck onto tray 01 before the upper plate blocks all four tools.

**3 · Seat the upper plate.** Thread the yaw stop M3 × 16 upward from below at Y +32 before lowering 02. Its driver line subsequently crosses the motor and tray. Pass the harness through the intended openings. Mount 02 with four M3 × 12 down the deep Ø7 wells at X ±32, Y −8 and +26. Use a straight driver with a narrow reach of at least 20 mm before its bulky shoulder. Check each seat. Fit the upper collar and verify free motion with minimal endplay and no bearing preload.

**4 · Build the fork away from the body.** Trial both cheeks against yaw clamp 10 with four M3 × 12 from the sides. With pitch bearings seated, check that a straight rod passes through both without force. Remove the right cheek to load pitch clamp 20 and its inner collar. Retain the left collar outside the left cheek. The clamp slit faces the nose. Align and tighten the two M3 × 16 pinch screws from below with the head off. Fit the pitch drive, belt and shaft hardware, then recheck free motion. Install the pitch stop from the left at Y −35, Z205 with its tip inside the clamp window. Confirm that stop and both collars clear the moving parts.

**5 · Join the fork and base.** Locate yaw clamp 10 at Z82 on its lower face. Trial a removable 2 mm setup spacer above the upper collar. Engage the yaw stop with the rear tongue and seat the single M3 × 16 pinch screw from the left. Remove the spacer and check rotation manually. Mark the shafts and hubs for later slip checks. Dry-fit the chest halves front and rear. The sampled approach checked 11 increments against selected structure and found no penetration. The shell must come off again for service. Keep the collar, tag, guards and cosmetic trim separate until their installation and retention have been proved.

Foot pad locations and four-step face insertion

**6 · Feet and chest.** Use four tray M3 × 12 screws from the underside at X ±22, Y −22 and +47. Start all four before tightening. Trial four Ø8 pads under the tray at X ±32, Y −25 and +47. Target 4 mm **compressed** thickness. The tray bottom at Z2.5 then places the desk at Z−1.5. Verify all pads carry load together, the paws and shell clear the desk, and tools reach the screws. Recalculate support and tipping margin if any pad moves.

**7 · Populate the open face.** From behind, check that each display tab points up and its header can be unplugged. Confirm glass, ribbon and solder joints carry no clamping load. Test insulating pad footprints on bare, supported PCB. Place the relieved side of each PETG strap toward the board. Attach each with two M3 × 8 and check that its ends bear on the bosses. The driver path for each screw is blocked after face installation. Check wiring and display operation separately before closing.

**8 · Install the face with an offset.** Stage bridge 21 on clamp 20 with both hole centers aligned and a removable fixture to prevent sliding. The straight-on path can hit the pitch pulley. Hold the head at neutral. With the drive supported and leads temporarily clear, move the face assembly from the front as follows. The sequence uses offsets relative to its final seated position.

| Step | X | Y | Z | Move |
|---|---:|---:|---:|---|
| Start | +6 | −100 | +1.5 | Keep the rear cover, crown screws and tufts off. |
| Approach | +6 | −7 | +1.5 | Move toward the rear. Protect the LCD plugs. |
| Center | 0 | −7 | +1.5 | Shift left 6 mm while staying 7 mm forward. |
| Align | 0 | 0 | +1.5 | Move the final 7 mm toward the rear. |
| Seat | 0 | 0 | 0 | Lower onto the bridge without using screws to pull parts together. |

All 14 open positions were checked in Onshape with the face, eyes, ears and muzzle against the selected drive group. Minimum sampled gap was 1.50 before seating. Actual insertion between samples, cable motion and the bridge-holding fixture need a bench trial. Reverse this sequence to service the eyes or pitch drive.

**9 · Close and prove service.** Insert two M3 × 16 down the crown wells. Place hard, removable shim lands matching the measured rear joint gap, starting from 0.4 mm at the four seats. Do not bend the seam closed. Fit the rear cover with four M3 × 16 at X ±54, Z170 and 207. Remove and refit it once to check the disconnect path. Fit removable hair last. Keep ears removable if they obstruct a driver. Avoid attaching a haunch, collar or other trim across both chest halves.

### How to read the checks

The [tool study](Tool-paths-I.csv) uses the neutral local CAD reconstruction. It projects each mesh onto a straight cylindrical shank 0.2 to 100 mm beyond the modeled screw head. Shank diameters of 3, 4 or 5 mm are assumptions. Candidate triangles are clipped by their depth bounds, so near-end hits can be conservative. **31 of 39** driver lines have possible obstructions with everything assembled. The eight open lines are the four rear cover screws and four underside tray screws. Handles, bit changes, unplugging and withdrawal of loose hardware require physical verification.

[Stack checks](Stack-checks.csv) use deliberately simple, additive screening allowances. Typical trial inputs are ±0.15 per printed dimension or axis location, ±0.20 screw length, ±0.02 on bearing or shaft diameter, and 0.05 coating per face where noted. These are sensitivity assumptions. Replace them with measured parts and printer variation. Screw engagement means overlap of cylindrical envelopes, before thread runout. Negative clearance or unknown engagement is a hold for that joint. Confirm clamping and repeated removal on sacrificial coupons.

The drawings are orthographic views of selected geometry reconstructed from I, with colors and spacing chosen for access review. The analytic loft reconstruction and display proxies can differ from the Onshape solids. Reference hardware, displayed pixels, cable envelopes and the illustrative lens stay out of fabrication exports.
