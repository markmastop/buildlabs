# Ortelius v7 · standaard

Twee losse PETG-zadels voor de complete Ortelius op schaal 1:100. De
uitsparingen volgen de buitenkant van rompdeel 2 en 3 uit CAD v5. De twee
voeten zijn elk **76 × 196 × 76 mm** (lengte × breedte × hoogte).
Met de oplegbekleding ligt de kiel nominaal 42 mm boven de tafel.

![De v5-romp met het v5-roer in de twee v7-zadels](ortelius-v7-standaard.jpg)

| Onderdeel | Positie van het midden vanaf de achtersteven | Bestanden |
| --- | --- | --- |
| Achterzadel · één punt | 310 mm, onder rompdeel 2 | [STL](ortelius-v7-standaard-achter.stl) · [STEP](ortelius-v7-standaard-achter.step) |
| Voorzadel · twee punten | 620 mm, onder rompdeel 3 | [STL](ortelius-v7-standaard-voor.stl) · [STEP](ortelius-v7-standaard-voor.step) |

Beide STL-bestanden zijn in Bambu Studio zonder supports gesliced voor
de P2S met een 0,4 mm nozzle. Met de instellingen hieronder schat de
slicer circa 211 g voor het achterzadel en 214 g voor het voorzadel,
elk ongeveer 7 uur en 50 minuten.

## Printen en plaatsen

1. Print van elk STL-bestand één exemplaar, met de brede vlakke voet op het
   bed. Print één zadel per plaat. Gebruik als uitgangspunt PETG, 0,20 mm
   laaghoogte, vier wandlijnen en 20% gyroid. De zadels kunnen zonder
   support worden geprint.
2. Bekleed de uitsparingen met circa 2 mm dun, zacht, samendrukbaar
   zelfklevend schuimband. Leg onder de voeten antislip als de tafel glad is.
3. Zet de harten van de zadels **310 mm uit elkaar**. Richt de verzonken
   punten naar de boeg. Laat het schip van bovenaf in beide zadels zakken.
4. Controleer of beide zadels de romp dragen zonder schommelen of klemmen.
   Controleer de vrije ruimte onder roer en schroef met je werkelijke
   inbouw, en de stabiliteit met accu en opbouw gemonteerd.

De twee zadels hebben in CAD geen overlap met de romp. De kleinste
afstand tot de onbedekte zadelvorm bedraagt 1,50 mm achter en 1,41 mm
voor, zodat het zachte schuim bij de kim kan indrukken. In de nominale
positie blijft 45 mm vrij onder het v5-roer en 42 mm onder de voorlopige
Ø40 mm-draaizone van de v6-schroef.
Passing, draagvermogen en stabiliteit van de geprinte standaard moeten
nog fysiek worden gecontroleerd.

De [parametrische bron](../standaard.py) genereert STL en STEP met de
[bestaande CAD-afhankelijkheden](../requirements.txt). Voer vanuit de
Ortelius-projectmap `python cad/standaard.py` uit.
