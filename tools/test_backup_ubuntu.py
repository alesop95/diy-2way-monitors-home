"""La ricevuta lega il Full e il suo descrittore alla copia effettiva."""

import hashlib
import json
from pathlib import Path
from runpy import run_path
import unittest
from uuid import uuid4


verifica = run_path(str(Path(__file__).with_name('check-pending-actions.py')))['verifica_copia_veeam']


class CopiaVeeam(unittest.TestCase):
    def setUp(self):
        self.root = Path(__file__).resolve().parents[1] / 'build' / ('test-ricevuta-' + uuid4().hex)
        self.root.mkdir(parents=True)
        self.addCleanup(self.root.rmdir)
        self.receipt = self.root / 'verifica-copia.json'
        self.addCleanup(self.receipt.unlink, missing_ok=True)
        self.rows = []
        for name, raw in [('punto nuovo.vbk', b'file'), ('backup.vbm', b'metadati')]:
            path = self.root / name
            self.addCleanup(path.unlink, missing_ok=True)
            path.write_bytes(raw)
            self.rows.append({'file': name, 'byte': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()})
        self.write_receipt()

    def write_receipt(self):
        self.receipt.write_text(json.dumps(self.rows), encoding='utf-8-sig')

    def test_entrambi_i_file_della_ricevuta(self):
        self.assertEqual(verifica(self.receipt, impronte=True), ['punto nuovo.vbk', 'backup.vbm'])

    def test_alterazione_a_pari_dimensione(self):
        (self.root / 'punto nuovo.vbk').write_bytes(b'fals')
        self.assertEqual(len(verifica(self.receipt)), 2)
        with self.assertRaisesRegex(ValueError, 'SHA-256.*punto nuovo'):
            verifica(self.receipt, impronte=True)

    def test_ricevuta_incompleta_o_fuori_cartella(self):
        self.rows[0]['file'] = '../altro.vbk'
        self.write_receipt()
        with self.assertRaisesRegex(ValueError, 'Nome.*ricevuta'):
            verifica(self.receipt)
        self.rows.pop(0)
        self.write_receipt()
        with self.assertRaisesRegex(ValueError, 'archivio e un descrittore'):
            verifica(self.receipt)

    def test_descrittore_sostituito_da_file_piu_corto(self):
        (self.root / 'backup.vbm').write_bytes(b'x')
        with self.assertRaisesRegex(ValueError, 'Dimensione.*backup.vbm'):
            verifica(self.receipt, impronte=True)


if __name__ == '__main__':
    unittest.main()
