"""Controprove della configurazione reale di verifica-link, senza accesso alla rete."""

import argparse
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "tools/verifica-link-progetto.json"
CONSUMER = ROOT / "tools/verifica-link-progetto.py"
UNKNOWN = "https://www.nasa.gov/controprova-link-20261214"
SCHEMA = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class ConfigurazioneReale(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec = importlib.util.spec_from_file_location("verifica_link_reale", CONSUMER)
        cls.consumer = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.consumer)
        cls.raw = json.loads(CONFIG.read_text(encoding="utf-8-sig"))

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="verifica-link-contratto-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True,
                       capture_output=True)
        self.scrivi(".gitignore", "_notes/")
        self.conf = self.consumer.normalizza_config(self.raw)
        for field in ("registri_testo", "registri_json"):
            for name in self.conf[field]:
                original = ROOT / name
                self.assertTrue(original.is_file(), name)
                target = self.root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(original, target)
        for field in ("non_fonti", "cache_brevi"):
            name = self.conf[field]
            original = ROOT / name
            if original.is_file():
                target = self.root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(original, target)

    def scrivi(self, name, text):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text + "\n", encoding="utf-8")

    def sconosciuti(self):
        # La selezione Git deve restare reale: il registro privato delle
        # eccezioni viene letto come configurazione, senza essere scandito.
        subprocess.run(["git", "-c", "core.autocrlf=false", "add", "--all"],
                       cwd=self.root, check=True, capture_output=True)
        with patch.object(self.consumer.urllib.request, "urlopen",
                          side_effect=AssertionError("rete vietata nella prova")):
            found, short, _ = self.consumer.analizza(
                str(self.root), self.conf, True, usa_git=True,
                se_stesso="tools/verifica-link-progetto.py")
        self.assertFalse(short)
        return found

    def test_fonte_nuova_nei_documenti_viene_segnalata(self):
        self.scrivi("docs/controprova-link.md", UNKNOWN)
        self.assertIn(self.consumer.chiave(UNKNOWN), self.sconosciuti())

    def test_skill_autoriale_nuova_viene_scandita(self):
        self.scrivi(".claude/skills/controprova/SKILL.md", UNKNOWN)
        self.assertIn(self.consumer.chiave(UNKNOWN), self.sconosciuti())

    def test_fonti_dei_modelli_restano_fuori_perimetro(self):
        self.scrivi(".claude/templates/controprova.md", UNKNOWN)
        self.assertNotIn(self.consumer.chiave(UNKNOWN), self.sconosciuti())

    def test_fonte_gia_nel_registro_viene_riconosciuta(self):
        records = json.loads((ROOT / "research-vault/anagrafiche-fonti-web.json")
                             .read_text(encoding="utf-8-sig"))["fonti"]
        url = next(s["url"] for s in records if s.get("url", "").startswith("https://"))
        self.scrivi("docs/controprova-link.md", url)
        self.assertNotIn(self.consumer.chiave(url), self.sconosciuti())

    def test_namespace_ammesso_solo_nel_produttore_docx(self):
        self.scrivi("tools/make-scheda-docx.py", SCHEMA)
        self.assertNotIn(self.consumer.chiave(SCHEMA), self.sconosciuti())
        self.scrivi("docs/controprova-link.md", SCHEMA)
        self.assertIn(self.consumer.chiave(SCHEMA), self.sconosciuti())

    def test_eccezione_non_esclude_il_file_intero(self):
        self.scrivi("tools/make-scheda-docx.py", SCHEMA + "\n" + UNKNOWN)
        self.assertIn(self.consumer.chiave(UNKNOWN), self.sconosciuti())

    def test_non_fonti_con_motivo_e_ambito_esatto(self):
        p = ROOT / self.conf["non_fonti"]
        rules = json.loads(p.read_text(encoding="utf-8-sig"))
        self.assertFalse(rules.get("prefissi"), "vietate eccezioni per dominio")
        self.assertTrue(rules.get("voci"))
        for url, rule in rules["voci"].items():
            self.assertIsInstance(rule, dict, url)
            self.assertTrue(rule.get("motivo"), url)
            self.assertTrue(rule.get("solo_in"), url)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=CONFIG)
    parser.add_argument("--strumento", type=Path, default=CONSUMER)
    args = parser.parse_args()
    CONFIG, CONSUMER = args.config.resolve(), args.strumento.resolve()
    result = unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(ConfigurazioneReale))
    raise SystemExit(0 if result.wasSuccessful() else 1)
