"""Verifica ripresa del lotto, lettura senza sorgenti e riuso delle impronte."""

import json
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch

import fonti_offline as sources


class FontiOffline(unittest.TestCase):
    def test_interruzione_e_ripresa(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            origin = root / "origine"
            origin.mkdir()
            cache = root / "cache"
            manifest = cache / "lotto.json"
            first = origin / "uno.txt"
            second = origin / "due.xps"
            first.write_text("testo di prova", encoding="utf-8")
            second.write_bytes(b"formato inatteso")
            selection = [first.name, second.name]
            with patch.object(sources.ingest, "carica_esclusi", return_value=[
                re.compile("nome da escludere")
            ]):
                with self.assertRaisesRegex(ValueError, "Formato XPS"):
                    sources.capture(origin, cache, manifest, selection)
                partial = json.loads(manifest.read_text(encoding="utf-8"))
                self.assertEqual(len(partial["fonti"]), 1)
                second.write_bytes(b"<PresetXMLTree version='1'/>")
                with patch.object(sources, "extract", wraps=sources.extract) as extract:
                    sources.capture(origin, cache, manifest, selection)
                    extract.assert_called_once_with(second)
            origin.rename(root / "disco-assente")
            complete = json.loads(manifest.read_text(encoding="utf-8"))
            self.assertFalse(Path(complete["radice_origini"]).exists())
            for record in complete["fonti"]:
                sources.verified_mirror(cache, record)
            mirror = cache / complete["fonti"][0]["cache"]
            mirror.write_text("testo alterato", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Impronta del testo"):
                sources.verified_mirror(cache, complete["fonti"][0])


if __name__ == "__main__":
    unittest.main()
