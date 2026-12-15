"""Generate local Phoenix Contact vertical plug-in header footprints.

Coordinates: pad 1 is at (0, 0), remaining contacts progress along +X.
Housing outlines and clearances follow the maintained KiCad Phoenix Contact
footprint family (offset from the contact row; not centered on it).
"""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / "Photobooth.pretty"

PARTS = [
    # name, part, poles, pitch, body x margins, body y min/max, drill, copper pad x
    # Offsets match the maintained KiCad Phoenix Contact footprints/models.
    ("PhoenixContact_MSTBVA_2.5_2-G-5.08-LR_1809267", "MSTBVA 2,5/2-G-5,08-LR; 1809267", 2, 5.08, 7.62, -4.80, 3.80, 1.40, 2.80, 12.0),
    ("PhoenixContact_MSTBVA_2.5_4-G-5.08-LR_1809283", "MSTBVA 2,5/4-G-5,08-LR; 1809283", 4, 5.08, 7.62, -4.80, 3.80, 1.40, 2.80, 12.0),
    ("PhoenixContact_MCV_1.5_2-GF-3.5-LR_1817990", "MCV 1,5/2-GF-3,5-LR; 1817990", 2, 3.50, 6.90, -4.25, 3.00, 1.20, 2.40, 9.2),
    ("PhoenixContact_MCV_1.5_3-GF-3.5-LR_1818009", "MCV 1,5/3-GF-3,5-LR; 1818009", 3, 3.50, 6.90, -4.25, 3.00, 1.20, 2.40, 9.2),
]


def rect(x1, y1, x2, y2, layer, width):
    return f'  (fp_rect (start {x1:.3f} {y1:.3f}) (end {x2:.3f} {y2:.3f}) (stroke (width {width} ) (type default)) (fill none) (layer "{layer}"))'


def make(part):
    name, description, poles, pitch, margin_x, body_ymin, body_ymax, drill, pad_x, installed_h = part
    span = (poles - 1) * pitch
    x1, x2 = -margin_x, span + margin_x
    y1, y2 = body_ymin, body_ymax
    courtyard_x, courtyard_ymin, courtyard_ymax = (margin_x + 0.50, -12.00, 4.50) if pitch > 4 else (7.80, -11.50, 4.50)
    lines = [
        f'(footprint "{name}"',
        '  (version 20240108)',
        '  (generator "pcbnew")',
        f'  (descr "Phoenix Contact {description}; single-row vertical Lock & Release header; pitch {pitch:g} mm; pad 1 at origin, contacts +X. Header outline/drill layout from manufacturer dimensional drawings; project mating clearance is conservative courtyard only.")',
        '  (tags "Phoenix Contact COMBICON vertical header Lock Release through-hole top-mate")',
        '  (attr through_hole)',
        f'  (fp_text reference "REF**" (at {span/2:.3f} {y1-1.0:.3f}) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))',
        f'  (fp_text value "{name}" (at {span/2:.3f} {y2+1.0:.3f}) (layer "F.Fab") hide (effects (font (size 1 1) (thickness 0.15))))',
        f'  (fp_text user "${{REFERENCE}}" (at {span/2:.3f} {y1+0.65:.3f}) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.12))))',
        rect(x1, y1, x2, y2, "F.Fab", 0.10),
        rect(x1-0.25, y1-0.25, x2+0.25, y2+0.25, "F.SilkS", 0.12),
        rect(-courtyard_x, courtyard_ymin, span+courtyard_x, courtyard_ymax, "F.CrtYd", 0.05),
        f'  (fp_line (start {-0.35:.3f} {y1-0.6:.3f}) (end {0.35:.3f} {y1-0.6:.3f}) (stroke (width 0.12) (type default)) (layer "F.SilkS"))',
        f'  (fp_line (start {0.35:.3f} {y1-0.6:.3f}) (end 0 {y1-1.2:.3f}) (stroke (width 0.12) (type default)) (layer "F.SilkS"))',
        f'  (fp_line (start 0 {y1-1.2:.3f}) (end {-0.35:.3f} {y1-0.6:.3f}) (stroke (width 0.12) (type default)) (layer "F.SilkS"))',
    ]
    for i in range(poles):
        x = i * pitch
        shape = "roundrect" if i == 0 else "oval"
        lines.append(f'  (pad "{i+1}" thru_hole {shape} (at {x:.3f} 0) (size {pad_x:.2f} 3.60) (drill {drill:.2f}) (layers "*.Cu" "*.Mask"))')
    if pitch < 4:
        # Phoenix drilling drawing: Ø2.4 mounting openings on the contact
        # row, 4.3 mm beyond each end contact.
        for x in (-4.30, span + 4.30):
            lines.append(f'  (pad "" np_thru_hole circle (at {x:.3f} 0.000) (size 2.40 2.40) (drill 2.40) (layers "*.Cu" "*.Mask"))')
    if pitch > 4:
        header_xy = '-7.595 -3.87'
        plug = 'PhoenixContact_FKC_1792517_Family.step' if poles == 2 else 'PhoenixContact_FKC_1792533_Family.step'
        plug_xyz = '-2.845 -3.415 27.73'
    else:
        header_xy = '-6.4 -2.9948'
        plug = ('pxc_1817233_03_01_FK-MCP-1-5-2-ST-3-5-LR_3D.stp' if poles == 2 else
                'pxc_1817246_03_01_FK-MCP-1-5-3-ST-3-5-LR_3D.stp')
        plug_xyz = '-2.2 -6.3 22.1'
    prefix = '${KIPRJMOD}/Photobooth.3dshapes/'
    lines.append(f'  (model "{prefix}{name}.step" (offset (xyz {header_xy} 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))')
    lines.append(f'  (model "{prefix}{plug}" (offset (xyz {plug_xyz})) (scale (xyz 1 1 1)) (rotate (xyz 90 0 0)))')
    lines.append(')')
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    LIB.mkdir(exist_ok=True)
    for part in PARTS:
        (LIB / f"{part[0]}.kicad_mod").write_text(make(part), encoding="utf-8")
