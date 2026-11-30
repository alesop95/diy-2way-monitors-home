"""Verifica il DXF salvato, comprese le diagonali rispetto ai due frontali."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import unittest
from uuid import uuid4


ROOT = Path(__file__).resolve().parents[1]


class TavolaFianchiA24(unittest.TestCase):
    def test_quote_e_diagonale_errata(self):
        build = ROOT / 'build'
        build.mkdir(exist_ok=True)
        temporary = build / f'test-fianchi-a24-{uuid4().hex}'
        temporary.mkdir()
        self.addCleanup(self.clean_output, temporary)
        correct, mirrored = (temporary / name for name in ('normale', 'specchiata'))
        self.check_dxf(correct, mirrored)

    def clean_output(self, temporary):
        resolved = temporary.resolve()
        self.assertEqual(resolved.parent, (ROOT / 'build').resolve())
        shutil.rmtree(resolved)

    def check_dxf(self, correct, mirrored):
        command = [sys.executable, '-B', str(ROOT / 'tools/tavola_fianchi_a24.py'), '--solo-verifica']
        result = subprocess.run([*command, '--out', str(correct)], capture_output=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr.decode(errors='replace'))
        report = json.loads((correct / 'riscontro.json').read_bytes())
        self.assertEqual(report['profili_riletti'], 22)
        self.assertTrue(report['unita_mm'])
        self.assertFalse(report['rilascio_costruttivo'])
        self.assertEqual(report['fori_m3_qz_mm'], {
            'L': [[134.5, 87], [115.5, 63]], 'R': [[115.5, 87], [134.5, 63]],
        })

        result = subprocess.run([*command, '--out', str(mirrored), '--errore-diagonale-r'],
                                capture_output=True, timeout=60)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(b'Profilo CADCraft differente', result.stderr)
        self.assertFalse((mirrored / 'riscontro.json').exists())


if __name__ == '__main__':
    unittest.main()
