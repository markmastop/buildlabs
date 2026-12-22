# Porsche 911 Targa op sokkel

**[Bekijk het draaibare model](index.html)** · [3MF voor Bambu Studio](print/3mf/porsche-911-targa-op-sokkel-v1.3mf) · [STL in millimeters](print/stl/porsche-911-targa-op-sokkel-v1.stl)

**Printprototype v1.** De open Targa uit 1971, de vaste wielen, het interieur en de sokkel met de tekst ‘911 Targa’ zijn samen één gesloten volume. Print één exemplaar van het gekozen bestand. Er zijn geen assen, chassis, lijm of andere onderdelen nodig.

![Voorbeeld van het printbestand met het opschrift langs de bestuurderskant](porsche-911-targa-op-sokkel-v1.png)

## Maten en herkomst

| Onderdeel | Maat |
| --- | --- |
| Auto van bumper tot bumper | 100 mm |
| Breedte met spiegel | 40,6 mm |
| Wielbasis | 55,8 mm |
| Sokkel met afgeschuinde rand | 112 × 56 × 3,6 mm |
| Totale hoogte vanaf het printbed | 35,17 mm |
| Opschrift boven het vlak | 0,72 mm |

De afmetingen komen uit de [1:10 Targa v7](../porsche-911-targa-1971/index.html). De carrosserie van 406,77 mm is gelijkmatig verkleind tot 100 mm, dus ongeveer 1:40,7 ten opzichte van het ontwerp op ware grootte. De nieuwe miniatuur heeft een eigen versiereeks. De voorruit en de aansluiting onder de carrosserie zijn verstevigd. De deurnaden, koplampranden, vijfspaaksvelgen en koelsleuven hebben extra reliëf. De kleur in de afbeelding is een voorbeeld. Het filament bepaalt de kleur van de print.

## Printen en controleren

1. Open de 3MF of STL op 100% in Bambu Studio. Houd de platte onderkant van de sokkel op de plaat. De 3MF bevat het model in printstand. Kies de printer en het proces in de slicer.
2. Gebruik voor dezelfde proefslice de Bambu Lab P2S met een nozzle van 0,4 mm, Generic PLA en het profiel 0,12 mm High Quality. Kies drie wanden, 15% vulling en geen supports. Het model past ruim op de plaat van 256 × 256 mm.
3. Bekijk de lagen bij de wielkasten, de spiegel en de bovenrand van de voorruit. Controleer na de eerste fysieke print ook de leesbaarheid van de letters en de vlakheid van de voet.

Bambu Studio 02.09.02.65 heeft de 3MF zonder waarschuwingen gesliced. De schatting is 42 g PLA en 3 uur en 16 minuten. De STL en 3MF bevatten dezelfde 125.990 driehoeken. Eén gesloten buitenvlak, correcte normaalrichting en de lengte van de auto zijn digitaal gecontroleerd. De fysieke proefprint staat nog open.

## Bron en bestanden

De [Python-bron](cad/porsche-911-targa-op-sokkel-v1.py) gebruikt de [montageposities](../porsche-911-targa-1971/print/onderdelen.json), de STL-bestanden en de exportfunctie van de bestaande Targa v7. Bewaar beide projectmappen naast elkaar. Het script maakt de twee printbestanden en een lichter [kijkmodel](porsche-911-targa-op-sokkel-v1.js) voor de projectpagina. De browser rekent in centimeters. De PNG is een aparte weergave van de STL.

Gebruik Python 3.11 en installeer in een virtuele omgeving de geteste pakketten. Voer de opdrachten uit vanuit deze projectmap.

```sh
python3.11 -m pip install numpy==2.4.6 scipy==1.17.1 vtk==9.6.2 manifold3d==4.0.0 trimesh==5.2.5 matplotlib==3.11.2
python3.11 cad/porsche-911-targa-op-sokkel-v1.py
python3.11 cad/porsche-911-targa-op-sokkel-v1.py --controle
```

De tweede opdracht bouwt het model opnieuw. De laatste opdracht controleert alleen de twee bestaande printbestanden.
