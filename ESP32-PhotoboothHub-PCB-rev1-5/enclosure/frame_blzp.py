"""Build the optional BLZP access frame in FreeCAD. No edits to the PCB or base."""
from pathlib import Path
import math
import FreeCAD as App
import Part
import MeshPart
from photobooth_case import BOARD_BOTTOM, SEAM, TOP, DEST, box

V = App.Vector

def make_frame(doc, folder):
    # Relieve locally. Preserve the corner posts and a 1.4 mm outer wall.
    shape = doc.Frame.Shape.copy()
    for x1,x2,y1,y2 in [(14.7,30.9,7.4,22), (36.8,61.6,7.4,22),
                         (68.3,93.1,7.4,22), (99.8,124.6,7.4,22),
                         (29.2,45.3,140,149.6), (52.2,68.3,140,149.6),
                         (88.8,110.2,140,149.6)]:
        cutter = box(x1,x2,y1,y2,SEAM-1,TOP+1)
        shape = shape.cut(cutter.makeFillet(1.5,[e for e in cutter.Edges if e.BoundBox.ZLength>1]))
    shape = shape.removeSplitter()
    assert shape.isValid() and len(shape.Solids) == 1
    for part in [doc.Tray,doc.Cover]:
        assert abs(part.Shape.common(shape).Volume)<.001
    out = shape.copy()
    out.rotate(V(), V(1,0,0),180)
    b = out.BoundBox
    out.translate(V(-b.XMin,-b.YMin,-b.ZMin))
    mesh = MeshPart.meshFromShape(Shape=out,LinearDeflection=.075,
                                  AngularDeflection=math.radians(12),Relative=False)
    assert mesh.isSolid()
    mesh.write(str(folder/'Aansluitframe-BLZP.stl'))
    shape.exportStep(str(folder/'Aansluitframe-BLZP.step'))
    return shape

if __name__ == '__main__':
    appdoc = App.openDocument(str(DEST/'Photobooth-DIN.FCStd'))
    dest = DEST/'BLZP'
    dest.mkdir(exist_ok=True)
    make_frame(appdoc,dest)
    App.closeDocument(appdoc.Name)
