"""Geometrie voor de v8-achtersteven en servoplaat, in millimeters."""
import json
from pathlib import Path

import cadquery as cq

from aandrijving.build import P, block, in_ship, on_axis, upright

HERE = Path(__file__).resolve().parent
PARAMETERS = json.loads((HERE / 'parameters.json').read_text())
SERVO_X, SERVO_Y, PLATE_Z = PARAMETERS['stern']['servo_plate']
MOUNT_Y = (SERVO_Y - 16, SERVO_Y + 16)
RUDDER_X = 23
RUDDER_BORE = 5.4


def embedded_support(blank, hull):
    # Snijd de buitenkant weg en laat 0,6 mm overlap aan de binnenwand
    # voor een verbonden kraag of rib zonder uitstulping aan de buitenkant.
    return max(
        blank.cut(hull.translate((0, 0, -0.6))).Solids(),
        key=lambda solid: solid.Center().z,
    )


def servo_rail(hull, y):
    # Het naadvlak staat op het bed. Richting spiegel groeit de rib
    # geleidelijk uit de romp omhoog tot het vlak voor de servoplaat.
    rail = cq.Workplane('XZ', origin=(0, y + 4.5, 0)).polyline([
        (108, 0), (205, 0), (205, 10), (157, PLATE_Z),
        (143, PLATE_Z), (108, 23),
    ]).close().extrude(9).val()
    support = embedded_support(rail, hull)
    return support.cut(upright(SERVO_X, y, PLATE_Z - 8, 2.6, 9))


def servo_plate():
    plate = block(119, 181, 14, 56, PLATE_Z, PLATE_Z + 3.5)
    plate = plate.cut(block(129, 171, 24.25, 45.75, PLATE_Z - 1, PLATE_Z + 5))
    for y in MOUNT_Y:
        plate = plate.cut(upright(SERVO_X, y, PLATE_Z - 1, 3.4, 6))
    return plate.clean()


def fit_stern(original, joint, rear_deck, hatch):
    sleeve = P['doorvoerbus']
    sleeve_start, sleeve_length = sleeve['begin_u'], sleeve['lengte']
    sleeve_bore = in_ship(on_axis(sleeve_start - 10, sleeve_length + 10.5, 12.2))
    sleeve_envelope = in_ship(on_axis(sleeve_start, sleeve_length, sleeve['diameter']))

    rudder_bore = upright(RUDDER_X, 0, 43, RUDDER_BORE, 28)
    rudder_tube = upright(RUDDER_X, 0, 46, 5, 23)
    collar = embedded_support(upright(RUDDER_X, 0, 44, 11, 14), original)
    rails = [servo_rail(original, y) for y in MOUNT_Y]
    for support in (collar, *rails):
        assert support.intersect(original).Volume() > 1, 'onvoldoende aansluiting op romp'

    hull = original.fuse(collar, *rails).cut(sleeve_bore, rudder_bore).clean()
    assert sleeve_envelope.intersect(hull).Volume() < .001
    assert rudder_tube.intersect(hull).Volume() < .001
    seam = block(212, 228, -87, 87, -1, 108)
    added = hull.cut(original)
    removed = original.cut(hull)
    assert added.intersect(seam).Volume() < .001
    assert removed.intersect(seam).Volume() < .001
    assert removed.cut(sleeve_bore, rudder_bore).Volume() < .001
    for hole in (sleeve_bore, rudder_bore):
        assert original.intersect(hole).Volume() > 1
        assert hull.intersect(hole).Volume() < .001

    for obstacle in (joint, rear_deck, hatch):
        assert added.intersect(obstacle).Volume() < .001
    tube = P['stevenbuis']
    assert added.intersect(in_ship(on_axis(tube['begin_u'], tube['lengte'], tube['diameter']))).Volume() < .001

    plate = servo_plate()
    # Reserve voor het huis, met de volle catalogushoogte onder de flens.
    body = block(129.6, 170.4, 24.95, 45.05, PLATE_Z + 3.5 - 38.8, PLATE_Z + 4)
    assert body.intersect(plate).Volume() < .001
    assert body.intersect(hull).Volume() < .001
    assert plate.intersect(hull).Volume() < .001
    assert all(plate.distance(rail) < .001 for rail in rails)
    extraction = block(119, 181, 14, 56, PLATE_Z, 110)
    assert extraction.intersect(rear_deck).Volume() < .001
    return hull, plate
