# PhotoboothHub 1.4 bij JLCPCB

Op 12 december 2026 heeft JLCPCB **PhotoboothHub-1.4_Y13** bij het opslaan vervangen door **PhotoboothHub-1.4_Y14** in het [winkelmandje](https://cart.jlcpcb.com/shopcart/cart). De print blijft revisie 1.4. De vier andere projecten bleven ongewijzigd. Er is niets besteld of betaald.

**Alle 53 SMD-posities per print zijn opgenomen.** De opgeslagen BOM van Y14 bevat 23 artikelcodes en geen overgeslagen onderdelen. JLCPCB monteert op U9, U10 en U13 de TI SN74AHCT125DR (C155176). De doorsteekcomponenten en de Olimex-module zijn nog apart nodig. Voor vijf printen zijn 15 vierpolige sets voor J3, J4 en J5 en 5 tweepolige sets voor J8 nodig. Deze uitneembare Weidmüller-schroefstekkers en de printdelen koop en monteer je apart. De productiegegevens in het mandje blijven gelijk.

## Offerte voor vijf stuks

| Post | EUR |
|---|---:|
| Vijf printen inclusief 2 oz en productiecontrole | 49,04 |
| Instellen en stencil | 31,51 |
| Aanvoer van 23 verschillende onderdelen | 33,02 |
| Componenten, inclusief uitvalmarge | 26,90 |
| SMT, plaatsingscontrole en verpakking | 2,83 |
| **Totaal** | **143,30** |
| Per print | 28,66 |

Exclusief verzending, eventuele belastingen en alles wat je apart monteert. De configuratie is FR-4, twee lagen, 1,6 mm, 116 × 129,5 mm, groen, witte opdruk, loodvrije HASL, 2 oz buitenkoper en Standard PCBA op de bovenzijde. Voor de assemblage voegt JLCPCB twee afbreekranden van 5 mm toe. De breedte inclusief randen is 126 mm. Verwijder die vóór montage in de behuizing. De productcategorie is Circuit Control. Bevestiging van productiebestand (€0,97) en plaatsing (€0,42) staan aan, met automatische goedkeuring uit.

## Elektrische controle van de TI-buffers

Kies bij een nieuwe export in KiCad 10 de [montagevariant `TI-buffers` en de stuklijstinstelling `Inkoop`](../docs/assembly-bom.md#ledbuffers-bestellen-in-kicad-10). De standaardvariant gebruikt onsemi C904199. De variant wisselt alleen de drie buffers. De afwijkende bestelcode voor F5 en de JLCPCB-rotaties staan in de Y14-bestanden.

De [SN74AHCT125DR](https://www.ti.com/lit/ds/symlink/sn74ahct125.pdf#page=3) past op de SOIC-14-footprint van 3,9 × 8,7 mm met steek 1,27 mm. De netlijst uit het schema komt voor onderstaande verbindingen overeen met de print. Pen 14 krijgt de gezekerde stripvoeding en pen 7 is massa. DATA gaat van pen 2 naar 3 en CLK van 5 naar 6. De vier actieve-lage enable-ingangen en de ongebruikte ingangen 9 en 12 liggen aan massa. Uitgangen 8 en 11 zijn vrij.

| Strip | IC en ontkoppeling | Voeding | GPIO DATA / CLK | Via 100 Ω naar pin 3 en 4 |
|---|---|---|---|---|
| Front | U9, C8 100 nF | F2, ook voor J8 | 33 / 32 | R17 / R18 → J3 |
| Printer | U13, C21 100 nF | F3 | 16 / 15 | R19 / R20 → J4 |
| Onder | U10, C9 100 nF | F4 | 14 / 13 | R21 / R22 → J5 |

Bij 3,3 V levert de [ESP32](https://documentation.espressif.com/esp32_datasheet_en.pdf#page=52) volgens de DC-specificaties minimaal 2,64 V hoog en maximaal 0,33 V laag. De [TI-drempels](https://www.ti.com/lit/ds/symlink/sn74ahct125.pdf#page=5) zijn 2,0 en 0,8 V bij 4,5–5,5 V voeding. De marges zijn respectievelijk 0,64 en 0,47 V bij dezelfde massa. Bij 4,5 V en 50 µA geeft TI minimaal 4,4 V hoog en maximaal 0,1 V laag aan de uitgang. De maximale vertraging van 8,5 ns bij 50 pF past bij de frontklok van 2 MHz (500 ns per periode). De werkelijke kabelbelasting en de ingangsgrenzen van de gebruikte strip moeten nog op het prototype worden getoetst.

**PoE en uitgeschakelde ledvoeding.** [TI, tabel 5.4](https://www.ti.com/lit/ds/symlink/sn74ahct125.pdf#page=6) specificeert voor de ingangen maximaal ±1 µA bij 0 of 5,5 V met een voeding van 0 tot 5,5 V. De ESP32 mag dus via PoE aan blijven. De [onsemi MC74VHCT125A](https://www.onsemi.com/download/data-sheet/pdf/mc74vhct125a-d.pdf) biedt ook bescherming tegen externe spanning op de uitgangen bij uitgeschakelde voeding. TI garandeert die uitgangsbescherming hier niet. Sluit uitsluitend DIN en CIN van de eerste led aan. Vermijd externe pull-ups en andere bronnen die DATA of CLK aansturen. Gebruik J8 als tweede voedingsuitgang van F2 naar dezelfde frontstrip. Sluit daar geen aparte voeding aan.

**Eerste test.** Meet bij volle helderheid tussen pin 14 en 7 van elk IC of de voeding binnen 4,5–5,5 V blijft. Controleer DATA en CLK bij de eerste led met de werkelijke kabel. Test ook uit- en inschakelen van de ledvoeding terwijl PoE aan blijft. Controleer op terugvoeding en stuur na inschakelen een nieuw frame. Tijdens opstarten of onderspanning is de uitgangstoestand niet gegarandeerd. De buffers voeren alleen signalen. Het stroompad voor volle helderheid via J3 en J8 blijft gelijk.

## Voorraad en prijs

De [inkooplijst voor vijf printen](Voorraad-en-inkoop.csv) volgt de 48 regels uit de [project-BOM](../docs/Bestel-BOM-rev1-4.csv). De ontwerpkolommen vermelden het oorspronkelijke onderdeel. De JLCPCB-code en de opmerking geven de gekozen montagevariant aan. Het aantal van JLCPCB kan door de uitvalmarge hoger zijn dan vijfmaal de montagehoeveelheid. Een voorraadmelding geeft geen reservering of toezegging van losse levering. De kolommen voor DigiKey zijn een extra controle bij geselecteerde artikelen. Voor de behuizing is alleen de behoefte uitgerekend.

1. JLCPCB toonde 5.850 stuks C155176 op voorraad. De 15 geselecteerde buffers kosten €5,0162. Los bijkopen is overbodig.
2. De meerprijs ten opzichte van Y13 (€136,51) bedraagt €6,79 voor de vijf printen samen. Daarin zit €1,44 extra aanvoer en €0,33 extra montage.
3. **F5 behouden**. De [wijzigingsbrief van Littelfuse](https://www.allelcoelec.es/datasheets.7f/0470.500drsnp.pdf#page=1) koppelt 0470002.DR aan 0470002.DRSNP. De afwerking van de aansluitingen wijzigde, de afmetingen en elektrische specificaties bleven gelijk. In Y14 staat C2760739 voor €10,48 per vijf. Dit is circa 39% van het componentenbedrag. DigiKey toonde €6,95 per vijf maar geen voorraad. Vervang deze zekering alleen na vergelijking van afschakelvermogen, tijd-stroomcurve, spanningsval, temperatuurgedrag en footprint.
4. **Generieke weerstanden leveren weinig op**. R14 kan qua nominale gegevens naar UNI-ROYAL 0603WAF3000T5E (C23025, 300 Ω). R35, R36 en R38 kunnen naar 0603WAF4702T5E (C25819, 47 kΩ). Beide zijn 0603, 1%, 100 mW en Basic. De huidige regels kosten samen €0,1282 voor alle vijf printen. Ook voor Basic rekent [Standard PCBA een aanvoerbedrag](https://jlcpcb.com/help/article/pcb-assembly-price). De huidige onsemi Q1 kost €0,1510. Een generieke MMBT2222A C8512 vereist nog controle van pinvolgorde en verzadiging. Ik zou alle drie de bestaande artikelnummers behouden.
5. **Overige montage**. Per PCB zijn 15 doorsteekcomponenten en de losse Olimex U2 nodig, plus sockets, zekeringen, shunt en tegenstekkers. Controleer vooral de minimale afname van [J3](https://www.digikey.nl/nl/products/detail/weidm%C3%BCller/2496210000/22130661) en de [vierpolige](https://www.digikey.nl/nl/products/detail/weidm%C3%BCller/1502060000/489566) en [tweepolige](https://www.digikey.nl/nl/products/detail/weidm%C3%BCller/1501860000/489541) kabelstekkers. Bij DigiKey begon de prijstabel van J3 bij 100. De 1817233 voor J2 en J7 was ook uit voorraad. Andere inkoopkanalen zijn [Olimex voor U2](https://www.olimex.com/Products/IoT/ESP32/ESP32-POE-ISO/open-source-hardware) en [Farnell voor U3](https://nl.farnell.com/tracopower/tmr-1-0511/dc-dc-conv-iso-pol-1-o-p-0-2a/dp/2414165). Controleer de beschikbaarheid bij het afrekenen. Houd de stroomvoerende connectoren en de geïsoleerde voedingsmodule volgens ontwerp.

## Productiebestanden

- [Gerbers en aparte PTH- en NPTH-boorbestanden](PhotoboothHub-1.4.zip) zijn geüpload. De printbron is gelijk gebleven.
- [BOM.csv](BOM.csv) en [CPL.csv](CPL.csv) zijn de oorspronkelijke uploads met alle 53 SMD-posities. Bij herimport zijn opnieuw controle en rotatiecorrecties nodig.
- [Y14-BOM.csv](Y14-BOM.csv) en [Y14-CPL.csv](Y14-CPL.csv) reconstrueren de 53 geselecteerde posities per print en de in de editor toegepaste hoeken. Deze bestanden zijn lokaal afgeleid. De webeditor is leidend. Controleer de preview opnieuw bij hergebruik of een andere artikelcode. De oude Y13-bestanden zijn alleen bewaard als historiek en missen de drie buffers.

| Positie | Correctie in de webeditor | Doel in componentaanzicht met Ethernet rechts |
|---|---|---|
| U4 | 90° rechtsom | Pin 1 linksonder |
| U7, U9, U10, U12, U13, U14 | 90° rechtsom | Pin 1 linksboven |
| Q1, U11 | 180° | Pin 1 linksboven |

De correcties gelden specifiek voor de gekozen JLCPCB-modellen. Controleer bij de plaatsingsvrijgave ook de anode van D1, D3 en D4 rechts, de kathode van D2 onder en de plus van C7 en C14–C16 links. Bevestig voor J3, J4, J5 en J8 de afgewerkte gatmaat Ø1,40 mm +0,10/−0,00 mm en de [aansluitrichting](../docs/J3-J8.png). Volg de [controle voor vol wit en de inschakeltest](../docs/revisie-1-4.md).
