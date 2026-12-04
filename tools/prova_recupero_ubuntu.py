#!/usr/bin/env python3
"""Copia file campione da un albero di recupero Ubuntu e li rilegge isolati."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import tempfile


def sample_path(root, relative):
    parts = relative.split('/')
    if any(part in ('', '.', '..') for part in parts) or any(c in relative for c in '\\:\x00'):
        raise ValueError('Percorso campione non valido')
    try:
        path = root.joinpath(*parts).resolve(strict=True)
    except FileNotFoundError as error:
        raise ValueError('File campione assente') from error
    if not path.is_relative_to(root):
        raise ValueError('Percorso campione fuori dalla sorgente')
    if not path.is_file():
        raise ValueError('File campione non regolare')
    return path


def sample_copy(source, target, role):
    with source.open('rb') as current:
        before = os.fstat(current.fileno())
        expected = hashlib.file_digest(current,'sha256').hexdigest()
        current.seek(0)
        with target.open('xb') as recovered:
            shutil.copyfileobj(current,recovered,length=1024*1024)
        after = source.stat()
    if (not os.path.samestat(before,after) or before.st_size != after.st_size
            or before.st_mtime_ns != after.st_mtime_ns):
        raise ValueError(f'Sorgente cambiata durante la prova: {role}')
    with target.open('rb') as recovered:
        actual = hashlib.file_digest(recovered,'sha256').hexdigest()
    if actual != expected or target.stat().st_size != before.st_size:
        raise ValueError(f'SHA-256 o dimensione diversa nella copia: {role}')
    result = {'bytes': before.st_size, 'sha256': actual}
    if os.name == 'posix':
        mode = stat.S_IMODE(before.st_mode) & 0o777
        target.chmod(mode)
        if stat.S_IMODE(target.stat().st_mode) != mode:
            raise ValueError(f'Permessi ordinari diversi nella copia: {role}')
        result['mode'] = f'{mode:03o}'
    return result


def rehearse(source, work, items):
    root = source.resolve(strict=True)
    destination = work.resolve(strict=True)
    if root == Path(root.anchor) or not root.is_dir():
        raise ValueError('Radice del sistema o sorgente priva di albero separato')
    if destination.is_relative_to(root) or not destination.is_dir():
        raise ValueError('Serve una cartella di lavoro separata dalla sorgente')
    if not items or any(re.fullmatch(r'[a-z0-9][a-z0-9_-]{0,40}',role) is None for role in items):
        raise ValueError('Serve un campione con identificativi validi')
    selected = {role: sample_path(root,rel) for role,rel in items.items()}
    if len(set(selected.values())) != len(selected):
        raise ValueError('Due ruoli puntano allo stesso file campione')
    with tempfile.TemporaryDirectory(prefix='recupero-ubuntu-',dir=destination) as folder:
        reports = {role: sample_copy(path,Path(folder)/role,role) for role,path in selected.items()}
    return {'verified': True, 'bytes': sum(info['bytes'] for info in reports.values()), 'files': reports}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tree',type=Path,required=True,help='Radice del punto montato o dei file recuperati')
    parser.add_argument('--work-dir',type=Path,required=True,help='Cartella esistente per la copia temporanea')
    parser.add_argument('--item',action='append',required=True,metavar='RUOLO=PERCORSO_RELATIVO')
    args = parser.parse_args()
    items = {}
    for spec in args.item:
        role, delimiter, path = spec.partition('=')
        if not delimiter or role in items:
            parser.error('Ogni ruolo deve comparire una volta nella forma RUOLO=PERCORSO_RELATIVO')
        items[role] = path
    try:
        result = rehearse(args.tree,args.work_dir,items)
    except (OSError,ValueError) as error:
        parser.exit(1,f'Prova di recupero non riuscita: {error}\n')
    print(json.dumps(result,sort_keys=True))


if __name__ == '__main__':
    main()
