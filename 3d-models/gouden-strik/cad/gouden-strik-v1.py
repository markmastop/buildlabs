"""De Gouden Strik v1. Ontwerpmaten en beide printformaten in millimeters."""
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
NAME = "gouden-strik-v1"
TITLE = "BEST GEKLEED"
SUBTITLE = "KERST"
# De neutrale STL- en 3MF-schrijver van het bestaande Targa-project.
sys.path.insert(0, str(PROJECT.parent / "porsche-911-targa-1971/cad/printbouw"))
from bestanden import export_print

M, C = mf.Manifold, mf.CrossSection
GOLD, FIR, COLLAR, SHIRT, RED, FOOT = range(6)
COLOURS = M.reserve_ids(6)


def union(parts):
    return M.batch_boolean(parts, mf.OpType.Add)


def colour(shape, pigment):
    """Bewaar voor de kijker welke vlakken je na het printen kunt schilderen."""
    return shape.as_original(COLOURS + pigment)


def rounded(w, h, r):
    return C.square((w - 2*r, h - 2*r), True).offset(r, quality=48)


def soften(shape, r):
    return shape.offset(-r).offset(r, quality=32)


def star(radius, ratio=.4, points=4):
    a = np.arange(2*points)*np.pi/points
    r = np.where(np.arange(2*points) % 2, ratio*radius, radius)
    return C(np.column_stack((-r*np.sin(a), r*np.cos(a))))


def inscription(text, width, height):
    font = FontProperties(family="DejaVu Sans", weight="bold")
    path = TextPath((0, 0), text, size=48, prop=font)
    letters = C.even_odd(path.to_polygons())
    x0, y0, x1, y1 = letters.bounds()
    letters = letters.translate((-(x0+x1)/2, -(y0+y1)/2))
    return letters.scale((width/(x1-x0), height/(y1-y0)))


def pedestal():
    # Rechte voorkant voor de tekst. Elke lijst loopt schuin uit naar boven.
    def tier(w, d, z, h, r, inset=0, top=0):
        def layer(i, at):
            return rounded(w-2*i, d-2*i, r-i).extrude(.05).translate((0, 0, at))
        return M.batch_hull([layer(inset, z), layer(0, z+inset),
                             layer(0, z+h-top-.05), layer(top, z+h-.05)])

    base = union([tier(110, 84, 0, 5, 14, .6, 1.6),
                  tier(103, 77, 4.7, 4, 10.5, 1.35, 1.4),
                  tier(98, 72, 7.8, 26.4, 8),
                  tier(104, 78, 33.2, 5.8, 11, 3.2, 1.7),
                  tier(96, 70, 38.7, 2.3, 9, 0, 1.6)])
    band = tier(106, 80, 4.6, 1.65, 12, .55, .4)
    crown = tier(105, 79, 36.2, 1.52, 11.5, .82, .35)
    panel = rounded(84, 22.8, 3.5) - rounded(81.8, 20.6, 2.4)
    panel += inscription(TITLE, 75.5, 8.2).translate((0, 4.05))
    panel += inscription(" ".join(SUBTITLE), 29, 5.3).translate((0, -5.35))
    for sign in (-1, 1):
        panel += star(3, .36).translate((sign*20.2, -5.35))
        panel += rounded(12.5, 1.05, .49).translate((sign*31, -5.35))
    label = panel.extrude(1.25).transform(((1, 0, 0, 0), (0, 0, -1, -35.7),
                                         (0, 1, .9, 20.25)))
    return [colour(base, FOOT), colour(band + crown + label, GOLD)]


def lathe(profile, n=180):
    return C.even_odd([profile]).revolve(n)


def stem():
    # Voet van de kelk met 16 licht gedraaide ribben.
    profile = [(0, 40.5), (32, 40.5), (32, 42), (31, 43), (28, 43.5),
               (27, 45), (24, 46), (21, 47.6), (17, 51), (14.5, 55),
               (13, 59), (12.8, 62), (13.7, 64.5), (16, 67), (16, 68),
               (14.8, 69), (14.8, 70), (18.2, 74), (18.2, 75),
               (16, 76.5), (0, 76.5)]
    def ribs(v):
        x, y, z = v.T
        deep = np.interp(z, [45, 50, 60, 67], [0, 1.65, 1.15, 0], left=0, right=0)
        wave = np.sin(8*np.arctan2(y, x)-.055*z)**2
        scale = 1 - deep*wave / np.maximum(1, np.hypot(x, y))
        return np.column_stack((x*scale, y*scale, z))
    turned = lathe(profile, 192).warp_batch(ribs)
    stripe = lathe([(13, 68), (15.6, 68), (16, 68.5), (16, 70.7), (15, 71), (13, 71)])
    return [colour(turned, GOLD), colour(stripe, RED)]


def antler():
    """Maak vloeiende vertakkingen uit taps toelopende, overlappende takken.

    Elk punt is (x, hoogte, straal). Bereken eerst in het vooraanzicht het
    kwadraat van de halve dikte. Rond de oksels af en spiegel om de kelk.
    """
    branches = [
        [(23, 100, 9.2), (42, 116, 8.2), (61, 134, 7.4), (73, 150, 6.7),
         (76, 162, 5.8), (73, 178, 5.1), (66, 196, 3.8)],
        [(49, 122, 6.9), (57, 138, 5.6), (58.8, 149, 4.3), (58, 158, 3.3)],
        [(69, 144, 6.3), (84, 156.5, 5.6), (94, 166, 4.6), (98, 178, 3.4)],
        [(75, 166, 5.4), (84, 179, 4.7), (85.5, 191, 3.25)]]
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
    field = gaussian_filter(depth, 1.55/step) + 1.55**2

    def inside(x, y, z):
        x, z = x/step, z/step
        i, j = int(x), int(z)
        a, b = x-i, z-j
        q = (1-b)*((1-a)*field[i, j]+a*field[i+1, j])
        q += b*((1-a)*field[i, j+1]+a*field[i+1, j+1])
        return q - y*y

    branch = M.level_set(inside, (10, -12, 78, 106, 12, 205), .8).simplify(.038)
    return branch.scale((1, 1, 200/branch.bounding_box()[5]))


def cup():
    # De buitenzijde van de jas heeft van z=110 tot 169 een vaste helling 1:10.
    # De 24 ribben in de kelkbodem lopen geleidelijk in die wand over.
    lower = [(0, 74.6), (15, 74.6), (18.8, 79), (23, 83.5), (30, 90.5),
             (36, 97), (40, 102), (42.5, 106), (44, 110), (44, 111), (0, 111)]

    def petals(v):
        x, y, z = v.T
        wave = np.cos(12*np.arctan2(y, x))**2
        size = np.interp(z, [75, 83, 91, 98, 106, 110], [0, .8, 1.7, 2, 1, 0])
        scale = 1 - size*wave / np.maximum(1, np.hypot(x, y))
        return np.column_stack((x*scale, y*scale, z))

    bowl = lathe(lower, 336).warp_batch(petals)
    belt = lathe([(38, 103.5), (39, 103.5), (45.2, 109.9), (45.2, 110.6),
                  (44.1, 111.6), (38, 111.6)])
    coat = lathe([(0, 109.7), (43.97, 109.7), (50, 170), (0, 170)])
    lip = lathe([(0, 168.5), (49.85, 168.5), (51, 170), (51, 173),
                 (53.5, 176), (53.5, 178), (52.5, 179), (0, 179)])
    ribbon = lathe([(48, 170.4), (51, 170.4), (51.55, 171.1),
                    (51.55, 173.1), (51, 173.6), (48, 173.6)])
    void = lathe([(0, 81), (14.3, 81), (18.8, 85), (27, 93), (33, 100),
                  (37, 105), (40.6, 111), (47, 175), (47, 178),
                  (48, 179), (48, 185), (0, 185)])
    horn = antler()
    pot = union([colour(bowl + belt + lip, GOLD), colour(coat, FIR),
                 colour(ribbon, RED), colour(horn + horn.mirror((1, 0, 0)), GOLD)])
    return pot - colour(void, GOLD)


def badge(shape, high, pigment, tilt=1.22, start=-.35, curve=None):
    """Wikkel een vlak patroon om de jas. Laat het reliëf schuin omhoog groeien."""
    def bend(v):
        u, h, d = v.T
        z = h + tilt*d
        if curve is not None:
            d = d + curve(u, h)*np.maximum(0, d/high)
        r = 44 + (z-110)*.1 + d
        angle = u/48
        return np.column_stack((r*np.sin(angle), -r*np.cos(angle), z))

    relief = shape.extrude(high-start).translate((0, 0, start))
    return colour(relief.refine_to_length(2).warp_batch(bend).simplify(.015), pigment)


def jacket():
    shirt = C.even_odd([[(-28, 168.25), (0, 113), (28, 168.25)]])
    parts = [badge(shirt, .92, SHIRT)]
    lapel = soften(C.even_odd([[(0, 111.7), (26.5, 167), (41, 167),
                               (32, 154), (43, 158), (38, 148), (5, 113)]]), .7)
    for sign in (-1, 1):
        side = lapel.scale((sign, 1))
        parts += [badge(side, 1.95, COLLAR, .88),
                  badge(side-side.offset(-1.25), 2.5, GOLD, .88, 1.55)]
    # Strik met twee plooien per vleugel, een eigen knoop en afgeschuinde onderkant.
    wing = soften(C.even_odd([[(3, 143.5), (23, 133.6), (28, 134),
                               (29.8, 147), (28, 160), (23, 160.3), (3, 150.6)]]), 2)
    def silk(u, h):
        arch = np.maximum(0, 1-((np.abs(u)-17)/12)**2)
        return 1.65*arch*(1-((h-147)/14)**2)

    def centre(u, h):
        return 1.45*(1-(u/6.4)**2)*(1-((h-146.2)/6.75)**2)

    for sign in (-1, 1):
        side = wing.scale((sign, 1))
        crease = C.even_odd([[(5, 146), (20, 141), (11, 145.8), (5, 147.3)]])
        crease += crease.mirror((0, 1)).translate((0, 294))
        folds = soften(crease, .33).scale((sign, 1))
        parts += [badge(side, 4.8, GOLD, 1.14, curve=silk),
                  badge(side.offset(-.95)-folds, 5.9, GOLD, 1.14, 4.4, silk)]
    knot = rounded(12.8, 12.8, 3.4).translate((0, 146.2))
    parts += [badge(knot, 7.2, GOLD, 1.12, curve=centre),
              badge(knot.offset(-.85), 7.95, GOLD, 1.12, 6.9, centre)]
    for h in (122.2, 129.5, 136.8):
        parts.append(badge(C.circle(2.3, 32).translate((0, h)), 2.38, FOOT, 1))
        parts.append(badge(C.circle(1.19, 24).translate((0, h)), 2.94, GOLD, 1, 1.55))
    pocket = C.even_odd([[(35, 130), (41.5, 137.5), (44, 134.5),
                          (50, 138), (49, 129)]])
    parts += [badge(soften(pocket, .55), 1.44, RED),
              badge(rounded(19, 3.3, .85).rotate(6).translate((42, 128)), 2.05, GOLD)]
    return parts


def snow():
    # Sneeuwster op de rug, met kleine fonkelsterren rondom.
    arm = rounded(2.65, 25, 1.2).translate((0, 11))
    for sign in (-1, 1):
        twig = rounded(2.25, 11, 1).rotate(-sign*45)
        arm += twig.translate((sign*3.2, 15.6))
    flake = C.circle(4, 6)
    for i in range(6):
        flake += arm.rotate(i*60)
    pattern = flake.translate((0, 138.5))
    for u, h, r in [(32, 139, 5), (42, 152, 3.65), (45, 125, 3.4),
                    (59, 144, 5), (79, 158, 3.8), (83, 122, 3.8),
                    (97, 148, 4), (95, 137, 2.3)]:
        for sign in (-1, 1):
            pattern += star(r).translate((sign*u, h))
    brooch = flake.scale((.42, .42)).translate((-40, 131))
    return badge(pattern, 1.22, GOLD).rotate((0, 0, 180)) + badge(brooch, 1.5, GOLD)


def build():
    model = union([*pedestal(), *stem(), cup(), *jacket(), snow()]).simplify(.005)
    print(model.status(), model.bounding_box(), model.num_tri(), model.genus(), flush=True)
    assert model.status() == mf.Error.NoError and model.genus() == 0
    return model


def viewer(model):
    """Bewaar dezelfde driehoeken met afzonderlijke normalen bij scherpe randen."""
    mesh = model.calculate_normals(34).to_mesh()
    vertices = np.rint(mesh.vert_properties[:, :3]*100).astype("<i2")
    normals = np.rint(mesh.vert_properties[:, 3:6]*127).astype("i1")
    assert len(vertices) < 65536
    pigments = np.array(mesh.run_original_id) - COLOURS
    counts = np.diff(mesh.run_index)
    assert set(pigments) == set(range(6)) and np.all(pigments[1:] >= pigments[:-1])
    groups = [int(sum(counts[pigments == i])) for i in range(6)]
    data = vertices.tobytes() + mesh.tri_verts.astype("<u2").tobytes() + normals.tobytes()
    obj = dict(count=len(vertices), groups=groups, data=b64encode(data).decode("ascii"))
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
    previous = solid.slice(.1)
    for i in range(1, 1000):
        current = solid.slice(.1 + i*.2)
        assert not current.is_empty()
        for region in current.decompose():
            assert not (region ^ previous).is_empty(), f"Vrijliggende vorm op laag {i+1}"
        previous = current
    print("Alle 1.000 doorsneden bij 0,20 mm sluiten aan.")


if __name__ == "__main__":
    if "--controle" not in sys.argv:
        model = build()
        for ext in ("3mf", "stl"):
            (PROJECT / "print" / ext).mkdir(parents=True, exist_ok=True)
        export_print(PROJECT / "print", NAME, model)
        viewer(model)
    verify()
