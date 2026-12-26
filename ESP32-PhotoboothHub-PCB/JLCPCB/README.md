# PhotoboothHub 2.1 bij JLCPCB

**Voor de volgende serie** gebruik je [PhotoboothHub-2.1.zip](PhotoboothHub-2.1.zip), [BOM.csv](BOM.csv) en [CPL.csv](CPL.csv). De 24 BOM-regels en 55 plaatsingen van de TI-uitvoering zijn gelijk gebleven. Controleer in de fabrieksvoorvertoning de opdruk **HW Rev 2.1**, de soldeervlakken bij C8, R20 en U4 en de polariteit van de onderdelen. R39 en C22 blijven leeg. De controle van de vorige serie geldt alleen voor die serie.

## Exportcontrole voor 2.1

Maak vanuit de projectmap met KiCad 10 en Python 3.9 of hoger een nieuwe set in een lege map. De [exportopdracht](../tools/build_jlcpcb.py) stopt bij ERC- of DRC-meldingen, ontbrekende ontwerpregels of een afgekeurde productie-zip. De opdracht overschrijft geen bestaande zip. Gebruik zo nodig `--cli` met het pad naar `kicad-cli.exe`.

```powershell
python tools/build_jlcpcb.py PhotoboothHub-2.1.kicad_pro vergelijking
```

Je kunt een bestaande zip ook los controleren. De [via-controle](../tools/check_vias.py) koppelt de via’s uit het PTH-boorbestand aan de koperringen en vergelijkt de SMD-pads met het masker en de pastalaag. De controle is bedoeld voor deze print met uitsluitend SMD-plaatsingen op de bovenzijde en 1-op-1 openingen in masker en pasta.

```powershell
python tools/check_vias.py JLCPCB/PhotoboothHub-2.1.zip
```

De [controlelijst van 2.1](../docs/validation/rev2-1-production.json) bevat de uitkomsten. De controle moet slagen voor 2.1. Als tegenproef geeft hetzelfde commando met `PhotoboothHub-2.0.zip` exitcode 1. In die zip liggen twaalf boorgaten in SMD-pads en nog zeventien combinaties van een pad en een via onder de gekozen afstandsgrenzen. Zie de [toelichting bij de print](../README.md#controle-van-de-soldeervlakken-in-21).

## Productiearchief 2.0

**HW Rev 2.0 is geproduceerd.** Git-tag `rev-2.0` markeert de productieversie in commit `3d44206`. De productieset bestaat uit de [productie-zip](PhotoboothHub-2.0.zip), [BOM.csv](BOM.csv) en [CPL.csv](CPL.csv). De eerdere winkelmandregel PhotoboothHub-1.5_Y20 had nog de oude opdruk.

Voor de losse onderdelen van vijf hubs met BLZP-connectoren zijn er een [inkooplijst](../docs/Los-bestellen-rev2-0-BLZP.csv) en een [DigiKey-importbestand](../docs/DigiKey-5-hubs-BLZP.csv).

## Historie van de vorige uitvoering

**Wat Y18 wijzigt ten opzichte van Y17.** De 25 soldeergaten van J1 t/m J8 zijn nominaal 1,50 mm. R40 en R41 (560 Ω, C23204) zijn toegevoegd voor de DMX-rustinstelling. R39 en C22 zijn lege plaatsen en staan daarom niet in BOM en CPL. De opdruk is groter en bij U2 staat **ESP32-POE-ISO: WROOM ONLY, NO WROVER**. De printcontour, de connectorposities en de 53 bestaande plaatsingen zijn gelijk gebleven.

**Stand van het winkelmandje op 12 december 2026.** Toen is **PhotoboothHub-1.5_Y17** opgeslagen in het [winkelmandje](https://cart.jlcpcb.com/shopcart/cart). Die offerte verving Y16 met de verspringende connectorrij. Y16 is na controle van Y17 verwijderd. De vier overige projecten zijn ongewijzigd. Er is niets besteld of betaald. De offerte is een momentopname en de voorraad is niet gereserveerd.

**Stand van het winkelmandje op 15 december 2026.** Y18 is opgeslagen als **PhotoboothHub-1.5_Y20**, met vijf printen voor €49,23 en Standard PCBA voor €96,17. Y17 is daarna uit het mandje verwijderd. De vier overige projecten zijn ongewijzigd. Het mandje telt nu vijf projecten. Er is niets besteld of betaald.

**Controleer de rij van J2 t/m J5.** De nieuwe versie is in de JLCPCB-preview herkenbaar aan veertien gaten op één lijn, 6,00 mm vanaf de bovenrand. De opdruk zit onder de stekkers. Van links naar rechts staat er J2 FRONT AUX, J3 FRONT, J4 PRINTER en J5 DOWN. J8 BUTTON zit linksonder. Ten opzichte van Y16 zijn in Y17 de twaalf aansluitgaten van J3, J4 en J5 verplaatst. Y18 houdt die posities aan. Gebruik de [actuele montagetekening](../enclosure/Pascontrole-PhotoboothHub-1-5.pdf) en het [nieuwe frame](../enclosure/README.md).

De [productie-zip](PhotoboothHub-2.0.zip) bevat acht Gerberlagen en aparte PTH- en NPTH-boorbestanden. [BOM.csv](BOM.csv) en [CPL.csv](CPL.csv) zijn de bestanden voor de TI-uitvoering. Y18 heeft **24 codes voor 55 SMD-posities** per print. Bij het uploaden op 15 december 2026 herkende JLCPCB 24 van de 24 codes en bevestigde het alle 24 uit eigen voorraad, zonder tekortmelding. Twaalf codes zijn basisonderdelen en twaalf zijn Extended. De 24e code ten opzichte van Y17 is C23204 voor R40 en R41, een basisonderdeel. Alle vijf de printen worden aan de bovenkant geassembleerd. [Voorraad en inkoop](Voorraad-en-inkoop.csv) bevat de aantallen en prijzen uit de Y18-offerte inclusief door JLCPCB gerekend toeslagmateriaal, en de apart te bestellen onderdelen van de BLT-uitvoering.

Voor de **doorsteekcomponenten** kun je kiezen tussen de twee [inkoopopties](../README.md). De connectoren, kabelstekkers, losse zekeringen, sockets en Olimex-module zijn niet inbegrepen. Voor de [alternatieve BLZP-bestelstuklijst](../docs/Bestel-BOM-rev2-0-BLZP.csv) geldt exact dezelfde JLCPCB-opdracht.

**Olimex-module: uitsluitend WROOM.** Koop ESP32-POE-ISO, -IND, -EA, -EA-IND, -16MB, -16MB-IND of -EA-16MB. Koop nooit ESP32-POE-ISO-WROVER of -WROVER-EA. Daar bezet het PSRAM GPIO16 en GPIO17, zodat de printerstrip en Ethernet niet werken. Zie de [uitleg in de hoofd-README](../README.md).

## Offerte voor vijf stuks (Y18, 15 december 2026)

| Post | EUR |
|---|---:|
| Vijf printen inclusief 2 oz en productiecontrole | 49,23 |
| Instellen en stencil | 31,63 |
| Aanvoer van 24 verschillende onderdelen | 34,59 |
| Componenten inclusief toeslagmateriaal | 27,05 |
| SMT, plaatsingscontrole en verpakking | 2,90 |
| **Totaal** | **145,40** |
| Per print | 29,08 |

Y17 kwam op 12 december 2026 op €143,30, ofwel €28,66 per print.

Exclusief verzending, eventuele belastingen en alles wat je apart monteert. De configuratie is FR-4, twee lagen, 1,6 mm, 116 × 129,5 mm, groen, witte opdruk, loodvrije HASL, 2 oz buitenkoper en Standard PCBA op de bovenzijde. Voor de assemblage voegt JLCPCB twee afbreekranden van 5 mm toe. De breedte inclusief randen is 126 mm. Verwijder die vóór montage in de behuizing. De productcategorie is, net als bij Y17, Sensor\Controller\Precision Instrument / Circuit Control (HS-code 853890). JLCPCB verwijdert de afbreekranden niet vóór levering. Bevestiging van productiebestand (€0,98) en plaatsing (€0,42) staan aan. Voor beide is automatische goedkeuring uitgeschakeld. De offerte rekent met 24 uur voor de print en 3 tot 4 dagen voor de assemblage. De offerte is een momentopname en de voorraad is niet gereserveerd.

## Productiecontrole van 2.0 en eerdere series

- Vergelijk de opdruk **HW Rev 2.0**, **J2 FRONT AUX**, **J8 BUTTON**, J1 met vier soldeergaten en één centreergat, en de onderste rij met 2, 2 en 3 contacten. De 25 connectorgaten zijn in Y18 nominaal 1,50 mm. Met de standaardtolerantie wordt het afgewerkte gat 1,42 tot 1,63 mm. Zie de [toelichting bij de boormaten](../README.md).
- De 53 bestaande plaatsen, footprints, rotaties en onderdeelkeuzes zijn in Y18 regel voor regel gelijk aan Y17 en daarmee aan de gecorrigeerde Y14-bestanden. Nieuw zijn R40 op 103,0 / 118,0 mm en R41 op 105,6 / 126,9 mm, beide 0603 zonder polariteit en met hoek 0. De hoekcorrecties uit Y14 zitten al in de CPL. Pas ze niet nogmaals toe. De printcontour is gelijk gebleven. De pastalaag heeft openingen voor R40 en R41 en ook voor de lege plaatsen R39 en C22.
- **R39 en C22 moeten in de preview leeg blijven.** R39 ligt links van J6 en C22 rechts naast U4. Ze staan niet in BOM en CPL. Er komt wel soldeerpasta op hun pads. Dat is onschadelijk. In de Y18-preview van 15 december 2026 zijn beide plaatsen leeg.
- **Polariteit in de Y18-preview gecontroleerd op 15 december 2026.** In de plaatsingspreview van JLCPCB, in componentaanzicht met Ethernet rechts, staat de pin 1-markering van U4 linksonder en van U7, U9, U10, U11, U12, U13, U14 en Q1 linksboven. D1, D3 en D4 hebben de plus rechts. D2 heeft de plus boven en de kathodestreep onder. C7 en C14–C16 hebben de plus links en de zwarte minstreep rechts. Dat is gelijk aan de print. R40 en R41 liggen op hun pads. In de viewer is niets verschoven of gedraaid. JLCPCB noemt deze preview alleen ter referentie. Loop dezelfde lijst nog één keer na in de definitieve plaatsingstekening die JLCPCB na het bestellen ter goedkeuring voorlegt, samen met het [schema](../docs/PhotoboothHub-rev2-0.pdf).

### Exportcontrole van 2.0 herhalen

De [controlelijst met SHA-256](../docs/validation/rev2-0-production.json) hoort bij de 2.0-bestanden. Voer de volgende opdrachten uit in de projectmap met KiCad 10.0.8 en een lege vergelijkingsmap.

```powershell
kicad-cli pcb export gerbers --no-x2 --subtract-soldermask -o vergelijking/ -l F.Cu,B.Cu,F.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts PhotoboothHub-2.0.kicad_pcb
kicad-cli pcb export drill --excellon-separate-th -o vergelijking/ --format excellon --excellon-units mm --excellon-zeros-format decimal PhotoboothHub-2.0.kicad_pcb
```

Vergelijk de acht Gerbers en de twee boorbestanden met de inhoud van de zip. De vergelijking laat exporttijdstippen, lege regels en omliggende witruimte buiten beschouwing. Het extra KiCad-jobbestand hoort niet in deze zip.

## Kosten en keuze

F5 kost €10,51 voor vijf printen, ongeveer 39% van het componentenbedrag. De [wijzigingsbrief van Littelfuse](https://www.allelcoelec.es/datasheets.7f/0470.500drsnp.pdf#page=1) koppelt 0470002.DR aan 0470002.DRSNP. De bestelling gebruikt C2760739. Behoud de zekering totdat de tijd-stroomcurve, spanningsval, temperatuur en het afschakelvermogen van een vervanger gecontroleerd zijn. R14 en R35/R36/R38 kosten samen €0,1288 voor vijf printen. Vervanging door generieke weerstanden heeft hier weinig zin. De drie TI-buffers per print kosten €5,0265 voor alle vijftien samen.

## Elektrische controle van de TI-buffers

Gebruik in KiCad 10 de variant **TI-buffers** en het stuklijstprofiel **Inkoop**. De standaardvariant gebruikt onsemi C904199. De variant wisselt alleen de drie buffers.


De [SN74AHCT125DR](https://www.ti.com/lit/ds/symlink/sn74ahct125.pdf#page=3) past op de SOIC-14-footprint van 3,9 × 8,7 mm met steek 1,27 mm. De netlijst uit het schema komt voor onderstaande verbindingen overeen met de print. Pen 14 krijgt de gezekerde stripvoeding en pen 7 is massa. DATA gaat van pen 2 naar 3 en CLK van 5 naar 6. De vier actieve-lage enable-ingangen en de ongebruikte ingangen 9 en 12 liggen aan massa. Uitgangen 8 en 11 zijn vrij.

| Strip | IC en ontkoppeling | Voeding | GPIO DATA / CLK | Via 100 Ω naar pin 3 en 4 |
|---|---|---|---|---|
| Front | U9, C8 100 nF | F2, ook voor J2 | 33 / 32 | R17 / R18 → J3 |
| Printer | U13, C21 100 nF | F3 | 16 / 15 | R19 / R20 → J4 |
| Onder | U10, C9 100 nF | F4 | 14 / 13 | R21 / R22 → J5 |

Bij 3,3 V levert de [ESP32](https://documentation.espressif.com/esp32_datasheet_en.pdf#page=52) volgens de DC-specificaties minimaal 2,64 V hoog en maximaal 0,33 V laag. De [TI-drempels](https://www.ti.com/lit/ds/symlink/sn74ahct125.pdf#page=5) zijn 2,0 en 0,8 V bij 4,5–5,5 V voeding. De marges zijn respectievelijk 0,64 en 0,47 V bij dezelfde massa. Bij 4,5 V en 50 µA geeft TI minimaal 4,4 V hoog en maximaal 0,1 V laag aan de uitgang. De maximale vertraging van 8,5 ns bij 50 pF past bij de frontklok van 2 MHz (500 ns per periode). De werkelijke kabelbelasting en de ingangsgrenzen van de gebruikte strip moeten nog op het prototype worden getoetst.

**PoE en uitgeschakelde ledvoeding.** [TI, tabel 5.4](https://www.ti.com/lit/ds/symlink/sn74ahct125.pdf#page=6) specificeert voor de ingangen maximaal ±1 µA bij 0 of 5,5 V met een voeding van 0 tot 5,5 V. De ESP32 mag dus via PoE aan blijven. De [onsemi MC74VHCT125A](https://www.onsemi.com/download/data-sheet/pdf/mc74vhct125a-d.pdf) biedt ook bescherming tegen externe spanning op de uitgangen bij uitgeschakelde voeding. TI garandeert die uitgangsbescherming hier niet. Sluit uitsluitend DIN en CIN van de eerste led aan. Vermijd externe pull-ups en andere bronnen die DATA of CLK aansturen. Gebruik J2 als tweede voedingsuitgang van F2 naar dezelfde frontstrip. Sluit daar geen aparte voeding aan.

**Eerste test.** Meet bij volle helderheid tussen pin 14 en 7 van elk IC of de voeding binnen 4,5–5,5 V blijft. Controleer DATA en CLK bij de eerste led met de werkelijke kabel. Test ook uit- en inschakelen van de ledvoeding terwijl PoE aan blijft. Controleer op terugvoeding en stuur na inschakelen een nieuw frame. Tijdens opstarten of onderspanning is de uitgangstoestand niet gegarandeerd. De buffers voeren alleen signalen. Het stroompad voor volle helderheid via J3 en J2 blijft gelijk.

## Los inkopen

Voor de onderdelen die JLCPCB niet monteert zijn de volgende leveranciers gevonden op 12 december 2026. Distributeurs tonen soms voorraad van een ander magazijn of een andere regio. Controleer bij afrekenen de exacte code, het aantal, de leverdatum voor Nederland en de minimumafname. Er zijn geen losse onderdelen gereserveerd.

- De BLT-kabelstekkers zijn de grootste onzekerheid. Zie de [besteloptie met bijpassende BLZP-connectoren en aangepast frame](../enclosure/BLZP/README.md). De zware J1 blijft in beide gevallen gelijk.
- Voor twintig houders [Keystone 3568](https://www.digikey.com/en/products/detail/keystone-electronics/3568/2137306) bood DigiKey een optie waar LCSC geen voorraad liet zien. Bestel vijf [25 A](https://www.digikey.com/en/products/detail/littelfuse-inc/0297025-WXNV/146602), vijf [20 A](https://www.digikey.com/en/products/detail/littelfuse-inc/0297020-WXNV/146599) en tien [3 A](https://www.digikey.com/en/products/detail/littelfuse-inc/0297003-WXNV/146575) voor de prototypes. Reserve-exemplaren komen daar nog bij.
- Vijf per type voor [relais K3](https://www.lcsc.com/product-image/C22384955.html), [TMR 1-0511](https://www.digikey.com/en/products/detail/traco-power/TMR-1-0511/9383368), [Olimex ESP32-POE-ISO](https://www.digikey.com/en/products/detail/olimex-ltd/ESP32-POE-ISO/10258716) (uitsluitend een WROOM-uitvoering, nooit WROVER), [JP1](https://www.lcsc.com/product-image/C3332353.html) en [losse jumper](https://www.mouser.com/ProductDetail/Harwin/M7566-46?qs=7s%252BXa3YB%252ByqK6ajgLQXpUQ%3D%3D).
- Tien [Harwin-sockets](https://www.mouser.com/en/ProductDetail/Harwin/M20-7821046?qs=Jph8NoUxIfXTsFl0wvOA6g%3D%3D) en alleen bij ontbrekende geschikte tegenpinnen op de module tien [pennenstrips](https://www.digikey.com/en/products/detail/harwin-inc/M20-9991046/3727810). Controleer de moduleversie en de resulterende montagehoogte vóór de serie.
- De schroeven, inserts en zelf te printen onderdelen staan in de [montagehandleiding](../enclosure/README.md).
