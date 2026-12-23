# Mr. Falcon change record

For each revision, record the reason, affected parts, dependencies, old files to retire, reusable stock, tests and remaining release conditions. Link the merged PR. A merge records a design decision. Physical test results and print counts belong in the [tracker](outputs/Falcon-print-tracker.md).

## 2026-12-22 · H1 · Hidden limb mounts · [PR #1](https://github.com/esthercrawford/mrfalcon/pull/1)

The original cosmetic shapes had no fasteners. [H1 geometry, fit checks and assembly order](outputs/mounts/) add direct attachments for all four paws and both haunches. Keep the existing smooth cream forelegs. Their original paw recess trapped the leg on the way in. The new socket allows an angled approach.

| Change | Affected parts | Consequence |
|---|---|---|
| Front shell bonding ports and pin seats | v445, v463/478, v467/482 | Reuse both legs. Replace the paw and front shell designs together. Dry-fit before bonding. |
| Removable paired pins | v455/470 to v443, v459/474 to v445 | Retire both old haunch plates unprinted. Remove hind paws before haunches. Keep the split clear. |
| Hardware and packaging | Ten 3 × 8 mm pins, eight soft sleeves, adhesive, A3 internals | Test retention and verify access and internal clearances before release. Dec 22 • pins and tubing ordered. Verify actual fit before releasing the trim. |
| Print records | 02, 03, straps, face and forelegs | Reconcile successful jobs, one broken strap and canceled face job. Keep sample pieces out of production counts. |

The archived revision I assembly and its exploded views still show the old interfaces. The H1 files take precedence for these eight parts. Recheck them if the chest contour, split plane, base rails, electronics envelope or paw placement changes.

## A3 · Eye harness review · [PR #7](https://github.com/esthercrawford/mrfalcon/pull/7)

The left screen went dark during a breadboard retest. [Eye harness checks](procurement/Eye-review.md) add accessible measurement contacts and one-set acceptance criteria. The ordered boards and printed face are unchanged.

## 2026-12-22 · Rear cover R3 · [PR #8](https://github.com/esthercrawford/mrfalcon/pull/8)

[Detailed rear shell](outputs/face/Rear/) replaces the coarse print draft. Reuse the R3B front, eye mounts and four existing screw locations. CAD clearance checked. Confirm the seam, wire routing and trim clearance on the physical print before fastening.

## 2026-12-23 · L1 lamp and N1 nose

[Lighting and sourcing](procurement/Lighting.md) · [Nose, muzzle and fit checks](outputs/lamp/). Retain the face and bare boards. Retire the old lamp harness, W5 power feed, power K1 and R1 selections, v776 and prior muzzle print. Pod unchanged. Independent review allows bench sourcing only. Reduced module allowance to 4.25 mm after catching a 0.25 mm overlap with the thermal tape. Print counts remain in the tracker.
