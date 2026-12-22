"""SOCKERBIT v3. X vanaf het midden, Y vanaf de achterrand, Z boven de bak in mm."""
import base64
import re
from pathlib import Path

import manifold3d as m
import numpy as np
import trimesh

mapje = Path(__file__).parent
knik, einde, hoogte = 145, 205, 30
binnen = 163 / 2 - .45
buiten = 185 / 2 + .4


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


def rond(x, achter, voor, r):
    kern = m.CrossSection.square((2*(x-r), voor-achter-2*r)).translate((-x+r, achter+r))
    return kern.offset(r, m.JoinType.Round, quality=48)


# De doorlopende geleider ligt op het bed. De bovenbak rust op Z=30.
omtrek = rond(87, -2.5, einde, 11)
dek = omtrek - rond(68, 19, einde+30, 9)
rail = omtrek - rond(77, 8, einde+30, 11)
model = dek.extrude(3).translate((0,0,27)) + rail.extrude(3).translate((0,0,30))
# Achterwand met schuine verbreding naar de bakrand.
model += langs(-85,85,[(-2.5,0),(14,0),(14,2),(5,12),(5,28),
                        (2.5,28),(2.5,9),(-2.5,3)])
model += blok(-65,65,-2.5,-.4,-5,1)
model += blok(-65,65,11.6,14,-4,1)

# Doorlopende zijwand met twee lippen om het rechte deel van de bak.
zijde = dwars(6,knik,[(78.8,0),(95,0),(95,2),(86.5,12),(86.5,28),
                     (84,28),(84,9),(78.8,3)])
zijde += blok(78.8,binnen,26,knik,-5,1)
zijde += blok(buiten,95,26,knik,-5,1)
# Open driehoek onder het vrije uiteinde.
zijde += langs(79,85,[(135,1),(145,1),(201,28),(190,28)])
zijde += blok(80,87,139,145,1,28)
# Verticale hoekrib tussen achterwand en zijwand.
zijde += profiel([(61,3),(68,3),(86,21),(86,28)],28)
# Vrijstaande haak onder de 8 mm hoge achterlip.
zijde += langs(36,52,[(-7,28),(-1,28),(-1,24),(-4.5,20),
                     (-4.5,-8.5),(2,-8.5),(2,-9.5),(-4.5,-14),(-7,-14)])
# De achterste oplegging is alleen ter plaatse van de nokjes dieper.
zijde += blok(35,53,18,26,27,30)
zijde += rond(8,21.5,25.5,1.5).extrude(2).translate((44,0,hoogte))
model += zijde + zijde.mirror((1,0,0))
assert model.status() == m.Error.NoError and len(model.decompose()) == 1
# Print met de opstaande rand op het bed.
def exporteer(deel, naam):
    printmodel = deel.rotate((0, 180, 0)).translate((0, 0, hoogte+3))
    data = printmodel.to_mesh()
    mesh = trimesh.Trimesh(data.vert_properties[:, :3], data.tri_verts)
    bestand = mapje / naam
    mesh.export(bestand)
    controle = trimesh.load_mesh(bestand)
    assert controle.is_volume and len(deel.decompose()) == 1
    assert np.all(controle.extents < 250) and controle.bounds[0, 2] == 0
    print(naam, controle.extents, 'mm', round(controle.volume / 1000, 1), 'cm³')
    return bestand


bestand = exporteer(model, 'stapelrand-v3.stl')

# Deel de exacte driehoeken met de zelfstandig te openen projectpagina.
pagina = mapje / 'index.html'
bron = pagina.read_text()
payload = base64.b64encode(bestand.read_bytes()).decode()
bron, aantal = re.subn("const stl = '[^']*';", f"const stl = '{payload}';", bron)
assert aantal == 1
pagina.write_text(bron)
