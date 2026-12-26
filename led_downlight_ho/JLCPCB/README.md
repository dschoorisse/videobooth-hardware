# DVS Projects · Downlight 60 · revisie B

Gecontroleerd op 12 december 2026 voor vijf dubbelzijdig geassembleerde hoofdprinten. In de [winkelwagen](https://cart.jlcpcb.com/shopcart/cart) staat dit ontwerp als **DVS-DL60-B_Y19**. Er is geen bestelling geplaatst. De losse Micro-Fit-adapter valt buiten deze set. IN en OUT zijn soldeerpads.

## Uploadbestanden

| Functie | Bestand |
| --- | --- |
| Print en boringen | [DVS-DL60-B.zip](DVS-DL60-B.zip) |
| Stuklijst | [DVS-DL60-B-BOM.csv](DVS-DL60-B-BOM.csv) |
| Plaatsing voor JLCPCB | [DVS-DL60-B-CPL.csv](DVS-DL60-B-CPL.csv) |

**De correctie van 180° is al verwerkt voor D1 t/m D60.** Laat de rotaties bij deze upload ongewijzigd. De KiCad-lijst in de map `assemblage` gebruikt een andere nulhoek voor de SK9822. Vergelijk bij een volgende upload opnieuw de fysieke afschuining van de behuizing met pad 1.

## Controle vóór productie

- Bekijk de lichtzijde met D1 rechtsboven en D60 rechtsonder. De afgeschuinde hoek bij pin 1 (SDI) wijst in rijen 1, 3, 5, 7 en 9 naar rechtsonder, in rijen 2, 4, 6, 8 en 10 naar linksboven. Dus bij D1 rechtsonder en bij D5 en D60 linksboven. De [OPSCO-tekening op pagina 3](https://atta.szlcsc.com/upload/public/pdf/source/20210707/C2829089_00575F71B48730257B3D93D822BB4CA9.pdf#page=3) en de [JLCPCB-uitleg over pin 1](https://jlcpcb.com/help/article/pcb-assembly-faqs-part-2) zijn de referenties.
- De gecontroleerde JLCPCB-preview toont vooraan 60 leds, twee 0805-condensatoren en vier 0603-weerstanden. Achteraan staan 60 ongepolariseerde 0402-condensatoren. De twee groepen soldeerpads blijven vrij. Alle 126 posities en zijden zijn vergeleken met KiCad. De ZIP bevat elf Gerberbestanden en twee boorbestanden. Het nulpunt ligt in het hart van de print.
- Controleer bij het opnieuw koppelen van de BOM dat **C2829089 is aangevinkt en 300 stuks toont**. JLCPCB zette de leds aanvankelijk op nul terwijl het systeem de koppeling wel als bevestigd telde. In de opgeslagen BOM zijn alle vier de regels geselecteerd en is de lijst met overgeslagen onderdelen leeg.
- De optie **Confirm Parts Placement** staat op **Yes**. Bekijk na bestelling tijdig de definitieve DFM-plaatsing in de orderhistorie. Controleer de ledhoeken, het witte soldeermasker tussen de pads en de contour na het verwijderen van de productieranden. De online preview is voorlopig.
- Bij **Product Description** is *Lamps and lanterns* geselecteerd. In de winkelwagen toont JLCPCB na opnieuw opslaan nog `jlcpcb_missing_text`. Controleer deze omschrijving vóór betaling.
- Controleer de werkelijke passing en de hoogte van de inserts zoals beschreven in [Inbouw](../README.md#inbouw). De Gerbers zijn voor Ø63 mm. De nominale binnendiameter van de houder is 64 mm. De maat 73 × 73 mm in de winkelwagen is inclusief productieranden.

## Onderdelen en voorraad

| Onderdeel | Code | Per print | Geplaatst op 5 | Berekend incl. reserve | Voorraad bij controle |
| --- | --- | ---: | ---: | ---: | ---: |
| OPSCO SK9822 | [C2829089](https://jlcpcb.com/partdetail/SK9822/C2829089) | 60 | 300 | 300 | 120.322 |
| 100 nF 0402 | [C1525](https://jlcpcb.com/partdetail/C1525) | 60 | 300 | 315 | 35.943.434 |
| 10 µF 0805 | [C15850](https://jlcpcb.com/partdetail/C15850) | 2 | 10 | 20 | 8.969.138 |
| 68 Ω 0603 | [C27592](https://jlcpcb.com/partdetail/C27592) | 4 | 20 | 30 | 1.362.523 |

De aantallen zijn een momentopname. De twee condensatoren zijn Basic. Voor de 68 Ω-weerstanden leverde de zoekopdracht geen goedkoper Basic-onderdeel in 0603 op. Alle oorspronkelijke bestelnummers zijn behouden.

## Specificaties en prijs

Vijf stuks FR-4 TG135, vier lagen, 1,6 mm, buitenlagen 1 oz, binnenlagen 0,5 oz, wit met zwarte opdruk, loodvrije HASL, gevulde via-afdekking (Plugged). Standard PCBA, beide zijden. JLCPCB voegt productieranden en uitlijnmarkeringen toe. Het verwijderen van de randen gebeurt na levering. Alleen voor de vochtgevoelige SK9822 is drogen aangevraagd. Dit voegt twee werkdagen toe aan de getoonde planning.

| Kostenpost voor vijf stuks | Bedrag |
| --- | ---: |
| Printen incl. wit masker en loodvrije HASL | € 16,76 |
| Assemblage incl. componenten, stencil en plaatsingscontrole | € 95,79 |
| **Winkelwagen** | **€ 112,55** |
| Apart vermelde droogkosten, onder voorbehoud van beoordeling | € 7,35 |
| **Raming excl. btw en verzending** | **€ 119,90** |

Dit komt op € 23,98 per print vóór eventuele korting. De instelkosten (€ 47,69) en het stencil (€ 15,32) vormen samen € 63,01 van de assemblageprijs. Er is geen spoedproductie gekozen. Groen bespaart € 4,63 voor vijf stuks. Wit blijft gekozen voor de reflectie in de diffuser.

In het [couponcentrum](https://jlcpcb.com/coupon-center) staat een PCBA-bon van € 18,52 bij een drempel van € 92,61. De assemblageprijs is € 95,79. Als de site deze bon voor de bestelling accepteert, wordt de raming € 101,38. Het account had bij controle ook een ongebruikte PCBA-bon van € 5,56, geldig tot en met 30 december 2026. De site vermeldt één bon per bestelling en regionale voorwaarden. Er is geen bon geclaimd of verbruikt.
