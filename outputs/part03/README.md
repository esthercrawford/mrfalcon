# 03 · A1 yaw deck fit candidate

[Editable plate](Falcon-03-Yaw-A1-PETG.3mf) · P1S slice · [Assembly STEP](03-FalconDrive-A1.step) · [Print STL](03-FalconDrive-A1.stl)

One deck only. Generic PETG, textured PEI, 0.4 mm nozzle, 0.20 mm layers, four walls, 30% infill. 98 sliced layers including supports, 26.42 g, 1 h 2 min 39 s. Studio flags the same 70 °C bed advisory as 02. The motor recess faces the bed. Remove the snug support from this recess before fitting the motor. Inspect the seating surface and clear all four slots.

## Clearance calculation

Rebuilt FalconDrive v46–78 including the v833–836 tab, 45° motor layout, 15.5 mm square, 14.4 mm boss slot, 2.4 mm motor floor and 16.2 mm bearing bore. Kept the assembly origin. The old A1 STEP study used an earlier deck. This file cuts the current right edge from X 40 to 37.3 mm. The uncut deck intersects the A1 control board by 105.75 mm³. [Checks](checks.txt) cover 57 packaging envelopes, Rail and Arch solids and 190 solder projections.

| Nearest item | Nominal gap |
|---|---:|
| Rear Arch | 1.00 mm |
| C3/C4 solder ends assuming 1.15 mm projection | 1.15 mm |
| Control PCB | 2.30 mm |
| Power PCB | 6.00 mm |

The trim removes 3.3% of deck volume. The full contact areas of the eight posts remain, with 0.55 mm beyond the closest upper post and 0.80 mm beyond the closest tray post. Minimum right edge ligament from the 3.5 mm holes is 3.55 mm. Motor slot and head checks use nominal M2 shanks and 3.7 mm diameter heads at center and ±1 mm. Minimum geometric overlap of 2.30 mm² per head agrees with the conservative lower bound of 2.26 mm² for a long slot. This does not establish strength or screw torque.

## Unpowered fit check

Dry-fit to 01 and 02. Confirm flat seating, no cracks or flex around the right posts, free bearing rotation, motor screw seating and belt alignment. Check real pin lengths, fasteners, harness movement and access with the final board mockup before installing electronics. The cable exits were checked as boxes only. Neither stiffness under load nor the final wiring and PCB mounts have been validated. Keep the [A1 review hold](../pcb/A1/Independent-review.md).

## Future Part 03 study · on hold

Both yaw bearings slipped downward under the neck's weight. The round motor boss was hard to seat in A1, although the builder got it seated and the screws fit. Keep the four motor screw slots identical to A1. Part 02 still needs its own retention review because it supports the upper collar.

[CadQuery study](future_seat.py) uses the released A1 STEP as its input. Run `python outputs/part03/future_seat.py` from the repo root with CadQuery installed. It checks an in-memory solid only. All dimensions below are in mm.

| Feature | A1 | Future candidate |
|---|---|---|
| Four motor screw slots | 2.5 × 4.5, 15.5 square rotated 45° | Identical centers, orientation, profile and 2.4 floor |
| Center opening for the round boss | 14.4 × 16.4 | 15.0 × 16.3, wider across the short axis |
| Bearing seat | 16.2 through | Same seat plus underside lip, OD 20, ID 14.6, height 1.6 |

The nominal 16 × 5 bearing stays at Z42–47. The lip overlaps its perimeter by 0.7 radially when centered. The 10 OD collar clears the opening. The lip only limits downward movement. Check the actual outer race width and shield clearance before release.

The oval uses ±0.65 center travel to leave 0.56 of plastic at the closest screw slots. A 15-wide oval with ±1 would leave only 0.21. The screw slots themselves retain their full travel. Check the actual boss diameter and required belt tension range before choosing final dimensions. The test uses a hypothetical 14.4 boss. It checks four unchanged slot profiles with a 0.4 border against A1, plus screw and boss fit at center and both trial offsets. Minimum modeled screw head contact is 2.298 mm².

Keep this study on hold until the wall survives slicing, the motor seats flat, the belt tracks across the required adjustment range, and the bearing remains seated and spins freely under load. Recheck PCB, sensor and tool clearance below the deck. No new plate, job or replacement is scheduled.
