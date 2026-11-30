"""Genera e verifica le due casse A24 usando il banco FreeCAD del progetto."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tarfile
import tempfile


ROOT = Path(__file__).resolve().parents[1]
BASE_DIR = ROOT / 'build/completamento-20261125-freecad-verificato/normal'
SOURCES = (
    'tools/fianchi_a24_freecad.py', 'tools/fianchi_a24_vista.FCMacro', 'tools/progetto_cabinet.py',
    'tools/studia_ingombri.py', 'config/documenti/personale-tecnico.json',
    'config/cabinet/fianchi-a24.json', 'config/cabinet/retro-a24.json',
    'config/cabinet/progetto-candidato.json', 'config/cabinet/studio-st120.json', 'data/driver-geometria.json',
)
OUTPUTS = {f'A24-{side}-fianco.{ext}' for side in ('L', 'R') for ext in ('FCStd', 'step')}
REPORT = 'riscontro-3d.json'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def source_hashes():
    return {name: sha((ROOT / name).read_bytes()) for name in SOURCES}


def verify(files):
    record = json.loads(files[REPORT])
    if record['stato'] != 'verificato' or record['rilascio_costruttivo'] or record['hardware_qualificato']:
        raise ValueError('Il rapporto FreeCAD non attesta il collaudo nominale richiesto')
    if [row['lato'] for row in record['casse']] != ['L', 'R']:
        raise ValueError('Mancano i riscontri per entrambe le casse')
    expected = {}
    for row in record['casse']:
        names = {f"A24-{row['lato']}-fianco.{ext}" for ext in ('FCStd', 'step')}
        if set(row['sha256']) != names or row['solidi'] != 8 or not all(
            row[key] for key in ('lato_invertito_respinto', 'corridoio_hf_libero', 'nativo_riaperto',
                                 'vista_salvata', 'step_reimportato')
        ):
            raise ValueError('Rapporto incompleto per la cassa ' + row['lato'])
        expected.update(row['sha256'])
    if set(files) != OUTPUTS | {REPORT} or any(sha(files[name]) != digest for name, digest in expected.items()):
        raise ValueError('Assiemi mancanti o diversi dalle impronte verificate')
    return record


def run(command, timeout=60):
    result = subprocess.run(command, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout)
    if result.returncode:
        raise RuntimeError((result.stderr + result.stdout)[-2400:])
    return result.stdout.strip()


def generate(host):
    base = BASE_DIR / 'A24/cabinet-nominale.FCStd'
    baseline = next(row for row in json.loads((BASE_DIR / 'esito.json').read_bytes())['variants'] if row['id'] == 'A24')
    expected_base = baseline['native_sha256']
    if not baseline['native_reopened'] or sha(base.read_bytes()) != expected_base:
        raise ValueError('Il nativo A24 di partenza differisce dal modello verificato')
    hashes = source_hashes()
    (ROOT / 'build').mkdir(exist_ok=True)
    ssh = ['ssh', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=8', host]
    scp = ['scp', '-q', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=8']
    with tempfile.TemporaryDirectory(dir=ROOT / 'build', prefix='collaudo-fianchi-a24-') as temporary:
        local = Path(temporary)
        source = local / 'input.tar'
        with tarfile.open(source, 'w') as archive:
            archive.add(base, arcname='base.FCStd', recursive=False)
            for name in SOURCES:
                archive.add(ROOT / name, arcname=name, recursive=False)
        remote = run(ssh + ['mktemp -d /tmp/diy-a24-fianchi-XXXXXXXX'])
        if not re.fullmatch(r'/tmp/diy-a24-fianchi-[A-Za-z0-9]{8}', remote):
            raise ValueError('Directory remota da mktemp inattesa')
        try:
            run(scp + [str(source), f'{host}:{remote}/input.tar'])
            digest = run(ssh + [f'sha256sum {remote}/input.tar']).split()[0]
            if digest != sha(source.read_bytes()):
                raise ValueError('Input del banco alterato durante il trasferimento')
            app = '$HOME/.local/opt/freecad-1.1.4/FreeCAD_1.1.4-Linux-x86_64-py311.AppImage'
            run(ssh + [f'tar -xf {remote}/input.tar -C {remote} || exit 1; '
                       f'DIY_A24_BASE={remote}/base.FCStd DIY_A24_OUT={remote}/out '
                       f'PYTHONDONTWRITEBYTECODE=1 LIBGL_ALWAYS_SOFTWARE=1 xvfb-run -a {app} '
                       f'-u {remote}/user.cfg -s {remote}/system.cfg '
                       f'{remote}/tools/fianchi_a24_vista.FCMacro > {remote}/freecad.log 2>&1; '
                       f'if [ -s {remote}/out/A24-R-fianco.step ]; then '
                       f'tar -cf {remote}/output.tar -C {remote}/out {" ".join(sorted(OUTPUTS | {REPORT}))}; '
                       f'else tail -n 25 {remote}/freecad.log; exit 1; fi'], timeout=180)
            archive_path = local / 'output.tar'
            run(scp + [f'{host}:{remote}/output.tar', str(archive_path)])
            with tarfile.open(archive_path) as archive:
                members = archive.getmembers()
                if len(members) != len(OUTPUTS) + 1 or any(not member.isfile() for member in members):
                    raise ValueError('File inattesi nel risultato FreeCAD')
                files = {member.name: archive.extractfile(member).read() for member in members}
            record = verify(files)
            if record['base_sha256'] != expected_base or hashes != source_hashes():
                raise ValueError('Sorgenti o base A24 cambiate durante il collaudo')
        finally:
            run(ssh + [f'rm -rf -- {remote}'])
    record['sorgenti_sha256'] = hashes
    files[REPORT] = (json.dumps(record, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--host')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.check:
        record = verify({p.name: p.read_bytes() for p in args.out.iterdir() if p.is_file()})
        if record['sorgenti_sha256'] != source_hashes():
            raise SystemExit('Collaudo nominale da rigenerare: sorgenti modificate')
    else:
        if args.out.exists() or not args.host or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*', args.host):
            parser.error('indicare una nuova cartella e un alias SSH valido')
        files = generate(args.host)
        args.out.mkdir(parents=True, exist_ok=False)
        for name, raw in files.items():
            (args.out / name).write_bytes(raw)
    print('A24 L/R: due nativi, due STEP e prove geometriche coerenti.')


if __name__ == '__main__':
    main()
