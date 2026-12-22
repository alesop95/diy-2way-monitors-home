"""Ricostruzione numerica della risposta vicina equivalente di più radiatori."""
import argparse
import csv
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import sys
import tempfile

import numpy as np

import caratterizzazione as source
from caratterizzazione import Curve
import raccordo_acustico as raccordo


CANCELLATION_RATIO = 1e-12
MAGNITUDE_FLOOR_DB = -300.0
SCHEMA = 'speaker-nearfield-sum-1'
REFERENCES = {'level': 'same_excitation_voltage', 'time': 'common_time_origin',
              'geometry': 'compact_sources_common_reference'}


def number(value, label, *, positive=False):
    if isinstance(value, (bool, np.bool_)):
        raise ValueError(f'{label}: un booleano non è un numero')
    try:
        result = float(value)
    except (ValueError, TypeError, OverflowError) as error:
        raise ValueError(f'{label}: numero non valido') from error
    if not np.isfinite(result) or (positive and result <= 0):
        raise ValueError(f'{label}: numero finito' + (' e positivo richiesto' if positive else ' richiesto'))
    return result


def combine_nearfield(curves, surfaces_m2, reference):
    """Somma fasori con peso per raggio, su una sola griglia e riferimenti comuni."""
    if (not isinstance(curves, dict) or not isinstance(surfaces_m2, dict) or len(curves) < 2
            or set(curves) != set(surfaces_m2) or reference not in curves
            or any(not isinstance(key, str) or not re.fullmatch(r'[a-z][a-z0-9_-]*', key) for key in curves)):
        raise ValueError('Servono almeno due sorgenti univoche, superfici e riferimento esplicito')
    areas = {key: number(value, 'Superficie', positive=True) for key, value in surfaces_m2.items()}
    if any(not isinstance(curve, Curve) or curve.phase_deg is None for curve in curves.values()):
        raise ValueError('Fase obbligatoria per ogni curva')
    frequency = curves[reference].frequency_hz
    if any(not np.array_equal(curve.frequency_hz, frequency) for curve in curves.values()):
        raise ValueError('Griglie diverse: la fase non viene interpolata')
    try:
        with np.errstate(over='raise', invalid='raise', divide='raise', under='raise'):
            weights = {key: float(np.sqrt(areas[key])/np.sqrt(areas[reference])) for key in sorted(curves)}
            components = {key: curves[key].complex_response()*weights[key] for key in sorted(curves)}
            total = np.sum(list(components.values()), axis=0)
            amplitude_reference = np.sum([np.abs(value) for value in components.values()], axis=0)
            phase_defined = np.abs(total) > CANCELLATION_RATIO*amplitude_reference
        if not np.all(np.isfinite(total)):
            raise ValueError('Somma non finita')
    except (OverflowError, FloatingPointError) as error:
        raise ValueError('Risposta fuori dal campo numerico') from error
    return {'frequency_hz': frequency.copy(), 'components': components, 'weights': weights,
            'sum': total, 'phase_defined': phase_defined}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('Chiave JSON duplicata: '+key)
        result[key] = value
    return result


def frequency_range(value, label):
    if not isinstance(value, list) or len(value) != 2:
        raise ValueError(label+': servono due estremi')
    low, high = (number(v, label, positive=True) for v in value)
    if low >= high:
        raise ValueError(label+': banda non crescente')
    return low, high


def _analyse_manifest(manifest_path):
    path = Path(manifest_path).resolve(strict=True)
    raw = path.read_bytes()
    data = json.loads(raw.decode('utf-8-sig'), object_pairs_hook=unique_object)
    raccordo.fields(data, {'schema', 'data_kind', 'level_unit', 'references', 'reference_source', 'c_m_s',
                  'analysis_band_hz', 'max_gap_octaves', 'minimum_coherence', 'sources'}, 'Manifesto')
    if data['schema'] != SCHEMA or data['data_kind'] not in ('synthetic', 'simulated', 'measured'):
        raise ValueError('Schema o origine dei dati non validi')
    if data['level_unit'] not in ('dB_relative', 'dB_SPL') or data['references'] != REFERENCES:
        raise ValueError('Unità e riferimenti comuni obbligatori')
    c = number(data['c_m_s'], 'Velocità del suono', positive=True)
    low, high = frequency_range(data['analysis_band_hz'], 'Banda richiesta')
    gap_limit = number(data['max_gap_octaves'], 'Intervallo in ottave', positive=True)
    minimum_coherence = number(data['minimum_coherence'], 'Coerenza minima')
    if not 0 <= minimum_coherence <= 1:
        raise ValueError('Soglia di coerenza fuori [0,1]')
    rows = data['sources']
    if not isinstance(rows, list) or len(rows) < 2:
        raise ValueError('Servono almeno due sorgenti')
    ids = set()
    for row in rows:
        raccordo.fields(row, {'id', 'path', 'format', 'surface_m2', 'surface_basis', 'microphone_distance_m',
                     'position_basis', 'valid_range_hz'}, 'Sorgente')
        key = row['id']
        if not isinstance(key, str) or not re.fullmatch(r'[a-z][a-z0-9_-]*', key) or key in ids:
            raise ValueError('Identificatore di sorgente non valido o duplicato')
        ids.add(key)
    if data['reference_source'] not in ids:
        raise ValueError('Sorgente di riferimento assente')

    files = {'inputs/'+path.name: raw}
    seen, names = {path}, {('inputs/'+path.name).casefold()}
    curves, areas, metadata = {}, {}, {}
    frequency = None
    for row in rows:
        key = row['id']
        area = number(row['surface_m2'], 'Superficie', positive=True)
        radius = float(np.sqrt(area)/np.sqrt(np.pi))
        distance = number(row['microphone_distance_m'], 'Distanza del microfono')
        for label in ('surface_basis', 'position_basis'):
            if not isinstance(row[label], str) or not row[label].strip():
                raise ValueError(label+': motivazione obbligatoria')
        if distance < 0 or distance/radius > .11+1e-12:
            raise ValueError('Distanza incompatibile con il modello vicino entro 0,11 raggi')
        model_limit = c/(2*np.pi*radius)
        if not np.isfinite(model_limit) or high/model_limit > 1+1e-12:
            raise ValueError('Banda richiesta oltre il limite ideale ka=1')
        valid = frequency_range(row['valid_range_hz'], 'Banda della sorgente')
        if valid[0] > low or valid[1] < high:
            raise ValueError('Banda richiesta fuori dalla banda valida della sorgente')
        input_path = source._inside(path.parent, row['path'])
        name = 'inputs/'+PurePosixPath(row['path']).as_posix()
        if input_path in seen or name.casefold() in names:
            raise ValueError('File delle sorgenti duplicato o coincidente con il manifesto')
        seen.add(input_path)
        names.add(name.casefold())
        contents = input_path.read_bytes()
        curve = source._parse_curve(contents, row['format'])
        if curve.phase_deg is None:
            raise ValueError('Fase obbligatoria: '+key)
        f = curve.frequency_hz
        if frequency is not None and not np.array_equal(frequency, f):
            raise ValueError('Griglie diverse: la fase non viene interpolata')
        frequency = f
        selected = (f >= low) & (f <= high)
        if f[0] > low or f[-1] < high or np.count_nonzero(selected) < 2:
            raise ValueError('Banda richiesta non coperta da almeno due campioni')
        relevant = (f[:-1] < high) & (f[1:] > low)
        gap = float(np.max(np.diff(np.log2(f))[relevant]))
        if gap > gap_limit+1e-12:
            raise ValueError('Griglia troppo rada nella banda richiesta')
        coherence = None if curve.coherence is None else float(np.min(curve.coherence[selected]))
        if coherence is not None and coherence < minimum_coherence:
            raise ValueError('Coerenza disponibile inferiore alla soglia: '+key)
        curves[key] = Curve(f[selected], curve.magnitude_db[selected], curve.phase_deg[selected])
        areas[key] = area
        metadata[key] = {'surface_m2': area, 'surface_basis': row['surface_basis'], 'effective_radius_m': radius,
                         'microphone_distance_m': distance, 'position_basis': row['position_basis'],
                         'declared_valid_band_hz': list(valid), 'model_ka_one_hz': model_limit,
                         'maximum_gap_octaves': gap, 'minimum_coherence': coherence}
        files[name] = contents

    result = combine_nearfield(curves, areas, data['reference_source'])
    total, defined = result['sum'], result['phase_defined']
    magnitude = 20*np.log10(np.maximum(np.abs(total), 10**(MAGNITUDE_FLOOR_DB/20)))
    phase = np.rad2deg(np.angle(total))
    f = result['frequency_hz']
    exportable = bool(np.all(defined))
    report = {'schema': 'speaker-nearfield-sum-report-1', 'data_kind': 'simulated',
              'input_data_kind': data['data_kind'], 'quantity': 'nearfield_equivalent',
              'level_unit': data['level_unit'], 'references': data['references'],
              'references_status': 'declared_not_independently_verified', 'reference_source': data['reference_source'],
              'c_m_s': c, 'requested_band_hz': [low, high], 'output_band_hz': [float(f[0]), float(f[-1])],
              'max_gap_octaves': gap_limit, 'minimum_coherence': minimum_coherence,
              'physical_validity_verified': False, 'sources': metadata, 'weights': result['weights'],
              'undefined_phase_bins': int(np.count_nonzero(~defined)), 'cancellation_ratio': CANCELLATION_RATIO,
              'magnitude_floor_db': MAGNITUDE_FLOOR_DB, 'exports_for_splice': exportable,
              'status': 'ready_for_splice' if exportable else 'undefined_phase', 'hardware_qualified': False,
              'source_manifest': 'inputs/'+path.name,
              'input_sha256': {name: source.sha(blob) for name, blob in sorted(files.items())},
              'code_sha256': {p.name: source.sha(p.read_bytes()) for p in
                              (Path(__file__), Path(source.__file__), Path(raccordo.__file__))},
              'numpy_version': np.__version__}
    stream = io.StringIO(newline='')
    writer = csv.writer(stream, lineterminator='\n')
    keys = sorted(curves)
    writer.writerow(['frequency_hz', *(name+suffix for name in keys for suffix in ('_real', '_imag')),
                     'sum_real', 'sum_imag', 'magnitude_db', 'phase_deg'])
    for i, hz in enumerate(f):
        values = [hz, *(value for name in keys for value in
                       (result['components'][name][i].real, result['components'][name][i].imag)),
                  total[i].real, total[i].imag, magnitude[i]]
        writer.writerow([format(float(v), '.17g') for v in values]+[format(float(phase[i]), '.17g') if defined[i] else ''])
    files['sum.csv'] = stream.getvalue().encode('utf-8')
    if exportable:
        stream = io.StringIO()
        np.savetxt(stream, np.column_stack([f, magnitude, phase]), delimiter='\t', fmt='%.17g')
        files['near-equivalent.frd'] = stream.getvalue().encode('utf-8')
    return report, files


def analyse_manifest(path):
    try:
        with np.errstate(over='raise', invalid='raise', divide='raise', under='raise'):
            return _analyse_manifest(path)
    except (KeyError, TypeError, ArithmeticError) as error:
        raise ValueError('Dati incompleti o fuori dal campo numerico: '+str(error)) from error


def build_bundle(path):
    report, files = analyse_manifest(path)
    raccordo.seal_bundle(files, report, 'speaker-nearfield-sum-bundle-1')
    return files


def write_bundle(path, output):
    files = build_bundle(path)
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    for name, contents in files.items():
        target = output/name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(contents)
    return json.loads(files['report.json'])


def check_bundle(path, output):
    expected = build_bundle(path)
    output = Path(output)
    actual = {p.relative_to(output).as_posix(): p for p in output.rglob('*') if p.is_file()}
    errors = ['file inatteso: '+name for name in actual.keys()-expected.keys()]
    errors += ['file assente o diverso: '+name for name, blob in expected.items()
               if name not in actual or actual[name].is_symlink() or actual[name].read_bytes() != blob]
    return sorted(errors)


def _member_name(name):
    if (not isinstance(name, str) or not name or '\\' in name or ':' in name or '\x00' in name
            or PurePosixPath(name).is_absolute() or '..' in PurePosixPath(name).parts
            or PurePosixPath(name).as_posix() != name):
        raise ValueError('Nome di membro non valido: '+repr(name))
    return name


def _regular_path(path, *, directory=False):
    metadata = path.lstat()
    reparse = getattr(metadata, 'st_file_attributes', 0) & getattr(stat, 'FILE_ATTRIBUTE_REPARSE_POINT', 0)
    regular = stat.S_ISDIR(metadata.st_mode) if directory else stat.S_ISREG(metadata.st_mode)
    if path.is_symlink() or reparse or not regular:
        raise ValueError('Il bundle contiene un collegamento o un membro speciale: '+path.name)


def _verified_bundle(directory):
    root = Path(directory).resolve(strict=True)
    if not root.is_dir():
        raise ValueError('Il bundle deve essere una cartella')
    manifest_path = root/'manifest.json'
    _regular_path(manifest_path)
    manifest = json.loads(manifest_path.read_bytes(), object_pairs_hook=unique_object)
    raccordo.fields(manifest, {'schema', 'files'}, 'Manifesto del bundle')
    if manifest['schema'] != 'speaker-nearfield-sum-bundle-1' or not isinstance(manifest['files'], dict):
        raise ValueError('Schema del bundle non valido')
    declared = manifest['files']
    folded = set()
    for name, digest in declared.items():
        _member_name(name)
        if (name.casefold() in folded or name not in ('report.json', 'sum.csv', 'near-equivalent.frd')
                and not name.startswith('inputs/') or not isinstance(digest, str)
                or not re.fullmatch('[a-f0-9]{64}', digest)):
            raise ValueError('Nome duplicato, inatteso o impronta non valida: '+name)
        folded.add(name.casefold())
    if not {'report.json', 'sum.csv'} <= declared.keys():
        raise ValueError('Rapporto o somma assenti dal manifesto')

    actual = {}
    def walk_error(error):
        raise error
    for parent, directories, filenames in os.walk(root, followlinks=False, onerror=walk_error):
        for name in directories:
            _regular_path(Path(parent)/name, directory=True)
        for name in filenames:
            path = Path(parent)/name
            _regular_path(path)
            actual[path.relative_to(root).as_posix()] = path
    if actual.keys() != declared.keys() | {'manifest.json'}:
        raise ValueError('Inventario del bundle diverso dal manifesto: file assenti o inattesi')
    files = {}
    for name, digest in declared.items():
        blob = actual[name].read_bytes()
        if source.sha(blob) != digest:
            raise ValueError('Impronta diversa: '+name)
        files[name] = blob
    report = json.loads(files['report.json'], object_pairs_hook=unique_object)
    if (not isinstance(report, dict) or report.get('schema') != 'speaker-nearfield-sum-report-1'
            or report.get('data_kind') != 'simulated' or report.get('input_data_kind') not in ('synthetic', 'simulated', 'measured')
            or report.get('quantity') != 'nearfield_equivalent' or report.get('hardware_qualified') is not False
            or report.get('physical_validity_verified') is not False):
        raise ValueError('Schema, origine o qualificazione del rapporto non validi')
    count = report.get('undefined_phase_bins')
    if type(count) is not int or count < 0:
        raise ValueError('Numero di campioni con fase indefinita non valido')
    exportable = count == 0
    if (report.get('exports_for_splice') is not exportable
            or report.get('status') != ('ready_for_splice' if exportable else 'undefined_phase')
            or ('near-equivalent.frd' in files) != exportable):
        raise ValueError('Fase, stato ed esportazione del rapporto incoerenti')
    inputs = {name: digest for name, digest in declared.items() if name.startswith('inputs/')}
    if len(inputs) < 3 or report.get('input_sha256') != inputs:
        raise ValueError('Impronte degli ingressi diverse dal manifesto')
    if 'source_manifest' in report:
        identity = _member_name(report['source_manifest'])
        if identity not in inputs:
            raise ValueError('Identità del manifesto sorgente assente dagli ingressi')
    return report, files


def verify_bundle(directory):
    """Verifica file e metadati archiviati, senza ricostruire la derivazione."""
    return _verified_bundle(directory)[0]


def replay_bundle(directory):
    """Ricalcola dai soli ingressi archiviati e confronta ogni file derivato."""
    report, files = _verified_bundle(directory)
    if 'source_manifest' not in report:
        raise ValueError('Bundle precedente senza identità del manifesto sorgente: solo verifica disponibile')
    with tempfile.TemporaryDirectory(prefix='campo-vicino-ripresa-') as temporary:
        root = Path(temporary)
        for name in report['input_sha256']:
            path = root/name
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open('xb') as stream:
                stream.write(files[name])
        expected = build_bundle(root/report['source_manifest'])
    del expected['manifest.json']
    if expected != files:
        changed = sorted(name for name in expected.keys() | files.keys() if expected.get(name) != files.get(name))
        raise ValueError('Ricalcolo diverso dai file archiviati: '+', '.join(changed))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--manifest', type=Path)
    modes.add_argument('--verify', type=Path)
    modes.add_argument('--replay', type=Path)
    parser.add_argument('--out', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args(argv)
    if args.manifest is not None and args.out is None:
        parser.error('--manifest richiede --out')
    if args.manifest is None and (args.out is not None or args.check):
        parser.error('--verify e --replay non accettano --out o --check')
    try:
        if args.manifest is None:
            report = replay_bundle(args.replay) if args.replay is not None else verify_bundle(args.verify)
            print(json.dumps({'integrity_verified': True, 'replay_available': 'source_manifest' in report,
                              'replayed': args.replay is not None, 'data_status': report['status'],
                              'exports_for_splice': report['exports_for_splice'], 'hardware_qualified': False}))
            return 0
        errors = check_bundle(args.manifest, args.out) if args.check else []
        if args.check:
            report = None if errors else json.loads((args.out/'report.json').read_bytes())
        else:
            report = write_bundle(args.manifest, args.out)
        print(json.dumps({'errors': errors, 'data_status': None if report is None else report['status'],
                          'exports_for_splice': False if report is None else report['exports_for_splice'],
                          'hardware_qualified': False}))
        return int(bool(errors))
    except (OSError, ValueError) as error:
        print('Errore: '+str(error), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
