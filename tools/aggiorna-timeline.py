"""Aggiorna la timeline con le intestazioni del registro operativo corrente."""

import argparse
from pathlib import Path
import re
from runpy import run_path


ROOT = Path(__file__).resolve().parents[1]
ENGINE = run_path(str(ROOT / 'tools/costruisci-timeline.py'))
HEADING = re.compile(r'^#{2,3}[ \t]+(?P<title>.+)$', flags=re.M)
ENTRY = re.compile(r'^MS-(\d+)\s+[-–]\s+(?:(\d{4}-\d{2}-\d{2})\s+[-–]\s+)?(.+)$')
BODY_DATE = re.compile(r'^(?:Data:[ \t]*)?(\d{4}-\d{2}-\d{2})(?=[.\s]|$)')


def numbered_entries(text, decisions=None):
    decisions = decisions or {}
    for heading, block in ENGINE['blocchi'](text, HEADING):
        entry = ENTRY.fullmatch(heading['title'].strip())
        if not entry:
            continue
        number, date, title = entry.groups()
        if not date:
            date_match = BODY_DATE.match(block)
            if not date_match:
                continue
            date = date_match[1]
        fields = ENGINE['campi'](block)
        references = sorted({int(value) for value in ENGINE['RE_RIF_ADR'].findall(block)})
        reason = fields.get('legame_con_il_progetto') or fields.get('ratio', '')
        source = 'dichiarata nel registro' if reason else ''
        if not reason:
            for reference in references:
                reason = decisions.get(reference, {}).get('motivazione', '')
                if reason:
                    source = f'ADR-{reference:03d}'
                    break
        area = fields.get('area', 'altro').lower()
        yield number, {
            'data': date,
            'titolo': f'MS-{number} - {title}',
            'commit': next(iter(fields.get('commit', '').split()), ''),
            'file': fields.get('perimetro', ''),
            'motivo': fields.get('esito') or ' '.join(block.split('\n\n', 1)[0].split()),
            'ragione': reason,
            'fonte': source,
            'adr': references,
            'area': area if area in ENGINE['COLORE'] else 'altro',
        }


def entries(root):
    text = (root / ENGINE['REGISTRO']).read_text(encoding='utf-8')
    numbered = dict(numbered_entries(text, ENGINE['decisioni'](str(root))))
    legacy = [entry for entry in ENGINE['microstep'](str(root))
              if not any(number in numbered for number in re.findall(r'\bMS-(\d+)\b', entry['titolo']))]
    return sorted([*legacy, *numbered.values()], key=lambda row: (row['data'], row['titolo']))


def self_test():
    fixture = '''## MS-332 - 2026-11-30 - Backup e ripristino

Esito: due impronte verificate.

### MS-182 - Compilazione del rapporto

Data: 2026-10-01

## MS-303 - Consolidamento dei PDF

2026-11-20. Prima descrizione.

### MS-003 - Giorno assente

Fase storica.

## Passi successivi

Prosa fuori dal registro.
'''
    found = dict(numbered_entries(fixture))
    assert {number: row['data'] for number, row in found.items()} == {
        '332': '2026-11-30', '182': '2026-10-01', '303': '2026-11-20',
    }
    assert found['332']['motivo'] == 'due impronte verificate.'
    assert 'Prosa fuori' not in ENGINE['html'](list(found.values()), 'prova')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        self_test()
        print('Timeline: intestazione datata ed esito verificati')
        return 0
    rows = entries(ROOT)
    destination = ROOT / ENGINE['USCITA']
    output = ENGINE['html'](rows, ROOT.name)
    if args.check:
        if not destination.is_file() or destination.read_text(encoding='utf-8') != output:
            print('Timeline arretrata. Eseguire python tools/aggiorna-timeline.py')
            return 1
    else:
        destination.write_text(output, encoding='utf-8', newline='\n')
    print(f'Timeline allineata: {len(rows)} voci, ultima data {rows[-1]["data"]}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
