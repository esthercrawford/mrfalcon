# Mr Falcon   /   E
**Digital assembly for fit and appearance review. Do not send this 3MF to a printer.**

Open Explore.html in a browser with WebGL2. Orbit with a drag. Cutaway removes half the skin and Frame shows both belt paths. Exploded separates groups schematically and does not show installation order. Light Preview changes the color of the lens. No simulation of optics, wiring or motor dynamics is implied.

- **Falcon-E-Review.3mf** groups 107 named meshes at neutral, in mm. Preserve assembly coordinates. Decline automatic arrangement. Some cosmetic layers intentionally overlap. These objects are not a list of individual prints.
- **Mr-Falcon-E.blend** is the editable assembled scene, including tag lettering and studio, posed at 5° nod. The two empty objects control turn and nod.
- **Drive.step** is a CAD solid assembly of the drivetrain and major hardware envelopes, 64 solids reimported. The custom organic exterior and additional carriers are in the 3MF and Blender files only.
- **Parts.csv** lists model objects. REF objects reserve space rather than defining supplier dimensions.

The base uses a 80 × 88 mm deck and a 78 × 70 mm bearing plate. The chest was widened 7.5% across X. The ears remain the widest feature. The 185 mm high pitch line sits 35 mm forward of yaw. A 60 mm optical pitch uses two proposed display envelopes instead of the purchased 31 mm pair. No order was changed. The light carrier is angled 52° forward from vertical behind a different lens angle. Verify the actual beam and thermal path.

## What was checked

The neutral internal layout was screened for intersections and revised. Checks.txt records nine sampled poses with the moving core versus the other motion groups, including their skins. The mesh checker reports nominal 5 mm shafts and the matching 5 mm bearing bores at some angles. The circular CAD surfaces have zero nominal gap and the triangulated boundaries rotate out of alignment. Test actual stock and bearings. This is not a continuous clearance or manufacturing tolerance analysis. Skin-to-skin checks are excluded from this run. The new neck sleeve is a proposed cover and has not been established as a pinch guard.

## Before printing the enclosure

Resolve the display choice and measure actual boards, pulleys, shafts, switches and connectors. Complete the removable shell seams, fasteners, joins to the frame, retention of component carriers, service loops and strain relief. Finalize independent position sensing and guarding. Verify that head balance, tip resistance, noise, heat, power and page illumination meet the bench plan. This model does not establish any of those physical results. No firmware is included.

## Rebuild

In source, run sh core.sh for the CAD core and sh run forms.py for the appearance master. Then sh assemble.sh, python3 package.py and sh render.sh. Requires uv, Python 3.12, CadQuery 2.8, trimesh, manifold3d, SciPy, NumPy and Blender 5 at the Mac application path. The core command uses cached packages. Remove --offline on another machine if necessary. The input clearance tool is the solid neck sweep from D.
