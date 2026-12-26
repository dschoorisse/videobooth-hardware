# DVS Projects · Lichtvingers 1.1 SMD

De print bevat 98 SK9822-leds in tien kolommen en twee haakse [Molex 43650-0412](https://www.molex.com/en-us/products/part-detail/0436500412). Alle 204 componenten worden aan de bovenzijde gemonteerd. Het JLCPCB-concept heet **Lichtvingers-SMD-11**. De oude Y9 en DNP-set horen bij de vorige print.

[KiCad-project](lichtvingers_smd.kicad_pro) · [Schema in drie bladen](controle/Lichtvingers-SMD.pdf) · [Mechanische controle met vereenvoudigde connectoren](controle/Lichtvingers-SMD-passing.step)

![Bovenzijde met J1 links en J2 rechts](controle/Lichtvingers-SMD.png)

## Bestanden voor JLCPCB

Gebruik deze drie bestanden samen. De gerber-zip bevat acht productielagen en twee boorbestanden. Het ontwerp heeft geen componenten of pastalaag op de achterzijde.

| Bestand | Gebruik |
| --- | --- |
| [Lichtvingers-SMD-11.zip](JLCPCB/Lichtvingers-SMD-11.zip) | Printcontour, koper, maskers, opdruk, soldeerpasta en boringen |
| [Lichtvingers-SMD-11-BOM.csv](JLCPCB/Lichtvingers-SMD-11-BOM.csv) | Vijf onderdelenregels |
| [Lichtvingers-SMD-11-CPL.csv](JLCPCB/Lichtvingers-SMD-11-CPL.csv) | 204 plaatsingen, inclusief de correcties voor JLCPCB |

| Onderdeel | Code | Per print | Inkoop voor twee printen incl. extra stuks |
| --- | --- | ---: | ---: |
| D1–D98 · SK9822 | C2829089 | 98 | 196 |
| J1, J2 · Micro-Fit 3.0, haaks, vertind | [C563847](https://jlcpcb.com/partdetail/MOLEX-436500412/C563847) | 2 | 4 |
| C1–C98 · 100 nF, X7R 0603 | C14663 | 98 | 211 |
| C99, C100 · 47 µF, 10 V 1210 | C2932478 | 2 | 6 |
| R1–R4 · 68 Ω 0603 | C27592 | 4 | 20 |

## Controle vóór vrijgave

1. Kies vijf groene printen van 1,6 mm met twee koperlagen, 1 oz, witte opdruk, afgedekte via’s, loodvrije HASL en elektrische test. Kies **Standard PCBA** op twee printen, **Top Side**. De kale print meet 168 × 99 mm. JLCPCB voegt twee tijdelijke productieranden van 5 mm toe. Laat de fabrikant controleren dat de stekkermonden bij het verwijderen van de randen vrij blijven.
2. Vink alle vijf regels aan. Na opnieuw uploaden liet JLCPCB C2829089 aanvankelijk op nul staan. Controleer expliciet 196 leds en vier connectoren. Het heropende concept toonde de vijf juiste selecties zonder voorraadwaarschuwingen op 13 december 2026.
3. Behoud **Bake Components** voor de SK9822, **Confirm Parts Placement** op **Yes** en **Do not confirm automatically** aangevinkt. Bekijk na een eventuele bestelling de daadwerkelijke productieplaatsing in de orderhistorie. De online preview is voorlopig.
4. Houd J1 IN linksonder en J2 OUT rechtsonder. De fysieke afschuining van de SK9822 markeert pin 1 (SDI). Bij oneven nummers zoals D1 wijst die naar rechtsonder, bij even nummers zoals D2 en D98 naar linksboven. Zie [OPSCO, pagina 3](https://atta.szlcsc.com/upload/public/pdf/source/20210707/C2829089_00575F71B48730257B3D93D822BB4CA9.pdf#page=3) en de [uitleg van JLCPCB over de stip](https://jlcpcb.com/help/article/pcb-assembly-faqs-part-2).
5. Beide stekkeropeningen wijzen naar de onderrand. Pin 1 ligt rechts op de +5V-pad. Alle vier de contacten en beide metalen ankers moeten op hun eigen pads liggen. Dit is voor beide connectoren uitvergroot gecontroleerd in de JLCPCB-preview.

Bij een nieuwe export uit KiCad moeten de specifieke [plaatsingscorrecties](controle/Controle.md) opnieuw worden toegepast en visueel worden geverifieerd. De CSV in deze map bevat ze al.

## Voeding en doorlus

| Pin | J1 IN | J2 OUT |
| --- | --- | --- |
| 1 | +5 V | +5 V |
| 2 | DATA IN | DATA OUT |
| 3 | CLK IN | CLK OUT |
| 4 | GND | GND |

Voed de twee lichtvingerprinten elk met een eigen voedingspaar vanaf dezelfde 5V-bron. Gebruik bij die opzet pinnen 2, 3 en 4 voor de doorlus. Pin 1 is op beide aansluitingen elektrisch verbonden. Laat de +5V-ader weg in de doorluskabel tussen twee apart gevoede printen. Voorkom dat de belasting van twee volledig witte matrices door één ingang loopt.

Het bestaande schema rekent met circa 5,1 A per print bij wit. Dat is een rekenpunt van 25,5 W elektrisch per print. Controleer de kabel, krimpcontacten en stroom bij de gekozen helderheid. De [Molex-belastingstabel, pagina 7](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/productspecificationpdf/436/43650/PS-43650-001.pdf#page=7) is afhankelijk van de aderdikte, omgevingstemperatuur en bezetting. Geef bij deze belasting de voorkeur aan passende 18 AWG-voedingsaders met daarvoor geschikte contacten. Zorg voor trekontlasting aan de kabel.

Test eerst met een stroombegrensde voeding en lage helderheid. Verifieer D1, D98, de kleuren en de doorlus. Meet daarna de spanning aan de ingang en bij de verst gelegen leds, de stroom en de temperatuur van connector en print bij oplopende helderheid in de uiteindelijke montage. De maximale continue helderheid moet nog op een prototype worden bepaald.

## Prijsindicatie

Op 13 december 2026 toonde JLCPCB €78,03 voor vijf printen met twee volledige assemblages, inclusief €0,42 voor de plaatsingscontrole. Drogen kwam apart op €7,35. Samen circa **€85,38** vóór btw, verzending en eventuele kortingsbonnen. De vier Micro-Fits zijn inbegrepen. Prijs en voorraad zijn momentopnamen. Er is niets besteld.
