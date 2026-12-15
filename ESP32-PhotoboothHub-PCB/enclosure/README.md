# DIN-behuizing voor PhotoboothHub 2.0

Open [de complete montage](Photobooth-DIN-met-PCB-rev1-5.FCStd) voor de oriëntatie. De [parametrische behuizing](Photobooth-DIN.FCStd) en [Bambu A1-printset](Photobooth-DIN-A1.3mf) horen bij de uitgelijnde bovenste rij van Y17 en Y18. De basis, het deksel en de [twee losse DIN-clips](DIN-clips-A1.3mf) zijn ongewijzigd. Als deze al geprint zijn, volstaat plaat 2 met het nieuwe frame. Een oud frame voor de verspringende rij belemmert de bovenste stekkers.

[Pasrapport](Pascontrole-PhotoboothHub-1-5.pdf) · [Meetwaarden](../docs/validation/rev1-5-freecad.txt) · [Aansluitingen en stuklijst](../README.md)

**Kies het frame bij de stekkers.** De bestanden in deze map horen bij SL/BLT. Voor SL/BLZP is er een [aparte printset met ruimer frame, stuklijst en FreeCAD-montage](BLZP/README.md). De basis, het luik en de twee DIN-clips blijven hetzelfde.

## Vrije ruimte voor SL/BLT

De acht stekkers hebben in FreeCAD een vrije verticale uittrekweg. Bij de bovenste rij staan alle schroeven op dezelfde hoogte. De BLT-stekkers vallen elk tussen Y = 12,55 en 24,75 mm. Tussen opeenvolgende stekkers van J2 t/m J5 zit steeds 9,16 mm. Tussen J1 en J2 resteert 4,58 mm en tussen J1 en J3 8,86 mm.

De afstand van J3, J4 en J5 tot de bijbehorende zekeringhouder is telkens 14,19 mm. Tot de gereserveerde serviceruimte is dat 13,45 mm. De kleinste afstand tot een zekeringhouder zit bij J1 en F1 met 2,91 mm. Trek de stekkers spanningsloos uit voor onderhoud. Controleer de passing met de werkelijke bedrading en gereedschappen.

De bovenkant van de zwarte BVZ-stekker komt ongeveer 54 mm boven de print en 23 mm boven het deksel. Reken in de kast ook ruimte voor de aders en gereedschap. Monteer de bekabeling spanningsloos buiten de behuizing en controleer de trekontlasting. Stekkers met aangebrachte aders zijn niet in het model opgenomen.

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

Gebruik de aparte [3MF voor twee clips](DIN-clips-A1.3mf) of print de [STL](DIN-clip.stl) tweemaal. Begin met één proefclip. De vlakke zijkant ligt op het bed zodat de veer in het laagvlak buigt. Print op 100%, 13 mm hoog, met PETG, 0,4 mm nozzle, lagen van 0,20 mm, vier wanden en 40% vulling, zonder support of brim. De A1-testslice voor het paar komt uit op 12,7 g en 37 minuten. [STEP](DIN-clip.step) · [FreeCAD-bron](din_clip.py) · [Pascontrole](Pascontrole-PhotoboothHub-1-5.pdf)

1. Houd de vaste haken aan de bovenzijde bij de LED-aansluitingen. De ronde trekogen wijzen naar de DMX-zijde. Steek vooraf een dun koord door elk oog en laat de lus bereikbaar onder de kast.
2. Schroef de clips van binnenuit licht vast met twee 3 × 8 mm kunststofschroeven per clip. De gaten van Ø3,8 mm staan 30 mm uit elkaar, de twee clips 46 mm. Door de bodem van 2,8 mm blijft 5,2 mm inschroeflengte over in de Ø2,5 mm boringen van 6,6 mm diep.
3. Pas de lege basis eerst op je eigen rail. Haak boven in, kantel onder naar de rail en laat beide veren terugklikken. Ondersteun de kast bij het losmaken, trek de lussen voorzichtig omlaag en kantel de onderkant naar voren.
4. Controleer of beide haken ook na herhaald klikken volledig terugkeren en de kast met bedrading onder belasting vasthouden. De nominale CAD-passing geeft 1,85 mm overlap boven en 1,60 mm onder, 0,40 mm speling op de lipdikte en 2,20 mm vrije ruimte tot de montageplaat. Achter de basis komt 25,5 mm erbij tot de montageplaat, reserveer ook ruimte voor J1 en de kabelbocht. Veerkracht, kruip bij warmte en werkelijke railvorm vragen een proefprint. [Referentierail](https://datasheet.weidmueller.com/pdf/en/8410510000/scope/2/)

## Print en montage

Open het [3MF-project voor de Bambu Lab A1](Photobooth-DIN-A1.3mf) als project in Bambu Studio. Plaat 1 bevat de basis en het deksel. Plaat 2 bevat het aansluitframe. Het profiel gebruikt een 0,4 mm nozzle, Generic PETG, Textured PEI Plate, 0,20 mm lagen, vier wanden en automatische ondersteuning. Controleer de printtijd en het verbruik in de slicer voor dit aangepaste frame. Kies in de slicer het daadwerkelijk geplaatste filament en de bouwplaat.

De [bestel-BOM](../docs/Bestel-BOM-rev2-0.csv) bevat de geprinte clips, inserts, schroeven en elektronica. Voor de behuizing heb je een soldeerbout met M3-insertpunt, een 2,5 mm inbussleutel voor de M3-cilinderschroeven en een 10IP-bit voor de geselecteerde PCB-schroeven nodig. Gebruik hetzelfde bit voor de vier clipschroeven.

1. Print op 100%. De basis ligt met de railzijde op het bed. Het aansluitframe en luik liggen met de zichtzijde op het bed. PETG, 0,2 mm laaghoogte en vier omtrekken zijn een uitgangspunt voor de proefprint. Controleer in de slicer de ondersteuning onder de twee smalle oplegranden en de insertbussen van het frame. De luikspeling is 0,4 mm rondom.
2. Schroef beide DIN-clips in dezelfde richting op de basis. Plaats vier M3-inserts vlak in de hoekpalen van de basis en twee in de bussen van het frame, vanaf de zijde waar het luik op rust. De insertboringen zijn 7 mm diep.
3. Monteer de PCB met de LED-aansluitingen boven en Ethernet rechts. De print rust 7,2 mm boven de binnenbodem. Draai de vier kunststofschroeven licht vast.
4. Laat het aansluitframe over de hoekpalen zakken en bevestig het met vier M3-schroeven. Leg het luik in de uitsparing en bevestig het met de overige twee. Klik de behuizing op de rail en plaats de stekkers. Geef de voedingsbundels trekontlasting in de kast en houd de kabelbocht rechts van de RJ45 vrij.

## Controle herhalen

1. Exporteer in KiCad de print met onderdelen naar STEP, met de gebruikersoorsprong op 0 × 0 mm en modelvervanging aan. Houd de externe SOLID-modellen bij de KiCad-map.
2. Gebruik de Python-omgeving van FreeCAD. Voer `check_fit.py pad-naar-print.step` en daarna `assembly.py pad-naar-print.step` uit vanuit deze map. De eerste opdracht toetst behuizing, clips, toegangsruimten en de oriëntatie van de stekkers. De tweede schrijft de gemonteerde FCStd.
3. Gebruik de controlematen voor de behuizing en de uittrekbeweging. De fabrikantmodellen van stekkers vereenvoudigen de binnenkant van de contacten. De interne passing van pinnen en contactveren is hier niet mee te beoordelen. Voor J1 is het paar gekozen uit de [compatibiliteitslijst van Weidmüller](https://eshop.weidmueller.com/en/sv-7-62hp02180g-3-5sn-bk-bx/p/1930600000/relations/fully_pluggable_of). De oranje SL-printdelen zijn maatmodellen uit [de generator](../tools/weidmuller_models.py). Alle kabelstekkers en J1 gebruiken STEP-bestanden van Weidmüller.
4. Houd rekening met de werkelijke printtoleranties, vervorming van de behuizing en buigstraal van de kabels. Pas de twee clips eerst op de gebruikte TH35-rail. De digitale controle zegt niets over levensduur, klemkracht of temperatuurvastheid.
