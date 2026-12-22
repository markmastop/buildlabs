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

Lengte en hoogte volgen de nominale 260 en 150 mm. A en H geven 11 mm per zijde, 1 mm meer dan C. Het model gebruikt A en H voor de omtrekken. De helling, afrondingen, wandvorm en de positie van de knik zijn benaderd. De afstand tussen de buitenste geleidelippen is 186 mm. De binnenste geleiders staan 160 mm uit elkaar, van buitenkant tot buitenkant.

## Constructie en passing

De liggers lopen door tot 205 mm, met open driehoeken die de laatste 60 mm boven de schuine rand dragen. De achterste veertongen zijn 16 mm breed en 2,5 mm dik en staan 44 mm uit het midden. De schouder ligt 8,5 mm onder de oplegging en grijpt 2 mm naar binnen. Deze ontwerpkeuzes moeten nog op de echte achterlip en eventuele ribben worden gecontroleerd.

De voet van de bovenste bak loopt bij uitlijning van 10 tot 230 mm en overlapt de liggers over 10 mm per zijde. De voet steekt 25 mm voorbij de armen. De contactstrook van 9 mm en verdieping van 4 mm zijn geschat. De achterhaakjes borgen de beugel op de onderste bak. De opstaande U van 3 mm begrenst de bovenbak achter en opzij. Binnen de U is 154 mm ruimte. Twee afgeronde nokjes van 16 × 4 × 2 mm liggen op 44 mm uit het midden in de uitsparing van de voet. Ze beperken beweging naar voren en laten verticaal optillen toe.

Tussen de achtergeleider en de nokjes is 13,5 mm vrij. Met de geschatte voetvorm is er digitaal ruimte in de uitgelijnde stand. De werkelijke voetrand, helling en diepte bepalen of de bak vlak rust. De geleiders sluiten kantelen niet uit.

## Printen en testen

| Bestand | Doel | PETG | Tijd |
|---|---|---:|---:|
| [haakproef-v2.stl](haakproef-v2.stl) | Optioneel passtuk, 28 mm breed | 16 g | 58 min |
| [stapelrand-v2.stl](stapelrand-v2.stl) | Complete U inclusief beide haakjes, 190 × 212 × 47 mm | 176 g | 7 u 53 min |

Beide STL’s zijn als één gesloten volume gecontroleerd en lokaal gesliced in Bambu Studio voor de P2S. Schattingen inclusief ondersteuning bij Generic PETG, 0,4 mm nozzle, 0,20 mm Standard, vier wanden en automatische ondersteuning ook op het model. Print op 100% in de aangeleverde stand met de opstaande rand op het bed.

1. Verwijder steunmateriaal, ook in de spleet achter de veertong. Probeer het passtuk op beide haakposities. Controleer of de schouder onder de lip valt. Trek de tong naar achteren om te lossen. Stop bij klemmen of wit uitslaan.
2. Test ook de bovenkant van het passtuk onder de achterste voetrand. Controleer of de voet vlak tussen geleider en nok ligt. Pas de volledige beugel op de onderste bak. Controleer of beide liggers vlak rusten en beide haken sluiten.
3. Test twee lege bakken op tafel en daarna lichte inhoud. Controleer op schuiven, doorbuigen en loskomen. Passing, veerkracht en belastbaarheid zijn nog niet fysiek bevestigd.

## Vergelijking voor de volgende printproef

Bambu Studio schat voor de volledige v2 in de aangeleverde stand 139 g voor het onderdeel en 37 g extra inclusief supports. Met dezelfde instellingen kost de gebruiksstand 209 g en 10 u 20 min, op de achterzijde 192 g en 7 u 36 min en op de zijkant 242 g en 8 u 32 min.

Een tweede slice in de aangeleverde stand met lagen van 0,24 mm, drie wanden en 10% vulling komt op 161 g en 6 u 54 min. Daarvan is nog 36 g extra materiaal inclusief supports. Controleer de sterkte van de haakjes en liggers vóór gebruik. Voor verdere besparing is een proef met afzonderlijk vlak geprinte zijframes en achterbrug zinvol. Daarbij moeten de verbindingen de kantelbelasting kunnen opnemen.

## Bron

[stapelrand-v2.py](stapelrand-v2.py) genereert beide STL’s en verwerkt de volledige STL in [de kijker](index.html). Draai met Python 3.14, manifold3d 4.0.0, numpy 2.6.0rc1 en trimesh 5.2.5.
