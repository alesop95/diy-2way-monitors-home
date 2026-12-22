"""Prove dell'inventario, della copia e del recupero delle sorgenti di ricerca."""

from contextlib import redirect_stderr
import hashlib
import io
import json
import os
from pathlib import Path, PureWindowsPath
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

if __package__:
    from . import backup_ricerca
else:
    import backup_ricerca


ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "tools/backup_ricerca.py"


class BackupFixture(unittest.TestCase):
    def setUp(self):
        space = tempfile.TemporaryDirectory(prefix="backup-ricerca-test-")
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

class BackupRicercaTests(BackupFixture):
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


class BackupPrivatiTests(BackupFixture):
    """La CLI deve selezionare solo i file dichiarati e rifiutare un gruppo vuoto."""

    def setUp(self):
        super().setUp()
        notes = self.source / "_notes"
        notes.mkdir()
        (notes / "config.json").write_bytes(b'{"fixture": true}\n')
        (notes / "gitleaksignore").write_bytes(b"eccezione-di-prova\n")
        (notes / "estraneo.json").write_bytes(b"da-escludere\n")
        archive = notes / "archivio-sessioni"
        archive.mkdir()
        (archive / "sessione.jsonl.gz").write_bytes(b"archivio-opaco-di-prova\n")
        (archive / "sessione.ricevuta.json").write_bytes(b'{"fixture": "ricevuta"}\n')
        self.private_plan = {
            "schema": "backup-ricerca-piano-2",
            "gruppi": [
                {"id": "configurazione", "radice": "_notes", "file": ["config.json", "gitleaksignore"]},
                {"id": "sessioni", "radice": "_notes/archivio-sessioni", "estensioni": [".gz", ".json"],
                 "richiesti": [], "minimo_file": 1},
            ],
        }

    def use_private_plan(self):
        self.spec.write_text(json.dumps(self.private_plan), encoding="utf-8")

    def rewrite_archive(self, transform):
        with zipfile.ZipFile(self.backup) as z:
            data = {n: z.read(n) for n in z.namelist()}
        transform(data)
        with zipfile.ZipFile(self.backup, "w") as z:
            for name, blob in data.items():
                z.writestr(name, blob)

    def test_exact_files_recover_without_originals_and_exclude_same_extension(self):
        self.use_private_plan()
        stats = self.run_ok("crea", self.backup, local=True)
        self.assertEqual(stats["file"], 4)
        self.source.rename(self.work / "sorgente-scollegata")
        self.run_ok("ripristina", self.backup, self.restored)
        self.assertEqual((self.restored / "_notes/config.json").read_bytes(), b'{"fixture": true}\n')
        self.assertEqual((self.restored / "_notes/gitleaksignore").read_bytes(), b"eccezione-di-prova\n")
        self.assertEqual((self.restored / "_notes/archivio-sessioni/sessione.jsonl.gz").read_bytes(), b"archivio-opaco-di-prova\n")
        self.assertFalse((self.restored / "_notes/estraneo.json").exists())

    def test_missing_exact_file_prevents_publication(self):
        self.use_private_plan()
        (self.source / "_notes/config.json").unlink()
        run = self.run_cli("crea", self.backup, local=True)
        self.assertEqual(run.returncode, 2)
        self.assertIn("richiesto", run.stderr)
        self.assertFalse(self.backup.exists())

    def test_empty_archive_group_prevents_publication(self):
        self.use_private_plan()
        for path in (self.source / "_notes/archivio-sessioni").iterdir():
            path.unlink()
        run = self.run_cli("crea", self.backup, local=True)
        self.assertEqual(run.returncode, 2)
        self.assertIn("minimo", run.stderr)
        self.assertFalse(self.backup.exists())

    def test_output_may_be_in_unselected_private_directory(self):
        self.use_private_plan()
        output = self.source / "_notes/backup-privati/copia.zip"
        self.assertEqual(self.run_ok("crea", output, local=True)["file"], 4)
        self.assertEqual(self.run_ok("verifica", output)["file"], 4)
        old = output.read_bytes()
        self.assertEqual(self.run_cli("crea", output, local=True).returncode, 2)
        self.assertEqual(output.read_bytes(), old)

    def test_output_in_recursively_selected_directory_is_rejected(self):
        self.use_private_plan()
        output = self.source / "_notes/archivio-sessioni/copia.zip"
        run = self.run_cli("crea", output, local=True)
        self.assertEqual(run.returncode, 2)
        self.assertIn("fuori", run.stderr)
        self.assertFalse(output.exists())

    def test_inventory_must_not_add_its_receipt_to_the_next_backup(self):
        self.use_private_plan()
        inside = self.source / "_notes/archivio-sessioni/inventario.json"
        run = self.run_cli("inventario", "--out", inside, local=True)
        self.assertEqual(run.returncode, 2, run.stderr)
        self.assertIn("fuori", run.stderr)
        self.assertFalse(inside.exists())
        outside = self.source / "_notes/inventario.json"
        self.assertEqual(self.run_ok("inventario", "--out", outside, local=True)["file"], 4)
        self.assertTrue(outside.is_file())
        excluded = self.source / "_notes/archivio-sessioni/inventario.txt"
        self.assertEqual(self.run_ok("inventario", "--out", excluded, local=True)["file"], 4)
        self.assertTrue(excluded.is_file())
        self.assertEqual(self.run_ok("crea", self.backup, local=True)["file"], 4)

    def test_inventory_handles_a_path_the_platform_cannot_resolve(self):
        self.use_private_plan()
        receipt = self.work / "inventario.json"
        resolve = Path.resolve

        def resolver(path, *args, **kwargs):
            if path == receipt:
                # Alcune versioni di pathlib segnalano come RuntimeError una risoluzione fallita.
                raise RuntimeError("Percorso non risolvibile")
            return resolve(path, *args, **kwargs)

        args = ["backup_ricerca.py", "--radice", str(self.source), "--piano", str(self.spec),
                "inventario", "--out", str(receipt)]
        stderr = io.StringIO()
        with patch.object(Path, "resolve", resolver), patch.object(sys, "argv", args), redirect_stderr(stderr):
            self.assertEqual(backup_ricerca.main(), 2)
        self.assertIn("Destinazione non risolvibile", stderr.getvalue())
        self.assertFalse(receipt.exists())

    def test_verify_and_restore_reject_a_valid_backup_for_a_different_plan(self):
        self.run_ok("crea", self.backup, local=True)  # Archivio della ricerca, v1, integro.
        original = self.backup.read_bytes()
        self.use_private_plan()
        for args in (("verifica", self.backup), ("ripristina", self.backup, self.restored)):
            with self.subTest(command=args[0]):
                run = self.run_cli("--piano", self.spec, *args)
                self.assertEqual(run.returncode, 2, run.stderr)
                self.assertIn("piano atteso", run.stderr)
                self.assertFalse(self.restored.exists())
        self.assertEqual(self.backup.read_bytes(), original)
        self.assertEqual(self.run_ok("verifica", self.backup)["file"], 3)

    def test_matching_plan_checks_backup_without_originals(self):
        self.use_private_plan()
        self.run_ok("crea", self.backup, local=True)
        self.source.rename(self.work / "sorgente-scollegata")
        # L'ordine dichiarato delle liste non ha effetto sulla selezione.
        self.private_plan["gruppi"][0]["file"].reverse()
        self.private_plan["gruppi"][1]["estensioni"].reverse()
        self.private_plan["gruppi"].reverse()
        self.use_private_plan()
        # La verifica legge il piano atteso e lo ZIP da soli.
        self.assertEqual(self.run_ok("verifica", self.backup, local=True)["file"], 4)
        self.assertEqual(self.run_ok("ripristina", self.backup, self.restored, local=True)["file"], 4)
        self.assertEqual((self.restored / "_notes/config.json").read_bytes(), b'{"fixture": true}\n')

    def test_inventory_leaves_sqlite_companion_paths_available(self):
        for exact in (False, True):
            if exact:
                self.private_plan["gruppi"] = [
                    {"id": "db", "radice": "fonti", "file": ["ricerca.sqlite"]},
                ]
                self.use_private_plan()
            for suffix in ("-wal", "-journal"):
                with self.subTest(exact=exact, suffix=suffix):
                    receipt = self.database.with_name(self.database.name + suffix)
                    run = self.run_cli("inventario", "--out", receipt, local=True)
                    self.assertEqual(run.returncode, 2, run.stderr)
                    self.assertIn("fuori", run.stderr)
                    self.assertFalse(receipt.exists())

    @unittest.skipUnless(os.name == "nt", "Usa la risoluzione dei percorsi di Windows")
    def test_inventory_checks_the_windows_destination_name(self):
        self.use_private_plan()
        directory = self.source / "_notes/archivio-sessioni"
        receipt = directory / "inventario.json."
        run = self.run_cli("inventario", "--out", receipt, local=True)
        self.assertEqual(run.returncode, 2, run.stderr)
        self.assertIn("fuori", run.stderr)
        self.assertFalse((directory / "inventario.json").exists())

    def test_unlisted_member_rejected_even_with_correct_hash(self):
        self.use_private_plan()
        self.run_ok("crea", self.backup, local=True)

        def inject(data):
            blob = b"iniettato\n"
            data["_notes/estraneo.json"] = blob
            manifest = json.loads(data["_manifesto-ricerca.json"])
            manifest["file"]["_notes/estraneo.json"] = {
                "gruppo": "configurazione", "byte": len(blob), "sha256": hashlib.sha256(blob).hexdigest()}
            data["_manifesto-ricerca.json"] = json.dumps(manifest).encode()

        self.rewrite_archive(inject)
        run = self.run_cli("ripristina", self.backup, self.restored)
        self.assertEqual(run.returncode, 2)
        self.assertIn("fuori piano", run.stderr)
        self.assertFalse(self.restored.exists())

    def test_manifest_cannot_drop_entire_required_archive_group(self):
        self.use_private_plan()
        self.run_ok("crea", self.backup, local=True)

        def remove(data):
            manifest = json.loads(data["_manifesto-ricerca.json"])
            for name in list(manifest["file"]):
                if name.startswith("_notes/archivio-sessioni/"):
                    del manifest["file"][name]
                    del data[name]
            data["_manifesto-ricerca.json"] = json.dumps(manifest).encode()

        self.rewrite_archive(remove)
        run = self.run_cli("ripristina", self.backup, self.restored)
        self.assertEqual(run.returncode, 2)
        self.assertIn("minimo", run.stderr)
        self.assertFalse(self.restored.exists())

    def test_invalid_file_lists_and_minimums_fail_before_publication(self):
        rows = [
            {"id": "configurazione", "radice": "_notes", "file": ["../esterno"]},
            {"id": "configurazione", "radice": "_notes", "file": ["config.json", "CONFIG.json"]},
            {"id": "configurazione", "radice": "_notes", "file": []},
            {"id": "configurazione", "radice": "_notes", "file": ["."]},
            {"id": "sessioni", "radice": "_notes/archivio-sessioni", "estensioni": [".gz"], "richiesti": [], "minimo_file": True},
            {"id": "sessioni", "radice": "_notes/archivio-sessioni", "estensioni": [".gz"], "richiesti": [], "minimo_file": 0},
        ]
        for row in rows:
            with self.subTest(row=row):
                self.private_plan["gruppi"] = [row]
                self.use_private_plan()
                self.assertEqual(self.run_cli("crea", self.backup, local=True).returncode, 2)
                self.assertFalse(self.backup.exists())


class DestinationPathTests(unittest.TestCase):
    def test_windows_path_spellings_agree_for_destination_comparison(self):
        examples = (
            ("C:/prova/fonti/ricevuta.json", "//?/C:/prova/fonti/ricevuta.json"),
            ("//server/prova/fonti/ricevuta.json", "//?/UNC/server/prova/fonti/ricevuta.json"),
            ("C:/prova/fonti/ricevuta.json", "C:/prova/fonti/ricevuta.json. "),
        )
        for ordinary, extended in examples:
            with self.subTest(path=ordinary):
                normal = backup_ricerca.comparable_path(PureWindowsPath(ordinary))
                alternate = backup_ricerca.comparable_path(PureWindowsPath(extended))
                self.assertEqual(normal, alternate)

    def test_comparison_accepts_a_volume_mount_and_recognizes_its_identity(self):
        volume = PureWindowsPath("//?/Volume{00000000-0000-0000-0000-000000000001}/")
        destination = backup_ricerca.comparable_path(volume / "fonti/ricevuta.json")
        local = PureWindowsPath("C:/fonti")
        remote = PureWindowsPath("D:/altre-fonti")
        with patch.object(backup_ricerca.os.path, "samefile",
                          side_effect=lambda a, b: (a, b) == (volume / "fonti", local)):
            self.assertEqual(backup_ricerca.relative_destination(destination, local), PureWindowsPath("ricevuta.json"))
            self.assertIsNone(backup_ricerca.relative_destination(destination, remote))


if __name__ == "__main__":
    unittest.main()
