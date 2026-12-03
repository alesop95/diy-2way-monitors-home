---
tipo: indice
aggiornato: 2026-12-01
---
# Vault di ricerca dei monitor a due vie

Qui si trovano domanda, protocollo bibliografico, schede di lettura e prove della tesi dei monitor (ADR-034). Per sfogliare anche i documenti tecnici e la memoria si può aprire [la vista Obsidian del progetto](#vista-obsidian-del-progetto).

## Percorso breve

1. [[scope]]: la domanda di ricerca, i sette filoni e le risposte alle domande di gate.
2. [[03-Protocollo-bibliografico]]: provenienze, stati, unione dei doppioni, che cosa resta locale e che cosa si versiona.
3. [[05-Basi-esistenti]]: il lavoro già fatto, cioè la tesi magistrale del 2020, la libreria JabRef e il materiale di studio su `J:`.
4. [[04-Paper-da-scaricare]]: i collegamenti dei paper da scaricare in `papers/`, con il nome uguale alla chiave.
5. [[06-Registro-fonti]]: conteggi e fonti selezionate, generati da `tools/registro-fonti.py`.
6. [[tracked-sources]]: il registro della skill `citation-tracker` con lo stato di verifica di ogni candidato.
7. [[07-Analisi-corpus]]: che cosa sostiene ciascun capitolo della tesi, le lacune e le scansioni da leggere.
8. [[08-Piano-ricerca-online]]: i dodici filoni e le query del primo giro della ricerca online.

## Dove sono fonti, letture e originali

| Percorso | Contenuto verificato il 1 dicembre 2026 | Conservazione |
|---|---|---|
| [Registro condivisibile](fonti.json) | 5.085 riferimenti nell’inventario bibliografico del 5 ottobre 2026, con provenienza e stato del PDF | Git |
| `_notes/biblioteca/fonti-completo.json`, `fonti-locali/` e `basi/` | Registro completo di 8.194 voci, inventari dei lotti, basi JabRef e bibliografia della tesi del 2020 | File locali |
| [Schede dei paper](paper/) | 29 schede selezionate con riscontro dei metadati. Una scheda registra anche la lettura parziale del W3C Audio EQ Cookbook con sezione e copertura | Git |
| `papers/` | 15 PDF locali nel [manifesto per SHA-256](papers/manifest.json), incluse le quattro parti di Small sul bass-reflex. I passaggi controllati sul facsimile sono nel [registro delle citazioni](tracked-sources.md#aggiornamento-small-del-2-dicembre-2026-ms-345) | PDF locali, manifesto in Git |
| [Registro web](anagrafiche-fonti-web.json) e [mappa degli usi](usi-fonti-progetto.json) | Gli esiti delle letture si aggiornano con il lavoro sulle fonti. Ultima verifica registrata e contatori sono calcolati nella [mappa leggibile](../docs/90-riferimenti/fonti-progetto.md) | Git |
| [Note e fonti della ricerca](../docs/90-riferimenti/fonti-progetto.md) | La mappa risale dal punto d’uso alle note tematiche di questo vault, ai manuali, ai paper e alle evidenze | Git, copie originali secondo le note di acquisizione |
| `J:\MAIN\LOUDSPEAKERS & ELECTROACOUSTIC\_VAULT FONTI\` | Biblioteca JabRef `Biblioteca.bib` e 7.822 schede Obsidian osservate in `Fonti/`. Gli originali sono nell’archivio `J:\MAIN` | Archivio personale, struttura in [Tassonomia](09-Biblioteca-tassonomia.md) |
| `_notes/.tmp-doc-cache/fonti/` e [wiki](../knowledge/wiki/) | Testi estratti, indice e sintesi. Le 450 schede sotto `knowledge/wiki/schede/` sono prodotti dei lotti documentati nel registro operativo | Cache privata e schede secondo il catalogo |
| `docs/latex/relazione/` | Il file BibLaTeX usato da Biber si trova accanto al preambolo e ai capitoli. Le sei voci osservate il 1 dicembre coprono le citazioni del capitolo crossover | Bozza locale, [istruzioni LaTeX](../docs/latex/README.md#relazione-complessiva) |

L’estrazione di testo e il riscontro dell’identità di un PDF sono riscontri distinti dalla lettura. Per una lettura si conserva nella scheda della fonte la sezione o le pagine consultate, il contenuto usato e il punto di progetto che ne dipende. Le intestazioni originali del vault privato e le note tematiche già scritte restano al loro posto. [Protocollo bibliografico](03-Protocollo-bibliografico.md) · [Registro con le provenienze](06-Registro-fonti.md).

## Fonti che alimentano i calcoli

- **Crossover e DSP.** Linkwitz Lab per il passaggio da filtro elettrico a somma acustica. Cecchi e colleghi (JAES, 2023) per il confronto fra IIR, FIR, fase e ritardo, con pagine consultate. Il W3C Audio EQ Cookbook fornisce i coefficienti dei biquad. Il capitolo crossover della tesi locale cita anche il lavoro JAES di Linkwitz del 1976 e i due volumi di Douglas Self sugli stadi audio e sui crossover attivi. [Scheda di lettura e uso del crossover](crossover-pc-pi-analogico/sources.md).
- **Reflex e direttività.** I passaggi verificati di Small sostengono il confronto del modello reflex, la corsa del woofer e i riscontri sul prototipo. Daniel A. Russell documenta il modello del pistone per la direttività ideale. [Capitolo sul cabinet](../docs/latex/sorgenti/64-reflex-direttivita-e-cabinet-nominale.md) · [Registro delle citazioni](tracked-sources.md#aggiornamento-small-del-2-dicembre-2026-ms-345)
- **Gain staging.** Le schede EEASE già elaborate documentano guadagno, livelli e rumore. Il report registra le sezioni usate della RaneNote e dello standard SMPTE e la tabella nominale Behringer. [Catena di ingresso e fonti PA-021](../docs/home-recording/README.md#gain-staging).

Il [registro operativo](../docs/OPERATIONS-LOG.md) distingue i lotti di analisi e sintesi, da MS-212 a MS-220, dall’OCR di MS-231. I riscontri consultati qui identificano fonti, testi estratti e risultati. L’associazione dei singoli lotti alla GPU resta da documentare.

Per PA-033, il [metodo offline](../docs/90-riferimenti/biblioteca-e-vault-fonti.md#lavorare-anche-con-j-scollegato) verifica gli estratti privati in assenza del disco. Il [primo lotto](../docs/home-recording/README.md#prime-letture-del-lotto-pa-033) collega le letture all’esercizio di mixing. La [scheda della libreria JabRef](05-Basi-esistenti.md) separa l’inventario bibliografico dai PDF ancora da reperire.

Per il riuso fra progetti privati, il registro `_notes/biblioteca/fonti-j-monitor-e-armonia.json` associa gli esemplari per SHA-256 e collega gli estratti e gli usi già conservati. Il [metodo EEASE per A24](../docs/90-riferimenti/biblioteca-e-vault-fonti.md#priorità-eease-per-il-modello-a24) indica la skill, gli appunti da cui partire e i passaggi scientifici verificati.

## Vista Obsidian del progetto

Apri `E:\diy-2way-monitors-home\_vault` come cartella vault. Come in retrogame, la vista usa giunzioni verso i file originali. Parti da `docs/README.md` per il progetto, da `research-vault/00-START.md` per la ricerca e da `docs/home-recording/README.md` per registrazione e mixing. Puoi ancora aprire direttamente `research-vault/` per concentrarti sulla bibliografia del progetto o il vault di `J:` per consultare la biblioteca personale.

Su questa postazione la vista si ricrea con il pacchetto `vault-di-progetto` e i plugin già disponibili nel vault di retrogame. Il pacchetto verifica versione e impronta dei plugin.

Il marcatore locale esclude le giunzioni dalla scansione del Markdown. I controlli leggono ciascun documento nel suo percorso canonico.

```powershell
cd "E:/diy-2way-monitors-home"
$vaultTool = ".claude/templates/vault-di-progetto/tools/vault-progetto.py"
python -B $vaultTool crea --da-vault "E:/retrogame-mod-pok-dev/_vaultretrogame-mod-pok-dev"
foreach ($cartella in @("research-vault", "knowledge")) {
    $link = Join-Path "_vault" $cartella
    if (-not (Test-Path -LiteralPath $link)) {
        New-Item -ItemType Junction -Path $link -Target (Resolve-Path -LiteralPath $cartella).Path
    }
}
Set-Content -LiteralPath "_vault/.md-unwrap-ignore" -Value "I controlli leggono i documenti nei percorsi canonici."
python -B $vaultTool verifica
```
