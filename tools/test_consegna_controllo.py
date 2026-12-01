"""Ricostruzione e verifica del kit del pannello da una copia pulita."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import unittest
from uuid import uuid4
from zipfile import ZipFile

from font_intrawelt import FONT_FILES


ROOT = Path(__file__).resolve().parents[1]


class KitControllo(unittest.TestCase):
    def setUp(self):
        self.root = ROOT / 'build' / ('test-kit-controllo-' + uuid4().hex)
        self.root.mkdir(parents=True)
        self.addCleanup(self.cleanup)
        self.source = self.root / 'sorgenti'
        for folder in ('config/controllo-ascolto', 'config/systemd/user'):
            shutil.copytree(ROOT / folder, self.source / folder)
        for name in ('consegna_controllo', 'controllo_ascolto', 'monitor_dsp', 'ascolto_alsa',
                     'ascolto_pipewire', 'dsp_pipewire', 'pannello_ascolto', 'font_intrawelt'):
            self.copy('tools/' + name + '.py')
        self.copy('docs/61-camilladsp-manuale-tecnico.md')
        self.fonts = self.root / 'risorse'
        self.fonts.mkdir()
        for name in FONT_FILES:
            (self.fonts / name).write_bytes(('fixture ' + name).encode())
        self.zip = self.source / 'build/controllo-ascolto/controllo-ascolto.zip'

    def cleanup(self):
        path = self.root.resolve()
        if path.parent != (ROOT / 'build').resolve() or not path.name.startswith('test-kit-controllo-'):
            raise RuntimeError('Directory della prova inattesa')
        shutil.rmtree(path)

    def copy(self, relative):
        target = self.source / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / relative, target)

    def run_kit(self, *args, cwd=None, fonts=None):
        return subprocess.run([sys.executable, '-B', 'tools/consegna_controllo.py', *args],
                              cwd=cwd or self.source,
                              env=dict(os.environ, INTRAWELT_FONT_DIR=str(fonts or self.fonts)),
                              capture_output=True, text=True, timeout=15)

    def test_build_e_verifica_da_sorgenti_senza_artefatti_precedenti(self):
        self.assertFalse((self.source / 'build').exists())
        result = self.run_kit()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.run_kit('--check').returncode, 0)
        output = self.root / 'estratto'
        with ZipFile(self.zip) as archive:
            for name in FONT_FILES:
                self.assertEqual(archive.read('assets/' + name), (self.fonts / name).read_bytes())
            archive.extractall(output)
        result = self.run_kit('--verify-installed', '.', cwd=output, fonts=self.root / 'inesistente')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(json.loads(result.stdout)['hardware_qualified'])

    def test_font_mancante_non_produce_un_kit(self):
        result = self.run_kit(fonts=self.root / 'inesistente')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('INTRAWELT_FONT_DIR', result.stderr)
        self.assertFalse(self.zip.exists())

    def test_manifesto_troncato_non_verifica_un_ripristino(self):
        self.assertEqual(self.run_kit().returncode, 0)
        output = self.root / 'estratto-incompleto'
        with ZipFile(self.zip) as archive:
            archive.extractall(output)
        manifest_path = output / 'manifest.json'
        manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
        del manifest['files']['config/systemd/user/diy-listening-control.service']
        manifest_path.write_text(json.dumps(manifest), encoding='utf-8')
        result = self.run_kit('--verify-installed', '.', cwd=output)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('diy-listening-control.service', result.stderr)


if __name__ == '__main__':
    unittest.main()
