# De Gouden Strik

**[Bekijk de kerstbeker in 3D](index.html)** · [3MF voor Bambu Studio](print/3mf/gouden-strik-v1.3mf) · [STL in millimeters](print/stl/gouden-strik-v1.stl)

**Printprototype v1, schaal 1:1.** De prijs voor de best geklede persoon aan het kerstdiner. De open beker draagt een smoking met een vlinderdas, drie knopen en een pochet. Een rendiergewei vormt de oren. Op de rug staat een sneeuwster. De voet draagt de tekst ‘BEST GEKLEED’ en ‘KERST’, zonder jaartal.

| [Eén kleur](gouden-strik-v1-goud.webp) | [Schildervoorbeeld](gouden-strik-v1-kleur.webp) |
| --- | --- |
| ![Digitale weergave van de beker in goud](gouden-strik-v1-goud.webp) | ![Digitale weergave met groene smoking en donkere voet](gouden-strik-v1-kleur.webp) |

## Printen

1. Open de 3MF **of** de STL op 100%. Beide bestanden bevatten dezelfde beker in één stuk. De 3MF bevat de geometrie in printstand. Kies het printerprofiel en het filament in Bambu Studio.
2. Zet de platte onderkant van de voet op het bed, met het gewei omhoog. Gebruik voor dezelfde proefslice de Bambu Lab P2S, nozzle van 0,4 mm, Generic PLA en het profiel 0,20 mm Standard. Stel drie wanden en 10% vulling in. Zet supports uit.
3. Print één exemplaar. Er zijn geen losse onderdelen, lijm of kleurwissels nodig. Voor het schildervoorbeeld kun je goudkleurig PLA gebruiken. Houd het gewei, de strik en het reliëf op de voet goud. Schilder de jas groen, het overhemd wit, de voet bijna zwart en het pochet en de sierbanden rood.

## Maten en herkomst

De gewenste hoogte van ongeveer 20 cm komt uit de ontwerpvraag. Alle overige maten zijn eigen ontwerpkeuzes. Het kijkmodel rekent in centimeters, de CAD-bron en de printbestanden in millimeters.

| Onderdeel | Ontwerpmaat |
| --- | --- |
| Hoogte tot de punten van het gewei | 200 mm |
| Breedte over het gewei | 202,7 mm |
| Diepte inclusief strik | 111,5 mm |
| Voet | 110 × 84 mm |
| Kelk tot aan de bovenrand, gemeten vanaf het bed | 179 mm |
| Buitendiameter bovenrand | 107 mm |
| Opschrift boven het voorvlak | 0,95 mm |

De takken groeien vanuit de kelk schuin omhoog. De letters, de strik en de revers lopen aan de onderkant schuin uit. Het model past in de printruimte van 256 × 256 × 256 mm van de P2S.

## Controles en eerste print

Bambu Studio 02.09.02.65 heeft de 3MF zonder waarschuwingen geslicet. De schatting is **210 g PLA en 6 uur en 33 minuten**. Een tweede proefslice met automatische boomondersteuning bij 25° leverde geen supportmateriaal op. De STL en 3MF bevatten elk dezelfde 73.242 driehoeken in één gesloten volume. Alle 1.000 lagen zijn digitaal gecontroleerd bij 0,20 mm laaghoogte. Vanaf de tweede laag overlapt elk deel de laag eronder.

De fysieke proefprint staat nog open. Controleer bij de eerste print of de voet vlak blijft, de letters leesbaar zijn en de vertakkingen van het gewei netjes uitkomen.

## Bron en bestanden

De [Python-bron](cad/gouden-strik-v1.py) bouwt de twee printbestanden en de [geometrie voor de kijker](gouden-strik-v1.js). De [projectpagina](index.html) en de homepagekaart gebruiken hetzelfde kijkmodel. De twee afbeeldingen hierboven zijn afzonderlijke renders van de geometrie. De kleuren dienen als voorbeeld.

De generator gebruikt de bestaande [exportfunctie voor STL en 3MF](../porsche-911-targa-1971/cad/printbouw/bestanden.py) uit deze repository. Voer vanuit de projectmap met Python 3.11 in een virtuele omgeving de volgende opdrachten uit.

```sh
python3.11 -m pip install numpy==2.4.6 scipy==1.17.1 manifold3d==4.0.0 trimesh==5.2.5 matplotlib==3.11.2
python3.11 cad/gouden-strik-v1.py
python3.11 cad/gouden-strik-v1.py --controle
```

De tweede opdracht bouwt en controleert het model. De laatste opdracht controleert alleen de bestaande printbestanden.
