"""Prove dell'inventario, della copia e del recupero delle sorgenti di ricerca."""

import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest
import zipfile


ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "tools/backup_ricerca.py"


class BackupRicercaTests(unittest.TestCase):
    def setUp(self):
        build = ROOT / "build"
        build.mkdir(exist_ok=True)
        space = tempfile.TemporaryDirectory(dir=build, prefix="backup-ricerca-test-")
        self.addCleanup(space.cleanup)
        self.work = Path(space.name)
        self.source = self.work / "source"
        (self.source / "tesi").mkdir(parents=True)
        (self.source / "fonti").mkdir()
        (self.source / "tesi/main.tex").write_bytes(b"tesi\n")
        (self.source / "tesi/main.aux").write_bytes(b"intermedio\n")
        (self.source / "fonti/scheda.md").write_bytes(b"scheda\n")
        self.database = self.source / "fonti/ricerca.sqlite"
        with sqlite3.connect(self.database) as conn:
            conn.execute("CREATE TABLE letture (fonte TEXT)")
            conn.execute("INSERT INTO letture VALUES ('prova')")
        conn.close()
        self.spec = self.work / "piano.json"
        self.spec.write_text(json.dumps({
            "schema": "backup-ricerca-piano-1",
            "gruppi": [
                {"id": "tesi", "radice": "tesi", "estensioni": [".tex"], "richiesti": ["main.tex"]},
                {"id": "dati", "radice": "fonti", "estensioni": [".md", ".sqlite"],
                 "richiesti": ["ricerca.sqlite"]},
            ],
        }), encoding="utf-8")
        self.backup = self.work / "ricerca.zip"
        self.restored = self.work / "recupero"

    def run_cli(self, *args, local=False):
        options = ["--radice", str(self.source), "--piano", str(self.spec)] if local else []
        return subprocess.run([sys.executable, "-B", str(CLI), *options, *map(str, args)],
                              capture_output=True, encoding="utf-8", timeout=30,
                              env=dict(os.environ, PYTHONIOENCODING="utf-8"))

    def run_ok(self, *args, **kwargs):
        run = self.run_cli(*args, **kwargs)
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def test_inventory_archive_and_new_tree_recover_without_original_files(self):
        receipt = self.work / "inventario.json"
        stats = self.run_ok("inventario", "--out", receipt, local=True)
        self.assertEqual(stats["file"], 3)
        stored = json.loads(receipt.read_bytes())
        self.assertEqual(set(stored["file"]), {"tesi/main.tex", "fonti/scheda.md", "fonti/ricerca.sqlite"})
        self.run_ok("crea", self.backup, local=True)
        self.source.rename(self.work / "originali-scollegati")
        self.assertEqual(self.run_ok("verifica", self.backup)["file"], 3)
        recovered = self.run_ok("ripristina", self.backup, self.restored)
        self.assertEqual(recovered["sqlite_verificati"], 1)
        self.assertEqual((self.restored / "tesi/main.tex").read_bytes(), b"tesi\n")
        self.assertFalse((self.restored / "tesi/main.aux").exists())
        with sqlite3.connect(self.restored / "fonti/ricerca.sqlite") as db:
            self.assertEqual(db.execute("SELECT fonte FROM letture").fetchall(), [("prova",)])
        db.close()

    def test_required_input_cannot_disappear_silently(self):
        (self.source / "tesi/main.tex").rename(self.source / "tesi/altro.tex")
        run = self.run_cli("crea", self.backup, local=True)
        self.assertEqual(run.returncode, 2, run.stderr)
        self.assertIn("richiesto", run.stderr)
        self.assertFalse(self.backup.exists())

    def test_live_sqlite_wal_blocks_an_incomplete_copy(self):
        conn = sqlite3.connect(self.database)
        self.addCleanup(conn.close)
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("INSERT INTO letture VALUES ('in WAL')")
        conn.commit()
        self.assertGreater(self.database.with_name(self.database.name + "-wal").stat().st_size, 0)
        run = self.run_cli("crea", self.backup, local=True)
        self.assertEqual(run.returncode, 2, run.stderr)
        self.assertIn("SQLite", run.stderr)
        self.assertFalse(self.backup.exists())

    def test_illegible_database_cannot_be_published_as_a_recoverable_copy(self):
        self.database.write_bytes(b"database corrotto\n")
        run = self.run_cli("crea", self.backup, local=True)
        self.assertEqual(run.returncode, 2, run.stderr)
        self.assertIn("SQLite", run.stderr)
        self.assertFalse(self.backup.exists())

    def test_same_size_corruption_rejected_before_restore(self):
        self.run_ok("crea", self.backup, local=True)
        with zipfile.ZipFile(self.backup) as archive:
            changed = {name: archive.read(name) for name in archive.namelist()}
        changed["tesi/main.tex"] = b"falso"
        with zipfile.ZipFile(self.backup, "w") as archive:
            for name, blob in changed.items():
                archive.writestr(name, blob)
        run = self.run_cli("ripristina", self.backup, self.restored)
        self.assertEqual(run.returncode, 2, run.stderr)
        self.assertIn("SHA-256", run.stderr)
        self.assertFalse(self.restored.exists())

    def test_restore_refuses_existing_destination_and_unsafe_members(self):
        self.run_ok("crea", self.backup, local=True)
        self.restored.mkdir()
        marker = self.restored / "esistente"
        marker.write_bytes(b"salvo\n")
        self.assertEqual(self.run_cli("ripristina", self.backup, self.restored).returncode, 2)
        self.assertEqual(marker.read_bytes(), b"salvo\n")
        with zipfile.ZipFile(self.backup, "a") as archive:
            archive.writestr("../fuori.txt", b"prova")
        target = self.work / "nuovo"
        run = self.run_cli("ripristina", self.backup, target)
        self.assertEqual(run.returncode, 2, run.stderr)
        self.assertIn("Percorso", run.stderr)
        self.assertFalse(target.exists())


if __name__ == "__main__":
    unittest.main()
