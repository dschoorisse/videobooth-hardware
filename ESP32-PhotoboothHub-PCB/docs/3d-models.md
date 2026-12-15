# Project 3D models

## Fitted revision 1.4 assembly

[KiCad top view](pcb-rev1-4-top.png) · [FreeCAD inspection assembly](../enclosure/Photobooth-DIN-met-PCB-rev1-4.FCStd)

[Detail of J3 and J8](J3-J8.png) · [Assembly and clip instructions](../enclosure/README.md)

All 84 model references resolve here for the 69 components. KiCad 10 supplies 61 via KICAD10_3DMODEL_DIR and the project supplies 23 via KIPRJMOD. H1–H4 are holes. The FreeCAD assembly embeds the shapes and labels each of the four headers and four plugs by reference (J3, J4, J5, J8). J4 and J5 reuse both J3 models at their own pin-1 coordinates. The three four-pole plugs are identical.

The four orange Weidmueller_*_Dimensional.step files replace the old grey clearance blocks. Rebuild them with FreeCAD Python and [weidmuller_models.py](../tools/weidmuller_models.py). These are local orientation aids. The SL bodies are 8.43 mm deep and 12 mm tall. BLT plugs use 12.2 mm depth, 31.8 mm overall height and 8.4 mm insertion. The screw side faces the upper PCB edge. Check the actual key, cable clearance and pin order with the mated pair before soldering. Detail geometry is approximate. See [BLT drawing C 16018, page 7](https://asset.conrad.com/media10/add/160267/c1/-/ru/000321971DS01/list-technickych-udaju-321971-weidmueller-zasuvkovy-konektor-na-kabel-blsl-508-pocet-polu-13-rastr-roztec-508-mm-1500610000-24-ks.pdf#page=7) and [header data](https://datasheet.weidmueller.com/pdf/en/2496210000/scope/2/).

F5 uses the nominal KiCad 1206 fuse body with a local land pattern. The Olimex STEP is still the available Rev L geometric reference. The electrical review assumes N1.

## Fitted revision 1.3 assembly

All 60 component references on the saved board resolve to STEP geometry. The four M3 mounting holes are drilled features. Their screws, the two clip assemblies, the inserts and the lid hardware appear in the complete enclosure model. The PCB 3D viewer opens with the cable plugs, fuses and JP1 shunt fitted. Each accessory has its own entry under the footprint's 3D models. [KiCad top view](pcb-rev1-3-top.png) · [FreeCAD inspection assembly](../enclosure/Photobooth-DIN-met-PCB.FCStd)

| References | Geometry used |
|---|---|
| J1 | Phoenix 1720576 PCB header and Phoenix SPC 1718481 cable plug. [Plug STEP](https://rspsupply.com/images/downloads/Phoenix/1/Phoenix%201718481/simplified%203d%20model%20of%20the%20item.stp) |
| J2, J7, J6 | Manufacturer STEP models for both sizes of MCV board header (1817990, 1818009) and the corresponding FK-MCP cable plugs (1817233, 1817246). [Two-pole plug](https://www.phoenixcontact.com/en-us/products/pcb-plug-fk-mcp-15-2-st-35-lr-1817233) · [Three-pole plug](https://www.phoenixcontact.com/en-us/products/pcb-plug-fk-mcp-15-3-st-35-lr-1817246) |
| J8, J3–J5 | Manufacturer MSTBVA headers (1809267 and 1809283). The two original FKC download links returned empty files. The fitted plugs use the Phoenix 1792575 eight-pole STEP with six or four complete interior pole pitches removed. Both original latch ends and the retained contacts are present. Model widths are 19.70 and 29.86 mm. Published widths are 19.68 and 29.87 mm. [Eight-pole source](https://rspsupply.com/p-722758-phoenix-contact-1792575-pcb-connector-fkc-25-8-st-508-lr.aspx) · [1792517](https://www.phoenixcontact.com/en-us/products/pcb-plug-fkc-25-2-st-508-lr-1792517) · [1792533](https://www.phoenixcontact.com/en-us/products/pcb-plug-fkc-25-4-st-508-lr-1792533) |
| F1–F4 | KiCad Keystone 3568 holder plus a separate drawing-based Littelfuse 0297 MINI fuse. The 25 A, 20 A and two 3 A bodies have the prototype colours. Blade tip is nominally 1.5 mm above the PCB. [Littelfuse outline and colours](https://www.littelfuse.com/assetdocs/littelfuse_datasheet_297_mini32v.pdf?assetguid=42c9dd21-a88e-4328-8e67-2f832444faf1) |
| JP1 | KiCad 2.54 mm header and a separate dimensional model of the red Harwin M7566-46 open shunt, 5.0 × 2.3 × 6.3 mm. [Harwin product and drawing](https://www.harwin.com/products/M7566-46) |
| K3 | The EasyEDA catalogue assigns the BRD-SS-112L family STEP to the QLRELAY BRD-SS-105L. All five tail centres agree with the carrier footprint. Model height is 15.0 mm. Allow the 15.5 mm body height on the 5 V relay drawing for production. [Exact catalogue entry](https://jlcpcb.com/partdetail/QLRELAY-BRD_SS105L/C22384955) · [Relay drawing](https://www.lcsc.com/datasheet/lcsc_datasheet_2407031731_QLRELAY-BRD-SS-105L_C22384955.pdf) |
| U2 and remaining electronics | Olimex Rev. L STEP with two KiCad sockets, plus the existing KiCad package models for the other components. |

Header tails were aligned at a section through the solder leads. For the plugs, contact rows and keyed cavities set the orientation. The illustrated seating depths are nominal. The simplified rigid mating geometries show small local overlaps at the illustrated seating depths. These placements represent installed height and the external envelopes. Spring-contact deflection and the latch stroke require a sample check. KiCad's refilled board passes DRC and schematic parity. The 329 solids in the STEP export clear the three printed enclosure pieces. The lower frame openings were extended by 1.15 mm to give the FK-MCP plugs about 1.0 mm clearance at the inner edge during withdrawal.

The placed J1 and J8 plug bodies have a 7.65 mm separating gap in plan view throughout straight insertion and withdrawal. Either plug can stay seated while the other is removed. The frame and hatch clear both withdrawal paths. Latch travel and cable bend radius remain prototype checks. [Enclosure assembly instructions](../enclosure/README.md)

After a footprint library refresh, run `tools/attach_3d_models.py` with KiCad's Python to restore the board-specific accessories on F1–F4 and JP1. The project connector footprints also carry the fitted plug transforms.

## Earlier revision 1.1

Revision 1.1 adds the aligned Phoenix 1720576 header STEP, sourced from the [manufacturer CAD file](https://rspsupply.com/images/downloads/Phoenix/1/Phoenix%201720576/Phoenix%201720576%20CAD%20data%20International.stp). See the [current review](../REVIEW.md).

## September 2026 record

[Four-angle render gallery](renders/connectors-20260926/index.html) · [PNG files and notes](renders/connectors-20260926/README.md)

Four local Phoenix Lock & Release header STEP envelopes are complete and
aligned with the header pad rows and body coordinates. The selected cable plugs
do not have exact local STEP models, so these header envelopes do not establish
the mated plug shape, wire bend, lever stroke or vertical removal clearance.
Verify actual parts and enclosure height before relying on mechanical fit. The
former SPT models and their renders describe the superseded layout. The four M3
mounting-hole footprints intentionally have no component body.

| References | Model | Fidelity |
|---|---|---|
| U2 | `ESP32-PoE-ISO_Rev_L.step` plus two KiCad `PinSocket_1x10` models | Official Olimex full-board assembly export on two single-row female sockets |
| J1, J3–J5 | `PhoenixContact_MSTBVA_*_Envelope.step` | Two header body envelopes; pin/body alignment checked; no cable-plug model |
| J2, J6, J7 | `PhoenixContact_MCV_*_Envelope.step` | Two header body envelopes; pin/body alignment checked; no cable-plug model |
| F1–F4 | `OptiFuse_CNT-06_MICRO2.step` | Verified holder envelope, terminals and retention peg; fuse not included |
| K3 | `QLRELAY_BRD-SS-105L.step` | Verified body envelope and five pin positions |
| Remaining fitted parts | KiCad 10 standard models | Model supplied by the installed footprint library |

The U2 source is Olimex's official
[`ESP32-PoE-ISO_Rev_L.step`](https://ftp.olimex.com/TEMP/ESP32-PoE-ISO-step-export/ESP32-PoE-ISO_Rev_L.step)
export. Olimex warns that individual component heights were not fully checked.
The model is aligned to the verified 28 × 98.15 mm module outline and placed at
the 8.5 mm top surface of two standard KiCad 1×10, 2.54 mm-pitch female socket
models. This represents the intended removable assembly. Confirm the final
socket and male-header mating dimensions before ordering; nominally equivalent
parts can have different insertion depth, tail length and contact geometry.

The non-connector project models are dimensional envelopes generated from the
manufacturer geometry documented in the related footprint notes. Legacy SPT
connector models in this project belong to the superseded board. Regenerate the
applicable models with FreeCAD 1.1:

```powershell
& 'C:\Program Files\FreeCAD 1.1\bin\freecadcmd.exe' '.\tools\generate_phoenix_header_envelopes.FCMacro'
& 'C:\Program Files\FreeCAD 1.1\bin\freecadcmd.exe' '.\tools\generate_3d_models.py'
```

The legacy SPT and OptiFuse STEP generators mirror their planar Y coordinates
for KiCad's STEP model coordinate convention. Do not use those SPT pin/body
envelopes to assess the selected Lock & Release footprints. Keep the existing
OptiFuse model aligned with its holder footprint.

After replacing placed footprints from the library, reattach the local models
with KiCad's bundled Python:

```powershell
& 'C:\Program Files\KiCad\10.0\bin\python.exe' '.\tools\attach_3d_models.py'
```

The connector-updated placement preview is [pcb-connectors-top.png](pcb-connectors-top.png).
It shows current header positions but does not validate cable plugs or physical fit.
The historical renders are [socket-side isometric](pcb-3d-sockets.png),
[opposite-side isometric](pcb-3d-sockets-opposite.png) and
[top view](pcb-3d-top.png). They depict the superseded connector layout and do
not verify current placement or coarse enclosure envelopes. Any future current-
board render will still need physical confirmation of tolerances, wire-bend
space and plug removal access.
