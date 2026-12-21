"""Parametrische bewerking van de originele STL van Chillkroetchen, maten in mm.
https://www.printables.com/model/927259-jonsbo-n2-dual-ssd-holder
"""
from pathlib import Path
import numpy as np
import trimesh
from manifold3d import Manifold, Mesh

mapje = Path(__file__).resolve().parent
bron = mapje.parent / 'jonsbo-n2-dual-ssd-holder-model_files/n2_ssd_holder.stl'
doel = mapje / 'houder-v2.stl'
origineel = trimesh.load_mesh(bron)
model = Manifold(Mesh(origineel.vertices.astype('float32'), origineel.faces.astype('uint32')))
assert model.volume() > 0

# Gebruik dezelfde enkelvoudige precisie als de STL op gedeelde vlakken.
def maat(x):
    return float(np.float32(x))

def prisma(profiel, links=-50, rechts=50):
    return Manifold.hull_points(np.array([(maat(x), maat(y), maat(z))
        for x in (links, rechts) for y, z in profiel]))

# De uitsparing boven het chassis blijft vrij. Bouw vanaf 4 mm hoogte
# schuin op vanaf de lange rand én vanaf beide uiteinden van de uitsparing.
stijging = 3.2  # over 4 mm, 0,20 mm uitbouw per laag bij 0,16 mm
einden = Manifold.hull_points(np.array([
    (maat(x), y, z) for y in [-38,-30] for z in [4,8]
    for x in [-38.95+(z-4),27.95-(z-4)]]))
model -= einden ^ prisma([(-37, 4), (-31.35, 4), (-37, 4+5.65*stijging/4)])

# Buitenste voet van de achteroren. Houd de onderruimte volledig vrij.
model -= prisma([(35.15, -1), (40.15, -1), (40.15, 3.5+1.25*stijging),
                 (35.15, 3.5)])

# Korte 45° lippen tussen en boven de SSD's. De schuine bovenkant
# van de tussenlip en de schroefvlakken blijven op de oorspronkelijke plek.
lippen = [(13.2093, 0.9), (22.2093, 0.6)]
for wand, richting in [(-33.1, 1), (37.1, -1)]:
    for start, lip in lippen:
        model -= prisma([(wand+richting*d, z) for d,z in
                         [(0,start-1), (2.5,start-1), (2.5,start+2.5), (0,start)]])
        model -= prisma([(wand+richting*d, z) for d,z in
                         [(lip,start-1), (2.5,start-1), (2.5,start+2), (lip,start+2)]])

mesh = model.to_mesh()
vorm = trimesh.Trimesh(mesh.vert_properties[:, :3], mesh.tri_verts)
doel.write_bytes(vorm.export(file_type='stl'))
v2 = trimesh.load_mesh(doel)
assert v2.is_volume and v2.euler_number == origineel.euler_number == -24
assert np.array_equal(v2.bounds, origineel.bounds)
assert len(model.decompose()) == 1

# Vergelijk alle driehoeken van de gatwanden, ongeacht volgorde.
def gat(mesh, axisnr, midden, straal, bereik):
    punten = mesh.triangles
    vlak = np.delete(punten, axisnr, axis=2)
    afstand = np.linalg.norm(vlak-midden, axis=2)
    selectie = (np.abs(afstand-straal) < 0.00002) & (
        punten[:,:,axisnr] >= bereik[0]-0.00001) & (punten[:,:,axisnr] <= bereik[1]+0.00001)
    return sorted(sorted(map(tuple, driehoek)) for driehoek in punten[selectie.all(axis=1)])

def controle(aantal, *args):
    oud = gat(origineel, *args)
    assert len(oud) == aantal and oud == gat(v2, *args), args

for x in [-43.7, 32.7]:
    for y in [-30.8, 30.8]:
        controle(50, 2, (x,y), 2.35, (0,5.5))
for x in [-38.2, 38.2]:
    for z in [9.7093, 18.7093]:
        for bereik in [(-35.15,-33.1), (37.1,39.15)]:
            controle(12, 1, (x,z), 3.2/np.sqrt(3), bereik)
print('12 ongewijzigde gaten, volume in mm³', v2.volume)

# Houd het lokale kijkmodel gelijk aan het opnieuw ingelezen printbestand.
pagina = mapje / 'index.html'
if pagina.exists():
    tekst = pagina.read_text()
    voor, rest = tekst.split('/* start model */')
    _, na = rest.split('/* einde model */')
    def regels(rijen):
        return ',\n'.join(','.join(map(str, rij)) for rij in rijen)
    punten = regels(v2.vertices.astype('float32'))
    vlakken = regels(v2.faces)
    pagina.write_text(voor + '/* start model */{punten:[\n' + punten +
                      '\n],vlakken:[\n' + vlakken + '\n]}/* einde model */' + na)
