# Falcon A1 · Independent engineering re-review of A1

**A1 verdict — NO ORDER.** The revised controller and power boards are a credible development design. The schematic and layout agree. Several hardware faults and physical interfaces still lack proof. I would reject a manufacturing release today.

I reviewed the revised generators, pin tables, board and schematic outputs, check reports, CAD construction and audio diagnostic alongside [the design notes](README.md) and [wiring schedule](Harness.md). This is a desk review. No assembled prototype, measurements or closed-shell audio test were available.

## Three release blockers, in priority order

1. **Motor fault behavior.** A1 correctly separates pitch and yaw via U1. With the ARM contacts closed, disconnecting the logic supply can leave motor power present with U1 and driver VIO unpowered. Another failure is a frozen low request followed by opening and reclosing ARM. The gate can re-enable torque immediately. Neither case meets the stated deliberate restart requirement. Make motor power contingent on healthy logic and deliberate rearm after power loss or fault. Verify with a restrained, unloaded fixture and observe actual VM and both enables during faults. Confirm both current settings, homing direction, open wires and behavior under gravity.
2. **Power margin and lamp.** The 12 V source loses voltage across the SB540, switch, fuses, harness and connectors. The schedule itself budgets 11 V. Establish the actual module-specific minimum and guaranteed worst-case margin before committing. Check simultaneous Wi-Fi transmit, audio, screens, motion and lamp load, motor regeneration and rail backfeed. The three branch fuse ratings sum to 3.5 A against a 3 A main fuse. Check coordination against trip curves. Verify K1 inrush into the [LDD driver](https://www.meanwell.com/Upload/PDF/meanwell_Led.pdf), switching losses, connector temperature and LED heat rejection. Keep the lamp branch off until verified.
3. **Actual fit and wire routing.** Require a full-scale unpowered mockup with the exact ESP, socket strips, two drivers, plugs, fasteners and cables. Verify row spacing, orientation, actual stack height and underside clearance. Confirm access to install and remove both boards, insulated wire exits and movement through both axes. An empty space reservation cannot retain a speaker, isolate a microphone or cool an LED.

## Disposition of all six A0 findings

| A0 issue | A1 review |
|---|---|
| Component overlap | **Specific conflict removed.** Both links are gone. Regulators moved to the power board. The solder-tail width error was corrected to twice the pin count and the 57-body check reran cleanly. |
| Mechanical clearance | **Improved, open.** Rail and Arch use mounting holes. The 1 mm structure screen assumes the modified 03. The 0.49 mm pairwise check exempts touching faces. Mount checks are separate. Rail foot pilot engagement is at most 2.8 mm above the tray before accounting for washers and actual screw length. Check retention and deck stiffness. The emitter, thermal spreader, full wiring, mute and arm switches, acoustic ports and external pod are outside the demonstrated fit. |
| One plug | **Architecture present, open.** Protected inlet and lamp path now specified. External pod and switching components still need integration and testing. With SYS5 wired directly to the ESP, keep USB service strictly off-board. |
| Shared enable | **Independent requests fixed.** Fault latch and sequencing remain unresolved as above. |
| Standalone audio | **Interfaces present, open.** The diagnostic compiles, uses stored Wi-Fi settings and exercises local I²S. It has no live Realtime exchange. Bench-test the two clock branches, microphone mute and level, speaker gain and power, echo, motor noise, antenna clearance, closed-shell reconnect, provisioning and authenticated relay without a computer. |
| Fabrication | **Native checks pass, release open.** Current reports show zero reported ERC, DRC, unconnected and parity errors. Populated GPIO and driver signal directions now have ERC types. SYS5 and VS are still passive at the module sockets. An incorrect pin assignment can pass every check. Independently reconcile actual pinouts, harness polarity, grounds and connector footprints. Quote both boards with components, harnesses and assembly after fixes. Discard the single-board A0 price. |

**Next decision** — repeat review after changes and evidence, then consider one controlled prototype. No batch purchase based on these results.

## A1.1 · Final delta review

**NO ORDER. Keep motor power physically disconnected.** The A1.1 proposal supersedes the 12 V assumption above. The 15 V arithmetic in [Harness.md](Harness.md) checks out at 13.00 V minimum and 15.57 V maximum before transients. This improves the budget. It does not demonstrate fault clearing on a current-limited source, or measure regulator, motor and lamp stress. Rename LED12 before fabrication so the 15 V branch cannot be mistaken for a 12 V accessory feed.

[Validation.md](Validation.md) correctly makes the independent supervisor mandatory. The eight truth-table rows in [audit.txt](audit.txt) still demonstrate immediate enable on stale requests without it. In [interlock.hpp](interlock.hpp) the healthy dwell, fresh reset sequence, idle checks and staged VM then W5 restore address sampled restart logic. [faults.cpp](faults.cpp) checks 1,600 sampled transitions. It explicitly accepts one high VM sample to enter Live. A single false VM bit cannot distinguish verified discharge from undervoltage or a failed sense lead. Implement and test separate confirmed-off, qualified-on and invalid conditions, with invalid forcing a latched stop. Require independent loss-of-logic shutdown, wire-break and stuck-contact detection and no automatic restart after a short fault between polls. Scope the actual delay to loss of torque.

The pod, protected feedback taps, actual sense wiring and mechanical support remain unfinished. A1.1 changes the requirements and model. It leaves the physical carrier dependent on an unbuilt subsystem. Close these findings and the outstanding fit, acoustic, thermal and assembly checks before fresh review.

## A1.2 · Supervisor model only

**Model findings addressed. NO ORDER.** The updated supervisor distinguishes confirmed discharge, ramp, on and invalid feedback. W5 requires 20 consecutive on samples. The tests explicitly cover rejection at 19 samples, a ramp interrupting qualification, and invalid feedback while live. The [reported 3,200 samples](faults.txt) cover selected transitions, not all timing histories. The implementation still depends on independent physical sensing, watchdog and contacts. Keep motor power disconnected pending hardware proof and fresh review.
