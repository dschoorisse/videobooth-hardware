# Dunnere diffuser voor de Videopaal met 60 leds

Begin met [de 2,0 mm versie](DL60_2p0mm.3mf). De oorspronkelijke houder heeft een lichtvlak van 4 mm. Bij de proefversies is alleen aan de binnenkant materiaal weggenomen. De zichtzijde blijft vlak. Alle 3MF-bestanden bevatten de complete houder met diffuser als één onderdeel.

![Verschil tussen de oorspronkelijke houder en de dunnere versie](Vergelijking.png)

| Lichtvlak | Vrij tot de led | Wanneer kiezen |
| --- | ---: | --- |
| [1,6 mm](DL60_1p6mm.3mf) | 5,8 mm | Als 2,0 mm nog mooi egaal oogt en je meer licht wilt proberen |
| [2,0 mm](DL60_2p0mm.3mf) | 5,4 mm | Eerste proef |
| [2,4 mm](DL60_2p4mm.3mf) | 5,0 mm | Als afzonderlijke leds of kleurvlekken door de 2,0 mm versie te zien zijn |
| Oorspronkelijke v7 | 3,4 mm | Referentie met dezelfde ledprint |

De flens Ø85 mm, de opstaande rand Ø67 buiten en Ø64 binnen, de bevestigingsgaten en de plaats van de Ø63 mm print blijven gelijk. De twee verhoogde M3-steunen blijven 4 mm hoog met een blinde boring Ø4,1 mm van 3 mm diep. Onder elke insert resteert 1 mm materiaal zoals bij v7. De afstandbussen van 5 mm steunen op deze verhogingen. Meet eventuele uitsteek van de messing inserts mee. De schroeven zijn schematisch weergegeven. Houd voor de schroeflengte rekening met de feitelijke montage van de achterplaat.

## Vergelijken

- Print met de vlakke zichtzijde op het bed. De bestanden bevatten alleen geometrie. Gebruik hetzelfde filament, dezelfde laaghoogte en dezelfde instellingen voor alle proeven. Met 0,20 mm lagen telt het lichtvlak respectievelijk 8, 10 of 12 lagen bij gelijke eerste laaghoogte. Controleer in de slicer dat het lichtvlak volledig gevuld is zonder zichtbaar opvulpatroon.
- Meet bij dezelfde ledprint, stroomcode, kleur, helderheid en afstand. Vergelijk na dezelfde opwarmtijd de luxwaarde op het werkvlak en de gelijkmatigheid van het licht. Controleer ook een foto van de lamp met vaste belichting en zonder uitgebeten wit.
- Let op doorbuigen en vervorming na opwarming. De mechanische controle in het model dekt geen duurproef. In [onderzoek aan 3D-geprint PLA](https://bioresources.cnr.ncsu.edu/wp-content/uploads/2023/01/BioRes_18_1_1545_Wang_Zhou_Design_Applicat_PLA_3D_Printing_Lamp_22210.pdf#page=5) gaf dunner materiaal meer transmissie en minder verstrooiing. Het resultaat met jouw filament en dit ledpatroon moet nog worden gemeten.

## Aanpassen in FreeCAD

Open [het instelbare model](DL60_Diffuser.FCStd). Klap **Lichthouder** en daaronder **Uitsparing** open. Selecteer **Lichtvlak | instelbare dikte** en wijzig in het tabblad Gegevens de eigenschap **Diffuser → Lichtdikte**. De opgeslagen waarde is 2,0 mm. Exporteer na herberekening het bovenste object **Lichthouder | dun lichtvlak**.

De drie geëxporteerde varianten zijn gecontroleerd op een gesloten maas in millimeters, de hoogte onder alle 60 ledcentra en vrije passing van print, schroeven, inserts en afstandbussen. De oorspronkelijke v7 en het inbouwmodel met de 4 mm bodem blijven ongewijzigd.
