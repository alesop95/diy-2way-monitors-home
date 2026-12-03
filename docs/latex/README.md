# Pacchetto opzionale: ambiente LaTeX

> Scheletro riusabile dell'ambiente di build LaTeX descritto nella sezione 13 di `PROJECT-SYSTEM.md`. Si istanzia solo nei progetti che producono un documento LaTeX. Modello manifesto + ambiente-esterno: si versiona la fonte riproducibile (manifesto e script), si ignora la distribuzione TeX materializzata (TinyTeX), installata user-local e condivisa fra i progetti.

## Mappa di istanziazione

```
templates/latex/scripts/setup-tex.ps1   ->  <radice>/scripts/setup-tex.ps1   (tracciato)
templates/latex/scripts/setup-tex.sh    ->  <radice>/scripts/setup-tex.sh    (tracciato)
templates/latex/scripts/build.ps1       ->  <radice>/scripts/build.ps1       (tracciato)
templates/latex/scripts/build.sh        ->  <radice>/scripts/build.sh        (tracciato)
templates/latex/tex-packages.txt        ->  <radice>/tex-packages.txt        (tracciato, da adattare)
templates/latex/latexmkrc               ->  <radice>/.latexmkrc              (tracciato)
templates/latex/skills/latex-build/     ->  <radice>/.claude/skills/latex-build/   (tracciato)
```

Aggiungere inoltre al `.gitignore` del progetto le esclusioni degli artefatti LaTeX (PDF e ausiliari): vedi il blocco LaTeX in `templates/gitignore.snippet`.

## Dopo l'istanziazione

Adattare `tex-packages.txt` al preambolo reale del proprio `.tex` (aggiungere i pacchetti delle `\usepackage` non coperti dalla base). Poi eseguire `scripts/setup-tex.{ps1,sh}` per installare TinyTeX e i pacchetti, e `scripts/build.{ps1,sh}` per compilare. La procedura è incapsulata nella skill `latex-build`. L'engine è pdflatex, fissato in `.latexmkrc`: per documenti che richiedono fontspec/unicode-math passare a lualatex/xelatex modificando `.latexmkrc` e il manifesto.

L'auto-rilevamento del file principale (`build.ps1`/`.sh` senza argomenti) cerca un solo `.tex` nella radice del progetto: se il documento vive altrove, per esempio `docs/relazione.tex`, va passato esplicitamente con `-Main docs\relazione.tex` (Windows) o `--main docs/relazione.tex` (Linux/macOS), path relativo alla radice. Verificato dal vivo (pilota 2026-07-02): la build passa senza altre modifiche.

Un secondo difetto, trovato eseguendo davvero lo script invece di limitarsi a `pdflatex` a mano (pilota 2026-07-03): quando `-Main`/`--main` punta a un file in una sottocartella, `latexmk` invocato senza `-cd` esegue `pdflatex` restando nella radice del progetto, e `pdflatex` scrive per default il PDF e tutti gli ausiliari (`.aux`, `.log`, `.fls`, `.synctex.gz`, `.fdb_latexmk`) nella directory corrente, non accanto al sorgente: la build riusciva, ma sporcava la radice del progetto invece di `docs/`, e il messaggio finale dello script dichiarava una posizione (`docs/diploma.pdf`) diversa da quella reale. Corretto aggiungendo `-cd` a ogni invocazione di `latexmk` in `build.ps1` e `build.sh`, che gli fa cambiare directory di lavoro in quella del file principale prima di compilare: verificato dal vivo, ora il PDF e gli ausiliari finiscono correttamente accanto al `.tex` sorgente.

## Non versionato

La distribuzione TinyTeX (default `%APPDATA%\TinyTeX` su Windows, `~/.TinyTeX` su Unix) e il PDF e gli ausiliari di compilazione sono derivati: restano fuori da git.

## Attriti osservati dal vivo (pilota 2026-07-02)

Su un TinyTeX già installato ma non aggiornato di recente, `tlmgr install <pacchetto>` può rifiutarsi con "tlmgr itself needs to be updated": va lanciato prima `tlmgr update --self`, che può restare silenzioso per una manciata di secondi prima di completare, poi si ripete il comando di installazione. Inoltre, un documento che unisce `psnfss`/`times` a `\texttt` su un preambolo `fontenc` T1 fallisce con "Font T1/pcr/.../not loadable: Metric (TFM) file not found" se manca il pacchetto `courier`: TinyTeX, a differenza di una TeX Live completa, non lo installa di default insieme a `psnfss`. Il manifesto base in `tex-packages.txt` documenta ora questa coppia.

## Capitoli tecnici del progetto

Le affermazioni tecniche, i valori, le tabelle e le formule seguono il [protocollo bibliografico del progetto](../../research-vault/03-Protocollo-bibliografico.md#fonte-per-ogni-affermazione-sostanziale). La relazione include le citazioni vicino ai risultati, con file e ricevute per le prove locali.

`sorgenti/` raccoglie i tre capitoli Markdown. Qui si trovano i TeX che li impaginano e il TeX del gain staging. `pdf/` contiene i PDF pubblicati e il manifesto di verifica. La relazione complessiva ha la propria cartella `relazione/`, con bibliografia e capitoli.

Il report sul gain staging di PA-021 usa pdfLaTeX e Latin Modern. Lo stesso comando di consegna genera le tabelle da [gain_staging.py](../../tools/gain_staging.py) e registra le loro sorgenti nel manifesto PDF. La scheda degli ingressi e il confronto storico si aprono da [Home recording](../home-recording/README.md).

| Documento | Sorgente | PDF |
|---|---|---|
| Confronto crossover | [Capitolo 62](sorgenti/62-confronto-crossover-e-verifica-matematica.md) | [PDF](pdf/crossover-pc-pi-analogico.pdf) |
| Sistema autonomo e driver | [Capitolo 63](sorgenti/63-sistema-autonomo-driver-e-collaudo.md) | [PDF](pdf/sistema-autonomo-driver-e-collaudo.pdf) |
| Reflex, direttività e cabinet | [Capitolo 64](sorgenti/64-reflex-direttivita-e-cabinet-nominale.md) | [PDF](pdf/reflex-direttivita-cabinet.pdf) |
| Gain staging multitraccia | [TeX](gain-staging.tex) e [calcolo](../../tools/gain_staging.py) | [PDF](pdf/gain-staging.pdf) |
| Relazione complessiva in lavorazione | `docs/latex/relazione/main.tex`, capitoli e bibliografia nella stessa cartella | `docs/latex/relazione/main.pdf` |

### Relazioni tematiche

Si corregge il Markdown. [converti.py](converti.py) genera i tre TeX con Pandoc e il [preambolo tematico originario](intrawelt-header.tex). Questi tre documenti usano LuaLaTeX. Il preambolo cerca i font Altro del design system installato sulla postazione. La compilazione richiede anche i grafici PDF vettoriali citati dai capitoli 62, 63 e 64. I comandi nei capitoli rigenerano i grafici a partire dai loro modelli.

Dalla radice Windows, compilazione e controllo dei PDF consegnati:

```powershell
cd "E:/diy-2way-monitors-home"
python tools/consegna_documenti.py
python tools/consegna_documenti.py --check
```

Dopo una rigenerazione il controllo richiede la conferma visiva. Per registrarla si usano `--conferma-qa nome.pdf --pagine 1,3`, indicando le pagine effettivamente controllate. L’[impronta dei PDF e dei loro input](pdf/manifest.json) cambia alla compilazione. Il riepilogo generale deriva da WordCraft e usa `config/documenti/personale-tecnico.json`.

### Relazione complessiva

La cartella `relazione/` contiene capitoli, preambolo, bibliografia e verificatore locale. È ignorata da Git secondo ADR-032. Il documento usa la classe `report`, pdfLaTeX, Latin Modern e Biber. Il clone e il backup Veeam di Ubuntu coprono perimetri distinti da questa cartella Windows. Per conservare la tesi serve una copia della cartella completa, inclusi i sorgenti. Gli ausiliari vanno in `build/relazione-complessiva/`. Per produrre `main.pdf` accanto ai sorgenti:

```powershell
cd "E:/diy-2way-monitors-home"
$staging = New-Item -ItemType Directory -Force -Path "build/relazione-complessiva"
New-Item -ItemType Directory -Force -Path (Join-Path $staging.FullName "capitoli") | Out-Null
Push-Location "docs/latex/relazione"
try {
    latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error "-outdir=$($staging.FullName)" main.tex
    if ($LASTEXITCODE -ne 0) { throw "Compilazione della relazione fallita" }
    Copy-Item -LiteralPath (Join-Path $staging.FullName "main.pdf") -Destination "main.pdf"
} finally {
    Pop-Location
}
```

### Problemi osservati nel progetto

- **Cache dei font senza permesso di scrittura.** Nel build dei capitoli tematici si imposta `TEXMFCACHE` sotto `build/`. Il generatore dei PDF lo configura prima di lanciare LuaLaTeX.
- **Compilazione nella cartella sbagliata.** Avvia latexmk dalla directory del `main.tex` quando il documento usa capitoli e bibliografia con percorsi relativi.
- **Font o pacchetto mancante.** Per il bootstrap e il manifesto dei pacchetti si usa la [procedura TinyTeX](../../.claude/templates/latex/README.md).
