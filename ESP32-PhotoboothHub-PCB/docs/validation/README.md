# Connector-updated board validation

## Hardware revision 1.4

[Saved schematic ERC](rev1-4-erc.json) and [board DRC with refill and schematic parity](rev1-4-drc.json) report zero violations, unconnected items and schematic differences in KiCad 10.0.8. The [netlist audit](rev1-4-netlist.json) covers all 225 electrical pins and 69 component references. [Full results and limits](../revisie-1-4.md) include a negative test for pad and routing keepouts, a 4 mm DMX witness check on a copy, and a fitted STEP check against the three enclosure parts. The seven isolated nets were independently identified by a test rule on all 31 secondary pads. Keep the .kicad_pro and .kicad_dru together with the board.

## Hardware revision 1.3

| Check | Result |
|---|---|
| [KiCad 10.0.8 DRC](rev1-3-drc.json) | Zero unconnected items and schematic differences. Four keepout errors at the unplated mounting holes H1–H4. Running 10.0.8 on the incoming rev. 1.2 board found the same four pad UUIDs inside their own screw keepouts. |
| [Schematic ERC](rev1-3-erc.json) | Zero violations |
| [Populated board and enclosure](../../enclosure/README.md) | 329 STEP solids and 13 service corridors checked against the three printable parts. One degenerate Olimex solid was replaced by a conservative bounding box. |
| [Independent withdrawal of J1 and J8](../../enclosure/check_fit.py) | 7.65 mm between the actual plug projections along Y. The separating plane holds for the entire Z stroke. The opposite header and the three printed parts also clear the paths. |
| [J1 and adjacent J3](../../enclosure/check_fit.py) | The plug projections are separated by 1.10 mm along a horizontal axis at 30°. This is a lower bound for straight withdrawal in either order. The rigid models do not simulate moving latches, fingers or cables. |
| [Editable FreeCAD enclosure](../../enclosure/Photobooth-DIN.FCStd) | The three native feature trees match the incoming three solids in both directions of the volumetric difference check. Editing the J8 opening and recomputing changed the frame in both saved FCStd files. |
| [Bambu Lab A1 project](../../enclosure/Photobooth-DIN-A1.3mf) | Bambu Studio sliced both plates with zero slicer warnings. Basis and Deksel are on plate 1, Aansluitframe is on plate 2. Generic PETG, 0.4 mm nozzle, 0.20 mm layers, 4 walls, textured PEI. Approx. 143 g and 5 h 21 min across both plates. |
| [Purchasing BOM](../Bestel-BOM-rev1-3.csv) | All 60 current schematic references matched their MPN in the CSV. The remaining 15 order lines cover the cable plugs, fuse cartridges, shunt, module headers and mechanical hardware. |

## Hardware revision 1.2

| Check | Result |
|---|---|
| [KiCad 10 board DRC with schematic parity](rev1-2-drc.json) | 0 violations, 0 unconnected items, 0 parity differences using the project rule settings |
| [Schematic ERC](rev1-2-erc.json) | 0 errors and 0 warnings |
| [PCB top view](../pcb-rev1-2-top.png) | 116 × 123.5 mm at the outline centreline. J2, J7 and J6 share one bottom row |
| [Enclosure fit](../../enclosure/README.md) | Three closed printable meshes. CAD interference checks with the PCB assembly and the eight connector, four fuse and Ethernet service spaces passed |

The populated STEP export includes all eight mated connectors, four fuse cartridges and the JP1 shunt. All 329 solids clear the three printed parts. The separate service-space checks also pass. Revision 1.2 required removing J1 before J8. Nominal plug seating, release travel, wire bending, clip engagement and temperature under load require a prototype. [Model sources and fidelity](../3d-models.md)

## Hardware revision 1.1 · 2 December 2026

KiCad 10.0.0 checked the 60 schematic references and the refilled two-layer board with the existing rule severities. The exported schematic netlist has 207 component pin connections. The PCB contains four additional board-only mounting holes.

| Check | Result |
|---|---|
| [Schematic ERC](rev1-1-erc.json) | 0 errors and 0 warnings |
| [PCB DRC with schematic parity](rev1-1-drc.json) | 0 violations, 0 unconnected items and 0 parity differences |
| Board outline | 116 × 113.5 mm, measured on the routed outline centreline |
| Pin audit | All four Keystone 3568 holders have two plated pins per pole. F1 supplies F2/F3/F4. J3 and J8 share the F2 output. The three buffers and their bypasses use the corresponding branch supplies. U4.DE, U14 and R31 share the isolated enable net. |
| [Mechanical view](../pcb-rev1-1-top.png) | Top-side render of the saved PCB |

Full-power temperature rise, harness current distribution, case fit and end-to-end firmware operation require prototype measurements.

## Historical validation · September 2026

The following checks cover the saved connector-updated PCB (freeze at
2026-09-26 18:48:59). They supersede the clearly separated 14 September
historical routing report below.

| Check | Result |
|---|---|
| [PCB DRC](connector-board-drc.json) | 0 violations, 0 unconnected items; 16 existing metadata warnings retained |
| [Schematic ERC](connector-schematic-erc.json) | 0 errors, 0 warnings |
| [Netlist audit](connector-netlist-audit.json) | 179 electrical pin nodes; connectivity unchanged |
| [Input hashes](connector-input-sha256.json) | Identifies the frozen native design files |
| Visual placement | [Connector-updated top view](../pcb-connectors-top.png); confirms current placement, not physical plug fit |

The 16 DRC metadata warnings comprise 15 BOM-attribute mismatches and one Q1
symbol/footprint part mismatch; they were verified as pre-existing and retained.
The [pre-change DRC report](connector-baseline-drc.json) records the same 16
metadata differences with zero violations and zero unconnected items.
The current layout reserves conservative project planar envelopes for the
selected mating plugs. Exact plug STEP models are unavailable, and this report
does not claim a mated 3D fit. Confirm samples, wire bend, vertical release
access and enclosure height on the physical assembly.

The selected 201 NS107S pixels at 50 mA each represent a peak of **10.05 A /
50.25 W at 5 V before controller load**. This is expected only during brief
bright pulses, but still exceeds the previous 8 A design assumption. The DRC,
ERC and netlist results do not qualify thermal performance or the total power
path at that peak.

## Historical routing validation — 14 September 2026

> **Superseded baseline; not validation of the connector-updated board.** This
> report records the 14 September PCB with fixed Phoenix SPT terminals. That
> version used duplicated solder pins on each pole and its electrical pin-node
> count was 185. The working-copy schematic already had 179 pin-net nodes
> before this connector change, and retains exactly those 179 nodes afterward.
> Separately, each new PCB pole has one solder pad instead of two; this changes
> board copper geometry, not the schematic pin-node count.

The selected 201 NS107S pixels at up to 50 mA each represent **10.05 A / 50.25 W
at 5 V before controller load**. That exceeds the former 8 A design assumption;
the historical power-bus geometry and resistance calculations below do not
qualify the new peak load.

KiCad 10.0.0 checked the saved project after the compact U2-underlay placement
and final zone refill.

| Check | Result |
|---|---|
| [PCB DRC](compact-board-drc.json) | 0 violations, 0 unconnected items, 0 schematic-parity issues |
| [Schematic ERC](schematic-erc.json) | 0 errors, 0 warnings |
| Physical inventory | 56 schematic components, including DNP R9; four additional mounting holes |
| Routed copper | 402 track segments, 87 through vias, five copper zones |
| Manufacturing rules | Minimum track/ordinary clearance 0.25 mm; vias 0.9/0.3 mm; copper-to-edge 0.5 mm |
| Netlist comparison | All 59 nets and 185 electrical pin nodes match the placement checkpoint; only C8/C9 part metadata/value changed |
| Visual review | Updated compact 3D assembly render confirms Phoenix terminal model/pad alignment; native copper checks cover the saved layout; stacked SMD clearance still requires a physical socket/header check |

Reports include their configured ignored checks. The existing ERC configuration
and board severity settings were preserved; no finding was excluded to obtain
these results. The isolation rule and added main-bus guard remain enabled.
[Input hashes](input-sha256.json) identify the checked native design files.

## Filled-copper review

- The front +5 V bus is **one filled polygon**, 622.22 mm². Cross-sections sampled
  every 0.01 mm along the F1-to-F4 feed span have a minimum width of **7.525 mm**.
  F1, all branch fuse feeds and the C7/controller spur are connected to it.
- The bottom primary GND zone is **one filled polygon**. Native polygon-membership
  checks confirm the Q1, U11, U9/U10 and C8/C9 ground vias connect to it. The two
  smaller front GND regions are stitched at (72, 134) and (72.5, 130.0669) mm;
  the smaller front DMX-GND region is stitched at (94.9, 122.05) mm.
- The six lighting outputs cross the bus on short back-layer bridges, totaling
  66.84 mm of back-layer track. Upper connector routes use the front layer.
- Native local copper polygons, with 0.002 mm conversion tolerance, give about
  **3.00 mm minimum primary-to-DMX separation** on both faces. The nearest pair
  is the ground-zone perimeter (3.0016 mm in the polygon calculation).
- J7.1→K3.2 (NC) and J7.2→K3.5 (common) each use four 2 mm segments per face.
  These contact nets remain separate from both ground systems.
- The compact placement shortens the carrier by 15 mm, moves the lower circuit
  block and its ground vias, moves D3 clear of the JP1 service-power route, and
  re-routes the +5 V, 3.3 V and camera-reset branches. Connectivity and the
  reviewed power/isolation geometry remain unchanged. The large U2 mechanical
  envelope remains on `Dwgs.User`; its
  same-plane courtyard is intentionally omitted so the three low-profile SMDs
  under the raised carrier are not treated as coplanar collisions.

The bus resistance integral is approximately **2.05 mΩ**, using 70 µm copper
and 20 °C resistivity of 1.724×10⁻⁸ Ωm. A resistor-sheet model of bottom GND alone
gave the following coarse return estimates; pad-contact boundary conditions
used both solder pins of each terminal pole:

| Return from J1 to | 0.5 mm mesh | 0.25 mm mesh |
|---|---:|---:|
| J3 | 0.531 mΩ | 0.537 mΩ |
| J4 | 0.787 mΩ | 0.819 mΩ |
| J5 | 1.041 mΩ | 1.154 mΩ |

The far return is approximately **1.1 mΩ**, or 8–9 mV at 8 A. Its roughly 10%
mesh variation is not a demonstrated error bound or a converged simulation.
These estimates exclude fuse/contact/cable resistance and heating, and do not
establish temperature rise, relay ratings or fuse-clearing behavior.

Two temporary witness boards separately checked the custom rules. The DMX
isolation witness detected all five deliberately invalid clearances. The bus
guard detected four foreign front-track/through-via intrusions while allowing
+5 V copper and back-layer signal tracks. Neither witness was merged into the
project.

## Reproduce the native checks

From the project directory, in PowerShell with KiCad 10 installed:

```powershell
$board = '.\ProPrj_New Project_2025-09-22_16-04-54_2026-09-08.kicad_pcb'
$schematic = [IO.Path]::ChangeExtension($board, '.kicad_sch')
& 'C:\Program Files\KiCad\10.0\bin\kicad-cli.exe' pcb drc --refill-zones --save-board --schematic-parity --format json --output '.\docs\validation\pcb-drc.json' $board
& 'C:\Program Files\KiCad\10.0\bin\kicad-cli.exe' sch erc --format json --output '.\docs\validation\schematic-erc.json' $schematic
```

Zone refill updates the PCB; save or close the editor first. After any design
change, rerun the checks and refresh the input hashes and previews. Remaining
physical, load and manufacturing qualification is listed in
[PCB layout review](../pcb-layout.md) and [schematic review](../../REVIEW.md).
