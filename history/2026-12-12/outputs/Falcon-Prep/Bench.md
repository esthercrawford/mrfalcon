# First bench session
See the [current drive study and fit checks](drive/README.md) for updated mounts. The earlier software and wiring studies used I. Exclude proxies, reference parts and pixel solids. Older full-size files and the old twin-screen mask are obsolete.

[Meet Mr Falcon](friend/README.md) · Offline personality demo · [Live chat on this laptop](http://127.0.0.1:8794/)

## Small prints
Use one intended printer, a 0.4 mm nozzle, 0.20 mm layers and 100% scale. Preview every layer in the slicer. Start without additional hole compensation. Let samples cool before measuring. Record printer, spool, orientation and settings. Repeat important fit tests in the production material and orientation.

|File in checks|How to use it|
|---|---|
|Eye-seat.stl and Eye-strap.stl|Black PETG, recess and strap notch up. Flip the strap at assembly. Repeat the seat in bone PLA for face-thread testing.|
|00-bearing-gauge.stl|Black PETG. From the notch try 16.05, 16.20 and 16.35 mm seats. Look for hand seating without rock or distorted rotation.|
|09_grip.stl|Black PETG, notch left and large holes at top. Vertical holes 5.00, 5.05, 5.15, 5.25, 5.35 mm. Horizontal row starts at 5.05. Pick the smallest free hand fit without rock. Test taps on the lower pilots.|
|07-finish-sample.stl|Optional bone PLA and ear color comparison under the actual lamp.|

The flat eye sample checks one module at a time. The 38.9 mm pocket assumes a 38 mm board. Check the 21.6 mm aperture, the 2.24 mm offset, tab, visible image and header clearance. The two actual boards angle outward 20° and must also be checked together. Their nominal interassembly gap is only 1.17 mm.

Test the empty bosses first. Centers are 45.4 mm apart and 7.5 mm above the display center. Check for safe component-free lands at ±15.7 mm across and 7.5 mm up. The I strap relief is 29.4 mm wide. An M3 × 8 through a 3 mm strap projects 5 mm into a 5.9 mm blind pilot. Check actual screw length and usable tapped depth including tap runout. Reject bottoming, splitting or stripped threads. Remove chips. Check PCB support before adding compliant insulating pads to the nominal 0.8 mm spaces. Only touch bare supported board edges. Stop for any glass, flex, solder or component pressure. Keep strain off the header. Verify both displays before closing the head.

## Bench software
Open console/index.html for offline gestures, brightness preview and balance. Press Center, wait for the move to finish, then choose Poke poke. The side sketch follows tilt. The dot shows turn and tilt. The offline Morning, Sleepy and Goodnight routines illustrate eyelids and brightness. Idle blinks are opt-in. Quiet mode cancels simulated gestures and microphone capture. STOP also sets the lamp command to zero. Both leave the physical eye displays powered when enabled. To serve locally run `python3 console/server.py` from Falcon-Prep and open http://127.0.0.1:8787/ in a browser with Web Serial. Ctrl-C ends the server.

Optional conversation uses the laptop microphone and speakers. Install the OpenAI Python SDK in an isolated environment and set OPENAI_API_KEY and FALCON_MODEL in the server environment only. Use a model available to the account with the [Responses API](https://developers.openai.com/api/reference/resources/responses/methods/create). Restart the server. Dictate once or type, review, then Send. Browser speech services may process audio or read-aloud text remotely. Each sent turn is independent, may incur API charges and requests store=false. No credentials go into the page. Local wake is off by default. Select Local wake and say “Hey Falcon” followed by a question. It checks for [on-device recognition](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/processLocally) with an installed US English model. The local listener stops on a match, after 30 seconds, when hidden or when you press Mic off. No automatic cloud fallback. The separate Dictate once option can use a remote provider. Wake only fills the draft and can trigger an offline listening preview. It cannot send a request or operate USB. No autonomous physical motion. Physical microphone and speaker modules are deferred.

## Controller and provisional signal map

Use the [board selection guide](monday/Setup.md) before upload. The N16R8 variants add the suffix `_n16r8` to each of the original four environments. The single-encoder probe is a separate project.
From controller run `pio run -e bench -e lamp -e eyes -e optics` with PlatformIO to compile. All four builds target a generic ESP32-S3 DevKitC-1 using UART0 at 115200. Confirm the actual Hosyond variant, flash, serial bridge and pin labels before flashing. No build controls motors. Keep the motor drivers unplugged.

| Order | Environment | Commissioning check |
|---|---|---|
| 1 | bench | Bare board, no lamp or eye signals. Confirm the new USB status shows both simulated, startup is dark and Stop returns the level to zero. After verifying the pin, test the dry tag switch. |
| 2 | lamp | Only the dimmer signal is active. Start with a scope and no lamp connected. Verify reset stays off, measure the [duty steps](controller/Dimmer.csv) and probe the qualified switch with a dummy load before using a real light. Keep the displays unplugged. |
| 3 | eyes | Only the display bus is active. Leave the lamp circuit disconnected. Verify the panel supply, logic, backlight and shared reset first. Test both screens outside the shell and repeat behind the loose face. |
| 4 | optics | Both outputs. Hold until the separate checks, combined power budget, supply isolation, thermal behavior and wiring all pass. |

Remove power before changing wiring or attaching an accessory. Check power modes before connecting USB. A USB mode label reports firmware capability. It cannot confirm a real panel responded, that a light switched or that the power setup is correct.

### Eye check

After standalone display tests, follow the [conversation test](friend/README.md). Close the console USB connection before selecting the same board in the companion. Only the updated eyes-only firmware advertises this feature.

Watch the eye animation · [Run the physical screen comparison](controller/Eyes.md) · [Trial sheet](controller/Eye-trials.csv)

The updated display firmware adds EYESHOW, EYEIDLE and FACE cancellation. It reports timing on separate EYES1 lines. The earlier offline routines remain separate.

[Open the console](console/index.html) and choose **Preview targets** to rehearse offline. For actual screens, connect through an electrically verified data path with the eyes build and select **Align screens** while idle. Facing Mr Falcon, look for a turquoise L on your left and a gold R on your right. Both arrows should point up. View each panel straight on and compare the ring margins with the face in place. The crosses mark the screen centers. The aperture can be offset, so record clipping and the actual offset before changing CAD or display coordinates. Check the returned pupils through a full blink and each gaze direction.

**Restore eyes** ends the pattern immediately. The controller restores the face after 10 seconds independently of the laptop. Quiet or Stop cancels the pattern. The test does not change lamp brightness. The firmware reports LCD disabled if it cannot allocate the drawing buffer.

|Signal|Proposed connection or test|
|---|---|
|Tag|GPIO5 internal pull-up, normally open dry switch to ground. Tap toggles, hold 450 ms to ramp, release and hold again to reverse. Memory lasts until reset.|
|Lamp|GPIO4 active-high PWM command only, 25 kHz, 10-bit squared curve. Verify output first without load. Confirm suitable driver logic, default-off bias during reset and actual switching before attaching a load.|
|Eyes|Shared write-only SPI MOSI 11, clock 12, D/C 9 and reset 13. Separate CS 10 and 14. Check each module's pin order, supply, logic levels and backlight requirements. Test alignment and left/right orientation.|
|Motion|No driver pins assigned. Keep drivers disconnected. No homing or motor current settings in this build.|

Use only one verified power source for the controller. Do not combine laptop and external supply rails. Leave the PD trigger and converter out of initial tests. Review source current, protection, grounding and actual transient loads before integration. The combined wall/data power path is unresolved.

Test the intact 5 V strip with its supplied controls first. Measure the shortest allowed segment, its power and brightness with the intended lens. The CAD lens is illustrative. The flat 3 mm acrylic still needs a seat. Compare ambient-subtracted lux at the center and corners of the intended page, with distance and angle recorded. Target 300 lux center and 150 at the corners. Resolve output and heat before freezing the muzzle.

## Protocol and tests
Use ASCII with LF only. Commands are STATUS, LIGHT 0 through LIGHT 100, BLINK, CENTER, UP, DOWN, READ, LEFT, RIGHT, POKE, LISTEN, THINK, QUIET, RESUME and STOP. ALIGN requests the ten-second target when the display build is idle and FACE restores pupils. The board sends `FALCON2 level yaw pitch moving lampEnabled lcdEnabled quiet aligning`. The console still accepts FALCON1 with the first six fields. Legacy builds have no target or quiet status. Valid status refreshes the link. After 1.5 seconds without a valid update the console blocks new commands except Stop. A stale link cannot guarantee delivery of Stop. Angles are simulated. Start at center for POKE. The new 5.26 s sequence uses four one-second strokes, 105 and 155 ms pauses and a one-second return. Normal preview moves run one axis at a time. Allow at least 1 s per 12° of tilt and 1.6 s per 15° of turn, including a minimum of 1 s and 1.6 s respectively. READ raises the head 8°. QUIET cancels the current pose and holds its angle. RESUME allows a new instruction without restarting the canceled one. New poses during a gesture return ERR. STOP cancels the pose and extinguishes the lamp, leaves the eye display powered and accepts subsequent commands. It is not a physical cutoff. Disconnecting USB data does not command darkness.

Run `python3 -B controller/rehearsal/run.py` with a C++17 compiler, Node and jsdom 24 available to test all four simulated builds. This runs the firmware setup and loop against simulated peripherals and replays captured serial reports through the console. It does not access a device. Repeat other checks from this folder with `c++ -std=c++17 controller/test.cpp -o /tmp/falcon-test && /tmp/falcon-test`, `python3 -B console/test_server.py` and `node console/test.cjs` with jsdom 24 installed. Test the real tag, reboot, display refresh delays, USB reset behavior and light response before relying on controls.
