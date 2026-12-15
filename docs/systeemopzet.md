# Systeemopzet van de videobooth

De **Intel NUC7i3BNK met MemoryMachine** verzorgt de bediening, opnamen en afdrukken. De **ESP32 PhotoboothHub** bedient de verlichting, leest de drukknop uit en kan de cameravoeding kort onderbreken. De **UniFi UMR** verzorgt het lokale netwerk en de 4G-verbinding.

[Open het bewerkbare draw.io-bestand](schema/videobooth.drawio) · [Signalen](#signalen) · [Netwerk en pc](#netwerk-en-pc) · [Aansluitingen](#aansluitingen) · [Voeding](#voeding) · [Zekeringen](#zekeringen)

![Systeemoverzicht van kiosk-pc, touchscreen, Canon EOS R50, DNP DS620, UniFi UMR, PhotoboothHub, drukknop en verlichting](schema/01-systeem.svg)

**De aansluitnummers gelden voor PhotoboothHub 1.5 vanaf productieversie Y16. De actuele versie is Y18.** J2 voedt het einde van de frontstrip en J8 is de drukknop. Op de eerdere Y15-opdruk waren die nummers verwisseld. De kastfoto’s tonen een oudere hub en dienen hier als referentie voor de voedingen.

| Apparaat | Verbinding met de Intel NUC | Verbinding met de hub |
|---|---|---|
| [iiyama ProLite TF1615MC-B1](https://iiyama.com/gb_en/products/prolite-tf1615mc-b1/) | Beeld naar het scherm en aanrakingen via USB terug naar de pc | Geen |
| [Canon EOS R50](https://cam.start.canon/en/C011/manual/html/UG-11_Reference_0090.html) | USB-C aan de camera voor bediening, livebeeld en opnamen | J7 onderbreekt de cameravoeding van de Eltako bij een reset |
| [DNP DS620](https://dnpphoto.eu/wp-content/uploads/2025/08/DP-DS620_820_UsersManual_Ver.2.10_En-2.pdf#page=29) | DNP Hot Folder Print verstuurt de afdruk via USB naar de printer (USB-B) | J4 stuurt alleen de ledstrip bij de printer aan |
| Frontstrip en onderlicht | De pc kiest via MQTT de lichtscène | J3 en J2 horen bij de frontstrip, J5 bij het onderlicht |
| DMX-verlichting | De pc verstuurt kanaalwaarden via MQTT | J6 voert het DMX-signaal naar de verlichting |
| Drukknop | De pc ontvangt de knopstatus via MQTT | J8 leest het drukcontact uit |

## Signalen

MemoryMachine en de hub wisselen opdrachten en statusberichten uit via een MQTT-broker. Lees elk van de drie voorbeelden van boven naar beneden.

![Berichten tussen pc, broker, hub en apparaten bij een afdruk, camerareset en druk op de knop](schema/02-signalen.svg)

Voor de huidige configuratie van `videopaal1` beginnen de opdrachtkanalen met `photobooth/videopaal1/hub/`.

| MQTT-pad na het voorvoegsel | Opdracht van de pc | Gevolg in de booth |
|---|---|---|
| `front/command` | Kleur, helderheid en eventueel animatie | De frontstrip verandert van lichtscène |
| `printer/command` | `STANDBY`, `PRINTING`, `FINISHED` of `OFF` | De printerstrip geeft de afdrukstatus weer |
| `downlight/command` | Kleur, helderheid en overgangstijd | Het onderlicht verandert |
| `dmx/command` | Waarden voor kanaal 1 t/m 6 | De hub verstuurt DMX naar de aangesloten verlichting |
| `camera/command` | `RESET` | De cameravoeding wordt 3 seconden onderbroken |

De **drukknop** stuurt een signaal van de hub naar de pc. Na 2 seconden ingedrukt houden meldt de hub `ON`. Bij loslaten meldt hij `OFF`. MemoryMachine kan de pc laten afsluiten als het ingestelde knopkanaal overeenkomt. De knop onderbreekt de voeding van de booth niet.

## Netwerk en pc

![De 4G-sim in de UMR verzorgt internet, twee LAN-poorten verbinden de NUC en hub. Onderin staan de pc-kabels.](schema/03-netwerk.svg)

Beide Ethernetpoorten van de **UniFi UMR** staan in LAN-modus. Eén kabel gaat naar de Intel NUC, de andere naar de ESP32. De UMR is de DHCP-server en reserveert voor elk apparaat een eigen IP-adres. De internetverbinding loopt via de 4G-simkaart.

| Onderdeel | Vastgelegd | Nog te bevestigen |
|---|---|---|
| Intel NUC7i3BNK | Kiosk-pc op de Phoenix-voeding van 12 V, met DHCP-reservering | Gereserveerd IP-adres |
| ESP32 | Bedraad en met DHCP-reservering. ESPHome gebruikt `192.168.105.110` als verbindingsadres. | Komt dit overeen met de reservering in de UMR? |
| MQTT-broker | De hub maakt verbinding met `192.168.105.100:1883`. | Op welk apparaat draait de broker? |

De [hubconfiguratie](../ESP32-PhotoboothHub/PhotoboothHub.yaml) vermeldt het brokeradres en het adres dat [ESPHome gebruikt om verbinding te maken](https://esphome.io/components/ethernet/). De DHCP-reserveringen staan in de UMR.

**Poorten voor de NUC.** De opzet vraagt om één Ethernetverbinding, drie USB-verbindingen (touch, camera en printer) en een beeldverbinding. Het iiyama-scherm biedt onder meer HDMI en DisplayPort. Welke beeldkabel in de booth zit, is nog niet vastgelegd.

## Aansluitingen

![Aansluitschema van de externe kabels op de PhotoboothHub, met twee kabels naar één frontstrip](schema/04-aansluitingen.svg)

De tekening groepeert de kabels per functie. De tabel volgt de **pinnummers op de hub**. Kijk van boven op de print met Ethernet rechts. J2 tot en met J5 zitten bovenaan van links naar rechts. J6, J7 en J8 zitten onderaan van rechts naar links, met pin 1 rechts.

| Poort | Kabel naar | Pin 1 | Pin 2 | Pin 3 | Pin 4 |
|---|---|---|---|---|---|
| J1 | Geregelde 5V-voeding | GND | +5 V in | — | — |
| J2 | Einde frontstrip | GND | +5 V | — | — |
| J3 | Begin frontstrip | +5 V | GND | DATA | CLK |
| J4 | Printerstrip | +5 V | GND | DATA | CLK |
| J5 | Onderlicht | +5 V | GND | DATA | CLK |
| J6 | DMX-ontvanger | DMX-GND | D− | D+ | — |
| J7 | Schakelcontact cameravoeding | NC | COM | — | — |
| J8 | Potentiaalvrije drukknop | BTN | GND | — | — |

**J3 en J2 voeden samen één frontstrip.** De volgorde van plus en massa verschilt. J2 is een uitgang van de hub. Alleen J3 voert data en klok naar het begin van de strip.

**J2, J7 en J8 hebben dezelfde stekkervorm.** Markeer beide uiteinden van deze kabels. J8 is voor een drukcontact zonder externe spanning. J7 levert zelf geen spanning. Het contact tussen COM en NC is in rust gesloten.

## Voeding

De netvoeding heeft vier aftakkingen. De DNP DS620 krijgt rechtstreeks netspanning. De andere drie takken gaan naar de Eltako en de twee Phoenix Contact-voedingen. De stippellijnen markeren verbindingen of voedingsbronnen die nog in de kast moeten worden bevestigd.

![Netvoeding met vier takken naar DNP DS620, Eltako, Phoenix Contact 5 V en Phoenix Contact 12 V. De NUC zit op 12 V. Voor het scherm en de UMR moet de voedingsbron nog worden gecontroleerd.](schema/05-voeding.svg)

### Voedingen in de kast

| Bron | Aangesloten apparatuur | Aandachtspunt |
|---|---|---|
| Netvoeding | DNP DS620 en de drie voedingen hieronder | De printerstrip krijgt apart voeding via J4. |
| Eltako | Canon EOS R50 via het schakelcontact COM–NC van J7 | Het kastlabel vermeldt `PSU 7.2VDC`. Op de keuzeschakelaar staat onder meer 7,5 V. De werkelijke uitgangsspanning is nog onbekend. |
| [Phoenix Contact UNO POWER 2904375](https://www.phoenixcontact.com/en-pc/products/power-supply-unit-uno-ps-1ac-5dc-40w-2904375) · 5 V DC, 8 A, 40 W | PhotoboothHub 1.5 via J1, met frontstrip, printerstrip en onderlicht | De huidige voeding blijft in het schema. **40 W is onvoldoende voor alle leds op vol wit.** |
| [Phoenix Contact UNO POWER 2902999](https://www.phoenixcontact.com/en-ca/products/power-supply-uno-ps1ac12dc-55w-2902999) · 12 V DC, 4,6 A, 55 W | Intel NUC7i3BNK | **55 W ligt 10 W onder de vermogensgrens van de NUC.** De aansluiting van het scherm op deze voeding is nog onzeker. |

De [Eltako SNT12U](https://www.eltako.com/fileadmin/downloads/en/_datasheets/Datasheet_SNT12U_3%2C3-12V%20DC-1A.pdf) heeft een stand voor 7,5 V. Het precieze model in de kast is nog te controleren.

### Verbruik van de NUC en het scherm

| Apparaat | Ingang | Vermogen bij gebruik |
|---|---|---|
| [Intel NUC7i3BNK](https://www.intel.com/content/dam/support/us/en/documents/mini-pcs/nuc-kits/NUC7i3BN_TechProdSpec.pdf#page=52) | 12–19 V DC, in deze kast 12 V | Met actieve vermogensregeling houdt de NUC het systeemverbruik onder 65 W. Die grens komt bij 12 V overeen met 5,42 A. De werkelijke piek hangt af van de configuratie en belasting. |
| [iiyama ProLite TF1615MC-B1](https://iiyama.com/f/7c1e8412743b6fff615210887dd5e900_tf10-15-22-2415mc-b2-a-b-1215mc-b1a-1615mc-b1-usermanual-n-revk.pdf#page=30) | 12 V DC, 1,5 A | **18 W typisch**. De handleiding specificeert geen afzonderlijk maximum tijdens actief gebruik. |

**Als het scherm dezelfde 12V-voeding gebruikt**, blijft bij typisch schermverbruik 55 − 18 = **37 W** (circa 3,08 A) over voor de NUC en eventuele andere verbruikers. De rekenwaarde voor de NUC op de grens van 65 W plus het scherm op 18 W is 83 W. Dat ligt 28 W boven het vermogen van de Phoenix, nog zonder router. De werkelijke gelijktijdige piek is niet gemeten.

### Voeding van de UniFi UMR

De router krijgt voeding van Phoenix Contact via de **4-polige ATX-ingang**. De 12V-voeding is de vermoedelijke bron. Voor de standaard **UMR** specificeert [Ubiquiti](https://help.ui.com/hc/en-us/articles/42244363830167-Connecting-4-pin-DC-Power-to-UniFi-devices) **9 V DC bij 1 A**. Het bereik van 9–30 V DC geldt binnen de UMR-serie voor de UMR-Ultra en UMR-Industrial.

**Sluit de standaard UMR niet rechtstreeks op 12 V aan.** Controleer de modelcode, de gebruikte Phoenix-uitgang en of er een omzetter naar 9 V tussen zit. Daarom staat de router apart in het schema en is hij niet meegerekend in de belasting van de 12V-voeding.

### Belasting bij vol wit

Het [ontwerp van de hub](../ESP32-PhotoboothHub-PCB/README.md) rekent met **50 mA per pixel**. Dit zijn berekende waarden. De werkelijke stroom van de gemonteerde strips is nog te meten.

| Verbruiker | Pixels | Ledstroom bij 5 V | Vermogen |
|---|---:|---:|---:|
| Frontstrip, J3 en J2 samen | 266 | 13,30 A | 66,5 W |
| Printerstrip, J4 | 38 | 1,90 A | 9,5 W |
| Onderlicht, J5 | 30 | 1,50 A | 7,5 W |
| **Ledstrips samen** | **334** | **16,70 A** | **83,5 W** |

## Zekeringen

![Koppeling tussen de externe voedingsaansluitingen van de hub, de zekeringwaarden van het ontwerp en de gevolgen bij uitval](schema/06-zekeringen.svg)

De zekeringwaarden van **revisie 1.5 (Y18)** zijn ontwerpwaarden voor de aansluitingen op de hub. De externe beveiligingen van de kast zijn nog onbekend.

- **F2 geldt voor de twee frontkabels samen.** De verdeling over J3 en J2 kan ongelijk zijn.
- **F3 hoort bij de printerstrip.** De DNP DS620 zelf heeft een eigen netaansluiting.
- **J7 schakelt de cameravoeding.** De Eltako voedt de camera onafhankelijk van de 5V-voeding van de hub.

### Nog vast te leggen in de kast

| Onderdeel | Ontbrekende gegevens |
|---|---|
| Netingang en groepen | Hoofdbeveiliging, verdeling en externe zekeringen per groep met plaats, type en waarde |
| 5 V | Gelijktijdige stroom van de hub en alle strips bij de ingestelde maximale helderheid |
| 12 V | Voedingsbron van het scherm, vermogensregeling van de NUC en gemeten piekbelasting van de gedeelde voeding |
| UniFi UMR | Exacte variant, Phoenix-uitgang, eventuele omzetter en spanning op de ATX-ingang |
| Eltako | Type, gemeten uitgangsspanning en gebruikte camera-adapter |
| DMX-armaturen | Voedingsbron en aansluiting |

## Bronnen en onderhoud

- De [hubconfiguratie](../ESP32-PhotoboothHub/PhotoboothHub.yaml) legt de MQTT-opdrachten, wachttijden en aantallen leds vast.
- De [aansluitgegevens van de hub](../ESP32-PhotoboothHub-PCB/README.md) en het [bovenaanzicht van de print](../ESP32-PhotoboothHub-PCB/docs/pcb-rev1-5-top.png) horen bij revisie 1.5.
- De rolverdeling tussen pc, camera en printer volgt `docs/hardware.md`, `docs/lighting.md` en `docs/mqtt-spec.md` uit het MemoryMachine-project.

Bewerk de tabbladen in [videobooth.drawio](schema/videobooth.drawio). Exporteer elk gewijzigd tabblad als SVG met dezelfde bestandsnaam in de map `schema`. De afbeeldingen hierboven gebruiken relatieve paden en werken ook lokaal.
