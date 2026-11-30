# Ortelius RC

RC-model van het Nederlandse poolexpeditieschip **Ortelius** van Oceanwide
Expeditions (thuishaven Vlissingen), op schaal 1:100.

**Status v8.** Printprototype met doorvoeren en servobevestiging in rompdeel 1.
Rompdelen 2–4 en opbouw komen uit v5, aandrijving uit v6 en stalstandaard uit v7. De holle romp bestaat uit
vier delen; de vooropbouw is afneembaar. Er zijn losse bovenbouwdelen,
relingen, trappen, ruimtelijke masten, radarinstallatie, dekinrichting,
RC-montageplaten, twee helikopters met inzetruiten en proefstukken.

**Versies:** één doorlopende reeks. v1–v3 zijn de vormstudie (browsermodel),
v4 is het eerste CAD- en printprototype, v5 het detailherstel en v6 de
motorsteun en aandrijving. v7 voegt de stalstandaard toe. v8 voegt de
as- en roerdoorvoeren en de servobevestiging toe aan het achterste rompdeel.
Tot november 2026 heetten v4–v6 p1–p3.

- [Rompdeel 1 en servoplaat v8](print/README.md#achtersteven) met 3MF, STL, STEP en montage-instructies.
- [Bekijk de CAD-onderdelen v8](cad/index.html), ook uit elkaar.
- [Open de CAD-assemblage (STEP)](cad/step/ortelius-v8-assemblage.step).
- [Begin met de bouw- en printvolgorde](print/BOUWHANDLEIDING.md) en de [onderdelenlijst](print/onderdelen.csv).
- [Stalstandaard v7](cad/standaard/README.md) met twee STL-bestanden, STEP en plaatsingsinstructies.
- Parametrische bron: [`cad/build.py`](cad/build.py) en [`cad/parameters.json`](cad/parameters.json).

Dit is een gedetailleerd constructieprototype. Digitale geometrie- en slicercontrole
staan in `print/`; fysieke passing, lekdichtheid en vaargedrag moeten nog
worden getest. De RC-hardware is nog niet definitief gekozen. De
[detailvergelijking](cad/DETAILS.md) laat zien welke kenmerken uit de
browserstudie nu echte onderdelen zijn. Touwen, kettingen en verfafwerking
blijven aanvullend modelbouwwerk.

Open [`index.html`](index.html) voor het draaibare model. Naast de zes
overzichtsaanzichten zijn er detailknoppen voor **Middenschip**, **Helikopter** en **Hangar**.
Het model begint stil. Met **Water** uit zie je het geschatte onderwaterschip.

![Werkelijke CAD-assemblage v5](beelden/cad-v5.jpg)

[Brug en radar in detail](beelden/cad-v5-brug.jpg) · [Hangar en helikopters](beelden/cad-v5-hangar.jpg) · [Onderdelen uit elkaar bekijken](beelden/cad-v5-exploded.jpg) · [Oorspronkelijke vormstudie v3](beelden/render.jpg)

| Bestand | Inhoud |
|---|---|
| [`START-HIER.md`](START-HIER.md) | Actuele status en werkvolgorde |
| [`ONTWERP.md`](ONTWERP.md) | Maten, fotokoppeling, aannames en bronfuncties |
| [`bestellen.html`](bestellen.html) en [`ONDERDELEN.md`](ONDERDELEN.md) | Bestelvolgorde, winkellinks en onderdelen voor de v6-pasproef |
| [`referentie/README.md`](referentie/README.md) | Overzicht van 34 lokale beeldbestanden in `images/` (buiten Git) |
| [`beelden/render.jpg`](beelden/render.jpg) | Browserweergave van het hele model |
| [`beelden/middenschip-v3.jpg`](beelden/middenschip-v3.jpg) | Detail van de open galerijen en dekuitrusting |
| [`beelden/hangar-v3.jpg`](beelden/hangar-v3.jpg) | Detail van de open hangar |
| [`beelden/helikopter-detail.jpg`](beelden/helikopter-detail.jpg) | Gele helikopter op het helidek |
| [`cad/index.html`](cad/index.html), [`cad/README.md`](cad/README.md) | Printgeometrie bekijken, bewerkbare bron en STEP |
| [`print/README.md`](print/README.md), [`print/BOUWHANDLEIDING.md`](print/BOUWHANDLEIDING.md) | STL/3MF, aantallen, controle en bouwvolgorde |

## Twee gele helikopters

Twee neutrale modellen met gele romp, cockpitramen, staartboom, stabilisator,
landingsski's en rotoren. Ze zijn geïnspireerd op de lokale foto's en de
AS350/H125-vorm; de exacte vliegtuigvariant op de foto's is niet bevestigd.
De hoofdmaten volgen de [Airbus-maattekening](https://www.airbus.com/sites/g/files/jlcbta136/files/2025-01/master-ground-rescue-booklet-h125.pdf):
romplengte 10,93 cm, stabilisatorbreedte 2,53 cm en rotor Ø 10,69 cm op 1:100.
De gekozen modelhoogte is circa 3,14 cm.

Normaal staat één toestel op het helidek en hangt het andere naast het schip.
**Helikopter** zoomt in op het toestel op het dek. Met **Heli’s in hangar**
worden ze naast elkaar gestald en worden de hoofdrotorbladen apart in rekken
gelegd. Dit volgt het principe beschreven in het
[Oceanwide-logboek](https://oceanwide-expeditions.com/trip-log/otl22-24-trip-log-weddell-sea-in-search-of-the-emperor-penguin-incl-helicopters).

De stallingsstand is tegen de geometrie van deze modelhangar gecontroleerd.
Boven de rotornaaf blijft circa 2 mm tot de rechte bovenkant van de ingang.
Dit is geen bevestiging van echte hangarmaten of fysieke printpassing.
De printuitwerking in v5 heeft losse romphelften met echte raamuitsparingen,
gebogen inzetruiten, skids, staartrotoren en losse hoofdrotorbladen.

## RC-inbouw bekijken

Met **RC-inbouw** verschijnt een open rompweergave met motor, koppeling,
stevenbuis, roerservo en stangen, een lage accu op de middenlijn, twee
regelaars, ontvanger, zekering/schakelaar, ballastbakken en een boegschroef.
**Labels** toont of verbergt de namen. Een van de vaste buitenaanzichten
herstelt het schip. Draai en zoom ook in de RC-weergave.

De boegschroef is een Raboesch 108-03 (buis 19/22 mm) op x = 76 cm, met het
midden van de tunnel 3 cm boven de kiel. De gaten zitten in `01_romp_4`.
De maten van de motor, accu, ontvanger en servo. De motormantel
reserveert Ø 60 × 100 mm; de accu 140 × 48 × 28 mm. Ze zijn geen exacte
productmodellen. Kabels tonen alleen routes, geen elektrisch aansluitschema.

De twee regelaarbehuizingen volgen de maat 36,5 × 32 × 18 mm uit de
[Hobbywing-handleiding](https://www.hobbywing.com/en/uploads/file/20240315/4806bbdbab8eb9fea0bb26da87d81b00.pdf).
Kabels, stekkers en montage vragen extra ruimte. Er is nog geen controle van
gewicht, zwaartepunt, koelbehoefte of productcompatibiliteit uitgevoerd.

Bekijk ook het [voorbeeld van de RC-inbouw](beelden/rc-inbouw.jpg).

## Origineel

| | Echt schip | Model 1:100 |
|---|---|---|
| Lengte | 91 m | 91 cm |
| Breedte | 17,2 m | 17,2 cm |
| Diepgang | 5,4 m | 5,4 cm |
| Waterverplaatsing | ca. 4.090 t | ca. 4 kg |

Gebouwd in 1989 in Gdynia (Polen) als *Marina Svetaeva*, ijsklasse 1A,
helikopterdek en hangar toegevoegd in 2007.

## Ontwerpkeuzes

- CAD v5: vier holle rompdelen met sneden op 227,5 / 455 / 682,5 mm;
  losse lasstroken met lijmspeling en afneembare dek-/opbouwunit. Alle
  printdelen blijven binnen 246 mm per as. Er zijn geen magneetverbindingen.
- Het achterste werkdek heeft een apart serviceluik met vier M3-borgpunten.
- Eén schroef en één roer zoals het origineel. De
  [v6-aandrijving](cad/aandrijving/README.md) gebruikt de Krick MAX Power 600
  als uitgangspunt voor de pasproef. De boegschroef volgt later.
- Kenmerken uit de foto's: hoge voorromp met beplatingsvlakken en open achterdekken, witte
  hoekige schoorsteen met zwarte vakwerkmast, grote oranje geknikte davits, laag
  helidek achter op kolommen, groene dekken.
- Logo's van de rederij zijn bewust neutraal gehouden.

## Bronnen

- [MV Ortelius – Wikipedia](https://en.wikipedia.org/wiki/MV_Ortelius)
- [15 Features, Figures, and Facts About Ortelius – Oceanwide Expeditions](https://oceanwide-expeditions.com/blog/15-features-figures-and-facts-about-ortelius)
- [Where is the helicopter deck located – Oceanwide Expeditions](https://oceanwide-expeditions.com/faq/where-is-the-helicopter-deck-located)

## Volgende stappen

1. Begin met de drie pasproefstukken en een helikopterhelft.
2. Pas de doorvoerbus, roerkoker en servo droog in rompdeel 1 v8. Controleer de stuurstang, schroef en borgmoer voordat je lijmt.
3. Print en monteer de romp en bovenbouw volgens de bouwbeschrijving.
4. Weeg de complete uitrusting en doe pas-, lek-, drijf- en vaartests.

De hoofdmaten komen uit de bronnen hierboven. Dekhoogtes, posities en
onderwatervorm zijn fotogebaseerde schattingen; dit model is geen lijnenplan
en geen fysiek gevalideerd vaarmodel. De berekende waterverplaatsing van de
CAD-buitenromp bij 54 mm diepgang is circa 4,62 kg in zoet water; het eerdere
doel van circa 4 kg is dus geen bevestigde eindtrim.
