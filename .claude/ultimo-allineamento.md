# Ultimo allineamento dal template

<!-- generato da allinea-dal-template.py -->

Commit a monte: `f344d5e1c0ca12f104bdb2a256230bd8562cbd40`. File interessati dalla passata: 37. Commit e push del progetto restano manuali.

| Esito | File |
|---|---|
| NUOVO | `.claude/rules/revisione-del-codice.md` |
| VECCHIO | `.claude/skills/analisi-codice/SKILL.md` |
| VECCHIO | `.claude/templates/PACKAGES.md` |
| NUOVO | `.claude/templates/agents-blocco.md` |
| VECCHIO | `.claude/templates/analisi-codice/README.md` |
| NUOVO | `.claude/templates/analisi-codice/tests/test-report-universale.py` |
| NUOVO | `.claude/templates/analisi-codice/tools/report-universale.py` |
| VECCHIO | `.claude/templates/analisi-codice/tools/ricerca.py` |
| MERGE | `.claude/templates/gancio-globale/README.md` |
| NUOVO | `.claude/templates/gancio-globale/hooks/commit-msg` |
| VECCHIO | `.claude/templates/gancio-globale/hooks/pre-commit` |
| NUOVO | `.claude/templates/hook-progetto.json` |
| VECCHIO | `.claude/templates/parita-client.json` |
| NUOVO | `.claude/templates/plugin-progetto.json` |
| VECCHIO | `.claude/templates/readme-sync/githooks/pre-commit` |
| NUOVO | `.claude/templates/readme-sync/githooks/pre-commit.d/revisione` |
| VECCHIO | `.claude/templates/tools/allinea-dal-template.py` |
| VECCHIO | `.claude/templates/tools/allinea-tutti.ps1` |
| VECCHIO | `.claude/templates/tools/chiudi-allineamento.ps1` |
| VECCHIO | `.claude/templates/tools/chiudi-sessione.ps1` |
| NUOVO | `.claude/templates/tools/installa-plugin.py` |
| VECCHIO | `.claude/templates/tools/memoria-sessione.py` |
| VECCHIO | `.claude/templates/tools/passata-in-sospeso.py` |
| VECCHIO | `.claude/templates/tools/presidio-segreti.py` |
| NUOVO | `.claude/templates/tools/revisione-registro.py` |
| NUOVO | `.claude/templates/tools/tests/test_agents_blocco.py` |
| NUOVO | `.claude/templates/tools/tests/test_hook_git_progetto.py` |
| NUOVO | `.claude/templates/tools/tests/test_hook_progetto.py` |
| VECCHIO | `.claude/templates/tools/tests/test_milestone_scope.py` |
| NUOVO | `.claude/templates/tools/tests/test_plugin_progetto.py` |
| NUOVO | `.claude/templates/tools/tests/test_solo_bundle.py` |
| VECCHIO | `.claude/templates/tools/verifica-milestone.py` |
| VECCHIO | `tools/chiudi-sessione.ps1` |
| VECCHIO | `tools/verifica-milestone.py` |
| NUOVO | `.githooks/pre-commit.d/revisione` |
| VECCHIO | `.gitattributes` |
| VECCHIO | `.gitignore` |

Conflitti ancora da risolvere: 0.

## Gate dei pacchetti

Gate in pari: nessuna voce nuova e nessuna voce dei settori pertinenti senza decisione (107 voci soggette al gate). I settori non sono stati misurati (settori.json assente o non valido): il debito dei settori pertinenti non è calcolato.

La riga si ricalcola in ogni momento con `python .claude/templates/tools/verifica-pacchetti.py --gate`. Una tornata dovuta si dice al proprietario nella prima risposta della sessione, perché l'agente non può lanciare `/gate-pacchetti` da sé.
