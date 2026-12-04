"""Misura il recupero su un albero separato senza copiare collegamenti esterni."""

import hashlib
import os
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import prova_recupero_ubuntu as recupero


class RecuperoUbuntu(unittest.TestCase):
    def setUp(self):
        project = Path(__file__).resolve().parents[1]
        tmp = tempfile.TemporaryDirectory(prefix='test-recupero-ubuntu-', dir=project/'build')
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.source = self.root/'sorgente'
        self.work = self.root/'lavoro'
        self.work.mkdir()
        self.config = self.source/'etc/fstab'
        self.config.parent.mkdir(parents=True)
        self.config.write_bytes(b'UUID=prova / ext4 defaults 0 1\n')
        self.items = {'fstab': 'etc/fstab'}

    def test_recupera_rilegge_e_rimuove_il_campione(self):
        result = recupero.rehearse(self.source,self.work,self.items)
        self.assertEqual(result['files']['fstab']['sha256'],hashlib.sha256(self.config.read_bytes()).hexdigest())
        self.assertEqual(result['bytes'],self.config.stat().st_size)
        self.assertEqual(list(self.work.iterdir()),[])

    def test_alterazione_dopo_la_copia_a_pari_lunghezza(self):
        real_copy = shutil.copyfileobj

        def altered(source, target, length):
            real_copy(source,target,length)
            target.seek(0)
            target.write(b'X')

        with patch.object(recupero.shutil,'copyfileobj',side_effect=altered):
            with self.assertRaisesRegex(ValueError,'SHA-256.*fstab'):
                recupero.rehearse(self.source,self.work,self.items)
        self.assertEqual(list(self.work.iterdir()),[])

    def test_percorsi_fuori_dal_campione_o_destinazione_in_sorgente(self):
        for path in ('../etc/fstab','/etc/fstab','etc//fstab','etc\\fstab'):
            with self.subTest(path=path):
                with self.assertRaisesRegex(ValueError,'Percorso'):
                    recupero.rehearse(self.source,self.work,{'fstab': path})
        with self.assertRaisesRegex(ValueError,'separata'):
            recupero.rehearse(self.source,self.config.parent,self.items)
        with self.assertRaisesRegex(ValueError,'Radice del sistema'):
            recupero.rehearse(Path(self.source.anchor),self.work,self.items)

    def test_mancante_o_directory_non_possono_passare(self):
        for path in ('etc/assente','etc'):
            with self.subTest(path=path):
                with self.assertRaisesRegex(ValueError,'File campione'):
                    recupero.rehearse(self.source,self.work,{'fstab': path})
        self.assertEqual(list(self.work.iterdir()),[])

    def test_il_collegamento_esterno_viene_respinto(self):
        outside = self.root/'fuori'
        outside.write_bytes(b'fuori')
        link = self.source/'link'
        try:
            os.symlink(outside,link)
        except OSError as error:
            self.skipTest(f'Link simbolici non disponibili: {error}')
        with self.assertRaisesRegex(ValueError,'fuori dalla sorgente'):
            recupero.rehearse(self.source,self.work,{'link': 'link'})
        self.assertEqual(list(self.work.iterdir()),[])


if __name__ == '__main__':
    unittest.main()
