# H1 rear torso · December 23 · Hold final print

One rear torso is still needed. This review concerns the H1 rear.stl and rear.brep, separate from the completed R3 head cover. No geometry or inventory change.

## What fits

The shell is one closed solid, approximately 148.6 × 88.8 × 116 mm. The tray clears it in CAD. Two 2.6 mm pilots at X ±22 and Y 47 have 10 mm depth. The nominal M3 × 12 path through 4 mm of tray leaves 8 mm engagement. Check real hardware and driver access.

The H1 shell clears all 60 A3 static packaging boxes expanded by 1 mm per side. At 1.5 mm the yaw driver and M2 cable turn intersect it. The earlier revision I check used a different shell. This test does not validate cable routing, motion, tool access or printed tolerances. Check the upper right sleeve and harness with the boards in place.

## What to resolve

1. **Audio.** [Control W2](../../procurement/control/Pins.csv) has five microphone pads. The [harness](../../procurement/Harness.md) specifies a separate INMP441. At Y 24 Z 39 its reserved box ends at X −54.6. The wall spans X −71.53 to −74.02 and the left haunch occupies X −74.59 to −80.99. A hole directly outward would face the haunch. Choose a clear acoustic path on a stationary exposed surface, confirm the breakout port orientation, mount and isolate it from the speaker and motors. Locate mute and live indicator. The original kit was canceled. Confirm the replacement, bypass capacitor, amplifier and speaker before freezing mounts.
2. **Cable exit.** The existing rear slot spans X ±10, Z 7.5–18.5. The A3 cable box spans X 8–17, Z 21.5–26.5 and ends at Y 82.6. At X 12.5 Z 24 the wall starts at Y 96.97. Test a downward and inward route through the slot with actual wiring, bend room, strain relief and removal clearance. Check board support and access. Do not assume a new cutout is necessary.
3. **Attachments.** Prove the [H1 pin and sleeve fit](README.md) on the gauges and a two-pin trial before committing the four 4.85 mm sockets. Confirm tail attachment and rear service clearance. No dedicated tail screw seat was found. Keep the existing forelegs.
4. **Release.** Test board and cable mockups with the tray and both halves, check full unpowered travel with the mechanism supported and verify disassembly. Resolve the bearing retention issue before a loaded test. Review the actual slice and supports after the design passes. Keep this shell off the production queue until then.

## Appearance of visible openings

Design visible openings as part of Mr. Falcon’s silhouette and coat details. For the microphone, try a short arc of small round openings following the chest curve, like a tuft of fur. Keep the pattern clear of the haunch. Review the assembled front and side views with the collar, tag and legs in place. Give the speaker grille the same visual rhythm while keeping the two acoustic paths separate. Make the live indicator easy to see and the mute control easy to reach.

Before cutting the full shell, confirm the actual board dimensions, port location and gasket clearance. Compare a small curved sample with an unobstructed microphone for speech clarity and motor noise, then test with speaker playback. Adjust the pattern if it muffles speech or prints poorly. This is a design direction only. No opening location or hole dimensions are approved.
