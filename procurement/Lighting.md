# L1 · Warm reading light under the chin

**Independent review decision · prototype purchases only.** The emitter, driver and revised switching circuit can proceed to a low-voltage bench test. Keep the printed head unpowered. The small aluminum plate has no demonstrated cooling capacity in the muzzle. A broken DIM wire turns the light on. No firmware change can eliminate that fault.

Keep the removable under-chin opening so the light can be serviced separately from the eyes. Use a recessed, softly rounded window with the trim following the muzzle. Start with a clear window, then compare a light satin finish for glare. Aim down at the book. Avoid a visibly glowing nose or light leaking around the eyes.

## Order for one prototype

Check loose stock before checkout. These links identify parts, not confirmed orders or stock levels.

| Qty | Part | Purpose |
|---|---|---|
| 1 | [LED-Tech LT-4060](https://www.led-tech.de/en/3x-Samsung-LM301B-on-Square-10-3000K) | Three Samsung LM301B LEDs on one 10 × 10 mm board. 3000 K, CRI 80. [US shipping](https://www.led-tech.de/en/shippingcosts) listed at €34.90. Confirm total before buying. |
| 1 | [MEAN WELL LDD-300LW](https://www.digikey.com/en/products/detail/mean-well-usa-inc/LDD-300LW/7704763) | Wired 300 mA constant-current driver outside the moving head. Reserve 22.6 × 9.9 × 8.9 mm plus wire bends. |
| 1 | [Panasonic AQY412EH](https://www.digikey.com/en/products/detail/panasonic-electric-works/AQY412EH/2709463) | Normally closed DIP-4, power board K1 only. Keep the pod's AQY212EH at K2. |
| 1 | [Yageo CFR-12JB-52-150R](https://www.digikey.com/en/products/detail/yageo/CFR-12JB-52-150R/4016) | 150 Ω power R1 only. |
| 1 sheet if needed | [3M 8810](https://www.digikey.com/en/products/detail/3m/8810/26770333) | 0.25 mm thermal interface on clean flat surfaces. Check module backing and isolation first. |
| 1 if needed | [Wakefield 910-40-2-23-2-B-0](https://www.digikey.com/en/products/detail/wakefield-thermal-solutions/910-40-2-23-2-B-0/4815167) | External 40 mm bench sink only. Confirm flat central contact. It cannot fit this cartridge. |

Retain existing aluminum stock for measurement. The earlier PAUTIX strip is a separate USB experiment. Skip [Adafruit 518](https://www.adafruit.com/product/518), which is 6000 K, the 350 mA driver and the old lamp relay. The 15 V system supply, fuse coordination, final cooling, thermal cutoff, window and keyed disconnect remain on hold. No new bare board order is proposed.

## Mandatory change to the original A3 wiring

**Never connect supply voltage to W5 with L1.** An old harness could short the supply through K1. Remove any feed to W5, permanently cover the old legend with DIM ONLY and continuity-check the disconnected board. Use a distinct keyed connector that cannot accept the feed. The original A3 fabrication drawings and net names predate L1. Do not mix revisions. If already populated, hold for inspection.

| From | To |
|---|---|
| Protected lamp branch through independent cutoff | Driver red +Vin directly. Black −Vin returns to the supply star. |
| Driver white DIM | Power W5.1, old LAMPVIN label, K1 pin 4 |
| Power W4.1, old LAMPON label, K1 pin 3 | Driver −Vin reference. Leave W4.2 externally unused. |
| Driver yellow +Vout and blue −Vout | LED + and − only. Keep both isolated from ground, chassis and input wires. |
| Control W4.3 and W4.4 | Power W3.1 LIGHT and W3.2 ground as before |

Use insulated splices to short PCB pigtails if needed. Never force driver leads into 0.9 mm holes. Check [driver pin colors and DIM limits](https://www.meanwell.com/Upload/PDF/LDD-L/LDD-L-SPEC.PDF) against the received part. The driver input bypasses the relay to keep capacitive startup current out of K1. With GPIO4 low, K1 shorts DIM to −Vin. With GPIO4 high it opens. Use static on/off only. The existing diagnostic firmware holds the light off.

The [relay](https://industry.panasonic.com/global/en/products/control/relay/photomos/number/aqy412eh) recommends 5–30 mA. With 150 Ω ±5%, a 2.4 V high and 1.5 V LED drop give 5.71 mA. Even 3.6 V across the resistor gives 25.3 mA and 91 mW maximum. Check [GPIO drive](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf) and actual voltage at temperature. Keep R2 unchanged.

## Acceptance before assembly

1. Verify module dimensions, solder pads, backing and lead exits against the [stack study](../outputs/lamp/README.md). Support the driver and route a flexible two-wire loop clear of belts through the full unpowered travel.
2. Use an independent current-limited bench supply and external sink, away from plastic. Start with the LED on a laboratory constant-current source at low current. Check polarity, temperature and glare. Disconnect power before changing connections. Use 285–315 mA as a provisional steady-state acceptance band at 15 V. The driver accuracy specification is at 24 V. Measure startup peaks separately. Verify driver current with a dummy load before connecting the LED. Never hot-plug the LED or stare into it.
3. At the actual input voltage check startup current, steady output and reset. Confirm DIM below 0.5 V off and above 3.5 V within the specified range on. Verify default off during boot. Test open DIM on the bench load. Keep the bench breadboard separate.
4. Typical LED input is 2.79 V × 0.300 A = 0.837 W. Use at least 1 W as an initial thermal design load and increase for measured worst case. At 30 °C ambient and a provisional 40 °C plastic target, an isothermal 1 W assembly would need ≤10 °C/W to ambient. The bare spreader is unqualified. Measure the board, sink, adjacent plastic and accessible surfaces to equilibrium under continuous light and a stuck-on fault. Stop at the first limit. Select and verify an independent series thermal cutoff from measured gradients, tolerances and overshoot before enclosed operation. Do not count on software, adhesive or a fuse to protect the plastic.
5. Follow the [A5 test](../history/2026-12-12/outputs/Falcon-Prep/optics/README.md) with fixed unpowered positioning. Require ≥300 added lux at center and ≥150 at each corner after warm-up. Reject glare, clipping, flicker, leaks or falling output. Recheck head balance and service access before permitting motion.
