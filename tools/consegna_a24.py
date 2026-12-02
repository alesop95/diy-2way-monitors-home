"""Fascicolo nominale A24 riproducibile dai documenti e dai collaudi versionati."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import tempfile
import zipfile

from collauda_fianchi_a24 import OUTPUTS as ASSEMBLY_OUTPUTS, verify as verify_assembly
from progetto_cabinet import ROOT, analyse_variant, load_project
from verifica_documenti import inspect_document


DRAWING = 'docs/figure/fianchi-a24-20261130'
ASSEMBLY = DRAWING + '/assieme'
PDF_MANIFEST = 'docs/latex/pdf/manifest.json'
REPORTS = {
    'docs/latex/pdf/recap-progetto.pdf', 'docs/latex/pdf/crossover-pc-pi-analogico.pdf',
    'docs/latex/pdf/sistema-autonomo-driver-e-collaudo.pdf', 'docs/latex/pdf/reflex-direttivita-cabinet.pdf',
}
ARCHIVE = ROOT / 'build/fascicolo-a24.zip'
DOCUMENTS = (
    'docs/60-dsp/61-camilladsp-manuale-tecnico.md', 'docs/70-realizzazione/67-catena-di-riferimento-e-dipendenze-esecutive.md',
    'docs/70-realizzazione/68-cablaggio-quattro-vie.md', 'docs/70-realizzazione/69a-discesa-cavi-st120.md',
    'docs/70-realizzazione/70-realizzazione-e-verifica.md', 'docs/70-realizzazione/70a-scheda-collaudo-a24.md', 'docs/70-realizzazione/70b-fascicolo-a24.md',
)
INPUTS = (
    'data/catena-riferimento.json', 'data/discesa-st120-a24.json', 'data/postazione-st120.json',
    'config/cabinet/fianchi-a24.json', 'config/cabinet/progetto-candidato.json',
    'config/cabinet/retro-a24.json', 'config/cabinet/studio-st120.json', 'data/driver-geometria.json',
)
FLAGS = ('rilascio_costruttivo', 'hardware_qualificato', 'acquisti_autorizzati')
DRAWING_FILES = ('fianchi-a24.pdf', 'fianchi-a24.dxf')
ASSEMBLY_FILES = ASSEMBLY_OUTPUTS | {'riscontro-3d.json'}
REQUIRED_FILES = {
    *DOCUMENTS, *INPUTS, *REPORTS, PDF_MANIFEST, 'README.md', 'distinta-pannelli.csv', 'mappa-quattro-vie.csv',
    *(f'{DRAWING}/{name}' for name in (*DRAWING_FILES, 'riscontro.json')),
    *(f'{ASSEMBLY}/{name}' for name in ASSEMBLY_FILES),
}
LEGACY_FILES = (
    REQUIRED_FILES.difference(DOCUMENTS, REPORTS, {PDF_MANIFEST})
    | {'docs/' + PurePosixPath(name).name for name in DOCUMENTS}
    | {'docs/pdf/' + PurePosixPath(name).name for name in REPORTS | {PDF_MANIFEST}}
)
SCHEMAS = {'fascicolo-a24-1': LEGACY_FILES, 'fascicolo-a24-2': REQUIRED_FILES}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def archive_path(name):
    path = PurePosixPath(name)
    return (bool(path.parts) and path.as_posix() == name and not path.is_absolute()
            and '..' not in path.parts and ':' not in name and '\\' not in name)


def read(name):
    path = ROOT / name
    if not archive_path(name) or not path.resolve().is_relative_to(ROOT):
        raise ValueError('Percorso fuori dal progetto: ' + name)
    return path.read_bytes()


def check_sources(digests):
    for name, digest in digests.items():
        if sha(read(name)) != digest:
            raise ValueError('Sorgente CAD diversa da quella verificata: ' + name)


def cad_artifacts():
    models = {name: read(ASSEMBLY + '/' + name) for name in ASSEMBLY_FILES}
    record = verify_assembly(models)
    check_sources(record['sorgenti_sha256'])
    files = {ASSEMBLY + '/' + name: raw for name, raw in models.items()}
    proof_name = DRAWING + '/riscontro.json'
    files[proof_name] = read(proof_name)
    drawing = json.loads(files[proof_name])
    if drawing['rilascio_costruttivo'] is not False or drawing['unita_mm'] is not True:
        raise ValueError('Stato della tavola A24 inatteso')
    check_sources(drawing['sorgenti_sha256'])
    for name in DRAWING_FILES:
        path = DRAWING + '/' + name
        files[path] = read(path)
        if sha(files[path]) != drawing['file_sha256'][name]:
            raise ValueError('Tavola con impronte diverse: ' + path)
    return files


def csv_bytes(header, rows):
    output = io.StringIO(newline='')
    writer = csv.writer(output, lineterminator='\n')
    writer.writerow(header)
    writer.writerows(rows)
    return output.getvalue().encode('utf-8')


def panels_table(geometry, plate, side_center):
    rows = []
    components = [(panel['name'], panel['size']) for panel in geometry['panels']]
    components.append(('Rinforzo', geometry['brace']['size_mm']))
    plate_y, plate_z, plate_x = plate['width_height_thickness_mm']
    q, z, bore = side_center, plate['centre_uv_mm'][1], plate['mdf_access_diameter_mm']
    openings = ' e '.join(f"{o['role']} Ø{o['cut_diameter_mm']:g}" for o in geometry['openings'])
    for side, outer_wall in (('L', 'FiancoSinistro'), ('R', 'FiancoDestro')):
        notes = {
            'Frontale': f'Fori {openings} e incassi da tavola frontale',
            outer_wall: f'MDF Ø{bore:g}, centro {q:g} dal frontale e {z:g} dal fondo',
            'Rinforzo': 'Finestra come da modello FreeCAD',
        }
        for name, sizes in components:
            rows.append((side, name, 'MDF', *(f'{size:g}' for size in sizes), notes.get(name, 'Pannello pieno')))
        rows.append((side, 'Piastra', 'Alluminio', plate_x, plate_y, plate_z, 'Fori come da tavola dei fianchi'))
    return csv_bytes(('cassa', 'pezzo', 'materiale', 'X_mm', 'Y_mm', 'Z_mm', 'lavorazione'), rows)


def wiring_table(chain, contacts):
    if contacts != {'1+': 'LF+', '1-': 'LF-', '2+': 'HF+', '2-': 'HF-'}:
        raise ValueError('Pinout A24 diverso dai quattro poli previsti nel cablaggio')
    pins_by_path = {path: pin for pin, path in contacts.items()}
    channel_rows = [row for row in chain['nominal_channels'] if 'line_out' in row]
    channels = {row['line_out']: row for row in channel_rows}
    expected = {5: ('LF', 'L'), 6: ('HF', 'L'), 7: ('LF', 'R'), 8: ('HF', 'R')}
    if len(channel_rows) != 4 or set(channels) != set(expected):
        raise ValueError('La mappa A24 richiede quattro vie univoche sulle uscite 5-8')
    rows = []
    for number, (group, side) in expected.items():
        row = channels[number]
        suffix = f'{number:02}'
        if (row['amp_group'], row['amp_channel'], row['line_label'], row['power_label']) != (
            group, side, 'L' + suffix, 'P' + suffix
        ) or row['qualified'] is not False:
            raise ValueError('Mappa A24 incoerente per la linea ' + suffix)
        pins = [pins_by_path[group + polarity] for polarity in ('+', '-')]
        rows.append((side, group, row['line_label'], row['power_label'], '/'.join(pins)))
    return csv_bytes(('cassa', 'via', 'linea', 'potenza', 'poli'), rows)


def verify_bundle(raw):
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)) or any(not archive_path(name) for name in names):
            raise ValueError('Percorso o duplicato inatteso nel fascicolo')
        record = json.loads(archive.read('manifest.json'))
        schema = record.get('schema')
        required = SCHEMAS.get(schema) if isinstance(schema, str) else None
        if required is None or any(record[key] is not False for key in FLAGS):
            raise ValueError('Stato di verifica del fascicolo inatteso')
        if set(names) != set(record['file']) | {'manifest.json'}:
            raise ValueError('Elenco dei file diverso dal manifesto')
        missing = required.difference(record['file'])
        if missing:
            raise ValueError('File richiesti assenti dal fascicolo: ' + ', '.join(sorted(missing)))
        for name, digest in record['file'].items():
            if sha(archive.read(name)) != digest:
                raise ValueError('File diverso dalle impronte: ' + name)
    return record


def bundle():
    files = cad_artifacts()
    files.update({name: read(name) for name in (*DOCUMENTS, *INPUTS, PDF_MANIFEST)})
    manifest = json.loads(files[PDF_MANIFEST])
    reports = [record for record in manifest['documenti'] if record['pdf'] in REPORTS]
    if len(reports) != len(REPORTS) or {record['pdf'] for record in reports} != REPORTS:
        raise ValueError('Elenco dei PDF A24 incompleto o inatteso')
    manifest['documenti'] = reports
    files[PDF_MANIFEST] = (json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    for record in reports:
        if any(not archive_path(name) for name in record['sorgenti']):
            raise ValueError('Percorso non relativo nelle sorgenti PDF')
        # Il manifesto registra le impronte del PDF pubblicato. Gli intermedi servono a ricompilarlo.
        versioned = {name: digest for name, digest in record['sorgenti'].items() if not name.startswith('build/')}
        pdf = record['pdf']
        raw = read(pdf)
        errors = inspect_document({**record, 'sorgenti': versioned}, lambda name: raw if name == pdf else read(name))
        if errors:
            raise ValueError('PDF corrente: ' + ', '.join(errors))
        files[pdf] = raw
    config, drivers = load_project()
    variant = next(v for v in config['variants'] if v['id'] == 'A24')
    geometry = analyse_variant(variant, drivers)
    chain = json.loads(files['data/catena-riferimento.json'])
    cabinet = chain['reference_chain']['cabinet']
    if cabinet['variant'] != 'A24' or cabinet['quantity'] != 2 or cabinet['dimensions_mm'] != geometry['external_dimensions_mm']:
        raise ValueError('Distinta della catena e modello A24 incoerenti')
    if any(chain[key] is not False for key in ('manufacturing_release', 'purchase_authorized', 'hardware_qualified')):
        raise ValueError('Stato di rilascio della catena inatteso')
    spec = json.loads(files['config/cabinet/fianchi-a24.json'])
    hardware = json.loads(files[spec['riferimento_piastra']])
    files['distinta-pannelli.csv'] = panels_table(geometry, hardware['plate_design'], spec['centro_dal_frontale_mm'])
    files['mappa-quattro-vie.csv'] = wiring_table(chain, hardware['bulkhead']['contacts'])
    files['README.md'] = f'''# Fascicolo nominale A24

I due A24 usano le prese sui fianchi esterni. Le quote di questo fascicolo preparano il prototipo. Il rilascio per i tagli segue prova a secco, fissaggi, tenuta e approvazione del preventivo.

| Aprire | Contenuto |
|---|---|
| [FreeCAD L]({ASSEMBLY}/A24-L-fianco.FCStd) · [FreeCAD R]({ASSEMBLY}/A24-R-fianco.FCStd) | Assiemi modificabili, con la piastra sul fianco esterno |
| [STEP L]({ASSEMBLY}/A24-L-fianco.step) · [STEP R]({ASSEMBLY}/A24-R-fianco.step) | Stessi assiemi per lo scambio CAD |
| [Tavola PDF]({DRAWING}/fianchi-a24.pdf) · [DXF]({DRAWING}/fianchi-a24.dxf) | Fori e posa sul fianco |
| [Distinta dei pannelli](distinta-pannelli.csv) | Quattordici pannelli MDF e due piastre. X trasversale, Y dal frontale, Z verticale |
| [Mappa delle vie](mappa-quattro-vie.csv) | Linee, coppie di potenza e poli sulle prese |
| [Catena e budget](docs/70-realizzazione/67-catena-di-riferimento-e-dipendenze-esecutive.md) | Componenti, quantità, vincoli e rilevazione commerciale datata |
| [Procedura](docs/70-realizzazione/70-realizzazione-e-verifica.md) · [Scheda](docs/70-realizzazione/70a-scheda-collaudo-a24.md) | Criteri ed evidenze per avanzare. Compilare una copia della scheda |
| [Guida al fascicolo](docs/70-realizzazione/70b-fascicolo-a24.md) | Composizione, riproduzione e passaggio alle prove fisiche |
| [Recap](docs/latex/pdf/recap-progetto.pdf) | Stato complessivo e report tecnici |

Il manifesto registra le impronte dei file del fascicolo. I riferimenti di approfondimento nei capitoli partono dai percorsi del repository.
'''.encode('utf-8')
    manifest = {'schema': 'fascicolo-a24-2', **dict.fromkeys(FLAGS, False),
                'file': {name: sha(raw) for name, raw in sorted(files.items())}}
    files['manifest.json'] = (json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    output = io.BytesIO()
    with zipfile.ZipFile(output, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, raw in sorted(files.items()):
            entry = zipfile.ZipInfo(name, (2026, 11, 30, 0, 0, 0))
            entry.external_attr = 0o644 << 16
            archive.writestr(entry, raw, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    return output.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=ARCHIVE)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--verify', type=Path, help='Verifica un archivio consegnato dalle sue impronte')
    args = parser.parse_args()
    if args.verify:
        record = verify_bundle(args.verify.read_bytes())
        print(f"File verificati: {len(record['file'])}")
        return
    raw = bundle()
    record = verify_bundle(raw)
    if args.check:
        if not args.out.is_file() or args.out.read_bytes() != raw:
            raise SystemExit('Fascicolo da rigenerare: ' + str(args.out))
    else:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        pending = None
        try:
            with tempfile.NamedTemporaryFile(dir=args.out.parent, prefix='fascicolo-a24-', delete=False) as temporary:
                pending = Path(temporary.name)
                temporary.write(raw)
            pending.replace(args.out)
        finally:
            if pending is not None:
                pending.unlink(missing_ok=True)
    print(f"{args.out} | {len(record['file'])} file | SHA-256 {sha(raw)}")


if __name__ == '__main__':
    main()
