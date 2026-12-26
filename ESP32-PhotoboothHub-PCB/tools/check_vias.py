"""Check PhotoboothHub KiCad 10 production ZIPs, independently of board DRC.

Assumes top-only SMD assembly, 1:1 mask and paste, KiCad --no-x2 with
attributes, absolute 4.6 mm Gerbers and separate metric Excellon files.
Reject unsupported geometry instead of silently skipping a pad or drill.
"""

import argparse
import math
import re
from pathlib import Path
from zipfile import ZipFile

MIN_DRILL = 0.45  # millimetres from nominal drill edge to SMD opening
MIN_RING = 0.20   # millimetres from outer via copper to SMD copper


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def flashes(text):
    """Yield aperture function, shape, coordinate and pad ID for KiCad flashes."""
    require("%FSLAX46Y46*%" in text and "%MOMM*%" in text, "Expected 4.6 mm Gerber")
    tools = {}
    function = ref = None
    count = 0
    for line in text.splitlines():
        if line.startswith("G04 #@! TA.AperFunction,"):
            function = line.rstrip("*").split(",")[1]
        elif line.startswith("G04 #@! TO.P,"):
            ref = ".".join(line.rstrip("*").split(",")[1:3])
        elif line == "G04 #@! TD*":
            function = ref = None
        elif m := re.fullmatch(r"%ADD(\d+)(\w+),(.+)\*%", line):
            tools[m[1]] = function, m[2], tuple(map(float, m[3].split("X")))
        elif m := re.fullmatch(r"D(\d+)\*", line):
            tool = tools[m[1]]
        elif m := re.fullmatch(r"X(-?\d+)Y(-?\d+)D03\*", line):
            count += 1
            yield tool, (int(m[1]) / 1e6, int(m[2]) / 1e6), ref
    require(count and count == text.count("D03*"), "Unsupported flash format")


def pad_shape(tool):
    """Return half-sizes of the inner rectangle and the corner radius."""
    _, kind, params = tool
    if kind == "R" and len(params) == 2:
        return params[0] / 2, params[1] / 2, 0
    if kind == "RoundRect" and len(params) == 10 and params[-1] == 0:
        r, x, y = params[:3]
        corners = set(zip(params[1:9:2], params[2:9:2]))
        if corners == {(a, b) for a in (x, -x) for b in (y, -y)}:
            return abs(x), abs(y), r
    raise ValueError(f"Unsupported SMD aperture: {tool}")


def drill_hits(text):
    require("\nMETRIC\n" in text and "\nG90\n" in text and "decimal" in text,
            "Expected absolute metric decimal drill file")
    header, body = text.split("\n%\n")
    tools = {}
    for kind, number, diameter in re.findall(
            r"TA.AperFunction,Plated,PTH,(\w+)\nT(\d+)C([\d.]+)", header):
        require(kind in ("ViaDrill", "ComponentDrill"), f"Unknown drill type {kind}")
        tools[number] = kind, float(diameter) / 2
    for line in body.splitlines():
        if line in ("G90", "G05", "M30"):
            continue
        if line.startswith("T"):
            kind, radius = tools[line[1:]]
        else:
            m = re.fullmatch(r"X(-?[\d.]+)Y(-?[\d.]+)", line)
            require(m, f"Unsupported drill command {line}")
            if kind == "ViaDrill":
                yield (float(m[1]), float(m[2])), radius


def check(path):
    with ZipFile(path) as archive:
        def layer(suffix):
            name, = [s for s in archive.namelist() if s.endswith("-" + suffix)]
            return archive.read(name).decode().replace("\r\n", "\n")

        copper = layer("F_Cu.gtl")
        require("SMDPad" not in layer("B_Cu.gbl"), "Back-side SMD requires a separate check")
        paste, mask = layer("F_Paste.gtp"), layer("F_Mask.gts")
        holes = list(drill_hits(layer("PTH.drl")))

    pads, rings = {}, {}
    for tool, xy, ref in flashes(copper):
        if tool[0] == "SMDPad":
            require(ref and xy not in pads, f"Missing ID or duplicate SMD pad at {xy}")
            pads[xy] = ref, pad_shape(tool)
        if tool[0] == "ViaPad":
            require(tool[1] == "C" and xy not in rings, f"Unexpected via at {xy}")
            rings[xy] = tool[2][0] / 2
    require(pads and holes and len(holes) == len(rings), "Missing SMD pads or via mismatch")

    for layer_text, label in [(paste, "paste"), (mask, "mask")]:
        require("D01*" not in layer_text and "%LPC*%" not in layer_text,
                f"Expected positive flashes only in {label}")
        openings = list(flashes(layer_text))
        found = {xy: pad_shape(t) for t, xy, _ in openings if xy in pads}
        require(found == {xy: p[1] for xy, p in pads.items()}, f"SMD {label} differs from copper")
        if label == "paste":
            require(len(openings) == len(pads), "Unexpected paste opening")

    def distance(point, centre, shape):
        x, y = point
        u, v = centre
        a, b, r = shape
        return math.hypot(max(0, abs(x-u)-a), max(0, abs(y-v)-b)) - r

    closest_hole = closest_ring = math.inf
    errors = []
    for drill, radius in holes:
        # KiCad rounds Excellon coordinates to 1 µm, Gerbers to 1 nm.
        via, = [xy for xy in rings if math.dist(xy, drill) <= 0.00071]
        outer = rings.pop(via)
        for centre, (ref, shape) in pads.items():
            dh = distance(drill, centre, shape) - radius
            dr = distance(via, centre, shape) - outer
            closest_hole = min(closest_hole, dh)
            closest_ring = min(closest_ring, dr)
            if dh < MIN_DRILL - 1e-9 or dr < MIN_RING - 1e-9:
                errors.append((ref, drill, dh, dr))
    return len(pads), len(holes), closest_hole, closest_ring, errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zip", type=Path)
    path = parser.parse_args().zip
    npads, nvias, hole, ring, problems = check(path)
    print(f"{path.name}: {npads} SMD pads, {nvias} vias")
    for pad, point, dh, dr in problems:
        print(pad, point, "drill overlaps pad" if dh < 0 else "insufficient clearance",
              f"(drill {max(0, dh):.4f} mm, ring {max(0, dr):.4f} mm)")
    if problems:
        raise SystemExit(f"FAIL: {len(problems)} pad/via pairs below project limits")
    print(f"PASS: minimum drill gap {hole:.4f} mm, minimum copper gap {ring:.4f} mm")
