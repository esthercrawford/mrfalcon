# Project handoff

See [A3 procurement](procurement/) for ordered hardware, parts still needed and return candidates. A2 is historical.

## Bench evidence

Both eyes worked earlier. After installation only front right lit. See the [A3 eye review and harness acceptance checks](procurement/Eye-review.md) before assembly. The pitch motor moved first with the belt off, then under belt load. A visible nod worked. Earlier bench trials also showed intermittent current limiting and reversed supply clips. Do not infer a wire's function from its color, reuse historical test settings blindly or treat old upload scripts as commissioning procedures.

The shaft and bearing fit remains important. The pitch clamp grips the shaft and moves with it. The bearings provide the rotation. Confirm actual diameters and play before selecting a replacement shaft. Keep the head supported when torque is removed.

## Design choices

* Replace loose breadboard connections with retained wiring and serviceable electronics. A0 was the first carrier. A1 split control and power. A2 adds an external motor cutoff and feedback. Earlier pricing covered a different design.
* The ESP32-S3 provides Wi-Fi. Keep long-lived service credentials off the device. Standalone voice still needs an authenticated service, physical microphone and speaker tests, reconnect behavior and an end-to-end conversation with the shell closed.
* Keep external surfaces smooth and curved. Place seams away from visible faces and trim internal weight only where strength and fit allow. Fit samples and spare parts are tracked separately.
* The earlier assembly files and revision I geometry are in the [history tree](history/2026-12-12/work/prep/buildstudy/I/). The [A2 STEP study](outputs/pcb/A2/A2-assembly.step) records proposed packaging. Clearance studies do not authorize irreversible changes to an existing part.

## Next evidence needed

1. With power and USB disconnected, check module spans, base clearance and motor identification against the [fit guide](procurement/Fit-check.pdf).
2. Resolve the [A3 review findings](procurement/Independent-review.md) on an instrumented fixture before any powered motion trial. Real enable levels, rail sequencing and loss of torque require measurements.
3. Verify the complete wiring, enclosure, thermal behavior, Wi-Fi and acoustics. Before assembling further sets, validate one complete unit and review the results.

## Keeping a useful history

Commit revised CAD sources with their exports. Update the print tracker when a job is submitted and again when its outcome is known. Record what changed, what was measured and what is still uncertain. Screen new files for private data before pushing to this public repository.
