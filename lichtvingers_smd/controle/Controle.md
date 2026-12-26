# Controle van Lichtvingers 1.1 SMD

Gecontroleerd op 13 december 2026 met KiCad 10, FreeCAD en de JLCPCB-assemblageviewer. De resultaten gelden voor de drie bestanden in [JLCPCB](../JLCPCB). De fysieke passing van de kabelset, de werkelijke temperatuur en de definitieve fabrieksplaatsing zijn nog niet getest.

## Print en schema

- [ERC](ERC.rpt) geeft nul fouten en nul waarschuwingen. Vier lokale voedingslabels van J1 en J2 zijn in het hoofdschema als globale voedingsnetten weergegeven om dubbelzinnige netnamen op te lossen.
- [DRC](DRC.rpt) geeft nul overtredingen, nul ongekoppelde pads en nul verschillen tussen schema en print. De uitgezonderde projectcontroles staan in het rapport. De netnamen van alle elektrische pads zijn ook afzonderlijk vergeleken met de oude print. Alle functies zijn gelijk gebleven.
- De 98 leds en alle andere bestaande componenten buiten J1 en J2 staan op dezelfde plek en onder dezelfde hoek. Voeding en massa van alle leds, alle 97 DATA- en 97 CLK-overgangen, R1–R4, beide eindpunten en de ontkoppeling zijn nagelopen.
- De gerber voor soldeerpasta telt 808 padopeningen. Er zijn 588 ledpads, 208 pads voor condensatoren en weerstanden en 12 pads voor beide connectoren. De vier M3-gaten van Ø3,4 mm zijn onveranderd. De twee oude paren positioneergaten en acht contactboringen zijn vervallen. Alleen de via’s van Ø0,3 en Ø0,4 mm zijn doorgemetalliseerd.

## Molex en mechanica

Uitgangspunt is [Molex SD-43650-005, pagina 1](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/436/43650/436500412_sd.pdf#page=1). De projectbibliotheek gebruikt de betreffende KiCad 10-footprint met plaatselijk ingekorte opdruk bij de printrand. De vier contacten meten 1,27 × 2,92 mm met een steek van 3 mm. De twee ongeaarde soldeerankers meten 3,43 × 1,65 mm. Hun totale buitenmaat is 20,20 mm. Elke printlip is 22 mm breed. De zijdelingse afstand van het koper tot de rand is 0,90 mm bij een projecteis van 0,50 mm. Er liggen geen via’s in de connectorpads.

Pin 1 sluit aan op het +5V-vlak aan de voorzijde. Pin 4 sluit via zes via’s van Ø0,4 mm aan op de massalaag. DATA loopt via een afzonderlijke via naar de achterzijde. CLK blijft aan de voorzijde. De contacten liggen bij J1 van links naar rechts op X = 90, 93, 96 en 99 mm en bij J2 op X = 201, 204, 207 en 210 mm. De Y-coördinaat is voor alle acht contacten 138,18 mm in KiCad.

De [STEP-pascontrole](Lichtvingers-SMD-passing.step) omvat de print en twee vereenvoudigde modellen van de connectoren. De behuizing steekt aan de steekzijde nominaal 0,25 mm voorbij de print. De overige componenten staan in de [printweergave](Lichtvingers-SMD.png). De referentie is de optionele V10-klikdiffusiekap in Diffusiekap_V10_1p8mm_totaal_9mm.FCStd, met de print in plaats van de oude ledachterplaat en de componentzijde op de montagehoogte van die plaat. FreeCAD berekende nul doorsnijdingsvolume tussen print en kap en tussen de connectoren en de kap. De kleinste afstand tussen vereenvoudigde connector en kap was circa 2,0 mm. De stekker met kabel, de buigradius en de volledige inbouw achter de frontplaat vallen buiten deze pascontrole.

## Plaatsingslijst JLCPCB

[Positiecontrole per component](positiecontrole.csv) gebruikt de KiCad-coördinaten in mm, met +Y omlaag. De geleverde CPL gebruikt +Y omhoog, hetzelfde nulpunt en de onderstaande correcties voor de geteste bibliotheek. De nummers in de CPL zijn plaatsingsreferenties. De fysieke soldeervlakken blijven op de KiCad-positie.

| Referenties | KiCad | CPL voor JLCPCB |
| --- | --- | --- |
| D1, D3 … D97 | 0° | 180° |
| D2, D4 … D98 | 180° | 0° |
| J1 | X 94,50 · Y 143,30 · 180° | X 94,50 · Y −140,87 · 0° |
| J2 | X 205,50 · Y 143,30 · 180° | X 205,50 · Y −140,87 · 0° |
| C1–C100 en R1–R4 | Onderdeelhoek | Dezelfde hoek modulo 360° |

Het JLCPCB-model C563847 lag met de ongewijzigde KiCad-coördinaten te ver naar buiten. De compensatie van **+2,43 mm op CPL-Y** volgt uit de hartlijnen van de ankers en de steek van 3 mm in de 2D-preview. Na herupload vallen de twee ankers en vier contacten per connector op hun soldeervlakken. Het opnieuw geopende concept bevatte de gecorrigeerde plaatsingen en alle vijf bevestigde onderdelenregels. Bij een ander artikelnummer of een gewijzigde bibliotheek moet de uitlijning opnieuw worden gecontroleerd.

## Indicatieve spanningsval

[Rekenbestand](kopervlak.py) voor Python met NumPy, Pillow en SciPy. Het model brengt 5,1 A in bij J1, verdeelt die gelijkmatig over 98 pixels en telt de plaatselijke verliezen in de twee gevulde kopervlakken op. Het rekent met 35 µm koper op 20 °C, een ideale bron en een onbelaste J2. Het model benadert de belastingen op de voedingspads en de dichtstbijzijnde massa-via’s. Het verwaarloost onder andere draad, connectoren, soldeerverbindingen, viaweerstand en korte toevoersporen. Dit is een schatting van het verlies in de vlakken.

| Raster | Gemiddelde | Maximum | Vermogensverlies in vlakken |
| --- | ---: | ---: | ---: |
| 0,24 mm | 12,12 mV | 16,46 mV bij D86 | 61,8 mW |
| 0,17 mm | 12,31 mV | 16,79 mV bij D86 | 62,8 mW |

Gebruik D86 als aanvullend spanningsmeetpunt. Het elektrische ingangsvermogen van de hele print bij deze belasting is veel groter dan het verlies in de kopervlakken. Het model geeft geen thermische vrijgave.
