"""Tavola nominale A24 dei fianchi esterni, con rilettura DXF in millimetri."""
import argparse
import hashlib
import json
from math import pi
from pathlib import Path
import runpy

from progetto_cabinet import ROOT, analyse_variant, load_project


FIANCHI = 'config/cabinet/fianchi-a24.json'
STILE = 'config/documenti/personale-tecnico.json'


def load(name):
    return json.loads((ROOT / name).read_bytes())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--app', type=Path, default=Path('C:/Program Files/CADCraft/cadcraft-cli.exe'))
    parser.add_argument('--solo-verifica', action='store_true')
    parser.add_argument('--errore-diagonale-r', action='store_true', help=argparse.SUPPRESS)
    args = parser.parse_args()

    # Riuso della rilettura storica senza modificare il sorgente firmato dal kit precedente.
    worker = runpy.run_path(str(ROOT / 'tools/cabinet-dettagli-cadcraft.py'))
    run, verify_shapes = worker['run'], worker['verify_shapes']
    params = load(FIANCHI)
    mounting = load(params['riferimento_piastra'])
    style = load(STILE)
    # CADCraft vuole un TrueType: font_tavole, se c'e', prevale sul font dei titoli dei documenti.
    if style.get('font_tavole', style['font_titoli']) != 'Segoe UI':
        raise ValueError('Indicare il file TrueType del font titoli nella tavola')
    plate = mounting['plate_design']
    cabinet, drivers = load_project()
    variant = next(v for v in cabinet['variants'] if v['id'] == params['variante'])
    dimensions = analyse_variant(variant, drivers)
    _, depth, height = dimensions['external_dimensions_mm']
    wall = dimensions['thickness_mm']
    q, z = params['centro_dal_frontale_mm'], plate['centre_uv_mm'][1]
    width_plate, height_plate, thick_plate = plate['width_height_thickness_mm']
    joint_margin = min(q - width_plate / 2, depth - q - width_plate / 2,
                       z - height_plate / 2, height - z - height_plate / 2) - wall
    if joint_margin <= 0:
        raise ValueError('Piastra a cavallo di una giunzione del fianco')

    commands = ['run', '--metric']
    expected = []
    holes = {}

    def emit(name, data):
        commands.extend(['--cmd', name + ' ' + json.dumps(data)])

    def text(x, y, line, size=7):
        emit('text', {'at': [x, y], 'height': size, 'text': line})

    def rect(x, y, width, height):
        emit('rectang', {'p1': [x, y], 'p2': [x + width, y + height]})
        expected.append({'area': width * height, 'perimeter': 2 * (width + height),
                         'centroid': [x + width / 2, y + height / 2]})

    def circle(x, y, diameter, drawing_x=None):
        radius = diameter / 2
        emit('circle', {'center': [x if drawing_x is None else drawing_x, y], 'radius': radius})
        expected.append({'area': pi * radius ** 2, 'perimeter': 2 * pi * radius, 'centroid': [x, y]})

    def cross(x, y):
        emit('line', {'points': [[x - 2, y], [x + 2, y]]})
        emit('line', {'points': [[x, y - 2], [x, y + 2]]})

    emit('units', {'insunits': 4})
    emit('style', {'name': 'Personale', 'font': 'segoeui.ttf', 'current': True})
    color = style['colore_titoli']
    emit('color', {'color': ','.join(str(int(color[i:i + 2], 16)) for i in (0, 2, 4))})
    text(0, 476, 'A24 | Piastre dei fianchi esterni', 13)
    text(0, 458, 'Vista esterna. Quote nominali in millimetri. Prova a secco prima dei tagli.', 8)

    for side, x0, direction in (('L', 0, -1), ('R', 225, 1)):
        panel_x = x0 + (depth - wall - q if side == 'L' else q - wall)
        text(x0, 442, f'Fianco {side} | fronte a {"destra" if side == "L" else "sinistra"}')
        rect(x0, 0, depth - 2 * wall, height)
        circle(panel_x, z, plate['mdf_access_diameter_mm'])
        circle(panel_x, z, plate['plate_to_wood_seal_ring_id_od_mm'][1])
        for dq, dz in plate['plate_to_wood_centres_relative_mm']:
            cross(panel_x + direction * dq, z + dz)
        text(x0, -15, f'MDF {depth - 2 * wall:g} × {height:g} × {wall:g} | centro {q:g} dal fronte, {z:g} dal fondo', 5.5)

        px, pz = 489, 340 if side == 'L' else 160
        text(px - 54, pz + 50, f'Dettaglio piastra {side} | {width_plate:g} × {height_plate:g} × {thick_plate:g}', 7)
        rect(px - width_plate / 2, pz - height_plate / 2, width_plate, height_plate)
        circle(px, pz, plate['metal_connector_cutout_diameter_mm'])
        holes[side] = []
        for du, dz in mounting['bulkhead']['coupling_side_hole_centres_relative_mm']:
            dx = -du if side == 'R' and args.errore_diagonale_r else du
            circle(px + du, pz + dz, plate['metal_m3_clearance_diameter_mm'], drawing_x=px + dx)
            holes[side].append([q + direction * du, z + dz])
        for du, dz in plate['plate_to_wood_centres_relative_mm']:
            circle(px + du, pz + dz, plate['metal_m4_clearance_diameter_mm'])
        text(px - 54, pz - 52, 'Ø24,2 centrale | M3 Ø3,4 | M4 Ø4,5', 6)
        text(px - 54, pz - 66, 'MDF Ø50 | guarnizione Ø50/60', 6)

    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    dxf = out / 'fianchi-a24.dxf'
    creation = run(args.app, [*commands, '--save', str(dxf)])
    styles = [s for result in creation for s in result.get('styles', []) if s.get('name') == 'Personale']
    if len(styles) != 1 or not styles[0].get('trueType'):
        raise RuntimeError('CADCraft non ha applicato il font personale')
    try:
        count = verify_shapes(run(args.app, ['run', str(dxf), '--cmd', 'shapes {}']), expected)
    except RuntimeError as exc:
        raise RuntimeError('Profilo CADCraft differente dalle quote della tavola') from exc
    lines = dxf.read_text(encoding='utf-8').splitlines()
    units = [lines[index + 2].strip() for index, line in enumerate(lines) if line.strip() == '$INSUNITS']
    if units != ['4']:
        raise RuntimeError('DXF senza unità in millimetri')

    files = [dxf]
    if not args.solo_verifica:
        pdf = out / 'fianchi-a24.pdf'
        plot = {'path': str(pdf), 'device': 'CADCraft PDF', 'paper': 'A3', 'landscape': True, 'fit': True, 'plotArea': 'extents'}
        run(args.app, ['run', str(dxf), '--cmd', 'plot ' + json.dumps(plot)])
        files.append(pdf)
    source_paths = (FIANCHI, STILE, params['riferimento_piastra'], 'config/cabinet/progetto-candidato.json',
                    cabinet['boxes_source'], cabinet['drivers_source'], 'tools/cabinet-dettagli-cadcraft.py',
                    'tools/progetto_cabinet.py', 'tools/studia_ingombri.py', 'tools/tavola_fianchi_a24.py')
    result = {'profili_riletti': count, 'unita_mm': True, 'fori_m3_qz_mm': holes,
              'bordo_piastra_da_giunzione_mm': joint_margin, 'rilascio_costruttivo': False,
              'sorgenti_sha256': {name: sha(ROOT / name) for name in source_paths},
              'file_sha256': {path.name: sha(path) for path in files}}
    (out / 'riscontro.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'{count} profili riletti in millimetri. Tavola in {out}')


if __name__ == '__main__':
    main()
