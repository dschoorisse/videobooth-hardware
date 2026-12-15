# Pluggable connector change

For revision 1.4 use [the current connector table](revisie-1-4.md#voeding-en-kabels). J3, J4 and J5 all take Weidmüller 2496210000 and removable screw plug 1502060000. J8 uses 2445180000 and 1501860000. The Phoenix LED connectors below are historical.

Revision 1.1 moves the 12 A two-pole pair to J8 and introduces the 32 A pair on J1. See the [current review](../REVIEW.md).

## September 2026 record

The seven fixed Phoenix SPT terminals are replaced by vertical THT headers
with removable Lock & Release cable plugs. This retains the existing connector
pin assignments while letting the complete field-wiring plug unplug as one
piece. All conductor entries face upward, and the plugs are removed vertically.
The change uses one PCB pad per pole; the former SPT footprints had duplicated
solder pins. The schematic connectivity is unchanged (179 electrical pin
nodes).

## Selected mating pairs

| References | Qty | Fitted PCB header | Separate mating cable plug | Pitch / IEC current |
|---|---:|---|---|---|
| J1 | 1 | Phoenix `1809267` MSTBVA 2,5/2-G-5,08-LR | `1792517` FKC 2,5/2-ST-5,08-LR | 5.08 mm / 12 A |
| J3, J4, J5 | 3 | Phoenix `1809283` MSTBVA 2,5/4-G-5,08-LR | `1792533` FKC 2,5/4-ST-5,08-LR | 5.08 mm / 12 A |
| J2, J7 | 2 | Phoenix `1817990` MCV 1,5/2-GF-3,5-LR | `1817233` FK-MCP 1,5/2-ST-3,5-LR | 3.5 mm / 8 A |
| J6 | 1 | Phoenix `1818009` MCV 1,5/3-GF-3,5-LR | `1817246` FK-MCP 1,5/3-ST-3,5-LR | 3.5 mm / 8 A |

The seven headers are fitted and the seven mating plugs are separate assembly
items. The small plugs accept bare flexible 0.14–1.5 mm² conductors; the large
FKC plugs accept bare flexible 0.2–2.5 mm² conductors. Both ranges cover the
specified 0.2–1.5 mm² stranded wire without ferrules. Strip 10 mm for FKC and
9 mm for FK-MCP. Use the plug actuator or
an operating tool to open the spring clamp. The listed Phoenix product pages
identify these header/plug combinations as compatible mating parts and specify
Lock & Release retention.

## Preserved pin assignments

Pin numbers refer to the PCB footprint and schematic, not an assumed viewing
side of a loose plug. Follow the board legends when preparing the harness.

| Port | Function | Pins in numerical order |
|---|---|---|
| J1 | Main 5 V input | 1 GND; 2 +5 V input |
| J2 | Input button | 1 BTN; 2 GND |
| J3 | Front LEDs | 1 fused +5 V; 2 GND; 3 DATA; 4 CLOCK |
| J4 | Printer LEDs | 1 fused +5 V; 2 GND; 3 DATA; 4 CLOCK |
| J5 | Down LEDs | 1 fused +5 V; 2 GND; 3 DATA; 4 CLOCK |
| J6 | DMX | 1 isolated GND; 2 B; 3 A |
| J7 | Camera relay contacts | 1 NC; 2 COM |

## Placement and mechanical envelope

The board outline remains **116 × 113.5 mm**. The four wide-pitch headers are
arranged along the upper edge, with the following placement coordinates in mm
(X, Y, rotation):

| Reference | Placement |
|---|---:|
| J1 | (20.24, 34, 0°) |
| J3 | (41.56, 34, 0°) |
| J4 | (73.04, 34, 0°) |
| J5 | (104.52, 34, 0°) |
| J2 | (25, 119.5, 90°) |
| J7 | (39, 129.5, 0°) |
| J6 | (120, 119, 90°) |

J7's final 0° in-plane orientation places it horizontally along the edge to
clear R27 and the relay envelope. J2 remains at 90°.

Mounting-hole centers are H1 (20, 53), H2 (120, 53), H3 (24, 131), and H4
(116, 131) mm. H1 and H2 move down from their prior upper-edge positions
while retaining the outline.

Because exact cable-plug STEP models are not available for the selected parts,
the PCB uses conservative **project clearance envelopes**, not manufacturer
dimensional claims: large pairs reserve Y = −12…+4.5 mm from the header datum;
small pairs reserve Y = −11.5…+4.5 mm. These envelopes reserve planar space for
the mating plugs; they do not model lever stroke or vertical removal clearance.
Verify actual samples, wire bend, vertical release access and enclosure height
before relying on mechanical fit. The header STEP bodies do not establish
cable-plug fit.

## Electrical qualification and checks

The selected 201 NS107S pixels at up to 50 mA each imply **10.05 A / 50.25 W
at 5 V before controller load**. The user expects this only during brief bright
pulses. That peak still exceeds the previous 8 A design assumption; the
selected main plug's UL rating is 10 A. Do not treat the older assumption or
the connector headline ratings as approval of the complete system at this peak.
Confirm branch currents, pulse current, fuse behavior, source, wiring, copper
temperature rise and the J7 camera/relay path at the actual operating load.

The current DRC reports 0 violations and 0 unconnected items. Its 16 known
metadata warnings are preserved and verified pre-existing (15 BOM-attribute
warnings and one Q1 part mismatch). ERC reports 0 errors. The final connector
netlist audit has 179 electrical pin nodes and unchanged connectivity. Reports
and input hashes are linked in the [current validation summary](validation/README.md).
The connector top view is [pcb-connectors-top.png](pcb-connectors-top.png).
Mechanical sample fit and enclosure-height checks remain to be completed.

## Manufacturer sources

- [MSTBVA 2-pole header 1809267](https://www.phoenixcontact.com/en-gb/products/pcb-header-mstbva-25-2-g-508-lr-1809267) and [FKC 2-pole plug 1792517](https://www.phoenixcontact.com/en-us/products/pcb-plug-fkc-25-2-st-508-lr-1792517)
- [MSTBVA 4-pole header 1809283](https://www.phoenixcontact.com/en-us/products/pcb-header-mstbva-25-4-g-508-lr-1809283) and [FKC 4-pole plug 1792533](https://www.phoenixcontact.com/en-gb/products/pcb-plug-fkc-25-4-st-508-lr-1792533)
- [MCV 2-pole header 1817990](https://www.phoenixcontact.com/en-de/products/pcb-header-mcv-15-2-gf-35-lr-1817990) and [FK-MCP 2-pole plug 1817233](https://www.phoenixcontact.com/en-pc/products/printed-circuit-board-connector-fk-mcp-15-2-st-35-lr-1817233)
- [MCV 3-pole header 1818009](https://www.phoenixcontact.com/en-pc/products/pcb-header-mcv-15-3-gf-35-lr-1818009) and [FK-MCP 3-pole plug 1817246](https://www.phoenixcontact.com/en-us/products/pcb-plug-fk-mcp-15-3-st-35-lr-1817246)
