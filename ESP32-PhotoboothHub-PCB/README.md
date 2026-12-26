# PhotoboothHub 2.1

[KiCad-project 2.1](PhotoboothHub-2.1.kicad_pro) · [Productie bij JLCPCB](JLCPCB/README.md) · [Bestelstuklijst](docs/Bestel-BOM-rev2-0.csv) · [Behuizing met print](enclosure/Photobooth-DIN-met-PCB-rev1-5.FCStd)

**Voor de volgende serie** is revisie 2.1 voorbereid. Open het project in KiCad 10 met de [ontwerpregels](PhotoboothHub-2.1.kicad_dru). Via’s liggen vrij van de SMD-soldeervlakken. De schakeling, de componentposities, de printcontour, de connectoren, de behuizing en de firmware zijn gelijk aan 2.0. De bestaande stuklijsten en de CPL blijven geldig.

**Geproduceerde serie 2.0** · [KiCad-project](PhotoboothHub-2.0.kicad_pro) · [Schema met TI-buffers](docs/PhotoboothHub-rev2-0.pdf) · [Print van boven](docs/pcb-rev2-0-top.png) · [Productiearchief](JLCPCB/PhotoboothHub-2.0.zip). Git-tag `rev-2.0` wijst naar de geproduceerde versie.

**Hardwareversie 2.0** onderscheidt deze KiCad-print van de eerder via EasyEDA bestelde uitvoering. De basis is Git-tag rev-1.6 met opdruk 1.5 (Y18). Alleen de twee versieteksten op de voorzijde zijn gewijzigd. De firmware, aansluitingen en behuizing blijven gelijk. De montagebestanden met 1.5 in de naam blijven geldig.

**Inkoopadvies voor vijf stuks** — KiCad, het schema en de standaardmontage tonen de afgesproken SL/BLT-uitvoering met schroeven bovenop. De BLT-stekkers zijn lastig in kleine aantallen te vinden. Voor deze serie adviseer ik de [door Weidmüller bevestigde SL/BLZP-paren](enclosure/BLZP/README.md) met zijdelingse schroefbediening. Gebruik dan de [BLZP-bestelstuklijst](docs/Bestel-BOM-rev2-0-BLZP.csv) en het [aangepaste aansluitframe](enclosure/BLZP/Photobooth-DIN-BLZP-A1.3mf). Beide keuzes gebruiken dezelfde print en JLCPCB-opdracht. Kies één uitvoering vóór het inkopen van de doorsteekcomponenten en het printen van het frame.

**Olimex-module U2: uitsluitend de WROOM-uitvoering** — Bestel alleen ESP32-POE-ISO, -IND, -EA, -EA-IND, -16MB, -16MB-IND of -EA-16MB. **Bestel nooit ESP32-POE-ISO-WROVER of -WROVER-EA.** Bij WROVER gebruikt het PSRAM GPIO16 en GPIO17. Deze print gebruikt GPIO16 voor DATA van de printerstrip en de firmware verwacht de Ethernetklok op GPIO17. Met een WROVER werken de printerstrip en Ethernet niet. De regel staat op de print bij U2, in het schema (notitie en veld Assembly Note van U2) en in beide bestelstuklijsten. Bron: [Olimex ESP32-POE-ISO](https://www.olimex.com/Products/IoT/ESP32/ESP32-POE-ISO/open-source-hardware).

## Wijzigingen en pinbezetting voor de standaarduitvoering

**Voorgeschiedenis van 2.0** — Y18 vervangt Y17 vóór het bestellen. In het winkelmandje van JLCPCB heet Y18 **PhotoboothHub-1.5_Y20**, omdat JLCPCB het volgnummer zelf toekent. De printmaat, de connectorposities, de pinbezetting en de 53 bestaande SMD-plaatsingen zijn gelijk aan Y17.

- De 25 soldeergaten van J1 t/m J8 zijn nominaal 1,50 mm in plaats van 1,40 mm.
- R40 en R41 (560 Ω) houden de DMX-lijn in rust als de zender uit staat.
- R39 en C22 zijn lege plaatsen over de DMX-isolatie. Ze worden standaard niet gemonteerd.
- De opdruk is minimaal 1,0 mm hoog en 0,15 mm dik. De opdruk van F5 ligt vrij van de pads. Bij U2 staat **ESP32-POE-ISO: WROOM ONLY, NO WROVER**.
- Alle door JLCPCB geplaatste onderdelen hebben hun LCSC-code in het schema.

**Connectorrij sinds Y17** — J2, J3, J4 en J5 staan in één rij. De veertien soldeergaten liggen 6,00 mm van de bovenrand op KiCad Y = 21,00 mm. Ten opzichte van Y16 is J3 9 mm omhoog verplaatst en zijn J4 en J5 13 mm omhoog verplaatst. De posities van J1, J2 en J6 t/m J8 zijn gelijk gebleven. De print is nog steeds 116 × 129,5 mm. Kies het [nieuwe aansluitframe](enclosure/README.md) voor de gekozen stekkers. Beide oudere frames voor de verspringende rij zijn ongeschikt.

De nummers lopen vanaf **J1 met de klok mee** op de componentzijde met Ethernet rechts. Bovenaan zitten J2 t/m J5 van links naar rechts. Onderaan zitten J6, J7 en J8 van rechts naar links. J2 is de tweede frontvoeding en J8 is de knop. De pinbezetting is gelijk aan Y16. Op oudere printen van vóór Y16 waren J2 en J8 andersom genummerd. Controleer altijd de opdruk.

Alle acht aansluitingen gebruiken Weidmüller OMNIMATE met uitneembare schroefstekkers. De zwarte ingang gebruikt de grotere 7,62 mm-serie. De zeven oranje aansluitingen hebben dezelfde steek van 5,08 mm. Ten opzichte van 1.4 kregen de ingang, DMX, het cameracontact en de drukknop een ander gatenpatroon. De logische aansluitingen, bevestigingsgaten, buitenmaat en posities van de SMD-onderdelen blijven gelijk. De ledstroom en software-instellingen zijn ongewijzigd.

| Aansluiting | Printdeel | Kabelstekker | Sets voor vijf | Van links naar rechts, componentzijde met Ethernet rechts |
|---|---|---|---:|---|
| J1 voeding | [1930600000](https://eshop.weidmueller.com/en/sv-7-62hp02180g-3-5sn-bk-bx/p/1930600000) | [1929930000](https://eshop.weidmueller.com/en/bvz-7-62hp02180-sn-bk-bx/p/1929930000) | 5 | 1 GND · 2 +5 V |
| J2 einde frontstrip | 2445180000 | 1501860000 | 5 | 1 GND · 2 +5 V |
| J3 front, J4 printer, J5 onder | 2496210000 | 1502060000 | 15 | 1 +5 V · 2 GND · 3 DATA · 4 CLK |
| J6 DMX | [2496200000](https://eshop.weidmueller.com/en/sl-5-08hc03180b-4-5sn-or-bx/p/2496200000) | [1501960000](https://eshop.weidmueller.com/en/blt-5-08hc03180b-sn-or-bx/p/1501960000) | 5 | 3 D+ · 2 D− · 1 ISO |
| J7 cameracontact | 2445180000 | 1501860000 | 5 | 2 COM · 1 NC |
| J8 drukknop | [2445180000](https://eshop.weidmueller.com/en/sl-5-08hc02180b-4-5sn-or-bx/p/2445180000) | [1501860000](https://eshop.weidmueller.com/en/blt-5-08hc02180b-sn-or-bx/p/1501860000) | 5 | 2 GND · 1 BTN |

**Stekkers altijd spanningsloos wisselen.** Bij J1 wijzen de klemschroeven naar de bovenrand. De BLT-schroeven zijn vanaf de bovenzijde bereikbaar. Op de onderste rij zit pin 1 rechts. Controleer vóór bedrading de vierkante of afgerond vierkante pad en de opdruk. Pas de draadlengte en trekontlasting aan de werkelijke kast aan.

**Verwisselgevaar bij J2, J7 en J8.** Label beide uiteinden van elke kabel en markeer de stekkerhuizen. J8 accepteert uitsluitend een potentiaalvrij contact. Houd de externe cameraspanning en 5 V weg van J8. J7 schakelt de externe laagspanning van de camera, J2 levert zelf 5 V. Gebruik waar mogelijk [BLZ/SL KO-codeerelementen](https://datasheet.weidmueller.com/pdf/en/1501860000/scope/2/#page=11) om vooral J8 af te schermen. Test op een spanningsloos proefstel alle verkeerd ingestoken combinaties. Drie onderling unieke coderingen voor tweepolige sets zijn niet aangetoond. De stuklijst gaat uit van ongecodeerde stekkers. Gebruik vaste kabelroutes en markering ook voor J3, J4 en J5 vanwege de verschillende zekeringen.

## Bestellen

Selecteer de KiCad-variant **TI-buffers** en het stuklijstprofiel **Inkoop** voor de montage zoals in de PDF. De standaardvariant gebruikt onsemi MC74VHCT125ADR2G. Het verschil betreft uitsluitend U9, U10 en U13. De XML-netlijst van KiCad 10.0.8 houdt de standaardwaarden in het veld value, ook met de TI-variant. Gebruik voor assemblage de gecontroleerde [BOM](JLCPCB/BOM.csv) en [CPL](JLCPCB/CPL.csv). De [bestelstuklijst](docs/Bestel-BOM-rev2-0.csv) omvat ook de losse onderdelen en stekkers.

**Controleer de boormaten bij de productievrijgave.** De Gerbers zijn voor FR-4, 116 × 129,5 mm, twee lagen met 70 µm eindkoper, 1,6 mm. J1 heeft vier doorgemetalliseerde gaten op een vierkant van 7,62 mm en een gat zonder koper van 2,10 mm tussen de polen volgens de [maattekening](https://assets.dam.weidmueller.com/assets/api/14302203-2899-495a-893f-5f59764b4da2/DAP_Master_PP,w_800,q_80). Het [tweepolige gegevensblad](https://datasheet.weidmueller.com/pdf/en/1930600000/scope/1/#page=2) noemt 1,30 +0,10 mm, de online producttabel noemt 1,40 mm. Voor SL 5.08HC geldt 1,40 +0,10 mm bij een pen van 1,2 mm. **Sinds Y18 is de nominale maat op de print 1,50 mm voor alle 25 gaten van J1 t/m J8.** Met de [standaardtolerantie van JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities) van −0,08 tot +0,13 mm wordt het afgewerkte gat 1,42 tot 1,63 mm. De ondergrens ligt daarmee boven de 1,40 mm van Weidmüller. De bovengrens ligt 0,13 mm boven hun 1,50 mm. De restring is 0,75 mm en bij J4 en J5 0,65 mm. J1 krijgt de meeste speling, omdat het gegevensblad daar 1,30 +0,10 mm noemt. Het centreergat van 2,10 mm bepaalt de positie van J1. Controleer een eerste set zonder kracht en zonder opboren. Soldeer alle voedingspennen met volledige gatvulling op beide koperlagen. De verbinding J1–F1 loopt op beide buitenlagen over 4,5 mm, de GND-verbinding van J1 naar J2 over 3,6 mm.

## Belasting en eerste ingebruikname

**Ontwerpdoel voor het prototype** is vol wit op alle 266 frontpixels, met voeding aan beide uiteinden. De print voegt geen helderheidsbegrenzing toe. De berekening gebruikt **50 mA per pixel**. Meet dit bij de gekozen strip en de werkelijke voedingsspanning. Bij 60 mA per pixel wordt de frontstroom al 15,96 A en de totale ledstroom 20,04 A. Beoordeel in dat geval voeding, kabels, connectoren, sporen en zekeringen opnieuw voordat je naar vol wit gaat.

## Voeding en kabels

| Pad | Bedrading en functie | Rekenwaarde bij vol wit |
|---|---|---|
| J1 → F1 | 1 GND, 2 +5 V. Geregelde voeding. MINI 25 A | 16,70 A voor leds plus elektronica |
| F2 → J3 | 1 +5 V, 2 GND, 3 DATA, 4 CLK. Begin van de frontstrip | 13,30 A samen met J2, één gedeelde MINI 20 A |
| F2 → J2 | **1 GND, 2 +5 V**. Andere uiteinde van dezelfde strip | Reken voor zowel J3 als J2 met mogelijk de volle 13,30 A |
| F3 → J4 | Printer, dezelfde pinfuncties als J3. MINI 3 A | 38 pixels, 1,90 A |
| F4 → J5 | Downlight, dezelfde pinfuncties als J3. MINI 3 A | 30 pixels, 1,50 A |
| F5 → +5V_AUX | 2 A snel, gesoldeerd. U12, relais, DMX en bijbehorende componenten | Meet ook de startpiek en spanning bij U12 en U3 |

**Gebruik beide voedingsparen.** Leg vanaf J3 en J2 elk een eigen plus en retour van 2,5 mm² koper. Gebruik vergelijkbare lengtes en aansluitweerstanden en controleer ook korte verloopdraden, stekkers op de strip en de aansluitpads. Volg de toegestane aderafwerking van de BLT-klemmen. Een adereindhuls met kunststofkraag kan de maximale doorsnede beperken. Schakel alle bronnen uit bij het aansluiten of losnemen. J2 is een uitgang achter F2. Sluit hier geen tweede voeding aan.

De verdeling is bij gelijke weerstand ongeveer 6,65 A per kabelpaar. **F2 ziet alleen de som.** Een losse verbinding kan de andere tak volledig belasten zonder dat F2 aanspreekt. F2 bewaakt geen individuele tak en de strip zelf kan ook een beperkende factor zijn. Verifieer de foutstroom en afschakeltijd van de echte voeding en de belastbaarheid van het hele traject bij kasttemperatuur. Een stroombegrensde voeding kan te weinig foutstroom leveren om F1 of F2 snel te laten aanspreken.

| Aansluiting | Printdeel | Bijbehorende kabelstekker |
|---|---|---|
| J3, J4, J5 | [Weidmüller 2496210000](https://eshop.weidmueller.com/en/sl-5-08hc04180b-4-5sn-or-bx/p/2496210000) | [1502060000](https://eshop.weidmueller.com/en/blt-5-08hc04180b-sn-or-bx/p/1502060000) |
| J2 | [Weidmüller 2445180000](https://eshop.weidmueller.com/en/sl-5-08hc02180b-4-5sn-or-bx/p/2445180000) | [1501860000](https://eshop.weidmueller.com/en/blt-5-08hc02180b-sn-or-bx/p/1501860000) |

De SL 5.08HC-familie vermeldt bij 40 °C 21 A voor het kleinste en 16,5 A voor het grootste aantal polen. Gebruik de derating voor de gekozen combinatie, draaddoorsnede en temperatuur. De [Littelfuse-richtlijn voor continue belasting](https://www.littelfuse.com/assetdocs/automotive-passenger-car-catalog?assetguid=455de39d-b1d0-41f5-bcdc-c08d0451fa9c#page=99) geeft bij 75% van de nominale waarde 18,75 A op F1 en 15 A op F2 bij 25 °C. Op F1 resteert dan 2,05 A boven de berekende ledstroom. Dit zijn prototypewaarden. F5 heeft zijn eigen [470-karakteristiek](https://www.littelfuse.com/assetdocs/littelfuse-fuse-470-datasheet?assetguid=a59253e9-8e02-42b7-aee0-a18872a38843).

### Ledstekkers aansluiten

De vier oranje aansluitingen hebben een vast SL-printdeel en een uitneembare BLT-schroefstekker. Zet de aders in de losse stekker vast. Markeer de drie vierpolige kabels aan beide uiteinden met FRONT, PRINTER en DOWN. Steek de frontkabels uitsluitend samen op J3 en J2. Een verwisseling met J4 of J5 kan twee gezekerde uitgangen via de strip verbinden. De identieke stekkers veranderen de belastbaarheid van de printbanen en zekeringen niet. Gebruik J4 en J5 alleen voor hun eigen 3A-tak.

Controleer de aderafwerking vóór het bedraden. De [BLT-specificaties](https://datasheet.weidmueller.com/pdf/en/1501860000/scope/2/#page=3) vermelden maximaal 2,5 mm² voor flexibel H05(07)V-K en 1,5 mm² met adereindhuls, zowel met als zonder kunststofkraag. Gebruik op de frontvoeding alleen een voor 2,5 mm² toegelaten aansluiting. Controleer het aanhaalmoment en de temperatuurgrenzen op de documentatie van de geleverde plug. De [vierpolige plug](https://www.digikey.com/en/products/detail/weidm%C3%BCller/1502060000/489566) heeft een schroefklem. Zorg voor trekontlasting van de kabelboom.

- D4 toont de hoofdrail na F1, ook als F5 onderbroken is. D1 toont de 3,3 V van de module. PoE kan D1 onafhankelijk van D4 laten branden. Bij storing meet je ook beide zijden van F5. F5 ligt gedeeltelijk onder de ingestoken Olimex-module. Verwijder deze spanningsloos voor vervanging.
- Plaats JP1 bij externe 5V-voeding van de controller. Open JP1 vóór gevoede USB of voor uitsluitend PoE. De leds, relaissturing en DMX hebben de externe voeding nodig. Als de controller op PoE doorloopt, test ook herstel na terugkeer van de stripvoeding en verzend zo nodig het ledbeeld opnieuw.
- R33, R34 en R37 trekken GPIO33, GPIO32 en GPIO14 met 10 kΩ naar massa. R35, R36 en R38 zijn 47 kΩ op GPIO16, GPIO15 en GPIO13. De pull-ups op Olimex N1 blijven daar dominant. Controleer de moduleversie. De buffers blijven actief. Deze weerstanden definiëren de rusttoestand en blokkeren geen actief door de processor uitgezonden opstartpulsen.
- Label beide zijden van de kabels **J8 BUTTON** en **J7 CAMERA**. Ze passen mechanisch op elkaar. J8 is voor een potentiaalvrij drukcontact tussen GPIO39 en massa. J7 schakelt de externe cameravoeding via het normaal gesloten contact van K3. J7.1 is NC, J7.2 is COM. R14 is nu 300 Ω. Bij 3,3 V en circa 0,8 V basis-emitterspanning geeft dat ongeveer 8,25 mA basisstroom na aftrek van R13. Controleer de [Q1-aansturing](https://www.onsemi.com/download/data-sheet/pdf/mmbt2222lt1-d.pdf) bij minimale voedingsspanning en meet of K3 betrouwbaar schakelt.
- J6.3 is D+, J6.2 D− en J6.1 geïsoleerde DMX-massa. Houd deze massa gescheiden van de primaire GND. Plaats de afsluitweerstand van 120 Ω bij de laatste ontvanger.
- **DMX-rustinstelling sinds Y18.** R40 (560 Ω) trekt D+ naar de geïsoleerde 5 V en R41 (560 Ω) trekt D− naar de DMX-massa. Als de zender uit staat, bijvoorbeeld tijdens het opstarten, blijft de lijn daardoor in rust. De ingebouwde failsafe van de THVD1500 geldt alleen voor zijn eigen ontvanger en die wordt hier niet gebruikt. De berekende rustspanning is ongeveer 0,48 V met één afsluiter van 120 Ω en ongeveer 0,25 V met twee afsluiters. Meet dit met de echte kabel en armaturen. De waarden zijn een startpunt.
- **R39 en C22 zijn standaard leeg.** Ze liggen over de isolatiespleet tussen GND en DMX-massa en zijn bedoeld voor 100 MΩ / 3 kV (2512) en 4,7 nF / 2 kV (2220). De pads liggen minstens 3 mm uit elkaar. Monteer ze alleen als ESD- of EMC-metingen daarom vragen. Met een onderdeel op deze plaatsen is de DMX-uitgang niet meer volledig zwevend.

## Controle van de soldeervlakken in 2.1

[Bekijk de vijf vergelijkingen van 2.0 en 2.1](docs/review-2-1/README.md) · [C8, R20 en U4 naast elkaar](docs/review-2-1/01-jlcpcb.png) · [Hele print en opdruk](docs/review-2-1/05-overzicht.png)

Bij 2.0 zag JLCPCB te weinig soldeer op onder meer C8, R20 en U4. Tijdens het solderen vloeide tin in de via’s. De fabriek meldde geen koude soldeerverbindingen of onderbrekingen. De foto’s tonen een deel van de aansluitingen. De geometrische controle van de productie-zip vond twaalf boringen in soldeervlakken, verdeeld over elf onderdelen. Dat is geen telling van defecte verbindingen.

| Groep | Pads met een via in 2.0 |
| --- | --- |
| Condensatoren | C8.2, C9.2 |
| Weerstanden | R15.2, R20.1, R26.1, R28.2, R30.2, R31.1 |
| IC’s | U4.3, U13.2, U13.5, U14.2 |

Voor 2.1 zijn 27 via’s verplaatst en twee overbodige via’s bij R28 en R30 verwijderd. Twee [fysieke afstandsregels van KiCad](https://docs.kicad.org/10.0/en/pcbnew/pcbnew.html#custom_design_rules) werken ook binnen hetzelfde net. De gekozen projectgrenzen gelden van rand tot rand. De laag soldeermasker boven een via kan volgens [JLCPCB](https://jlcpcb.com/help/article/pcb-via-covering) dun zijn. Daarom blijft het boorgat ook bij een afgedekte via buiten het soldeervlak.

| Afstand tot een SMD-pad | Minimum in het project | Kleinste afstand in de 2.1-zip |
| --- | ---: | ---: |
| Boorrand | 0,45 mm | 0,4785 mm |
| Buitenrand van de koperring | 0,20 mm | 0,2250 mm |

De [exportcontrole](JLCPCB/README.md) vergelijkt 91 via’s met alle 171 SMD-pads. De [controlelijst](docs/validation/rev2-1-production.json) bevat de vergelijking met 2.0 en de SHA-256-waarden. [ERC](docs/validation/rev2-1-erc.json) en [DRC](docs/validation/rev2-1-drc.json) geven nul meldingen, nul open verbindingen en nul schemaverschillen. De productiebestanden zijn lokaal gecontroleerd. De assemblage van 2.1 is nog niet fysiek getest.

## Controles voor 2.0

De toenmalige [ERC](docs/validation/rev2-0-erc.json) en [DRC](docs/validation/rev2-0-drc.json) gaven nul meldingen. Die versie controleerde de afstand van via’s tot pads op hetzelfde net nog niet. De [vergelijking met Y18](docs/validation/rev2-0-production.json) toont uitsluitend verschillen in de vooropdruk na correctie voor exportmetadata.

## Eerdere controles voor 1.5 (Y18)

- [KiCad ERC](docs/validation/rev1-5-erc.json) en [DRC met hervulde zones en schemavergelijking](docs/validation/rev1-5-drc.json) geven voor Y18 nul meldingen, nul open verbindingen en nul schemaverschillen. De projectinstellingen controleren sinds Y18 ook de opdruk: tekst minimaal 1,0 mm hoog en 0,15 mm dik, en 0,15 mm afstand tussen opdruk en soldeervlakken.
- [Controle van de netlijst, bestelgegevens en boorbestanden](docs/validation/rev1-5-netlist.json) voor alle 233 elektrische pinnen, 67 netten, 73 referenties en acht kabelstekkers. De 53 bestaande SMD-posities, rotaties en bijbehorende componenten zijn gelijk aan Y17. R40 en R41 zijn toegevoegd. R39 en C22 zijn niet-geplaatste posities. Er zijn 25 doorgemetalliseerde connectorboringen van 1,50 mm en 16 gaten van 1,78 mm voor de vier zekeringhouders. F5 heeft twee pastaopeningen van 2,05 × 1,185 mm.
- [Productiecontrole en SHA-256](docs/validation/rev1-5-production.json) voor Y18. Een tweede export met KiCad 10.0.8 na opnieuw vullen van de zones geeft dezelfde acht Gerbers en twee boorbestanden, na weglating van exporttijd en witruimte. Ten opzichte van Y17 zijn zes bestanden gewijzigd: beide koperlagen, masker, pasta en opdruk van de bovenzijde en de doorgemetalliseerde boringen. De BOM en CPL bevatten de 23 regels en 53 posities van Y17 ongewijzigd, plus één regel en twee posities voor R40 en R41. **Y18 is op 15 december 2026 naar JLCPCB geüpload en opgeslagen in het winkelmandje.** JLCPCB noemt de regel daar PhotoboothHub-1.5_Y20. Er is niets besteld. Y17 is uit het mandje verwijderd. JLCPCB herkende 24 van de 24 codes voor 55 posities zonder tekortmelding. In de plaatsingspreview klopt de polariteit van alle gepolariseerde onderdelen met de print, en R39 en C22 zijn leeg. De offerte voor vijf stuks is €145,40. Zie [PhotoboothHub 2.0 bij JLCPCB](JLCPCB/README.md).
- [Negatieve tests op kopieën](docs/validation/rev1-5-rule-tests.json) zijn voor Y18 opnieuw uitgevoerd. Ze bevestigen zeven geïsoleerde DMX-netten en 37 pads. Een aangescherpte regel van 4 mm geeft 41 meldingen op het opgeslagen koper, vanaf 3,025 mm. De projectregel van 3 mm is intact. De padtest spreekt aan bij alle vier de montagegaten en de antenne. Drie vreemde sporen door het beveiligde 5V-gebied worden alle drie gesignaleerd.
- [FreeCAD-pascontrole](docs/validation/rev1-5-freecad.txt) met de geëxporteerde STEP, aparte uittrekvolumes, geprinte behuizing en de twee losse TH35-clips. Zie [montage en modelgrenzen](enclosure/README.md). Deze controle is van Y17 en is voor Y18 niet herhaald. De printcontour, gaten, connectoren en hoge onderdelen zijn in Y18 niet verplaatst. Het STEP-model in de montage mist R40 en R41.

## Eerste exemplaar

1. Controleer dat de Olimex-module een WROOM-uitvoering is. Controleer spanningsloos polariteit, plaatsing van de stekkers, de twee gescheiden massa's en de oriëntatie van D1–D4, Q1 en U12. R39 en C22 horen leeg te zijn. Meet de verbindingen met de kabels gemonteerd.
2. Begin met een stroombegrensde 5V-voeding en zonder aangesloten strips. Controleer de spanningen vóór en na F5, de 3,3 V, de ruststand en reset van de camera, de drukknop en DMX. Meet met de zender uit en de afsluiter geplaatst de spanning tussen D+ en D− op J6. Verwacht ongeveer 0,48 V met D+ positief. Controleer de USB- en PoE-situaties afzonderlijk.
3. Sluit spanningsloos beide uiteinden van de frontstrip aan. Test koude start, reset en terugkeer van de 5 V. Verhoog de helderheid stapsgewijs tot vol wit. Meet stroom door beide plussen en retouren, de totale ingangsstroom en de spanning aan de uiteinden en in het midden van de strip.
4. Test alle drie de strips tegelijk in de gesloten kast. Volg temperaturen bij J1, J2, J3, zekeringen, overgangen en kabels tot ze stabiel zijn. Stop bij overmatige opwarming, ontoelaatbare spanningsval, flikkeren of uitval. Leg de meetwaarden vast voordat je een serie bestelt.

