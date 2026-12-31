# A3 eye circuit review

**Keep the ordered bare boards. Qualify one set before populating the other two.** All earlier release restrictions in [Independent review](Independent-review.md) still apply.

## Evidence

Both screens previously worked. In the assembled face on the USB breadboard, front right blinked and showed R during alignment. Front left stayed dark after reseating. One difficult probe reading across its VCC and GND was 1.79 V. The working screen voltage and source continuity remain unknown. A poor contact, missing return, unintended power through signal lines, display damage or measurement error remain possible. Neither the cause nor the voltage on A3 has been established.

## Bare control board · first sample

One unpowered A3 CTRL board passed these fourteen continuity checks as reported at the bench. The meter beeped with its tips touching. W1 is the nine-pad EYES row. Pad numbers follow the [control pin table](control/Pins.csv).

| Test | Black probe | Red probe | Path | Expected and observed |
|---|---|---|---|---|
| 1 | W1.1 | W1.7 | Eye grounds | Beep |
| 2 | W1.1 | W1.6 | Ground to display supply | Silent |
| 3 | P1.5 | W1.6 | Display supply | Beep |
| 4 | J1.16 | W1.8 | Left select | Beep |
| 5 | J1.20 | W1.9 | Right select | Beep |
| 6 | J1.20 | W1.8 | Right to left select | Silent |
| 7 | J1.18 | W1.2 | Clock | Beep |
| 8 | J1.17 | W1.3 | Data | Beep |
| 9 | J1.15 | W1.4 | Data/command | Beep |
| 10 | J1.19 | W1.5 | Reset | Beep |
| 11 | P1.2 | W1.1 | First power connector ground to EYES | Beep |
| 12 | P1.4 | W1.1 | Second power connector ground to EYES | Beep |
| 13 | P1.3 | W1.6 | SYS5 to display supply | Silent |
| 14 | P1.1 | W1.6 | Motor supply to display supply | Silent |

These observations cover only the listed pad pairs at the meter's continuity threshold. Harness integrity, operating voltage under load and the cause of the dark left display remain open.

## What the board supplies

Power U2 ([TSR 1-2433](https://www.tracopower.com/products/tsr1.pdf), nominal 3.3 V, rated 1 A) feeds both screens through P1.5 and control W1.6. The ESP supply is separate. W1 is a row of solder pads. The harness must split power and shared signals in the head. Use the screen labels, never jumper colors.

| Control W1 pad | Front left | Front right | Source |
|---|---|---|---|
| 1 | GND | — | Common ground |
| 2 | SCL | SCL | GPIO12 |
| 3 | SDA | SDA | GPIO11 |
| 4 | DC | DC | GPIO9 |
| 5 | RST | RST | GPIO13 |
| 6 | VCC | VCC | DISP3 |
| 7 | — | GND | Common ground |
| 8 | CS | — | GPIO10 |
| 9 | — | CS | GPIO14 |

Run `python3 tools/check-eye-pins.py` from the repository root to check exported pin tables. The paired eye firmware uses these signals. The A3 health diagnostic alone does not exercise the displays. A completed write cannot confirm a visible image.

## First prototype acceptance

1. Incorporate accessible, separately insulated VCC and local ground test contacts at each display connector. Label the branches by front view and strain-relieve the split. Leave both screens removable.
2. With the harness disconnected at both ends, verify every path, including both returns and independent chip selects. Check for unintended shorts while gently flexing the harness.
3. Follow the existing [power and harness restrictions](Harness.md). Keep motion isolated. Before connecting screens, verify polarity and nominal 3.3 V at each endpoint with signal drivers inactive. Check that startup and shutdown cannot drive signals into an unpowered panel. Resolve sequencing or isolation problems before connecting displays.
4. With power removed between changes, test one screen at a time and then both. Measure each VCC against its own ground during startup and animation. Compare with W1.6 to local board ground. Stop for abnormal readings. Check for brief dips with a scope and verify both visible alignment letters and cold restarts.
5. If one side fails with correct power, swap identical modules with power disconnected. A fault following the module points to the screen. A fault staying on one branch calls for checking its wiring and signals. Repeat under Wi-Fi and audio load before closing the shell. Motor-load checks await independent motion clearance.

No copper, fabrication archive, order or printed part changed.
