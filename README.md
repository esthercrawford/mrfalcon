# Mr. Falcon

A desk lamp with two animated eyes, a belt-driven nod and a planned second axis for turning. The goal is a single wall plug and live voice conversations over Wi-Fi, with no computer or phone permanently attached.

**A3 bare boards received.** [Shopping list and inventory](procurement/README.md) · [A3 review](procurement/Independent-review.md). A belt-driven nod worked on the bench. Assembly, power-up and motion on the new hardware still require validation. Keep the 12 V bench prototype separate from the proposed 15 V system.

## Where to start

[Filament shelf and color plan](procurement/Filament.md) · [Main lamp status](procurement/Lighting.md)

[Design changes and affected parts](CHANGELOG.md) · [H1 hidden attachments](outputs/mounts/)

| Task | Files |
|---|---|
| Explore the mechanism | [Interactive assembly](history/2026-12-12/outputs/Falcon-Prep/Explore.html) · [Assembly sequence](history/2026-12-12/outputs/Falcon-Prep/build/Build.md) |
| Identify printed parts | [Print tracker](outputs/Falcon-print-tracker.md) · [Motor bracket](outputs/part11/) · [Pitch clamp and head bridge](outputs/parts20-21/) |
| Check the face | [Eye fit study](outputs/face/README.md) · [Curved sample](outputs/face/finish/) |
| Source A3 parts | [Shopping list](procurement/) · [Inventory](procurement/inventory.csv) · [Board placement](procurement/Assembly.pdf) |
| Earlier electrical design | [A2 overview](outputs/pcb/A2/README.md) · [Wiring](outputs/pcb/A2/Harness.md) · [Fit guide](outputs/pcb/A2/Fit-check.pdf) |
| Inspect the earlier A2 boards | [Control](outputs/pcb/A2/control/) · [Power](outputs/pcb/A2/power/) · [External motor cutoff](outputs/pcb/A2/pod/) |
| Trace the firmware | [Eye controller](history/2026-12-12/outputs/Falcon-Prep/controller/) · [Nod experiments](outputs/pitch-nod/) · [ESP diagnostic](outputs/pcb/A2/esp/) |
| Understand past decisions | [Handoff](HANDOFF.md) · [Earlier studies](history/2026-12-12/) |

Clone the repository and open the assembly HTML locally in a WebGL 2 browser. GitHub shows the source. The KiCad projects include board layouts, schematics, libraries, pin tables and saved check reports.

## Offline checks

With a C++17 compiler and a POSIX shell, run the following from the repository root.

```sh
./tools/check-models.sh
```

For the optional netlist audit, install the Python package `sexpdata` in a virtual environment and run `python3 audit.py` from `outputs/pcb/A2`. Neither check needs a connected device. These tests cover modeled behavior and pin assignments. They cannot establish physical cutoff timing or prove the hardware is safe.

## Scope

This is a screened source archive. Personal media, private receipts, raw flash backups, local credentials, generated toolchains and printer-ready G-code stay local. Printable geometry and editable 3MF projects are included. Check the current tracker before interpreting old print plans. Historical scripts may reference omitted assets, local tool paths or placeholder device IDs. Review them before use. No license for redistribution of the original project has been selected.
