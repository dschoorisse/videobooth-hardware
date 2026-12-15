"""Generate the orientation models with FreeCAD Python. Dimensions in mm.
Weidmueller BLT family drawing C 16018, SL 5.08HC/180B datasheets.
Local +Y faces the PCB top. Pin 1 is at X=Y=0. Internal details schematic.
"""
import FreeCAD as App
import Part
import math
import re
from pathlib import Path
V=App.Vector
DIR=Path(__file__).resolve().parents[1]/'Photobooth.3dshapes'
ORANGE=(1.0,0.325,0.028)
SIDE=(.88,.21,.014)
METAL=(.80,.79,.73)
CONTACT=(.77,.61,.31)
DARK=(.12,.13,.14)

def block(x,y,z,dx,dy,dz):
    return Part.makeBox(dx,dy,dz,V(x,y,z))

def bar(x,y,z,r,h):
    return Part.makeCylinder(r,h,V(x,y,z))

def prism(x0,x1,coords):
    pts=[V(x0,i,j) for i,j in coords]
    return Part.Face(Part.makePolygon(pts+[pts[0]])).extrude(V(x1-x0,0,0))

def soften(s,r):
    return s.makeFillet(r,[e for e in s.Edges if e.BoundBox.ZLength>1.0])

def write(article,parts):
    # AP214 face colours, also when exported without a GUI document.
    filename=DIR/('Weidmueller_'+article+'_Dimensional.step')
    shape=Part.makeCompound([s for s,_ in parts])
    assert shape.isValid()
    for i,(s,_) in enumerate(parts):
        for other,_ in parts[:i]:
            if s.BoundBox.intersect(other.BoundBox):
                assert abs(s.common(other).Volume)<.0001,article
    shape.exportStep(str(filename))
    text=filename.read_text(encoding='latin1')
    faces=re.findall(r'^#(\d+) = ADVANCED_FACE',text,re.M)
    colors=[rgb for s,rgb in parts for face in s.Faces]
    assert len(faces)==len(colors),(len(faces),len(colors))
    ctx=re.search(r'#(\d+) = \( GEOMETRIC_REPRESENTATION_CONTEXT',text)[1]
    seq=max(map(int,re.findall(r'^#(\d+) =',text,re.M)))+1
    extra=[]
    def add(content):
        idx=seq+len(extra)
        extra.append(f'#{idx} = {content};\n')
        return '#'+str(idx)
    styles={}
    items=[]
    for f,rgb in zip(faces,colors):
        if rgb not in styles:
            col=add("COLOUR_RGB('',%s,%s,%s)" % rgb)
            fil=add("FILL_AREA_STYLE_COLOUR('',"+col+")")
            fa=add("FILL_AREA_STYLE('',("+fil+"))")
            sa=add('SURFACE_STYLE_FILL_AREA('+fa+')')
            side=add("SURFACE_SIDE_STYLE('',("+sa+"))")
            usage=add('SURFACE_STYLE_USAGE(.BOTH.,'+side+')')
            styles[rgb]=add('PRESENTATION_STYLE_ASSIGNMENT(('+usage+'))')
        items.append(add("STYLED_ITEM('colour',("+styles[rgb]+"),#"+f+")"))
    add("MECHANICAL_DESIGN_GEOMETRIC_PRESENTATION_REPRESENTATION('',("+','.join(items)+"),#"+ctx+")")
    text=text[:text.rindex('ENDSEC;')]+''.join(extra)+'ENDSEC;\nEND-ISO-10303-21;\n'
    filename.write_text(text,encoding='latin1')
    restored=Part.read(str(filename))
    assert restored.isValid() and abs(restored.Volume-shape.Volume)<.01
    print(article,'solids',len(restored.Solids),restored.optimalBoundingBox(False))
    return restored

def header(n,article):
    span=(n-1)*5.08
    shell=soften(block(-3.42,-3.8,0,span+6.84,8.43,12),.36)
    shell=shell.cut(block(-2.66,-2.89,3.35,span+5.32,6.17,10))
    pins=[]
    for i in range(n):
        x=i*5.08
        shell=shell.cut(block(x-1.2,3.1,3.35,2.4,.74,10))
        shell=shell.cut(bar(x,0,-.05,.635,3.55))
        post=bar(x,0,-4.5,.60,13.8)
        post=post.fuse(Part.makeCone(.60,.34,1,V(x,0,9.3)))
        pins.append((post,METAL))
    # A shallow mark on the long wall facing the plug screws.
    shell=shell.cut(block(-.46,4.35,1.5,.92,.35,11))
    return write(article,[(shell,ORANGE)]+pins)

def plug(n,article):
    span=(n-1)*5.08
    # 31.8 total length, 8.4 insertion. 12.2 in Y with the contact row
    # 3.8 mm from the cable side. The screw heads face +Y in top view.
    body=prism(-2.54,span+2.54,[(-3.8,12),(-3.8,30.05),(-3.25,30.8),(-1.9,30.8),
                                      (-1.4,34.4),(0,35.4),(5.5,35.4),(6.45,34.75),
                                      (7.7,30.8),(8.4,30.8),(8.4,12)])
    metal=[]
    for i in range(n):
        x=i*5.08
        tongue=soften(block(x-2.37,-2.60,3.6,4.74,5.2,8.41),.85)
        tongue=tongue.fuse(block(x-.86,2.4,3.61,1.72,.97,8.41))
        tongue=tongue.cut(bar(x,0,3.4,1.15,8.25))
        body=body.fuse(tongue)
        body=body.fuse(bar(x,0,27,2.28,8.4))
        body=body.cut(bar(x,0,24,1.67,12)).cut(Part.makeCone(1.67,2.04,.8,V(x,0,34.6)))
        body=body.cut(bar(x,4.98,30.5,1.83,6.2))
        body=body.cut(block(x-1.55,7.98,15,3.1,.56,6.2))
        screw=bar(x,4.98,32.2,1.59,2.25)
        slot=block(x-2,4.65,33.78,4,.65,1)
        slot.rotate(V(x,4.98,0),V(0,0,1),24)
        metal.extend([(screw.cut(slot),METAL),(bar(x,4.98,30.55,1.66,1.64),DARK),
                      (bar(x,0,25.4,1.51,5.5).cut(bar(x,0,25.85,1.25,5.15)),CONTACT),
                      (bar(x,0,3.88,1.09,7.45).cut(bar(x,0,3.72,.77,7.71)),METAL)])
    for end in (-3.55,span+2.53):
        for yy in (-3.2,2.5):
            body=body.fuse(block(end,yy,12.5,1.02,1.3,17))
    body=body.removeSplitter()
    return write(article,[(body,ORANGE)]+metal)

if __name__=='__main__':
    for n,h,f in [(2,'2445180000','1501860000'),(4,'2496210000','1502060000')]:
        male=header(n,h)
        female=plug(n,f)
        assert male.common(female).Volume<.001

