"""Rectangular DIN enclosure for the PhotoboothHub rev. 1.5. Run with FreeCAD Python."""
import FreeCAD as App
from itertools import combinations
from pathlib import Path
import math
import MeshPart
import Part

DEST = Path(__file__).resolve().parent
V = App.Vector

# Dimensions in millimetres. XY follows KiCad's component-side view, Y down.
LEFT, RIGHT, FRONT, BACK = 3.5, 136.5, 6.0, 151.0
PCB_HOLES = [(20, 58.4), (120, 53), (24, 131), (116, 131)]
FRAME_SCREWS = [(8.1, FRONT+4.6), (131.9, FRONT+4.6), (8.1, 146.4), (131.9, 146.4)]
LID_SCREWS = [(15, 65.5), (125, 122.8)]
CLIP_COLUMNS, CLIP_ROWS = [47.0, 93.0], [63.0, 93.0]
FLOOR, BOARD_BOTTOM, SEAM = 2.8, 10.0, 17.0
WALL, ROOF_BOTTOM, ROOF = 2.6, 40.0, 2.6
TOP = ROOF_BOTTOM + ROOF
INSERT_BORE, INSERT_DEPTH = 4.0, 7.0


def box(x1, x2, y1, y2, z1, z2):
    return Part.makeBox(x2-x1, y2-y1, z2-z1, V(x1, -y2, z1))


def cylinder(x, y, dia, bottom, top):
    return Part.makeCylinder(dia/2, top-bottom, V(x, -y, bottom))


def editable_document():
    doc = App.newDocument('PhotoboothDIN')
    sizes = doc.addObject('Spreadsheet::Sheet', 'Maten')
    for row, (title, alias, value) in enumerate([
        ('Insertboorgat', 'InsertDiameter', INSERT_BORE),
        ('Diepte insertboring', 'InsertDiepte', INSERT_DEPTH),
        ('Schroefboring in PCB-steun', 'SteunBoring', 2.5),
        ('Vrijgat voor M3-schroeven', 'M3Vrijgat', 3.4),
        ('Boorgat DIN-clip', 'ClipBoring', 3.8),
        ('Breedte opening J2 t/m J5', 'RijBreedte', 111.8),
        ('Breedte ventilatiesleuven', 'VentilatieBreedte', 2.5),
    ], 1):
        sizes.set(f'A{row}', title)
        sizes.set(f'B{row}', f'{value} mm')
        sizes.setAlias(f'B{row}', alias)
    sizes.setColumnWidth('A', 220)

    def feature(kind, name, label):
        obj = doc.addObject('Part::'+kind, name)
        obj.Label = label
        obj.Visibility = False
        return obj

    def block(label, x1, x2, y1, y2, z1, z2):
        obj = feature('Box','Blok',label)
        obj.Length, obj.Width, obj.Height = x2-x1, y2-y1, z2-z1
        obj.Placement.Base = V(x1,-y2,z1)
        return obj

    def rounded(label, x1, x2, y1, y2, z1, z2, r):
        raw = block(label+' · afmetingen', x1,x2,y1,y2,z1,z2)
        obj = feature('Fillet','Afronding',label)
        obj.Base = raw
        obj.Edges = [(i,r,r) for i in [1,3,5,7]]  # Vertical edges of a Part::Box.
        return obj

    def post(label,x,y,dia,z1,z2,diameter_alias=None):
        obj = feature('Cylinder','Cilinder',label)
        obj.Radius, obj.Height = dia/2, z2-z1
        obj.Placement.Base = V(x,-y,z1)
        if diameter_alias:
            obj.setExpression('Radius','Maten.'+diameter_alias+' / 2')
        return obj

    def cut(label, body, tool, name='Uitsnijding'):
        obj = feature('Cut',name,label)
        obj.Base, obj.Tool, obj.Refine = body, tool, True
        return obj

    def join(label, *parts):
        obj = feature('MultiFuse','Vereniging',label)
        obj.Shapes, obj.Refine = list(parts), True
        return obj

    def shell(label,z1,z2,opening_bottom,opening_top):
        outer = rounded(label+' buitenkant',LEFT,RIGHT,FRONT,BACK,z1,z2,3.8)
        inner = rounded(label+' binnenkant',LEFT+WALL,RIGHT-WALL,FRONT+WALL,BACK-WALL,
                        opening_bottom,opening_top,1.2)
        return cut(label,outer,inner)

    def insert(label,x,y):
        bore = post(label,x,y,INSERT_BORE,ROOF_BOTTOM-INSERT_DEPTH,ROOF_BOTTOM+1,'InsertDiameter')
        bore.setExpression('Placement.Base.z', f'{ROOF_BOTTOM} mm - Maten.InsertDiepte')
        bore.setExpression('Height', 'Maten.InsertDiepte + 1 mm')
        return bore

    base = shell('Bodembak',0,SEAM,FLOOR,SEAM+1)
    for x in CLIP_COLUMNS:
        for y in CLIP_ROWS:
            base = cut('DIN-clipboring',base,post('Doorvoer DIN-clip',x,y,3.8,-1,FLOOR+1,'ClipBoring'))
    for i,(x,y) in enumerate(PCB_HOLES,1):
        label=f'PCB-steun H{i}'
        base=join(label,base,post(label+' buitenmaat',x,y,7,FLOOR-.2,BOARD_BOTTOM))
        base=cut(label+' geboord',base,post(label+' boorgat',x,y,2.5,BOARD_BOTTOM-7.2,BOARD_BOTTOM+1,'SteunBoring'))
    for i,(x,y) in enumerate(FRAME_SCREWS,1):
        label=f'Hoekpaal {i}'
        base=join(label,base,post(label+' buitenmaat',x,y,7.6,FLOOR-.2,ROOF_BOTTOM))
        base=cut(label+' met insertboring',base,insert(label+' insert',x,y))

    frame=shell('Aansluitframe buitenrand',SEAM,TOP,SEAM-1,ROOF_BOTTOM)
    for label,x1,x2,y1,y2 in [('Voeding, LEDs en zekeringen',10.2,130.2,19.5,57.7),
                               ('Stekkerruimte J2 t/m J5',14.1,125.9,9.4,25),
                               ('Shutdown en camerarelais',22,75.5,128.35,148.7),
                               ('DMX',83,117,128.35,148.7),('Serviceluik',9,131,60.6,127.3)]:
        opening=rounded(label,x1,x2,y1,y2,ROOF_BOTTOM-1,TOP+1,2.5 if label=='Serviceluik' else 2)
        if label=='Stekkerruimte J2 t/m J5':
            opening.Base.setExpression('Length','Maten.RijBreedte')
        frame=cut('Opening '+label,frame,opening)
    for x,y in FRAME_SCREWS:
        frame=cut('Vrijloop hoekpaal',frame,post('Uitsparing voor hoekpaal',x,y,8.4,SEAM-1,ROOF_BOTTOM))
        frame=cut('Framebevestiging',frame,post('Vrijgat frame',x,y,3.4,ROOF_BOTTOM-1,TOP+1,'M3Vrijgat'))
    ethernet=block('Maatvoering ethernetopening',RIGHT-WALL-1,RIGHT+1,65.8,94,13.3,ROOF_BOTTOM-.1)
    tray=cut('Basis',base,ethernet,'Tray')
    frame=cut('Ethernetopening frame',frame,ethernet)
    for y1,y2 in [(58.4,63.8),(124.1,128.35)]:
        frame=join('Oplegrand serviceluik',frame,block('Maatvoering oplegrand',8.7,131.3,y1,y2,ROOF_BOTTOM-2.2,ROOF_BOTTOM))
    for i,(x,y) in enumerate(LID_SCREWS,1):
        edge_y=59.0 if y<90 else 128.5
        frame=join('Steun luikschroef',frame,block('Verbinding met frame',x-3.8,x+3.8,min(y,edge_y),max(y,edge_y),ROOF_BOTTOM-8,ROOF_BOTTOM),
                   post('Bus luikschroef',x,y,7.6,ROOF_BOTTOM-8,ROOF_BOTTOM))
        frame=cut('Aansluitframe' if i==2 else 'Boring luikschroef',frame,insert('Smeltinsert luik',x,y),
                  'Frame' if i==2 else 'Uitsnijding')
    lid=rounded('Serviceluik buitenmaat',9.4,130.6,61,126.9,ROOF_BOTTOM,TOP,2.1)
    for x,y in LID_SCREWS:
        lid=cut('Bevestiging serviceluik',lid,post('Vrijgat luik',x,y,3.4,ROOF_BOTTOM-1,TOP+1,'M3Vrijgat'))
    for i,y in enumerate((70,75.2,80.4,106,111.2,116.4),1):
        z1,z2=ROOF_BOTTOM-1,TOP+1
        mid=block('Ventilatiesleuf recht deel',60,98,y-1.25,y+1.25,z1,z2)
        mid.setExpression('Width','Maten.VentilatieBreedte')
        mid.setExpression('Placement.Base.y',f'-{y} mm - Maten.VentilatieBreedte / 2')
        slot=join(f'Ventilatiesleuf {i}',mid,post('Linker sleufeinde',60,y,2.5,z1,z2,'VentilatieBreedte'),
                  post('Rechter sleufeinde',98,y,2.5,z1,z2,'VentilatieBreedte'))
        lid=cut('Deksel' if i==6 else f'Luik met sleuf {i}',lid,slot,'Cover' if i==6 else 'Uitsnijding')
    doc.recompute()
    for part in (tray,frame,lid):
        part.Visibility=True
    return doc


def export_print_parts(doc, destination):
    parts = (doc.Tray,doc.Frame,doc.Cover)
    shapes = [obj.Shape for obj in parts]
    assert all(s.isValid() and len(s.Solids) == 1 for s in shapes)
    assert all(a.common(b).Volume < 0.001 for a,b in combinations(shapes,2))
    for obj,shape in zip(parts,shapes):
        name,label=obj.Name,obj.Label

        printable = shape.copy()
        if name != 'Tray':
            printable.rotate(V(), V(1, 0, 0), 180)
        bounds = printable.BoundBox
        printable.translate(V(-bounds.XMin, -bounds.YMin, -bounds.ZMin))
        mesh = MeshPart.meshFromShape(Shape=printable, LinearDeflection=0.075,
                                      AngularDeflection=math.radians(12), Relative=False)
        assert mesh.isSolid()
        mesh.write(str(destination/(label+'.stl')))


def export():
    doc = editable_document()
    export_print_parts(doc, DEST)
    doc.recompute()
    doc.saveAs(str(DEST/'Photobooth-DIN.FCStd'))
    App.closeDocument(doc.Name)


if __name__ == '__main__':
    export()
