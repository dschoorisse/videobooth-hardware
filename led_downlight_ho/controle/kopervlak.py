"""Indicatieve 2D-gelijkstroomanalyse van de gevulde KiCad-binnenlagen.
Python met sexpdata, numpy, scipy en pillow. Draai na het vullen van de zones.
De voeding aan de overkant en de middenvoeding zijn virtuele varianten.
Voor de doorlus zijn de werkelijke IN- en OUT-via's gebruikt.
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import sparse
from scipy.sparse.linalg import spsolve
from scipy.ndimage import label
from sexpdata import loads


def elements(x, key):
    return [v for v in x if isinstance(v, list) and str(v[0]) == key]


def field(x, key):
    return elements(x, key)[0]


board = loads((Path(__file__).resolve().parents[1] / "led_downlight_ho.kicad_pcb").read_text(encoding="utf-8"))
current = (1 + 3 * 11.62) / 1000  # code 20, PWM 100%
sheet = 0.01724 / (1000 * 0.018)  # ohm per vierkant, 18 um bij 20 graden


def solve(net, step):
    plane = "In1.Cu" if net == "GND" else "In2.Cu"
    size = int(66 / step)
    mask = Image.new("1", (size, size))
    pen = ImageDraw.Draw(mask)

    def xy(x, y):
        return round((x - 117) / step), round((y - 67) / step)

    for z in elements(board, "zone"):
        if field(z, "layer")[1] != plane:
            continue
        assert field(z, "net")[1] == net
        for pol in elements(z, "filled_polygon"):
            pen.polygon([xy(*v[1:]) for v in elements(field(pol, "pts"), "xy")], fill=1)
    # Elke via is een knooppunt. Binnen de kleine via wordt de spanning uniform benaderd.
    taps, out, loads_xy = [], [], []
    for via in elements(board, "via"):
        if field(via, "net")[1] != net:
            continue
        x, y = field(via, "at")[1:3]
        if abs(x - (153.76 if net == "GND" else 168.80)) < 0.05 and abs(y - 77.84) < 1.1:
            taps.append((x, y))
        elif net == "+5V" and abs(x - 146.24) < 0.05 and abs(y - 77.84) < 1.1:
            out.append((x, y))
        elif net == "GND" and abs(y - 75.36) < 0.05 and abs(x - 133.08) < 1.1:
            out.append((x, y))
        elif abs(y - 100) < 27.1:
            loads_xy.append((x, y))
    assert len(taps) == len(out) == 3 and len(loads_xy) == 60, (taps, out, len(loads_xy))
    regions, _ = label(np.array(mask))
    a = regions == regions[xy(*taps[1])[::-1]]
    assert not a[0, 0]
    n = a.sum()
    idx = np.full(a.shape, -1, dtype=int)
    idx[a] = np.arange(n)
    pairs = []
    for left, right in ((idx[:, :-1], idx[:, 1:]), (idx[:-1, :], idx[1:, :])):
        valid = (left >= 0) & (right >= 0)
        pairs.append(np.array([left[valid], right[valid]]))
    i, j = np.hstack(pairs)
    mat = sparse.csr_matrix((np.ones(len(i)), (i, j)), shape=(n, n))
    lap = sparse.csgraph.laplacian(mat + mat.T).tocsc()

    def node(x, y):
        col, row = xy(x, y)
        assert idx[row, col] >= 0
        return idx[row, col]

    load_nodes = [node(x, y) for x, y in loads_xy]
    result = []
    center = [(153.76 if net == "GND" else 146.24, y) for y in (99, 100, 101)]
    for mode, sources in enumerate((taps, taps + [(x, 200 - y) for x, y in taps], center, taps)):
        # Doorlusproef met twee lampen op code 5, de uitgangsstroom gelijk verdeeld over drie via's.
        pixel = (1 + 3 * 2.905) / 1000 if mode == 3 else current
        amps = np.zeros(n)
        amps[load_nodes] = pixel
        if mode == 3:
            amps[[node(x, y) for x, y in out]] = pixel * 60 / len(out)
        rhs = amps * sheet
        free = np.ones(n, dtype=bool)
        free[[node(x, y) for x, y in sources]] = False
        volt = np.zeros(n)
        volt[free] = spsolve(lap[free, :][:, free], rhs[free], permc_spec="MMD_AT_PLUS_A")
        v = volt[load_nodes]
        result.append([v.max(), v.mean(), (amps * volt).sum()])
    return np.array(result) * 1000


for step in (0.25, 0.16):
    total = solve("+5V", step) + solve("GND", step)
    print("Raster (mm)", step, "som maxima (mV), gemiddelde (mV), verlies (mW)")
    for mode, result in zip(("één kant", "twee kanten", "midden", "doorlus 2 x code 5, eerste print"), total):
        print(mode, result.round(3))
