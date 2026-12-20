# Mr Falcon · Head motion study

Open the self-contained lab · [Test log](Test-results.txt) · Current Onshape drive · [Build index](../START.md)

**Simulation only.** This design study uses the same C++ pose planner as the bench firmware. It adds a supervisory controller and slower candidate timing in a separate desktop and browser build. None of the four ESP32 builds output motor signals. No board, account, server or installation is needed to try the lab.

## Try one failure

1. Start at the virtual fixture center. Click **Check center**. Each axis moves 1.5° and returns. At 5.6 seconds the check is complete.
2. Choose **Arm simulation**, then **Poke poke**. During a dip select **Motor supply lost**. The last requested position stays visible. Actual motion after a power cut depends on gravity, inertia and support. Explore that separately.
3. Select **All signals healthy**. Observe that motion stays locked. **Reset to center** represents a person supporting and recentering the virtual mechanism. It clears the transient state. Check center, arm and choose a fresh command. No command is queued for restart.
4. Try **Turn switch stuck active** before the reference check. A switch stuck open can look like a valid center contact until the shaft moves away. A simulated jam at rest similarly needs a motion request to become visible.

## Timing decision

Keep the 5.26 s double poke. Increase a 15° turn from 1.6 to 2.0 s, with a 2 s minimum and 4 s for a complete 30° sweep. For other nods, allow at least 1 s and 0.1 s per degree. Larger nods ease into the stop more gradually. The existing lamp and eye console still demonstrates the original timing. Use this lab for the revised drive proposal.

Smallest calculated angle left before the nominal mechanical stop, after subtracting an assumed 1° allowance and half a microstep, is shown below. Negative values use up the allowance. They do not prove physical contact.

| Axis and response assumption | [Earlier](Baseline.csv) | [Revised](Stopping.csv) |
|---|---:|---:|
| Turn, 50 ms | 3.64° | 4.08° |
| Nod, 50 ms | 4.23° | 4.53° |
| Turn, 100 ms with half braking | −0.54° | 2.44° |
| Nod, 100 ms with half braking | 0.57° | 2.17° |

[Stopping calculation](stopping.cpp) samples each moving axis every virtual millisecond across eight distinct starting poses and nine destination commands. Each row summarizes the tightest point for one axis and case. The first case assumes 33.83°/s² braking for turn and 69.28°/s² for nod. The second halves both values. The model uses the planner’s instantaneous speed, holds that speed through the delay and assumes constant deceleration after it. Remaining travel is distance to the [nominal pin stop](../dynamics/Review.md) along the travel direction, less speed times delay, speed squared divided by twice the braking acceleration, and the allowances. The assumed 1° covers unspecified uncertainty for comparison. It is not a measured tolerance. This calculation does not simulate continued acceleration, loss of braking power, compliance, slipping or passive rebound.

## What passed

- [Native checks](test.cpp) applied six interruptions at 5,261 instants across the poke including its endpoint and 5,600 instants during reference verification. The six were Stop, power loss, link loss, invalid measurement, missed tick and stale measurement. Each prevented further requested increments, cleared pending poses and retained the first fault. These 65,166 deterministic software cases are not independent hardware trials.
- Of 81 ordered gesture pairs, 74 completed and seven correctly rejected a poke away from center. The tests also covered clock rollover, both stuck-switch polarities, frozen feedback, interrupted two-axis transitions, invalid numbers, out-of-bounds readings and explicit recovery.
- The [browser test](test.cjs) runs the same compiled WebAssembly in a simulated DOM. It checks all eight selectable faults, manual Stop, reset, revised turn and nod durations, and the reference sequence. The lab has no physical I/O.
- Rebuild with Python 3, C++17 with the undefined behavior sanitizer, Zig 0.13.0 and Node with jsdom 24. Run **python3 rebuild.py** inside this directory. The script also embeds the side drawing from the existing console.

## What is still missing

[Guard logic](guard.h) consumes an assumed position sample independent of step counts. The [virtual mechanism](lab.cpp) generates that sample from the prior command until a fault is injected. The switches alone cannot supply continuous angle or reliably diagnose a broken wire. The physical design needs a verified sensing strategy. There is no automatic search from an unknown pose. The ±0.10° start window, assumed switch transition at 0.35°, 0.25° tracking threshold and 20 ms sample-age limit are test assumptions. A plausible but frozen signal at rest may go undetected.

The target grid assumes 200 full steps per revolution, 16 microsteps and 3 to 1 reduction. One output increment represents 0.0375°. Command limits are 400 increments in turn and 213 in nod. One virtual millisecond permits at most one increment on one axis. This integer schedule is for checking trajectories. The real pulse generator needs independent timing, measured jitter and verification while both displays refresh. The lab’s clock is virtual. Its link and power states are injected signals, with no real heartbeat detection or hardware cutoff.

Before powered motion, confirm actual motor and driver limits, reference hardware, position feedback, control-loop latency and physical inhibit. Verify guards, base restraint, cable travel and passive head support. Measure available torque, braking in both directions and unpowered travel on a captured fixture. Recompute margins with measured worst cases. Keep the electrical release and [head support review](../support/README.md) open.
