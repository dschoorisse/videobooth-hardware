# DVS Projects · Downlight High Output

**Revisie B · prototype voor LightHolder v7 · 60 × OPSCO SK9822 · 5 V**

**[JLCPCB-bestanden en plaatsingscontrole](JLCPCB/README.md)** · Gebruik de drie bestanden uit de map `JLCPCB` samen. Alleen die plaatsingslijst bevat de gecontroleerde rotatiecorrectie voor de 60 leds.

De kabelzijde heeft nu twee groepen van vier soldeerpads voor [ingang en doorlus](#bekabeling). De ledposities, printmaat, montagegaten en bestukking zijn gelijk aan revisie A.

[Open het KiCad-project](led_downlight_ho.kicad_pro) · [Print](led_downlight_ho.kicad_pcb) · [Schema](led_downlight_ho.kicad_sch) · [FreeCAD-inbouwmodel](mechanica/Downlight_60_v7.FCStd) · [Aansluitprint](microfit_io/microfit_io.kicad_pro) · [ESPHome-proef](esphome/proef.yaml)

![Doorsnede door de houder met de print tussen de wanden](mechanica/Doorsnede.png)

**Dunnere diffuser** · [Proefversies van 1,6, 2,0 en 2,4 mm met doorsnede en printbestanden](mechanica/Diffuser/README.md). De tabel hieronder beschrijft de oorspronkelijke v7 met 4 mm lichtvlak. Bij de proefversie van 2 mm groeit de vrije ruimte tot de leds naar 5,4 mm.

## Inbouw

De rode pijl op de referentiefoto wijst de **binnenzijde van de opstaande rand** aan. In de oorspronkelijke FreeCAD-assemblage meet de boring Ø64 mm, de buitenmaat van de rand Ø67 mm en de flens Ø85 mm. De zichtbare houder en de opening in het hout blijven gelijk. De ledprint vervangt het witte achterdeksel en de strip. De twee messing inserts blijven zitten.

| Onderdeel | Nominale maat en controle |
| --- | --- |
| Print | Ø63,00 mm, 1,60 mm dik. Radiaal 0,50 mm speling bij centrering. De contour in KiCad ligt op de **hartlijn** van de 0,05 mm dikke Edge.Cuts-lijn. |
| Bevestiging | 2 gaten Ø3,40 mm zonder koper op X = ±28,093274 mm. Hartafstand 56,187 mm. |
| Montagevlak | De vlakke bodem ligt 7 mm onder de rand. Monteer de ledzijde 5 mm boven die bodem. Bij vlakke inserts passen twee isolerende afstandbussen van Ø6 × 5 mm met Ø3,4 mm boring. Trek de eventuele uitsteekhoogte van de inserts af van de buslengte. |
| Lichtzijde | Ledhoogte 1,6 mm. Nominale vrije ruimte tot de diffuser 3,4 mm. Controleer lichtvlekken en kleurmenging op het echte onderdeel. |
| Kabelzijde | Achterkant FR-4 ligt 0,40 mm onder de rand. De 0402-componenten steken volgens het STEP-model circa 0,18 mm boven de rand uit. De achterkant moet vrij blijven. |
| Warmteverdeler | [Optionele aluminium plaat](mechanica/Aluminium_2mm.step) Ø62,5 × 2 mm. Vlakke kant 17 mm uit het hart aan de kabelzijde. Gaten Ø3,5 op dezelfde hartafstand. |
| Met plaat | Tussen print en plaat twee isolatieringen van 1 mm dik, buitenmaat 6 mm, plus elektrisch isolerende warmtegeleidende stroken. Schroeven M3×12 met cilindrische kop, nominaal 2,4 mm ingrijping. Controleer werkelijke insertdiepte en voorkom dat de schroef onderin vastloopt. Zonder plaat en ring de schroef 3 mm korter kiezen bij gelijke ingrijping. |
| Benodigde ruimte achter de rand | Plaat circa 2,6 mm en schroefkoppen circa 5,6 mm boven de rand. Reserveer extra ruimte voor draadbocht en trekontlasting. |

Het FreeCAD-model gebruikt de v7-houder met 60 leds en de STEP-geometrie van de gerouteerde print. In de nominale passing is geen volumebotsing gevonden met de houder, schroeven of afstandbussen. De vrije afstand tussen de achterste componenten en de plaat is circa 0,42 mm. De inserts zijn vereenvoudigd als vlak gemodelleerd. Kabels, soldeerbulten, hout, vervorming en printtoleranties zijn buiten deze controle gelaten. Meet de kleinste werkelijke binnendiameter en de inserthoogte vóór bestellen.

### Warmteafvoer

De 1,6 mm dikke print biedt stijfheid tussen de twee schroeven. Vier koperlagen verdelen de stroom en warmte. Elke led heeft twee voedingsvia's naast de pads naar de binnenlagen en de eigen condensator. Dikker FR-4 geeft op zichzelf geen betere koeling. De aluminium plaat spreidt warmte achter de lamp. Hoeveel warmte hij aan de lucht of een groter koellichaam kan afgeven hangt van de uiteindelijke montage af.

Monteer de isolerende warmtepads op de vrije stroken aan de achterzijde. In het FreeCAD-model ligt de kabeluitsparing aan de kant van positieve Y. Centreer de stroken op X = 0. De stroken zijn 4 mm breed en na montage 1 mm dik. Bij Y = −22,16, −11,08, 0 en +11,08 mm zijn de lengtes respectievelijk 38, 54, 48 en 54 mm. Kies materiaal met passende compressie. De plaat mag de condensatoren en soldeerpunten nergens belasten of elektrisch raken. Controleer op vlakheid en isolatie na montage.

## Lichtopbrengst en stroom

Het model met de bestaande strip staat in de aangeleverde YAML op 30 pixels. Het oorspronkelijke aantal is niet fysiek nageteld. In de geteste indelingen neemt het aantal toe van 40 met eenzijdige montage naar 54 bij dubbelzijdige montage in het oude deksel. Zonder dit deksel zijn **60 leds** in de rand haalbaar. Een eerdere Ø66,3 mm schets met 62 pixels viel buiten de toegestane Ø64 mm en is vervallen. Een mathematisch maximum of een verdubbeling van de luxwaarde is hiermee niet aangetoond.

De rijen tellen 4, 6, 7, 7, 6, 6, 7, 7, 6 en 4 pixels. Steek binnen de rij 7,52 mm en tussen de rijen 5,54 mm. Bij een verschil van één led per rij verspringen de hartlijnen een halve steek. De aanbevolen landingsvlakken zijn samen 7 mm breed. Een horizontale steek van 6 mm zou ze laten overlappen. D1 begint rechtsboven aan de lichtzijde, de keten loopt slingerend naar D60 rechtsonder. De positie van elke led staat in de [plaatsingslijst](assemblage/led_downlight_ho-CPL.csv).

![Lichtzijde met 60 leds](assemblage/Lichtzijde.png)

### Twee verschillende regelingen

Het [OPSCO-datablad SK9822-001 B/1](https://datasheet.lcsc.com/datasheet/pdf/62dca814d620250f38c9070b4281729f.pdf?productCode=C2829089) vermeldt op blz. 6 een typische kanaalstroom van 17 mA en ruststroom van 1 mA per pixel. De stroomtabel op blz. 9 loopt tot 18 mA. Gebruik voor berekeningen de betreffende tabelrij. OPSCO raadt voor warmteafvoer maximaal tabelrij 22 aan. Omdat de telling bij nul begint is dit **code 21** (10101, 12,201 mA per kleur). Dit is een bedrijfsadvies. De tabel specificeert geen gegarandeerde bovengrens voor de spreiding tussen exemplaren.

De stroomcode bepaalt de ingestelde kanaalstroom tijdens de aan-tijd. De drie 8-bits kleurwaarden bepalen de PWM en daarmee de gemiddelde lichtsterkte. De bestaande MQTT-helderheid blijft bruikbaar. De keuze van de stroomcode staat daar los van.

| Stroomcode | mA per kleur | 60 pixels vol wit, incl. 1 mA rust per pixel | Opgenomen bij 5 V |
| --- | ---: | ---: | ---: |
| 5, eerste test | 2,905 | 0,583 A | 2,91 W |
| 10 | 5,810 | 1,106 A | 5,53 W |
| 15 | 8,715 | 1,629 A | 8,14 W |
| 18 | 10,458 | 1,942 A | 9,71 W |
| 20, bovengrens proefdriver | 11,620 | 2,152 A | 10,76 W |
| 21, adviesgrens OPSCO | 12,201 | 2,256 A | 11,28 W |
| 31, standaard SPI-header | 18,000 | 3,300 A | 16,50 W |

Dit zijn rekenwaarden bij alle drie de kanalen volledig aan. Een deel van het vermogen verlaat de lamp als licht. Het thermisch veilige continupunt is nog onbekend. Bij een aangenomen omgeving van 30 °C en een voorlopig meetdoel van 60 °C op het warmste soldeervlak zou je bij 10,76 W als conservatieve warmtelast circa 2,8 K/W of lager voor de complete warmteweg nodig hebben. Dat is een ontwerpdoel, geen meting van de plaat.

Op de [hub 1.5](../ESP32-PhotoboothHub-PCB/README.md) voedt F4 van 3 A de downlight en U10. De [Littelfuse-richtlijn](https://www.littelfuse.com/assetdocs/automotive-passenger-car-catalog?assetguid=613475c5-28ce-4646-a46e-0a9344b7a944#page=99) geeft bij 25 °C circa 2,25 A voor continue belasting. Code 20 laat op papier slechts 0,098 A over vóór U10, spreiding en temperatuurcorrectie. Controleer de werkelijke kasttemperatuur en belasting. Een zekering regelt de ledstroom niet. De [bestaande 5V-voeding van 8 A](../docs/systeemopzet.md) kan alle verlichting samen op vol wit niet leveren. Met 304 andere pixels à 50 mA en code 20 is alleen voor de leds al circa 17,35 A nodig.

### Eén of twee voedingspunten

De 60 voedingsaansluitingen staan parallel tussen twee kopervlakken. Alleen DATA en CLK gaan van led naar led. Splitsen van de kabel verdeelt de stroom over de draden. De geprogrammeerde stroom van een pixel blijft in het normale werkgebied gelijk. Bij een te lage spanning kan een tweede voedingstak juist licht en stroom herstellen.

| Voeding van de binnenlagen | Som van beide maximale spanningsvallen | Gemiddelde spanningsval | Koperverlies |
| --- | ---: | ---: | ---: |
| IN, één print op code 20 | 4,73 mV | 4,00 mV | 8,60 mW |
| Twee tegenoverliggende aansluitingen | 2,17 mV | 1,75 mV | 3,76 mW |
| Alleen in het midden | 2,79 mV | 2,49 mV | 5,37 mW |

[Rekenmodel](controle/kopervlak.py) met de gevulde KiCad-binnenlagen, raster 0,16 mm, 18 µm koper, 20 °C, 35,86 mA per pixel en ideale voedingspunten. De twee alternatieven verplaatsen of spiegelen de voedingsvia's virtueel. Het model laat kabel, connector, viaweerstand, buitenlagen en korte aansluitsporen buiten beschouwing. De som van maxima is een bovenschatting binnen dit model. Een tweede voeding aan de overkant scheelt naar schatting 4,85 mW op de vlakken. IN en OUT van revisie B zitten beide aan de kabelzijde.

Bij twee doorgeluste lampen op code 5 met vol wit berekent hetzelfde model 2,42 mV als som van de maximale spanningsvallen tot de leds van de **eerste** print en 2,88 mW verlies op haar twee binnenlagen. Daarbij trekt OUT ongeveer 0,583 A, gelijk verdeeld over drie via's per voedingspad. De tweede print en de tussenkabel tellen niet mee in dit verlies.

Ter vergelijking geeft een koperen kabel van 1 m enkele lengte en 0,50 mm² per ader bij 2,15 A ongeveer 0,15 V verlies en 0,32 W warmte in heen- en terugleiding samen. Twee gelijke parallelle aderparen vanaf **dezelfde** afgezekerde uitgang halveren dit in het ideale geval. Houd de kabel kort en meet onder belasting. Verbind geen afzonderlijke voedingen of gezekerde hubuitgangen met elkaar. [Soortelijke weerstand van koper](https://www.govinfo.gov/content/pkg/GOVPUB-C13-0623ad8ee79f1b1d92b7a3d7465714eb/pdf/GOVPUB-C13-0623ad8ee79f1b1d92b7a3d7465714eb.pdf#page=39).

## Bekabeling

Kijk naar de kabelzijde met de tekst rechtop. Links zit **IN**, rechts **OUT**. Beide groepen hebben een steek van 3,76 mm. De twee voedingspads per groep meten 2,8 × 3,8 mm en de twee signaalpads 2,1 × 3,3 mm. Alle acht zijn bedoeld voor handsoldeerwerk zonder pasta. Controleer de pinfuncties spanningsloos, onafhankelijk van de draadkleur.

![Kabelzijde met de ingang links en de doorlus rechts](assemblage/Kabelzijde.png)

| Van links naar rechts | 1 · voeding | 2 · data | 3 · klok | 4 · massa |
| --- | --- | --- | --- | --- |
| IN van print 1 | 5V · W1 | DI · W2 | CI · W3 | GND · W6 |
| OUT van print 1 | 5V · W7 | DO · W4 | CO · W5 | GND · W8 |
| Naar IN van print 2 | 5V · W1 indien gedeeld | DI · W2 | CI · W3 | GND · W6 |

De signalen lopen van D60 via R3 en R4 (68 Ω) naar DO en CO. De eerste led van print 2 is pixel 61. W7 hangt rechtstreeks aan dezelfde +5 V als W1 en W8 aan dezelfde GND als W6. De doorlus heeft geen eigen zekering of stroombegrenzing.

- **Eén print** — sluit alleen IN aan en laat OUT vrij.
- **Eén extra SK9822** — stel `num_leds: 61` in. Verbind W4 (DO) met DI, W5 (CO) met CI en W8 met GND van de extra pixel. Geef de pixel 5 V via W7 als de voeding dit toelaat, of laat W7 vrij en voed de pixel apart. Plaats bij een losse led 100 nF tussen 5 V en GND vlak bij de led. De extra pixel heeft index 60 als de telling bij nul begint.
- **Twee printen met aparte 5V-takken** — verbind DO met DI, CO met CI en GND met GND. Laat W7 van print 1 vrij. Sluit de tweede print op zijn eigen, passend afgezekerde 5 V en retour aan. Verbind de positieve uitgangen niet met elkaar. Dit is de aanbevolen aansluiting voor hoge lichtopbrengst.
- **Twee printen via één tak** — gebruik alle vier de doorlusdraden uitsluitend als de hele stroomketen de gezamenlijke belasting aankan. Bij vol wit vragen twee printen op code 5 samen circa 1,17 A en op code 20 circa 4,30 A, exclusief U10. Gebruik code 20 voor twee lampen nooit op de enkele J5-tak met F4 van 3 A. Controleer ook de totale voeding en de temperatuur.

### Aansluiting op de hub en optionele adapter

| Hub J5 | Functie | Opschrift en pad | Optionele Micro-Fit |
| --- | --- | --- | --- |
| 1 | +5 V | 5V · W1 | J1.1 en J2.1 |
| 2 | GND | GND · W6 | J1.4 en J2.4 |
| 3 | DATA IN | DI · W2 | J1.2 |
| 4 | CLK IN | CI · W3 | J1.3 |
| — | DATA OUT | DO · W4 | J2.2 |
| — | CLK OUT | CO · W5 | J2.3 |

De J5-volgorde verschilt van de volgorde op de ronde print. De optionele adapter blijft op W1 t/m W6 aangesloten. Laat W7 en W8 dan vrij en gebruik J2 als enige uitgang. J2.1 is al verbonden met J1.1 en moet aan de kabelkant los blijven bij een afzonderlijk gevoede volgende print.

Het [losse adapterprintje](microfit_io/microfit_io.kicad_pcb) van 38 × 18,8 mm gebruikt twee [43650-0400](https://www.molex.com/en-us/products/part-detail/0436500400) met dezelfde pinvolgorde als de lichtvingers. Verbind gelijke W-nummers met elkaar. J1 naar de hub, J2 is de uitgang. De header vermeldt maximaal 8,5 A per contact. Houd rekening met tegenstekker, krimpcontact, aderdikte en temperatuur. Op J5 is F4 bepalend. Voed geen tweede lamp op volle belasting via deze tak. Borg de draden aan het frame zodat de pads geen trekkracht opvangen.

## ESPHome

De gedeelde YAML gebruikt voor het onderlicht `spi_led_strip`, `spi_downlight`, GPIO13 als klok en GPIO14 als data. De 30 ingestelde pixels en de MQTT-opdracht `downlight/command` horen bij deze uitgang. De eigen `front_spi_overlay` is een afzonderlijke uitgang. De [ESPHome-bron](https://api-docs.esphome.io/spi__led__strip_8cpp_source) initialiseert de pixelheaders op 0xFF. Verlagen van `brightness` verandert de PWM-waarden. De stroomcode blijft daarbij 31. Alleen het aanpassen van `num_leds` is daarom onvoldoende voor deze print.

De [NS107S](https://gingerlabs.de/uploads/2022-05-29-addressable-led-comparison/NS107S.pdf#page=6) en deze SK9822 gebruiken beide 32 startnullen, per pixel 111 + vijf instelbits + BGR en een eindframe van 32 enen. [ESPHome](https://esphome.io/components/light/spi_led_strip/) beschrijft dezelfde SPI-familie. De nieuwe driver gebruikt 500 kHz op de bestaande softwarebus. Bij 5 V vereist OPSCO voor een hoge ingang ten minste 3,75 V. De 5V-buffer U10 van de hub is daarom belangrijk. R21 en R22 op de hub zijn elk 100 Ω. Op de print behouden R1–R4 de 68 Ω van de lichtvingers. Controleer de flanken op de werkelijke kabellengte.

1. De [proefconfiguratie](esphome/proef.yaml) is een losse configuratietest en bevat geen MQTT, camera of andere functies van de hub. Laat de bestaande hubconfiguratie intact tot de proef slaagt.
2. Kopieer voor integratie de map [downlight_sk9822](esphome/components/downlight_sk9822) naar de bestaande map `local_components` van de hub. Voeg `downlight_sk9822` toe aan de componentenlijst naast `front_spi_overlay`.
3. Vervang uitsluitend het lichtblok met ID `downlight_light` door het blok uit de proefconfiguratie. De bus en de MQTT-code blijven gelijk. Stel `num_leds` in op het totale aantal pixels, standaard 60. Gebruik `num_leds: 120` voor twee DL60-printen. Beide vormen één adresseerbare keten. De software accepteert 60 t/m 1024 pixels. Dit bereik zegt niets over de capaciteit van de voeding.
4. De driver start met `current_code: 5` en accepteert 1 t/m 20. Dit is een softwarelimiet, zonder stroommeting of temperatuurbeveiliging. De aansturing voor een gemengde keten is nog niet op hardware getest.

Bij 60 pixels blijft het oorspronkelijke eindframe van vier bytes 0xFF behouden. Voor langere ketens volgen we het [praktijkadvies van Pololu voor de SK9822](https://www.pololu.com/product/3087#protocol) met minstens N − 1 extra klokflanken terwijl DATA laag blijft. Bij 120 pixels zijn dit acht nulbytes. Controleer bij de eerste proef met twee lampen de overgang tussen pixels 60 en 61 en de laatste pixel 120 afzonderlijk.

## Controle en productie

- KiCad 10.0.8. [ERC](controle/led_downlight_ho-erc.rpt), [DRC inclusief schema](controle/led_downlight_ho-drc.rpt), [adapter-ERC](controle/microfit_io-erc.rpt) en [adapter-DRC](controle/microfit_io-drc.rpt) geven geen fouten of waarschuwingen. De netlijstcontrole omvat 500 elektrische aansluitingen, alle 59 overgangen tussen leds en de uitgang na D60.
- ESPHome 2026.11.3 genereerde C++ voor 60, 61 en 120 pixels. De [frametest](esphome/test_frame.cpp) slaagde met MSVC voor 60, 61, 65, 66, 120 en 1024 pixels. De volledige firmware met de bestaande externe componenten is niet gebouwd of geflasht.
- Vier lagen, FR-4, 1,6 mm, buitenlagen 35 µm en binnenlagen circa 18 µm als uitgangspunt. In1 is GND en In2 is +5 V. [JLCPCB-laagopbouw](https://jlcpcb.com/features/4-layer-pcb). Kies wit soldeermasker voor een reflecterende lichtzijde als de fabrikant de kleine maskerdammen kan behouden. De renders gebruiken standaard groen.
- De [oorspronkelijke stuklijst](assemblage/led_downlight_ho-BOM.csv) en [KiCad-plaatsingslijst](assemblage/led_downlight_ho-CPL.csv) blijven beschikbaar als referentie. De [plaatsingslijst voor JLCPCB](JLCPCB/DVS-DL60-B-CPL.csv) heeft voor D1 t/m D60 een correctie van 180° ten opzichte van KiCad. Het nulpunt van de 126 componenten en de bijbehorende Gerbers ligt in het midden van de print, positieve Y naar boven.
- [C2829089](https://jlcpcb.com/partdetail/OPSCOOptoelectronics-PWM/C2829089) is bij JLCPCB als Standard Only en Extended vermeld. De achterzijde met [100 nF](https://jlcpcb.com/partdetail/C1525) vraagt een tweede assemblagezijde. [68 Ω](https://jlcpcb.com/partdetail/C27592) en [10 µF](https://jlcpcb.com/partdetail/C15850) beperken het aantal verschillende passieven. De [adapter-BOM](assemblage/microfit_io-BOM.csv) is apart voor optionele handmontage. Zie de [prijs- en voorraadcontrole](JLCPCB/README.md) voor revisie B. De definitieve fabriekscontrole volgt na bestelling.
- Referenties zijn de v7 `led_downlight.FCStd` en de netwerkversie van `lichtvingers_pcb`. De footprint en het lokale 3D-model van de led volgen die print. Het adaptermodel van de haakse Molex is vereenvoudigd. De oorspronkelijke bestanden zijn ongewijzigd.

## Proef vóór vrijgave

Meet eerst de oude lamp en vervolgens de nieuwe lamp op dezelfde afstand, met dezelfde diffuser, kleur, camerainstellingen en omgevingsverlichting. Meet lux op het werkvlak, zowel in het midden als op vier punten eromheen. Controleer op banden in video bij de gebruikte sluitertijden.

Start op een stroombegrensde proefvoeding met code 5. Test rood, groen, blauw, D1 en D60. Meet vervolgens bij wit stroom, spanning aan de print, temperatuur midden op de print, naast de heetste led, bij de inserts en aan de behuizing. Verhoog stapsgewijs en wacht steeds op een stabiele temperatuur. Stop bij aanhoudende stijging, spanningsproblemen of overschrijding van de laagste materiaal- of componentgrens. Test ook het werkelijke opnamepatroon en de warmste kastconditie. Bepaal pas daarna welke instelling continu of tijdelijk bruikbaar is.
