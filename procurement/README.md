# Mr. Falcon · A3 shopping list

**[L1 bench revision](Lighting.md)** supersedes the original lamp drawings, old carts and power board labels. W5 is DIM only. Never connect power to it. The bare copper is unchanged.

One build requires one control board, one power board and one external cutoff pod. Three of each bare board have arrived. One bare control board passed the [14 eye circuit checks](Eye-review.md#bare-control-board--first-sample). See the [first power board checks](power/Checks.md) for the unpowered sample. Other circuits and boards still need inspection and testing. Populate a single set first. Keep the other six boards unpopulated until testing is complete.

[Filament shelf](Filament.md) · [Main lamp status](Lighting.md) · [Purchase snapshot](inventory.csv) · [Filterable parts list](shopping.csv) · [Wiring details](Harness.md) · [Assembly drawing](Assembly.pdf)

The completed DigiKey packing slip lists two Adafruit 6357 sensors and two 4397 cables shipped. No PCB assembly components were included. No separate order for the staged assembly list has been verified.

[Board component draft for review](DigiKey-L1-draft.csv) updates the earlier 45-line cart for one build. It replaces power R1 with 150EBK-ND and splits the relay pair into one 255-2963-ND for the pod and one AQY412EH-ND for power K1. The 46 rows exclude the sensor shipment and external lighting hardware. Other lines carry forward from the staged cart. Verify order history, existing cart and bench stock before importing. Do not combine the two lists.

[Control BOM](control/BOM.csv) · [Power BOM](power/BOM.csv) · [Pod BOM](pod/BOM.csv) · [Paper fit check](Fit-check.pdf) · [Independent review](Independent-review.md)

## A3 CTRL module alignment · first sample

Unpowered visual check only. The spare ESP32-S3 appeared aligned with both 22-hole rows (J1 and J2), USB ports toward USB. One TMC2209 appeared aligned over both PITCH (J3 and J4) and YAW (J5 and J6), matching EN and VS to the board labels. The two inner pins extend over solid PCB. Keep them intact and avoid pressing the module into the bare board.

Use the [specified sockets](control/BOM.csv). On each driver, verify both outer rows seat evenly and the inner pins clear the board with the sockets installed. The nominal clearance estimate is 2.51 mm from the [8.51 mm socket height](https://suddendocs.samtec.com/prints/ssw-1xx-xx-xxx-x-xx-xxx-xx-mkt.pdf) less the [6 mm modeled pin projection](https://github.com/bigtreetech/BIGTREETECH-Stepper-Motor-Driver/tree/master/TMC2209/V1.3/3D). Actual clearance, contact and electrical operation remain unverified.

## Amazon first

These exact listings were checked on December 20, 2026. Prices and stock can change. Check the tool drawer before ordering supplies.

| Item | Listed USD | Coverage |
|---|---:|---|
| [Classic Arduino Nano A000005](https://www.amazon.com/dp/B0097AU5OU) | 25.70 | One ATmega328P board sold by Arduino. Also source two 15-position sockets. |
| [TUOFENG 28 AWG wire](https://www.amazon.com/dp/B07G2HFCS1) | 15.59 | Flexible signal leads only. Already have 24 AWG. |
| [M2.5 nylon assortment](https://www.amazon.com/dp/B0FPMC9917) | 9.99 | Check available lengths against mounts first. |

Use exact component numbers for sockets, converters, timing and protection parts. Distributor links below are searches. Marketplace titles alone do not verify the manufacturer or package. Generic JST-compatible kits may use angled headers or unsuitable wire. The two boards need 2 mm top-entry PH headers. The five-wire harness must be straight through by pin number.

## Return review

Start with the superseded eye module and 40 mm speakers. Check eligibility in the purchasing account. Retain items still needed for bench work. Do not return the two motors or the driver pair. The rod should grip the clamp and match the bearing bore. Keep the 5 mm set until the mechanical fit is confirmed.

| Prior purchase | Evidence | Recommendation |
|---|---|---|
| [uxcell 5 mm stainless rod](https://www.amazon.com/dp/B082ZNZ8G2) | Delivered | Compare with new shafts before returning extras |
| [Waveshare 0.71 inch dual eye module](https://www.amazon.com/dp/B0DRHYF8ZS) | Delivered | Return candidate • replaced by GC9A01 |
| [PAUTIX warm 5 V COB strip](https://www.amazon.com/dp/B08X1QMRKK) | Delivered | Return if unused • separate USB light, A3 specifies a star LED |
| [PWM MOSFET modules](https://www.amazon.com/dp/B07D3PZQ7P) | Delivered | Return if unused • A3 has dedicated switching |
| [40 mm speaker 8 ohm 2 W](https://www.amazon.com/dp/B0G521GGM3) | Delivered | Return candidate • six 40 mm speakers, A3 specifies 28 mm |
| [HUSB238 power modules](https://www.amazon.com/dp/B0G458HNSS) | Delivered | Return if unused • no USB PD input on A3 |
| [Anker Nano 30 W](https://www.amazon.com/dp/B0B2MM1W65) | Delivered | Optional return if bought solely for lamp • USB charger, unrelated to Arduino Nano |
| [Perfboard and terminal kit](https://www.amazon.com/dp/B0HDC8P4T5) | Delivered | Optional return if sealed • custom PCBs replace perfboard, useful for fixtures |
| [USB-C breakout](https://www.amazon.com/dp/B0HQ3WRNL7) | Delivered | Return if unused • USB breakout absent from A3 |
| [Precrimp SM style connectors](https://www.amazon.com/dp/B0CLV48D6V) | Ordered | Optional return if unused • SM 2.5 mm cannot mate with PH 2 mm. Check other loom uses |
| [ProCircFix 3.3 V fixed buck converter 5-pack](https://www.amazon.com/dp/B0FP2TLXYW) | Ordered | Bench only • check before returning, no direct A3 footprint |
| MECCANIXITY 4.5 × 100 mm rods, 5 pack | Ordered | Return candidate • undersized for intended 5 mm bearings and pulleys |
| XiKe 625ZZ 5 × 16 × 5 mm bearings, 10 pack | Ordered | Compare to first bearings before returning extras |

## Parts by action

C = control, P = power, S = supervisor pod. Quantities are required counts for one build. Subtract verified stock once. Repeated values on the loom are additional to board quantities. Check through-hole body sizes and pinouts before soldering. Parts labeled Hold await engineering review. Do not power the assembly from this shopping list.

### Source

| Qty | Part | Position or use | Notes |
|---|---|---|---|
| 2 | [SSW-122-01-G-S](https://www.digikey.com/en/products/result?keywords=SSW-122-01-G-S) | C.J1, C.J2 | Samtec single-row socket, 2.54 mm pitch. |
| 4 | [SSW-108-01-G-S](https://www.digikey.com/en/products/result?keywords=SSW-108-01-G-S) | C.J3, C.J4, C.J5, C.J6 | Samtec single-row socket, 2.54 mm pitch. |
| 2 | [B4B-PH-K-S](https://www.digikey.com/en/products/result?keywords=B4B-PH-K-S) | C.M1, C.M2 | JST PH top-entry board header, 2 mm pitch. |
| 2 | [25YXJ100M5X11](https://www.digikey.com/en/products/result?keywords=25YXJ100M5X11) | C.C1, C.C2 | 100 µF 25 V radial, 5 mm body, 2 mm pitch. Pin 1 positive. Existing 6 mm caps exceed the layout envelope. |
| 10 | [C315C104M5U5TA](https://www.digikey.com/en/products/result?keywords=C315C104M5U5TA) | C.C3, C.C4, C.C5, S.C1, S.C2, S.C3, S.C4, S.C5, S.C6, S.C7 | 100 nF 50 V ceramic, 2.54 mm pitch. |
| 2 | [B5B-PH-K-S](https://www.digikey.com/en/products/result?keywords=B5B-PH-K-S) | C.P1, P.P1 | JST PH top-entry board header, 2 mm pitch. |
| 1 | [SN74HC32N](https://www.digikey.com/en/products/result?keywords=SN74HC32N) | C.U1 | Through-hole DIP-14. Preserve exact logic family. |
| 7 | [CFR-12JB-52-10K](https://www.digikey.com/en/products/result?keywords=CFR-12JB-52-10K) | C.R1, C.R2, C.R3, C.R4, C.R5, C.R6, C.R7 | Yageo miniature 1/6 W axial, 5.08 mm hole spacing. |
| 2 | [CFR-12JB-52-100K](https://www.digikey.com/en/products/result?keywords=CFR-12JB-52-100K) | C.R8, P.R2 | Yageo miniature 1/6 W axial, 5.08 mm hole spacing. |
| 3 | [TSR 1-2450](https://www.digikey.com/en/products/result?keywords=TSR%201-2450) | P.U1, P.U3, S.U7 | TRACO 5 V converter. Two on power, one on pod. |
| 1 | [TSR 1-2433](https://www.digikey.com/en/products/result?keywords=TSR%201-2433) | P.U2 | TRACO 3.3 V converter. |
| 1 | AQY212EH | S.K2 | Pod only |
| 1 | AQY412EH | P.K1 | L1 normally closed DIP4. Remove old W5 feed before fitting |
| 1 | CFR-12JB-52-150R | P.R1 | L1 power board only |
| 1 | [Arduino Nano A000005](https://www.amazon.com/dp/B0097AU5OU) | S.A1 | Classic 5 V ATmega328P Nano with downward headers. Check for two straight 15-pin rows. |
| 1 | [CD74HCT123E](https://www.digikey.com/en/products/result?keywords=CD74HCT123E) | S.U1 | PDIP-16 dual timer. Preserve HCT family. |
| 1 | [SN74HC74N](https://www.digikey.com/en/products/result?keywords=SN74HC74N) | S.U2 | Through-hole DIP-14. Preserve exact logic family. |
| 1 | [SN74HCT08N](https://www.digikey.com/en/products/result?keywords=SN74HCT08N) | S.U3 | Through-hole DIP-14. Preserve exact logic family. |
| 1 | [SN74HCT32N](https://www.digikey.com/en/products/result?keywords=SN74HCT32N) | S.U4 | Through-hole DIP-14. Preserve exact logic family. |
| 2 | [LM339N](https://www.digikey.com/en/products/result?keywords=LM339N) | S.U5, S.U6 | Through-hole DIP-14. Preserve exact logic family. |
| 2 | [220k ohm 1% axial](https://www.digikey.com/en/products/result?keywords=220k%20ohm%201%25%20axial) | S.R1, S.R2 | Metal film, ≥1/8 W, 7.62 mm hole spacing. Match tolerance. Body ≤6.3 × 2.5 mm preferred. |
| 6 | [47k ohm 1% axial](https://www.digikey.com/en/products/result?keywords=47k%20ohm%201%25%20axial) | S.R3, S.R4, S.R5, S.R6, S.R24, S.R25 | Metal film, ≥1/8 W, 7.62 mm hole spacing. Match tolerance. Body ≤6.3 × 2.5 mm preferred. |
| 2 | [10k ohm 1% axial](https://www.digikey.com/en/products/result?keywords=10k%20ohm%201%25%20axial) | S.R7, S.R27 | Metal film, ≥1/8 W, 7.62 mm hole spacing. Match tolerance. Body ≤6.3 × 2.5 mm preferred. |
| 2 | [4.7k ohm 1% axial](https://www.digikey.com/en/products/result?keywords=4.7k%20ohm%201%25%20axial) | S.R8, S.R9 | Metal film, ≥1/8 W, 7.62 mm hole spacing. Match tolerance. Body ≤6.3 × 2.5 mm preferred. |
| 4 | [100k ohm 0.1% axial](https://www.digikey.com/en/products/result?keywords=100k%20ohm%200.1%25%20axial) | S.R10, S.R11, S.R12, S.R13 | Metal film, ≥1/8 W, 7.62 mm hole spacing. Match tolerance. Body ≤6.3 × 2.5 mm preferred. |
| 3 | [10k ohm 0.1% axial](https://www.digikey.com/en/products/result?keywords=10k%20ohm%200.1%25%20axial) | S.R14, S.R16, S.R18 | Metal film, ≥1/8 W, 7.62 mm hole spacing. Match tolerance. Body ≤6.3 × 2.5 mm preferred. |
| 1 | [6.49k ohm 0.1% axial](https://www.digikey.com/en/products/result?keywords=6.49k%20ohm%200.1%25%20axial) | S.R15 | Metal film, ≥1/8 W, 7.62 mm hole spacing. Match tolerance. Body ≤6.3 × 2.5 mm preferred. |
| 1 | [1.78k ohm 0.1% axial](https://www.digikey.com/en/products/result?keywords=1.78k%20ohm%200.1%25%20axial) | S.R17 | Metal film, ≥1/8 W, 7.62 mm hole spacing. Match tolerance. Body ≤6.3 × 2.5 mm preferred. |
| 4 | [2.10k ohm 0.1% axial](https://www.digikey.com/en/products/result?keywords=2.10k%20ohm%200.1%25%20axial) | S.R19, S.R20, S.R21, S.R22 | Metal film, ≥1/8 W, 7.62 mm hole spacing. Match tolerance. Body ≤6.3 × 2.5 mm preferred. |
| 1 | [2.2k ohm 1% axial](https://www.digikey.com/en/products/result?keywords=2.2k%20ohm%201%25%20axial) | S.R23 | Metal film, ≥1/8 W, 7.62 mm hole spacing. Match tolerance. Body ≤6.3 × 2.5 mm preferred. |
| 1 | [560 ohm 1% axial](https://www.digikey.com/en/products/result?keywords=560%20ohm%201%25%20axial) | S.R26 | Metal film, ≥1/8 W, 7.62 mm hole spacing. Match tolerance. Body ≤6.3 × 2.5 mm preferred. |
| 1 | [LM4040C25ILP](https://www.digikey.com/en/products/result?keywords=LM4040C25ILP) | S.D1 | TI 2.5 V TO-92. Verify LP orientation. |
| 1 | [G5LE-1 DC5](https://www.digikey.com/en/products/result?keywords=G5LE-1%20DC5) | S.K1 | Through-hole SPDT, 5 V coil. Verify footprint and NC/NO before loading. |
| 1 | [1N4007](https://www.digikey.com/en/products/result?keywords=1N4007) | S.D2 | Axial DO-41. Band at K. |
| 2 | [2N7000](https://www.digikey.com/en/products/result?keywords=2N7000) | S.Q1, S.Q2 | TO-92. Check pins 1/2/3 source, gate, drain against actual datasheet. |
| 1 | [100k ohm 1% axial](https://www.digikey.com/en/products/result?keywords=100k%20ohm%201%25%20axial) | S.R28 | Metal film, ≥1/8 W, 7.62 mm hole spacing. Match tolerance. Body ≤6.3 × 2.5 mm preferred. |
| 2 | [SSW-115-01-G-S](https://www.digikey.com/en/products/result?keywords=SSW-115-01-G-S) | S.A1 sockets | Samtec 15-position strips under Nano. |
| 2 | [PHR-5](https://www.digikey.com/en/products/result?keywords=PHR-5) | P.P1 ↔ C.P1 | Straight through. Verify by pin number. |
| 2 | [PHR-4](https://www.digikey.com/en/products/result?keywords=PHR-4) | C.M1 and M2 | One per motor. Check winding pairs. |
| 18 | [SPH-002T-P0.5S](https://www.digikey.com/en/products/result?keywords=SPH-002T-P0.5S) | PH housings | 18 installed. Get 25 if crimping. Alternatively buy 5 double-ended and 8 single-ended compatible precrimped leads, 26 AWG. Verify wire length and current rating. |
| 2 | [33k ohm 0.1% axial](https://www.digikey.com/en/products/result?keywords=33k%20ohm%200.1%25%20axial) | Sense loom • Pitch and yaw VM | ≥1/8 W. Fit at source per Harness.md. |
| 5 | [10k ohm 0.1% axial](https://www.digikey.com/en/products/result?keywords=10k%20ohm%200.1%25%20axial) | Sense loom • VM shunts ×2, VIO ×2, inhibit ×1 | ≥1/8 W. Fit at source per Harness.md. |
| 1 | [1k ohm 0.1% axial](https://www.digikey.com/en/products/result?keywords=1k%20ohm%200.1%25%20axial) | Sense loom • Heartbeat | ≥1/8 W. Fit at source per Harness.md. |
| 2 | [470 ohm 0.1% axial](https://www.digikey.com/en/products/result?keywords=470%20ohm%200.1%25%20axial) | Sense loom • Axis requests | ≥1/8 W. Fit at source per Harness.md. |
| 1 | [1.80k ohm 0.1% axial](https://www.digikey.com/en/products/result?keywords=1.80k%20ohm%200.1%25%20axial) | Sense loom • 5 V sense | ≥1/8 W. Fit at source per Harness.md. |
| 1 | [8.45k ohm 0.1% axial](https://www.digikey.com/en/products/result?keywords=8.45k%20ohm%200.1%25%20axial) | Sense loom • Motion feed sense | ≥1/8 W. Fit at source per Harness.md. |
| 1 | 10k ohm 0.1% axial | RESET permanent termination |  |
| 1 | 2.20k ohm 0.1% axial | RESET switched branch |  |
| 1 | 220 ohm 3 W flameproof resistor | Motor rail discharge, verify pulse and heat before use |  |
| 1 | Momentary normally open button | RESET |  |
| 1 | [Flexible stranded wire assortment](https://www.amazon.com/dp/B07G2HFCS1) | 28 AWG signal, 26 AWG PH, 24 AWG tails, 22 AWG branches, 18 AWG trunk | 24 AWG purchased. Link covers 28 AWG only. Measure lengths before buying. |
| 1 | Heat shrink, wire labels, strain relief and keyed disconnects | Loom and moving head | Heat shrink purchased. Check remaining loom supplies. |

### Reuse

| Qty | Part | Position or use | Notes |
|---|---|---|---|
| 1 | ESP32-S3 N16R8, matching 44-pin board | Controller, J1/J2. Check 25.4 mm row spacing. |  |
| 2 | BIGTREETECH TMC2209 V1.3 | Pitch and yaw. Driver pair delivered. Inspect second module. |  |
| 2 | GC9A01 1.28-inch displays | Two pictured. Third is a spare. |  |
| 2 | Matching stepper motors and leads | Two motors delivered. Verify yaw harness. |  |

### Check stock

| Qty | Part | Position or use | Notes |
|---|---|---|---|
| 1 | Flux, fine electronics solder, solder wick, cutters, wire stripper, magnification and fume extraction | Check tool drawer first | Solder purchased. Check supplies and tools. |
| 2 | Normally closed home switches | One per axis | KW12-3 pack delivered. Verify physical fit and NC contacts. |

### Check fit

| Qty | Part | Position or use | Notes |
|---|---|---|---|
| 2 | [MKS2B041001C00JSSD](https://www.digikey.com/en/products/result?keywords=MKS2B041001C00JSSD) | S.C8, S.C9 | Candidate timing film, 1 µF ±5%, 5 mm pitch. Nominal 7.2 × 3.5 mm clears adjacent modeled bodies by 0.56 mm minimum. Dry-fit first. |
| 1 | [M2.5 nylon mounting hardware kit](https://www.amazon.com/dp/B0FPMC9917) | 8 fixing points. Check carrier depth before picking lengths. |  |
| 1 | INMP441 breakout and 100 nF bypass | Microphone | Prior audio kit canceled. Check acoustic mounting and buy one additional 100 nF capacitor. |
| 1 | Adafruit 3006 MAX98357A | I²S amplifier | Verify shell, power and existing stock first. |
| 1 | PUI AS02808MS-LWC100 | Speaker and gasket | 40 mm pack delivered. Check 28 mm enclosure before purchase. |
| 1 | Break-before-make DPDT switch, LED and 1k resistor | Mic mute and live indicator | Verify shell, power and existing stock first. |
| 1 | Momentary button | Tag | Verify shell, power and existing stock first. |
| 1 | LDD-300LW | L1 external driver | 300 mA. See Lighting.md before assembly |
| 1 | LT-4060 | L1 emitter | 10 mm Square 10. Check shipping |
| 1 | 3M 8810 | Bench interface | 0.25 mm sheet if needed |
| 1 | 910-40-2-23-2-B-0 | External bench only | If needed. Does not fit head |

### Hold

| Qty | Part | Position or use | Notes |
|---|---|---|---|
| 1 | GST60A15-P1J, matching jack and regional cord | Proposed 15 V adapter for A3 only. Never use on existing breadboard. | Pending protection and mechanical review. |
| 1 | SB540, DC fuse holders and fuses | Main plus four branches. Trip curves, inrush and temperature unresolved. | Existing BOJACK fuses need rating and trip-curve review. |
| 1 | Two-pole ARM switch | Check both load current and low-level contact ratings. | Pending protection and mechanical review. |
| 1 | Insulated external enclosure with cable restraints | Pod measures 118 × 93 mm. Allow for wire bends and clearances. | Pending protection and mechanical review. |

## Evidence and upkeep

Reconciled December 20, 2026 against four Amazon orders, cancellation and delivery emails, bench photos, OSH Park payment confirmation, A3 BOMs and the loom plan. Ordered means receipt is unconfirmed. Delivered does not prove remaining quantity. Keep private receipts and order identifiers outside Git. Update the CSV status after purchases, returns and fit checks and reflect changes here. No returns initiated. The checksum manifest identifies the private fabrication ZIPs. No manufacturing files are needed to use this list.
