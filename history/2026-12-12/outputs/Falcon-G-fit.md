# Mr Falcon G • Display fit review
Open the current Onshape Part Studio

Use this Onshape workspace for edits. F, F1 and earlier local geometry are historical. Double-click FalconG to edit the 21.6 mm aperture and 0.45 mm radial board clearance. The iris, pupil and glint solids illustrate display pixels. Exclude them and all REF bodies from fabrication.

## Mechanical interface
Two independent Teyleten GC9A01 modules (Amazon B0B7TFRNN1) sit behind the original eye centers, 60 mm apart at Z194. The boards turn outward 20° each. Their centers sit at X ±27.9, Y −76. The iris centers offset outward 2.24 mm in each display plane to align with the openings from the front. Confirm eye tracking and viewing angles on the bench.

Each reference body assumes a 38 mm round board, a 25 mm wide upper tab, 45.5 mm overall height and 3.2 mm thickness. The tab outline, component heights, edge support and 22 × 10 × 7 mm header allowance are provisional. Measure before printing. Full cable bends are absent.

## Dry assembly
1. Start with the face separated from the drive. Fit the boards from behind, headers up. Confirm the seat supports the PCB without loading the glass or flexible ribbon. Check the connector position against the tab.
2. Inspect the rear outer edges for bare PCB contact patches. Each strap spans two 0.8 mm nominal pad spaces. Choose thin compliant insulating pads after measuring the real stack. Leave the center relief clear of components. No adhesive on the LCD.
3. Fit each strap with two M3 × 8 socket screws into the 2.6 mm pilot holes after testing a tapped sample. Nominal engagement is 5 mm. The strap ends seat on bosses. Stop if the board bends or the strap touches components.
4. Check the harness and driver access before attaching the head to the drive. Use two M3 × 16 screws in the deeper crown recesses. Fit trim last. Reverse for service, removing the face assembly if necessary.

## Nominal Onshape checks
At neutral and six combinations of nod (−10°, +12°) and yaw (−15°, 0°, +15°), the smallest distance from either eye assembly to the yoke was 7.35 mm. The pitch hardware gap was 4.83 mm and the left-to-right assembly gap was 1.17 mm. The default eye-to-face and board-to-retainer checks reported abutting contacts only. These are sampled CAD checks. Wire motion, tolerances, driver access, printed fit, balance and thermal performance remain unverified. Do not print the full shell yet.
