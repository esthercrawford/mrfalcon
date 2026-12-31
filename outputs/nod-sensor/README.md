# N1 · Pitch sensor bench fixture

**Measured revision · dry fit only.** One unpowered, supported bench prototype for the sliding-cap 12/13 cheek. No change to the stop screw, collar, bearing retainer or printed cheek. No yaw changes. One H2D fit sample submitted Dec 31. See the [print tracker](../Falcon-print-tracker.md). The temporary pad is for alignment only. Keep the head off and motors disconnected.

![Top view](placement.png)

## Set the reach first

Measure perpendicular from the broad outer flat of part 12 behind the raised cap to the exposed magnet face. Record both extremes of shaft play without forcing it. Use the greatest reach. The measured estimate of 20.97 mm replaces 23 mm, shortening the arm by 2.03 mm. Endplay remains unknown. With this fixed fixture, varying only reach by an illustrative ±0.5 mm gives a 1.5–2.5 mm gap. The model assumes a 3 mm thick disc. Confirm disc size, centering and diametric magnetization separately. Attraction alone cannot establish the pole pattern.

In [build.py](build.py), update reach, compressed pad (0.5), board thickness (1.6) and chip height (1.7), all in mm. The 2 mm chip gap is a trial target. Recheck with a nonmetallic spacer and validate magnetic readings before choosing a final gap. Board back distance from the flat is reach + gap + chip height + PCB thickness. The pad adds to physical reach, so printed depth compensates for it.

[Adafruit 6357 board layout](https://github.com/adafruit/Adafruit-AS5600-Magnetic-Angle-Sensor-PCB) gives 25.4 × 17.78 outline, centered chip and 20.32 × 12.70 hole pattern. Verify actual components and screw heads. After clearance review, trial four M2 × 5 screws (heads at most 4 × 2 mm) through the chip side into the four rear bosses before placing the arm. Check the 1.7 mm pilots on scrap, tap if needed and stop if the PCB flexes. Leave the header off. Use the forward QT socket. Position the 12 × 24 foot on the flat toward the rear, centered 25 mm behind the shaft and level with it. Hold by hand first. Do not rely on tape for moving tests.

## Review and limits

The first web struck the board and the original arm crossed the face mounting tower. The stepped revision moves around the cap and narrows at the tower. From this directory run Python 3 with manifold3d, numpy and trimesh on build.py. It checks the archived sliding cap, release path, cheek, shaft and simplified hardware envelopes. It samples Revision I shell and adjacent geometry every degree from −25° to +25° about the nod axis. Closest sampled gap was 1.513 mm at the face. This is a nominal mesh check with an explicit 0.6 mm screening threshold. It excludes real print error, bearing movement, pad creep and cable flex.

**Cable interference remains open.** The old straight cable clash improves to 0.323 mm clearance at −5° for a 5 mm straight extension with a 5 × 2 mm section. This falls below the 0.6 mm screen. Test a gentle inward bend with slack, away from the latch. If the wire needs a sharp bend, redesign. Verify complete routing, screw and plug access, cap release and actual travel before enclosure. Secure the magnet and provide positive bracket retention before motion. The yaw bearing issue remains open. The mesh lies bridge down and needs support beneath the offset foot and step.
