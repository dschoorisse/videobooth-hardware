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
    'J1': (11, 34.45, 33.75, 57, 25),
    'J8': (15.89, 29.67, 12.25, 28.45, 22),
    'J3': (37.21, 61.15, 21.25, 37.45, 22),
    'J4': (64.87, 96.45, 21.95, 38.55, 22),
    'J5': (96.35, 127.93, 21.95, 38.55, 22),
    'J2': (27.65, 46.85, 129.37, 147.55, 20.8),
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


def check_power_plugs(step_path, parts):
    # Read the placed STEP products, so moving a footprint or changing its
    # mating model also changes this check. FreeCAD Y is opposite to KiCad Y.
    doc = App.newDocument('PowerPlugClearance')
    try:
        Import.insert(str(step_path), doc.Name)
        def shape(article):
            matches = [o for o in doc.Objects if article in o.Label and hasattr(o, 'Shape')]
            if len(matches) != 1:
                raise ValueError(f'Expected one placed STEP product for {article}, got {len(matches)}')
            return matches[0].Shape

        main_shape = shape('1718481')
        main, aux = main_shape.optimalBoundingBox(False), shape('1501860000').optimalBoundingBox(False)
        main_header = shape('1720576').optimalBoundingBox(False)
        aux_header = shape('2445180000').optimalBoundingBox(False)
        gap = aux.YMin - main.YMax
        # A separating Y plane persists over the full Z stroke in either direction.
        if min(gap, aux.YMin-main_header.YMax, aux_header.YMin-main.YMax) < 6:
            raise ValueError(f'Insufficient J1/J8 withdrawal space. Plug-to-plug gap {gap:.2f} mm')
        for ref, b in [('J1', main), ('J8', aux)]:
            sweep = box(b.XMin, b.XMax, -b.YMax, -b.YMin, b.ZMin+BOARD_BOTTOM, 100)
            for label, part in parts.items():
                volume_check(f'{ref} full withdrawal / {label}', part, sweep)
        print(f'J1/J8 plug-to-plug Y clearance over the full vertical stroke: {gap:.2f} mm.')
        def led_row(article):
            parts = [o.Shape for o in doc.Objects if article in o.Label and hasattr(o, 'Shape')]
            if len(parts) != 3:
                raise ValueError(f'Expected three LED parts {article}, got {len(parts)}')
            return sorted(parts, key=lambda s: s.BoundBox.XMin)

        j3, j4, j5 = led_row('1502060000')
        front_header, printer_header, down_header = led_row('2496210000')
        for ref, plug, header in [('J3', j3, front_header), ('J4', j4, printer_header),
                                  ('J5', j5, down_header)]:
            p, h = plug.optimalBoundingBox(False), header.optimalBoundingBox(False)
            x1, x2, y1, y2, _ = ACCESS[ref]
            if abs(p.Center.x - h.Center.x) > .05 or abs(p.YMin - h.YMin) > .05:
                raise ValueError(f'{ref} header and plug are misaligned')
            if not (x1 < p.XMin < p.XMax < x2 and y1 < -p.YMax < -p.YMin < y2):
                raise ValueError(f'{ref} plug falls outside its access opening')
        gap45 = j5.BoundBox.XMin - j4.BoundBox.XMax
        if gap45 < 1:
            raise ValueError(f'J4/J5 plug gap is {gap45:.2f} mm')
        print(f'J4/J5 plug-to-plug X clearance: {gap45:.2f} mm.')
        # The separate ACCESS corridors retain additional housing clearance.
        # Also check access with adjacent plugs and blade fuses fitted.
        for ref, part, neighbors in [
            ('J3', j3, ['J1', 'J8', 'J4', 'F1', 'F2']),
            ('J4', j4, ['J3', 'J5', 'F2', 'F3', 'F4']),
            ('J5', j5, ['J4', 'F4']),
            ('J8', shape('1501860000'), ['J1', 'J3']),
        ]:
            bounds = part.optimalBoundingBox(False)
            sweep = box(bounds.XMin, bounds.XMax, -bounds.YMax, -bounds.YMin,
                        bounds.ZMin+BOARD_BOTTOM, 100)
            for label, obj in parts.items():
                volume_check(f'{ref} withdrawal / {label}', obj, sweep)
            for other in neighbors:
                volume_check(f'{ref} withdrawal / {other}', box(*ACCESS[other], 100), sweep)
        volume_check('J3 header / J1 plug', front_header, main_shape)
        def projected_x(part):
            rotated = part.copy()
            rotated.rotate(App.Vector(), App.Vector(0, 0, 1), -30)
            return rotated.optimalBoundingBox(False)
        diagonal_gap = projected_x(j3).XMin - projected_x(main_shape).XMax
        if diagonal_gap < 1:
            raise ValueError(f'J1/J3 diagonal clearance is {diagonal_gap:.2f} mm')
        print(f'J1/J3 diagonal separating gap over the full vertical stroke: {diagonal_gap:.2f} mm.')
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
