# Stapelrand voor SOCKERBIT

[Download stapelrand-v3.stl](stapelrand-v3.stl) · [Draaibaar model](index.html) · [CAD-bron](stapelrand-v3.py)

Printprototype v3 op schaal 1:1 voor de open bak van 19 × 26 × 15 cm (503.161.82). Print één STL per tussenlaag. De verhoging is 30 mm en de voorkant blijft open. De bovenbak kan recht omhoog van de beugel af.

## Wat veranderde er na de print van v2?

De eigenaar meldde bij de klikversie speling in de verbindingen, wringen en een losse passing op de bak. V3 bestaat uit één doorlopende U met twee diagonale hoekribben. De zijwanden lopen schuin uit naar een tweezijdige groef. De twee achterhaakjes, de open driehoeken aan de voorzijde, de opstaande rand van 3 mm en de twee nokjes van 2 mm zijn behouden.

## Maten en bronnen

De eigenaar leverde foto's, de IKEA-maatschets en de volgende metingen in mm. De modelcode rekent deze om naar cm.

| Meetpunt | mm |
|---|---:|
| A · buitenbreedte boven | 185 |
| B · rechte lengte vanaf de achterkant | 145 |
| C · breedte rand | 10 |
| D · hoogte lip | 8 |
| E · buitenbreedte voet | 150 |
| F · buitenlengte voet | 220 |
| G · terugligging voet achter | 10 |
| H · binnenbreedte boven | 163 |

Lengte en hoogte volgen de nominale 260 en 150 mm. A en H geven 11 mm per zijde, 1 mm meer dan C. Het model gebruikt A en H voor de omtrekken. De helling, afrondingen, wandvorm en de positie van de knik zijn benaderd.

## Passing

- De buitenste geleidelippen staan 185,8 mm uit elkaar. De binnenste meten samen 162,1 mm buitenwerks. Elke zijgroef is 11,85 mm breed en 5 mm diep en loopt van 26 tot 145 mm vanaf de achterkant. Bij een gecentreerde bak resteert per zijde 0,4 mm buiten en 0,45 mm binnen.
- Achter is de groef 12 mm breed. De haken grijpen 2 mm onder de achterlip met 0,5 mm verticale speling. De veertongen staan 44 mm uit het midden.
- De voet loopt van 10 tot 230 mm. De liggers overlappen de voet over 7 mm per zijde en eindigen op 205 mm, met 25 mm overstek vooraan. De breedte van de contactstrook (9 mm) en de diepte van de uitsparing (4 mm) zijn geschat. Tussen de achtergeleider en de nokjes is 13,5 mm vrij.

## Printen en monteren

Print de STL van 190 × 212 × 47 mm op 100% in de aangeleverde stand met de opstaande rand op het bed. Kies automatische supports, ook op het model. Gebruik voor de eerste v3 het standaardprofiel hieronder. Maak het draagvlak, de nokjes, de driehoeken en de spleten achter de haakjes vrij van steunmateriaal.

Plaats de groeven over beide rechte zijranden en controleer of beide haken onder de lip vallen. Stop bij klemmen of wit uitslaan. Controleer met twee lege bakken op tafel of de bovenbak vlak staat en zonder haken kan worden opgetild. Test vervolgens met lichte inhoud op speling, wringen en kantelen, ook bij belasting voorin.

## Slicevergelijking per beugel

Bambu Studio 02.09.02.65, P2S, 0,4 mm nozzle, Generic PETG, één plaat per beugel. Standaard gebruikt 0,20 mm lagen, vier wanden en 15% vulling. Zuiniger gebruikt 0,24 mm, drie wanden en 10% vulling. De totaalschattingen omvatten ook het steunmateriaal.

| Uitvoering | Standaard | Zuiniger |
|---|---:|---:|
| v2 uit één stuk | 7 u 53 · 176,15 g | 6 u 54 · 161,49 g |
| v2 klikset | 3 u 29 · 128,42 g | 2 u 55 · 107,81 g |
| **v3 uit één stuk** | **4 u 35 · 127,56 g** | **4 u 04 · 119,22 g** |

Bij het standaardprofiel daalt het extra materiaal inclusief supports van 36,94 g voor v2 uit één stuk naar 10,23 g voor v3. De klikset gebruikte geen supports. V3 kost 1 uur 6 minuten meer dan de klikset en gebruikt 0,86 g minder PETG.

## Controle en bron

De STL is digitaal gecontroleerd als één gesloten volume. De nominale bakrand en geschatte voet passen in het model. Werkelijke passing, stijfheid, veerkracht en belastbaarheid van v3 zijn nog niet fysiek getest.

Voer stapelrand-v3.py uit met Python 3.14, manifold3d 4.0.0, numpy 2.6.0rc1 en trimesh 5.2.5 om de STL en ingebedde geometrie opnieuw te maken. De oudere v2-bestanden staan in de map archief.
