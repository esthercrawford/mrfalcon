# Mr Falcon · Sample plates and print plan

**Start with the two fit plates after a printer-specific preview.** The optional trial bezel has its own plate. For the revised motor mounts, measure the small pulley and follow the [04-Drive instructions](../drive/README.md) before printing the extra PETG sample. These are millimetre STL groups with fixed positions. Open each on its own plate as one model, flat face down at Z0. Keep the supplied orientation and spacing. A slice file or printer command is not included.

| Plate | Material | Parts | Extents in mm | Plastic | Planning time |
|---|---|---|---|---:|---:|
| [01](01-PETG.stl) | Black PETG | Bearing, shaft, LCD seat and strap | 150 × 89.5 × 12 | 34.8 g | 1 h 39 to 3 h 11 |
| [02](02-PLA.stl) | Bone PLA | LCD seat and color sample | 119 × 53.5 × 8 | 16.5 g | 40 min to 1 h 22 |

**Start with plate 01.** On the lower row, the bearing holes are at left and the shaft gauge at right. The new eye seat and small strap occupy the upper row. On plate 02 the seat is at left. Repeat the finish sample in muted brown separately if needed. These are the same test geometries as the individual [checks](../checks) files. Avoid duplicating them.

1. Use the correct machine, actual spool profile and 0.4 nozzle. Start with 0.20 layers, four perimeters, five bottom and top layers, 30% gyroid and no additional compensation. Preview without support, watching the horizontal shaft holes and top of the strap relief. Reject a slice that fills a bore, joins samples or leaves unsupported islands. Keep the strap relief upward during print and turn it toward the board for fitting.
2. Use the intended production printer. Let the parts cool. Remove loose strings without enlarging the holes. Record spool, orientation, slicer settings and actual dimensions. Leave bearing and screw interfaces unpainted. Repeat the seat with the final face material, local wall count and screw orientation before relying on thread tests.
3. From the notch, the three 625 bearing seats are 16.05, 16.20 and 16.35 mm. With the rod coupon notch at left and larger holes above, the vertical series is 5.00, 5.05, 5.15, 5.25, 5.35. The horizontal series starts at 5.05. Test the smallest free hand fit without rock. Verify the window, upper tab and clearance on both LCDs. Follow [the measurement instructions](../Bench.md).

### How the estimate was made

Inspect the independent model cross sections or [download the layer table](layers.csv). All 100 sections at 0.20 mm spacing were closed, with zero new detached regions after layer one. Check PETG layers 40–44 around the horizontal bores. Layer 44 has about 92 mm² outside a 0.20 mm expansion of the preceding section. The integral of the sections agreed with both mesh volumes within 0.4%. This check cannot predict bridging success, extrusion paths, compensation, flow or surface finish.

The installed Bambu Studio 2.05.00.66 command-line process exited with a segmentation fault during plate initialization. No job was sent. A manual **slicer layer preview is pending**. An independent PrusaSlicer 2.9.8 run succeeded on all three STLs. Inspect the extrusion paths or [open the layer table](Toolpaths.csv). No machine commands are provided.

| Generic slice | Layers | Calculated mass | Generic time | Review |
|---|---:|---:|---:|---|
| PETG gauges | 60 | 37.89 g | 4 h 09 | Inspect shaft roofs on 43–44 |
| PLA samples | 40 | 17.84 g | 1 h 49 | Check coverage over infill on 8 |
| [Trial PETG bezel](../optics/03-Bezel.stl) | 45 | 3.50 g | 27 min | Check screw recesses on 20 |

Use the generic masses for material planning until the actual profile is available. The earlier estimates above come from geometry alone. The generic slice used a 256 mm square bed, 0.4 mm nozzle, 0.20 mm layers including the first layer, four walls, five top and bottom layers, 30% gyroid, no support, no brim and no elephant foot compensation. Machine acceleration, temperature, flow and cooling were not qualified. Slice again in the correct Bambu profile. Review the overhangs, small features and first-layer fit before printing. The bezel is a separate unpowered coupon for the [optical trial](../optics/README.md).

Both grouped STL files have closed components on the same bed plane. [Sample geometry calculation](estimate.py) integrates 0.10 mm sections on a 0.10 mm grid with 1.68 mm side walls, 1.0 mm skins and 30% infill. It requires NumPy, SciPy and trimesh. The [sample results](Sample-estimates.csv) compare integrated and mesh solid volumes. Densities of 1.27 g/cm³ PETG and 1.24 g/cm³ PLA are planning assumptions. Time divides the plastic volume by an assumed effective 2.5–5 mm³/s PETG or 3–7 mm³/s PLA, plus 8 min per plate. Substitute the actual slicer estimate before booking a machine. Allow extra material for purge, priming and retries.

### Planning the full set

[Printable parts](Printed-parts.csv) screens 34 potential fabrication bodies from the 109-body I study, with the original collar and tag. The small mouth detail is treated as painted. Artwork, hardware, pads and lens proxies are excluded. **These are planning numbers only.** The listed build axis is a calculation input. Use the orientations and caveats below for production review. Part mass and centroid are approximate. They can differ from Onshape mass assumptions because of infill and reconstruction.

| Material | Starting estimate | Deposition time only |
|---|---:|---:|
| PETG mechanics and straps | 201 g | 8.8–17.6 hours |
| PLA shell and trim across colors | 526 g | 16.8–39.3 hours |

The total before setup, support, waste and fit gauges is 727 g. Reserve margins by checking final slicer output for each color. The estimate uses a 0.25 mm voxel grid from a local CAD reconstruction. A ray parity test fills each solid. Continuous side shells are approximated by 1.75 PETG and 1.25 PLA, with 1 mm top and bottom skins. Remaining cores assume 30% PETG and 10% PLA. All 34 meshes had zero open rays in the sampled direction. This test does not establish manufacturability. A part's solid volume is a useful upper bound before supports and purge.

### Orientation and accessibility review

| Part | Candidate placement | Main inspection before release |
|---|---|---|
| 01 tray | Underside on bed, posts upward | Bridge the small underside head seats. Check long-post straightness, flatness and slot edges. |
| 02 upper bearing | Invert onto broad flat top with pillars upward | Recess shoulder bridging inside Ø7 wells affects screw seats. Test tool and actual sockets. |
| 03 yaw deck | Broad top on bed, harness tab up | The new downward tab rules out a flat underside print. Check recessed motor floor, tab roots and internal roof. Trial local supports with a removal path. |
| 10 yaw clamp | Base on bed with shaft bore vertical | Keep slot open. Inspect lateral pilot holes and the overhanging stop tongue. Use a tapped sample for the same layer direction. |
| 11 motor cheek, 12 idler cheek | Broad planar side on bed, motor recess up on 11 | Keep bearing bores vertical. Inspect harness slot and edges. Match bearing fit on both sides. |
| 20 pitch clamp | On right side, shaft bore vertical, stop window up | Check top of web pocket, slit, pilot roundness and layer loading. Reorient if fasteners separate layers. |
| 21 bridge | Broad side down | Verify flat seating and through alignment with both crown screws. |
| LCD straps | Relief upward, flat back on bed | Inspect thin 1.7 central portion. Keep edges away from leads. |
| Front and rear chest | Trial split plane down | Watch screw ribs and inside roof. Keep supports accessible from split edge. Add removable brim only if needed. |
| Face and rear cover | Trial split plane down | Support internal LCD features, screw boss roofs and crown bridge. Avoid trapped support and external facial scarring. Print one cutaway test before a long run. |
| Ears, brows, hair, muzzle, nose | Hidden attachment surface toward removable support | Verify cropped thin tips, seam access, color and real retention. Paint mouth detail. |
| Haunches, paws, legs and tail | Flat bottom where present, hide support on body side | Keep the assembly stable on all four feet. Do not join trim across body seams. |
| Collar and tag | Hold for switch trial and retention details | Confirm the split, moving button clearance, service retention and paint thickness. |

Use extra perimeters around tapped joints after sample tests. Discard cracked coupons. Confirm smooth assembly, repeatable retention, thermal limits and actual light levels before cosmetic finishing.
