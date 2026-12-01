"""Il controllo HTML deve finire sulla timeline e continuare a leggere il CSS."""

from pathlib import Path
from runpy import run_path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
LINTER = ROOT / '.claude/templates/anti-slop/tools/lint-ui.py'


class LintUi(unittest.TestCase):
    def test_il_controllo_termina_sulla_timeline_intera(self):
        result = subprocess.run([sys.executable, '-B', str(LINTER), str(ROOT / 'docs/TIMELINE.html')],
                                capture_output=True, timeout=5)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_legge_contrasto_e_classi_css_dentro_html(self):
        esamina = run_path(str(LINTER))['esamina_file']
        html = ('<style>.badge{text-transform:uppercase;letter-spacing:.2em}'
                '.bad{color:#fff;background:#f59e0b}</style>'
                '<p class="badge">A</p><h2>Titolo</h2>')
        esiti, _ = esamina(html)
        self.assertTrue({'U4', 'U9'} <= {code for code, _ in esiti})


if __name__ == '__main__':
    unittest.main()
