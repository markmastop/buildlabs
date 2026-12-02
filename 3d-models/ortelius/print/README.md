# Printbestanden — Ortelius v8

Voor het stallen van het complete schip zijn twee printbare zadels beschikbaar.
Zie de [stalstandaard v7](../cad/standaard/README.md) voor STL, STEP en plaatsing.

Gedetailleerd constructieprototype op 1:100 voor de Bambu Lab P2S, in millimeters.
**Begin met de pasproef; dit pakket is nog niet fysiek geprint of gevaren.**

- [`BOUWHANDLEIDING.md`](BOUWHANDLEIDING.md): printinstellingen, montage, RC-keuzes en proefvolgorde.
- [`WIJZIGINGEN-V5.md`](WIJZIGINGEN-V5.md): verschil met v4 en herbruikbare eerdere prints.
- [`onderdelen.csv`](onderdelen.csv): uniek onderdeel, aantal en printmaten.
- [`onderdelen.json`](onderdelen.json): montageposities, volumes, geometrische massa en geschatte waterverplaatsing.
- [`controle.json`](controle.json): onafhankelijke CAD/mesh-hercontrole.
- [`slicercontrole.json`](slicercontrole.json): uitkomsten van de proefslicing.
- [`SHA256SUMS.txt`](SHA256SUMS.txt): checksums van STEP/STL/3MF.
- `stl/`: één gesloten mesh per uniek onderdeel, in printstand.
- `3mf/`: dezelfde geometrie in expliciete mm; geen ingebakken machineprofiel of G-code.
- `profielen/`: eigen startwaarden voor romp en details; erven van het officiële P2S-procesprofiel.
- [`../cad/index.html`](../cad/index.html): de werkelijke CAD-geometrie bekijken.
- [`../cad/README.md`](../cad/README.md): parametrische bronnen en STEP-bestanden.

De kopieën en losse reling-/montagestrips staan in de onderdelenlijst.
Print op 100% en schaal niet automatisch naar de plaat. De grootste delen
zijn circa 241.6 mm lang; geometrie ≤246 mm in alle assen. Slicerhulpgeometrie,
krimp, hechting en ondersteuningen moeten ook bij jouw instellingen passen.
Print in PETG op Textured PEI Plate (op gladde PEI eerst lijmstift als scheidingslaag).

De gaten voor de boegschroef zitten in `01_romp_4`; test de maat
eerst met `55_boegschroef_pasring`. Ramen, dekmarkeringen,
relingen en kleine aankleding vragen schilder- en modelbouwwerk. Geen
geprinte motoren, accu's, elektronica, assen of lagers inbouwen als functionele
onderdelen; de geprinte RC-delen zijn montagevoorzieningen.

## Achtersteven

| Onderdeel | Printmaten | Bambu Studio | Alternatief | CAD in printstand |
| --- | --- | --- | --- | --- |
| Rompdeel 1 v8 | 107 × 172 × 227,5 | [3MF](3mf/01_romp_1.3mf) | [STL](stl/01_romp_1.stl) | [STEP](../cad/step/01_romp_1.step) |
| Servoplaat v8 | 62 × 42 × 3,5 | [3MF](3mf/52_servoplaat.3mf) | [STL](stl/52_servoplaat.stl) | [STEP](../cad/step/52_servoplaat.step) |

Deze twee onderdelen zitten op hun gebruikelijke plek in de hoofdprintset.
De motorsteun blijft onderdeel van de [v6-aandrijving](../cad/aandrijving/README.md).
De twee v6-lijmvoeten voor de Krick-motorsteun staan ook in de STL-map,
als [51_lijmvoet_bakboord.stl](stl/51_lijmvoet_bakboord.stl) en
[51_lijmvoet_stuurboord.stl](stl/51_lijmvoet_stuurboord.stl).
Zie de [montagestappen](BOUWHANDLEIDING.md#schroefas-roer-en-servo-in-het-achterschip)
voor doorvoerbus, roerkoker en servobevestiging.

De aansluiting en rompgeometrie komen uit de v5-STEP. De aslijn en
busmaat volgen het [v6-pasmodel](../cad/aandrijving/maten.json). De roerkoker
volgt de [onderdelenlijst](../ONDERDELEN.md). De plaatopening is gebaseerd
op de huisafmetingen in de [Robbe-productgegevens](https://www.robbe.com/de/RC-Elektronik/Servos-Zubehoer/Servos-Digital-High-Voltage/Robbe-Modellsport-ROVOR-SERVO-FS-0150-MG-BB-HV/S0150)
en de [Robbe-catalogus](https://www.robbe.com/media/04/00/f2/1588087430/9775357_DE_Robbe_Katalog_2020.pdf).

Digitaal gecontroleerd zijn de naad, as- en roerkokerdoorvoer, vrije
ruimte rond het servohuis, en de verticale uitneemruimte via het serviceluik.
De twee STEP-bestanden zijn heringelezen en de printmeshes vormen gesloten
volumes. Beide 3MF-bestanden zijn met Bambu Studio voor de P2S en PETG
geproefsliced. Voor rompdeel 1 is de schatting circa 14 uur 35 minuten en
452 g, inclusief steunmateriaal. Passing met werkelijk beslag, volledige
roeruitslag en lekdichtheid moeten nog fysiek worden getest.
