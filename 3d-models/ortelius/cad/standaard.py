"""Genereer de twee Ortelius-stalzadels uit de bestaande v5-rompgeometrie."""
import json
from pathlib import Path

import cadquery as cq
import trimesh

from aandrijving.build import in_ship, normalize_step, on_axis, ship_part

HERE = Path(__file__).resolve().parent
OUT = HERE / 'standaard'
PARAMETERS = json.loads((HERE / 'parameters.json').read_text())
DRIVE = json.loads((HERE / 'aandrijving/maten.json').read_text())

FOOT_LENGTH = 76
FOOT_WIDTH = 196
SADDLE_LENGTH = 44
KEEL_HEIGHT = 42
PAD_THICKNESS = 2
SIDE_ALLOWANCE = 0.8
RIM_HEIGHT = 76
POSITIONS = (('achter', 310, '01_romp_2', (89,)), ('voor', 620, '01_romp_3', (87, 93)))


def hull_half_width(hull, x, z):
    # Meet de buitenkant over de volle breedte, ook waar de romp hol is.
    scan_z = max(z, 0.0001)
    line = cq.Edge.makeLine((x, -100, scan_z), (x, 100, scan_z))
    return hull.intersect(line).BoundingBox().ymax


def pocket_ring(hull, x):
    levels = [0, 8, 20, 35, 52.5]
    points = [
        (hull_half_width(hull, x, z) + SIDE_ALLOWANCE, KEEL_HEIGHT - PAD_THICKNESS + z)
        for z in levels
    ]
    return (
        cq.Workplane('YZ', origin=(x, 0, 0))
        .polyline([(-y, z) for y, z in points[::-1]] + points)
        .close().val()
    )


def make_saddle(hull, center, marks):
    # De vernauwing loopt vanaf de voet 45° naar binnen, zodat de vorm
    # op zijn vlakke voet geprint kan worden.
    foot = FOOT_LENGTH / 2
    neck = SADDLE_LENGTH / 2
    outline = [
        (-foot, 0), (foot, 0), (foot, 8), (neck, 24),
        (neck, RIM_HEIGHT), (-neck, RIM_HEIGHT), (-neck, 24), (-foot, 8),
    ]
    blank = (
        cq.Workplane('XZ', origin=(center, 0, 0))
        .polyline(outline).close().extrude(FOOT_WIDTH / 2, both=True).val()
    )
    foot_rounding = (
        cq.Workplane('XY', origin=(center, 0, 0))
        .box(FOOT_LENGTH, FOOT_WIDTH, RIM_HEIGHT, centered=(True, True, False))
        .edges('|Z').fillet(6).val()
    )
    rings = [pocket_ring(hull, center + dx) for dx in (-neck - 1, 0, neck + 1)]
    pocket = cq.Solid.makeLoft(rings, ruled=True)
    saddle = blank.intersect(foot_rounding).cut(pocket)
    # Eén punt voor achter, twee voor voor. De punten staan aan de boegzijde.
    for y in marks:
        dot = cq.Solid.makeCylinder(1.6, 2, cq.Vector(center + 14, y, RIM_HEIGHT - 1))
        saddle = saddle.cut(dot)
    return saddle.clean()


def export(name, saddle):
    bounds = saddle.BoundingBox()
    flat = saddle.translate((-bounds.xmin, -bounds.ymin, 0))
    step = OUT / f'ortelius-v7-standaard-{name}.step'
    stl = step.with_suffix('.stl')
    cq.exporters.export(flat, str(step))
    normalize_step(step)
    cq.exporters.export(flat, str(stl), tolerance=0.025, angularTolerance=0.10)
    mesh = trimesh.load_mesh(stl)
    assert mesh.is_volume and len(mesh.split()) == 1, name
    assert max(mesh.extents) <= PARAMETERS['max_print_size'], name
    assert abs(mesh.bounds[0, 2]) < 0.001, name
    assert abs(mesh.volume / saddle.Volume() - 1) < 0.005, name
    return tuple(round(float(v), 2) for v in mesh.extents)


def main():
    OUT.mkdir(exist_ok=True)
    for name, center, part, marks in POSITIONS:
        hull = ship_part(part)
        saddle = make_saddle(hull, center, marks)
        assert saddle.isValid() and len(saddle.Solids()) == 1, name
        raised_hull = hull.translate((0, 0, KEEL_HEIGHT))
        assert saddle.intersect(raised_hull).Volume() < 0.001, name
        gap = saddle.distance(raised_hull)
        assert 1.2 < gap <= PAD_THICKNESS + 0.001, (name, gap)
        dimensions = export(name, saddle)
        print(f'{name}: {dimensions} mm, kleinste vrije afstand tot romp {gap:.2f} mm')

    prop = DRIVE['schroef']
    depth = prop['voorlopige_bladzone']
    sweep = in_ship(on_axis(-depth / 2, depth, prop['diameter']))
    for name, part in [('roer', ship_part('56_roerblad')), ('schroefzone', sweep)]:
        clearance = KEEL_HEIGHT + part.BoundingBox().zmin
        assert clearance > 40, (name, clearance)
        print(f'{name}: {clearance:.2f} mm boven tafel')


if __name__ == '__main__':
    main()
