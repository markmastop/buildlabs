"""Werk de ingebedde 3D-kijkmodellen bij uit de assemblage-STEP.

Gebruik vanuit de projectmap, na build.py: python CAD/kijkmodel.py [onderdeel ...]
Geef onderdeelnamen mee om die opnieuw te tesselleren. Nodig bij kleine wijzigingen
(zoals raammaten) die binnen de volumemarge van same_geometry vallen.
Bijgewerkt worden kaart.html (homepagekaart), bekijken.html en het ingebedde
kijkmodel in index.html. Ze delen één geometrieblok met twee varianten: de
actuele versie en de vorige versie ter vergelijking. Ongewijzigde onderdelen
houden hun bestaande meshdata; de vorige versie verwijst daar dan naar.

Viewercoördinaten: X - L/2, Y = export-Y, Z - 95 mm (rompdek op Z=-95).
"""
from pathlib import Path
import base64
import gzip
import html
import json
import re
import sys

import cadquery as cq
import numpy as np

R = Path(__file__).resolve().parents[1]
P = json.loads((R / 'CAD/parameters.json').read_text())
VERSION = P['version']
OFFSET = np.array([-P['measured']['length'] / 2, 0, -95.0])
FORCE = set(sys.argv[1:])
BLOB = re.compile(r'(<script type="application/json" class="sl-geometry">)(.*?)(</script>)', re.S)


def decode(part):
    v = np.frombuffer(base64.b64decode(part['v16']), dtype='<i2').reshape(-1, 3) / 100
    key = 'f32' if 'f32' in part else 'f16'
    f = np.frombuffer(base64.b64decode(part[key]), dtype='<u4' if key == 'f32' else '<u2').reshape(-1, 3)
    return v, f


def volume(v, f):
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
    return float(np.einsum('ij,ij->i', a, np.cross(b, c)).sum() / 6)


def encode(name, solid, roof, base):
    vertices, triangles = solid.tessellate(.05, .3)
    v = np.array([(p.x, p.y, p.z) for p in vertices]) + OFFSET
    q = np.round(v * 100)
    assert np.abs(q).max() < 32767, name
    f = np.array(triangles, dtype=np.uint32)
    part = dict(name=name, roof=roof, base=base, v16=base64.b64encode(q.astype('<i2').tobytes()).decode())
    if len(v) < 65536:
        part['f16'] = base64.b64encode(f.astype('<u2').tobytes()).decode()
    else:
        part['f32'] = base64.b64encode(f.astype('<u4').tobytes()).decode()
    return part


def same_geometry(old, solid):
    v, f = decode(old)
    bb = solid.BoundingBox()
    lo = np.array([bb.xmin, bb.ymin, bb.zmin]) + OFFSET
    hi = np.array([bb.xmax, bb.ymax, bb.zmax]) + OFFSET
    if np.abs(v.min(0) - lo).max() > .03 or np.abs(v.max(0) - hi).max() > .03:
        return False
    return abs(volume(v, f) - solid.Volume()) <= .003 * solid.Volume() + 1


def build_variants(old_variants):
    first = next(iter(old_variants))
    resolved = {first: old_variants[first]}
    for key in old_variants:
        if key != first:
            resolved[key] = [old_variants[first][p['ref']] if 'ref' in p else p for p in old_variants[key]]
    # Opnieuw draaien binnen dezelfde versie: vergelijk dan met de versie daarvoor.
    previous = first if first != VERSION else next(k for k in old_variants if k != VERSION)
    # Bestaande meshdata per naam, uit alle varianten (de actuele eerst).
    pool = {}
    for key in [first] + [k for k in resolved if k != first]:
        for p in resolved[key]:
            pool.setdefault(p['name'], []).append(p)
    prev_parts = {p['name']: p for p in resolved[previous]}
    controle = json.loads((R / 'controle.json').read_text())
    assembled = [p for p in controle['parts'] if p['assembled']]
    solids = cq.importers.importStep(str(R / f'STEP/SL109_{VERSION}_assemblage.step')).solids().vals()
    assert len(solids) == len(assembled)
    current, reused, changed = [], {}, []
    for record, solid in zip(assembled, solids):
        name = record['part']
        old = None if name in FORCE else next((p for p in pool.get(name, []) if same_geometry(p, solid)), None)
        if old is not None:
            reused[id(old)] = len(current)
            current.append(old)
            if old is not prev_parts.get(name):
                changed.append(name)
        else:
            changed.append(name)
            part = encode(name, solid, record['roof'], record['measured_base'])
            old = prev_parts.get(name)
            if old is not None and 'logoEdges' in old:
                # Het logo-reliëf zelf is ongewijzigd: de lijntekening blijft geldig.
                part = dict(list(part.items())[:3] + [('logoEdges', old['logoEdges'])] + list(part.items())[3:])
            current.append(part)
    before = [dict(ref=reused[id(p)]) if id(p) in reused else p for p in resolved[previous]]
    print('kijkmodel', VERSION, 'tegenover', previous, '· nieuw of gewijzigd:', ', '.join(changed),
          '· vervallen:', ', '.join(n for n in prev_parts if n not in {r['part'] for r in assembled}) or '-')
    return previous, {VERSION: current, previous: before}


# Teksten in de viewer die per versie meeschuiven. Een tekst moet aanwezig zijn, oud of al
# bijgewerkt (bij opnieuw draaien binnen dezelfde versie).
def texts(previous):
    assert (previous, VERSION) == ('v20', 'v21'), 'werk de viewerteksten bij voor deze versiestap'
    return [
        ("variants.v19=variants.v19.map(p=>('ref' in p)?variants.v20[p.ref]:p);",
         "variants.v20=variants.v20.map(p=>('ref' in p)?variants.v21[p.ref]:p);"),
        ('data-variant="v20" aria-pressed="true">V20</button>', 'data-variant="v21" aria-pressed="true">V21</button>'),
        ('data-variant="v19" aria-pressed="false">Vergelijk v19</button>', 'data-variant="v20" aria-pressed="false">Vergelijk v20</button>'),
        (re.compile(r"'Vorige versie v(?:19|20) · [^']*'"),
         "'Vorige versie v20 · lage, brede ramen in het onderdekhuis'"),
        (re.compile(r"'V(?:19|20) · [^']*'"),
         "'V20 · lage, brede ramen in het onderdekhuis'"),
        (re.compile(r"'(?:Gebogen schoorsteenkap|Smalle hoge ramen)[^·']*· voorbeeldromp uitsluitend visueel, niet opgemeten'"),
         "'Smalle hoge ramen, gebogen schoorsteenkap, schuine vlotnis · voorbeeldromp uitsluitend visueel, niet opgemeten'"),
        ("variant='v20'", "variant='v21'"),
        ("variant==='v20'", "variant==='v21'"),
        ('Volledige opbouw v20', 'Volledige opbouw v21'),
        ('Smit-Lloyd 109 volledig model v20', 'Smit-Lloyd 109 volledig model v21'),
        ('Smit Lloyd 109 Volledig V20', 'Smit Lloyd 109 Volledig V21'),
        ('sl109-volledig-v20', 'sl109-volledig-v21'),
        (re.compile(r'aria-label="Volledige draaibare opbouw v2[01]\.[^"]*"'),
         'aria-label="Volledige draaibare opbouw v21. De ramen in het onderdekhuis zijn smal en hoog en zitten hoger '
         'in de wand. De schoorstenen hebben een gebogen kap met een bult aan de voorkant en een naad eronder, '
         'zonder logo. De nis voor het reddingsvlot heeft schuine einden. Het onderdekhuis volgt de echte opbouw: '
         'vlak blok aan de brede arm, rechte U-bodem, armuiteinden die binnen schuin naar buiten lopen, armuiteinden '
         'R8 en voorblokken R6. Trap met getrapte kast, twee achterkasten en de deur met patrijspoort staan erop. '
         'Stuurhutwand 55 mm hoog, voetlengte 90 mm, breedte 136 mm. Vergelijk met v20. Stuurhutmaten en '
         'detailvormen zijn proefmaten uit fotoverhoudingen."'),
    ]


def update_source(src, blob, previous):
    m = BLOB.search(src)
    assert m, 'geen geometrieblok'
    body = src[:m.start(2)] + '\0BLOB\0' + src[m.end(2):]
    for old, new in texts(previous):
        if isinstance(old, re.Pattern):
            body, n = old.subn(new, body)
        else:
            n = body.count(old) or body.count(new)
            body = body.replace(old, new)
        assert n >= 1, ('tekst niet gevonden', str(old)[:60])
    rest = body.replace('p.v16', '')
    assert not re.search(r'[vV]1[6-9]', rest), 'oude versie in tekst'
    return body.replace('\0BLOB\0', blob)


def main():
    kaart = (R / 'kaart.html').read_text()
    old = json.loads(gzip.decompress(base64.b64decode(json.loads(BLOB.search(kaart).group(2))['gzip'])))
    previous, variants = build_variants(old)
    packed = gzip.compress(json.dumps(variants, separators=(',', ':')).encode(), 9, mtime=0)
    blob = json.dumps({'gzip': base64.b64encode(packed).decode()})
    (R / 'kaart.html').write_text(update_source(kaart, blob, previous))
    for name, attr in [('bekijken.html', 'data-srcdoc'), ('index.html', 'srcdoc')]:
        page = (R / name).read_text()
        m = re.search(attr + r'="(.*?)"', page, re.S)
        src = update_source(html.unescape(m.group(1)), blob, previous)
        page = page[:m.start(1)] + html.escape(src, quote=True) + page[m.end(1):]
        (R / name).write_text(page)
    print('bijgewerkt: kaart.html, bekijken.html, index.html ·', len(blob), 'tekens geometrie')


if __name__ == '__main__':
    main()
