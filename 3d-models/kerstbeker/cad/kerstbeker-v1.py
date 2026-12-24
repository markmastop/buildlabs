"""Beste Kerst Outfit v1. Ontwerpmaten en beide printformaten in millimeters."""
from base64 import b64encode
import json
from pathlib import Path
import sys
from xml.etree import ElementTree
from zipfile import ZipFile

import manifold3d as mf
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter
import trimesh

PROJECT = Path(__file__).resolve().parents[1]
NAME = "kerstbeker-v1"
TITLE = "Beste"
SUBTITLE = "Kerst Outfit"
# De neutrale STL- en 3MF-schrijver van het bestaande Targa-project.
sys.path.insert(0, str(PROJECT.parent / "porsche-911-targa-1971/cad/printbouw"))
from bestanden import export_print

M, C = mf.Manifold, mf.CrossSection


def union(parts):
    return M.batch_boolean(parts, mf.OpType.Add)


def rounded(w, h, r):
    return C.square((w - 2*r, h - 2*r), True).offset(r, quality=48)


def soften(shape, r):
    return shape.offset(-r).offset(r, quality=32)


def star(radius, ratio=.4, points=4):
    a = np.arange(2*points)*np.pi/points
    r = np.where(np.arange(2*points) % 2, ratio*radius, radius)
    return C(np.column_stack((-r*np.sin(a), r*np.cos(a))))


def inscription(text, width, height):
    font = FontProperties(family="DejaVu Serif", weight="bold")
    path = TextPath((0, 0), text, size=48, prop=font)
    letters = C.even_odd(path.to_polygons())
    x0, y0, x1, y1 = letters.bounds()
    letters = letters.translate((-(x0+x1)/2, -(y0+y1)/2))
    return letters.scale((width/(x1-x0), height/(y1-y0)))


def relief(shape, deep, bevel):
    """Breek de buitenrand van het reliëf om het in één kleur leesbaar te maken."""
    contours = shape.offset(-bevel, quality=12).simplify(.018)
    edge = M.cylinder(bevel, bevel, .01, 12)
    return union([part.extrude(deep-bevel).minkowski_sum(edge)
                  for part in contours.decompose()]).as_original().simplify(.012)


def pedestal():
    # Rechte voorkant voor de tekst. Elke lijst loopt schuin uit naar boven.
    def tier(w, d, z, h, r, inset=0, top=0):
        def layer(i, at):
            return rounded(w-2*i, d-2*i, r-i).extrude(.05).translate((0, 0, at))
        return M.batch_hull([layer(inset, z), layer(0, z+inset),
                             layer(0, z+h-top-.05), layer(top, z+h-.05)])

    foot = tier(110, 82, 0, 8.6, 8, .55, 2.45)
    block = M.batch_hull([rounded(95, 72, 4).extrude(.1).translate((0, 0, 8)),
                          rounded(91, 72, 4).extrude(.1).translate((0, 0, 50.7)),
                          rounded(88, 69, 2.5).extrude(.1).translate((0, 0, 52.4))])

    # Lijst met holle hoeken en een uitsparing voor het pakje.
    border = C.square((84, 39), True)
    for x in (-42, 42):
        for y in (-19.5, 19.5):
            border -= C.circle(4.5, 48).translate((x, y))
    edge = soften(border, .95)
    edge -= edge.offset(-1.65)
    edge = edge.translate((0, 30))
    edge -= C.square((18, 7), True).translate((0, 11))

    text = inscription(TITLE, 34, 10.1).translate((0, 41.1))
    text += inscription(SUBTITLE, 74, 10.5).translate((0, 29.05))
    for sign in (-1, 1):
        text += soften(star(5.2, .5, 5), .32).translate((sign*29.5, 41.2))

    box = rounded(13, 9.3, .7) - rounded(10.3, 6.6, .5)
    box += rounded(2.15, 9.3, .35)
    box += rounded(14.8, 1.85, .45).translate((0, 3.95))
    for sign in (-1, 1):
        loop = C.circle(3.55, 48).scale((1, .61)) - C.circle(1.95, 32).scale((1, .48))
        box += loop.rotate(41*sign).translate((sign*2.35, 6.46))
    text += box.translate((0, 13.8))

    def raised(profile, depth):
        return relief(profile, depth+.4, .265).transform(
            ((1, 0, 0, 0), (0, 0, -1, -35.6), (0, 1, .95, -.4-depth*.95)))
    return union([foot, block, raised(edge, 1.22), raised(text, 1.65)])


# Straal van de buitenkant van de kelk in functie van de hoogte.
RADIUS = PchipInterpolator(
    [78, 82, 86, 91, 98, 106, 115, 126, 141, 153, 163, 168],
    [13.1, 13.95, 16.25, 21, 27.1, 32.2, 36.2, 39.9, 43.9, 46.5, 48, 48.4])


def turned():
    profile = [(0, 52), (26.4, 52), (27, 52.8), (27, 57.4), (26.7, 58.2),
               (25.7, 58.9), (24, 59.4), (21.5, 60.5), (19, 62),
               (17.2, 64), (15.8, 66), (14.5, 69), (13.7, 72), (13.25, 75)]
    profile += [(RADIUS(z), z) for z in np.arange(78, 162.1, 2)]
    profile += [(48.8, 163), (50.2, 164.5), (50.4, 165), (50.4, 167.1),
                (49.95, 167.8), (49.45, 168), (0, 168)]
    inner = [(0, 90), (13.8, 90), (16.15, 91)]
    inner += [(RADIUS(z)-2.5, z) for z in np.arange(94, 164.1, 2)]
    inner += [(45.65, 167.2), (46.35, 168), (46.35, 176), (0, 176)]
    return C.even_odd([profile]).revolve(160), C.even_odd([inner]).revolve(160)


def antler():
    """Maak vloeiende vertakkingen uit taps toelopende, overlappende takken.

    Elk punt is (x, hoogte, straal). Bereken eerst in het vooraanzicht het
    kwadraat van de halve dikte. Rond de oksels af en spiegel om de kelk.
    """
    branches = [
        [(16, 99, 7.3), (34, 112.6, 6), (50, 124.5, 5.6), (63, 137, 5.7),
         (67, 151, 6.15), (63.5, 162.6, 5.5), (56.7, 173.5, 4.86)],
        [(49, 124, 5.35), (53.5, 134, 5.2), (53.95, 141.5, 4.35)],
        [(59, 133.25, 5.6), (73, 143.5, 5.65), (80, 148, 5.3), (84, 152.9, 4.8)],
        [(66, 151, 5.65), (76, 162, 5.1), (76, 172.3, 4.8)]]
    step = .32
    x = np.arange(0, 115, step)
    z = np.arange(0, 215, step)
    depth = np.full((len(x), len(z)), -500.)
    for branch in branches:
        px, pz, pr = np.array(branch).T
        zz = np.linspace(pz[0], pz[-1], int((pz[-1]-pz[0])/.16))
        xx, rr = PchipInterpolator(pz, [px, pr], axis=1)(zz)
        for cx, cz, r in zip(xx, zz, rr):
            a = slice(int((cx-14)/step), int((cx+14)/step))
            b = slice(int((cz-14)/step), int((cz+14)/step))
            d = r*r - (x[a, None]-cx)**2 - (z[None, b]-cz)**2
            np.maximum(depth[a, b], d, out=depth[a, b])
    field = gaussian_filter(depth, 1.75/step) + 1.75**2

    def inside(x, y, z):
        x, z = x/step, z/step
        i, j = int(x), int(z)
        a, b = x-i, z-j
        q = (1-b)*((1-a)*field[i, j]+a*field[i+1, j])
        q += b*((1-a)*field[i, j+1]+a*field[i+1, j+1])
        return q - y*y

    branch = M.level_set(inside, (8, -12, 84, 94, 12, 185), .8).simplify(.038)
    return branch


def decoration(shape, high=1.74):
    """Wikkel een vlak patroon om de kelk. Laat het reliëf schuin omhoog groeien."""
    def bend(v):
        u, h, d = v.T
        z = h + (d-high)*1.3
        r = RADIUS(z) + d
        return np.column_stack((u, -np.sqrt(r*r-u*u), z))

    return relief(shape, high+.5, .47).translate((0, 0, -.5)).refine_to_length(1.45).warp_batch(bend).simplify(.012)


def christmas_tree():
    # De buitenlijn van de boom, met de takken in drie etages.
    right = [(0, 150), (2.8, 145.8), (6.2, 141.6), (12, 137.4),
             (7.4, 136.1), (10.4, 131.7), (15.7, 127.5), (10.7, 126),
             (14.5, 121.7), (19.9, 117.6), (15.1, 115.9), (9.9, 115),
             (4.1, 114.7), (4.1, 109.9)]
    tree = C.even_odd([right+[(-x, z) for x, z in reversed(right[1:])]])
    tree = soften(tree, 1.05)
    tree -= tree.offset(-2.48)
    tree += soften(star(5.4, .47, 5), .48).translate((0, 151.32))
    for x, z, size in [(-27, 144.95, 6.3), (-23, 129, 4.45), (24, 147.1, 4.25)]:
        tree += soften(star(size, .33).scale((1, 1.32)), .43).translate((x, z))
    return decoration(tree)


def slope(field, step, ratio):
    """Laat uitstekende vormen schuin naar de kelk toelopen."""
    height = np.arange(field.shape[1])*step*ratio
    return np.maximum.accumulate((field-height)[:, ::-1], axis=1)[:, ::-1]+height


def wrapped(u, z, radius, front, back, span):
    """Bouw een gebogen reliëf met een eigen voor- en achtervlak op een raster.

    u loopt in de omtrekrichting. De dikte wordt vanaf de referentiestraal
    naar buiten en naar binnen gemeten. Beide vlakken sluiten langs de rand.
    """
    s = u[1]-u[0]

    def distance(x, y, h):
        a, b = (x-u[0])/s, (h-z[0])/s
        i, j = int(a), int(b)
        a, b = a-i, b-j

        def sample(f):
            v0 = (1-a)*f[i, j]+a*f[i+1, j]
            v1 = (1-a)*f[i, j+1]+a*f[i+1, j+1]
            return v0*(1-b) + v1*b

        return min(sample(front)+y, sample(back)-y)

    def bend(v):
        x, y, h = v.T
        a, r = x/radius, radius-y
        return np.column_stack((r*np.sin(a), -r*np.cos(a), h))

    bounds = (u[3], -span, z[3], u[-4], span, z[-4])
    solid = M.level_set(distance, bounds, .64)
    return solid.warp_batch(bend).simplify(.034)


def hat():
    """De bol, de omgeslagen rand en de pompon rusten op de rechter kelkrand."""
    step = .25
    u, z = np.arange(-19, 77, step), np.arange(122, 205, step)
    x, h = u[:, None], z[None, :]

    def sweep(points):
        # Elke doorsnede wordt bepaald door de middellijn en de lokale straal.
        a, b, r = np.array(points).T
        shape = PchipInterpolator(a, [b, r], axis=1)
        field = np.full((len(u), len(z)), -1000.)
        for t in np.arange(a[0], a[-1]+.01, step):
            height, width = shape(t)
            q = width**2-(x-t)**2-(h-height)**2
            np.maximum(field, q, out=field)
        return np.sign(field)*np.sqrt(abs(field))

    crown = sweep([(6, 173, 9.5), (21, 179, 14), (31, 185, 15),
                   (43, 185, 11.6), (51, 179, 8.7), (56, 167, 5.9), (57, 153, 3.8)])
    fold = sweep([(-3, 175.5, 7.6), (9, 175.3, 8.6), (23, 172.6, 8.7),
                  (34, 168.2, 8.5), (39.5, 164.5, 8.1)])
    ball = sweep([(43.9, 149.4, 9.6), (45.9, 149.4, 9.6)])
    crease = 4.4*np.exp(-((x-42+.44*(h-183))/4.1)**2)
    crown_front = 1.05*crown - 5 - crease + np.clip((182-h)*.48, 0, 6)
    crown_front -= 4*np.exp(-((h-174)/7)**2)*np.exp(-((x-21)/18)**2)
    front = np.maximum.reduce([crown_front, fold+2.3, ball+3.45])
    back = np.maximum.reduce([1.05*crown+5, fold-4, ball-2.55])
    front = slope(front, step, 1.12)
    back = slope(back, step, .97)
    # Onder de bovenrand volgt de achterkant de schuine wand. Zo is ook de
    # pompon al vanaf de allereerste laag met de beker verbonden.
    wall = RADIUS(np.minimum(h, 164))
    front = np.maximum(front, np.minimum(wall-47.6, (166-h)*2))
    back = np.maximum(back, np.minimum(48.4-wall, (166-h)*2))

    front = gaussian_filter(front, .46/step)
    back = gaussian_filter(back, .46/step)
    shape = wrapped(u, z, 47, front, back, 22)
    return shape.scale((1, 1, 200/shape.bounding_box()[5]))


def bow():
    """Twee gevouwen lussen met een knoop en twee schuin geknipte linten."""
    step = .20
    u, z = np.arange(-42, 42, step), np.arange(54, 116, step)
    x, h = abs(u[:, None]), z[None, :]
    # De lussen worden breder naar de uiteinden. Twee inkepingen geven
    # een vouw aan weerszijden van het midden van de knoop.
    wide = 5.65 + .28*np.minimum(x, 19.5)
    v = (h-97.2-.064*x)/wide
    q = 1 - abs(v)**2.7 - (np.maximum(x-17.5, 0)/7.6)**2.8
    crease = 4*np.exp(-((v-.08)/.25)**2)*np.exp(-((x-7)/9.3)**2)
    loop = 23.3 + .3*x + 8.5*np.sign(q)*np.sqrt(abs(q)) - crease
    knot = 33+5.5*(1-(x/4.85)**4-abs((h-97.6)/5.65)**3.6)
    # Het lint ligt dichter tegen de steel dan de lussen.
    left = 2.45 + .62*(91-h) + .015*(91-h)**2
    right = 12.2 + 1.12*(91-h) + .025*(91-h)**2
    hem = 71.2 + 6.7*np.maximum(0, 1-abs(x-25.6)/6.7) + .32*(x-20)
    width = np.minimum(x-left, right-x)
    cut = np.minimum(width, h-hem)
    fold = 1.55*np.exp(-((x-left-2.6)/2.8)**2)
    ribbon = 18.2 + .98*(h-71) + fold - 4.25*np.maximum(0, .35-cut)
    ribbon = np.minimum(ribbon, 34 + 3.8*(92.3-h))
    # Geef de onderzijde van de strik vanaf de steel geleidelijk meer diepte.
    surface = np.maximum.reduce([loop, knot, ribbon])
    front = gaussian_filter(slope(surface, step, 1.24), .48/step)
    return wrapped(u, z, 32, front-32, np.full_like(front, 24), 26)


def build():
    body, inside = turned()
    horn = antler()
    pot = union([body, horn, horn.mirror((1, 0, 0)), bow(), christmas_tree()])
    model = union([pot-inside, pedestal(), hat()]).as_original().simplify(.006)
    print(model.status(), model.bounding_box(), model.num_tri(), model.genus(), flush=True)
    assert model.status() == mf.Error.NoError and model.genus() == 0
    return model


def viewer(model):
    """Bewaar de driehoeken met afzonderlijke normalen bij scherpe randen."""
    mesh = model.calculate_normals(34).to_mesh()
    vertices = np.rint(mesh.vert_properties[:, :3]*100).astype("<i2")
    normals = np.rint(mesh.vert_properties[:, 3:6]*127).astype("i1")
    data = mesh.tri_verts.astype("<u4").tobytes() + vertices.tobytes() + normals.tobytes()
    obj = dict(count=len(vertices), indices=mesh.tri_verts.size, data=b64encode(data).decode("ascii"))
    (PROJECT / (NAME+".js")).write_text(
        "// Kijkmodel uit de CAD-bron. Gebruik de STL of 3MF om te printen.\n"
        + "const beker = " + json.dumps(obj) + ";\n")


def verify():
    directory = PROJECT / "print"
    s = trimesh.load_mesh(directory / "stl" / (NAME+".stl"))
    print("Buitenmaten", s.extents, "mm. Gesloten", s.is_volume, "delen", s.body_count,
          "Euler", s.euler_number, "kleinste vlak", min(s.area_faces))
    assert s.is_volume and s.body_count == 1 and s.euler_number == 2
    assert min(s.area_faces) > 0 and s.bounds[0, 2] == 0
    assert np.isclose(s.extents[2], 200) and max(s.extents) <= 225
    with ZipFile(directory / "3mf" / (NAME+".3mf")) as archive:
        root = ElementTree.fromstring(archive.read("3D/3dmodel.model"))
    assert root.get("unit") == "millimeter"
    assert len(root.findall(".//{*}item")) == len(root.findall(".//{*}object")) == 1
    vertices = np.array([[v.get(a) for a in "xyz"]
                         for v in root.iterfind(".//{*}vertex")], dtype=np.float32)
    faces = np.array([[f.get(a) for a in ("v1", "v2", "v3")]
                      for f in root.iterfind(".//{*}triangle")], dtype=np.int32)
    assert np.array_equal(vertices[faces], s.triangles)
    print(len(faces), "driehoeken. STL en 3MF komen overeen.")

    # Controleer op elke laag of alle losse contouren de vorige laag raken.
    solid = M(mf.Mesh(vertices, faces.astype(np.uint32)))
    assert solid.status() == mf.Error.NoError
    for height, layers in ((.24, 833), (.20, 1000)):
        previous = solid.slice(.1)  # eerste laag van 0,20 mm
        for i in range(1, layers):
            current = solid.slice(.2 + (i-.5)*height)
            assert not current.is_empty()
            for region in current.decompose():
                assert not (region ^ previous).is_empty(), (height, i+1, region.bounds())
            previous = current
        print(f"Alle {layers} doorsneden bij {height:.2f} mm sluiten aan.")


if __name__ == "__main__":
    if "--controle" not in sys.argv:
        model = build()
        for ext in ("3mf", "stl"):
            (PROJECT / "print" / ext).mkdir(parents=True, exist_ok=True)
        export_print(PROJECT / "print", NAME, model)
        viewer(model)
    verify()
