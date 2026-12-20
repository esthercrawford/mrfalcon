# Mr. Falcon A3 independent prototype review

**GO for a small batch of unpopulated engineering samples only.** The three reviewed archives are suitable for a fabrication quote and the fabricator’s usual CAM review. **HOLD assembled purchase, energizing, motion, enclosure release and production.** This is a file review. No parts were ordered, uploaded, built or powered.

## Archives reviewed

I verified SHA-256 against [the manifest](SHA256SUMS), ZIP integrity and byte identity of all 24 archived files with the CAM exports. Each ZIP has two copper layers, two masks, top legend, a closed rectangular profile and separate plated and nonplated drill files. The approval applies to these hashes only.

| Board | SHA-256 prefix | Size in mm | Component holes | Vias | Mounting holes |
|---|---|---:|---:|---:|---:|
| Control | 182015a11fe7 | 54 × 57 | 168 | 71 | 2 |
| Power | 45dd7443afa7 | 50 × 38 | 33 | 0 | 2 |
| Pod | f4c1f48839ec | 118 × 93 | 238 | 62 | 4 |

I matched each component and mounting hole against its pin-table position and drill diameter. Remaining drills are 0.30 mm vias. Both copper layers contain flashes at every plated drill and filled regions. Both masks have openings for every component lead. KiCad reports zero ERC messages, DRC violations, unconnected pads and footprint errors across all three designs. I did not perform an independent copper-to-netlist extraction.

## Design verdict

Pin-to-net assignments match A2.1 throughout. Both TMC2209 sockets retain 12.70 mm row spacing at 2.54 mm pitch. The two P1 plugs agree on VM, ground, SYS5, ground and DISP3. A3 uses 1.04 mm module socket holes, 1.05 mm for pod D2 and 0.75 mm for PH connectors with offset housing envelopes. Pod RT1 and RT2 now measure about 11.4 and 23.9 mm along their routed paths. None of the four timing nets changes layer. No remaining issue identified in this pass requires changing copper before a bare-board trial.

## What the samples must prove

1. Verify the fabricator preview shows each profile, correct dimensions, both drill classes and the specified finished holes. Inspect delivered boards unpowered against the assembly map, including pin 1, D2 polarity, socket and connector seating, supply isolation and ground continuity.
2. Keep enclosure fit open. The reported yaw clearance study passes at 0.6 mm expansion and collides at 0.7 mm. Check actual yaw hardware, harness bends, deck tolerances and full travel before committing the enclosure.
3. Require a separate power-up review for a restrained, motor-free test fixture. Measure supply sequencing, watchdog timeouts, VM discharge and both actual enable pins. Test broken returns, relay faults and controller resets. The two sense taps share copper. The model cannot prove successful interruption at either driver.
4. Keep production blocked until thermal, protection, motion, Wi-Fi and wall-only conversation tests pass on the assembled hardware. The heartbeat diagnostic does not qualify a motion application.
