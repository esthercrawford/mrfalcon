# H1 · Hidden leg and paw attachments

**Prototype under review. Keep the two existing forelegs.** All four paws now attach directly to the robot. They are decorative. The tray pads still support the weight. Hold the old haunch slices and all production prints until the relevant fit tests pass. No holes are required in the existing forelegs.

```text
Each side, seen from inside the body

 FRONT CHEST v445                         REAR CHEST v443
   │                                        │
   ├── two hidden bond ports ── foreleg     └── two sleeved pins ── haunch
   │                              │                                  ↑
   ├── one fixed dowel ────── front paw                      remove second
   │                        (bonded seat)
   └── two sleeved pins ───── hind paw  ← remove first
```

### Bench sequence

1. Check the two trial pieces described below. Confirm the pin anchors, sleeve fit, release and retention on matching stock before committing parts. Dry-fit everything without electronics. Check all trim against the actual chest with the tray in place.
2. Match each foreleg to the paw on its side. Hold the paw upright. Start the leg about 22 mm up and 7.7 mm toward the rear from its final position. Move **down and toward the toes**. The revised inner wall clears that path. No twisting or pressure. Use a temporary 0.28 mm spacer under the leg during alignment. The leg and paw are a fixed pair after bonding.
3. Each front paw takes a 3 × 8 mm smooth dowel in its rear heel. Locate the pin parallel to Y with its ends at Y −49.2 and −41.2 at X ±30, Z 6.5. Use the chest for alignment. Keep the paw sole and shell base level on the same flat surface. The front chest has a 3.7 mm receiver on each side. Verify the pins clear the tray and rails.
4. Only after proving service access, use a gap-filling adhesive tested on the actual PLA and pin stock. Bond each front paw to its pin, the pin to the front chest, and the leg to the paw floor. Align both assemblies before cure. The two 4 mm ports per leg allow bonding from inside the front shell at X ±33, Z 32 and X ±39, Z 54. Keep the inner wall flush. The 0.5 mm shift toward the toes is the assembly allowance. Keep glue off exterior edges and electronics. These front units stay with the removable front chest.
5. Install the haunches first, then the hind paws. Each has two 3.35 mm blind seats for bonded 3 × 8 mm smooth pins, parallel to X. Seat each 4.25 mm from the local surface at the centerline, leaving 3.75 mm projecting. Trial soft tubing bushings in the shell only. Trim the outer ends to follow the curved wall and keep the bore clear. Push the pins straight inward. Avoid any bond between pins and sleeves, across the seam, or between paws and haunches.
6. To open the body, pull each hind paw straight out to the side, then its haunch. The reverse order traps the haunch behind the paw. Check unplugging, tray screw access, wiring and shell separation with the full package before any permanent front bonds.

### Interfaces and test stock

Dimensions in mm. Use +Y toward the rear, +Z up. Left is negative X. Each solid in [H1](H1/) has BREP and STL exports in assembly coordinates. Seat on the bed and verify orientation separately when slicing. These are unsliced solids.

| Files | Source | New features |
|---|---|---|
| front | v445 | Four adhesive ports, two heel pin receivers and four hind paw sleeve holes |
| rear | v443 | Four haunch sleeve holes |
| L/R-forepaw | v467/482 | Angled socket entry, blind dowel hole and 0.5 mm forward offset |
| L/R-hind | v459/474 | Pin centers at Y,Z (−23,13) and (−11,13), 1.15 mm outward offset |
| L/R-haunch | v455/470 | Pin centers at Y,Z (42,28) and (51,56), 0.60 mm outward offset |
| Original forelegs | v463/478 | Unchanged. Position 0.5 mm forward with the paws |

Allow ten 3 × 8 mm smooth pins total and eight soft sleeves for the removable trim. Try nonmagnetic pins and 3 mm ID × 5 mm OD silicone tubing, starting with 3 mm lengths. These dimensions are trial choices. Material, shrinkage, ovality and sleeve compression affect fit. The silicone should stay captive in the shell when the pin pulls out. Reject loose pieces or parts that need force. HARFINGTON 304 stainless pins and Quickun tubing [received](../../procurement/inventory.csv). **Single-pin test passed.** The 4.85 mm center hole held the silicone sleeve through ten snug pin insertion and removal cycles. The unbonded square block slid off the pin first. The trial confirms sleeve retention only. Keep 4.85 mm for the two-pin trial. Pin bonding and sustained load remain unverified. Check the actual pins for magnetic response before use near the encoders.

**Separate trial pieces** • test-socket has one 3.35 mm blind bore. test-receiver has a 2.8 mm wall and 4.70, 4.85 and 5.00 mm holes starting at the notched end. The middle hole matches H1. Trial in the intended bore orientation with a brim on the thin bar. Test the final orientation again on a curved sample if different. Check pin pullout, sleeve migration, splits and wobble over ten removals and a sustained hold with twice the measured trim weight. If the middle hole fails, revise the chest holes and repeat. Check a full two-pin fit before approval. Never carry the robot by its trim.

### Reproduce and review

Run from this directory with Python 3.12 and the versions in requirements.txt. Run `python build.py`, `python gauge.py`, `python check.py` and `python feet.py`. The source solids come from the archived I study. The files here supersede its cosmetic interfaces only. Keep the shell changes when integrating later audio, A3 and wiring work.

[Checks](checks.txt) report peak interference volume in cubic mm and the corresponding sampled travel in mm, then blind cap measurements. The insertion tests use discrete mesh positions. They do not certify printed tolerances, glue strength, flexible retention, tipping, cable access or full A3 clearance. Reconfirm the electronics, speaker and service path before releasing either shell.

### H1 curved two-pin trial

[One P1S sample pair](Falcon-H1-TwoPin-PLA.3mf) · [Generate and check](two_pin.py) with the H1 environment from this folder. The script clips the actual H1 rear and right haunch at Y 35–58 and Z 20–62 mm. It preserves both mating surfaces, both pin depths, the 0.60 mm nominal gap and the X insertion direction. The two centers differ by 9 mm in Y and 28 mm in Z (29.41 mm apart). Production geometry is unchanged.

1. Remove the brims. Keep both textured bottom edges down and bring the pieces together in the same orientation as printed. The thin receiver is on the left. Its two through holes take the silicone. The thick right piece has two blind seats for the pins.
2. Dry fit first. Use two 3 × 8 mm pins and two trial lengths of 3 mm ID × 5 mm OD tubing. Start with 3 mm sleeves and trim to the local curve. Aim for 3.75 mm of pin projecting from the local surface at each centerline. The 4.60 mm blind holes include 0.35 mm extra depth. Do not bottom out the pins. Check alignment straight along X without forcing the pair.
3. For retention testing, bond the pins only in the thick sample using adhesive proven on this PLA and metal. Keep the receiver separate until fully cured. Keep glue off the exposed pins and sleeves. The first dry gauge let go at the pin anchor.
4. Insert and remove together ten times. Reject loose pins, sleeve movement, splitting, binding or wobble. Check sustained retention at twice the measured full trim weight before release. Record the load and duration. This small sample alone cannot validate full shell access or the final print orientation.
