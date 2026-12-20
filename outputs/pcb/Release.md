# Falcon A0  /  No purchase or fabrication

[Independent review](Independent-review.md) • [Design record](Design.md) • [Price comparisons](Quotes.md)

The A0 files preserve exactly what was reviewed. The board is an electrical and packaging draft. No Gerbers have been released. Do not order, energize, reprint the tray or modify the existing working assembly on the strength of this draft.

| Priority | Decision for next revision | Evidence required to close |
|---|---|---|
| 1 • Mechanical | Remove the arm jumper from the yaw module edge. Relocate bias parts. Provide real carrier retention and cable relief. | Actual component bodies, socket stack heights and mating access in CAD. Fit a paper or dummy board before buying a PCB. Verify a full sweep, screw access and cap removal. Check deck strength and both motors. |
| 2 • Motor control | Split the common enable into two signals with a separate, dominant hardware disable. Reserve GPIO8 for pitch. Check GPIO21 as a yaw candidate against the physical board and all firmware. | Test reset, brownout, lost network, emergency stop, open limits and deliberate rearm. Confirm a pitch command leaves yaw disabled and vice versa. Verify supported head on power loss. |
| 3 • Power and light | Select an actual low-voltage lamp engine and supply. Include a switched, current-controlled light branch, fuse protection, reverse-polarity protection, thermal limits and separate motor cutoff. | Measured inputs under simultaneous worst-case load, including startup and braking. Verify USB isolation, light output on the desk and shell temperature. |
| 4 • Audio | Use a removable short audio harness to a mic and amp. Keep the amplifier output off the logic cable. Provide a physical privacy switch and mic status. | Bench voice exchange with no phone or computer running, then closed-shell RF, echo, mute and motor interference testing. |
| 5 • Production | Replace provisional sockets and pigtails with supplier drawings, pin-one marks, polarity marks, mating parts and manufacturing instructions. | Independent schematic and footprint check, ERC, filled copper DRC, wiring test, itemized delivered quote and a second independent sign-off before purchase. |

## Measurements that affect the board first

1. ESP32-S3 header row distance, center to center. Compare to the 25.40 mm assumption on the paper template. Check the underside components, antenna overhang and actual socket height.
2. TMC2209 row distance and offsets from first and last pins to the board edges. Measure with the actual heatsink, if used. Do not remove a working module solely to measure it if the spare matches.
3. Confirm the regulator package, capacitor diameter and lead pitch before committing to the stack. The A0 seat assumes a 5 mm can with 2 mm leads and only 0.6 mm nominal regulator-to-controller gap.
4. Confirm microphone, speaker and amp stock. The prior cancellation requests leave availability open. Freeze the audio part numbers only after checking their mounting and acoustic openings.
