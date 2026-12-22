# Stapelrand voor SOCKERBIT

[Open het 3D-model](index.html) · Printprototype v2 · Schaal 1:1

U-vormige tussenrand voor twee open SOCKERBIT-bakken van 19 × 26 × 15 cm (503.161.82). De voet van de bovenste bak staat 30 mm boven het rechte randvlak. De voorkant blijft open. De bak kan verticaal van de rand worden getild.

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

Lengte en hoogte volgen de nominale 260 en 150 mm. A en H geven 11 mm per zijde, 1 mm meer dan C. Het model gebruikt A en H voor de omtrekken. De helling, afrondingen, wandvorm en de positie van de knik zijn benaderd. Bij de uitvoering uit één stuk is de afstand tussen de buitenste geleidelippen 186 mm. De binnenste geleiders staan 160 mm uit elkaar, van buitenkant tot buitenkant.

## Constructie en passing

De liggers lopen door tot 205 mm, met open driehoeken die de laatste 60 mm boven de schuine rand dragen. De achterste veertongen zijn 16 mm breed en 2,5 mm dik en staan 44 mm uit het midden. De schouder ligt 8,5 mm onder de oplegging en grijpt 2 mm naar binnen. Deze ontwerpkeuzes moeten nog op de echte achterlip en eventuele ribben worden gecontroleerd.

De voet van de bovenste bak loopt bij uitlijning van 10 tot 230 mm en overlapt de liggers over 9 mm per zijde bij de klikversie en 10 mm uit één stuk. De voet steekt 25 mm voorbij de armen. De contactstrook van 9 mm en verdieping van 4 mm zijn geschat. De achterhaakjes borgen de beugel op de onderste bak. De opstaande U van 3 mm begrenst de bovenbak achter en opzij. Binnen de U is 154 mm ruimte. Twee afgeronde nokjes van 16 × 4 × 2 mm liggen op 44 mm uit het midden in de uitsparing van de voet. Ze beperken beweging naar voren en laten verticaal optillen toe.

Tussen de achtergeleider en de nokjes is 13,5 mm vrij. Met de geschatte voetvorm is er digitaal ruimte in de uitgelijnde stand. De werkelijke voetrand, helling en diepte bepalen of de bak vlak rust. De geleiders sluiten kantelen niet uit.

## Klikversie v2

- [Printplaat met alle drie de onderdelen](klik-plaat-v2.stl) · 149 × 216 × 33 mm. Print op 100% in de aangeleverde stand. De drie losse volumes blijven samen op één plaat. Bij een vraag van de slicer over de onderlinge positie kun je de indeling behouden.
- Losse STL’s voor vervanging, gezien vanaf de open voorkant · [links](klik-links-v2.stl), [rechts](klik-rechts-v2.stl) en [achterbrug](klik-achterbrug-v2.stl). Deze drie zitten ook in de plaat. Print ze dus één keer.
- [Proefhoek](klikproef-v2.stl) · twee korte uitsneden van de rechter verbinding, circa 14 g en 30 min extra. Hiermee test je de klikverbinding. De haak onder de bakrand zit op de volledige brug.
- [CAD-bron voor de klikversie](klik-v2.py) · de zijframes liggen met de buitenkant op het bed en de achterbrug met de achterkant. De kleuren in de kijker onderscheiden de onderdelen. De slice gebruikt één kleur.

### Montage en controles

1. Test de proefhoek. Knijp de lipjes iets samen en schuif het blok over beide lipjes. De schouders moeten aan de buitenkant terugspringen. Druk beide punten naar elkaar toe om te lossen. Stop bij scheurtjes of blijvende vervorming.
2. Leg de brug met de nokjes omhoog en de haakjes naar achteren. Houd de armen naar voren en de brede draagvlakken naar binnen. Schuif de frames van buiten naar binnen op de lipjes. Controleer alle vier de borgschouders.
3. Haak de brug op de bak. De afgeschuinde binnenlippen van de zijframes moeten binnen de opening vallen. Controleer de achterhaakjes en de vlakke oplegging. Test eerst twee lege bakken en daarna lichte inhoud op tafel. Controleer de naden, het schuiven en de kantelneiging, vooral bij belasting voorin.

De vensters zijn 13,6 × 5,6 mm. Bij de doorgang is 0,3 mm nominale speling per kant voorzien ten opzichte van de benodigde 13 × 5 mm. De schouders grijpen 1 mm voorbij de vensters. De CAD-controle toetst de eindstand en de inschuifweg met een benaderde rotatie van 2,3° per veer. Klikwerking, veerkracht, laaghechting en stabiliteit zijn nog niet fysiek getest.

### Vergelijking per complete beugel

Bambu Studio 02.09.02.65, P2S met 0,4 mm nozzle, Generic PETG. De schattingen zijn inclusief eventuele supports en exclusief de aparte pasproeven. Standaard gebruikt 0,20 mm, vier wanden en 15% vulling. Zuiniger gebruikt 0,24 mm, drie wanden en 10% vulling.

| Profiel | Uit één stuk | Drie klikdelen | Besparing |
|---|---:|---:|---:|
| Standaard | 176,15 g · 7 u 53 | 128,42 g · 3 u 29 | 47,73 g · 4 u 24 |
| Zuiniger | 161,49 g · 6 u 54 | 107,81 g · 2 u 55 | 53,68 g · 3 u 59 |

De standaardplaat leverde met automatische supports aan en uit dezelfde tijd en hetzelfde gewicht op. De slicer genereerde geen supports. Ook de lichtere liggers en open achterbrug dragen bij aan de besparing. De varianten hebben geen bewezen gelijke draagkracht.

## Uit één stuk printen en testen

| Bestand | Doel | PETG | Tijd |
|---|---|---:|---:|
| [haakproef-v2.stl](haakproef-v2.stl) | Optioneel passtuk, 28 mm breed | 16 g | 58 min |
| [stapelrand-v2.stl](stapelrand-v2.stl) | Complete U inclusief beide haakjes, 190 × 212 × 47 mm | 176 g | 7 u 53 min |

Beide STL’s zijn als één gesloten volume gecontroleerd en lokaal gesliced in Bambu Studio voor de P2S. Schattingen inclusief ondersteuning bij Generic PETG, 0,4 mm nozzle, 0,20 mm Standard, vier wanden en automatische ondersteuning ook op het model. Print op 100% in de aangeleverde stand met de opstaande rand op het bed.

1. Verwijder steunmateriaal, ook in de spleet achter de veertong. Probeer het passtuk op beide haakposities. Controleer of de schouder onder de lip valt. Trek de tong naar achteren om te lossen. Stop bij klemmen of wit uitslaan.
2. Test ook de bovenkant van het passtuk onder de achterste voetrand. Controleer of de voet vlak tussen geleider en nok ligt. Pas de volledige beugel op de onderste bak. Controleer of beide liggers vlak rusten en beide haken sluiten.
3. Test twee lege bakken op tafel en daarna lichte inhoud. Controleer op schuiven, doorbuigen en loskomen. Passing, veerkracht en belastbaarheid zijn nog niet fysiek bevestigd.

## Printstanden voor de uitvoering uit één stuk

Bambu Studio schat voor de volledige v2 in de aangeleverde stand 139 g voor het onderdeel en 37 g extra inclusief supports. Met dezelfde instellingen kost de gebruiksstand 209 g en 10 u 20 min, op de achterzijde 192 g en 7 u 36 min en op de zijkant 242 g en 8 u 32 min.

Een tweede slice in de aangeleverde stand met lagen van 0,24 mm, drie wanden en 10% vulling komt op 161 g en 6 u 54 min. Daarvan is nog 36 g extra materiaal inclusief supports. Controleer de sterkte van de haakjes en liggers vóór gebruik.

## Bron

[stapelrand-v2.py](stapelrand-v2.py) genereert beide STL’s en verwerkt de volledige STL in [de kijker](index.html). Draai met Python 3.14, manifold3d 4.0.0, numpy 2.6.0rc1 en trimesh 5.2.5.
