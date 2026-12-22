"""Driedelige variant van stapelrand v2. CAD in mm, kijker in cm."""
import base64
import json
import re
from pathlib import Path

import manifold3d as m
import numpy as np
import trimesh

mapje = Path(__file__).parent
# X vanaf het midden, Y vanaf de achterrand richting opening, Z boven de bak.
def blok(x, X, y, Y, z, Z):
    return m.Manifold.cube((X-x, Y-y, Z-z)).translate((x,y,z))


def profiel(punten, dikte):
    if sum(x*v-y*u for (x,y),(u,v) in zip(punten, punten[1:]+punten[:1])) < 0:
        punten = punten[::-1]
    return m.CrossSection([punten]).extrude(dikte)


def dwars(y, Y, punten):
    return profiel(punten, Y-y).transform([[1,0,0,0],[0,0,1,y],[0,1,0,0]])


def langs(x, X, punten):
    return profiel(punten, X-x).transform([[0,0,1,x],[1,0,0,0],[0,1,0,0]])


# Rechter zijframe, buitenvlak X=88 op het bed. Doorlopende draagstrook
# met 3 mm hoge geleiding en een afgeschuinde binnenlip onder de bakrand.
rechts = blok(66,88,27,205,26,30) + blok(77,88,27,205,30,33)
rechts += blok(77,88,15,145,0,4)
rechts += dwars(32,138,[(81,1),(81,0),(77,-4),(76,-4),(76,1)])
rechts += blok(78,88,-11,28,0,30)
rechts += blok(83,88,140,145,3,27)
for start, eind in [(25,83),(140,83),(145,205)]:
    rechts += langs(82,88,[(start-6,2),(start+4,2),(eind,27),(eind-10,27)])
# Rechthoekige vensters met rondom 0,3 mm nominale speling.
for z in [5,20]:
    rechts -= blok(77,89,-7.3,6.3,z-.3,z+5.3)
links = rechts.mirror((1,0,0))

# Achterbrug op het achtervlak Y=-7. De stroken boven en onder
# de kliklippen vormen de aanslagen voor de binnenkant van het zijframe.
brug = blok(-77.7,77.7,-7,26,26,30) + blok(-77.7,77.7,-7,8,30,33)
brug += blok(-77.7,77.7,-7,10,0,4)
for x in (-44,44):
    brug -= blok(x-10,x+10,-8,11,-1,5)
brug += blok(-29,29,-7,-.5,-5,1)
brug += blok(-3,3,-7,1,3,27)
helft = blok(27,34,-7,6,3,27)
helft += blok(54,58,-7,6,3,27)
helft += dwars(-7,0,[(0,26),(5,26),(33,4),(27,3)])
# Twee kliklippen per hoek. De schouders steken 1 mm voorbij
# het venster. Druk de punten naar elkaar toe om te lossen.
tong = dwars(-7,6,[(57,5),(88.35,5),(88.35,3.7),(89.5,3.7),
                   (93,6),(93,8),(57,8)])
helft += tong + tong.mirror((0,0,1)).translate((0,0,30))
# Los verende achterhaak en de nok binnen de voetrand van de bovenbak.
helft += langs(36,52,[(-7,27),(-4.5,27),(-4.5,-8.5),(2,-8.5),
                      (2,-9.5),(-4.5,-14),(-7,-14)])
helft += langs(36,52,[(21.5,29),(21.5,30),(23.5,32),(25.5,32),(25.5,29)])
brug += helft + helft.mirror((1,0,0))

# Controleer de eindstand en de inschuifweg met de veren ingedrukt.
delen = [links, rechts, brug]
for kant in (links, rechts):
    assert (kant ^ brug).volume() < 1e-6
assert (links ^ rechts).volume() < 1e-6

# Benader de ingedrukte veer met een rotatie rond de wortel.
# Dit controleert de beschikbare ruimte, niet de kracht of de materiaalrek.
ingedrukt = tong.translate((-58,0,-6.5)).rotate((0,-2.3,0)).translate((58,0,6.5))
paar = ingedrukt + ingedrukt.mirror((0,0,1)).translate((0,0,30))
for dx in np.arange(0,16,.25):
    assert (rechts.translate((dx,0,0)) ^ paar).volume() < 1e-6
assert (rechts.translate((2,0,0)) ^ tong).volume() > 0

# Rotatie naar printstand. De kijker leest dezelfde STL's met de inverse rotatie.
plaat = []
weergave = []
for deel, naam, draai, positie in zip(delen, ['links','rechts','achterbrug'],
        [(0,-90,0),(0,90,0),(90,0,0)], [(15,20),(68,20),(15,0)]):
    assert deel.status() == m.Error.NoError and len(deel.decompose()) == 1
    mat = trimesh.transformations.euler_matrix(*np.radians(draai)).round(8)
    data = deel.to_mesh()
    mesh = trimesh.Trimesh(data.vert_properties[:,:3], data.tri_verts)
    mat[:3,3] = -(mesh.vertices @ mat[:3,:3].T).min(axis=0)
    mesh.apply_transform(mat)
    pad = mapje / f'klik-{naam}-v2.stl'
    mesh.export(pad)
    test = trimesh.load_mesh(pad)
    assert test.is_volume and np.all(test.extents < 245) and test.bounds[0,2] == 0
    print(naam, test.extents, round(test.volume/1000,1), 'cm³')
    weergave.append([base64.b64encode(pad.read_bytes()).decode(),np.linalg.inv(mat).round(8).flatten().tolist()])
    if naam == 'achterbrug':
        test.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[0,0,1]))
        test.apply_translation([164,28,0])
    else:
        test.apply_translation([*positie,0])
    plaat.append(test)
samen = trimesh.util.concatenate(plaat)
assert np.all(samen.extents < 245)
samen.export(mapje / 'klik-plaat-v2.stl')

# Een losse proefhoek uit de werkelijke onderdelen voor een goedkope pastest.
proefhoek = []
for deel, positie in [(rechts ^ blok(70,98,-12,14,-1,35),(0,0,88)),
                      (brug ^ blok(54,99,-8,12,-2,34),(0,40,7))]:
    assert len(deel.decompose()) == 1
    data = deel.to_mesh()
    test = trimesh.Trimesh(data.vert_properties[:,:3], data.tri_verts)
    test.apply_transform(trimesh.transformations.euler_matrix(*np.radians(
        (0,90,0) if not proefhoek else (90,0,0))).round(8))
    test.apply_translation(-test.bounds[0]+np.array([0,positie[1],0]))
    assert test.is_volume
    proefhoek.append(test)
trimesh.util.concatenate(proefhoek).export(mapje / 'klikproef-v2.stl')

pagina = mapje / 'index.html'
bron = pagina.read_text()
bron, aantal = re.subn(r'const klikData = .*?;', 'const klikData = '+json.dumps(weergave)+';', bron)
assert aantal == 1
pagina.write_text(bron)
