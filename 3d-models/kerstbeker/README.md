# Beste Kerst Outfit

**[Bekijk de kerstbeker in 3D](index.html)** · [3MF voor Bambu Studio](print/3mf/kerstbeker-v1.3mf) · [STL in millimeters](print/stl/kerstbeker-v1.stl)

**Printprototype v1, schaal 1:1.** Een prijs van 20 cm hoog voor de best geklede persoon met Kerst. De beker heeft een rendiergewei, een kerstmuts over de rand en een strik rond de steel. De boom, sterren, letters en het pakje staan in reliëf. Je print alles in één stuk met één kleur filament.

![Digitale weergave van de kerstbeker in rood PLA](kerstbeker-v1.webp)

## Printen op de Bambu Lab P2S

1. Open de 3MF of de STL op 100%. Ze bevatten dezelfde geometrie. De 3MF zet het model in printstand. Kies de printer, de plaat, het filament en het proces in Bambu Studio.
2. Laat de voet plat op de plaat staan met het gewei omhoog. Kies één rol PLA, bijvoorbeeld rood zoals in de afbeelding. De print heeft geen kleurwissels of losse onderdelen.
3. Gebruik voor de korte printtijd het profiel **0,24 mm Standard**, een nozzle van 0,4 mm, twee wanden, 8% rastervulling en geen supports. Laat de eerste laag op 0,20 mm staan.

| Proefslice met Generic PLA | Wanden | Rastervulling | Lagen | PLA | Geschatte tijd |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0,24 mm Standard | 2 | 8% | 833 | 158 g | 4 uur 33 min |
| 0,20 mm Standard | 3 | 10% | 1.000 | 189 g | 5 uur 22 min |

Beide proefslices van de 3MF in Bambu Studio 02.09.02.65 verliepen zonder waarschuwingen en zonder filamentwissels. Een extra proefslice bij 0,24 mm met automatische boomondersteuning bij 25° leverde geen supportmateriaal op. De eerste fysieke print staat nog open. Controleer dan de leesbaarheid van de letters en de onderkant van het gewei, de pompon en de linten.

## Maten en herkomst

De ontwerphoogte van 20 cm en het beeld met de tekst ‘Beste Kerst Outfit’ komen van de opdrachtgever. De verhoudingen zijn afgeleid van dat vooraanzicht. De diepte, wanddikte en aansluitingen zijn eigen ontwerpkeuzes. Het kijkmodel gebruikt centimeters, de CAD-bron en de printbestanden millimeters.

| Onderdeel | Ontwerpmaat |
| --- | ---: |
| Totale hoogte inclusief muts | 200 mm |
| Breedte over het gewei | 177 mm |
| Grootste diepte | 107,9 mm |
| Voet | 110 × 82 mm |
| Hoogte tot de rand van de kelk | 168 mm |
| Buitendiameter van de rand | 100,8 mm |
| Letterreliëf | 1,65 mm |

De pompon loopt aan de onderzijde schuin naar de kelk. De linten van de strik sluiten aan op de steel. Zo bouwen de uitstekende vormen laag voor laag op. De kelk blijft aan de bovenkant deels open. Het model past binnen de 256 × 256 × 256 mm van de P2S.

## Bron en controle

De [Python-bron](cad/kerstbeker-v1.py) bouwt de twee printbestanden en de [geometrie voor de kijker](kerstbeker-v1.js). De [projectpagina](index.html) en de homepagekaart gebruiken hetzelfde kijkmodel. De [afbeelding](kerstbeker-v1.webp) is een afzonderlijke render. De eenkleurige kerstbeker vervangt het ongepubliceerde ontwerp ‘De Gouden Strik’ in de map `gouden-strik` en behoudt daarom v1.

De generator gebruikt de bestaande [exportfunctie voor STL en 3MF](../porsche-911-targa-1971/cad/printbouw/bestanden.py) uit deze repository. Voer de volgende opdrachten uit vanuit de projectmap met Python 3.11 in een virtuele omgeving.

```sh
python3.11 -m pip install numpy==2.4.6 scipy==1.17.1 manifold3d==4.0.0 trimesh==5.2.5 matplotlib==3.11.2
python3.11 cad/kerstbeker-v1.py
python3.11 cad/kerstbeker-v1.py --controle
```

De tweede opdracht bouwt en controleert het model. De laatste opdracht controleert alleen de bestaande printbestanden. STL en 3MF bevatten dezelfde 111.924 driehoeken in één gesloten volume. Bij beide laaghoogten overlapt vanaf de tweede laag elk deel de laag eronder.
