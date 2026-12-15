# Purchasing BOM and assembly items

## Revision 1.4 prototype

Gebruik [Bestel-BOM-rev1-4.csv](Bestel-BOM-rev1-4.csv). De eerste 33 van de 48 regels groeperen alle 69 onderdelen uit het schema. De overige 15 regels zijn voor kabelstekkers, MINI-zekeringen, jumper, moduleheaders en montage. De controle op artikelnummers omvat de acht kabelstekkers. De 2,5 mm² voedingsaders, markeringen en strips zijn afhankelijk van de installatie en staan buiten deze lijst.

J3, J4 en J5 gebruiken alle drie Weidmüller 2496210000 met uitneembare BLT-schroefstekker 1502060000. J8 heeft hetzelfde systeem met twee polen (2445180000 en 1501860000). Deze vier aansluitingen monteer je zelf. De printdelen en kabelstekkers worden per stuk geteld. F5 is een gesoldeerde zekering. R14 is 300 Ω. Zie [aansluitingen en controlepunten](revisie-1-4.md) voor de overige wijzigingen. De tabellen hieronder horen bij oudere revisies.

### Ledbuffers bestellen in KiCad 10

Open het project en kies in de werkbalk van de schema-editor de gewenste [montagevariant](https://docs.kicad.org/10.0/en/eeschema/eeschema.html#design-variants). De keuze geldt voor U9, U10 en U13 samen.

| Variant | Fabrikant | Bestelnummer | LCSC |
|---|---|---|---|
| `<Default>` | onsemi | MC74VHCT125ADR2G | [C904199](https://www.lcsc.com/product-detail/C904199.html) |
| `TI-buffers` | Texas Instruments | SN74AHCT125DR | [C155176](https://jlcpcb.com/partdetail/TexasInstruments-SN74AHCT125DR/C155176) |

Kies **Tools → Generate Bill of Materials… → Inkoop**. Controleer de kolommen `Manufacturer Part` en `Supplier Part` voor de drie posities. Deze lijst bevat de schemaonderdelen. Voeg de losse kabelstekkers, zekeringen en montageartikelen uit de bestel-BOM toe. Gebruik voor dezelfde JLCPCB-assemblage als Y14 de [geselecteerde SMD-stuklijst en gecorrigeerde plaatsingen](../JLCPCB/README.md). De netlijst in XML kan in KiCad 10.0.8 de standaardwaarde blijven tonen, ook bij selectie van de TI-variant. Gebruik voor inkoop de BOM-export.

De TI-variant is geschikt als strip en buffer dezelfde gezekerde voeding delen en de strip DATA en CLK niet terugvoedt. De pinbezetting, footprint en bedrading zijn gelijk. Bestel per print drie buffers van één uitvoering.

## Revision 1.3 prototype

De [bestel-BOM voor één complete unit](Bestel-BOM-rev1-3.csv) bevat 45 bestelregels. De eerste 30 groeperen alle 60 referenties uit het actuele KiCad-schema op fabrikantonderdeelnummer. De overige 15 dekken de acht kabelstekkers, de zekeringen, de jumper, de Olimex-headers en het montagemateriaal. Importeer bij een distributeur de kolommen **Quantity** en **Manufacturer Part Number**. De aantallen zijn per unit, ook als de leverancier per zak verkoopt. Controleer de aanwezige Olimex-pinnen voordat je de twee optionele pinstrips bestelt.

| Onderdeel | Merkuitvoering | Alternatief en onderbouwing |
|---|---|---|
| F1–F4, houder | 4 × Keystone **3568**, 30 A, vier gaten van Ø1,60 op 9,9 × 3,4 mm | Van de gevonden AliExpress-houder ontbreken een bemate pennenindeling en een onderbouwde 30 A-contactrating. Gebruik voor deze print de 3568. [Keystone-catalogus p. 48](https://www.keystone-europe.com/wp-content/uploads/2025/08/fuse-clips-contacts-holders.pdf#page=4) · [AliExpress-kandidaat](https://www.aliexpress.com/item/1005010373896960.html) |
| F1–F4, patronen | Littelfuse **0297025.WXNV**, **0297020.WXNV** en 2 × **0297003.WXNV** | Eaton Bussmann **ATM-25**, **ATM-20** en **ATM-3** passen volgens de houdercatalogus. Het AliExpress-assortiment vermeldt MINI, maar een smeltcurve en afschakelvermogen voor de geselecteerde variant ontbreken. De prototypewaarden zijn 25, 20, 3 en 3 A. [Eaton ATM](https://www.eaton.com/content/dam/eaton/products/electrical-circuit-protection/fuses/data-sheets/bus-ele-ds-2048-atm-series.pdf) · [AliExpress-kandidaat](https://www.aliexpress.com/item/1005006322045825.html) · [Dimensionering](../REVIEW.md) |
| J1–J8 | Phoenix Contact, printdeel en bijbehorende kabelstekker afzonderlijk in de CSV | Voor de grote voeding en de vergrendelbare LED-, DMX- en bedieningsstekkers is geen AliExpress-set met bevestigde tegenstekkerpassing, pennenindeling én stroombelastbaarheid gevonden. [Geselecteerde stekkermodellen](3d-models.md) |
| U2 | 2 × Harwin **M20-7821046**, 10 posities, 2,54 mm steek en 8,5 mm hoog. Zo nodig ook 2 × **M20-9991046** op de module. | De goedkopere vrouwelijke 1×10-variant heeft dezelfde opgegeven steek. Controleer hoogte, contact voor 0,64 mm vierkante pin en soldeerpennen voor Ø1,0 mm printgaten vóór aankoop. [Harwin-bus](https://www.harwin.com/products/M20-7821046) · [Harwin-pinstrip](https://www.harwin.com/products/M20-9991046) · [AliExpress-bus](https://www.aliexpress.com/item/1005006203513690.html) |
| Weerstanden en 100 nF-ontkoppeling | UNI-ROYAL 0603, Yageo **CC0603KRX7R9BB104** | De aanbiedingen specificeren 0603 (1608 metrisch), 1%, 0,1 W voor de weerstanden en 100 nF, X7R, 50 V, ±10% voor de condensatoren. Kies per regel de juiste weerstandswaarde. [Weerstanden](https://www.aliexpress.com/item/1005002384017954.html) · [Condensatoren](https://www.aliexpress.com/item/1005008132401221.html) |
| Smeltinserts en M3-schroeven | ruthex **RX-M3x5.7**, Fabory **07015.030.008** | De geselecteerde AliExpress-inserts geven M3 × 5,7 mm en Ø4,6 mm op. Kies voor de schroeven M3 × 8 mm met cilindrische kop. Voor 100 inserts toonde de prijsindex circa €5,05 tegenover €9,09 voor ruthex. Verzendkosten en de prijs voor jouw adres hangen af van de bestelling. [AliExpress-inserts](https://www.aliexpress.com/item/1005007995311296.html) · [Prijsindex](https://uk.pricearchive.org/aliexpress.com/item/1005007995311296) · [ruthex bij 3DJake](https://www.3djake.nl/ruthex/schroefdraadinzetstukken-m3-100-stuks) · [AliExpress-schroeven](https://www.aliexpress.com/item/32959139856.html) |

De vier originele Keystone-houders kosten bij de geraadpleegde DigiKey-stukprijs samen circa €5,36 exclusief btw en verzending. Voor F1 stond het originele 25 A-patroon op €0,33 exclusief btw. [Keystone 3568](https://www.digikey.nl/en/products/detail/keystone-electronics/3568/2137306) · [Littelfuse 25 A](https://www.digikey.nl/nl/products/detail/littelfuse-inc/0297025-WXNV/146602)

De AliExpress-artikelnummers en opties zijn herleid via geïndexeerde aanbiedingen. De selectie is vergeleken met de opgegeven specificaties. Er zijn geen monsters gepast of elektrisch beproefd. Voor de isolatiecomponenten, vermogensconnectoren en overige IC's bevat de CSV de merkonderdelen. De merkkolom dient als standaardbestelling. Bij keuze voor een alternatief vervang je die ene regel.

Voor de montage heb je daarnaast de carrierprint (twee lagen, 1,6 mm, 70 µm koper aan beide zijden), de drie geprinte delen en een soldeer- of assemblageservice nodig. Voor installatie in de kast komen daar de 35 mm DIN-rail, de externe 5 V-voeding, de kabelboom en trekontlasting bij. Gebruik beide voedingen naar de frontstrip bij vol vermogen. De Olimex zit op de twee sockets. De carrier heeft geen afzonderlijke bevestigingsgaten voor de module. Controleer op het prototype de mechanische belasting bij het insteken van een ethernetkabel. [Montage en gereedschap](../enclosure/README.md) · [Voedingsconfiguraties en JP1](../REVIEW.md)

## Revision 1.1 purchasing list · 2 December 2026

The current schematic contains 60 physical references. The following quantities cover one board. Connector plugs, removable fuses, the JP1 shunt and the Olimex mating headers are separate purchases.

| Qty | Board references | Manufacturer | Orderable part |
|---:|---|---|---|
| 4 | C7, C14, C15, C16 | Honor Elec | `RVT1C471M0810` |
| 7 | C8, C9, C10, C11, C12, C17, C21 | Yageo | `CC0603KRX7R9BB104` |
| 1 | C13 | SAMSUNG(三星) | `CL10A475KO8NNNC` |
| 1 | C18 | Samsung | `CL21A106KAYNNNE` |
| 2 | C19, C20 | Samsung | `CL10A105KB8NNNC` |
| 2 | D1, D3 | 国星光电 | `NCD0805R1` |
| 1 | D2 | ST(先科) | `1N4148W` |
| 4 | F1, F2, F3, F4 | Keystone Electronics | `3568` |
| 1 | J1 | Phoenix Contact | `1720576` |
| 2 | J2, J7 | Phoenix Contact | `1817990` |
| 3 | J3, J4, J5 | Phoenix Contact | `1809283` |
| 1 | J6 | Phoenix Contact | `1818009` |
| 1 | J8 | Phoenix Contact | `1809267` |
| 1 | JP1 | Harwin | `M20-9990246` |
| 1 | K3 | QLRELAY(群力) | `BRD-SS-105L` |
| 1 | Q1 | onsemi | `MMBT2222ALT1G` |
| 1 | R6 | UNI-ROYAL(厚声) | `0603WAF4700T5E` |
| 5 | R13, R27, R28, R30, R31 | UNI-ROYAL | `0603WAF1002T5E` |
| 3 | R14, R15, R16 | UNI-ROYAL(厚声) | `0603WAF1001T5E` |
| 6 | R17, R18, R19, R20, R21, R22 | UNI-ROYAL(厚声) | `0603WAF1000T5E` |
| 1 | R26 | UNI-ROYAL | `0603WAF3600T5E` |
| 1 | R29 | UNI-ROYAL | `0603WAF2200T5E` |
| 1 | U2 | Olimex | `ESP32-POE-ISO` |
| 1 | U3 | TRACO POWER | `TMR 1-0511` |
| 1 | U4 | Texas Instruments | `THVD1500DR` |
| 1 | U7 | UMW(友台半导体) | `6N137S` |
| 3 | U9, U10, U13 | onsemi | `MC74VHCT125ADR2G` |
| 1 | U11 | Texas Instruments | `SN74LVC1G07DBVR` |
| 1 | U12 | Analog Devices | `MAX40200AUK+T` |
| 1 | U14 | Lite-On | `LTV-817S-TA1` |

| Accessory | Qty | Part or selection |
|---|---:|---|
| J1 plug | 1 | Phoenix Contact 1718481, 32 A |
| J3/J4/J5 plugs | 3 | Phoenix Contact 1792533 |
| J8 plug | 1 | Phoenix Contact 1792517 |
| J2/J7 plugs | 2 | Phoenix Contact 1817233 |
| J6 plug | 1 | Phoenix Contact 1817246 |
| F1/F2 blade fuses | 2 | Littelfuse 0297 MINI, select value for each circuit |
| F3/F4 blade fuses | 2 | Littelfuse 0297 MINI, violet 3 A (0297003) prototype target for both branches |
| JP1 shunt | 1 | Harwin M7566-46 |
| U2 mating headers | 2 | Match Olimex module rows and installed standoff height |

See the [revision 1.1 review](../REVIEW.md) for per-branch load, wiring and fuse selection.

## Historical purchasing list · September 2026

Phoenix connector and mating-plug rows updated 26 September 2026; see the
[connector change record](connector-change.md). Other purchasing rows retain
the historical reconciliation below, including R7/R8/R9 which are absent
from the incoming 53-reference working-copy schematic. Reconcile those
non-connector rows before purchasing. The existing Q1 part-field discrepancy
is recorded in the current validation report.

Reconciled 13 September 2026 against the native KiCad 10.0.0
`current-20260913.xml` netlist, exported at 19:26:37 from the current schematic.
This includes the C8/C9 100 nF bypass selection and the selected JP1 header/shunt.
Quantities are **per completed carrier assembly**, before purchasing spares or
assembly attrition. Grouping uses manufacturer part number, independent of the
schematic's display value: C8/C9/C10/C11/C12/C17 form the 100 nF group;
C19/C20 form the 1 µF group.

The schematic has **56 physical references: 40 fitted SMT, 14 fitted THT,
one fitted Olimex module assembly, and one DNP resistor**. The 55 fitted
references do not equal the final purchased-item count: U2 needs mating
connectors, F1–F4 need fuse cartridges, and JP1 needs a separate shunt.

Supplier codes below are recorded identifiers, not a current-stock guarantee.
`Not selected` means the exact MPN is known but a distributor/order code is not
recorded. The assembly quote must confirm sourcing, package orientation,
attrition and manual-part handling. No production purchasing release is implied.

## Fitted SMT components

All rows in this table are **SMT assembly**. Total: **40 pieces, 19 MPN groups**.

| Qty | References | Component | Manufacturer | Exact MPN | Supplier / code |
|---:|---|---|---|---|---|
| 4 | C7, C14, C15, C16 | 470 µF, 16 V, ±20%, aluminum electrolytic | Honor Elec | `RVT1C471M0810` | LCSC `C3341` |
| 2 | C19, C20 | 1 µF, 50 V, ±10%, X5R, 0603 | Samsung | `CL10A105KB8NNNC` | LCSC `C15849` |
| 6 | C8, C9, C10, C11, C12, C17 | 100 nF, 50 V, ±10%, X7R, 0603 | Yageo | `CC0603KRX7R9BB104` | LCSC `C14663` |
| 1 | C13 | 4.7 µF, 16 V, ±10%, X5R, 0603 | Samsung | `CL10A475KO8NNNC` | LCSC `C19666` |
| 1 | C18 | 10 µF, 25 V, ±10%, X5R, 0805 | Samsung | `CL21A106KAYNNNE` | LCSC `C15850` |
| 2 | D1, D3 | Red 0805 indicator LED | Nationstar / 国星光电 | `NCD0805R1` | LCSC `C84256` |
| 1 | D2 | Switching diode, SOD-123 | ST / 先科 (Semtech) | `1N4148W` | LCSC `C81598` |
| 1 | Q1 | NPN transistor, SOT-23 | CJ / 江苏长电/长晶 | `MMBT2222A 1P` | LCSC `C8512` |
| 1 | R6 | 470 Ω, ±1%, 0.1 W, 0603 | UNI-ROYAL | `0603WAF4700T5E` | LCSC `C23179` |
| 2 | R7, R8 | 680 Ω, ±1%, 0.1 W, 0603 | UNI-ROYAL | `0603WAF6800T5E` | LCSC `C23228` |
| 3 | R13, R27, R28 | 10 kΩ, ±1%, 0.1 W, 0603 | UNI-ROYAL | `0603WAF1002T5E` | LCSC `C25804` |
| 3 | R14, R15, R16 | 1 kΩ, ±1%, 0.1 W, 0603 | UNI-ROYAL | `0603WAF1001T5E` | LCSC `C21190` |
| 6 | R17, R18, R19, R20, R21, R22 | 100 Ω, ±1%, 0.1 W, 0603 | UNI-ROYAL | `0603WAF1000T5E` | LCSC `C22775` |
| 1 | R26 | 360 Ω, ±1%, 0.1 W, 0603 | UNI-ROYAL | `0603WAF3600T5E` | LCSC `C25194` |
| 1 | U4 | 5 V RS-485 transceiver, SOIC-8 | Texas Instruments | `THVD1500DR` | Not selected |
| 1 | U7 | High-speed optocoupler, SMDIP-8 | UMW | `6N137S` | LCSC `C5123515` |
| 2 | U9, U10 | Quad AHCT buffer, SOIC-14 | Texas Instruments | `SN74AHCT125DR` | LCSC `C155176` |
| 1 | U11 | Open-drain buffer, SOT-23-5 | Texas Instruments | `SN74LVC1G07DBVR` | Not selected |
| 1 | U12 | Ideal diode, SOT-23-5 | Analog Devices | `MAX40200AUK+T` | Not selected |

D1/D3 use the project footprint's **pad 1 anode / pad 2 cathode** convention;
check placement polarity against that footprint. D2's supplier branding must
not be interpreted as STMicroelectronics. Preserve the exact U12 `+T` ordering
suffix and other recorded package suffixes when placing an order.

The four C3341 electrolytics are standard catalog SMT parts but were verified
as **JLCPCB Extended**, so additional loading fees may apply. Other recorded
LCSC codes do not imply Basic classification, current stock, or automatic
availability at PCBWay/Aisler. Component sources and dimensions are in
[remaining-component-footprints.md](remaining-component-footprints.md).

## Fitted through-hole components and module

The table totals **14 THT pieces**. U2 is a separate assembled module,
installed after carrier soldering; its two carrier sockets are additional
purchased items in the accessory table.

| Qty | References | Component | Manufacturer | Exact MPN | Supplier / code | Assembly |
|---:|---|---|---|---|---|---|
| 4 | F1, F2, F3, F4 | Vertical MICRO2-style **holder only**, 15 A holder rating | OptiFuse | `CNT-06` | OptiFuse `CNT-06` | Manual THT; insert separate fuse afterward |
| 1 | J1 | 2-pole vertical PCB header, 5.08 mm pitch, Lock & Release | Phoenix Contact | `1809267` — MSTBVA 2,5/2-G-5,08-LR | Phoenix Contact `1809267` | THT |
| 3 | J3, J4, J5 | 4-pole vertical PCB header, 5.08 mm pitch, Lock & Release | Phoenix Contact | `1809283` — MSTBVA 2,5/4-G-5,08-LR | Phoenix Contact `1809283` | THT |
| 2 | J2, J7 | 2-pole vertical PCB header, 3.5 mm pitch, Lock & Release | Phoenix Contact | `1817990` — MCV 1,5/2-GF-3,5-LR | Phoenix Contact `1817990` | THT |
| 1 | J6 | 3-pole vertical PCB header, 3.5 mm pitch, Lock & Release | Phoenix Contact | `1818009` — MCV 1,5/3-GF-3,5-LR | Phoenix Contact `1818009` | THT |
| 1 | JP1 | 1×2, 2.54 mm vertical header; shunt separate | Harwin | `M20-9990246` | Distributor not selected | THT |
| 1 | K3 | 5 V SPDT relay | QLRELAY | `BRD-SS-105L` | LCSC `C22384955` | THT |
| 1 | U3 | Regulated isolated 5 V / 200 mA converter | TRACO POWER | `TMR 1-0511` | LCSC `C7362907` | THT SIP |
| 1 | U2 | 98 mm ESP32 module board | Olimex | `ESP32-POE-ISO` | LCSC `C19104183` | Module installation; mating hardware separate |

The `CNT-06` supplier entry is the manufacturer's order identifier, not an
LCSC code. The same applies to Phoenix order numbers. Manufacturer availability
and through-hole assembly must be confirmed with the chosen supplier/assembler.

The selected maximum LED load is 201 NS107S pixels at up to 50 mA each:
10.05 A / 50.25 W at 5 V, before controller load. The earlier 8 A / 40 W board
assumption does not qualify this larger load. In particular, the main connector's
10 A UL rating is below this LED-only maximum; qualify the assembled connector,
fuse, supply, wiring and copper for the actual operating current, or apply a
verified current limit. The J7 camera load is still unconfirmed.

## Do not populate

| Fitted qty | References | Component | Manufacturer | Exact MPN | Supplier / code | Assembly |
|---:|---|---|---|---|---|---|
| 0 | R9 | 120 Ω, ±1%, 0.1 W, 0603; optional DMX termination | UNI-ROYAL | `0603WAF1200T5E` | LCSC `C22787` | **DNP**; one PCB position exists |

Do not let a generic exporter turn R9 into a fitted purchasing quantity of one.
Its PCB pads remain available for an explicitly chosen termination configuration.

## Additional purchased items

These lines supplement the schematic BOM; they do not add electrical references
or duplicate the header/holder/module already counted above.

| Qty per assembly | Associated reference | Item / proposed MPN | Selection and assembly status |
|---:|---|---|---|
| 1 | J1 cable | Phoenix Contact `1792517` — FKC 2,5/2-ST-5,08-LR, 2-pole plug | Selected mating cable plug for header `1809267`; wire range/rating and current load require final qualification. |
| 3 | J3, J4, J5 cables | Phoenix Contact `1792533` — FKC 2,5/4-ST-5,08-LR, 4-pole plug | Selected mating cable plugs for headers `1809283`; lighting branch currents are not allocated yet. |
| 2 | J2, J7 cables | Phoenix Contact `1817233` — FK-MCP 1,5/2-ST-3,5-LR, 2-pole plug | Selected mating cable plugs for headers `1817990`; J7 camera current must be confirmed against the connector and relay path. |
| 1 | J6 cable | Phoenix Contact `1817246` — FK-MCP 1,5/3-ST-3,5-LR, 3-pole plug | Selected mating cable plug for header `1818009`. |
| 1 | JP1 | Harwin **`M7566-46`** red removable shunt | Selected matching accessory; purchase separately from JP1 header. Distributor code not selected. |
| 1 | F1 | OptiFuse ANT/APT main-supply fuse, exact suffix **TBD** | Select current/time-current behavior from load, inrush, wiring and copper. CNT-06 is only the holder. |
| 1 | F2 | OptiFuse ANT/APT front-light fuse, exact suffix **TBD** | Branch load/inrush not yet specified. |
| 1 | F3 | OptiFuse ANT/APT printer-light fuse, exact suffix **TBD** | Branch load/inrush not yet specified. |
| 1 | F4 | OptiFuse ANT/APT down-light fuse, exact suffix **TBD** | Branch load/inrush not yet specified. |
| 2 | U2 carrier connection | 1×10 female THT socket strips, 2.54 mm pitch, nominal 8.5 mm body height; MPN **TBD** | Intended removable mounting. Rows are 25.40 mm apart. Select pin acceptance, insertion depth, tail geometry and plating together with the module headers. Solder these sockets to the carrier. |
| 0 or 2 | U2 module connection | 1×10 downward-facing male headers, 2.54 mm pitch; MPN **TBD** | Inspect the actual Olimex module: buy two only if suitable headers are not already fitted. Solder to the module if required; do not solder the module directly to the carrier. |
| TBD | U2 mounting guides | Module standoffs, screws and related hardware | Select after socket stack height and fastening arrangement are fixed; do not infer a fastener kit from the drawing guides alone. |
| TBD | Carrier mounting | Enclosure/DIN mounting hardware and carrier fasteners | Board mounting arrangement and enclosure not finalized. No screw length or spacer height selected. |
| 1 | Carrier | Fabricated bare PCB | Supply approved layout/stackup and fabrication files when ready; artwork is not a purchased schematic component. |

Fuses are **not yet orderable as final selections**. ANT starts at 3 A and APT
at 5 A; a branch requiring a smaller protection rating needs another fuse family
and possibly another holder. Do not round a required protective rating upward
to fit the chosen package. See [compact-fuses.md](compact-fuses.md).

The Olimex footprint represents the complete module envelope and the two carrier
header rows. A placement/BOM exporter must not instruct an assembler to solder
the Olimex module as one ordinary 20-pin component. The official reference CAD
uses `NS(HN1x10)` for EXT1/EXT2; this is reason to inspect the delivered module,
not proof that a particular purchased unit includes fitted headers. Socket
height, module underside clearance, Ethernet-right placement and fastening remain
mechanical layout decisions. See [FOOTPRINTS.md](../FOOTPRINTS.md) and the
[Olimex product specification](https://www.olimex.com/Products/IoT/ESP32/ESP32-POE-ISO/open-source-hardware).

The user specified bare stranded wire without ferrules. Fit each wire to its
matching removable Phoenix cable plug; the loose plugs are separate purchased
items in the accessory table. External PSU, button, lighting, camera supply,
DMX cable/interface and enclosure wiring belong to the system assembly list;
their exact products are not selected by this carrier BOM. The external DIN
rail camera converter is outside this work.

## JP1 checked header and shunt

Selected header **Harwin M20-9990246** has two tin-plated 0.64 mm square posts
at 2.54 mm pitch, 3.0 mm solder tails and 6.1 mm mating length. The manufacturer
lists a 3 A maximum contact rating and 8.64 mm nominal height above the PCB.
The existing `PinHeader_1x02_P2.54mm_Vertical` footprint has 2.54 mm pitch and
1.00 mm nominal holes. Harwin recommends **1.02 ±0.05 mm finished holes**;
1.00 mm falls within that interval, but specify/verify the resulting
**0.97–1.07 mm finished-hole range** with the board fabricator.
[Header product](https://www.harwin.com/products/M20-9990246),
[M20-999 manufacturer drawing](https://content.harwin.com/asset/640f59f4-1860-40fe-82ef-f2a104ffa7d8/DRG-00479-Technical-Drawing-Datasheet-M20-999-pdf.pdf).

Selected shunt **Harwin M7566-46** has matching tin contacts for 0.64 mm square
posts at 2.54 mm pitch. Its open red body is 5.0 × 2.3 × 6.3 mm; the manufacturer
specifies 3 A at 25 °C and 50 mating operations. The header/shunt drawings were
visually checked for pitch, pin size, mating length and finish. This is the
controller feed downstream of U12, not the 8 A lighting path. Leave access
to remove it; it is not a power switch or an unlimited-cycle service connector.
[Shunt product](https://www.harwin.com/products/M7566-46),
[M7565–M7571 manufacturer drawing](https://content.harwin.com/asset/d9daf8e1-20bf-4188-93ed-5f35af5e78e6/DRG-00743-Technical-Drawing-Datasheet-M7565-M7571-pdf.pdf).

Fit the shunt for external 5 V controller power. **Remove JP1 before connecting
powered USB**, and remove it for PoE-only controller power. Follow the power
instructions in [REVIEW.md](../REVIEW.md). No JLCPCB Basic classification or
distributor stock claim has been made for this header/shunt pair.

## Before a fabrication/assembly purchase

- Resolve the four fuse cartridge MPNs and module mating/mechanical hardware.
- Choose supplier order codes for U4, U11, U12 and the Harwin parts; recheck all stock and assembly fees at quotation time.
- Separate 40 fitted SMT placements from THT/manual assembly, module installation and accessory insertion; keep R9 DNP.
- Review polarity/orientation, JP1 finished-hole tolerance, CNT-06 plated slots and routed retention openings in manufacturing output.
- Check physical module socket height, Ethernet/USB access, antenna clearance, fuse extraction access and vertical terminal wire/tool access.
- Re-export the native netlist after schematic changes and reconcile every fitted reference, DNP flag, quantity and MPN against this document before release.
