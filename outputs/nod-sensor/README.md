# N1 · Pitch sensor bench fixture

**Hold for measurement.** One unpowered, supported bench prototype for the sliding-cap 12/13 cheek. No change to the stop screw, collar, bearing retainer or printed cheek. No yaw changes. The STL is unsliced. The temporary pad is for alignment only. Keep the head off and motors disconnected.

![Top view](placement.png)

## Set the reach first

Measure perpendicular from the broad outer flat of part 12 behind the raised cap to the exposed magnet face. Record both extremes of shaft play without forcing it. Use the greatest reach. The sample assumes 23 mm, including a 3 mm thick magnet on a centered shaft. Confirm disc size, centering and diametric magnetization separately. Attraction alone cannot establish the pole pattern.

In [build.py](build.py), update reach, compressed pad (0.5), board thickness (1.6) and chip height (1.7), all in mm. The 2 mm chip gap is a trial target. Recheck with a nonmetallic spacer and validate magnetic readings before choosing a final gap. Board back distance from the flat is reach + gap + chip height + PCB thickness. The pad adds to physical reach, so printed depth compensates for it.

[Adafruit 6357 board layout](https://github.com/adafruit/Adafruit-AS5600-Magnetic-Angle-Sensor-PCB) gives 25.4 × 17.78 outline, centered chip and 20.32 × 12.70 hole pattern. Verify actual components and screw heads. After clearance review, trial four M2 × 5 screws (heads at most 4 × 2 mm) through the chip side into the four rear bosses before placing the arm. Check the 1.7 mm pilots on scrap, tap if needed and stop if the PCB flexes. Leave the header off. Use the forward QT socket. Position the 12 × 24 foot on the flat toward the rear, centered 25 mm behind the shaft and level with it. Hold by hand first. Do not rely on tape for moving tests.

## Review and limits

The first web struck the board and the original arm crossed the face mounting tower. The stepped revision moves around the cap and narrows at the tower. From this directory run Python 3 with manifold3d, numpy and trimesh on build.py. It checks the archived sliding cap, release path, cheek, shaft and simplified hardware envelopes. It samples Revision I shell and adjacent geometry every degree from −25° to +25° about the nod axis. Closest sampled gap was 0.985 mm at the face. This is a nominal mesh check with an explicit 0.6 mm screening threshold. It excludes real print error, bearing movement, pad creep and cable flex.

**Cable interference remains open.** Review found an extra 5 mm straight lead past the modeled plug can hit the face. Test a gentle inward bend with slack, away from the latch. If the wire needs a sharp bend, redesign. Verify complete routing, screw and plug access, cap release and actual travel before enclosure. Secure the magnet and provide positive bracket retention before motion. The yaw bearing issue remains open. The mesh lies bridge down and needs support beneath the offset foot and step. No slicing or job submission.
