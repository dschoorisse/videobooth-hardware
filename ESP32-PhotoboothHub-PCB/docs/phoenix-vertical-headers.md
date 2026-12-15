# Phoenix vertical LR header footprints

The current board and library footprints use aligned Phoenix STEP header models and fitted cable plugs. The envelope files described below document the earlier clearance estimates. [Installed models and sources](3d-models.md)

These local footprints describe four single-row, top-mating Phoenix Contact PCB headers. Pad 1 is at `(0, 0)` and the remaining pads advance along `+X`; mating and removal are normal to the PCB. The STEP files named `*_Envelope.step` are simple clearance envelopes, not vendor CAD or exact molded-part models.

## Manufacturer references and dimensions

| Header | Official drawing/product source | Manufacturer-supported geometry used |
| --- | --- | --- |
| MSTBVA 2,5/2-G-5,08-LR, 1809267 | [Product page](https://www.phoenixcontact.com/en-gb/products/pcb-header-mstbva-25-2-g-508-lr-1809267) | 2 positions, one row, 5.08 mm pitch, 20.32 mm body width, 8.6 mm body depth, 12 mm installed height, 3.9 mm solder pin, Ø1.4 mm drill. |
| MSTBVA 2,5/4-G-5,08-LR, 1809283 | [Product page and dimensional PDF](https://www.phoenixcontact.com/en-us/products/pcb-header-mstbva-25-4-g-508-lr-1809283) | 4 positions, one row, 5.08 mm pitch, 30.48 mm body width, 8.6 mm body depth, 12 mm installed height, 3.9 mm solder pin, Ø1.4 mm drill. The dimensional drawing places the housing at Y = −4.8…+3.8 mm from the pin row; X margins are 7.62 mm at each end. |
| MCV 1,5/2-GF-3,5-LR, 1817990 | [Official product page](https://www.phoenixcontact.com/en-ca/products/pcb-header-mcv-15-2-gf-35-lr-1817990) | 2 positions, one row, 3.5 mm pitch, 17.3 mm body width, 7.25 mm body length, 9.2 mm installed height, 3.4 mm solder pin, Ø1.2 mm drill. |
| MCV 1,5/3-GF-3,5-LR, 1818009 | [Official product page and dimensional PDF](https://www.phoenixcontact.com/us/products/1818009/pdf) | 3 positions, one row, 3.5 mm pitch, 20.8 mm body width, 7.25 mm body length, 9.2 mm installed height, 3.4 mm solder pin, Ø1.2 mm contact drills. Two Ø2.4 mm flange holes share the contact centerline and sit 4.3 mm beyond each end contact. |

The MCV drawing was visually checked from Phoenix's 5-page PDF, also mirrored by [DigiKey](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/25/1818009.pdf). Page 2's drilling diagram shows two Ø2.4 mounting holes on the same centerline as the Ø1.2 contact holes, at x = −4.3 mm and x = span + 4.3 mm. These are represented as NPTH pads. The 3 mm callout is a dimension from the contact-hole row to a line in the drawing, not an offset between the Ø2.4 and Ø1.2 hole rows. The larger 11.2/7.8 mm diagram on page 3 is a panel cutout drawing; it is not used as the PCB housing outline. The F.Fab body and STEP envelope show the nominal housing only. The courtyard reserves extra space for the mating connector, using a conservative project envelope rather than a manufacturer-specified PCB outline.

The MSTBVA 1809283 PDF drawing was visually checked; the 2-position dimensions use the same end margins and housing depth. The `*_Envelope.step` models show the header housing envelope and solder pins only. They are not models of the mating plugs. The larger MSTBVA footprints reserve a conservative project courtyard for the selected FKC plug of X = body ±0.5 mm and Y = −12…+4.5 mm. The MCV footprints reserve X = ±7.8 mm about the pole span and Y = −11.5…+4.5 mm for the FK-MCP mating plug. These signed mating clearances are project envelopes inferred from plug dimensional drawings and vertical header orientation, not exact molded-shape models. Verify against Phoenix CAD or a physical sample before final enclosure/component clearance.

## Footprint construction

The drill diameters and positions follow Phoenix's drilling plans. Copper pads are deliberately enlarged for this PCB: 2.8 × 3.6 mm on the MSTBVA footprints and 2.4 × 3.6 mm on the MCV footprints; these are board-design choices, not Phoenix pad-size requirements. Regenerate the footprints with `tools/generate_phoenix_vertical_headers.py` and the four dimension-envelope STEP files with `tools/generate_phoenix_header_envelopes.FCMacro`.
