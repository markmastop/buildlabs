# Dubbele SSD-houder voor de Jonsbo N2

[Open het draaibare model](index.html) · [Download de STL van v2](houder-v2.stl)

**Printprototype v2, schaal 1:1.** Twee 2,5-inch SSD’s boven elkaar op de enkele SSD-montageplek van de Jonsbo N2. Digitaal gecontroleerd en zonder supports geslicet. De eerste print en montage staan nog open.

## Bron en maatvoering

Het uitgangspunt is [Jonsbo N2 Dual SSD Holder van Chillkroetchen op Printables](https://www.printables.com/model/927259-jonsbo-n2-dual-ssd-holder), volgens het meegeleverde modelblad publiek domein. De [oorspronkelijke STL](../jonsbo-n2-dual-ssd-holder-model_files/n2_ssd_holder.stl) is de conversie van `n2_ssd_holder.3mf`. De 1.106 driehoeken komen op STL-precisie overeen met de 3MF. Alle coördinaten hieronder volgen dat bestand in mm.

| Onderdeel | Maat of hartpositie |
| --- | --- |
| Buitenmaat | 90,58 × 74,30 × 23,20 mm |
| Vier M3-inserts voor het chassis | Ø 4,7 mm door 5,5 mm materiaal, X −43,7 en 32,7, Y ±30,8 |
| Acht horizontale SSD-gaten | Zeskant 3,2 mm tussen vlakke zijden, X ±38,2 en Z 9,7093 en 18,7093 |
| Schroefvlakken | Y −35,15 tot −33,1 en 37,1 tot 39,15 |

De lange voorrand en de achterste voeten lopen in v2 schuin op met 3,2 mm stijging per 4 mm uitbouw. De lippen tussen en boven de SSD’s steken nog 0,9 en 0,6 mm uit met een afschuining van 45°. De uitsparing onder het frame blijft vrij. De CAD-bewerking verwijdert uitsluitend materiaal. De kleine bruggen boven de zeskantgaten blijven circa 1,85 mm breed.

## Printen en passen

1. Open de STL op 100% met het frame plat op de plaat en de vier oren omhoog.
2. Kies Bambu Lab P2S, nozzle 0,4 mm, Generic PETG, Textured PEI Plate en 0,16 mm Standard. Gebruik vier wanden, 15% vulling en zet supports uit.
3. Controleer na het printen de korte bruggen en de schroefgaten. Pas de SSD’s en controleer de ruimte voor de SATA-stekkers. Controleer of de vier M3-smeltinserts bij de gatmaat en wandhoogte passen voordat je ze plaatst. Test de montage in de N2.

Bambu Studio 02.09.02.65 gaf 145 lagen, 12,07 g en ongeveer 45 minuten. Ook met automatische boomondersteuning aan (25°) genereerde de slicer geen supports. Beide runs eindigden zonder waarschuwingen.

## Bron en controle

[houder-v2.py](houder-v2.py) gebruikt de oorspronkelijke STL in de naastgelegen map als vaste basis. De hellingen en lippen zijn instelbaar. Gebruik Python met NumPy, trimesh 5.2.5 en manifold3d 4.0.0 en voer `python3 houder-v2.py` uit. Het script maakt één STL en werkt de ingebedde geometrie in [index.html](index.html) bij. De kijker zet mm om naar cm.

De controles toetsen één gesloten volume, dezelfde buitenmaten en de exacte coördinaten van alle 296 driehoeken van de twaalf gatwanden. De digitale vergelijking zegt niets over krimp, laaghechting of de uiteindelijke passing.
