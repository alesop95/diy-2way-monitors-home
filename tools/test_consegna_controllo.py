"""Ricostruzione e verifica del kit del pannello da una copia pulita."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import unittest
from unittest.mock import patch
from uuid import uuid4
from zipfile import ZipFile

from font_personali import FONT_FILES
import aggiorna_pannello_studio as release
from aggiorna_pannello_studio import cambia_kit


ROOT = Path(__file__).resolve().parents[1]


class AggiornamentoControllo(unittest.TestCase):
    def test_ripristina_il_kit_precedente_se_l_api_non_torna_in_mute(self):
        root = ROOT / 'build' / ('test-aggiorna-pannello-' + uuid4().hex)
        root.mkdir(parents=True)
        active, candidate, previous = (root / name for name in ('active', 'candidate', 'previous'))

        def cleanup():
            for path in (active, candidate, previous):
                if path.exists():
                    (path / 'versione').unlink(missing_ok=True)
                    path.rmdir()
            root.rmdir()

        self.addCleanup(cleanup)
        for path, version in ((active, 'precedente'), (candidate, 'aggiornato')):
            path.mkdir()
            (path / 'versione').write_text(version, encoding='utf-8')
        events = []

        def failing_check():
            self.assertEqual((active / 'versione').read_text(encoding='utf-8'), 'aggiornato')
            raise ValueError('API: stato estraneo')

        with self.assertRaisesRegex(ValueError, 'stato estraneo'):
            cambia_kit(active, candidate, previous, False, events.append, failing_check)
        self.assertEqual((active / 'versione').read_text(encoding='utf-8'), 'precedente')
        self.assertEqual((candidate / 'versione').read_text(encoding='utf-8'), 'aggiornato')
        self.assertEqual(events, ['stop', 'start', 'stop', 'start'])
        self.assertFalse(previous.exists())


class KitControllo(unittest.TestCase):
    def setUp(self):
        self.root = ROOT / 'build' / ('test-kit-controllo-' + uuid4().hex)
        self.root.mkdir(parents=True)
        self.addCleanup(self.cleanup)
        self.source = self.root / 'sorgenti'
        for folder in ('config/controllo-ascolto', 'config/systemd/user', 'config/pi'):
            shutil.copytree(ROOT / folder, self.source / folder)
        for name in ('consegna_controllo', 'controllo_ascolto', 'monitor_dsp', 'ascolto_alsa',
                     'ascolto_pipewire', 'dsp_pipewire', 'pannello_ascolto', 'font_personali'):
            self.copy('tools/' + name + '.py')
        self.copy('docs/60-dsp/61-camilladsp-manuale-tecnico.md')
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
                              env=dict(os.environ, DIY_STUDIO_FONT_DIR=str(fonts or self.fonts)),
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
            self.assertIn('config/pi/diy-monitor-autonomo.service.in', archive.namelist())
            unit = archive.read('config/pi/diy-listening-control.service.in').decode()
            self.assertIn('After=diy-monitor-autonomo.service', unit)
            self.assertIn('WantedBy=multi-user.target', unit)
            self.assertIn(' --config /etc/diy-listening-control/pannello.json ', unit)
            archive.extractall(output)
        result = self.run_kit('--verify-installed', '.', cwd=output, fonts=self.root / 'inesistente')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(json.loads(result.stdout)['hardware_qualified'])

    def test_font_mancante_non_produce_un_kit(self):
        result = self.run_kit(fonts=self.root / 'inesistente')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('DIY_STUDIO_FONT_DIR', result.stderr)
        self.assertFalse(self.zip.exists())

    def test_il_kit_distribuisce_solo_le_configurazioni_previste(self):
        local = 'config/controllo-ascolto/qualifica-locale.json'
        (self.source / local).write_text('{"esemplare": "prova"}', encoding='utf-8')
        self.assertEqual(self.run_kit().returncode, 0)
        with ZipFile(self.zip) as archive:
            self.assertNotIn(local, archive.namelist())
            self.assertIn('config/controllo-ascolto/mappa-pc.example.json', archive.namelist())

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

    def test_il_kit_corrente_richiede_servizio_pi_e_mappa_pc(self):
        self.assertEqual(self.run_kit().returncode, 0)
        output = self.root / 'estratto-senza-pannello-pi'
        manifest_path = output / 'manifest.json'
        for missing in ('config/pi/diy-listening-control.service.in',
                        'config/controllo-ascolto/mappa-pc.example.json'):
            with self.subTest(missing=missing):
                with ZipFile(self.zip) as archive:
                    archive.extractall(output)
                manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
                self.assertEqual(manifest['schema'], 'kit-ascolto-4')
                (output / missing).unlink()
                del manifest['files'][missing]
                manifest_path.write_text(json.dumps(manifest), encoding='utf-8')
                result = self.run_kit('--verify-installed', '.', cwd=output)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(missing, result.stderr)

    def test_le_installazioni_dal_kit_precedente_restano_verificabili(self):
        self.assertEqual(self.run_kit().returncode, 0)
        output = self.root / 'estratto-pc'
        with ZipFile(self.zip) as archive:
            archive.extractall(output)
        manifest_path = output / 'manifest.json'
        manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
        manifest['schema'] = 'kit-ascolto-3'
        legacy = {"tools/font_personali.py": "tools/font_precedente.py",
                  **{f"assets/{name}": f"assets/font-{i}.ttf" for i, name in enumerate(FONT_FILES)}}
        for name, old in legacy.items():
            (output / name).rename(output / old)
            manifest['files'][old] = manifest['files'].pop(name)
        manifest_path.write_text(json.dumps(manifest), encoding='utf-8')
        result = self.run_kit('--verify-installed', str(output))
        self.assertEqual(result.returncode, 0, result.stderr)
        manifest['schema'] = 'kit-ascolto-1'
        for name in list(manifest['files']):
            if name.startswith('config/pi/'):
                (output / name).unlink()
                del manifest['files'][name]
        manifest_path.write_text(json.dumps(manifest), encoding='utf-8')
        result = self.run_kit('--verify-installed', str(output))
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_anteprima_legge_il_manifesto_presente_e_l_applicazione_chiede_quello_atteso(self):
        self.assertEqual(self.run_kit().returncode, 0)
        raw = self.zip.read_bytes()
        active = self.root / '.local/opt/diy-listening-control'
        with ZipFile(self.zip) as archive:
            archive.extractall(active)
        manifest = active / release.MANIFEST
        manifest.write_bytes(manifest.read_bytes() + b'\n')
        unit = self.root / '.config/systemd/user' / release.SERVICE
        unit.parent.mkdir(parents=True)
        shutil.copyfile(active / release.UNIT_MEMBER, unit)
        status = {"FragmentPath": str(unit), "DropInPaths": "", "UnitFileState": "enabled", "ActiveState": "active"}
        baseline = {"installed_manifest_sha256": "0"*64, "installed_files_sha256": {}}
        with patch.dict(sys.modules, {"fcntl": object()}), patch.object(Path, 'home', return_value=self.root), \
                patch.object(release, 'unit_state', return_value=status), patch.object(release, 'mute_state', return_value={}):
            preview = release.remote_upgrade(raw, baseline, apply=False)
            self.assertEqual(preview['manifesto_sha256'], release.digest(manifest.read_bytes()))
            self.assertFalse(preview['applicato'])
            with self.assertRaisesRegex(ValueError, 'manifesto installato'):
                release.remote_upgrade(raw, baseline, apply=True)


if __name__ == '__main__':
    unittest.main()
