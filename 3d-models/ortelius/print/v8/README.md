# Ortelius v8 · achtersteven met RC-doorvoeren

Rompdeel 1 met een doorvoer voor de schroefas, een doorvoer voor de roerkoker
en twee geïntegreerde ribben voor een uitneembare servoplaat. Gebruik deze
set in plaats van `01_romp_1` en `52_servoplaat` uit v5. De set sluit aan op
rompdeel 2, lasstrook 1 en het achterdek uit v5 en gebruikt de aandrijving
uit v6. Alle maten hieronder zijn in millimeters op schaal 1:100.

| Onderdeel | Printmaten | Bambu Studio | Alternatief | CAD in printstand |
| --- | --- | --- | --- | --- |
| Rompdeel 1 v8 | 107 × 172 × 227,5 | [3MF](ortelius-v8-rompdeel-1.3mf) | [STL](ortelius-v8-rompdeel-1.stl) | [STEP](ortelius-v8-rompdeel-1.step) |
| Servoplaat v8 | 62 × 42 × 3,5 | [3MF](ortelius-v8-servoplaat.3mf) | [STL](ortelius-v8-servoplaat.stl) | [STEP](ortelius-v8-servoplaat.step) |

Open elk 3MF-bestand op een eigen plaat. Print op 100% in PETG. Rompdeel 1
staat op het aansluitvlak. Gebruik het [P2S-rompprofiel](../profielen/ortelius-v5-romp-p2s.json)
als startpunt en bekijk in de slicer de steun bij de scheg, beide gaten en
de servoribben. De servoplaat ligt vlak op het bed. De 3MF-bestanden bevatten
de geometrie en de plaatsing op het bed.

## Montage

1. **Schroefas.** De geprinte zitting van Ø12,2 volgt de v6-aslijn van 5,88°.
   Pas de messing doorvoerbus van Ø12 × 12,5 met de Raboesch 301-24
   stevenbuis van Ø6. De bus vraagt aan de schroefzijde ruimte voor naaf en
   borgmoer. Zie de [v6-aandrijving](../../cad/aandrijving/README.md) voor
   boring, verzinking en uitlijnmal. Pas de hele aandrijving droog voordat
   je verlijmt. De Krick MAX Power 600 staat op de verstelbare v6-steun in
   rompdeel 2.
2. **Roer.** De verticale boring van Ø5,4 zit 23 mm vóór de spiegel op de
   hartlijn. Lijm de messing roerkoker (Ø5 buiten, Ø4,1 binnen) waterdicht
   in de kraag. Pas de lengte zo dat de koker boven de waterlijn uitkomt en
   de Ø4 roeras en hevel vrij bewegen. Houd de binnenkant van de koker lijmvrij.
3. **Servo.** De plaat heeft een opening van 42 × 21,5 voor het huis van de
   Robbe S0150 MG. Leg de servo in de plaat, teken de werkelijke gaten in de
   montageoren af en boor de **losse** plaat op maat. Zet de plaat via de
   twee Ø3,4 gaten met M3 vast op de ribben. De ribben hebben blinde
   Ø2,6 × 8 voorgaten. Tap ze op M3 en gebruik schroeven die maximaal 7 mm
   onder de plaat uitsteken, bijvoorbeeld M3 × 10 zonder ring.
4. Pas de stuurstang en draai de schroef met de hand tijdens de volledige
   roeruitslag. Controleer met het achterdek en serviceluik op hun plaats
   of je bij de servo en armborgingen kunt. Test de doorvoeren op lekkage
   vóór de accu aan boord gaat.

## Maatbronnen en controle

De aansluiting en rompgeometrie komen uit de v5-STEP. De aslijn en
busmaat volgen het [v6-pasmodel](../../cad/aandrijving/maten.json). De roerkoker
volgt de [onderdelenlijst](../../ONDERDELEN.md). De plaatopening is gebaseerd
op de huisafmetingen in de [Robbe-productgegevens](https://www.robbe.com/de/RC-Elektronik/Servos-Zubehoer/Servos-Digital-High-Voltage/Robbe-Modellsport-ROVOR-SERVO-FS-0150-MG-BB-HV/S0150)
en de [Robbe-catalogus](https://www.robbe.com/media/04/00/f2/1588087430/9775357_DE_Robbe_Katalog_2020.pdf).

Digitaal gecontroleerd zijn de naad, as- en roerkokerdoorvoer, vrije
ruimte rond het servohuis, en de verticale uitneemruimte via het serviceluik.
Beide STEP-bestanden zijn heringelezen en de printmeshes vormen gesloten
volumes. Beide 3MF-bestanden zijn met Bambu Studio voor de P2S en PETG
geproefsliced. Voor rompdeel 1 is de schatting circa 14 uur 35 minuten en
452 g, inclusief steunmateriaal. Passing met werkelijk beslag, volledige
roeruitslag en lekdichtheid moeten nog fysiek worden getest.

Regenereer de bestanden met `python cad/achtersteven.py` vanuit de projectmap
in de [CadQuery-omgeving](../../cad/README.md#opnieuw-genereren).
