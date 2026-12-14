"""Export the saved, editable FreeCAD enclosure as an unsliced Bambu A1 project."""
import FreeCAD as App
import argparse
import json
from pathlib import Path
from shutil import copyfile
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from photobooth_case import DEST, export_print_parts


def read_profile(directory, name):
    path = directory/(name + '.json')
    settings = json.loads(path.read_text(encoding='utf-8-sig'))
    parent = settings.pop('inherits', None)
    if parent:
        return {**read_profile(directory, parent), **settings}
    return settings


def export(source, output, studio, clips=False, blzp=False):
    profiles = studio.parent/'resources'/'profiles'/'BBL'
    with TemporaryDirectory(dir=output.parent) as temp:
        work = Path(temp)
        if clips:
            files = ['DIN-clip-L.stl', 'DIN-clip-R.stl']
            for name in files:
                copyfile(DEST/'DIN-clip.stl', work/name)
        else:
            files = ['Basis.stl', 'Aansluitframe.stl', 'Deksel.stl']
            document = App.openDocument(str(source))
            try:
                export_print_parts(document, work)
            finally:
                App.closeDocument(document.Name)

        if blzp:
            if clips:
                raise ValueError("Choose clips or the BLZP assembly")
            copyfile(DEST/'BLZP'/'Aansluitframe-BLZP.stl', work/'Aansluitframe.stl')
        machine = read_profile(profiles/'machine', 'Bambu Lab A1 0.4 nozzle')
        process = read_profile(profiles/'process', '0.20mm Standard @BBL A1')
        filament = read_profile(profiles/'filament', 'Generic PETG @BBL A1')
        process.update(wall_loops='4', enable_support='1', support_type='normal(auto)',
                       support_on_build_plate_only='0', curr_bed_type='Textured PEI Plate')
        if clips:
            process.update(enable_support='0', brim_type='no_brim', sparse_infill_density='40%')
        for filename, settings in [('machine', machine), ('process', process), ('filament', filament)]:
            (work/(filename+'.json')).write_text(json.dumps(settings), encoding='utf-8')
        subprocess.run([str(studio), '--load-settings', 'machine.json;process.json',
                        '--load-filaments', 'filament.json', '--orient', '0', '--arrange', '1',
                        '--export-3mf', 'print.3mf', '--outputdir', str(work),
                        *files], cwd=work, check=True,creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
        project = work/'print.3mf'
        with ZipFile(project) as archive:
            model = ET.fromstring(archive.read('Metadata/model_settings.config'))
            settings = json.loads(archive.read('Metadata/project_settings.config'))
            if (archive.testzip() or len(model.findall('object')) != len(files) or
                    sum(len(p.findall('model_instance')) for p in model.findall('plate')) != len(files) or
                    (clips and (settings['enable_support'] != '0' or settings['wall_loops'] != '4')) or
                    settings['printer_settings_id'] != machine['name'] or
                    settings['curr_bed_type'] != 'Textured PEI Plate'):
                raise ValueError('Bambu Studio export does not contain the expected A1 print objects.')
        copyfile(project, output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=DEST/'Photobooth-DIN.FCStd')
    parser.add_argument('--output', type=Path)
    parser.add_argument('--clips', action='store_true', help='Two side-laid clips on their own plate')
    parser.add_argument('--studio', type=Path,
                        default=Path('C:/Program Files/Bambu Studio/bambu-studio.exe'))
    parser.add_argument('--blzp', action='store_true', help='Use the wider BLZP access openings')
    args = parser.parse_args()
    output = args.output or DEST/('DIN-clips-A1.3mf' if args.clips else 'Photobooth-DIN-A1.3mf')
    if args.blzp and not args.output:
        output = DEST/'BLZP'/'Photobooth-DIN-BLZP-A1.3mf'
    export(args.source.resolve(), output.resolve(), args.studio.resolve(), args.clips, args.blzp)

