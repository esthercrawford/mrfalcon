# Mr Falcon I · Wiring through the neck

**Use this to lay out a flexible mock harness. Leave the wire uncut until both the motion and the service path work.** The harness can pull the head off balance even when the wires clear every rigid part.

Open Explore and select Harness. In the Onshape master, set turn and nod to zero and head setback to 6.95 mm to inspect the optional neutral cable centerlines. [Neutral coordinates](Neutral.json) give radius and XYZ points in mm. See the wiring diagram for the proposed circuits.

## Where to leave slack

1. Allow 17 conductors across the turn joint, with a provisional upper limit of 1.6 mm diameter per insulated wire. Check the real cable, including any sleeve. The stationary tab on v78 has two 2.6 × 4.8 mm slots at X −19.5 and −4.5, Y −28.5, Z 35. Start with the bundle centered at (−12, −37.5, 35).
2. Keep the service loop on the inside of the left fork cheek v161. Its slots sit at X −27.5, Y −12 and +2, Z 150. The trial bundle center is (−18.7, −5, 150). Protect insulation from edges and avoid compressing the wires. Keep four pitch motor wires and two pitch reference switch wires on the fork.
3. Let the remaining eleven wires cross the nod joint. The proposed split at (−32, −26, 229) feeds the two eyes with nine conductors and the lamp with two. Develop a removable restraint and a disconnect that can be reached before pulling off the face. Keep slack away from the belt, pulley, stops and screw paths.

## What was calculated

| Route | Bundle Ø mm | Modeled path mm | Tightest bend radius mm | Least sampled gap mm |
|---|---:|---:|---:|---:|
| Turn loop | 10.8 | 127.50 | 24.19 | **0.90** |
| Nod loop | 8.6 | 106.0–106.1 | 20.14 | 1.74 |
| Left display | 6.0 | 29.00 | 15.57 | 3.51 |
| Right display | 6.0 | 79.69 | **9.50** | 1.35 |
| Lamp | 3.4 | 136.85 | 12.54 | 3.76 |
| Motor | 5.4 | 35.41 | 13.89 | 2.22 |

[All 594 route results](Routes.csv) cover 99 poses at 2° nod and 3° turn increments. The local 109-body I study used interpolated curves of nearly constant length, sampled about every 0.6 mm against triangulated surfaces. Gap equals distance to the nearest included surface minus bundle radius. Values above 4 mm are capped. The pitch axis goes through (0, −35, 185) along X. Turn is about Z.

**Treat 0.90 mm as a risk.** This calculation omits mutual wire contact, connector bodies, local display termination keepouts, the reference lens, display pixels, extra covers, final tag and collar changes, the switch branch on the fork, manufacturing variation, drag and actual flex behavior. A cable may take a different path in motion. Check the wire supplier's dynamic bend limits. Increase clearance or change routing if any wire rubs, loads a connector or pulls tight.

## Unpowered trial

With a restrained dummy head and the drives disconnected, check the full manual range and the offset face insertion path in [Build](../build/Build.md). Verify tool access and unplugging without tension. Mark attachment points, inspect for chafing, then weigh the moving leads and measure their restoring torque in both directions. The head estimate assumes 5 g of leads. Recalculate [balance](balance.py) with measured mass and position. Repeat with the actual optics and guards before enabling a motor.
