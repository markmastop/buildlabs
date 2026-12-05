# Smit-Lloyd 109

Printbare bovenbouw voor een RC-model van de Smit-Lloyd 109, gereconstrueerd
uit foto's en eigen metingen. De opbouw past met een los pasframe in de
dekopening van een bestaande romp en blijft afneembaar.

Status: versie 31, printbaar prototype. Geometrie digitaal gecontroleerd
(gesloten meshes, STEP opnieuw ingelezen, botsingen, symmetrie); nog geen
fysieke pasproef of laagcontrole in Bambu Studio.

V31 verdiept de loopstrook van de dwarsbrug tussen de schoorstenen tot
17 mm. Het afgeronde middenbordes is 45 mm breed en 40 mm diep. De plaat
is 3,2 mm dik en ligt met de onderzijde 168 mm boven het rompdek.

V30 verlengt beide schoorsteenvoeten tot een plateau. Elk plateau steekt
12 mm achter de schoorsteen en 9 mm voorbij de dekarm uit. Vanaf het hek
gezien is het plateau links 28 mm breed en rechts 24 mm. De platen zijn
2 mm dik, met achterhoeken R4.

V29 zet beide boegraampjes spiegelgelijk, met het hart aan elke kant op
75 mm uit de hartlijn. De afstand is geschat aan de hand van de foto van
3 december. De openingen zijn 14 × 15 mm, met onderkant op Z33.

V28 verplaatst het rechter boegraampje in vooraanzicht (zijde A) 25 mm naar
de hartlijn. Het hart staat 55 mm uit de hartlijn. De verplaatsing is
geschat aan de hand van de foto's. De opening blijft 14 × 15 mm, met
onderkant op Z33.

V27 verplaatst het nisraampje aan zijde B naar de achterste zijwang,
zoals op `images/02_ankernis_detail.png`. De uitsnijding is 90° gedraaid.
Het raampje meet 8 × 15 mm, met onderkant op Z33 en het hart op Y78.

V26 maakte de twee boegraampjes bijna vierkant in vooraanzicht, beide
14 × 15 mm met onderkant op Z33. De opening volgt de kijkrichting van
voren. Aan zijde A staat het hart circa 4,5 mm dichter bij de hartlijn
om de opening volledig in de ronding te houden, op 80 mm uit het midden.
Aan zijde B blijft het hart op circa 70 mm uit het midden.

V25 gaf beide schoorstenen een recht onderstuk met een knik op 58 mm
boven de voet. Boven de knik loopt de buitenwand 10 mm naar de mast
en schuift de achterrand 21 mm richting boeg. De wand aan de mastzijde
blijft verticaal. De hoogte van de knik is geschat uit het achteraanzicht.

V24 verplaatste het meest voorste raampje aan zijde B 10 mm naar de boeg,
van X23 naar X13. De opening mat 10 × 15 mm in zijaanzicht. De positie is een foto-inschatting.

V23 volgt de nieuwe zijfoto’s. Aan zijde A is de onderste rij herschikt,
inclusief twee raampjes dicht bij elkaar rond de deelnaad. Aan zijde B zit
een extra voorraam. De smalle opening zat toen in de rug van de ankernis,
bij de rand richting achtersteven. De openingen zijn 8 × 15 mm, vooraan
10 × 15 mm, met onderkant op Z33. De posities zijn geschat uit de foto’s.

Beide schoorstenen zijn aan de achterzijde sterker gebogen. De top is
54 mm lang (was 62 mm) en staat 8 mm richting boeg. De kap loopt naar
achteren 12 mm af. De montagevoeten behouden hun aansluitmaat.

V22 verschoof de ankernis aan zijde B 30 mm naar de boeg (X86–154).

V20 maakte de opbouw meer gelijk aan de foto's in `images/details/`:

- De schoorstenen hebben een gebogen kap: een bult vlak achter de voorrand en
  een holle lijn die naar achteren 8 mm zakt. Een naad van 0,4 mm diep, 14 mm
  onder de kaplijn, markeert de grens van het zwarte schilderwerk.
- De achterste nis in het verhoogde voordekhuis (reddingsvlot) is een
  parallellogram: de bovenrand ligt 5 mm verder naar voren dan de onderrand.

Sinds v19 staat er geen logo meer op de schoorstenen; de delen heten
`15_schoorsteen_roosters_L/R`. Kapvorm en nisschuinte zijn foto-inschattingen.

Sinds v18 volgt het onderdekhuis de vorm van de echte opbouw, op basis van de
referentiefoto's `images/referentie/IMG_0297..0299`. De gemeten v17-maten
blijven gelden:

- Het blok aan de brede arm is een vlak blok op dekhoogte. Achteraan is het,
  net als in v17, uitgespaard voor de getrapte kast met trap (17).
- De U-bodem is een rechte achterwand met binnenhoeken R2, zonder schuine
  hoekwangen. De deur met patrijspoort zit nu op die rechte wand, naast het
  blok; kasten 18 en 19 staan ertegen. De twee kleine ramen blijven.
- In de hoek tussen blok en arm zit een inkeping van 12 × 15 mm (fotomaat);
  naast de uitsparing voor 17 blijft daarvan een strook van 3 mm over.
- De binnenkant van beide armen loopt over de laatste 40 mm schuin naar buiten
  (10 en 7 mm, fotomaat).
- Armuiteinden R8 en staande hoeken van de voorblokken R6.
- De schoorstenen en voetplaten zijn achteraan aan de binnenkant versmald, zodat
  ze binnen de schuine armrand blijven; het binnenrooster staat op dat vlak.

## Openen

- [`index.html`](index.html): overzicht met 3D-model, maten, downloads en checklist.
- [`bekijken.html`](bekijken.html): volledige 3D-kijkversie (v31, vergelijken met v30).
- [`HANDLEIDING.txt`](HANDLEIDING.txt): printen en montage, stap voor stap.

## Maten

Gemeten: onderbouwlengte 385 mm, voordekbreedte 180 mm, voordeklengte 163 mm,
dekhoogtes 60 en 86 mm, U-opening 80 × 115 mm, dekopening romp 205 × 153 mm.
Totale opbouw ca. 419 × 189 × 202 mm, inclusief plateaus en insteekrand.
De vlakke dekmal volgt de voetafdruk van 410 × 189 mm. Stuurhut, ramen, schoorstenen en
roosters zijn fotoreconstructies, geen bewezen schaalmaten.
Details: [`meetmaten.csv`](meetmaten.csv), [`AANNAMES.txt`](AANNAMES.txt),
[`controle.json`](controle.json).

## Bestanden

| Map / bestand | Inhoud |
|---|---|
| `CAD/` | Bewerkbare bron: `build.py` met `parameters.json` en `metingen.json`; `voetafdruk.py` (omtrek onderdekhuis, ook voor de dekmal), `validate.py` (controles), `maataanzichten.py` en `kijkmodel.py` (tekeningen en kijkmodellen) |
| `inputs/` | Nodig om de CAD opnieuw te bouwen (v4-bron) |
| `STEP/` | 30 losse delen + `SL109_v31_assemblage.step` |
| `STL/` | 30 printbestanden; `onderdelen.csv` geeft aantal, maat en printstand |
| `pasmal/` | Pasproeven voor dekopening, buitenmaat en stuurhuthoogte |
| `referentie_*/` | Foto's per detail, gebruikt bij de reconstructie |
| `SHA256SUMS.txt` | Controlesommen van het v31-printpakket |

Het volledige printpakket (`Smit-Lloyd-109_v31_printpakket.zip`)
bevat dezelfde STL- en STEP-bestanden en blijft buiten Git; verspreid het via
GitHub Releases als dat nodig is.

## Volgende stappen

1. Print [de pasproef](pasmal/00_pasproef.stl) en pas hem in de dekopening van de romp.
2. Bepaal de definitieve lengtepositie van het pasframe (nu voorlopig X = 160 mm).
3. Controleer de laagweergave in Bambu Studio en print de rest volgens
   `HANDLEIDING.txt`.

## Maatcontrole

[Bovenaanzicht met maten](beelden/bovenaanzicht-maten-v31.svg) en [zijaanzicht met maten](beelden/zijaanzicht-maten-v31.svg) staan ook op de projectpagina. Afmetingen in mm; geen afdruk op schaal. De positie van het pasframe is voorlopig. Oude wijzigingsverslagen en het oude kijkmodel zijn opgeruimd. `inputs/` bevat noodzakelijke bouwafhankelijkheden en blijft behouden.

## Visuele voorbeeldromp

De 3D-kijkversie heeft een aan/uit-schakelbare, eenvoudige donkere romp met groen dek. Dit is uitsluitend context, geen gereconstrueerde romp en geen pascontrole. Aangenomen afmetingen: circa 1080 × 244 × 128,5 mm; dek gelijk met de onderrand van de opbouw. De werkelijke rompmaat en positie zijn niet vastgesteld. De voorbeeldromp staat uitsluitend in `bekijken.html`; CAD, STEP, STL en maataanzichten blijven ongewijzigd.

Het actuele kijkmodel is direct ingebed in `index.html` en wordt bij openen geladen, zonder eerst op een kijklink te klikken. `kaart.html` (homepagekaart), `bekijken.html` en `index.html` delen hetzelfde geometrieblok.

## Opnieuw bouwen

Met Python, CadQuery 2.8, trimesh en numpy (`CAD/requirements.txt`), vanuit deze map:

1. `python CAD/build.py`: STL, STEP, assemblage, `controle.json` en `onderdelen.csv`.
2. `python pasmal/maak_pasmal.py`: dekmal uit dezelfde voetafdruk.
3. `python CAD/maataanzichten.py`: boven- en zijaanzicht in `beelden/`.
4. `python CAD/kijkmodel.py`: kijkmodellen in `kaart.html`, `bekijken.html` en `index.html`.
   Geef bij kleine wijzigingen de onderdeelnamen mee (`python CAD/kijkmodel.py 02_onderdekhuis_voor`),
   anders herkent het script ze niet als gewijzigd.
5. `python CAD/validate.py`: hercontrole, `SHA256SUMS.txt` en het printpakket.
