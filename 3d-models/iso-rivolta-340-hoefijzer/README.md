# Iso Rivolta 340 · Hoefijzer uit de grille

[Download de STL v3](print/iso-rivolta-340-hoefijzer-v3.stl) · [Open het 3D-model](index.html) · [Bekijk de meettekening](index.html#meten)

## Printprototype v3

Het hoefijzer zit midden in de grille met de opening omlaag. Als de verdikte
uiteinden plat op tafel liggen, loopt de achterrand vanaf de verdikking
vloeiend op tot **10 mm boven de tafel** bij het midden van de boog.
De vorm is symmetrisch gemodelleerd. De intacte flank dient als voorbeeld voor
de beschadigde kant. Breuken, putjes en reparaties zijn weggelaten.

De STL bevat de ongewijzigde vorm van v2 op **schaal 1:1**. Het kijkmodel
gebruikt centimeters, de STL millimeters. De opgegeven
150 mm is geïnterpreteerd als de totale hoogte A. De eigenaar heeft de
hartafstand C van 56 mm en de ruimte E van 10 mm bevestigd. De overige maten zijn voorlopig.
De STL is digitaal gesliced. De fysieke print en de passing in de bestaande
grille zijn nog niet getest.

## Pasprint

1. Open [het hoefijzer](print/iso-rivolta-340-hoefijzer-v3.stl) in millimeters op 100%.
   Controleer de buitenmaten van **85,1 × 150 × 57 mm** (X × Y × Z). Het past in
   één stuk op het printbed van de Bambu Lab P2S.
2. Behoud de opgeslagen stand. De voeten liggen plat op het bed, de drie gaten
   wijzen omlaag en de zichtzijde ligt boven. Laat de slicer de boog ondersteunen.
3. Kies voor een pasprint Generic PLA, een nozzle van 0,4 mm en het profiel
   0,16 mm Standard met 4 wanden en 15% vulling.
4. Gebruik normale automatische ondersteuning met stijl *Snug*, alleen vanaf
   het printbed en een drempelhoek van 30°. Schakel ondersteuning van bruggen
   uit. De STL bevat alleen de vorm, dus stel dit in de slicer in.
5. Verwijder na het printen de ondersteuning onder de boog, in de holle benen
   en bij het bovenste gat. Controleer of beide voeten plat liggen en meet
   de ruimte van 10 mm onder de boog voordat je het onderdeel past.

## Maten en onderbouwing

| Maat | In het model | Grondslag |
|---|---:|---|
| A · Totale hoogte | 150 mm | Opgave van de eigenaar, opgevat als de afstand van de kruin tot de onderkant van de voeten |
| B · Grootste buitenbreedte | ca. 85 mm | Verhouding tussen breedte en hoogte op de foto van de achterkant |
| C · Hartafstand onderste gaten | 56 mm | Opgave van de eigenaar, elk hart ligt 28 mm uit de middenlijn |
| D · Diepte bij de boog | ca. 47 mm | Van achterrand tot voorrand, geschat uit de zijaanzichten |
| E · Ruimte onder de boog | 10 mm | Loodrecht van de tafel tot de achterrand midden onder de boog, met beide verdikte uiteinden plat op tafel |
| Opening tussen de voeten | ca. 32 mm | Foto met de rolmaat over de uiteinden |
| Hart bovenste gat | ca. 9 mm onder de kruin | Op de symmetrieas van de boog |
| Harten onderste gaten | ca. 15,5 mm boven de onderkant | Symmetrisch om de as van de boog |

In v1 kwam de boog bij deze meetstand circa 18,6 mm los door de hoek van
de voeten. In v2 vormen de twee voeten samen het steunvlak. De verdikking
eindigt in het model op 39 mm vanaf de uiteinden. Vanaf daar volgt de achterrand
over 111 mm een parabool die zonder knik op het steunvlak aansluit. Dit verloop
is een ontwerpkeuze. Alleen de eindmaat E is gemeten.

De rolmaat ligt niet overal in hetzelfde vlak als de gemeten rand. Perspectief
en schade beïnvloeden de aflezing. De wanddikte en de drie blinde gaten
(Ø 5,5 mm en 10,5 mm diep) zijn modelkeuzes. Het model bevat geen schroefdraad.
Gebruik de schattingen niet als boormal.

## Digitale controle

Alle 17.576 driehoeken van de STL komen overeen met het model van v2 na
omrekening naar millimeters en verplaatsing naar het printbed. De STL vormt
één gesloten volume met consistent gerichte vlakken. De kleinste gemeten
wanddikte in de 242 bemonsterde doorsneden van de holle benen is circa 1,27 mm.

De voeten liggen op hetzelfde vlak. De afstand tot de achterrand loopt aan
beide kanten op van 0 naar 10 mm. De totale diepte is D + E = 57 mm.
De drie gaten eindigen blind op 10,5 mm diepte. De onderste gatcentra liggen
56 mm uit elkaar.

Bambu Studio 02.09.02.65 heeft het volledige onderdeel met bovenstaande
instellingen voor de P2S gesliced. De schatting inclusief ondersteuning is
**99,4 g PLA en 3 uur en 31 minuten**. De onderste gaten bleven in de
proefslice vrij van steunmateriaal.

## Bestanden en bronnen

- [iso-rivolta-340-hoefijzer-v3.stl](print/iso-rivolta-340-hoefijzer-v3.stl)
  is het complete hoefijzer in één binair STL-bestand.
- [maak-stl.cjs](print/maak-stl.cjs) maakt de STL uit de aanpasbare modelbron
  in het script `hoefijzer-model` van [index.html](index.html). Voer vanuit
  deze projectmap met Node.js eerst `npm install --no-save --package-lock=false three@0.128.0`
  uit en daarna `node print/maak-stl.cjs`. Voor het printen is dit niet nodig.
- [index.html](index.html) bevat de doorsneden, de 3D-geometrie, vier aanzichten
  en de meettekening. De knop **Mat oppervlak** dempt de spiegeling. De pagina
  gebruikt Three.js 0.128.0 via CDN en de gedeelde bediening van Build Labs.
- De elf foto's van de eigenaar staan lokaal in `images/`, buiten Git.
  `IMG_0463.jpeg` t/m `IMG_0468.jpeg` tonen de voorkant en de rolmaat.
  `IMG_0469.jpeg` en `IMG_0470.jpeg` tonen de twee flanken.
  `IMG_0471.jpeg` en `IMG_0472.jpeg` tonen de voeten en de boog.
  `IMG_0473.jpeg` is de basis voor de achtercontour en de montagepunten.
- De foto's van [Iso Rivolta Club Deutschland](https://www.isorivoltaclub.de/rarities-rarit%C3%A4ten/#cc-m-product-12525991057)
  onder *Hufeisen / Horse shoe Iso Rivolta GT* dienen als vergelijking voor
  de intacte vorm, de afwerking en de stand in de grille.

## Volgende stappen

1. Controleer A, B en D op het origineel volgens de [meettekening](index.html#meten).
   Meet de diepte ook aan de voeten en controleer de hoek van het aanlegvlak.
2. Meet de hoogte, richting, diameter, schroefdraad en diepte van de drie gaten.
   Controleer de wanddikte aan beide zijden.
3. Controleer de contour en de hartafstanden met de pasprint op de
   bestaande grille. Werk daarna de definitieve bevestiging uit.
