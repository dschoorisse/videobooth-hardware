"""Create the inspection assembly from a KiCad STEP with user origin 0x0mm."""
import FreeCAD as App
from pathlib import Path
import sys
from zipfile import ZipFile, is_zipfile
from tempfile import TemporaryDirectory
from shutil import copyfile
import Import
import Part
from photobooth_case import (BOARD_BOTTOM, CLIP_COLUMNS, CLIP_ROWS, DEST, FLOOR,
                            FRAME_SCREWS, LID_SCREWS, PCB_HOLES, TOP, cylinder)

V = App.Vector

from din_clip import din_clip


def screw(x, y, seat, length, diameter, head, height):
    # Smooth nominal shank and a recessed drive for assembly visualisation.
    shank = cylinder(x, y, diameter, seat-length, seat)
    cap = cylinder(x, y, head, seat, seat+height)
    a = Part.makeBox(head*0.52, 0.60, 0.65, V(x-head*0.26, -y-0.30, seat+height-0.6))
    b = a.copy()
    b.rotate(V(x, -y, 0), V(0, 0, 1), 90)
    return cap.fuse(shank).cut(a.fuse(b))


def is_article(obj,code):
    if not hasattr(obj,'Shape') or obj.TypeId!='App::Part' or obj.Label.startswith('DE_BLF'):
        return False
    dims={'1930600000':(15.24,31.8),'1929930000':(15.24,41.15),
          '1146730000':(13.36,15.2),'1146750000':(18.44,15.2),'1146780000':(23.52,15.2),
          '1943580000':(10.16,20.05),'1943590000':(15.24,20.05),'1943600000':(20.32,20.05)}
    b=obj.Shape.optimalBoundingBox(False)
    return all(abs(x-y)<0.02 for x,y in zip((b.XLength,b.ZLength),dims[code]))


def assemble(step):
    doc = App.openDocument(str(DEST/'Photobooth-DIN.FCStd'))
    doc.Frame.Visibility=False
    doc.Frame.Label='Aansluitframe BLT (verborgen)'
    alt_frame=doc.addObject('Part::Feature','FrameBLZP')
    alt_frame.Shape=Part.read(str(DEST/'BLZP'/'Aansluitframe-BLZP.step'))
    alt_frame.Label='Aansluitframe BLZP'
    alt_frame.Visibility=True
    existing = {o.Name for o in doc.Objects}
    Import.insert(str(step.resolve()), doc.Name)
    roots = [o for o in doc.RootObjects if o.Name not in existing and hasattr(o, 'Shape') and not o.Shape.isNull()]
    if not roots:
        raise ValueError('The board STEP contains no geometry')
    # STEP import order varies. J3, J4 and J5 run left to right on the board.
    led_outputs = ('J3 FRONT', 'J4 PRINTER', 'J5 DOWN')
    for number, refs, role in [('1146730000', ('J2 FRONT AUX', 'J8 BUTTON', 'J7 CAMERA'), 'printdeel'),
                               ('1943580000', ('J2 FRONT AUX', 'J8 BUTTON', 'J7 CAMERA'), 'stekker'),
                               ('1146750000', ('J6 DMX',), 'printdeel'),
                               ('1943590000', ('J6 DMX',), 'stekker'),
                               ('1930600000', ('J1 IN',), 'printdeel'),
                               ('1929930000', ('J1 IN',), 'stekker'),
                               ('1146780000', led_outputs, 'printdeel'),
                               ('1943600000', led_outputs, 'stekker')]:
        found = [o for o in doc.Objects if is_article(o,number)]
        if len(found) != len(refs):
            raise ValueError(f'Expected {len(refs)} parts for {number}, found {len(found)}')
        for ref, obj in zip(refs, sorted(found, key=lambda o: o.Shape.BoundBox.XMin)):
            obj.Label = f'{ref} - {role} {number}'
    pcb = doc.addObject('App::Part', 'Board')
    pcb.Label = 'Gemonteerde PCB'
    for obj in roots:
        pcb.addObject(obj)
    pcb.Placement.Base = V(0, 0, BOARD_BOTTOM)

    def group(name, label, shapes):
        part = doc.addObject('Part::Feature', name)
        part.Label = label
        part.Shape = Part.makeCompound(shapes)
        assert not part.Shape.isNull() and part.Shape.isValid()

    centre = sum(CLIP_ROWS)/len(CLIP_ROWS)
    group('Clips', 'Geprinte TH35-clips (2x)', [din_clip(x, centre) for x in CLIP_COLUMNS])
    group('ClipScrews', 'DIN-clipschroeven', [screw(x, y, FLOOR, 8, 3, 5.3, 2.1)
                                              for x in CLIP_COLUMNS for y in CLIP_ROWS])
    group('PCBScrews', 'PCB-schroeven', [screw(x, y, BOARD_BOTTOM+1.6, 8, 3, 5.3, 2.1)
                                         for x, y in PCB_HOLES])
    group('FrameScrews', 'Vier frameschroeven', [screw(x, y, TOP, 8, 3, 5.5, 3) for x, y in FRAME_SCREWS])
    group('CoverScrews', 'Twee luikschroeven', [screw(x, y, TOP, 8, 3, 5.5, 3) for x, y in LID_SCREWS])
    # Inserts are smooth annuli; the mating thread is suppressed on both parts.
    group('Inserts', 'M3-inserts', [cylinder(x, y, 4, TOP-2.6-5, TOP-2.6).cut(
          cylinder(x, y, 3.05, TOP-2.6-5.1, TOP-2.5)) for x, y in FRAME_SCREWS + LID_SCREWS])
    doc.recompute()
    filename = 'Photobooth-DIN-met-PCB-rev1-5-BLZP.FCStd'
    with TemporaryDirectory(dir=DEST) as temp:
        staged = Path(temp)/filename
        try:
            doc.saveAs(str(staged))
        except OSError:
            # FreeCAD 1.1 on Windows can leave a complete FCStd archive under its
            # temporary name if finalising the save fails. Only accept that archive.
            candidates = [f for f in Path(temp).glob(filename + '.*') if is_zipfile(f)]
            if len(candidates) != 1:
                raise
            with ZipFile(candidates[0]) as archive:
                if archive.testzip() is not None or 'Document.xml' not in archive.namelist():
                    raise
                contents = archive.read('Document.xml')
                if any(('name="' + name + '"').encode() not in contents
                       for name in ('Board', 'Tray', 'Frame', 'Cover', 'Clips', 'Inserts')):
                    raise
            staged = candidates[0]
        App.closeDocument(doc.Name)
        copyfile(staged, DEST/'BLZP'/filename)


if __name__ == '__main__':
    assemble(Path(sys.argv[1]))

