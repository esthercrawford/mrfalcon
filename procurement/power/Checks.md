# A3 POWER · first bare sample

Bench results for one unpowered board in continuity mode. Pad labels follow the [power pin table](Pins.csv). These checks cover the listed paths only. They do not establish operating voltage, load capacity or readiness for power.

| Test | Black probe | Red probe | Path | Expected | Observed |
|---|---|---|---|---|---|
| 1 | P1.5 | U2.3 | DISP3 to DISP3 | Beep | Beep |
| 2 | P1.4 | U2.2 | GND to GND | Beep | Beep |
| 3 | P1.4 | U2.3 | GND to DISP3 | Silent | Silent |
| 4 | P1.3 | U3.3 | SYS5 to SYS5 | Beep | Beep |
| 5 | P1.3 | U3.2 | SYS5 to GND | Silent | Silent |
| 6 | P1.2 | U3.2 | GND to GND | Beep | Beep |
| 7 | P1.2 | U1.2 | GND to GND | Beep | Beep |
| 8 | W2.1 | U1.3 | AMP5 to AMP5 | Beep | Beep |
| 9 | W2.1 | U1.2 | AMP5 to GND | Silent | Silent |
| 10 | W2.2 | U1.2 | GND to GND | Beep | Beep |
| 11 | W1.1 | U1.1 | VIN to VIN | Beep | Beep |
| 12 | W1.1 | U2.1 | VIN to VIN | Beep | Beep |
| 13 | W1.1 | U3.1 | VIN to VIN | Beep | Beep |
| 14 | W1.1 | U3.2 | VIN to GND | Silent | Silent |
| 15 | W1.1 | U3.3 | VIN to SYS5 | Silent | Silent |
| 16 | W1.1 | U2.3 | VIN to DISP3 | Silent | Silent |
| 17 | W1.1 | U1.3 | VIN to AMP5 | Silent | Silent |
| 18 | W1.1 | W1.3 | VIN to VM | Silent | Silent |
| 19 | P1.1 | W1.3 | VM to VM | Beep | Beep |
| 20 | P1.1 | W1.4 | VM to GND | Silent | Silent |
