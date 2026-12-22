"""Genereer de proefprint en dezelfde geometrie voor de kijker. Maten in mm."""
import base64
import re
from pathlib import Path

import manifold3d as m
import numpy as np
import trimesh

mapje = Path(__file__).parent
# X dwars, Y vanaf de achterrand naar voren, Z boven de bakrand.
knik, einde, hoogte = 145, 205, 30
half = 185 / 2
lip = 8
buiten = half + 2.5


def blok(x1, x2, y1, y2, z1, z2):
    return m.Manifold.cube((x2-x1, y2-y1, z2-z1)).translate((x1, y1, z1))


def zijvorm(x, breedte, punten):
    # Extrudeer een doorsnede in het YZ-vlak langs X.
    return m.CrossSection([punten]).extrude(breedte).transform(
        [[0, 0, 1, x], [1, 0, 0, 0], [0, 1, 0, 0]])


def afgerond(x, achter, voor, r):
    kern = m.CrossSection.square((2*(x-r), voor-achter-2*r)).translate((-x+r, achter+r))
    return kern.offset(r, m.JoinType.Round, quality=48)


# Draagvlak voor de bovenbak. De voet overlapt de zijliggers 10 mm.
u = afgerond(buiten, -2.5, einde, 14) - afgerond(65, 27, einde+30, 8)
model = u.extrude(5).translate((0, 0, hoogte-5))
# De 150 mm brede voet loopt bij de afronding uit tot 152 mm.
# Houd bij die breedte nog 1 mm vrij aan elke kant.
geleiding = afgerond(81, 4, einde, 15) - afgerond(77, 8, einde+30, 11)
model += (geleiding ^ u).extrude(3).translate((0, 0, hoogte))

# De geschatte binnenrand begint op 10 + 9 mm. Bij 2 mm hoogte
# loopt de schuine overgang tot 20,5 mm. Geef nog 1 mm speling.
nok = afgerond(8, 21.5, 25.5, 1.5).extrude(2)
for x in (-44, 44):
    model += nok.translate((x, 0, hoogte))

# Rechte achterbrug en buitengeleiding, onder de bovenplaat.
model += blok(-81, 81, -2.5, 23, 0, 26)
model += blok(-68, 68, -2.5, -.5, -6, 1)
model += blok(-65, 65, 14, 17, -5, 1)

# Eén zijframe. De onderligger eindigt op de knik en de diagonaal
# loopt vanaf dat steunpunt vrij boven het schuine deel van de bak.
zijde = blok(77, buiten, 14, knik, 0, 4)
zijde += blok(76, 80, 28, knik, -5, 1)
zijde += blok(93, buiten, 28, knik, -6, 1)
zijde += blok(76, 88, 14, 25, 0, 26)
zijde += blok(80, 85, 140, knik, 0, 26)
for begin, eind in [(24, 82), (140, 82), (knik, einde-3)]:
    zijde += zijvorm(76, 12, [(begin-6, 2), (begin+4, 2),
                              (eind, 26), (eind-10, 26)])
# Vrijstaande veertong met een schuine inloop en een vlakke borgschouder.
# De haak ligt 0,5 mm onder de gemeten lip en grijpt 2 mm naar binnen.
zijde += zijvorm(36, 16, [(-7, 26), (-2, 26), (-2, 21), (-4.5, 20),
                          (-4.5, -lip-.5), (2, -lip-.5), (2, -lip-1.5),
                          (-4.5, -lip-6), (-7, -lip-6)][::-1])
model += zijde + zijde.mirror((1, 0, 0))
assert model.status() == m.Error.NoError

# Print met de opstaande rand op het bed.
def exporteer(deel, naam):
    printmodel = deel.rotate((0, 180, 0)).translate((0, 0, hoogte+3))
    data = printmodel.to_mesh()
    mesh = trimesh.Trimesh(data.vert_properties[:, :3], data.tri_verts)
    bestand = mapje / naam
    mesh.export(bestand)
    proef = trimesh.load_mesh(bestand)
    assert proef.is_volume and len(deel.decompose()) == 1
    assert np.all(proef.extents < 250) and proef.bounds[0, 2] == 0
    print(naam, proef.extents, 'mm', round(proef.volume / 1000, 1), 'cm³')
    return bestand


bestand = exporteer(model, 'stapelrand-v2.stl')
exporteer(model ^ blok(30, 58, -10, 30, -20, 35), 'haakproef-v2.stl')

# Deel de exacte driehoeken met de zelfstandig te openen projectpagina.
pagina = mapje / 'index.html'
bron = pagina.read_text()
payload = base64.b64encode(bestand.read_bytes()).decode()
bron, aantal = re.subn("const stl = '[^']*';", f"const stl = '{payload}';", bron)
assert aantal == 1
pagina.write_text(bron)
