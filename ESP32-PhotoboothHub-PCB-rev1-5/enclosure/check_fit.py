"""Check the enclosure against a KiCad STEP exported with origin 0x0mm."""
import FreeCAD as App
from pathlib import Path
import sys
import Import
import Part
from din_clip import check_clips
from photobooth_case import BOARD_BOTTOM, DEST, box

# XY limits include the mated plug courtyard. J1 uses a larger project envelope.
# Each solid sweeps the accessible space from the top of its header/holder.
ACCESS = {
    'J1': (14.5, 31.2, 28.9, 54, 25),
    'J2': (15.89, 29.67, 12.25, 25.30, 22),
    'J3': (37.21, 61.15, 12.25, 25.30, 22),
    'J4': (68.69, 92.63, 12.25, 25.30, 22),
    'J5': (100.17, 124.11, 12.25, 25.30, 22),
    'J8': (27.65, 46.85, 129.37, 147.55, 20.8),
    'J7': (50.65, 69.85, 129.37, 147.55, 20.8),
    'J6': (88.15, 110.85, 129.37, 147.55, 20.8),
    'F1': (32.4, 41, 38.2, 56, 20),
    'F2': (42.9, 51.1, 38.2, 56, 20),
    'F3': (67.6, 75.8, 38.2, 56, 20),
    'F4': (93.6, 101.8, 38.2, 56, 20),
}


def volume_check(name, a, b):
    if a.BoundBox.intersect(b.BoundBox):
        volume = a.common(b).Volume
        if abs(volume) > 0.001:
            raise ValueError(f'{name}: common volume {volume:.3f} mm³')


def is_article(obj,code):
    # FreeCAD renumbers purely numeric suffixes for duplicate STEP products.
    # Check dimensions as well as product family before assigning labels.
    if not hasattr(obj,'Shape') or not obj.Label.startswith('Weidmueller_'):
        return False
    if code not in ('1930600000','1501860000','1502060000'):
        return code in obj.Label
    width, length = {'1501860000':(12.16,31.8), '1502060000':(22.32,31.8),
                      '1930600000':(15.24,31.8)}[code]
    b=obj.Shape.optimalBoundingBox(False)
    return abs(b.XLength-width) < .02 and abs(b.ZLength-length) < .02


def check_power_plugs(step_path, parts):
    """Use actual placements and full rectangular withdrawal envelopes."""
    doc = App.newDocument('PlugClearance')
    try:
        Import.insert(str(step_path), doc.Name)
        groups = [
            ('1930600000', '1929930000', ['J1']),
            ('2445180000', '1501860000', ['J2', 'J8', 'J7']),
            ('2496200000', '1501960000', ['J6']),
            ('2496210000', '1502060000', ['J3', 'J4', 'J5']),
        ]
        placed = {}
        def get_parts(code, count):
            shapes = [o.Shape for o in doc.Objects if is_article(o,code)]
            if len(shapes) != count:
                print([o.Label for o in doc.Objects if 'Weid' in o.Label or code in o.Label])
                raise ValueError(f'Expected {count} parts for {code}, got {len(shapes)}')
            return sorted(shapes, key=lambda a: a.BoundBox.XMin)

        for head, lead, refs in groups:
            for ref, header, plug in zip(refs, get_parts(head, len(refs)), get_parts(lead, len(refs))):
                p = plug.optimalBoundingBox(False)
                h = header.optimalBoundingBox(False)
                x1, x2, y1, y2, _ = ACCESS[ref]
                if abs(p.Center.x-h.Center.x) > .05:
                    raise ValueError(f'{ref} header and cable plug are misaligned')
                if ref in ('J8', 'J6', 'J7'):
                    assert abs(p.YMax - h.YMax) < .1 and p.YMin < h.YMin - 3
                else:
                    assert abs(p.YMin - h.YMin) < .1 and p.YMax > h.YMax + 3
                assert abs(p.ZMin - (h.ZMax - (15.5 if ref == 'J1' else 8.35))) < .05
                if not (x1 < p.XMin < p.XMax < x2 and y1 < -p.YMax < -p.YMin < y2):
                    raise ValueError(f'{ref} outside aperture {p}')
                sweep = box(p.XMin, p.XMax, -p.YMax, -p.YMin, p.ZMin + BOARD_BOTTOM, 100)
                for label, obj in parts.items():
                    volume_check(f'{ref} withdrawal / {label}', obj, sweep)
                for label in ('F1', 'F2', 'F3', 'F4'):
                    volume_check(f'{ref} withdrawal / {label}', box(*ACCESS[label], 100), sweep)
                for other, (prior, other_h) in placed.items():
                    volume_check(f'{ref} withdrawal / {other}', prior, sweep)
                    volume_check(f'{ref} withdrawal / {other} header', other_h, sweep)
                    volume_check(f'{other} withdrawal / {ref} header',
                                 box(h.XMin, h.XMax, -h.YMax, -h.YMin, BOARD_BOTTOM, h.ZMax+BOARD_BOTTOM), prior)
                placed[ref] = (sweep, box(h.XMin, h.XMax, -h.YMax, -h.YMin, BOARD_BOTTOM, h.ZMax+BOARD_BOTTOM))
                print(f'{ref} plug XY {p.XMin:.2f}..{p.XMax:.2f} / {-p.YMax:.2f}..{-p.YMin:.2f} mm, height above PCB {p.ZMax-1.6:.2f}')
        # Check both edges of all four mated cable housings in the upper row.
        for ref in ('J2','J3','J4','J5'):
            p = placed[ref][0].BoundBox
            assert abs(p.YMax + 12.55) < .02 and abs(p.YMin + 24.75) < .02
        for a,b in [('J1','J2'), ('J1','J3'), ('J2','J3'), ('J3','J4'), ('J4','J5'), ('J8','J7')]:
            gap = placed[a][0].distToShape(placed[b][0])[0]
            print(f'{a}/{b} withdrawal gap {gap:.2f} mm')
            assert gap > 1
        for a,b in [('J1','F1'), ('J3','F2'), ('J4','F3'), ('J5','F4')]:
            gap = placed[a][0].distToShape(box(*ACCESS[b], 100))[0]
            print(f'{a}/{b} conservative access gap {gap:.2f} mm')
            assert gap > 0  # ACCESS already includes handling allowance.
        # Measure actual placed fuse holders separately from service corridors.
        holders = [o.Shape for o in doc.Objects if o.Label.startswith('Fuseholder_Blade_Mini_Keystone_') and hasattr(o, 'Shape')]
        assert len(holders)==4, [o.Label for o in doc.Objects if 'Fuse' in o.Label]
        for (ref,fuse), holder in zip([('J1','F1'),('J3','F2'),('J4','F3'),('J5','F4')],
                                      sorted(holders,key=lambda h:h.BoundBox.XMin)):
            h=holder.optimalBoundingBox(False)
            distance=placed[ref][0].distToShape(box(h.XMin,h.XMax,-h.YMax,-h.YMin,BOARD_BOTTOM,100))[0]
            print(f'{ref}/{fuse} holder XY gap {distance:.2f} mm')
            assert distance > .5, (ref,fuse,distance)
    finally:
        App.closeDocument(doc.Name)


def check(step_path):
    doc = App.openDocument(str(DEST/'Photobooth-DIN.FCStd'))
    parts = {obj.Label: obj.Shape for obj in (doc.Tray, doc.Frame, doc.Cover)}
    pcb = Part.read(str(step_path))
    pcb.translate(App.Vector(0, 0, BOARD_BOTTOM))
    solids = pcb.Solids
    if not solids:
        raise ValueError('The board STEP is empty.')
    # An enclosure check at the wrong STEP origin could otherwise pass vacuously.
    board = max(solids, key=lambda s: s.BoundBox.XLength*s.BoundBox.YLength)
    b = board.BoundBox
    assert all(abs(a-e) < 0.05 for a, e in zip(
        (b.XMin, b.XMax, b.YMin, b.YMax, b.ZMin),
        (12, 128, -144.5, -15, BOARD_BOTTOM))), b
    assert 1.40 <= b.ZLength <= 1.65, b  # STEP substrate excludes outer copper and mask.
    replaced = 0
    for i, solid in enumerate(solids):
        if not solid.isValid() or solid.Volume < 1e-6:
            # The Olimex assembly includes a degenerate part. Enclose it on all axes.
            b = solid.BoundBox
            solid = Part.makeBox(b.XLength+0.02, b.YLength+0.02, b.ZLength+0.02,
                                 App.Vector(b.XMin-0.01, b.YMin-0.01, b.ZMin-0.01))
            replaced += 1
        for label, part in parts.items():
            volume_check(f'PCB solid {i} / {label}', part, solid)
    access = {name: box(x1, x2, y1, y2, z, 90)
              for name, (x1, x2, y1, y2, z) in ACCESS.items()}
    access['RJ45'] = box(126.4, 160, 67, 92, 14, 39)
    for name, corridor in access.items():
        for label, part in parts.items():
            volume_check(f'{name} / {label}', part, corridor)
    check_clips(doc.Tray.Shape, solids)
    check_power_plugs(step_path, parts)
    print(f'{len(solids)} board solids checked, {replaced} conservative substitutes. '
          f'{len(access)} service corridors clear.')


if __name__ == '__main__':
    check(Path(sys.argv[1]).resolve())
