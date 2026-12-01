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
| [Registro condivisibile](fonti.json) | 5.085 riferimenti bibliografici con provenienza e stato del PDF | Git |
| `_notes/biblioteca/fonti-completo.json`, `fonti-locali/` e `basi/` | Registro completo di 8.194 voci, inventari dei lotti, basi JabRef e bibliografia della tesi del 2020 | File locali |
| [Schede dei paper](paper/) | 29 schede selezionate con riscontro dei metadati. Una scheda registra anche la lettura parziale del W3C Audio EQ Cookbook con sezione e copertura | Git |
| `papers/` | 15 PDF locali. Tutti i 10 file del [manifesto](papers/manifest.json) coincidono per dimensione e SHA-256. Gli altri cinque sono conservati come copie locali da ricondurre al loro percorso di acquisizione | PDF locali, manifesto in Git |
| [Registro web](anagrafiche-fonti-web.json) e [mappa degli usi](usi-fonti-progetto.json) | 233 riferimenti usati nei documenti, di cui 69 con sezioni lette dichiarate e 164 da ricondurre alle evidenze storiche | Git |
| [Note e fonti della ricerca](../docs/90-riferimenti/fonti-progetto.md) | La mappa risale dal punto d’uso alle note tematiche di questo vault, ai manuali, ai paper e alle evidenze | Git, copie originali secondo le note di acquisizione |
| `J:\MAIN\LOUDSPEAKERS & ELECTROACOUSTIC\_VAULT FONTI\` | Biblioteca JabRef `Biblioteca.bib` e 7.822 schede Obsidian osservate in `Fonti/`. Gli originali sono nell’archivio `J:\MAIN` | Archivio personale, struttura in [Tassonomia](09-Biblioteca-tassonomia.md) |
| `_notes/.tmp-doc-cache/fonti/` e [wiki](../knowledge/wiki/) | Testi estratti, indice e sintesi. La cache è materiale di studio conservato | Cache privata e schede secondo il catalogo |
| `docs/latex/relazione/` | Il file BibLaTeX usato da Biber si trova accanto al preambolo e ai capitoli | Bozza locale, [istruzioni LaTeX](../docs/latex/README.md#relazione-complessiva) |

L’estrazione di testo e il riscontro dell’identità di un PDF sono riscontri distinti dalla lettura. Per una lettura si conserva nella scheda della fonte la sezione o le pagine consultate, il contenuto usato e il punto di progetto che ne dipende. Le intestazioni originali del vault privato e le note tematiche già scritte restano al loro posto. [Protocollo bibliografico](03-Protocollo-bibliografico.md) · [Registro con le provenienze](06-Registro-fonti.md).

## Vista Obsidian del progetto

Apri `E:\diy-2way-monitors-home\_vault` come cartella vault. Come in retrogame, la vista usa giunzioni verso i file originali. Parti da `docs/README.md` per il progetto, da `research-vault/00-START.md` per la ricerca e da `home-recording/README.md` per il sottoprogetto di registrazione e produzione. Puoi ancora aprire direttamente `research-vault/` per concentrarti sulla bibliografia del progetto o il vault di `J:` per consultare la biblioteca personale.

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
$sottoprogetto = "../home-recording-training-mixing-setup/docs"
if ((Test-Path -LiteralPath $sottoprogetto) -and -not (Test-Path -LiteralPath "_vault/home-recording")) {
    New-Item -ItemType Junction -Path "_vault/home-recording" -Target (Resolve-Path -LiteralPath $sottoprogetto).Path
}
Set-Content -LiteralPath "_vault/.md-unwrap-ignore" -Value "I controlli leggono i documenti nei percorsi canonici."
python -B $vaultTool verifica
```
