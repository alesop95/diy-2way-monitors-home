"""La ricevuta lega il Full e il suo descrittore alla copia effettiva."""

import hashlib
from contextlib import nullcontext, redirect_stderr, redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
from runpy import run_path
import shutil
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
from datetime import date, datetime, timezone

from agenda_studio import render
import consegna_full_studio as consegna
from manutenzione_studio import INTERVENTI, calendario, controlla, valuta
from consegna_full_studio import blocco_consegna, publish


verifica = run_path(str(Path(__file__).with_name('check-pending-actions.py')))['verifica_copia_veeam']


class ManutenzioneStudio(unittest.TestCase):
    def test_il_controllo_di_manutenzione_accetta_ascolto_attivo_e_respinge_api_incoerente(self):
        state = {
            'services': {'diy-monitor-dsp.service': ['active', 'enabled'],
                         'diy-listening-control.service': ['active', 'enabled'],
                         'pipewire.service': ['active', 'enabled'],
                         'wireplumber.service': ['active', 'enabled'],
                         'fluidsynth.service': ['active', 'enabled']},
            'panel_sha256': 'kit',
            'audio': {'state': 'Running', 'ready': True, 'mute': False, 'volume': -24, 'error': None},
            'free_home_bytes': 65 * 10**9,
            'latest_full': '2026-12-07',
            'points': 5, 'retention': 5,
        }
        self.assertEqual(valuta(state, 'kit'), [])
        with patch.dict(state['audio'], {'mute': None}):
            warnings = valuta(state, 'kit')
            self.assertTrue(any('API' in warning for warning in warnings))
        state['audio']['ready'] = False
        warnings = valuta(state, 'kit')
        self.assertTrue(any('mute' in warning for warning in warnings))
        state['free_home_bytes'] = 1
        warnings = valuta(state, 'diverso')
        for expected in ('spazio', 'versione'):
            self.assertTrue(any(expected.casefold() in warning.casefold() for warning in warnings))

    def test_le_scadenze_si_recuperano_a_login_discontinui_senza_disco(self):
        studio_data = "2026-12-07"
        registro = {"banco_audio": studio_data, "revisione_software": studio_data,
                    "prova_recupero": studio_data}
        ricevuta = {"data_full": studio_data, "file_verificati": 2}
        before = calendario(date(2027, 1, 5), studio_data, registro, ricevuta)
        self.assertFalse(any(row["da_fare"] for row in before.values()))
        after = calendario(date(2027, 3, 10), studio_data, registro, ricevuta)
        self.assertTrue(after["prova_recupero"]["da_fare"])
        self.assertTrue(after["full_veeam"]["da_fare"])
        self.assertTrue(after["banco_audio"]["da_fare"])
        self.assertFalse(after["copia_esterna"]["da_fare"])
        next_full = calendario(date(2027, 3, 10), "2027-03-10", registro, ricevuta)
        self.assertFalse(next_full["full_veeam"]["da_fare"])
        self.assertTrue(next_full["copia_esterna"]["da_fare"])
        self.assertEqual(next_full["copia_esterna"]["scadenza"], "2027-03-10")
        same_day = calendario(date(2026, 12, 7), studio_data, registro,
                              dict(ricevuta, punto="primo"), punto="secondo")
        self.assertTrue(same_day["copia_esterna"]["da_fare"])

    def test_la_prima_copia_chiede_un_deposito_configurato(self):
        studio_data = "2026-12-07"
        oggi = date(2026, 12, 9)
        pending = calendario(oggi, studio_data, {}, {}, punto="primo")["copia_esterna"]
        self.assertTrue(pending["da_fare"])
        self.assertIn("deposito definitivo", pending["nota"])
        self.assertEqual(INTERVENTI["copia_esterna"], "Verificare la copia esterna Veeam")
        proof = {"data_full": studio_data, "file_verificati": 2, "punto": "primo"}
        completed = calendario(oggi, studio_data, {}, proof, punto="primo")["copia_esterna"]
        self.assertFalse(completed["da_fare"])
        self.assertNotIn("nota", completed)

    def test_in_assenza_del_catalogo_la_revisione_resta_visibile(self):
        state = Path(__file__).with_name("test_backup_ubuntu.py").parent
        with patch("manutenzione_studio.stato_audio", side_effect=OSError("audio")):
            with patch("manutenzione_studio.stato_veeam", side_effect=OSError("catalogo")):
                report = controlla(state, "a" * 64, date(2026, 12, 7))
        self.assertEqual(report["esito"], 2)
        self.assertEqual(report["scadenze"]["copia_esterna"]["stato"], "da_verificare")
        self.assertTrue(report["scadenze"]["revisione_software"]["da_fare"])
        self.assertTrue(any("catalogo" in warning for warning in report["avvisi"]))

    def test_agenda_stantia_e_testo_con_caratteri_html(self):
        project = Path(__file__).resolve().parents[1]
        style = json.loads((project / "config/documenti/personale-tecnico.json").read_text(encoding="utf-8"))
        report = {"utc": "2026-12-07T08:00:00+00:00", "avvisi": ["Controllare <Veeam>"]}
        html = render(report, style, datetime(2026, 12, 9, tzinfo=timezone.utc))
        self.assertIn("L’ultimo controllo non è recente", html)
        self.assertIn("&lt;Veeam&gt;", html)
        self.assertNotIn("<Veeam>", html)


class CopiaVeeam(unittest.TestCase):
    def setUp(self):
        space = tempfile.TemporaryDirectory(prefix="test-ricevuta-")
        self.addCleanup(space.cleanup)
        self.root = Path(space.name).resolve()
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

    @unittest.skipUnless(sys.platform == "win32", "Blocco della consegna sulla postazione Windows")
    def test_il_blocco_impedisce_due_consegne_e_si_rilascia(self):
        with patch("consegna_full_studio.NOTES", self.root):
            with blocco_consegna():
                with self.assertRaisesRegex(ValueError, "consegna Full è in corso"):
                    with blocco_consegna():
                        self.fail("Una seconda scrittura dovrebbe essere respinta")
            self.assertFalse((self.root / ".consegna-full-studio.lock").exists())
            with blocco_consegna():
                self.assertTrue((self.root / ".consegna-full-studio.lock").exists())

    @unittest.skipUnless(sys.platform == "linux", "Blocco della consegna sulla macchina Ubuntu")
    def test_il_blocco_ubuntu_vive_nello_stato_locale_e_serializza_le_consegne(self):
        state = self.root / "stato-locale"
        state.mkdir(mode=0o700)
        self.addCleanup(shutil.rmtree, state)
        lockfile = state / ".consegna-full-studio.lock"
        with blocco_consegna(state):
            self.assertTrue(lockfile.is_file())
            self.assertEqual(lockfile.stat().st_mode & 0o777, 0o600)
            inode = lockfile.stat().st_ino
            with self.assertRaisesRegex(ValueError, "consegna Full è in corso"):
                with blocco_consegna(state):
                    self.fail("Una seconda consegna deve attendere la prima")
        with blocco_consegna(state):
            self.assertEqual(lockfile.stat().st_ino, inode)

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

    def test_rilettura_confronta_la_ricevuta_con_il_full_sorgente(self):
        record = {"date": "2026-12-07", "stamp": "2026-12-07T100235", "files": [dict(row) for row in self.rows]}
        session = "sessione di prova"
        destination = self.root / record["stamp"]
        destination.mkdir()
        self.addCleanup(shutil.rmtree, destination)
        for row in self.rows:
            shutil.copyfile(self.root / row["file"], destination / row["file"])
        proof = {"date": record["date"], "session_id": session, "files": record["files"]}
        (destination / "provenienza.json").write_text(json.dumps(proof), encoding="utf-8")
        receipt = destination / "verifica-copia.json"
        receipt.write_text(json.dumps(list(reversed(self.rows))), encoding="utf-8")
        self.assertEqual(publish(record, session, self.root, local=True), destination)

        altro_descrittore = b"secondo!"
        (destination / "backup.vbm").write_bytes(altro_descrittore)
        impronta = hashlib.sha256(altro_descrittore).hexdigest()
        unrelated = [dict(row, sha256=impronta) if row["file"] == "backup.vbm" else row for row in self.rows]
        receipt.write_text(json.dumps(unrelated), encoding="utf-8")
        self.assertEqual(len(verifica(receipt, impronte=True)), 2)
        partial = self.root / f".{record['date']}.in-corso"
        partial.mkdir()
        (partial / consegna.ORIGIN).write_text(json.dumps(proof), encoding="utf-8")
        for row in self.rows:
            shutil.copyfile(self.root / row["file"], partial / row["file"])
        with patch.object(consegna, "copy_file", side_effect=AssertionError("trasferimento inatteso")):
            for mode in (False, True):
                with self.assertRaisesRegex(ValueError, "ricevuta.*Full sorgente"):
                    publish(record, session, self.root, local=mode)
        self.assertTrue(partial.is_dir())
        self.assertFalse((self.root / record["date"]).exists())

    def fake_transfer(self, row, folder, local):
        shutil.copyfile(self.root / row["file"], folder / row["file"])

    def test_due_full_dello_stesso_giorno_dalla_postazione_restano_distinti(self):
        first = {"date": "2026-12-07", "stamp": "2026-12-07T100235", "files": self.rows}
        second = dict(first, stamp="2026-12-07T120200")
        dated = self.root / first["date"]
        dated.mkdir()
        old_proof = json.dumps({"date": first["date"], "session_id": "sessione precedente", "files": self.rows})
        (dated / consegna.ORIGIN).write_text(old_proof, encoding="utf-8")
        with patch.object(consegna, "copy_file", side_effect=self.fake_transfer):
            older = publish(first, "prima sessione", self.root)
            newer = publish(second, "seconda sessione", self.root)
        self.assertEqual((older.name, newer.name), (first["stamp"], second["stamp"]))
        self.assertEqual((dated / consegna.ORIGIN).read_text(encoding="utf-8"), old_proof)
        for folder, session in ((older, "prima sessione"), (newer, "seconda sessione")):
            proof = json.loads((folder / consegna.ORIGIN).read_bytes())
            self.assertEqual(proof["session_id"], session)
            self.assertEqual(len(verifica(folder / consegna.RECEIPT, impronte=True)), 2)

    def test_riprende_la_stessa_copia_datata_anche_se_era_interrotta(self):
        record = {"date": "2026-12-07", "stamp": "2026-12-07T100235", "files": self.rows}
        session = "sessione di prova"
        dated = self.root / record["date"]
        staged = self.root / f".{dated.name}.in-corso"
        staged.mkdir()
        proof = {"date": record["date"], "session_id": session, "files": self.rows}
        (staged / consegna.ORIGIN).write_text(json.dumps(proof), encoding="utf-8")
        with patch.object(consegna, "copy_file", side_effect=self.fake_transfer):
            self.assertEqual(publish(record, session, self.root, local=True), dated)
        self.assertFalse(staged.exists())
        with patch.object(consegna, "copy_file", side_effect=AssertionError("trasferimento ripetuto")):
            for mode in (False, True):
                self.assertEqual(publish(record, session, self.root, local=mode), dated)
        self.assertFalse((self.root / record["stamp"]).exists())

    def test_rifiuta_una_data_diversa_da_quella_del_full(self):
        record = {"date": "2026-12-07", "stamp": "2026-12-08T100235", "files": self.rows}
        with patch.object(consegna, "copy_file", side_effect=AssertionError("trasferimento inatteso")):
            with self.assertRaisesRegex(ValueError, "Data e orario"):
                publish(record, "sessione di prova", self.root)
        self.assertFalse((self.root / record["date"]).exists())

    def test_preferisce_il_full_completo_a_un_vecchio_parziale_dello_stesso_full(self):
        record = {"date": "2026-12-07", "stamp": "2026-12-07T100235", "files": self.rows}
        session = "sessione di prova"
        with patch.object(consegna, "copy_file", side_effect=self.fake_transfer):
            final = publish(record, session, self.root, local=True)
        partial = self.root / f".{record['date']}.in-corso"
        partial.mkdir()
        shutil.copyfile(final / consegna.ORIGIN, partial / consegna.ORIGIN)
        with patch.object(consegna, "copy_file", side_effect=AssertionError("trasferimento inatteso")):
            for mode in (False, True):
                self.assertEqual(publish(record, session, self.root, local=mode), final)
        self.assertTrue(partial.is_dir())
        self.assertFalse((self.root / record["date"]).exists())

    def test_provenienza_datata_illeggibile_ferma_la_consegna(self):
        record = {"date": "2026-12-07", "stamp": "2026-12-07T100235", "files": self.rows}
        dated = self.root / record["date"]
        dated.mkdir()
        origin = dated / consegna.ORIGIN
        origin.write_text("{}", encoding="utf-8")
        read_text = Path.read_text

        def read_without_permission(path, *args, **kwargs):
            if path == origin:
                raise PermissionError("Ricevuta illeggibile")
            return read_text(path, *args, **kwargs)

        with (
            patch.object(Path, "read_text", read_without_permission),
            patch.object(consegna, "copy_file", side_effect=AssertionError("trasferimento inatteso")),
            self.assertRaisesRegex(PermissionError, "Ricevuta illeggibile"),
        ):
            publish(record, "sessione di prova", self.root)
        self.assertFalse((self.root / record["stamp"]).exists())

    def test_provenienza_datata_invalida_non_blocca_la_rilettura_con_orario(self):
        record = {"date": "2026-12-07", "stamp": "2026-12-07T100235", "files": self.rows}
        session = "sessione di prova"
        with patch.object(consegna, "copy_file", side_effect=self.fake_transfer):
            final = publish(record, session, self.root, local=True)
        dated = self.root / record["date"]
        dated.mkdir()
        origin = dated / consegna.ORIGIN
        with patch.object(consegna, "copy_file", side_effect=AssertionError("trasferimento inatteso")):
            with self.subTest(provenienza="JSON malformato"):
                origin.write_text("{", encoding="utf-8")
                self.assertEqual(publish(record, session, self.root, local=True), final)
            origin.unlink()
            with self.subTest(provenienza="directory"):
                origin.mkdir()
                self.assertEqual(publish(record, session, self.root, local=True), final)

    def test_riprende_il_parziale_datato_se_quello_con_orario_non_ha_provenienza(self):
        record = {"date": "2026-12-07", "stamp": "2026-12-07T100235", "files": self.rows}
        session = "sessione di prova"
        partial = self.root / f".{record['date']}.in-corso"
        partial.mkdir()
        proof = {"date": record["date"], "session_id": session, "files": self.rows}
        (partial / consegna.ORIGIN).write_text(json.dumps(proof), encoding="utf-8")
        timed = self.root / f".{record['stamp']}.in-corso"
        timed.mkdir()
        with patch.object(consegna, "copy_file", side_effect=self.fake_transfer):
            final = publish(record, session, self.root)
        self.assertEqual(final, self.root / record["date"])
        self.assertEqual(list(timed.iterdir()), [])
        self.assertFalse(partial.exists())

    def test_riprende_il_parziale_datato_se_la_finale_con_orario_e_di_un_altro_full(self):
        record = {"date": "2026-12-07", "stamp": "2026-12-07T100235", "files": self.rows}
        session = "sessione di prova"
        with patch.object(consegna, "copy_file", side_effect=self.fake_transfer):
            final_other = publish(record, "altra sessione", self.root)
        other_proof = (final_other / consegna.ORIGIN).read_bytes()
        partial = self.root / f".{record['date']}.in-corso"
        partial.mkdir()
        proof = {"date": record["date"], "session_id": session, "files": self.rows}
        (partial / consegna.ORIGIN).write_text(json.dumps(proof), encoding="utf-8")
        with patch.object(consegna, "copy_file", side_effect=self.fake_transfer):
            final = publish(record, session, self.root)
        self.assertEqual(final, self.root / record["date"])
        self.assertEqual((final_other / consegna.ORIGIN).read_bytes(), other_proof)
        self.assertFalse(partial.exists())

    def test_riprende_il_parziale_con_piu_byte_gia_verificabili(self):
        record = {"date": "2026-12-07", "stamp": "2026-12-07T100235", "files": self.rows}
        session = "sessione di prova"
        proof = {"date": record["date"], "session_id": session, "files": self.rows}
        for winner in ("date", "stamp"):
            with self.subTest(winner=winner):
                deposit = self.root / winner
                deposit.mkdir()
                for name in ("date", "stamp"):
                    stage = deposit / f".{record[name]}.in-corso"
                    stage.mkdir()
                    (stage / consegna.ORIGIN).write_text(json.dumps(proof), encoding="utf-8")
                    suffix = ".vbm" if name == winner else ".vbk"
                    payload = next(row["file"] for row in self.rows if row["file"].endswith(suffix))
                    shutil.copyfile(self.root / payload, stage / payload)
                with patch.object(consegna, "copy_file", side_effect=self.fake_transfer):
                    final = publish(record, session, deposit)
                self.assertEqual(final.name, record[winner])
                self.assertEqual(len(verifica(final / consegna.RECEIPT, impronte=True)), 2)

    def test_il_parziale_datato_incompatibile_lascia_usare_il_nome_con_orario_libero(self):
        record = {"date": "2026-12-07", "stamp": "2026-12-07T100235", "files": self.rows}
        session = "sessione di prova"
        proof = {"date": record["date"], "session_id": session, "files": self.rows}
        partial = self.root / f".{record['date']}.in-corso"
        partial.mkdir()
        (partial / consegna.ORIGIN).write_text(json.dumps(proof), encoding="utf-8")
        altered = partial / self.rows[0]["file"]
        altered.write_bytes(b"fals")
        with patch.object(consegna, "copy_file", side_effect=self.fake_transfer):
            final = publish(record, session, self.root, local=True)
        self.assertEqual(final.name, record["stamp"])
        self.assertEqual(altered.read_bytes(), b"fals")

    @unittest.skipUnless(sys.platform == "linux", "Collegamenti simbolici su deposito Linux")
    def test_il_parziale_datato_restera_utilizzabile_se_il_nome_con_orario_e_bloccato(self):
        record = {"date": "2026-12-07", "stamp": "2026-12-07T100235", "files": self.rows}
        session = "sessione di prova"
        proof = {"date": record["date"], "session_id": session, "files": self.rows}
        for case in ("finale", "temporaneo"):
            with self.subTest(case=case):
                deposit = self.root / case
                deposit.mkdir()
                dated = deposit / f".{record['date']}.in-corso"
                timed = deposit / f".{record['stamp']}.in-corso"
                for stage in (dated, timed):
                    stage.mkdir()
                    (stage / consegna.ORIGIN).write_text(json.dumps(proof), encoding="utf-8")
                archive = self.rows[0]["file"]
                shutil.copyfile(self.root / archive, timed / archive)
                link = deposit / record["stamp"] if case == "finale" else timed / f"{self.rows[1]['file']}.part"
                link.symlink_to(deposit / "assente")
                with patch.object(consegna, "copy_file", side_effect=self.fake_transfer):
                    final = publish(record, session, deposit)
                self.assertEqual(final.name, record["date"])
                self.assertTrue(link.is_symlink())

    def test_il_deposito_scollegato_dopo_la_lettura_sorgente_blocca_la_copia(self):
        mountpoints = ["/mnt/deposito-di-prova\n", "/\n"]
        stato = self.root / "stato"
        device = self.root.stat().st_dev
        stat = Path.stat

        def stat_con_deposito_esterno(path, *args, **kwargs):
            if path in (Path("/"), Path("/home")):
                return SimpleNamespace(st_dev=device + 1)
            return stat(path, *args, **kwargs)

        with (
            patch.object(sys, "argv", ["consegna", "--sessione", "sessione", "--deposito-esterno", str(self.root)]),
            patch.object(sys, "platform", "linux"),
            patch.object(Path, "stat", stat_con_deposito_esterno),
            patch.dict(os.environ, {"XDG_STATE_HOME": str(stato)}),
            patch.object(consegna.subprocess, "check_output", side_effect=mountpoints),
            patch.object(consegna.subprocess, "run"),
            patch.object(consegna, "inspect", return_value=({"state": "Success", "stamp": "2026-12-07T100235",
                                                             "date": "2026-12-07", "points": 5,
                                                             "point_id": "punto"}, "sessione")),
            patch.object(consegna, "blocco_consegna", return_value=nullcontext()) as copy_lock,
            patch.object(consegna, "publish", return_value=self.root / "destinazione") as publish_copy,
            patch.object(consegna, "scrivi_json") as write_receipt,
            redirect_stderr(StringIO()) as stderr,
            redirect_stdout(StringIO()),
        ):
            with self.assertRaises(SystemExit) as failure:
                consegna.main()
            self.assertEqual(failure.exception.code, 2)
            self.assertIn("deposito esterno", stderr.getvalue())
            copy_lock.assert_called_once_with(stato / "diy-studio-maintenance")
            publish_copy.assert_not_called()
            write_receipt.assert_not_called()

    @unittest.skipUnless(sys.platform == "linux", "Consegna locale su Ubuntu")
    def test_consegna_linux_rilegge_e_rifiuta_una_copia_alterata(self):
        record = {"date": "2026-12-07", "stamp": "2026-12-07T100235",
                  "files": [dict(row, path="/home/veeam-repo/" + row["file"]) for row in self.rows]}
        second = dict(record, stamp="2026-12-07T120200")
        destination = self.root / record["stamp"]
        state = self.root / "stato-locale"
        self.addCleanup(shutil.rmtree, destination, ignore_errors=True)
        self.addCleanup(shutil.rmtree, self.root / second["stamp"], ignore_errors=True)
        self.addCleanup(shutil.rmtree, state, ignore_errors=True)
        original_copy = shutil.copyfile
        with patch("consegna_full_studio.shutil.copyfile",
                   side_effect=lambda src, dst: original_copy(self.root / src.name, dst)):
            with blocco_consegna(state):
                result = publish(record, "sessione di prova", self.root, local=True)
                another = publish(second, "altra sessione", self.root, local=True)
        self.assertEqual(result, destination)
        self.assertNotEqual(result, another)
        self.assertEqual(another.name, "2026-12-07T120200")
        with patch("consegna_full_studio.shutil.copyfile", side_effect=AssertionError("copia ripetuta")):
            self.assertEqual(publish(record, "sessione di prova", self.root, local=True), destination)
            (destination / "punto nuovo.vbk").write_bytes(b"fals")
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                publish(record, "sessione di prova", self.root, local=True)


if __name__ == '__main__':
    unittest.main()
