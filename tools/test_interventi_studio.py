"""Prove del punto d'ingresso condiviso e del rapporto persistente."""

from concurrent.futures import ThreadPoolExecutor, TimeoutError as FutureTimeout
from contextlib import redirect_stdout
from datetime import date, datetime, timedelta, timezone
from io import StringIO
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from threading import Event
import time
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch
from uuid import uuid4
from zipfile import ZipFile

import interventi_studio
import manutenzione_studio


TOOLS = Path(__file__).resolve().parent
REPORT = Path("docs/10-ambiente/rapporto-interventi-studio.md")
TODAY = date.today().isoformat()


class InterventiStudio(unittest.TestCase):
    def setUp(self):
        self.root = TOOLS.parent / "_notes" / f"test-interventi-{uuid4().hex}"
        self.root.mkdir(parents=True)
        self.addCleanup(shutil.rmtree, self.root)
        self.state = self.root / "stato"

    def cli(self, *args, state=None):
        bootstrap = (
            "import sys; from pathlib import Path; "
            "sys.path.insert(0, sys.argv.pop(1)); from interventi_studio import main; "
            "raise SystemExit(main(sys.argv[2:], radice=Path(sys.argv[1])))"
        )
        result = subprocess.run(
            [sys.executable, "-B", "-c", bootstrap, str(TOOLS), str(self.root),
             "--stato", str(state or self.state), *args],
            capture_output=True, text=True, timeout=30,
        )
        self.assertTrue(result.stdout, result.stderr)
        return result.returncode, json.loads(result.stdout)

    def receipt(self, name="prova.zip", *, wrong_console=False):
        observed = {
            "api": {"hardware": False, "mute": True, "ready": False,
                    "state": "Inactive", "volume": -60.0},
            "pre_restore_boot_id": str(uuid4()), "rebuilt_boot_id": str(uuid4()),
            "verified_bytes": 128, "verified_files": 2,
        }
        summary = {
            "dati": observed, "rete": False, "sorgente_staccata_al_secondo_avvio": True,
            "servizi_attivi": ["diy-listening-control.service", "diy-monitor-dsp.service", "pipewire.service"],
            "full": [{"file": f"private{ext}", "sha256": "a" * 64, "byte": size}
                     for ext, size in ((".vbk", 200), (".vbm", 8))],
        }
        path = self.root / name
        with ZipFile(path, "w") as archive:
            archive.writestr("esito.json", json.dumps(summary))
            console = dict(observed, verified_bytes=127) if wrong_console else observed
            archive.writestr("restored-console.log", "prompt $ " + json.dumps(console))
            archive.writestr("restored-image-info.json", json.dumps({"format": "qcow2"}))
        return path

    def record(self, receipt, day=TODAY, **kwargs):
        return self.cli("registra", "prova_recupero", "--ricevuta", str(receipt), "--data", day, **kwargs)

    def test_contract_lists_actions_without_writes(self):
        code, result = self.cli("contratto")
        self.assertEqual(code, 0)
        self.assertEqual(set(result["interventi"]),
                         {"banco_audio", "revisione_software", "full_veeam", "copia_esterna", "prova_recupero"})
        self.assertFalse((self.root / REPORT).exists())
        self.assertFalse(self.state.exists())

    def test_agenda_mostra_la_prova_appena_registrata_senza_un_nuovo_controllo(self):
        self.state.mkdir()
        ultimo = self.state / "ultimo.json"
        snapshot = {"utc": datetime.now(timezone.utc).isoformat(), "avvisi": [], "esito": 0,
                    "studio": {"latest_full": TODAY, "latest_full_id": "punto"},
                    "scadenze": {"prova_recupero": {"ultima": None, "scadenza": TODAY, "da_fare": True}}}
        ultimo.write_text(json.dumps(snapshot), encoding="utf-8")
        before = ultimo.read_bytes()
        code, result = self.record(self.receipt())
        self.assertEqual((code, result["esito"]), (0, "completato"), result)
        code, status = self.cli("stato")
        self.assertEqual(code, 0)
        due = (date.fromisoformat(TODAY) + timedelta(days=90)).isoformat()
        self.assertEqual(status["scadenze"]["prova_recupero"]["scadenza"], due)
        self.assertFalse(status["scadenze"]["prova_recupero"]["da_fare"])

        for script, option, expected in (
            ("manutenzione_studio.py", "--agenda", f"Previsto - Provare il recupero su un sistema separato - {due}"),
            ("agenda_studio.py", "--genera", f"Scadenza {due}</small></div><span class='status'>In programma"),
        ):
            with self.subTest(script=script):
                result = subprocess.run(
                    [sys.executable, "-B", str(TOOLS / script), "--stato", str(self.state), option],
                    capture_output=True, encoding="utf-8", errors="replace", timeout=10,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                output = (self.state / "agenda.html").read_text(encoding="utf-8") if option == "--genera" else result.stdout
                self.assertIn(expected, output)
        self.assertEqual(ultimo.read_bytes(), before)

    def test_report_and_calendar_are_replayable_from_empty_local_state(self):
        self.state.mkdir()
        receipt = self.receipt()
        code, result = self.record(receipt)
        self.assertEqual((code, result["esito"]), (0, "completato"), result)
        report = self.root / REPORT
        first = report.read_bytes()
        self.assertIn(b"128 byte", first)
        self.assertNotIn(b"private", first)
        self.assertNotIn(receipt.name.encode(), first)
        other_state = self.root / "secondo-stato"
        other_state.mkdir()
        code, result = self.record(receipt, state=other_state)
        self.assertEqual((code, result["gia_registrato"]), (0, True))
        self.assertEqual(first, report.read_bytes())
        calendar = json.loads((other_state / "scadenze.json").read_text(encoding="utf-8"))
        self.assertEqual(calendar["prova_recupero"], TODAY)

    def test_synchronization_preserves_newer_local_dates_and_avoids_rewrite(self):
        earlier = (date.today() - timedelta(days=1)).isoformat()
        self.assertEqual(self.record(self.receipt(), earlier)[0], 0)
        new_state = self.root / "stato-studio"
        code, result = self.cli("sincronizza", state=new_state)
        self.assertEqual((code, result["modificato"]), (0, True))
        local = new_state / "scadenze.json"
        self.assertEqual(json.loads(local.read_text(encoding="utf-8"))["prova_recupero"], earlier)
        local.write_text(json.dumps({"prova_recupero": TODAY}), encoding="utf-8")
        mtime = local.stat().st_mtime_ns
        code, result = self.cli("sincronizza", state=new_state)
        self.assertEqual((code, result["modificato"]), (0, False))
        self.assertEqual(json.loads(local.read_text(encoding="utf-8"))["prova_recupero"], TODAY)
        self.assertEqual(local.stat().st_mtime_ns, mtime)

    def test_calendar_writers_sharing_state_preserve_both_dates(self):
        self.state.mkdir()
        calendar = self.state / "scadenze.json"
        rows = {f"prova_recupero:{TODAY}": {"data": TODAY, "prova": "Secondo avvio verificato."}}
        first_read, second_started, release_first = Event(), Event(), Event()
        original_read = manutenzione_studio.leggi_stato

        def pause_first_read(path):
            value = original_read(path)
            if path == calendar and not first_read.is_set():
                first_read.set()
                if not release_first.wait(5):
                    raise TimeoutError("La prova non ha ripreso il primo aggiornamento")
            return value

        def manual_registration():
            second_started.set()
            return manutenzione_studio.main()

        arguments = ["manutenzione_studio.py", "--stato", str(self.state), "--registra", "banco_audio"]
        with (patch.object(interventi_studio, "leggi_stato", pause_first_read),
              patch.object(manutenzione_studio, "leggi_stato", pause_first_read),
              patch("sys.argv", arguments), redirect_stdout(StringIO()), ThreadPoolExecutor(max_workers=2) as pool):
            first = pool.submit(interventi_studio.aggiorna_scadenze, self.state, rows)
            try:
                self.assertTrue(first_read.wait(3))
                second = pool.submit(manual_registration)
                self.assertTrue(second_started.wait(3))
                try:
                    second.result(timeout=0.4)
                except FutureTimeout:
                    pass
            finally:
                release_first.set()
            self.assertTrue(first.result(timeout=5))
            self.assertEqual(second.result(timeout=5), 0)
        self.assertEqual(original_read(calendar), {"banco_audio": TODAY, "prova_recupero": TODAY})

    def test_manual_registration_does_not_rewrite_the_same_date(self):
        calendar = self.state / "scadenze.json"
        args = ["manutenzione_studio.py", "--stato", str(self.state), "--registra", "banco_audio"]
        with patch("sys.argv", args), redirect_stdout(StringIO()):
            self.assertEqual(manutenzione_studio.main(), 0)
            os.utime(calendar, ns=(1_000_000_000, 1_000_000_000))
            earlier_mtime = calendar.stat().st_mtime_ns
            self.assertEqual(manutenzione_studio.main(), 0)
        self.assertEqual(calendar.stat().st_mtime_ns, earlier_mtime)

    def test_calendar_timeout_preserves_report_and_retry_recovers_the_date(self):
        receipt = self.receipt()
        calendar = self.state / "scadenze.json"
        reports = self.root / REPORT
        arguments = ["--stato", str(self.state), "registra", "prova_recupero", "--ricevuta", str(receipt),
                     "--data", TODAY]
        clock = SimpleNamespace(monotonic=Mock(side_effect=(0, 5)), sleep=Mock())
        output = StringIO()
        with (manutenzione_studio.blocco_scadenze(self.state), patch.object(manutenzione_studio, "time", clock),
              redirect_stdout(output)):
            self.assertEqual(interventi_studio.main(arguments, radice=self.root), 2)
        self.assertIn("Aggiornamento del calendario locale già in corso", json.loads(output.getvalue())["motivo"])
        self.assertFalse(calendar.exists())
        first_report = reports.read_bytes()
        code, result = self.record(receipt)
        self.assertEqual((code, result["gia_registrato"]), (0, True))
        self.assertEqual(reports.read_bytes(), first_report)
        self.assertEqual(manutenzione_studio.leggi_stato(calendar), {"prova_recupero": TODAY})

    def test_invalid_evidence_does_not_close_calendar_or_report(self):
        code, result = self.record(self.receipt(wrong_console=True))
        self.assertEqual((code, result["esito"]), (2, "errore"))
        self.assertFalse((self.root / REPORT).exists())
        self.assertFalse((self.state / "scadenze.json").exists())

    def test_concurrent_distinct_receipts_preserve_both_proofs(self):
        self.state.mkdir()
        a = self.receipt("prima.zip")
        b = self.receipt("seconda.zip")
        with ThreadPoolExecutor(max_workers=2) as pool:
            first = pool.submit(self.record, a)
            second = pool.submit(self.record, b)
            self.assertEqual(first.result()[0], 0)
            self.assertEqual(second.result()[0], 0)
        code, result = self.cli("stato")
        self.assertEqual(code, 0)
        self.assertEqual(len(result["registrazioni"]), 2)

    def test_failed_bench_does_not_close_and_can_be_retried(self):
        import interventi_studio as studio

        args = ["--stato", str(self.state), "esegui", "banco_audio"]
        with redirect_stdout(StringIO()), patch.object(studio, "su_studio"), patch.object(
            studio, "identita_banco", return_value="a" * 64
        ), patch.object(
            studio, "banco_audio", side_effect=subprocess.CalledProcessError(1, "collaudo")
        ):
            self.assertEqual(studio.main(args, radice=self.root), 2)
        self.assertFalse((self.state / "scadenze.json").exists())
        self.assertFalse((self.root / REPORT).exists())
        self.state.mkdir()
        with redirect_stdout(StringIO()), patch.object(studio, "su_studio"), patch.object(
            studio, "identita_banco", return_value="a" * 64
        ), patch.object(
            studio, "banco_audio", return_value="Banco su file a 44,1 e 48 kHz."
        ) as bench:
            self.assertEqual(studio.main(args, radice=self.root), 0)
            self.assertEqual(studio.main(args, radice=self.root), 0)
        self.assertEqual(bench.call_count, 1)

    def test_audio_bench_key_changes_with_the_binary_on_the_same_day(self):
        import interventi_studio as studio

        binary = self.root / "motore"
        binary.write_bytes(b"build-a")
        with patch.object(studio, "MOTORE_BANCO", binary):
            first = studio.identita_banco(TOOLS.parent, TODAY)
            binary.write_bytes(b"build-b")
            second = studio.identita_banco(TOOLS.parent, TODAY)
        self.assertNotEqual(first, second)

    def test_copy_replay_rechecks_the_requested_depot(self):
        import interventi_studio as studio

        self.state.mkdir()
        receipt = self.state / "copia-esterna.json"
        receipt.write_text('{"file_verificati": 2}', encoding="utf-8")
        initial = self.root / "disco-uno"
        second = self.root / "disco-due"
        initial.mkdir()
        second.mkdir()
        args = ["--stato", str(self.state), "esegui", "copia_esterna", "--sessione", str(uuid4()), "--deposito-esterno"]
        with redirect_stdout(StringIO()), patch.object(studio, "copia_esterna", side_effect=(
            "Due file verificati.", studio.Problema("Deposito non verificato")
        )) as copy:
            self.assertEqual(studio.main([*args, str(initial)], radice=self.root), 0)
            self.assertEqual(studio.main([*args, str(second)], radice=self.root), 2)
        self.assertEqual([call.args[-1] for call in copy.call_args_list], [initial, second])
        self.assertEqual(len(studio.leggi_rapporto(self.root / REPORT)), 1)

    def test_stale_software_cache_keeps_revision_due(self):
        import interventi_studio as studio

        self.state.mkdir()
        args = ["--stato", str(self.state), "esegui", "revisione_software"]
        output = ["pipewire:\n  Installed: 1.0\n", "0 upgraded, 0 newly installed, 0 to remove and 0 not upgraded.\n"]
        with redirect_stdout(StringIO()) as result, patch.object(studio, "su_studio"), patch.object(
            studio, "freschezza_indici_apt", return_value=False
        ), patch("subprocess.check_output", side_effect=output) as comandi:
            self.assertEqual(studio.main(args, radice=self.root), 1)
        self.assertEqual(comandi.call_args.args[0], ["apt-get", "--simulate", "--no-remove", "upgrade"])
        self.assertEqual(json.loads(result.getvalue())["esito"], "in_attesa")
        _, state = self.cli("stato")
        self.assertTrue(state["scadenze"]["revisione_software"]["da_fare"])
        self.assertTrue((self.state / "revisione-software-ultima.json").is_file())
        self.assertFalse((self.root / REPORT).exists())

    def test_indici_apt_data_dell_ultimo_aggiornamento_locale(self):
        import interventi_studio as studio

        apt_dir = self.root / "apt"
        lists = apt_dir / "lists"
        lists.mkdir(parents=True)
        marker = apt_dir / "periodic/update-success-stamp"
        marker.parent.mkdir()
        release = lists / "archive_ubuntu_dists_release_InRelease"
        release.touch()
        old = time.time() - 230 * 86400
        os.utime(release, (old, old))
        self.assertFalse(studio.freschezza_indici_apt(apt_dir))
        marker.touch()
        self.assertTrue(studio.freschezza_indici_apt(apt_dir))
        os.utime(marker, (old, old))
        self.assertFalse(studio.freschezza_indici_apt(apt_dir))
        marker.touch()
        release.unlink()
        self.assertFalse(studio.freschezza_indici_apt(apt_dir))

    def test_revisione_apt_registra_il_piano_una_volta(self):
        import interventi_studio as studio

        args = ["--stato", str(self.state), "esegui", "revisione_software"]
        output = ["pipewire:\n  Installed: 1.0\n", "191 upgraded, 0 newly installed, 0 to remove and 15 not upgraded.\n"]
        with redirect_stdout(StringIO()) as result, patch.object(studio, "su_studio"), patch.object(
            studio, "freschezza_indici_apt", return_value=True
        ), patch("subprocess.check_output", side_effect=output) as comandi:
            self.assertEqual(studio.main(args, radice=self.root), 0)
            self.assertEqual(studio.main(args, radice=self.root), 0)
        primo, secondo = map(json.loads, result.getvalue().splitlines())
        self.assertFalse(primo["gia_registrato"])
        self.assertTrue(secondo["gia_registrato"])
        self.assertIn("191 aggiornabili", secondo["prova"])
        self.assertEqual(comandi.call_count, 2)

    def test_errore_apt_salva_diagnosi_privata_e_lascia_scadenza_aperta(self):
        import interventi_studio as studio

        args = ["--stato", str(self.state), "esegui", "revisione_software"]
        error = subprocess.CalledProcessError(100, ["apt-get"], stderr="Diagnosi locale APT")
        with redirect_stdout(StringIO()) as result, patch.object(studio, "su_studio"), patch(
            "subprocess.check_output", side_effect=["versioni dei pacchetti", error]
        ):
            self.assertEqual(studio.main(args, radice=self.root), 2)
        risposta = json.loads(result.getvalue())
        self.assertIn("uscita 100", risposta["motivo"])
        self.assertNotIn(error.stderr, risposta["motivo"])
        ricevuta = json.loads((self.state / "revisione-software-ultima.json").read_text(encoding="utf-8"))
        self.assertEqual(ricevuta["stderr"], error.stderr)
        self.assertFalse((self.root / REPORT).exists())

    def test_full_at_retention_does_not_offer_start_or_mark_complete(self):
        import interventi_studio as studio

        args = ["--stato", str(self.state), "esegui", "full_veeam"]
        with redirect_stdout(StringIO()) as result, patch.object(studio, "su_studio"), patch.object(
            studio, "stato_veeam", return_value={"retention": 5, "points": 5, "points_marked_corrupt": 0}
        ):
            self.assertEqual(studio.main(args, radice=self.root), 1)
        result = json.loads(result.getvalue())
        self.assertIn("Conservazione al limite (5/5)", result["motivo"])
        self.assertNotIn("job start", result["motivo"])
        self.assertFalse((self.root / REPORT).exists())


if __name__ == "__main__":
    unittest.main()
