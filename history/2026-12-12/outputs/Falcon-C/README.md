> **Hold full assembly prints.** See the [mechanical and robotics review](../Review/Design-review.md) for current dimensions, the balance and packaging issues, and the revised test plan.

# Mr Falcon • C   /   Exterior form study

Review Compare.html locally in a WebGL2 browser. Select Front and toggle the ordered eye spacing. The 60 mm version is the proposed look. The 31 mm version is an illustration of spacing only. Neither option establishes optical or electrical fit. The render adds lettering and studio lighting. Open Mr-Falcon-C.blend for the individual shapes. The head pitch pivot is at Z181. Use the camera view to see the studio composition.

The only STL in C is a 40% static shape sample in mm with a flat underside. It is a closed solid, with no cavities for hardware. Start with matte PLA, 0.16 layers, three walls, low infill and tree supports. Preview the underside of the ears, chin, tuft, tail and tag. The STL omits lettering. It has not been sliced or physically printed.

The overlapping outer forms are sculpting masters. The mechanism in B cannot simply be dropped into them. Hold B housing prints. Reconcile the new footprint, pivot and mass with the frame, split and hollow the skin, engineer a moving neck joint, select optics, reposition the LED carrier and switch and verify cable and tool access before release. C has no validated actuator or electronics layout. The clearance log samples crown, chin, lamp lip and lens against the tag and collar only. Values saturate at 20 mm. 15 degrees down is a rejected trial. The viewer uses 12 down, 10 up and 15 either side.

Run sh run sculpt.py in this folder with uv to regenerate curves.json. Then sh run proof.py regenerates the STL and prints the clearance samples. Blender 5 can regenerate the scene using blender -b -P studio.py from the same directory.
