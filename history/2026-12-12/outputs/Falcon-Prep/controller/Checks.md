# Mr Falcon · Software checks

**Passed in software. No board connected.** The [first power checklist](../Bench.md) covers the hardware tests.

[Eye firmware and verification](Eyes.md) · Preview

All eight board and output combinations compiled after the eye changes. The native rehearsal covered the four output modes and the new timing report. The eye-only profiles remain unverified on hardware.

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

## Conversation tests · December 13

The controller suite tested eight fixed expressions at 1,920 sample times across timer rollover, cue renewal, interruption, profile checks and loss of updates. The browser tests simulated missing, incompatible, stale and unconfirmed serial reports. A simulated model reply containing command text had no effect on the hardware command list. The local rehearsal and one live typed exchange were also exercised in a browser through speech playback and interruption. No physical board or microphone was used in these tests.
