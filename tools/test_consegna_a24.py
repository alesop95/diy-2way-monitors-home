"""Contratto del fascicolo A24, responsabilità e integrità dei file consegnati."""
import csv
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch
import zipfile

import consegna_a24 as kit


class FascicoloA24(unittest.TestCase):
    def test_generazione_senza_derivati_build(self):
        read = Path.read_bytes

        def versioned_only(path):
            if path.is_relative_to(kit.ROOT / 'build'):
                raise FileNotFoundError(path)
            return read(path)

        with patch.object(Path, 'read_bytes', versioned_only):
            self.assertGreater(len(kit.verify_bundle(kit.bundle())['file']), 20)

    def test_fascicolo_riproducibile_con_pannelli_e_vie(self):
        result = kit.bundle()
        self.assertEqual(result, kit.bundle())
        record = kit.verify_bundle(result)
        self.assertFalse(record['rilascio_costruttivo'])
        self.assertFalse(record['hardware_qualificato'])
        self.assertFalse(record['acquisti_autorizzati'])
        with zipfile.ZipFile(io.BytesIO(result)) as archive:
            names = archive.namelist()
            self.assertIn('docs/70-realizzazione/70a-scheda-collaudo-a24.md', names)
            self.assertTrue(all(kit.ASSEMBLY + '/' + name in names for name in kit.ASSEMBLY_OUTPUTS))
            self.assertFalse(any(name.startswith('build/') for name in names))
            panels = list(csv.DictReader(io.StringIO(archive.read('distinta-pannelli.csv').decode('utf-8'))))
            self.assertEqual(sum(p['materiale'] == 'MDF' for p in panels), 14)
            self.assertEqual({(p['cassa'], p['pezzo']) for p in panels if 'MDF Ø50' in p['lavorazione']},
                             {('L', 'FiancoSinistro'), ('R', 'FiancoDestro')})
            wiring = list(csv.DictReader(io.StringIO(archive.read('mappa-quattro-vie.csv').decode('utf-8'))))
            self.assertEqual([(w['linea'], w['potenza'], w['poli']) for w in wiring],
                             [('L05', 'P05', '1+/1-'), ('L06', 'P06', '2+/2-'),
                              ('L07', 'P07', '1+/1-'), ('L08', 'P08', '2+/2-')])

    def test_rifiuta_step_alterato_prima_di_firmare(self):
        read = Path.read_bytes

        def altered(path):
            content = read(path)
            return content + b'alterato' if path.name == 'A24-R-fianco.step' else content

        with patch.object(Path, 'read_bytes', altered), self.assertRaisesRegex(ValueError, 'impronte'):
            kit.bundle()

    def test_rifiuta_file_alterato_dopo_la_consegna(self):
        original = io.BytesIO(kit.bundle())
        modified = io.BytesIO()
        with zipfile.ZipFile(original) as source, zipfile.ZipFile(modified, mode='w') as result:
            for name in source.namelist():
                result.writestr(name, b'alterata' if name == 'distinta-pannelli.csv' else source.read(name))
        with self.assertRaisesRegex(ValueError, 'distinta-pannelli.csv'):
            kit.verify_bundle(modified.getvalue())

    def test_rifiuta_la_perdita_di_distinta_o_cad_anche_se_il_manifesto_concorda(self):
        with zipfile.ZipFile(io.BytesIO(kit.bundle())) as source:
            for missing in ('distinta-pannelli.csv', kit.ASSEMBLY + '/A24-R-fianco.step'):
                with self.subTest(missing=missing):
                    record = json.loads(source.read('manifest.json'))
                    del record['file'][missing]
                    modified = io.BytesIO()
                    with zipfile.ZipFile(modified, 'w') as archive:
                        for name in record['file']:
                            archive.writestr(name, source.read(name))
                        archive.writestr('manifest.json', json.dumps(record))
                    with self.assertRaisesRegex(ValueError, missing):
                        kit.verify_bundle(modified.getvalue())


if __name__ == '__main__':
    unittest.main()
