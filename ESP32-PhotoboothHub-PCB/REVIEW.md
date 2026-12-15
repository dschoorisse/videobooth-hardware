# Schematic changes and release checks

## Hardware revision 1.4 · 12 December 2026

[Wiring, design limits and prototype test](docs/revisie-1-4.md) · [Schematic](docs/PhotoboothHub-rev1-4.pdf) · [Board](docs/pcb-rev1-4-top.png) · [Order list](docs/Bestel-BOM-rev1-4.csv) · [Validation](docs/validation/README.md)

Use both high-current front feeds at full brightness. J3 and J8 now use Weidmüller SL/BLT 5.08HC. The two positive leads and two returns each use 2.5 mm² copper. J8 pin 1 is GND. The design load is 13.30 A for the front and 16.70 A for all LEDs at 50 mA per pixel. F1–F4 are 25/20/3/3 A MINI prototype values. F5 is a 2 A fast SMD fuse on the electronics branch. Check actual strip current, connector fit, voltage and temperature before series production. Earlier revisions below describe their original parts and current limits.

Revision 1.4 uses the same orange Weidmüller 2496210000 header and removable 1502060000 screw plug on J3, J4 and J5. J8 uses the two-pole pair. Keep the front leads on J3 and J8 together. Crossing a front lead with J4 or J5 can connect separately fused branches through the strip. Only J3 and J8 have the high-current front supply. [KiCad 10 assembly variants](docs/assembly-bom.md#ledbuffers-bestellen-in-kicad-10) preserve the onsemi default and record the Y14 TI buffers.

## Hardware revision 1.3

J8, the second front-strip feed, moved 12 mm toward the top edge. The J1 and J8 plug bodies clear each other by 7.65 mm throughout insertion and withdrawal in either order. The PCB is 116 × 129.5 mm and the enclosure is 133 × 145 × 42.6 mm. [Connector detail](docs/j1-j8-spacing.png) · [Print files and assembly](enclosure/README.md) · [Electrical and mechanical checks](docs/validation/README.md)

## Hardware revision 1.2

The carrier is **116 × 123.5 mm**, 10 mm longer at the lower edge. The shutdown button (J2), camera relay (J7) and isolated DMX output (J6) now form a single bottom row. Their contact rows are 8.5 mm inside the new edge and the cable plugs still mate perpendicular to the PCB. The four mounting holes retain their 1.1 coordinates. KiCad reports zero DRC violations, open connections, schematic differences or ERC violations. The matching rectangular enclosure measures **133 × 136 × 42.6 mm**, with a fixed connector frame and a removable two-screw hatch. [PCB view](docs/pcb-rev1-2-top.png) · [DIN enclosure and print files](enclosure/README.md) · [Validation](docs/validation/README.md)

For a full-white prototype at 25 °C, the candidate MINI ratings are **F1 25 A** and **F2 20 A**. Littelfuse's 75% continuous-loading guideline gives 18.75 A and 15 A respectively. At the design loads of 16.7 A for all LEDs and 13.3 A for the front strip, that leaves 2.05 A for electronics on F1. Confirm the actual auxiliary current, temperature correction, cable protection, and fault-clearing capability of the 5 V supply. J3 and J8 are each rated 12 A. If one feed opens, the other can carry the full 13.3 A without opening F2. Both front feeds are required for full output. [Littelfuse automotive fuse selection](https://www.littelfuse.com/assetdocs/automotive-passenger-car-catalog?assetguid=455de39d-b1d0-41f5-bcdc-c08d0451fa9c#page=99)

## Hardware revision 1.1 · 2 December 2026

The 5 V lighting load is **16.7 A (83.5 W)** at the design assumption of 50 mA per pixel. The controller, relay and DMX converter add to the input load. All eight connectors and four removable blade fuses fit the **116 × 113.5 × 1.6 mm** board. The layout specifies 70 µm copper on each face.

| Output | Pixels | Design current | Connector and protection |
|---|---:|---:|---|
| Front | 266 | 13.30 A | F2 supplies both J3 and J8. J3 carries +5 V, GND, DATA and CLK. J8 supplies the opposite strip end, pin 1 GND, pin 2 +5 V. Use a separate positive and return conductor from each connector. |
| Printer | 38 | 1.90 A | J4, F3 |
| Downlight | 30 | 1.50 A | J5, F4 |

**J1** uses Phoenix 1720576 and mating plug 1718481, rated 32 A. All three solder tails per pole participate. The main positive path from J1 through F1 to the F2 tap has 4.5 mm copper on each face. F2 feeds J3/J8 through 3.3 mm copper on each face. Both faces also carry the front return. J3 and J8 are each rated 12 A. Two equal-resistance feeds would carry 6.65 A apiece at full white. Cable length, conductor size, contact resistance and strip copper affect the split. If one feed opens, the other could carry 13.3 A while F2 still sees normal total current. The two-ended harness is part of the full-load design. Verify the strip-end pigtails, both branch currents and voltage at the farthest pixels under load. [Phoenix input header](https://www.phoenixcontact.com/en-nl/products/pcb-header-pcv-5-2-g-762-1720576) · [Input plug](https://www.phoenixcontact.com/en-gb/products/pcb-plug-spc-5-2-stcl-762-1718481) · [Four-pole output plug](https://www.phoenixcontact.com/en-gb/products/pcb-plug-fkc-25-4-st-508-lr-1792533) · [Two-pole output plug](https://www.phoenixcontact.com/en-us/products/pcb-plug-fkc-25-2-st-508-lr-1792517)

**Fuse holders and cartridges.** F1–F4 use four identical Keystone 3568 through-hole holders and standard Littelfuse 0297 MINI blade fuses. Each holder is rated 30 A. The 0297 series offers 2–30 A. For F3 (printer, 1.90 A) and F4 (downlight, 1.50 A), the prototype target is the same violet 3 A fuse, 0297003. Confirm cable and strip-pigtail ampacity, inrush and the PSU's ability to clear a fault before releasing that value. F1 and F2 require separate sizing for their higher currents and the two-ended front harness. [Keystone catalogue](https://www.keystone-europe.com/wp-content/uploads/2025/08/fuse-clips-contacts-holders.pdf#page=4) · [Littelfuse 0297 ratings](https://www.littelfuse.com/assetdocs/littelfuse_datasheet_297_mini32v.pdf?assetguid=42c9dd21-a88e-4328-8e67-2f832444faf1)

All four footprints have four 1.78 mm plated holes on a 9.92 × 3.40 mm pattern. A substitute holder must match the pin dimensions, body envelope and current rating. The AliExpress holder listing covers several blade sizes and has no verified dimensioned variant for this footprint. Select standard MINI cartridges for all four positions. [Holder listing](https://www.aliexpress.com/item/1005006250890759.html) · [Keystone drawing](https://www.keyelco.com/product-pdf.cfm?p=306)

**Open fuse behaviour.** U9, U13 and U10 each drive one strip's DATA and CLK. Each buffer and its local bypass capacitor are powered downstream of that strip's fuse. MC74VHCT125ADR2G tolerates input drive while powered down and provides power-off output protection. Once the branch capacitance discharges, the remaining active controller signals can no longer feed the strip through its output driver. [onsemi datasheet](https://www.onsemi.com/download/data-sheet/pdf/mc74vhct125a-d.pdf)

**DMX.** GPIO1 feeds the fast U11/U7 data channel. UART idle high leaves U7's input LED off, R6 pulls U4.D high, and the THVD1500 drives A above B when enabled. J6 pins 1/2/3 are isolated common, Data− (B) and Data+ (A). For a conventional external DMX connector, map them to pins 1/2/3 in that order. GPIO5 defaults high through R30. Firmware pulls it low to enable U14 through R29 (220 Ω). On the isolated side U14 drives U4.DE and R31 (10 kΩ) pulls DE low during reset. The receiver stays disabled. The firmware uses UART0, 250 kbaud, 8N2, a 120 µs BREAK and 16 µs mark-after-break, and disables serial logging. Terminate the far end of the line with 120 Ω. [ANSI E1.11, §4.9](https://tsp.esta.org/tsp/documents/docs/ANSI%20E1.11%20-%202024.pdf) · [THVD1500](https://www.ti.com/product/THVD1500) · [DMX firmware driver](https://github.com/andyboeh/esphome-dmx512/blob/master/components/dmx512/dmx512.cpp)

**Shutdown and camera.** R27 pulls GPIO39 high when the normally-open button is released. Closing J2.1 to J2.2 pulls it low and starts the existing shutdown timer. J2/J7 accept the same plug. J7 exposes the relay's isolated NC and COM contacts, so label the two harnesses. The camera indicator D3 uses the existing 1 kΩ R15 from the coil's +5 V supply. Q1 switches the shared return and D2 provides the coil flyback path.

**Mechanical fit and validation.** H1 moved 5.4 mm down to (20, 58.4) in board coordinates. The other three M3 holes remain at (120, 53), (24, 131) and (116, 131). The bottom R3 corners now meet the side edges tangentially. J8 occupies the former input position, and J1 sits immediately below it. Confirm the H1 standoff, mated J1 height, wire exit, plug removal and fuse extraction with the enclosure. The PCB render shows the board-mounted components. KiCad 10 reports zero ERC violations, zero DRC violations, zero unconnected items and zero schematic-parity issues with the project settings. The checkout lacks the local ESPHome component `front_spi_overlay`, so a complete firmware build and boot test remain open. On the prototype, measure connector and holder temperature after stabilisation in the closed enclosure, both front currents and strip voltage. Check cold boot and reset with a DMX scope or decoder, then remove each branch fuse and verify the corresponding data/clock outputs with the controller still powered. [Board top view](docs/pcb-rev1-1-top.png) · [Validation](docs/validation/README.md) · [Purchasing list](docs/assembly-bom.md)

## Historical review · September 2026

Connector update: 2026-09-26. Earlier circuit review: 2026-09-14 against imported baseline commit `b2cbc42` and placement checkpoint `ed387a4`.

The fixes are implemented. KiCad 10 ERC reports **zero errors and zero warnings**
with the existing rule configuration. All 53 current schematic component instances have loadable footprints with matching electrical pad numbers.
The **116 × 113.5 mm PCB is fully routed**, with Ethernet on the right. Native PCB
DRC after filling and saving all zones reports **zero violations and zero unconnected
items**. Sixteen pre-existing schematic/PCB metadata differences remain: fifteen
BOM-exclusion attributes and Q1's manufacturer-part field. The connector update
preserves these settings and all 179 electrical pin-net connections; see the
[connector change record](docs/connector-change.md) and
[current validation](docs/validation/README.md). Prototype thermal testing,
mechanical fit and fuse qualification remain before production.

Original review baseline: external 5 V supply with 40 W / 8 A maximum total
load, bare stranded 1.5 mm² wire without ferrules, and the 98 mm Olimex
ESP32-POE-ISO. The newly selected LED maximum adds to 10.05 A / 50.25 W before
controller load, so that baseline does not qualify the higher load. The external
DIN rail camera converter is outside this review.

## Implemented changes

| Area | Current implementation |
| --- | --- |
| Controller power | U12 MAX40200AUK+T ideal diode and removable JP1 shunt separate the module's 5 V rail from the lighting rail. |
| Controller 3.3 V | U2 pin 2 is correctly modeled as a power output and supplies the primary-side 3.3 V loads, including the new buffer. |
| DMX supply | U3 TRACO TMR 1-0511 provides regulated, isolated 5 V. |
| DMX transceiver | U4 TI THVD1500DR, SOIC-8, replaces the incorrectly supplied 3.3 V part. |
| Optocoupler drive | U11 SN74LVC1G07DBVR, R26 = 360 Ω, input pull-up and decoupling provide defined ON/OFF behavior. U7 enable is tied high. |
| Bulk capacitors | C7/C14/C15/C16 are 470 µF, 16 V SMD electrolytics, Honor Elec RVT1C471M0810 / C3341. |
| Buffer bypass | C8/C9 are 100 nF Yageo CC0603KRX7R9BB104 / C14663 in 0603, with short supply spurs and local ground vias. |
| Connectors | Seven Phoenix Contact THT Lock & Release headers with seven separately purchased, removable cable plugs; two pitch families are used. |
| Fuses | F1–F4 use compact vertical OptiFuse CNT-06 holders; actual fuse current ratings remain TBD. |
| Module footprint | Olimex header spacing, pin mapping, outline and mounting guides verified from manufacturer files. |
| Compact stacked placement | C19/C20 (0603) and U12 (SOT-23-5) moved under the raised U2 carrier; all SMDs remain on F.Cu and no SMD is placed on B.Cu. |
| Carrier compaction | USB service-access band removed for the confirmed pre-install USB flashing workflow; lower block compressed by 15 mm to a 116 × 113.5 mm carrier, with local +5 V/3.3 V/reset rerouting validated by DRC. |
| Import cleanup | Footprints, pin types, intentional NCs, references and overlapping drawing frames repaired. |

## Controller power and 3.3 V

The controller feed is now:

`J1 → F1 → primary +5 V → U12 ideal diode → JP1 → MCU_5V → U2 pin 1`

The lighting branches connect upstream of U12. Their maximum system load does
not flow through the ideal diode. U12 blocks the reverse path from the module
toward the primary rail, subject to its specified leakage and switching behavior.
C19/C20 are 1 µF local input/output capacitors.

A conventional series diode could provide reverse isolation, but its voltage
drop consumes more of the 5 V margin. MAX40200 provides a lower-drop alternative
on this low-current module feed. It is not a USB power-source selector.
[MAX40200 datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX40200.pdf).

| Use | JP1 setting |
| --- | --- |
| Power the controller from external 5 V | Fit the shunt. |
| Power the controller only from PoE | Remove the shunt. External 5 V may still power lighting and DMX. |
| Connect powered USB for programming or operation | **Remove the shunt before connecting USB.** |

**Olimex prohibits simultaneous powered USB and external power through its
extension header.** The upstream diode does not remove that internal restriction;
JP1 provides manual disconnection. The PSU model/tolerance has not been confirmed.
The design requires **4.75–5.25 V at the primary board rail**, including cable
and fuse drops.

The Olimex 3.3 V pin is an output and powers the primary-side 3.3 V loads.
Do not use it for U4 or U7's output side: doing so would defeat DMX galvanic
isolation. The module's peripheral power allowance under PoE is far below the
40 W lighting load.
[Olimex manual, power and extension-header sections](https://www.olimex.com/Products/IoT/ESP32/ESP32-POE-ISO/resources/ESP32-POE-user-manual.pdf).

The reviewed Olimex Rev L/M/N1 schematics have three 22 µF capacitors on the
module 5 V rail. Their conservative +20% total, plus C20, remains below the
MAX40200's 100 µF output-capacitance stability limit. The four 470 µF bulk
capacitors remain upstream. Recheck this if another module revision or additional
downstream bulk capacitance is fitted.

### What changes if the ideal diode is omitted?

Ideal-diode ICs are an established power-management approach: an internal
MOSFET and control circuit emulate one-way diode conduction with less voltage
loss. This circuit is useful because the module can be powered independently
of the external lighting supply.

- **Replace U12 with a wire, JP1 fitted:** external-only operation can work.
  If external 5 V disappears while PoE (or USB) powers the module, current can
  flow back into the lighting/DMX rail and the unpowered PSU output. Overload,
  rail collapse or repeated resets are possible; permanent damage is not assumed.
- **Leave the controller's external 5 V feed open:** the module requires PoE
  or USB, while the external supply powers lighting/DMX independently. This is
  a valid simpler architecture if external-supply controller operation is unnecessary.
- **Use a conventional Schottky diode:** reverse blocking remains possible,
  but its larger voltage drop must be checked against the module's input limits.

Olimex permits PoE together with external header power on the ISO module.
U12 protects this carrier's heavy-load rail against reverse feed; it does not
exist because that combination is universally prohibited. Powered USB plus
header power remains prohibited: remove JP1 first.
[Olimex technical-support clarification](https://www.olimex.com/forum/index.php?topic=9335.0).

The user confirmed retaining U12 on 2026-09-08. The external supply can power
the controller while PoE remains available as an independent source.

## Isolated DMX corrections

U4 is **TI THVD1500DR**, a 4.5–5.5 V, 500 kbps transceiver in the requested
surface-mount SOIC-8 package (`SOIC-8_3.9x4.9mm_P1.27mm`). Its receiver
output is intentionally unused; /RE and DE are high for a transmit-only output.
[TI datasheet](https://www.ti.com/lit/ds/symlink/thvd1500.pdf).

U3 is **TRACO TMR 1-0511**, a regulated 5 V / 200 mA isolated converter
with a 4.5–9 V input range and no minimum load requirement. This addresses
the original unregulated converter's light-load voltage uncertainty. It remains
a through-hole SIP part and costs more than the original converter.
[TRACO datasheet](https://www.tracopower.com/tmr1-datasheet).

U7 remains UMW 6N137S, with its correct SMDIP-8 footprint and enable tied to
isolated +5 V. U11 is a 3.3 V open-drain SN74LVC1G07 buffer: TX drives its
input; its output sinks the optocoupler LED current through R26. R28 holds
TX high while the controller pin is inactive. C17 decouples U11 and C18
adds 10 µF to the isolated supply.

For primary 4.75–5.25 V, MCU 3.3 V at least 3.0 V, and R26 = 360 Ω ±1%:

- Minimum LED current: `(4.75 − 1.8 − 0.4) / 363.6 = 7.01 mA`.
- Conservative maximum: `5.25 / 356.4 = 14.73 mA`.
- These bounds fit U7's recommended 6.3–15 mA ON range. U11's powered-off
  leakage is also below U7's guaranteed OFF-current limit.

Sources: [TI buffer](https://www.ti.com/lit/ds/symlink/sn74lvc1g07.pdf),
[UMW electrical characteristics](https://www.umw-ic.com/static/pdf/c1968ca39ec59a4c94f047020458d86b.pdf),
[UMW package drawing](https://www.umw-ic.com/static/pdf/8dd488e060a7a08c56c10ae434142a12.pdf).

R9, the local 120 Ω termination, is **DNP** by default. Terminate at the final
receiver in the intended controller-at-start daisy chain.
[TI DMX application guidance](https://e2e.ti.com/cfs-file/__key/telligent-evolution-components-attachments/00-138-01-00-01-20-65-60/DMX512-Application.pdf).

## SMD capacitors and assembly cost

C7/C14/C15/C16 retain **470 µF**. That capacitance is available in a normal
SMD aluminum-electrolytic package; reducing it just to obtain SMD is unnecessary.
The selected **Honor Elec RVT1C471M0810 / C3341** is 16 V, ±20%, 105 °C,
2000 h, with an 8 mm diameter body and 10.7 mm maximum height.
`Capacitor_SMD:CP_Elec_8x10.5` has pin 1 positive and pin 2 negative.

JLCPCB currently lists C3341 as **Extended**. It is a catalog component, but
that does not guarantee zero assembly loading fees. PCBWay and Aisler have
separate sourcing/pricing policies; obtain an actual assembly quote before
treating any selection as fee-free.
[JLCPCB C3341](https://jlcpcb.com/partdetail/HonorElec-RVT1C471M0810/C3341).

Its specified ripple rating is 240 mA RMS at 120 Hz / 105 °C. Check the real
lighting load's transient response and capacitor ripple heating on the prototype;
40 W total power alone does not establish those quantities.
[Manufacturer datasheet](https://wmsc.lcsc.com/wmsc/upload/file/pdf/v2/lcsc/2304140030_Honor-Elec-RVT1C471M0810_C3341.pdf).
Additional passive MPNs, catalog codes and footprint dimensions are in
[component sourcing](docs/remaining-component-footprints.md).

## Connectors, module and compact fuses

| References | PCB header | Matching cable plug | IEC rating |
| --- | --- | --- | --- |
| J1 | `1809267` MSTBVA 2,5/2-G-5,08-LR | `1792517` FKC 2,5/2-ST-5,08-LR | 12 A |
| J3, J4, J5 | `1809283` MSTBVA 2,5/4-G-5,08-LR | `1792533` FKC 2,5/4-ST-5,08-LR | 12 A |
| J2, J7 | `1817990` MCV 1,5/2-GF-3,5-LR | `1817233` FK-MCP 1,5/2-ST-3,5-LR | 8 A |
| J6 | `1818009` MCV 1,5/3-GF-3,5-LR | `1817246` FK-MCP 1,5/3-ST-3,5-LR | 8 A |

The seven headers are fitted to the PCB; the seven cable plugs are separate
assembly items so all field conductors stay in one removable plug. Their
Lock & Release latches secure the plug and allow vertical removal. All are
top-entry when mated to the vertical PCB headers. The small plug series accepts
bare flexible 0.14–1.5 mm² wire, covering the requested 0.2–1.5 mm² without
ferrules; the larger FKC series also accepts that range. Use the integrated
actuator or an operating tool to open the spring clamp. Check actual wire strip
lengths and leave vertical wire-bend and release-lever access.

The small connectors are rated 8 A IEC; the large ones are rated 12 A IEC and
10 A UL. The user-selected 201 NS107S pixels at a maximum 50 mA each yield
10.05 A (50.25 W at 5 V), before controller load. This is above the previous
8 A / 40 W board-review assumption and slightly above the large plug's UL
rating from the LEDs alone. This connector headline does not qualify the whole
power path: fuse, power supply, wiring, copper, ambient derating, actual LED
brightness/current and temperature rise still require review. Do not claim
10.05 A plus controller as supported until that qualification is complete.
J7's camera load is not yet confirmed; check it against the 8 A connector and
the relay contact path before use. The 8 A total design was not automatically
approved for the greater LED maximum.

[Phoenix part specifications and footprint notes](docs/phoenix-spt-footprints.md).

U2 uses `Photobooth:Olimex_ESP32-POE-ISO`, with **25.40 mm between header
rows**, replacing the imported 20.42 mm spacing. All 20 pads and the symbol/header
mapping were checked against Olimex's native PCB. The outline includes the USB
notch; mounting-hole guides support carrier standoff placement.
See [Olimex sources and dimensions](FOOTPRINTS.md).

F1–F4 use **OptiFuse CNT-06**, a 15 A rated vertical holder compatible with
OptiFuse ANT/APT MICRO2-style fuses. Its 11.6 × 4.8 mm body occupies about
**76% less plan area** than the previous horizontal holder. The holder rating
is not the fitted fuse rating: every `Fitted Fuse` field remains **TBD**.
ANT starts at 3 A; branches needing lower protection require another fuse family.

The holder needs plated slots and a separate routed retention opening, and is
intended for manual through-hole assembly. Nominal seated height is estimated
at 17.5 mm; maximum height and mating fit require a sample check. See
[compact-fuse dimensions, sources and checks](docs/compact-fuses.md).

## Import repair and verification

- Replaced missing imported footprint links with 19 loadable standard or
  project-local footprints. Corrected D2's SOD-123 package, Q1's SOT-23 mapping,
  U7's SMDIP package and K3's mirrored relay pattern.
- Preserved the imported LEDs' pin 1 anode / pin 2 cathode convention using
  a dedicated footprint; a standard KiCad LED assignment would reverse it.
- Corrected cached/library pin types, added intentional NCs, fixed the dangling
  relay stub, and provided appropriate supply power flags.
- Replaced descriptive connector/fuse/LED references with J/F/D references.
  Function labels and hidden `Previous Reference` fields preserve traceability:
  see [reference mapping](docs/ref-mapping.md).
- Removed duplicate drawing frames, annotated power symbols and separated
  overlapping labels. Corrected GPIO4's label typo.

Validation performed:

1. Native KiCad netlist export succeeds without annotation warnings.
2. Native KiCad ERC: **0 errors, 0 warnings**. The project's rule configuration
   was not changed to obtain this result.
3. Connectivity comparison preserves every baseline connection outside four
   deliberately rewired pins: U2.1, R26.1, U4.1 and U7.7. It accounts for reference
   changes and the replacement converter's pin numbering.
4. Separate assertions verify supply separation, JP1 and ideal-diode connections,
   optocoupler drive, transceiver A/B mapping, capacitor polarity, selected parts,
   DNP termination and intentional unused pins.
5. All **53 current schematic component instances** have loadable footprints, with
   electrical pad numbers matching their symbols.
6. Exported drawings and new mechanical footprint geometry were visually checked.
7. Native PCB DRC after the connector update and zone refill: **0 violations,
   0 unconnected items, 16 pre-existing metadata differences**. Reports and reproduction commands are in
   [validation](docs/validation/README.md).
8. Actual filled copper has a continuous 5 V bus, short back-layer lighting
   crossings, broad ground return, explicit Q1/U11 ground connections, and
   separate primary/DMX ground regions. The custom bus guard was checked with
   deliberately invalid witness geometry. See [layout review](docs/pcb-layout.md).

The six lighting data/clock connections still match `PhotoboothHub.yaml`.
AHCT125 enables, unused inputs and supplies retain the reviewed wiring. The camera
reset relay retains its low-side transistor drive and flyback diode.

## Work required before production

- Select actual main and branch fuse ratings from branch currents, startup
  behavior, fuse curves, wiring and planned copper. Only total power is known.
- Confirm the PSU maintains 4.75–5.25 V at the board under load.
- Qualify the routed power paths at maximum load and ambient temperature. The
  continuous bus, dual-face input/output tracks, isolation spacing and local
  bypass layout are recorded in [PCB layout review](docs/pcb-layout.md), the
  [assembly preview](docs/pcb-placement.png) and [copper preview](docs/pcb-routing.png).
- Check K3's **NC-contact DC capability** against camera voltage, current and
  inrush. Its datasheet lists 7 A/250 VAC for NC; the 15 A headline is not a
  general DC-contact rating. The camera port uses 2 mm copper on both sides, but
  that does not qualify the relay. Verify coil pickup under low-supply/hot
  conditions; the specified maximum pickup threshold is 3.75 V at 23 °C.
  [Relay manufacturer datasheet](https://datasheet.lcsc.com/datasheet/pdf/3ac744019be974ff562e0a8cea7c80c4.pdf).
- Check Olimex sockets/standoffs, fuse slots/retention openings, enclosure height
  and tool access with physical samples and fabrication previews.
- Test startup, power-source transitions, lighting transients, DMX signaling and
  temperature rise on the prototype. Follow the JP1 USB instruction above.
- Confirm stock, assembly fees and manual-part handling in the fabrication quote.

The imported baseline is `b2cbc42`; verified schematic fixes and the decision
to retain the ideal diode were committed as `f0294b7`. The subsequent PCB
placement was committed as `ed387a4`. The routed board preserves its connectivity,
the selected JP1 header/shunt; C8/C9 were changed to 100 nF and
the purchasing BOM was reconciled. No fabrication output has been released.
