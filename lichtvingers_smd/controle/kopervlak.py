"""Indicatie spanningsval over uitsluitend de twee kopervlakken. Python met Pillow, NumPy en SciPy."""
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy import sparse
from scipy.ndimage import label
from scipy.sparse.linalg import spsolve
import re,csv
base=Path(__file__).resolve().parent
pcb=(base.parent/'lichtvingers_smd.kicad_pcb').read_text(encoding="utf-8")
rows=list(csv.DictReader((base/'positiecontrole.csv').open()))
via_re=r'(?ms)^\t\(via\n(.*?)^\t\)'
vias=[tuple(map(float,re.search(r'\(at ([\d.]+) ([\d.]+)',v).groups())) for v in re.findall(via_re,pcb) if '(net "GND")' in v]
def calc(plane,step):
    mask=Image.new("1",(int(176/step),int(106/step)))
    draw=ImageDraw.Draw(mask)
    def xy(x,y):return round((x-62)/step),round((y-45)/step)
    def rect(x,y,a,b):draw.rectangle([xy(x-a/2,y-b/2),xy(x+a/2,y+b/2)],fill=1)
    for pol in re.findall(r'(?ms)^\t\t\(filled_polygon\n(.*?)^\t\t\)',pcb):
        if '(layer "'+plane+'")' in pol:
            draw.polygon([xy(float(x),float(y)) for x,y in re.findall(r'\(xy ([\d.]+) ([\d.]+)\)',pol)],fill=1)
    top=plane=='F.Cu'
    load=[]
    for r in rows:
        if not r['Ref'].startswith('D'):continue
        x,y=float(r['X_mm']),float(r['Y_mm'])
        u,v=float(r['Pin1_X_mm']),float(r['Pin1_Y_mm'])
        if top:
            # Voedingspad 4 ligt diagonaal tegenover pad 1.
            load.append((2*x-u,2*y-v))
        else:
            g=(u,2*y-v)
            w=min(vias,key=lambda p:(p[0]-g[0])**2+(p[1]-g[1])**2)
            assert np.hypot(w[0]-g[0],w[1]-g[1]) < 2.1
            load.append(w)
    assert len(set(load))==98
    if top:
        for xx in (99,210):rect(xx,138.18,1.27,2.92)
        taps=[(99,y) for y in (137.7,138.18,138.66)]
    else:
        taps=[p for p in vias if p[1]>136 and p[0]<93]
        assert len(taps)==6
    regions,_=label(np.asarray(mask))
    connected=regions==regions[xy(*taps[0])[::-1]]
    assert not connected[0,0]
    n=int(connected.sum())
    ids=np.full(connected.shape,-1,dtype=np.int32)
    ids[connected]=np.arange(n)
    pairs=[]
    for a,b in ((ids[:,1:],ids[:,:-1]),(ids[1:,:],ids[:-1,:])):
        c=(a>=0)&(b>=0)
        pairs.append(np.array([a[c],b[c]]))
    i,j=np.hstack(pairs)
    mat=sparse.csr_matrix((np.ones(len(i)),(i,j)),shape=(n,n))
    lap=sparse.csgraph.laplacian(mat+mat.T).tocsc()
    def nodes(loc):
        ix=np.array([ids[xy(x,y)[::-1]] for x,y in loc])
        assert min(ix)>=0, [a for a,j in zip(loc,ix) if j<0]
        return ix
    rhs=np.zeros(n)
    rhs[nodes(load)]=5.1/98
    free=np.ones(n,dtype=bool)
    free[nodes(taps)]=False
    voltage=np.zeros(n)
    voltage[free]=spsolve(lap[free,:][:,free],rhs[free]*(.01724/35),permc_spec="MMD_AT_PLUS_A")
    return voltage[nodes(load)]*1000
for pitch in (.24,.17):
    drop=calc("F.Cu",pitch)+calc("B.Cu",pitch)
    print("Raster %.2f mm, gemiddelde %.2f mV, maximum %.2f mV bij D%d, vlakverlies %.1f mW"%(pitch,np.mean(drop),np.max(drop),np.argmax(drop)+1,np.mean(drop)*5.1),flush=True)

