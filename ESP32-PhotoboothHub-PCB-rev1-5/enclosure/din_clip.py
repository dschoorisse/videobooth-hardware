"""Print two identical side-laid TH35 clips. Run with FreeCAD Python.
The profile is in (u,t) in mm. +u points down the PCB and +t towards the wall.
"""
import FreeCAD as App
import MeshPart
import Part
from photobooth_case import (DEST, CLIP_COLUMNS, CLIP_ROWS, FLOOR,
                             BOARD_BOTTOM, cylinder, box)

V = App.Vector
WIDTH = 13.0
PILOT = 2.50
DEPTH = 6.6
PITCH = 30.0
FACE = 18.0
RAIL = 35.0
LIP = 1.0
HEIGHT = 7.5
SLOT = 1.40
SCREW = 8.0
# Rigid top hook, twin seating lands, rounded spring root and lead-in ramp.
# The semicircle between the lists is tangent to both sides of the flexure gap.
OUTER = [
    (-20.7,0), (20.8,0), (20.8,1.3), (19.8,2.3), (19.8,16.5),
    (21.2,17.9), (24.4,17.9), (25.7,19.2), (25.7,22.1), (24.5,23.3),
    (18.9,23.3), (15.9,20.05), (15.9,FACE+SLOT), (18.2,FACE+SLOT), (18.2,2.6)]
INNER = [
    (17.0,2.6), (17.0,7.8), (16.6,9), (16.6,17.75), (16.35,FACE),
    (12.3,FACE), (12.3,10), (10,7.4), (-10,7.4), (-12,10), (-12,FACE),
    (-17.9,FACE), (-17.9,FACE+SLOT), (-15.65,FACE+SLOT), (-15.65,21.0),
    (-16.45,21.8), (-20,21.8), (-21.0,20.8), (-21.0,0.3), OUTER[0]]


def din_clip(x, y):
    def point(pair):
        u,t = pair
        return V(x-WIDTH/2, -y-u, -t)

    def lines(points):
        return [Part.makeLine(point(a),point(b)) for a,b in zip(points,points[1:])]

    root = Part.Arc(point(OUTER[-1]),point((17.6,2)),point(INNER[0])).toShape()
    wire = Part.Wire(lines(OUTER)+[root]+lines(INNER))
    clip = Part.Face(wire).extrude(V(WIDTH,0,0))
    # A thin cord through the eye can be pulled down from below the enclosure.
    eye = Part.makeCylinder(1.7,WIDTH+2,V(x-WIDTH/2-1,-y-22.6,-20.6),V(1,0,0))
    clip = clip.cut(eye)
    for u in (-PITCH/2,PITCH/2):
        clip = clip.cut(cylinder(x,y+u,PILOT,-DEPTH,0.1))
        lead = Part.makeCone(PILOT/2,1.62,0.37,V(x,-y-u,-0.36))
        clip = clip.cut(lead)
    assert clip.isValid() and len(clip.Solids)==1
    return clip.Solids[0]


def rail_gauge(y):
    # Simplified TS 35 x 7.5 x 1 section, square bends for interference checks.
    def strip(u0,u1,t0,t1):
        return box(4,136,y+u0,y+u1,-FACE-t1,-FACE-t0)
    rail = strip(-13.5,13.5,HEIGHT-LIP,HEIGHT)
    for sign in (-1,1):
        rail = rail.fuse(strip(*sorted([sign*12.5,sign*13.5]),0,HEIGHT-LIP))
        rail = rail.fuse(strip(*sorted([sign*13.5,sign*RAIL/2]),0,LIP))
    return rail.removeSplitter()


def check_clips(tray, solids=()):
    y = sum(CLIP_ROWS)/2
    assert CLIP_ROWS==[y-PITCH/2,y+PITCH/2] and 0<SCREW-FLOOR<DEPTH
    assert 18.2>RAIL/2 and 17.9>RAIL/2 and SLOT>LIP
    assert 15.9<RAIL/2 and 15.65<RAIL/2
    gauge = rail_gauge(y)
    assert gauge.isValid() and len(gauge.Solids)==1
    for x in CLIP_COLUMNS:
        clip = din_clip(x,y)
        assert abs(clip.common(gauge).Volume)<.001
        assert abs(clip.common(tray).Volume)<.001
        assert clip.BoundBox.ZMin>-(FACE+HEIGHT)
        for row in CLIP_ROWS:
            # Intentional thread engagement excluded. Check floor holes, seat,
            # full pilot length, head and the actual solder-side geometry.
            bore = cylinder(x,row,3.75,-.1,FLOOR+.1)
            assert abs(tray.common(bore).Volume)<.001
            pilot = cylinder(x,row,PILOT-.01,-DEPTH,0)
            assert abs(clip.common(pilot).Volume)<.001
            head = cylinder(x,row,5.3,FLOOR,FLOOR+2.1)
            assert abs(tray.common(head).Volume)<.001
            for solid in solids:
                if head.BoundBox.intersect(solid.BoundBox):
                    assert abs(head.common(solid).Volume)<.001
    print('Two clips, four bores and screw heads clear. TH35 nominal static fit.')
    print('Hook overlap %.2f / %.2f mm, lip play %.2f mm, wall clearance %.2f mm.'
          %(RAIL/2-15.65,RAIL/2-15.9,SLOT-LIP,FACE+HEIGHT+clip.BoundBox.ZMin))


def export():
    doc = App.openDocument(str(DEST/'Photobooth-DIN.FCStd'))
    check_clips(doc.Tray.Shape)
    App.closeDocument(doc.Name)
    part = din_clip(0,0)
    part.exportStep(str(DEST/'DIN-clip.step'))
    part.rotate(V(),V(0,1,0),-90)
    bb = part.BoundBox
    part.translate(V(-bb.XMin,-bb.YMin,-bb.ZMin))
    mesh = MeshPart.meshFromShape(Shape=part,LinearDeflection=.025,
                                  AngularDeflection=.12,Relative=False)
    assert mesh.isSolid() and mesh.countComponents()==1
    assert abs(mesh.Volume/part.Volume-1)<.001
    mesh.write(str(DEST/'DIN-clip.stl'))
    print('Side-laid mesh:',mesh.BoundBox,mesh.CountFacets,'triangles')


if __name__=='__main__':
    export()
