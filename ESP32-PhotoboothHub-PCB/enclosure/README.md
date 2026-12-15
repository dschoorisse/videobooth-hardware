# Rechthoekige DIN-railbehuizing voor PhotoboothHub 1.4

De behuizing meet **133 × 145 × 42,6 mm** (breedte × hoogte × diepte). De soldeerzijde van de **116 × 129,5 mm** print ligt naar de DIN-rail. De maat geldt voor het kunststof. Met de gemodelleerde J1-stekker komt het hoogste punt op circa **67,5 mm vanaf de vlakke achterkant van de basis**, dus ongeveer **25 mm boven het deksel**, vóór de kabelbocht. Reken in de kast ook ruimte voor de railclips, schroefkoppen, ingestoken stekkers en kabelbochten.

![Behuizing met gemonteerd en afgenomen serviceluik, afbeelding van 1.3](Montage.png)

De foto en het bestand Photobooth-DIN-met-PCB.FCStd horen bij revisie 1.3. Gebruik voor de nieuwe print de [assemblage 1.4](Photobooth-DIN-met-PCB-rev1-4.FCStd). Basis, aansluitframe en luik zijn gelijk gebleven. De clips zijn nieuw.

Boven zitten de hoofdvoeding J1, de vier LED-aansluitingen en de vier MINI-steekzekeringen in één opening. Onder zitten van links naar rechts de **shutdownknop J2**, het **camerarelais J7** en **DMX J6**. J2 en J7 delen een opening en accepteren dezelfde stekker. Merk de kabels bij montage. De drie stekkers gaan loodrecht op de print in en uit. Schakel de voeding uit voordat je J1 of de LED-stekkers losneemt. J1 en de tweede voeding voor de frontstrip (J8) kunnen in beide volgordes recht in en uit. Met de maatmodellen van revisie 1.4 blijft 8,98 mm tussen J1 en J8. [Controle en modelaannames](../docs/revisie-1-4.md) Ethernet is bereikbaar via de rechterwand.

Het rechthoekige serviceluik zit met twee schroeven vast. Met de kabels langs de randen kun je het luik optillen terwijl de aansluitingen en het frame op hun plaats blijven. Het luik kan dicht blijven bij het wisselen van F1–F4. Maak het geheel spanningsloos en neem de stekker van J1 weg voordat je F1 trekt. De grendel laat naast de passerende zekering slechts 0,38 mm vrij. Om de hele PCB uit te nemen trek je de stekkers los en verwijder je de vier hoekschroeven van het aansluitframe.

## Onderdelen

| Aantal | Onderdeel | Montage |
|---:|---|---|
| 1 elk | [Basis](Basis.stl), [aansluitframe](Aansluitframe.stl), [serviceluik](Deksel.stl) | STL in mm, elk in printstand |
| 2 | [Geprinte clip](DIN-clip.stl) of [beide clips op één A1-plaat](DIN-clips-A1.3mf) | Horizontale TH35, 35 × 7,5 × 1 mm |
| 4 | 3 × 8 mm kunststofschroef, Bossard 3304812 | Door de basis in de twee DIN-clips |
| 4 | 3 × 8 mm kunststofschroef, kopdiameter maximaal 7 mm | PCB op vier afstandsbussen met gaten van 2,5 mm |
| 6 | M3 messing smeltinsert voor montageboring 4,0 mm, maximaal 5,7 mm lang | Vier in de basis, twee in het aansluitframe |
| 6 | M3 × 8 mm cilinderschroef | Vier hoekschroeven voor het frame en twee schroeven voor het luik |

## Zelf de DIN-clips printen

Gebruik de aparte [3MF voor twee clips](DIN-clips-A1.3mf) of print de [STL](DIN-clip.stl) tweemaal. Begin met één proefclip. De vlakke zijkant ligt op het bed zodat de veer in het laagvlak buigt. Print op 100%, 13 mm hoog, met PETG, 0,4 mm nozzle, lagen van 0,20 mm, vier wanden en 40% vulling, zonder support of brim. De A1-testslice voor het paar komt uit op 12,7 g en 37 minuten. [STEP](DIN-clip.step) · [FreeCAD-bron](din_clip.py) · [Pascontrole op ware grootte](Pascontrole-PhotoboothHub-1-4.pdf)

1. Houd de vaste haken aan de bovenzijde bij de LED-aansluitingen. De ronde trekogen wijzen naar de DMX-zijde. Steek vooraf een dun koord door elk oog en laat de lus bereikbaar onder de kast.
2. Schroef de clips van binnenuit licht vast met twee 3 × 8 mm kunststofschroeven per clip. De gaten van Ø3,8 mm staan 30 mm uit elkaar, de twee clips 46 mm. Door de bodem van 2,8 mm blijft 5,2 mm inschroeflengte over in de Ø2,5 mm boringen van 6,6 mm diep.
3. Pas de lege basis eerst op je eigen rail. Haak boven in, kantel onder naar de rail en laat beide veren terugklikken. Ondersteun de kast bij het losmaken, trek de lussen voorzichtig omlaag en kantel de onderkant naar voren.
4. Controleer of beide haken ook na herhaald klikken volledig terugkeren en de kast met bedrading onder belasting vasthouden. De nominale CAD-passing geeft 1,85 mm overlap boven en 1,60 mm onder, 0,40 mm speling op de lipdikte en 2,20 mm vrije ruimte tot de montageplaat. Achter de basis komt 25,5 mm erbij tot de montageplaat, dus circa 93 mm totaal met J1 vóór de kabelbocht. Veerkracht, kruip bij warmte en werkelijke railvorm vragen een proefprint. [Referentierail](https://datasheet.weidmueller.com/pdf/en/8410510000/scope/2/)

## Uitneembare ledstekkers J3, J4, J5 en J8

![Bovenaanzicht met J8 links en J3 rechts](../docs/J3-J8.png)

Met Ethernet rechts en de schroefzijde van de oranje stekkers naar de bovenrand is **J8 links** van links naar rechts GND en +5 V. Op **J3 FRONT, J4 PRINTER en J5 DOWN** is de volgorde +5 V, GND, DATA, CLK. Label de drie vierpolige kabels en houd de frontstrip op J3 en J8 samen. Zet de aders vast in de uitneembare schroefstekker. Schakel alle bronnen uit voordat je de stekkers losneemt. Controleer de echte combinatie vóór het solderen. In FreeCAD kun je de acht onderdelen op connectornaam zoeken. De oranje modellen zijn lokale maatmodellen. Flash de losse module eenmalig via USB en gebruik daarna wifi.

## Print en montage

Open het [3MF-project voor de Bambu Lab A1](Photobooth-DIN-A1.3mf) als project in Bambu Studio. Plaat 1 bevat de basis en het deksel. Plaat 2 bevat het aansluitframe. Het profiel gebruikt een 0,4 mm nozzle, Generic PETG, Textured PEI Plate, 0,20 mm lagen, vier wanden en automatische ondersteuning. De testslice voor beide platen samen komt uit op circa 143 g en 5 uur 21 minuten. Kies in de slicer het daadwerkelijk geplaatste filament en de bouwplaat.

De [bestel-BOM](../docs/Bestel-BOM-rev1-4.csv) bevat de geprinte clips, inserts, schroeven en elektronica. Voor de behuizing heb je een soldeerbout met M3-insertpunt, een 2,5 mm inbussleutel voor de M3-cilinderschroeven en een 10IP-bit voor de geselecteerde PCB-schroeven nodig. Gebruik hetzelfde bit voor de vier clipschroeven.

1. Print op 100%. De basis ligt met de railzijde op het bed. Het aansluitframe en luik liggen met de zichtzijde op het bed. PETG, 0,2 mm laaghoogte en vier omtrekken zijn een uitgangspunt voor de proefprint. Controleer in de slicer de ondersteuning onder de twee smalle oplegranden en de insertbussen van het frame. De luikspeling is 0,4 mm rondom.
2. Schroef beide DIN-clips in dezelfde richting op de basis. Plaats vier M3-inserts vlak in de hoekpalen van de basis en twee in de bussen van het frame, vanaf de zijde waar het luik op rust. De insertboringen zijn 7 mm diep.
3. Monteer de PCB met de LED-aansluitingen boven en Ethernet rechts. De print rust 7,2 mm boven de binnenbodem. Draai de vier kunststofschroeven licht vast.
4. Laat het aansluitframe over de hoekpalen zakken en bevestig het met vier M3-schroeven. Leg het luik in de uitsparing en bevestig het met de overige twee. Klik de behuizing op de rail en plaats de stekkers. Geef de voedingsbundels trekontlasting in de kast en houd de kabelbocht rechts van de RJ45 vrij.

## CAD en pascontrole

Open [Photobooth-DIN.FCStd](Photobooth-DIN.FCStd) om het huis in FreeCAD te wijzigen. Het werkblad **Maten** bestuurt onder andere de breedte van de J8-opening, de ventilatiesleuven en de insertboringen. Onder **Basis**, **Aansluitframe** en **Deksel** staan de afzonderlijke uitsparingen, bussen, hoekafrondingen en bevestigingsgaten. De [complete assemblage voor 1.4](Photobooth-DIN-met-PCB-rev1-4.FCStd) bevat dezelfde bewerkbare behuizing en de geplaatste PCB als zelfstandige kopie.

Sla je wijzigingen op in het losse behuizingsbestand. Met `export_a1.py` in de FreeCAD-Python-runtime bouw je het A1-project opnieuw vanuit dat opgeslagen bestand. Met `assembly.py` vernieuw je de assemblage. Gebruik `photobooth_case.py` wanneer je de oorspronkelijke ontwerpgeometrie uit de Python-bron wilt genereren.
[Behuizing met gemonteerde en bestekkerde print, DIN-clips en bevestiging](Photobooth-DIN-met-PCB-rev1-4.FCStd) · [Drie geprinte delen](Photobooth-DIN.FCStd) · [Parametrisch model](photobooth_case.py) · [Pascontrole](check_fit.py) · [PCB-bovenaanzicht](../docs/pcb-rev1-4-top.png)

Voer `photobooth_case.py` uit met de Python-runtime van FreeCAD om de assemblage en de drie STL’s te genereren. De generator controleert dat elk onderdeel één geldig volume is, de onderdelen elkaar vrijlaten en de drie STL-meshes gesloten zijn.

Exporteer de PCB uit KiCad als STEP met oorsprong `0x0mm`. Voer daarna `check_fit.py <pad-naar-pcb.step>` uit met dezelfde FreeCAD-runtime. Voor revisie 1.4 zijn 354 volumes uit de PCB-export gecontroleerd. Voor één ongeldige vorm in het Olimex-model is de omhullende doos met 0,01 mm extra per zijde gebruikt. Alle acht stekkerruimtes, vier zekeringtrekrichtingen en de 25 × 25 mm naderingsruimte voor Ethernet zijn vrij van de geprinte delen.

Het aansluitframe heeft aan de binnenzijde van de twee onderste openingen 1,15 mm extra ruimte. Zo passeren J2, J7 en J6 bij het uittrekken met circa 1 mm speling langs die rand. Printrevisies 1.3 en 1.4 delen de basis en het aansluitframe. Het serviceluik van revisie 1.2 past opnieuw. De pascontrole omvat de gemonteerde kabelstekkers, de steekzekeringen en de jumper. J3, J4, J5 en J8 zijn vereenvoudigde maatmodellen van de Weidmüller-aansluitingen. De nominale afstand tussen de kabelstekkers van J4 en J5 is 9,14 mm. Bij recht uittrekken blijft er 6,10 mm tot het aansluitframe. Het kleinste gemeten verschil tussen de nieuwe printdelen en de naastgelegen zekeringhouders is 1,14 mm. De insteekdieptes zijn nominaal. [Modelherkomst](../docs/3d-models.md)

Met `assembly.py <pad-naar-pcb.step>` bouw je de volledige kijkassemblage opnieuw op. Basis, frame, serviceluik, schroeven en print zijn afzonderlijk te verbergen. Voer eerst `din_clip.py` uit om de STL en STEP opnieuw te maken. Met `export_a1.py --clips` maak je de afzonderlijke clipplaat. De controle gebruikt een statisch railprofiel met haakse hoeken. Draadprofiel en veerbeweging zijn buiten beschouwing gelaten.

Een proefprint met de echte stekkers en clips moet nog bevestigen dat de vergrendelingen bereikbaar zijn, de kabels goed buigen en de inserts passen.
