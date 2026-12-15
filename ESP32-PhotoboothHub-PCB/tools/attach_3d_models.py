"""Refresh custom footprint models and fitted accessories with KiCad's bundled Python."""
from pathlib import Path
import pcbnew

PROJECT = Path(__file__).resolve().parents[1]
BOARD = next(PROJECT.glob("*.kicad_pcb"))
LIBRARY = PROJECT / "Photobooth.pretty"
MODEL_PATH = "${KIPRJMOD}/Photobooth.3dshapes/"
FUSES = {"F1": 25, "F2": 20, "F3": 3, "F4": 3}


def spec(model):
    def xyz(vector):
        return vector.x, vector.y, vector.z
    return (model.m_Filename, xyz(model.m_Offset), xyz(model.m_Rotation),
            xyz(model.m_Scale), model.m_Show)


def update():
    board = pcbnew.LoadBoard(str(BOARD))
    changed = []
    for footprint in board.GetFootprints():
        ref = footprint.GetReference()
        fp_id = footprint.GetFPID()
        old = [spec(m) for m in footprint.Models()]
        if str(fp_id.GetLibNickname()) == "Photobooth":
            source = pcbnew.FootprintLoad(str(LIBRARY), str(fp_id.GetLibItemName()))
            if source is None:
                raise RuntimeError(f"Missing library footprint for {ref}")
            desired = [spec(m) for m in source.Models()]
        elif (ref in FUSES and str(fp_id.GetLibItemName()) == "Fuseholder_Blade_Mini_Keystone_3568") or (
                ref == "JP1" and str(fp_id.GetLibItemName()) == "PinHeader_1x02_P2.54mm_Vertical"):
            if ref in FUSES:
                accessory = f"Littelfuse_0297_MINI_{FUSES[ref]}A_Dimensional.step"
                origin = (4.96, -1.695, 9.0)
                stem = MODEL_PATH + "Littelfuse_0297_MINI_"
            else:
                accessory = "Harwin_M7566-46_Dimensional.step"
                origin = (0, 0, 2.54)
                stem = MODEL_PATH + "Harwin_M7566-46"
            desired = [s for s in old if not s[0].startswith(stem)]
            desired.append((MODEL_PATH + accessory, origin, (0, 0, 0), (1, 1, 1), True))
        else:
            continue
        if desired == old:
            continue
        footprint.Models().clear()
        for filename, offset, rotation, scale, show in desired:
            model = pcbnew.FP_3DMODEL()
            model.m_Filename = filename
            model.m_Offset = pcbnew.VECTOR3D(*offset)
            model.m_Rotation = pcbnew.VECTOR3D(*rotation)
            model.m_Scale = pcbnew.VECTOR3D(*scale)
            model.m_Show = show
            footprint.Add3DModel(model)
        changed.append(ref)
    if changed:
        pcbnew.SaveBoard(str(BOARD), board)
    print("Updated model lists:", ", ".join(sorted(changed)) or "already current")


if __name__ == "__main__":
    update()
