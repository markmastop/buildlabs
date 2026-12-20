# Iso Rivolta 340 · Hoefijzer uit de grille

[Open het 3D-model](index.html) · [Bekijk de meettekening](index.html#meten)

## Vormstudie v2

Het hoefijzer zit midden in de grille met de opening omlaag. Als de verdikte
uiteinden plat op tafel liggen, loopt de achterrand vanaf de verdikking
vloeiend op tot **10 mm boven de tafel** bij het midden van de boog.
De vorm is symmetrisch gemodelleerd. De intacte flank dient als voorbeeld voor
de beschadigde kant. Breuken, putjes en reparaties zijn weggelaten.

De beoogde schaal is **1:1**. Het kijkmodel gebruikt centimeters. De opgegeven
150 mm is geïnterpreteerd als de totale hoogte A. De eigenaar heeft de
hartafstand C van 56 mm en de ruimte E van 10 mm bevestigd. De overige maten zijn voorlopig.
Er is nog geen printset en de passing in de bestaande grille is niet getest.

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

De buitenmaten van het kijkmodel zijn afgerond 150 × 85 × 57 mm
(hoogte × breedte × totale diepte). De totale diepte in de meetstand is
D + E. Beide voeten liggen op hetzelfde vlak. De afstand tot de achterrand
loopt aan beide kanten van 0 naar 10 mm. De controle van de driehoeken vond geen open
randen of inconsistent gerichte aangrenzende vlakken. Doorsneden door de
drie gaten bevestigen dat ze in het model blind eindigen. De onderste
gatcentra liggen in het model 56 mm uit elkaar.

## Bestanden en bronnen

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
3. Werk de bevestiging uit in CAD en controleer eerst met een pasmal of de
   hartafstanden kloppen op de bestaande grille.
