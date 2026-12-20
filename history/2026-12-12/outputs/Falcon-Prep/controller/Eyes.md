# Mr Falcon · First look

Watch the 16 second preview · [Open the console](../console/index.html) · [Log both trials](Eye-trials.csv)

The preview uses the controller’s actual RGB565 eye drawings in an illustrated face. It samples the 16 second routine every 50 ms. The nose, brows and shell are context. Only the eyes appear on the screens. The silent preview has no USB access.

## Before powering the displays

Follow the [board selection guide](../monday/Setup.md) and [bench sequence](../Bench.md). Start with the bare controller test. Verify the actual panel identity, supply, logic, backlight, common reference, pin order and reset behavior against the received hardware. Stop if any are unknown. Select **eyes** or **eyes_n16r8** for the verified board. Leave the lamp and motor drivers disconnected. The separate power checks still apply. Power down before changing connections or installing panels.

## Two trials

1. Support the two screens outside the face. In the console, confirm **Eyes enabled** and lamp simulation. Start at Center. Choose **Align screens**. Check L and R from the front, arrows up, ring positions, color and both crosshairs. The targets use the center of the glass. Normal pupils are intentionally displaced outwards about 17 pixels. Record each panel ID and any offset.
2. After targets clear, choose **Run eyes · 16 s**. Watch for the blink, listening gaze, upward glance, two dips, slow close and wake. Look for visible lag between eyes, torn images, missing highlights, flicker, resets or inverted colors. Save the timing summary on the trial sheet. **End eye effects** interrupts the sequence. No confirmation means the run is unverified.
3. Choose **Start idle blinks** and watch two cycles at rest. Idle blinks are off at boot. They start about every 5.3 seconds while idle. End eye effects, Stop or Quiet cancels them. Losing USB data alone does not cancel them. Stop also requests zero lamp brightness. None of these controls disconnect panel power.
4. Repeat with the display seats or loose face in place. Inspect straight ahead and from your normal seated angle. Try Left, Right, Up and Down from the console after the routine ends. These change only the simulated pose and eye gaze. Look for clipping or uneven margins. If a defect appears only with the face installed, measure the physical opening, glass center, recess and lead interference before changing software. If it appears in both trials, resolve panel setup first.

## Reading the timing result

The target is one animation sample every 50 ms. Unchanged images skip transmission. The board reports the number of updated pairs, maximum time through the first panel, maximum time through both panels, and the count of pairs taking at least 50 ms. The first panel value measures rendering and sending the left image. Neither number measures actual light output or visible synchronization. A slow pair consumes the entire frame interval. Check the wiring and measure refresh behavior before choosing a different transfer rate. Even zero slow pairs cannot rule out missed frames, bus errors or visible lag.

The current renderer reuses one dynamically allocated 192 × 192 RGB565 buffer (73,728 bytes). A changed pair transfers 147,456 bytes of pixels. At the pinned driver's nominal 40 MHz SPI setting, payload alone takes about 29.5 ms per pair. This leaves at most 20.5 ms for computation, command overhead and scheduling. The build's static RAM number excludes the canvas allocation. A disabled LCD flag in the eyes build is a reason to check allocation and board configuration. The write-only bus cannot confirm either panel is connected.

## Verification record

The [desktop test](rehearsal/pixels.cpp) called the same controller and [drawing code](src/eyes.h). At ideal sampling, it produced 320 pairs with 118 changed states from neutral, including 40 partially closed and 35 closed samples. Both open eyes retained their main reflection. The test also covered timer wrap, interruption, idle mode, and unchanged light and pose during the standalone routine.

For a front view it projected the lit pixels at nominal 1.28 inch active diameter and 240 pixels across, 20° board cant, 27.9 mm panel half spacing, and 30 mm opening half spacing. No animated feature crossed the 21.6 mm circular opening in the sampled frames. A separate worst-radius check covered integer yaw and pitch combinations from ±15° and ±8°. These are nominal checks against the CAD reference. Actual active dimensions, assembly error, depth, viewing angle, refresh timing and the visibility of the closed-eye line still need bench measurements.

## For the firmware team

EYESHOW runs once. EYEIDLE enables periodic idle blinks. FACE cancels both and restores the normal gaze. The 16 second show rejects new pose, blink and alignment requests until finished or interrupted. LISTEN and THINK remain simulated poses with a brief eye expression. After these checks, the [laptop companion](../friend/README.md) can optionally drive just the screens through the eyes-only firmware. Disconnect the bench console first.

The auxiliary UART messages are `EYES1 START` and `EYES1 DONE pairs peakPair_us peakFirst_us slowPairs` or the same fields after `EYES1 CANCEL`. They leave existing FALCON2 status unchanged. Rehearsal uses synthetic SPI durations. Compile the test with C++17 and assertions enabled. Its optional `--raw` output contains two consecutive native 16-bit images per sample, left first.

## Conversation interface

The updated eyes-only builds emit `FLOOK1 ready expression` alongside normal reports. The companion accepts only a centered, idle state with the lamp output disabled and dual display capability enabled. Unrecognized or incompatible builds stay disconnected. No expression commands are accepted by the bench, lamp or combined optics profiles.

| LOOK value | Requested appearance |
|---|---|
| 0 | Rest |
| 1 | Listening |
| 2 | Thinking or preparing a reply |
| 3 | Speaking |
| 4 | Double poke gaze |
| 5 | Sleep |
| 6 | Wake |
| 7 | Curious head tilt gaze |

The browser renews a fixed cue about twice per second. Renewals do not restart its animation. Without a renewal for 1,500 ms, the board's next normal loop returns to rest. The controller accepts STOP, QUIET and FACE from the bench protocol to interrupt the effect. The companion sends only LOOK values. Panel timing, USB latency and visible results remain to be checked on real hardware.
