# Photobooth Hub 1.4 · controle vóór bestelling

[Schema met aansluitschema op pagina 1](PhotoboothHub-rev1-4.pdf) · [Print van boven](pcb-rev1-4-top.png) · [Bestel-BOM](Bestel-BOM-rev1-4.csv) · [Behuizing met print](../enclosure/Photobooth-DIN-met-PCB-rev1-4.FCStd)

**Ontwerpdoel voor het prototype** is vol wit op alle 266 frontpixels, met voeding aan beide uiteinden. De print voegt geen helderheidsbegrenzing toe. De berekening gebruikt **50 mA per pixel**. Meet dit bij de gekozen strip en de werkelijke voedingsspanning. Bij 60 mA per pixel wordt de frontstroom al 15,96 A en de totale ledstroom 20,04 A. Beoordeel in dat geval voeding, kabels, connectoren, sporen en zekeringen opnieuw voordat je naar vol wit gaat.

## Voeding en kabels

| Pad | Bedrading en functie | Rekenwaarde bij vol wit |
|---|---|---|
| J1 → F1 | 1 GND, 2 +5 V. Geregelde voeding. MINI 25 A | 16,70 A voor leds plus elektronica |
| F2 → J3 | 1 +5 V, 2 GND, 3 DATA, 4 CLK. Begin van de frontstrip | 13,30 A samen met J8, één gedeelde MINI 20 A |
| F2 → J8 | **1 GND, 2 +5 V**. Andere uiteinde van dezelfde strip | Reken voor zowel J3 als J8 met mogelijk de volle 13,30 A |
| F3 → J4 | Printer, dezelfde pinfuncties als J3. MINI 3 A | 38 pixels, 1,90 A |
| F4 → J5 | Downlight, dezelfde pinfuncties als J3. MINI 3 A | 30 pixels, 1,50 A |
| F5 → +5V_AUX | 2 A snel, gesoldeerd. U12, relais, DMX en bijbehorende componenten | Meet ook de startpiek en spanning bij U12 en U3 |

**Gebruik beide voedingsparen.** Leg vanaf J3 en J8 elk een eigen plus en retour van 2,5 mm² koper. Gebruik vergelijkbare lengtes en aansluitweerstanden en controleer ook korte verloopdraden, stekkers op de strip en de aansluitpads. Volg de toegestane aderafwerking van de BLT-klemmen. Een adereindhuls met kunststofkraag kan de maximale doorsnede beperken. Schakel alle bronnen uit bij het aansluiten of losnemen. J8 is een uitgang achter F2. Sluit hier geen tweede voeding aan.

De verdeling is bij gelijke weerstand ongeveer 6,65 A per kabelpaar. **F2 ziet alleen de som.** Een losse verbinding kan de andere tak volledig belasten zonder dat F2 aanspreekt. De nieuwe connectoren verhogen de marge. F2 bewaakt geen individuele tak en de strip zelf kan ook een beperkende factor zijn. Verifieer de foutstroom en afschakeltijd van de echte voeding en de belastbaarheid van het hele traject bij kasttemperatuur. Een stroombegrensde voeding kan te weinig foutstroom leveren om F1 of F2 snel te laten aanspreken.

| Aansluiting | Printdeel | Bijbehorende kabelstekker |
|---|---|---|
| J3, J4, J5 | [Weidmüller 2496210000](https://eshop.weidmueller.com/en/sl-5-08hc04180b-4-5sn-or-bx/p/2496210000) | [1502060000](https://eshop.weidmueller.com/en/blt-5-08hc04180b-sn-or-bx/p/1502060000) |
| J8 | [Weidmüller 2445180000](https://eshop.weidmueller.com/en/sl-5-08hc02180b-4-5sn-or-bx/p/2445180000) | [1501860000](https://eshop.weidmueller.com/en/blt-5-08hc02180b-sn-or-bx/p/1501860000) |

De SL 5.08HC-familie vermeldt bij 40 °C 21 A voor het kleinste en 16,5 A voor het grootste aantal polen. Gebruik de derating voor de gekozen combinatie, draaddoorsnede en temperatuur. De [Littelfuse-richtlijn voor continue belasting](https://www.littelfuse.com/assetdocs/automotive-passenger-car-catalog?assetguid=455de39d-b1d0-41f5-bcdc-c08d0451fa9c#page=99) geeft bij 75% van de nominale waarde 18,75 A op F1 en 15 A op F2 bij 25 °C. Op F1 resteert dan 2,05 A boven de berekende ledstroom. Dit zijn prototypewaarden. F5 heeft zijn eigen [470-karakteristiek](https://www.littelfuse.com/assetdocs/littelfuse-fuse-470-datasheet?assetguid=a59253e9-8e02-42b7-aee0-a18872a38843).

### Ledstekkers aansluiten

De vier oranje aansluitingen hebben een vast SL-printdeel en een uitneembare BLT-schroefstekker. Zet de aders in de losse stekker vast. Markeer de drie vierpolige kabels aan beide uiteinden met FRONT, PRINTER en DOWN. Steek de frontkabels uitsluitend samen op J3 en J8. Een verwisseling met J4 of J5 kan twee gezekerde uitgangen via de strip verbinden. De identieke stekkers veranderen de belastbaarheid van de printbanen en zekeringen niet. Gebruik J4 en J5 alleen voor hun eigen 3A-tak.

Controleer de aderafwerking vóór het bedraden. De [BLT-specificaties](https://datasheet.weidmueller.com/pdf/en/1501860000/scope/2/#page=3) vermelden maximaal 2,5 mm² voor flexibel H05(07)V-K en 1,5 mm² met adereindhuls, zowel met als zonder kunststofkraag. Gebruik op de frontvoeding alleen een voor 2,5 mm² toegelaten aansluiting. Controleer het aanhaalmoment en de temperatuurgrenzen op de documentatie van de geleverde plug. De [vierpolige plug](https://www.digikey.com/en/products/detail/weidm%C3%BCller/1502060000/489566) heeft een schroefklem. Zorg voor trekontlasting van de kabelboom.

## Wijzigingen en bediening

- Kies voor een bestelling zoals JLCPCB Y14 de [KiCad-variant TI-buffers](assembly-bom.md#ledbuffers-bestellen-in-kicad-10). De standaardvariant en de schema-PDF tonen onsemi. De twee varianten verschillen alleen bij U9, U10 en U13.

- Laat **70 µm eindkoper op beide buitenlagen** maken, 1,6 mm dik, 116 × 129,5 mm. De voedingsroute vanaf F2 naar J3 en J8 is 3,6 mm per zijde. De retour van J1 naar J8 is 3,6 mm en van J8 naar J3 3,2 mm per zijde. De hoofdstroomroute tot de aftakking bij F2 blijft 4,5 mm per zijde. Laat de fabrikant de maat van de **afgewerkte doorgemetalliseerde gaten van J3, J4, J5 en J8, Ø1,40 mm +0,10/−0,00 mm**, bevestigen. Steek 5,08 mm, één pen per pool. Soldeer alle voedingspennen aan beide koperlagen via volledig gevulde soldeerverbindingen.
- D4 toont de hoofdrail na F1, ook als F5 onderbroken is. D1 toont de 3,3 V van de module. PoE kan D1 onafhankelijk van D4 laten branden. Bij storing meet je ook beide zijden van F5. F5 ligt gedeeltelijk onder de ingestoken Olimex-module. Verwijder deze spanningsloos voor vervanging.
- Plaats JP1 bij externe 5V-voeding van de controller. Open JP1 vóór gevoede USB of voor uitsluitend PoE. De leds, relaissturing en DMX hebben de externe voeding nodig. Als de controller op PoE doorloopt, test ook herstel na terugkeer van de stripvoeding en verzend zo nodig het ledbeeld opnieuw.
- R33, R34 en R37 trekken GPIO33, GPIO32 en GPIO14 met 10 kΩ naar massa. R35, R36 en R38 zijn 47 kΩ op GPIO16, GPIO15 en GPIO13. De pull-ups op Olimex N1 blijven daar dominant. Controleer de moduleversie. De buffers blijven actief. Deze weerstanden definiëren de rusttoestand en blokkeren geen actief door de processor uitgezonden opstartpulsen.
- Label beide zijden van de kabels **J2 BUTTON** en **J7 CAMERA**. Ze passen mechanisch op elkaar. J2 is voor een potentiaalvrij drukcontact tussen GPIO39 en massa. J7 schakelt de externe cameravoeding via het normaal gesloten contact van K3. J7.1 is NC, J7.2 is COM. R14 is nu 300 Ω. Bij 3,3 V en circa 0,8 V basis-emitterspanning geeft dat ongeveer 8,25 mA basisstroom na aftrek van R13. Controleer de [Q1-aansturing](https://www.onsemi.com/download/data-sheet/pdf/mmbt2222lt1-d.pdf) bij minimale voedingsspanning en meet of K3 betrouwbaar schakelt.
- J6.3 is D+, J6.2 D− en J6.1 geïsoleerde DMX-massa. Houd deze massa gescheiden van de primaire GND. Plaats de afsluitweerstand van 120 Ω bij de laatste ontvanger.

## Controle van de opgeslagen revisie

| Controle | Uitkomst |
|---|---|
| [KiCad 10.0.8 ERC](validation/rev1-4-erc.json) en [DRC](validation/rev1-4-drc.json) met opnieuw gevulde zones en schemavergelijking | 0 meldingen onder de projectinstellingen, 0 open verbindingen, 0 verschillen. De ernstinstellingen zijn ongewijzigd. |
| [Netlijst en bestelgegevens](validation/rev1-4-netlist.json) | Alle 225 elektrische pinnen op 67 netten vergeleken met de PCB. Alle 69 schemareferenties en de acht bijbehorende kabelstekkers gecontroleerd op artikelnummer. Van de bestaande pinnen gingen alleen negen voedingspinnen naar +5V_AUX. |
| Proefexport voor productie | De acht Gerberlagen en beide boorbestanden zijn gelijk aan de productiegegevens voor Y14 na weglating van exportkoppen met datum en projectgegevens. Alle veertien connectorpennen van J3, J4, J5 en J8 hebben Ø1,40 mm doorgemetalliseerde gaten. Bij J4 en J5 blijven de oorspronkelijke 2,8 × 3,6 mm pads en de bredere witte opdruk behouden. De 16 gaten voor de Keystone 3568-houders staan met Ø1,78 mm in de KiCad-footprint en de export. Het [onderdeelblad](https://www.keyelco.com/product-pdf.cfm?p=306) hoort bij deze houders. De pastalaag bevat beide F5-openingen van 2,05 × 1,185 mm. |
| DMX | De klasse DMX_Isolated bevat 31 pads op de zeven bedoelde netten. Een kopie met 4 mm in plaats van 3 mm gaf 36 afstandsmeldingen, vanaf 3,025 mm. Dit is een ontwerpcontrole en geen isolatiecertificering. |
| Montagegaten en antenne | Alleen het bijbehorende montagegat is uitgezonderd via de projectregels. Bestaande beperkingen op sporen, via's en kopervlakken blijven staan. Testpads in elk van de vijf zones en een vreemd spoor op de hoofdbus gaven meldingen in een testkopie. Bewaar het .kicad_dru-bestand bij de print. |
| [FreeCAD-pascontrole](../enclosure/check_fit.py) | 354 volumes, waarvan één ongeldige Olimex-vorm met een omhullend blok is gecontroleerd. De 13 toegangsruimtes zijn vrij van de geprinte delen. Tussen J1 en J8 resteert 8,98 mm langs Y, tussen J1 en J3 6,82 mm langs een schuine as. Tussen J4 en J5 zit 9,14 mm. Beide stekkers hebben 6,10 mm ruimte tot het frame tijdens uittrekken. Bij J4 is er 1,14 mm tot de houder van F3. Alle vier oranje maatmodellen hebben de schroefzijde naar de bovenrand. Zie [het detail van J3 en J8](J3-J8.png). Neem J1 spanningsloos los vóór je F1 trekt (circa 0,38 mm langs de grendel). Controleer de werkelijke stekkers en kabelbocht. |

## Eerste exemplaar

1. Controleer spanningsloos polariteit, plaatsing van de stekkers, de twee gescheiden massa's en de oriëntatie van D1–D4, Q1 en U12. Meet de verbindingen met de kabels gemonteerd.
2. Begin met een stroombegrensde 5V-voeding en zonder aangesloten strips. Controleer de spanningen vóór en na F5, de 3,3 V, de ruststand en reset van de camera, de drukknop en DMX. Controleer de USB- en PoE-situaties afzonderlijk.
3. Sluit spanningsloos beide uiteinden van de frontstrip aan. Test koude start, reset en terugkeer van de 5 V. Verhoog de helderheid stapsgewijs tot vol wit. Meet stroom door beide plussen en retouren, de totale ingangsstroom en de spanning aan de uiteinden en in het midden van de strip.
4. Test alle drie de strips tegelijk in de gesloten kast. Volg temperaturen bij J1, J3, J8, zekeringen, overgangen en kabels tot ze stabiel zijn. Stop bij overmatige opwarming, ontoelaatbare spanningsval, flikkeren of uitval. Leg de meetwaarden vast voordat je een serie bestelt.

