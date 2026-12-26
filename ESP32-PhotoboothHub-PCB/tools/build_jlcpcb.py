"""Build a new JLCPCB ZIP only after ERC, DRC and independent via checks pass."""

import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile

from check_vias import check

LAYERS = "F.Cu,B.Cu,F.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts"
SUFFIXES = (
    "F_Cu.gtl", "B_Cu.gbl", "F_Mask.gts", "B_Mask.gbs", "F_Paste.gtp",
    "F_Silkscreen.gto", "B_Silkscreen.gbo", "Edge_Cuts.gm1", "PTH.drl", "NPTH.drl",
)


def build(cli, project, destination):
    project = project.resolve(strict=True)
    if project.suffix != ".kicad_pro":
        raise ValueError("Select the .kicad_pro file")
    pcb = project.with_suffix(".kicad_pcb")
    rules = project.with_suffix(".kicad_dru").read_text(encoding="utf-8")
    if "physical_clearance" not in rules or "physical_hole_clearance" not in rules:
        raise ValueError("Missing KiCad via-to-pad rules")
    output = destination / (project.stem + ".zip")
    if output.exists():
        raise FileExistsError(f"Use an empty output directory to avoid replacing {output}")

    def run(*args):
        subprocess.run([cli, *args], check=True)

    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        run("sch", "erc", "--exit-code-violations", "-o", folder / "erc.rpt",
            project.with_suffix(".kicad_sch"))
        run("pcb", "drc", "--refill-zones", "--schematic-parity", "--all-track-errors",
            "--exit-code-violations", "-o", folder / "drc.rpt", pcb)
        run("pcb", "export", "gerbers", "--check-zones", "--no-x2",
            "--subtract-soldermask", "--layers", LAYERS, "-o", folder, pcb)
        run("pcb", "export", "drill", "--excellon-separate-th", "--format", "excellon",
            "--excellon-units", "mm", "--excellon-zeros-format", "decimal", "-o", folder, pcb)
        candidate = folder / output.name
        with ZipFile(candidate, "w", ZIP_DEFLATED) as archive:
            for suffix in SUFFIXES:
                name = f"{project.stem}-{suffix}"
                archive.write(folder / name, name)
        pads, vias, hole, ring, problems = check(candidate)
        if problems:
            raise SystemExit(f"Rejected SMD pad/via pairs: {problems}")
        destination.mkdir(parents=True, exist_ok=True)
        with candidate.open("rb") as source, output.open("xb") as target:
            shutil.copyfileobj(source, target)
        print(f"{output}: {pads} pads, {vias} vias, min. gaps {hole:.4f} / {ring:.4f} mm")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--cli", default="kicad-cli")
    args = parser.parse_args()
    try:
        build(args.cli, args.project, args.destination)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"Export stopped: {error}") from error
