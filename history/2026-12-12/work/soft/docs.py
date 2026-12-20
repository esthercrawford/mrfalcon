from pathlib import Path
import csv
p=Path('outputs/Falcon-Prep')
b=p/'Bench.md'
s=b.read_text()
s=s.replace('Work from [I]', 'See the [current drive study and fit checks](drive/README.md) for updated mounts. The earlier software and wiring studies used [I]')
s=s.replace('Both leave the physical eye displays powered in the optics build.', 'Both leave the physical eye displays powered when enabled.')
s=s.replace('From controller run `pio run -e bench -e optics` with PlatformIO. Both builds target a generic ESP32-S3 DevKitC-1 using UART0 at 115200. Confirm the Hosyond variant, flash, serial bridge and pin labels before flashing. Start with bench and an otherwise bare board. Neither build controls motors. Optics enables both lamp and LCDs and requires prior electrical review.', '''From controller run `pio run -e bench -e lamp -e eyes -e optics` with PlatformIO to compile. All four builds target a generic ESP32-S3 DevKitC-1 using UART0 at 115200. Confirm the actual Hosyond variant, flash, serial bridge and pin labels before flashing. No build controls motors. Keep the motor drivers unplugged.

| Order | Environment | Commissioning check |
|---|---|---|
| 1 | bench | Bare board, no lamp or eye signals. Confirm the new USB status shows both simulated, startup is dark and Stop returns the level to zero. After verifying the pin, test the dry tag switch. |
| 2 | lamp | Only the dimmer signal is active. Start with a scope and no lamp connected. Verify reset stays off, measure the [duty steps](controller/Dimmer.csv) and probe the qualified switch with a dummy load before using a real light. Keep the displays unplugged. |
| 3 | eyes | Only the display bus is active. Leave the lamp circuit disconnected. Verify the panel supply, logic, backlight and shared reset first. Test both screens outside the shell and repeat behind the loose face. |
| 4 | optics | Both outputs. Hold until the separate checks, combined power budget, supply isolation, thermal behavior and wiring all pass. |

Remove power before changing wiring or attaching an accessory. Check [power modes](electrical/README.md) before connecting USB. A USB mode label reports firmware capability. It cannot confirm a real panel responded, that a light switched or that the power setup is correct.

### Eye check

[Open the console](console/index.html) and choose **Preview targets** to rehearse offline. For actual screens, connect through an electrically verified data path with the eyes build and select **Align screens** while idle. Facing Mr Falcon, look for a turquoise L on your left and a gold R on your right. Both arrows should point up. View each panel straight on and compare the ring margins with the face in place. The crosses mark the screen centers. The aperture can be offset, so record clipping and the actual offset before changing CAD or display coordinates. Check the returned pupils through a full blink and each gaze direction.

**Restore eyes** ends the pattern immediately. The controller restores the face after 10 seconds independently of the laptop. Quiet or Stop cancels the pattern. The test does not change lamp brightness. The firmware reports LCD disabled if it cannot allocate the drawing buffer.''')
s=s.replace('Status fields after FALCON1 are level, yaw, pitch, moving, lamp enabled and LCD enabled.', '''ALIGN requests the ten-second target when the display build is idle and FACE restores pupils. The board sends `FALCON2 level yaw pitch moving lampEnabled lcdEnabled quiet aligning`. The console still accepts FALCON1 with the first six fields. Legacy builds have no target or quiet status. Valid status refreshes the link. After 1.5 seconds without a valid update the console blocks new commands except Stop. A stale link cannot guarantee delivery of Stop.''')
s=s.replace('Repeat checks from this folder', 'Run `python3 -B controller/rehearsal/run.py` with a C++17 compiler, Node and jsdom 24 available to test all four simulated builds. This runs the firmware setup and loop against simulated peripherals and replays captured serial reports through the console. It does not access a device. Repeat other checks from this folder')
b.write_text(s)
f=p/'START.md'
s=f.read_text().replace('The two controller builds leave','All four controller builds leave').replace('Both bench and optics firmware compiled.', 'The bench, lamp, eyes and optics firmware compiled. The [simulated bench checks](controller/Checks.md) passed in each configuration.')
if '## New · Test the controls' not in s:s=s.replace('## New · Motor access','''## New · Test the controls

[Try the console](console/index.html) · [First power sequence](Bench.md) · [Software checks](controller/Checks.md) · [Dimmer recording sheet](controller/Dimmer.csv)

Try Poke poke, wait for the preview to finish and choose Preview targets to see the alignment pattern. The laptop can rehearse this without a board. Start with the bare-board bench build when the hardware arrives. No motors are enabled.

## New · Motor access''')
f.write_text(s)
f=p/'electrical/wiring.csv'
f.write_text(''.join(line.replace('Optics only','Eyes or optics' if line.startswith(('H1,','H2,')) else 'Lamp or optics') for line in f.read_text().splitlines(True)))
f=p/'electrical/README.md'
f.write_text(f.read_text().replace('Tag and dimmer work locally with optics firmware.', 'Tag and dimmer run locally in the lamp or optics build.').replace('Very low commands may collapse to the same integer duty.', 'The lowest nonzero command requests one count. Commands 1–3 share that count. Check the [dimmer sheet](../controller/Dimmer.csv) for actual light onset.'))
with (p/'controller/Dimmer.csv').open('w') as fp:
 w=csv.writer(fp)
 w.writerow(['Command percent','Requested 10-bit count','Ideal percent of 1024 cycles','Measured frequency kHz','Measured duty percent','Added center lux','Supply current mA','Flicker or noise','Notes'])
 for level in [0,1,2,3,4,5,10,25,50,55,75,100,0]:
  value=max(int(level!=0),(level**2*1023+5000)//10000)
  w.writerow([level,value,round(value*100/1024,4)]+['']*6)
(p/'controller/Checks.md').write_text("""# Mr Falcon · Software checks

**Passed in software. No board connected.** The [first power checklist](../Bench.md) covers the hardware tests.

| Check | Observed result |
|---|---|
| ESP32-S3 firmware | All four PlatformIO targets compiled with the pinned libraries. Default remains bench. |
| Peripheral separation | Simulated GPIO, PWM and SPI calls matched the expected lamp and eye flags in all four builds. No motor output. |
| Tag input | A button held through boot and a short bounce left the light off. A deliberate tap requested 55%. Stop during a hold kept it off. |
| Brightness | All 101 commands produced nondecreasing requested counts from 0 to 1023. The first three nonzero levels share one count. Actual low-end visibility and waveform require measurement. |
| Display check | Correct chip-select and L/R label calls in the simulated display driver. Alignment timed out across timer rollover and canceled on FACE, QUIET or STOP. The other builds rejected ALIGN. |
| USB reports | The browser handled fragmented frames, both LF and CRLF error replies, malformed input, reconnect in Quiet mode and stale status. A late brightness command was blocked after status expired. |
| Motion preview | Centered double poke returned to neutral after 5.26 s. A simulated interruption canceled the active gesture. No physical motion was attempted. |

The [rehearsal](rehearsal/run.py) runs the real setup and loop with test doubles, then passes the captured reports to a browser DOM test. It checks outgoing command text separately. It cannot measure USB delays, panel pixels, power, temperature, motor torque or sound. The [console](../console/index.html) uses the laptop for optional audio. Chat requests were tested with a mock reply only.
""")
