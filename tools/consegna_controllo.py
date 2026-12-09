"""Kit locale riproducibile; nessun trasferimento o installazione automatica."""
import argparse
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
from tempfile import NamedTemporaryFile
import zipfile

from font_personali import FONT_FILES, resolve_fonts

ROOT=Path(__file__).resolve().parents[1]
TARGET=ROOT/'build/controllo-ascolto/controllo-ascolto.zip'
RUNTIME=('controllo_ascolto.py','monitor_dsp.py','ascolto_alsa.py','ascolto_pipewire.py',
         'dsp_pipewire.py','pannello_ascolto.py','consegna_controllo.py')
SERVICE='config/systemd/user/diy-listening-control.service'
PI_FILES=('config/pi/diy-monitor-autonomo.service.in','config/pi/diy-listening-control.service.in',
          'config/pi/mappa-hardware.example.json','config/pi/README.md')
REQUIRED={*(f'tools/{name}' for name in RUNTIME), SERVICE,
          *(f'config/controllo-ascolto/{name}' for name in
            ('index.html','pannello-pipewire.example.json','mix-pipewire.json','ascolto-pipewire.json'))}
CONTROL_FILES = (
    'README.md', 'index.html', 'requirements.txt',
    'ascolto-file.json', 'ascolto-pipewire.json', 'mix-file.json', 'mix-pipewire.json',
    'mappa-alsa.example.json', 'mappa-pc.example.json',
    'pannello-alsa.example.json', 'pannello-file.example.json',
    'pannello-pc.example.json', 'pannello-pipewire.example.json',
)
MANUAL = 'docs/60-dsp/61-camilladsp-manuale-tecnico.md'
PROJECT_FILES = {
    *(f'tools/{name}' for name in (*RUNTIME, 'font_personali.py')),
    *(f'config/controllo-ascolto/{name}' for name in CONTROL_FILES),
    SERVICE, *PI_FILES, MANUAL,
}
SCHEMA = 'kit-ascolto-4'
REQUIRED_V4 = PROJECT_FILES | {f'assets/{name}' for name in FONT_FILES}
V3_FILES = PROJECT_FILES - {'tools/font_personali.py'}
SCHEMAS = {'kit-ascolto-1': REQUIRED,
           'kit-ascolto-2': (V3_FILES - {MANUAL}) | {'docs/61-camilladsp-manuale-tecnico.md'},
           'kit-ascolto-3': V3_FILES, SCHEMA: REQUIRED_V4}


def bundle(font_dir=None):
    font_dir=resolve_fonts(font_dir)
    files = {name: (ROOT / name).read_bytes() for name in PROJECT_FILES}
    for name in FONT_FILES:
        files['assets/'+name]=(font_dir/name).read_bytes()
    manifest={'schema':SCHEMA,'hardware_qualified':False,'auto_deploy':False,
              'files':{p:hashlib.sha256(raw).hexdigest() for p,raw in sorted(files.items())}}
    files['manifest.json']=(json.dumps(manifest,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    output=io.BytesIO()
    with zipfile.ZipFile(output,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for name,raw in sorted(files.items()):
            info=zipfile.ZipInfo(name,(2026,11,23,0,0,0)); info.compress_type=zipfile.ZIP_DEFLATED
            info.external_attr=0o644<<16; archive.writestr(info,raw)
    return output.getvalue()


def verify_installed(folder, *, control_kit=False):
    manifest=json.loads((folder/'manifest.json').read_text(encoding='utf-8'))
    entries=manifest['files']
    if control_kit:
        schema=manifest.get('schema')
        required=SCHEMAS.get(schema) if isinstance(schema,str) else None
        if (required is None or manifest.get('hardware_qualified') is not False
                or manifest.get('auto_deploy') is not False or not isinstance(entries,dict)):
            raise ValueError('Manifesto del kit non valido')
        missing=required-entries.keys()
        if missing:
            raise ValueError('File richiesti assenti dal manifesto: '+', '.join(sorted(missing)))
        if schema != SCHEMA:
            members = [PurePosixPath(name) for name in entries]
            fonts = [p for p in members if p.parent == PurePosixPath('assets') and p.suffix in {'.ttf', '.otf'}]
            resolvers = [p for p in members if p.parent == PurePosixPath('tools') and p.match('font_*.py')]
            if len(fonts) != 2 or (schema != 'kit-ascolto-1' and len(resolvers) != 1):
                raise ValueError('Risorse tipografiche incomplete nel kit precedente')
    folder=folder.resolve()
    for name,expected in entries.items():
        path=(folder/name).resolve()
        if not path.is_relative_to(folder) or hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
            raise ValueError('File diverso o fuori kit: '+name)
    return len(entries)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true'); parser.add_argument('--verify-installed',type=Path)
    parser.add_argument('--font-dir',type=Path,help='Cartella dei font Lato e Roboto Slab già disponibili')
    args=parser.parse_args()
    if args.verify_installed:
        count=verify_installed(args.verify_installed,control_kit=True)
        print(json.dumps({'verified_files':count,'hardware_qualified':False})); return
    raw=bundle(args.font_dir)
    if args.check:
        valid=TARGET.exists() and TARGET.read_bytes()==raw
        print('Kit controllo: '+('coerente' if valid else 'da rigenerare')); raise SystemExit(0 if valid else 1)
    TARGET.parent.mkdir(parents=True,exist_ok=True)
    with NamedTemporaryFile(dir=TARGET.parent,delete=False) as handle:
        temporary=Path(handle.name)
        try:
            handle.write(raw)
            handle.close()
            temporary.replace(TARGET)
        finally:
            handle.close()
            temporary.unlink(missing_ok=True)
    print(json.dumps({'zip':TARGET.relative_to(ROOT).as_posix(),'bytes':len(raw),
                      'sha256':hashlib.sha256(raw).hexdigest(),'auto_deploy':False}))


if __name__=='__main__': main()
