# Ortelius — bouw- en printvolgorde

Dit is een **gedetailleerd printbaar constructieprototype** op schaal 1:100 voor
het P2S-bouwvolume van 256 × 256 × 256 mm. De vorm volgt de browserstudie v3,
met constructieve vereenvoudigingen voor FDM. Er is nog geen fysieke
pasproef, lekproef of vaartest uitgevoerd. Print eerst de kleine proefstukken.

## Wat je opent

- [Rompdeel 1 en servoplaat v8](v8/README.md): gebruik deze bestanden voor de achtersteven met RC-doorvoeren. De basisbestanden hieronder komen uit v5.

- [`../cad/index.html`](../cad/index.html): de daadwerkelijke CAD-onderdelen, gemonteerd of uit elkaar.
- [`../cad/step/ortelius-v5-assemblage.step`](../cad/step/ortelius-v5-assemblage.step): benoemde CAD-assemblage in millimeters.
- `stl/`: één bestand per uniek onderdeel, al georiënteerd met de onderkant op Z = 0.
- `3mf/`: dezelfde geometrie, expliciete millimetereenheid, op het midden van een 256 mm plaat geplaatst. **Geen machineprofiel of G-code.**
- [`onderdelen.csv`](onderdelen.csv): aantallen, printmaten en aanwijzingen per onderdeel.
- [`onderdelen.json`](onderdelen.json): dezelfde informatie plus montageposities en geometrische massa.
- [`controle.json`](controle.json): hercontrole van STEP/STL/3MF; [`slicercontrole.json`](slicercontrole.json): uitgevoerde slicerproeven.
- [`SHA256SUMS.txt`](SHA256SUMS.txt): checksums van de exports.

De twee JSON-bestanden in `profielen/` zijn eigen procesinstellingen die
erven van het officiële P2S-profiel in Bambu Studio; ze regelen geen
filamenttemperatuur of printerhardware. De slicercontrole gebruikt tijdelijke,
volledig opgeloste officiële printer- en ASA-profielen met Textured PEI Plate.
Die controle is gedaan vóór de overstap naar PETG; herhaal haar met een PETG-profiel.

![De CAD-onderdelen uit elkaar](../beelden/cad-v5-exploded.jpg)

Alle kopieën zijn identiek: print een bestand zo vaak als de kolom **aantal**
aangeeft. Eén `60_heli_romp_BB` en één `60_heli_romp_SB` vormen één helikopter;
van beide helften zijn er twee nodig. De CSV is de volledige productielijst.
De montageposities in JSON gelden vóór de printrotatie en bedverplaatsing.
De STEP per onderdeel staat net als het STL in **printstand**; de grote
assemblage-STEP staat in scheepscoördinaten.

## Eerst een kleine pasproef

1. Print `00_pasproef_A`, `00_pasproef_B` en `00_pasproef_las` in het materiaal
   dat je voor de romp wilt gebruiken.
2. Leg A en B met de snijvlakken tegen elkaar. De strip overlapt de naad aan
   de binnenkant; de nominale lijmspeling is 0,25 mm horizontaal/verticaal.
3. Controleer de uitlijning en probeer de epoxyverbinding op de proefdelen.
   Wijzig `fit_clearance` in de CAD-bron als jouw printkrimp dat vraagt.
4. Print daarnaast één deksteun en een helihelft om maat en detail te beoordelen.

## Startinstellingen voor de P2S

Dit zijn **startwaarden voor proefprints**, geen materiaalrecept of
gekalibreerd machineprofiel. Gebruik in Bambu Studio je eigen P2S met
0,4 mm nozzle en het officiële profiel voor jouw filament. De bestaande
materiaalkeuze is PETG voor romp, opbouw en buitendelen; bevestig temperatuur,
bedhechting en krimp met je eigen filamentprofiel. Houd de onderdeelkoeling laag
voor goede laaghechting, gebruik Textured PEI en lijm met epoxy (geen aceton).

| Onderdelen | Laag | Wanden | Vulling | Ondersteuning en stand |
|---|---:|---:|---:|---|
| Romp 01 | 0,20 mm | 6 | 15% | Aangeleverd op vlak snijvlak; inspecteer boomsteunen buiten de romp en gebruik circa 5 mm brim |
| Lasstroken 02 | 0,20 mm | 6 | 100% | Snijvlak op bed; pasproef vóór grote delen |
| Vlakke dekken en montageplaten | 0,20 mm | 4–6 | 15–25% | Onderzijde op bed; doorgaans geen steunen |
| Opbouw en hangar | 0,16–0,20 mm | 4 | 15% | Controleer raambruggen en de hangaromlijsting |
| Mast, davits, kranen | 0,16 mm | 4 | 100% | Voorgedraaid; steun bij uitstekende armen controleren |
| Helikopterhelften | 0,16 mm | 4 | 15% | Vlak middenvlak op bed, details naar boven |
| Skids, rotors, relingstroken | 0,16 mm | 4 | 100% | Breekbaar; ondersteun skid-dwarsbalkjes en verwijder steunen voorzichtig |

De grootste delen blijven binnen 246 mm per as, met ten minste 5 mm
nominale marge tot de bouwvolumerand. Controleer in de slicer daarnaast
**brim, support, eventuele kalibratiezone en plaatindeling**. Print de grote
rompdelen afzonderlijk. Er is geen automatische AMS-kleurtoewijzing: de
onderdelen zijn per kleur te printen; ramen, scheepsnaam en waterlijn schilderen; de
helidekmarkeringen als losse gele cirkel en witte H inlijmen. De romp heeft
geen extra snede op de waterlijn: de rode onderzijde in de viewer is de
bedoelde schilderafwerking.

De actuele slicerschatting voor massa en tijd staat in
[`slicercontrole.json`](slicercontrole.json), inclusief steunen en brims.
De lijst bevat meer details dan v4; groepeer kleine delen per kleur in de
slicer om platen en opstarttijd te besparen.

## Romp en toegang

1. Leg de vier rompdelen in volgorde 1 → 4 (achter → voor) op een rechte
   montagebasis. De naden liggen op X = 227,5 / 455 / 682,5 mm.
2. De drie passende lasstroken overlappen iedere naad 12 mm naar beide kanten.
   Verlijm met geschikte epoxy volgens de lijmfabrikant; druk de strip
   tegen uitlijnblokjes, niet tegen de buitenhuid zodat de speling verdwijnt.
3. Versterk de naden aan de binnenkant met epoxy/glasband. Werk het hele
   natte rompinterieur waterdicht af, inclusief eventuele poriën.
4. Pas eerst de techniek en kabelroutes in; verlijm daarna pas het vaste
   achterste werkdek. Het losse serviceluik van 149,5 × 125,5 mm geeft
   toegang tot servo en as. Borg het met vier M3-bouten en eigen moeren,
   met dunne afdichtingsband op de onderliggende oplegring. Houd de
   achterkajuit en bovenliggende achterdekken demontabel om erbij te komen.
5. De drie voorste hoofddekpanelen rusten op een integrale binnenlip.
   Gebruik de losse M3-deksteunen en eigen M3-bouten/moeren voor borging;
   boor de dekpanelen pas na het uitlijnen. Verlijm steunen aan de romp en
   houd lijm vrij van de afneembare panelen. Schuimband op de oplegging
   beperkt spatwater; het is geen onderwaterafdichting.
6. Verbind de drie voorste hoofddekpanelen met de acht losse deklijmstrips:
   vier per naad aan de onderzijde, ruim binnen de romplip. Werk deze naden
   dicht. Bouw accommodatie en galerijen op deze gezamenlijke drager.
   De complete vooropbouw kan daarna als één unit omhoog; de onderverdeling
   in printpanelen is geen verplicht aantal serviceluiken. Pas dit zonder
   lijm en controleer de bereikbaarheid voordat je de bovenbouw vastzet.

De romp heeft een horizontale binnenoffset **én** een verticale bodemoffset
van 3 mm. Daardoor worden de schuine kimmen niet onbedoeld dunne vliezen.
Dit is geen constant-normalen shell: plaatselijk is de wand dikker dan 3 mm.
De lasstroken eindigen onder het achterste werkdek. De 16 montageblokken
zijn bewust los zodat de uiteindelijke borgpunten op bereikbare plekken komen.

## Bovenbouw en aankleding

Print en pas eerst de dekken, accommodatiepanelen, hangar en brug. De ramen
zijn echte gaten; schilder de dagkanten donker en lijm desgewenst dunne
transparante folie binnenin. De hangarwanden en het dak zijn aparte delen,
zodat je de binnenkant kunt schilderen en de helikopters plaatsen.

De schoorsteen is hol. De zwarte kap en de mast zijn losse delen. De
vakwerkmast bestaat uit **vier taps toelopende vakwerkvlakken**. Verlijm die
tot een ruimtelijke mast, breng de masttop aan en lijm de drie losse ra’s
op de dwarsbanden. De radarplatforms, scanners en mantel zijn aparte delen.
De andere masten en davits zijn verdikt voor FDM.
De relingen `70_*` zijn op maat gemaakt en staan op hun montageplek in de
CAD-assemblage. Twee rechte stroken blijven als reserve beschikbaar.
Messing draad kan de kleinste geprinte antennes vervangen.

Sloepen, sloepbokken, davits, kranen, banken en lichtkap zijn losse kleuronderdelen.
Lijm per sloep twee bokken `39_sloepbok_*` tegen de accommodatiewand, boven de raamrij.
Span de stagen van de voormast met dun garen: boven de kraag vastknopen en naar de verschansing.
V5 bevat ook de vijf helideknetten, zodiacs, RIB-davits, ramen, vlotkokers,
reddingsboeien, achtertank, vlag, windsok, dekbeslag en naamplaten. Zie
[`../cad/DETAILS.md`](../cad/DETAILS.md) voor de volledige vergelijking.
Touwen, verstaging, kettingen en verfafwerking blijven aanvullend
modelbouwwerk; de fotoverhoudingen zijn schattingen uit de vormstudie.

## Twee helikopters

1. Verlijm de twee gele romphelften vlak op elkaar; beide heli's zijn gelijk.
2. Lijm de zes typen `64_heli_ruit_*` in de bijbehorende uitsparingen.
   Er zijn twee exemplaren per type. De nominale randspeling is 0,12–0,15 mm;
   print eerst één helft en één ruit als pasproef. Helder folie op basis van
   de ruitvormen is een alternatief.
3. Pas het aparte landingsgestel en verlijm de dwarsstukken aan de onderzijde.
4. Per heli zijn er drie losse hoofdrotorbladen, onder 120° op de naaf.
   Voor de hangar laat je ze **los** en leg je drie bladen per wandrek. Er is geen
   vouwmechanisme; alle blad- en staartrotorverbindingen zijn lijmverbindingen.
5. Plaats de staartrotor aan de zijkant van de staart. Deze kan in de hangar
   aan de binnenzijde worden gedraaid of apart gelegd voor meer vrije ruimte.

De heliromp is 109,3 mm lang en de stabilisator is 25,3 mm breed. Zonder
hoofdrotorbladen blijft de naaf circa 2 mm onder de bovenzijde van de
modelingang. Twee heli's passen naast elkaar bij X = 213, Y = ±32 mm.
Dit is een statische modelpassing, geen bewijs van de werkelijke hangarmaten.

## RC-techniek en doorvoeren

Gebruik bij een nieuwe print [rompdeel 1 en de servoplaat v8](v8/README.md)
in plaats van `01_romp_1` en `52_servoplaat` uit de basisset v5. De
schroefas- en roerkokerdoorvoeren zitten dan al in de print. Zie de
v8-montage-instructies voor de passing, verlijming en servobevestiging.
De boorinstructies hieronder gelden voor het dichte rompdeel 1 uit v5.

![Bovenaanzicht van de vier rompdelen met de RC-onderdelen en zijaanzicht van motor, servo, stuurstang en schroefas](../beelden/rc-inbouw-v6.png)

### Inbouw eerst droog passen

1. **Rompdelen 1 en 2.** Zet ze droog tegen elkaar met `02_lasstrook_1`.
   Pas de roerservo op de losse plaat naast de as in rompdeel 1. Leg de
   stuurstang naar de roerhevel en controleer de volledige uitslag. Plaats
   het achterdek los en controleer of je via het serviceluik bij de servo en
   de stang komt.
2. **Motor en koppeling.** Zet de Krick MAX Power 600 op de v6-steun en
   de twee lijmvoeten in rompdeel 2. De motoras wijst naar de achtersteven.
   De steun hoort bij de [v6-pasproef](../pasproef-achtersteven/README.md).
   Gebruik de [motorpasproefvisual](../pasproef-achtersteven/motorpasproef-v6.png)
   om de as uit te lijnen en leg de afneembare opbouw erop om de toegang
   tot de koppeling te controleren.
3. **Accu, regelaars en ontvanger.** Plaats de accubak laag op de middenlijn
   en zet de accu met klittenband vast. Pas de motorregelaar voor de motor
   en kies een bereikbare plek voor zekering en schakelaar. De visual zet
   de ontvanger naast de ballastbakken. Pas de werkelijke stekkers, kabels
   en houders en controleer of je de accu kunt uitnemen. Bepaal de
   ballastpositie en het gewicht bij de drijfproef.
4. **Optionele boegschroef.** De tunnel zit in rompdeel 4. De voorgestelde
   plek voor de tweede regelaar is in rompdeel 3, vlak achter de tunnel.

De motorpositie volgt het v6-CAD-model. De overige houders en posities zijn
pasvoorstellen. De accubak heeft 154 × 62 mm binnenruimte. De v5-printset
bevat ook de generieke motorplaat `51_motorplaat_verstelbaar`. Voor de
Krick-motor toont de visual de afzonderlijke v6-steun.

Rompdeel 1 uit v5 is dicht bij as en roerkoker. Pas de echte stevenbuis, schroefas,
koppeling en roerkoker vóór je boort. Lijm de vaste doorvoeren waterdicht in
en houd de afdichtingen bereikbaar. Het roerblad heeft een boring van
Ø4,2 mm voor de metalen roeras van Ø4 mm.

### Boegschroef

`01_romp_4` heeft aan beide kanten een gat van Ø22,4 mm op x=760 en z=30
(76 cm van de spiegel, 3 cm boven de kiel), met binnenin een kraag van Ø30 mm.

1. Print eerst `55_boegschroef_pasring` en schuif de buis erdoor. Hij moet er
   met een klein beetje speling in passen. Past hij niet, pas dan `hole_diameter`
   in `parameters.json` aan en genereer `01_romp_4` opnieuw.
2. Schuur de buis en de kraag op en lijm de buis met UHU plus endfest 90 of
   dikgemaakte epoxy, met de motor recht omhoog.
3. Zaag de buis aan beide kanten gelijk met de romp (hij wordt ca. 8–10 cm)
   en vul de naad buiten met plamuur.

### Schroefas en roer in het achterschip

Maten in mm vanaf de spiegel (x) en de kiellijn (z):

1. **Schroefas.** Het v6-model laat de as vanaf de schroef schuin omhoog
   lopen onder 5,88°, met het motorvlak op ongeveer x=288. Controleer met
   de werkelijke schroef, borging en stevenbuis waar de doorvoer de scheg
   kruist en hoeveel wanddikte overblijft. De [v6-montagehandleiding](../cad/aandrijving/README.md)
   beschrijft de messing doorvoerbus en het uitlijnen vóór het vastlijmen.
2. **Schroefmal.** Schuif `57_schroefmal_40` op de as, op de plaats van de schroef (naaf op x=36).
   Draai de mal rond. Er moet overal ongeveer 4 mm ruimte zijn tot de romp.
   De mal mag niet onder de kiellijn uitsteken.
3. **Roerkoker.** Boor verticaal op x=23, midden in het schip, door de toonbank (z≈46).
   Laat de koker doorlopen tot ruim boven de waterlijn (z 54), zodat er geen afdichting nodig is.
4. **Roer.** Print `56_roerblad` staand. Lijm de metalen Ø4-as erin met epoxy.
   De voorrand wijst naar de schroef. Houd 3 mm vrij tussen de onderkant van het roer en de kiellijn.
5. **Servo.** De servoplaat staat op x=150. Leg een stang van de servoarm naar de hevel op de roeras.

De digitale controle toetst de houders tegen de romp. Bevestigingsschroeven,
kabels, motorbeugel, koelruimte en bereikbaarheid vragen daarna een inbouwproef.

## Gewicht, water en proefvaren

`onderdelen.json` bevat een **geometrische massabovengrens bij volledig
solide ASA** voor de hele printlijst, inclusief voorraadstroken en proefstukken.
Voor PETG ligt die grens ca. 18% hoger (dichtheid 1,27 tegen 1,07 g/cm³).
De slicer berekent de werkelijke extrusiemassa met jouw instellingen.
Hydrostatica bij drie waterlijnen volgt uit de geschatte buitenromp; dit is
geen bewijs dat het echte schip dezelfde onderwatervorm heeft.

Weeg alle geprinte delen, RC-hardware en lijm. Ballast laag en verschuifbaar;
bepaal de gewenste waterlijn en het zwaartepunt door een drijfproef. Begin
met een lege romp en een lekproef, daarna droog gemonteerde techniek,
dan een drijfproef zonder aangedreven schroef en pas daarna rustig proefvaren.
Voeg de accu pas toe als binnenkant en alle doorvoeren droog blijven.
