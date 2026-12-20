# Mr. Falcon • Print and assembly tracker

Updated Dec 20, 2026 at 14:18 Pacific from Bambu Studio Print History and the P1S Device screen. This is a snapshot. A successful job counts the pieces on its plate. A broken, lost or unusable piece needs a separate adjustment.

## Enclosure finish • design requirement

Prioritize a visibly round, smooth exterior on the face, rear cover and body. Before sending a shell, research the installed nozzle, actual filament and current Bambu Studio settings. Prepare and save separate sliced P1S projects for the visible parts. The existing face STLs are fit drafts made from the study mesh. Check for flat facets against the original CAD and export finer geometry if needed. Preserve all functional openings, mating edges and mounting features.

Compare orientations and use [Bambu Studio variable layer height](https://csm.bblcdn.com/hub/7c58718aaa2e40edab56efb87419a96a.pdf#page=54) to reduce visible steps on shallow curves. Tune outer wall speed and cooling for consistent sheen. Place seams and support contacts away from visible surfaces. Review actual sliced layers, speed changes, seams, support removal and eye clearances. Use the planned curved eye cutaway to assess finish in the intended material and orientation before committing to the full shell. Record the chosen settings and sample outcome here.

For all exterior components, prioritize continuous curves and smooth finish over speed and weight savings. Align part lines along natural boundaries, keep visible gaps even, and check seams in preview. Remove excess internal material where finish, fit and strength permit.

### Curved eye sample only · prepared, unsent

[Editable project](face/finish/Falcon-Eye-Light-PLA.3mf) · Sliced plate. One revision I right eye cutaway, face up, P1S 0.4 mm Bambu PLA Basic textured PEI. Adaptive 0.08–0.12 mm after first layer, rear seam, 45 mm/s outer walls, 40 mm/s monotonic top lines. Two walls and 6% gyroid preserve CAD dimensions. Estimated 1 h 42 min and 26.75 g total versus 29.32 g draft. Supersedes draft-slice. Check Studio PLA bed heat advisory before printing. No physical finish or fit result yet.

## Photo check

Bench sorting guide · Keep the slotted clamp 20 and solid two-hole bridge 21. The open bezel, grip gauge, tabbed test holder, drive coupon and hinge rig are test pieces. Recover hardware. No disposal confirmed.


Bracket identification • The bench photo shows one 12 with a bearing and cap on the shaft and one loose 11. These two form a pair. The other 12/13 from print history is unconfirmed in physical inventory. Both jobs used the same job name, but the thumbnails alone cannot establish whether the prints are identical or usable.

## PETG inventory check · Dec 20

Revision I lists 10 PETG pieces. Adding the two later caps gives 12 required pieces. Successful plates cover eight distinct pieces (01, 10–14, 20, 21), plus one usable LCD strap. One strap broke after printing. 02 and one replacement are in progress together. 03 A1 is sliced for a physical fit check, unsent. Check 02 against the bearing outer diameter and thickness. All remaining exterior parts in the list use PLA.

**Submitted to P1S, in progress** · [02 plus one replacement strap](part02/Falcon-02-Plus-One-Strap-PETG.3mf) · P1S slice · 25.05 g PETG, 1 h 5 min 10 s, 135 layers. Same bed heat advisory. Both straps share the same local CAD dimensions and hole locations. Use this combined file once. It supersedes the solo 02 slice.

## Next assembly

**Part 01 finished on the P1S at 197/197.** The builder fitted 11 and 12 to 10 finger-tight, seated the bearings, mounted the pitch motor and placed the small pulley. Final alignment pending. Check all four M3 × 12 side screw positions and bearing alignment before disturbing the working belt rig. Check the cap latches and set aside any broken ones. Keep the spare 12/13 pair together if intact.

| Part | Purpose | Need | Successful plate copies | In progress | Decision |
|---|---|---:|---:|---:|---|
| [01](part01/Falcon-01-Tray-PETG.3mf) | Base tray | 1 | 1 | 0 | FalconDrive.fs, posts up. Check flatness and post alignment after cooling. The older 01-PETG sample plate contains gauges only. |
| [02](part02/Falcon-02-Upper-Bearing-PETG.3mf) | Upper bearing plate | 1 | 0 | 1 | Superseded solo slice Dec 20. FalconDrive v28–45, posts up, 16.2 mm through seat as specified. Verify physical bearing retention during dry fit. P1S Generic PETG, textured PEI, 0.4 nozzle, 135 layers, 24.14 g, 1 h 2 min 58 s. Studio bed heat advisory at 70 °C as on straps. |
| [03](part03/Falcon-03-Yaw-A1-PETG.3mf) | Yaw deck | 1 | 0 | 0 | A1 slice unsent. One fit candidate, 26.42 g PETG, 1 h 2 min 39 s. [Clearance checks](part03/README.md). Verify dry fit before counting as usable. |
| [10](part10/README.md) | Yaw clamp that joins the brackets | 1 | 1 | 0 | Dry-fit with 11 and 12 |
| [11](part11/11-Motor.stl) | Motor bracket | 1 | 1 | 0 | Use existing |
| 12 | Opposite bracket | 1 | 2 | 0 | One potential spare |
| 13 | Sliding cap for 12 | 1 | 2 | 0 | One potential spare |
| [14](part11/14-Cap.stl) | Sliding cap for 11 | 1 | 1 | 0 | Use existing |
| 20 | Pitch clamp | 1 | 1 | 0 | Dry-fit with 21 |
| 21 | Head bridge | 1 | 1 | 0 | Pilot centers match 20 mm head screw spacing | 
| [Face](face/Falcon-Face-PLA.stl) | PLA front with crown mount | 1 | 0 | 0 | Validate eye and support removal first |
| [Back](face/Falcon-Back-PLA.stl) | PLA service cover | 1 | 0 | 0 | Trial split plane down |
| LCD straps | Left and right PETG | 2 | 2 | 1 | One broken, one usable. Replacement included with 02. [One of each](face/Falcon-LCD-Straps-PETG.3mf) submitted together. The Dec 18 PLA-profile strap is a test piece. Paired slice has 15 layers, 1.93 g, 12 min 18 s. Same Generic PETG profile as 01. Observe Studio bed heat advisory. |

The Dec 18 Eyes-Grip plate contained one sample eye seat, one test strap and one grip gauge with a PLA Basic profile. The Bezel plate was a separate optical sample. Neither is a finished face. The [curved eye cutaway](face/README.md) is a new unsent test section from the actual face. No additional prototype seat is needed.

Parts 20 and 21 finished together and the builder collected them Dec 20. 20 and 21 dry-fit reported. The [20 and 21 plate](parts20-21/Falcon-20-21-PETG.3mf) contains one each for fit testing from FalconDrive.fs. Studio preview gives 1 h 2 min, 31.53 g PETG and 170 layers. The 4.98 mm rod binds in the bearings. Physical fork and shaft fit remain unresolved. The face and rear cover meshes are prepared, unsliced. P1S finished straps at 15/15. Print History still starts at Dec 19.

## P1S job history

Times are Bambu job timestamps. Count a plate once for each part it contains.

| Date and time | Bambu job | Contents | Result |
|---|---|---|---|
| Dec 20, ~14:18 submission | Falcon-02-Plus-One-Strap-PETG | 02 × 1 and replacement LCD strap × 1 | Studio sent 100%, P1S downloading. Completion pending. |
| Dec 20, ~13:55 submission | Falcon-LCD-Straps-PETG | Left × 1 and right × 1 | Device finished 15/15. The builder reported one broken after printing, leaving one usable. |
| Dec 20, 12:08 | Falcon-01-Tray-PETG | 01 × 1 | Device shows Finished at 100%, 197/197. Plate cleared before straps. History still starts at Dec 19. 197 layers, 37.72 g PETG, 1 h 34 min estimate. |
| Dec 19, 19:34 | Falcon-20-21-PETG | 20 × 1 and 21 × 1 | Success, 170/170 layers, collected Dec 20 |
| Dec 19, 18:06 | Falcon-10-PETG | 10 × 1 | Success, 120/120 layers |
| Dec 19, 17:07 | Falcon-Neck-11-PETG | 11 × 1 and 14 × 1 | Success |
| Dec 18, 18:34 | Falcon-Neck-12-PETG | 12 × 1 and 13 × 1 | Success |
| Dec 18, 17:17 | Falcon-Neck-12-PETG | 12 × 1 and 13 × 1 | Success |

### Successful fit and prototype jobs

These are separate from the final assembly counts. The two Drive versions are distinct revisions.

| Date | Bambu job and time |
|---|---|
| Dec 18 | Falcon-Bezel-P1S 15:41 · Falcon-Eyes-Grip-P1S 14:09 · Falcon-Drive-V2-P1S 12:57 |
| Dec 18 | Falcon-Motor-Fit-P1S 12:14 · Falcon-Drive-P1S 10:15 · Falcon-Slide-P1S 09:44 · Falcon-Retainer-P1S 08:50 |
| Dec 17 | Falcon-Hinge-P1S 18:46 · Falcon-Gauge-P1S 17:42 |

## Reference

[Assembly sequence](../history/2026-12-12/outputs/Falcon-Prep/build/Build.md) · [Revision I parts](../history/2026-12-12/outputs/Falcon-Prep/build/Printed-parts.csv) · [12 and 13 plate](../history/2026-12-12/outputs/Falcon-Prep/neck/Falcon-Neck-12-PETG.3mf) · [11 and 14 plate](part11/Falcon-Neck-11-PETG.3mf)

The neck plates use the later sliding caps. The earlier bill of materials omits those caps. Check revisions before counting interchangeable pieces.

## Electronics fit hold • Dec 20

The project requires standalone wall power and Wi-Fi for live OpenAI conversations. Reserve the mic, speaker, amplifier, controller, cable bends, mounts and protected power inlet before finalizing shells. [A0 carrier](pcb/Design.md) is review only. The old laptop audio assumption is superseded. A0 has no approved mounting scheme. No revised part was submitted or printed. Do not duplicate 01 based on this study.

### Dec 20 · A1 mechanical update

[A1](pcb/A1/README.md) supersedes A0 for review. The 03 print candidate includes the 2.7 mm trim with the revised motor pattern. Rail and Arch remain study mounts outside the current production list. The electronics and enclosure holds remain in effect. No PCB order or 03 submission.
