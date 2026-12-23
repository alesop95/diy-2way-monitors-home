# Indice delle capacità
<!-- generato da capacita-progetto.py: non modificare, si rigenera con --scrivi -->

Prima di costruire a mano si pesca qui; ciò che manca si cerca con `python .claude/templates/tools/cerca-pacchetto.py --progetto . <parole>`.

## Diagrammi, grafi e memoria

| Bisogno | Pacchetto | Comando | Stato |
|---|---|---|---|
| diagramma versionato (.mmd) | `diagrams` | `node .claude/templates/tools/render-diagrams.mjs` | rimandato |
| diagramma modificabile o di rete (.drawio) | `drawio-skill` | skill | rimandato |
| diagramma per una pagina (HTML, SVG) | `diagram-design` | skill | rimandato |
| grafo del codice o dei documenti | `graphify` | `graphify . (CLI)` | rimandato |
| impatto di un oggetto nel codice | `analisi-codice` | skill | presente |
| cercare nella memoria | `vault-di-progetto` | `python tools/vault-progetto.py trova <parole>` | adottato |

## Pacchetti adottati

- `academic-researcher` → skill `bib-sync`, `citation-tracker`, `corpus-analysis` e altre 6
- `alignment` → `python tools/Test-Allineamento.py`
- `anonymization` → `python tools/Test-Anonymization.py`
- `anti-slop` → `python tools/lint-prosa.py`
- `book-bib-extract` → skill `book-bib-extract`
- `book-to-skill` → skill `book-digest`
- `comandi-ragionamento` → skill `artefatto`, `assumptions`, `brief` e altre 13
- `craft-apps` → skill `craft-apps`
- `doc-ingest` → `python tools/doc-ingest.py percorso/al/corpus`
- `documentazione-didattica` → `python tools/indice-refactor.py`
- `fix-typography` → `python tools/fix-accents.py`
- `hooks-starter` → voce in PACKAGES.md
- `knowledge-wiki` → skill `wiki-digest`
- `latex` → skill `latex-build`
- `lavoro-a-lotti` → `python tools/estratti-lotto.py`
- `learning-agent` → skill `build-roadmap`, `learn-topic`, `review-session`
- `md-unwrap` → `python tools/md-unwrap.py`
- `memoria-di-progetto` → `python tools/lint-memoria.py`
- `micro-passi` → voce in PACKAGES.md
- `operations-log` → voce in PACKAGES.md
- `roadmap` → skill `roadmap`
- `timeline-progetto` → `python tools/costruisci-timeline.py`
- `verifica-link` → `python tools/verifica-link-progetto.py`

## Skill del progetto

`libro-eease-modellazione-diffusori`

## Strumenti in tools/ non nominati in CLAUDE.md

`aggiorna-timeline`, `analisi-ssd-esterno`, `arch-dotnet`, `cabinet-cadcraft`, `cabinet-dettagli-cadcraft`, `cabinet-dettagli-freecad`, `cache-storage`, `caratterizzazione`, `censisci-cartelle`, `collauda-cabinet-dettagli`, e altri 34: vanno descritti in tools/README.md
