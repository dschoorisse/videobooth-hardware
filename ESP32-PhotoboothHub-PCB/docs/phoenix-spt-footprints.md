# Phoenix Contact pluggable connector references

This file keeps its historical name because the assembly and review documents
link here. It now documents the selected mixed-pitch **Lock & Release** system
that replaces the previously listed fixed SPT terminal blocks. Each PCB header
is fitted to the board; each mating cable plug is purchased separately and
holds the field wires when the whole connector is unplugged vertically.

| References | PCB THT header | Matching cable plug | Pitch / poles | Published current |
| --- | --- | --- | --- | --- |
| J1 | `1809267` MSTBVA 2,5/2-G-5,08-LR | `1792517` FKC 2,5/2-ST-5,08-LR | 5.08 mm / 2 | 12 A IEC; 10 A UL on the FKC plug |
| J3, J4, J5 | `1809283` MSTBVA 2,5/4-G-5,08-LR | `1792533` FKC 2,5/4-ST-5,08-LR | 5.08 mm / 4 | 12 A IEC; 10 A UL on the FKC plug |
| J2, J7 | `1817990` MCV 1,5/2-GF-3,5-LR | `1817233` FK-MCP 1,5/2-ST-3,5-LR | 3.5 mm / 2 | 8 A IEC; 8 A UL on the plug |
| J6 | `1818009` MCV 1,5/3-GF-3,5-LR | `1817246` FK-MCP 1,5/3-ST-3,5-LR | 3.5 mm / 3 | 8 A IEC; 8 A UL on the plug |

## Fit and use

All listed headers are one-row THT parts with the mating axis normal to the PCB.
The plugs have an integrated Lock & Release ejector lever that positively
retains the plug and releases it for vertical removal. The conductor entries
face upward when mated. Phoenix's product pages classify the large FKC plugs as
COMBICON MSTB 2,5 and the small FK-MCP plugs as COMBICON MC 1,5, and list their
exact matching headers under compatible mating parts.

The small wire clamps accept bare flexible 0.14–1.5 mm² wire; this covers the
specified 0.2–1.5 mm² stranded wire without ferrules. The large plugs accept
2.5 mm² nominal conductors and also meet the required range. Use the integrated
push button or the specified operating tool to open the spring clamp as needed.
Confirm strip lengths from each plug's data sheet when preparing cables.

The electrical headline values are not a board-level current qualification.
The selected 201-LED maximum at 50 mA per pixel is 10.05 A (50.25 W at 5 V)
before controller load. That exceeds the large plug's 10 A UL rating and the
previous 8 A / 40 W review assumption. Actual operating current, fuse selection,
power paths, ambient derating and thermal rise must be qualified before claiming
that the complete board supports the requested maximum. J7's camera branch is
also provisional: its expected current must be checked against the 8 A small
connector rating and the relay contact path.

The changed footprints are installed and routed; native electrical checks and
header-envelope review are recorded in the [connector change record](connector-change.md).
The local STEP models cover the headers only. Physical cable-plug fit, vertical
release access and operating-load qualification remain prototype checks.

## Primary manufacturer sources

- [MSTBVA 2-pole header, 1809267](https://www.phoenixcontact.com/en-gb/products/pcb-header-mstbva-25-2-g-508-lr-1809267)
- [FKC 2-pole plug, 1792517](https://www.phoenixcontact.com/en-us/products/pcb-plug-fkc-25-2-st-508-lr-1792517)
- [MSTBVA 4-pole header, 1809283](https://www.phoenixcontact.com/en-us/products/pcb-header-mstbva-25-4-g-508-lr-1809283)
- [FKC 4-pole plug, 1792533](https://www.phoenixcontact.com/en-gb/products/pcb-plug-fkc-25-4-st-508-lr-1792533)
- [MCV 2-pole header, 1817990](https://www.phoenixcontact.com/en-de/products/pcb-header-mcv-15-2-gf-35-lr-1817990)
- [FK-MCP 2-pole plug, 1817233](https://www.phoenixcontact.com/en-pc/products/printed-circuit-board-connector-fk-mcp-15-2-st-35-lr-1817233)
- [MCV 3-pole header, 1818009](https://www.phoenixcontact.com/en-pc/products/pcb-header-mcv-15-3-gf-35-lr-1818009)
- [FK-MCP 3-pole plug, 1817246](https://www.phoenixcontact.com/en-us/products/pcb-plug-fk-mcp-15-3-st-35-lr-1817246)
