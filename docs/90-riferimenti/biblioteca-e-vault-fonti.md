# Biblioteca e vault delle fonti: sequenza replicabile

> Pagina prescrittiva del fronte della base bibliografica, PA-026 e PA-027, secondo la regola di `CLAUDE.md`. Ogni comando qui sotto è stato eseguito il 2026-10-05 sulla postazione Windows con il disco esterno montato come `J:`, e il suo esito osservato. Il racconto cronologico, con i ritiri, sta nei microstep da MS-189 a MS-201 di `docs/OPERATIONS-LOG.md`. Le scelte che governano il fronte sono ADR-036 e ADR-038.

## Che cosa produce

Il materiale di studio resta sul disco esterno e il progetto ne tiene l'indice per impronta. Il testo convertito sta in una cache locale. Da indice, cache e registro uno strumento genera la biblioteca JabRef `Biblioteca.bib` e il vault Obsidian delle fonti, con una nota per fonte e una per gruppo, in `J:\MAIN\LOUDSPEAKERS & ELECTROACOUSTIC\_VAULT FONTI\`. La tassonomia dei quattro alberi di gruppi è specificata in `research-vault/09-Biblioteca-tassonomia.md`, e le regole che la applicano stanno in `research-vault/biblioteca-regole.yml`.

## Sequenza

I comandi si eseguono dalla radice del repository e sono identici in PowerShell e in bash, perché sono tutti invocazioni di Python con percorsi fra doppi apici. Su `J:` gli strumenti leggono soltanto, tranne `estrai-archivi.py`, che scrive nella destinazione indicata, e `biblioteca.py`, che scrive nel vault: entrambe le scritture sono autorizzate dall'utente, la prima in MS-197 e la seconda in ADR-038.

Il primo passo censisce le cartelle in un lotto nuovo, il secondo calcola le impronte e scarta i doppioni.

```powershell
python tools/censisci-cartelle.py --lotto 12 --prova "J:/MAIN/CARTELLA"
python tools/censisci-cartelle.py --lotto 12 "J:/MAIN/CARTELLA"
python tools/indicizza-lotti.py --lotto 12
```

Gli archivi del lotto si estraggono nella cartella scelta dall'utente.

```powershell
python tools/estrai-archivi.py --dest "J:/MAIN/_ESTRATTI ARCHIVI TESI" --prova
python tools/estrai-archivi.py --dest "J:/MAIN/_ESTRATTI ARCHIVI TESI"
```

La conversione in testo prima, l'OCR delle scansioni poi, sempre un processo alla volta.

```powershell
python tools/converti-fonti.py --lotto 12
python tools/converti-fonti.py --ocr --nomi Dickason Colloms
```

Infine si rigenerano il registro unico e la biblioteca, e si verifica l'indice.

```powershell
python tools/registro-fonti.py
python tools/biblioteca.py --prova
python tools/biblioteca.py
python tools/indicizza-lotti.py --verifica
```

Le voci che nessuna regola assegna finiscono nel gruppo Da classificare. Per ridurle si allargano prima le regole in `biblioteca-regole.yml`. Quello che resta si fa classificare a un agente sul solo titolo, e l'esito va in `_notes/biblioteca/classificazione-agente.json`, con la forma `{"chiave": {"disciplina": [...], "progetto": [...]}}`. Il file è locale, e lo strumento lo applica solo alle voci che le regole non hanno assegnato.

## Esiti attesi, misurati il 2026-10-05

`indicizza-lotti.py --lotto 11`: 2650 indicizzati, 162 doppioni, nessun mancante. `converti-fonti.py --lotto 11`: 2648 nuovi e 2 errori, con 4357 documenti nel manifesto, di cui 431 sotto le 50 parole. `biblioteca.py`: 8194 fonti e 148 gruppi, con 8194 note di fonte e 148 note di gruppo, scritti in circa 40 secondi. La biblioteca ha 8197 blocchi, nessuno con parentesi sbilanciate, e 3300 voci con il campo `file`. `indicizza-lotti.py --verifica`: 7384 posizioni verificate, nessun problema.

## Troubleshooting: sintomo, causa, rimedio

Ogni voce nasce da un caso osservato sulla postazione Windows il 2026-10-05 e non da una previsione.

### A, due gruppi di stato contano zero

Sintomo: in `biblioteca.py --prova` i gruppi `PDF su J:` e `Materiale di studio su J:` contano zero. Causa: in YAML una chiave non quotata che contiene i due punti seguiti da uno spazio viene spezzata, e il gruppo prende il nome `PDF su J`. Rimedio: quotare la chiave nell'albero, `"PDF su J:": {}`.

### B, un gruppo raccoglie quasi tutto

Sintomo: un gruppo raccoglie quasi tutto, per esempio Acustica classica con 1797 voci. Causa: le parole chiave venivano confrontate anche con il percorso, e il nome della cartella ombrello `LOUDSPEAKERS & ELECTROACOUSTIC` contiene "acoustic". Rimedio: le parole chiave guardano titolo e sede, e il percorso solo sotto `z_____UNIVERSITA`, dove le cartelle portano i nomi dei corsi. Per le altre cartelle si usa la tabella `cartelle:` delle regole.

### C, un'espressione con la barra rovesciata non trova nulla

Sintomo: un'espressione con `\b` o `\+` non trova nulla, oppure trova una barra rovesciata letterale. Causa: nelle stringhe YAML fra apici singoli la barra rovesciata è letterale, quindi `'\\b'` diventa l'espressione `\\b`, cioè barra seguita da b. Rimedio: scrivere `'\b'` fra apici singoli, e nei percorsi usare la barra in avanti, che lo strumento normalizza.

### D, il controllo delle fini riga cade su un file illeggibile

Sintomo: `check-eol.py` cade con `PermissionError` su un file sotto `_notes/.tmp-estrazione/`. Causa: il residuo di un pacchetto per macOS estratto a metà contiene collegamenti che Windows rifiuta di leggere. Rimedio: lo strumento corretto in MS-199 filtra per nome prima di interrogare il disco. Il residuo si cancella dal terminale dell'utente con `Remove-Item -LiteralPath <cartella> -Recurse -Force`, perché la cancellazione ricorsiva è vietata all'agente.

### E, il resoconto di un agente non torna con il suo file

Sintomo: un agente di classificazione dichiara di avere scritto più voci di quante ne avesse in ingresso, oppure ne restituisce meno. Causa: il resoconto di un agente è un'affermazione e non una misura. Il 2026-10-05 un lotto da 379 voci è stato dichiarato di 500, e il file ne conteneva 374. Rimedio: prima di usarne l'esito, confrontare le chiavi dell'uscita con quelle dell'ingresso e scartare i nomi di gruppo che non stanno nell'albero, come fa il passo di unione descritto in MS-201.

### F, il diff mostra cambiato l'intero file

Sintomo: dopo una modifica con `sed -i` il diff mostra cambiato l'intero file. Causa: `sed -i` di Git Bash riscrive le fini riga `CRLF` in `LF`. Rimedio: sui file `CRLF` si usa lo strumento di modifica o uno script che scrive i byte, e prima di un commit si confronta la fine riga di ogni file modificato con `HEAD`. Il caso è in MS-199.

## Lavorare anche con J scollegato

Per PA-033 gli originali restano su J. La cache privata del progetto contiene testo compresso, confini di pagina per i PDF, percorso di provenienza e SHA-256 dell’originale e del testo. Le note versionate dicono quali parti sono state lette e come entrano nel progetto. Per ritrovare tutto da un backup serve includere anche la cache e gli inventari privati. Il clone Git ricostruisce codice e note versionate.

1. Censire per nome e tipo, con le esclusioni private e senza aprire `[ACQUISTI]`. Dare priorità ai documenti per il capitolo in corso. Controllare edizioni, impronte e schede già presenti prima di aprire un lotto. Il formato del file si riscontra quando lo si apre.
2. Per ogni selezione autorizzata, salvare nel livello privato un elenco JSON di percorsi relativi alla radice delle fonti. `fonti_offline.py` riusa le esclusioni e il convertitore di doc-ingest, PdfCraft per i PDF e cache-storage per la compressione verificata. Registra ogni estratto subito dopo averlo verificato. Il comando ripetuto rilegge le impronte e riusa i derivati validi. Pagine senza testo e formati illeggibili vanno trattati nei lotti mirati di OCR o lettura visiva.
3. Eseguire il controllo offline prima di staccare il disco. Per la lettura, consultare solo i passaggi necessari dal mirror. Riportare copertura e uso nella scheda del progetto. Collegare alla bibliografia i riferimenti effettivamente citati. Al ricollegamento, il controllo dell’originale si fa con lo stesso comando di acquisizione.

Il lotto PA-033-01 ha conservato 1.097.301 byte di estratti per 51.372.904 byte di originali. Comprende cinque documenti di studio e una firma di preset audio. Il campione `.xps` è un XML di configurazione di un plugin, quindi i 232 candidati con quell’estensione vanno classificati per formato prima di pianificare una conversione. Le [letture e gli usi](../home-recording/README.md#prime-letture-del-lotto-pa-033) sono documentati. La prova automatica simula l’interruzione, lo scollegamento e il danneggiamento di un estratto.

```powershell
cd "E:/diy-2way-monitors-home"
$lotto = "_notes/.tmp-doc-cache/fonti/pa-033/lotto-01.json"
$scelta = "_notes/.tmp-doc-cache/fonti/pa-033/selezione-01.json"
python -B tools/fonti_offline.py $lotto --origine "J:/MAIN/MUSIC/PRODUCTION AND TECHNOLOGIES" --selezione $scelta
python -B tools/fonti_offline.py $lotto --check
```

### Copia e recupero dei dati della ricerca

Il [piano di copia](../../config/backup-ricerca.json) include sorgenti e PDF della tesi, facsimili locali, indici degli originali, mirror di testo, registri e database della biblioteca e wiki privata. I gruppi hanno file richiesti ed estensioni esplicite. Il [comando di backup](../../tools/backup_ricerca.py) mostra conteggi e dimensioni, conserva i percorsi relativi e calcola le impronte SHA-256 leggendo i file. Il piano riguarda la ricerca disponibile sulla postazione. Gli originali che vivono soltanto su J, i progetti audio personali e il Full Veeam seguono le proprie copie.

Per creare la copia, chiudere gli strumenti che stanno scrivendo gli indici o i database. Durante la lettura il comando controlla identità, dimensione e data di modifica. Interrompe l'operazione se compare un WAL o un journal SQLite non vuoto. Quel file può contenere dati necessari a recuperare lo stato del database. [SQLite, Write-Ahead Logging](https://sqlite.org/wal.html).

```powershell
cd "E:/diy-2way-monitors-home"
python -B tools/backup_ricerca.py inventario
$archivio = Read-Host "Percorso completo di un nuovo ZIP sul supporto scelto"
python -B tools/backup_ricerca.py crea "$archivio"
python -B tools/backup_ricerca.py --piano config/backup-ricerca.json verifica "$archivio"
$recupero = Read-Host "Percorso di una nuova cartella di ripristino"
python -B tools/backup_ricerca.py --piano config/backup-ricerca.json ripristina "$archivio" "$recupero"
```

Il comando di copia verifica l'archivio e riapre i database copiati prima di pubblicare lo ZIP con il nome scelto. `verifica` rilegge lo ZIP e confronta le impronte dei membri. `ripristina` verifica prima lo ZIP e poi rilegge i file nella nuova cartella. Creazione e ripristino eseguono `quick_check` sui database SQLite materializzati. Il marcatore `_ripristino-in-corso` viene rimosso al termine dei controlli. Conservarlo se l'operazione si interrompe e usare una cartella nuova al tentativo successivo. Lo ZIP contiene il materiale privato e si conserva su un supporto con accesso appropriato. [SQLite, PRAGMA quick_check](https://sqlite.org/pragma.html#pragma_quick_check).

La prova del 4 dicembre ha recuperato 4.979 file, pari a 724.555.199 byte prima della compressione, con J scollegato. Nella cartella recuperata coincidono le impronte dei 23 facsimili. Sono presenti tutti i 4.279 mirror con voce attiva e coincidono le 152 impronte di testo già registrate. Il database dello spoglio conserva 3.763 esiti e quattro revisioni. La tesi si ricompila in 18 pagine con pdfLaTeX e Biber e il suo testo coincide con quello della copia recuperata. La prova è stata locale e i temporanei sono stati rimossi. La ricevuta aggregata si trova in `_notes/backup-ricerca/prova-ms355.json`.

Da MS-427, indicare il piano in verifica o recupero vincola lo ZIP al piano atteso. In un recupero isolato si può ometterlo e usare il piano incorporato nell'archivio. `inventario --out` controlla se la ricevuta entrerebbe nelle copie successive e rifiuta una destinazione selezionata dal piano.

### Fonti in comune con harmony-book

Il registro privato `_notes/biblioteca/fonti-j-monitor-e-armonia.json` si rigenera da entrambi i progetti. Per ogni SHA-256 indica l’inventario, gli estratti, le letture e gli usi registrati da ciascun progetto. Conserva la corrispondenza con l’originale e quella con l’esemplare effettivamente letto. Un hash in comune indica identità di byte. L’uso editoriale in ciascun progetto richiede la relativa evidenza.

Il comando si esegue dalla radice dei monitor anche senza J. Legge il registro e il giornale delle letture di harmony-book. Per associare in futuro una consultazione dei monitor, annotare il passaggio e l’uso nel documento pertinente e riportare la sua impronta in un commento della forma `<!-- fonte-j: <sha256> parziale -->`. Il valore `integrale` richiede la relativa attestazione.

```powershell
cd "E:/diy-2way-monitors-home"
python -B tools/confronta_fonti_j.py --harmony "E:/harmony-book"
python -B tools/confronta_fonti_j.py --harmony "E:/harmony-book" --check
```

### Spoglio acustico del 2 dicembre 2026

- Diego Ivars Morón, *Optimizing the Directivity Index of a Two-way Loudspeaker*, NTNU, 2010. Le sezioni 2.2.3 e 3.3.4 e l’appendice F.5 definiscono l’indice come il rapporto fra intensità in una direzione e intensità media sulla sfera. La discretizzazione mostrata dall’autore dà un errore residuo anche per la sorgente isotropa. Per la [relazione sul cabinet](../latex/sorgenti/64-reflex-direttivita-e-cabinet-nominale.md), una scansione angolare sul piano orizzontale va registrata come curva polare. Un eventuale indice 3D richiede campionamento e pesatura in angolo solido, con un controllo isotropo della griglia. <!-- fonte-j: 732e43d69af84f42dccb9b007d6e455fbe58baa1058b2b2189e419eaa7562003 parziale -->
- Henri Korhola, *Perceptual Study of Loudspeaker Crossover Filters*, Helsinki University of Technology, 2008. L’abstract, la sezione 5.6 e il capitolo 7 descrivono prove con crossover Linkwitz-Riley e FIR a fase lineare. Nel campione esaminato la sensibilità variava con lo stimolo e un disallineamento fra le vie rendeva udibile il ringing dei FIR di ordine elevato fuori asse. Per il [confronto dei crossover](../latex/sorgenti/62-confronto-crossover-e-verifica-matematica.md), il riscontro sostiene una prova a impulsi con ritardo fra le vie e ascolti centrati e fuori asse. Le soglie percettive dello studio dipendono da filtri, segnali e condizioni di prova. <!-- fonte-j: 58c9f1639df775127d3a27f50c3252cd76da853783add395e03dc603d8035174 parziale -->

- Ulrich Horbach e D. B. Keele Jr., *Application of Linear-Phase Digital Crossover Filters to Pair-Wise Symmetric Multi-Way Loudspeakers*, parte 1, AES 32ª conferenza, 2007. L’abstract, la figura 1 e le sezioni 3-4 collegano la risposta verticale fuori asse alla disposizione simmetrica dei trasduttori e all’equalizzazione della loro risposta complessa. Per il [confronto dei crossover](../latex/sorgenti/62-confronto-crossover-e-verifica-matematica.md) la conseguenza è verificare la somma acustica con le risposte delle due vie e la geometria A24 effettiva. <!-- fonte-j: 8c4eb41e6eadefd7a30d9dec9f17f5890bbf4482f07a79b9e9bd25f9908644d0 parziale -->
- Horbach e Keele, parte 2, *Control of Beamwidth and Polar Shape*, 2007. L’abstract e il riepilogo del metodo definiscono l’apertura dal profilo polare verticale ai due punti a -6 dB rispetto all’asse. L’intervallo di spaziature fra 0,4 e 0,6 lunghezze d’onda riguarda coppie simmetriche di sorgenti attive alle frequenze critiche del modello. Per il [cabinet A24](../latex/sorgenti/64-reflex-direttivita-e-cabinet-nominale.md) si può riusare la definizione di apertura quando entrambi gli attraversamenti sono rilevati. La spaziatura resta quella della geometria di progetto. <!-- fonte-j: 947e1352b7479a1032d3ca7a8111795a421a45d5b4e4f1fb99e3c35bb47eaea2 parziale -->
- Audio Precision, *Loudspeaker Electroacoustic Measurements*. Le sezioni sulla *Energy Time Curve* e sui limiti delle misure quasi anecoiche spiegano come individuare la prima riflessione e quanto il taglio temporale possa alterare la risposta in basso. Nella [scheda di collaudo A24](../70-realizzazione/70a-scheda-collaudo-a24.md) questo sostiene la registrazione della finestra temporale usata insieme a distanza e condizioni di misura. I 5 ms documentati nella nota sono un esempio da una geometria specifica. <!-- fonte-j: c4f1ae90bf25db05425d475716860387e048baeea0f7be94ae3c6a6d59ac58dd parziale -->

### Recupero degli estratti storici

Con il disco collegato, la procedura privata in `_notes/biblioteca` riprende dai PDF brevi privi di esito nella ricevuta cumulativa. La scansione del testo nativo può anticipare i recuperi che non richiedono OCR. Il limite passato allo strumento riguarda le pagine affidate a Tesseract. Ogni estratto promosso conserva l’impronta dell’originale e quella del testo. L’indice e il registro comune si rigenerano dopo il lotto.

```powershell
cd "E:/diy-2way-monitors-home"
python -B _notes/biblioteca/recupera-estratti-storici.py --ocr-pagine 72
python -B _notes/biblioteca/recupera-estratti-storici.py --ocr-pagine 108
python -B _notes/biblioteca/recupera-estratti-storici.py --indice
python -B tools/confronta_fonti_j.py
python -B tools/confronta_fonti_j.py --check
```

**Estratto sotto le 50 parole.** Nel censimento del 2 dicembre i 44 casi in altri formati comprendevano 36 pagine HTML brevi, sei file Word rimasti brevi anche con Pandoc e due fogli Excel. Una soglia a parole individua molti PDF scansionati. Per HTML e fogli di calcolo si interpreta il risultato in base a collegamenti e dati presenti. Per i PDF con password serve un esemplare accessibile. Per i file con firma estranea al PDF si verifica il formato prima di riprovare la conversione.

Per i 58 PDF residui, l’OCR salva una riga per pagina in una cache SQLite privata. Ogni riga è legata all’impronta dell’originale. Il comando si rilancia con gli stessi parametri dopo un’interruzione. Un documento pubblica il mirror di testo quando tutte le pagine sono disponibili e la sua impronta è ancora quella attesa. Tesseract lavora con sei processi al massimo, ciascuno su un solo thread nella configurazione usata per il lotto.

```powershell
cd "E:/diy-2way-monitors-home"
python -B _notes/biblioteca/ocr-residui.py --workers 6
python -B _notes/biblioteca/ocr-residui.py --stato
```

**Estensione PDF con firma AppleDouble.** Otto file `._`, per sei impronte distinte, avevano intestazione AppleDouble, record Finder e resource fork vuoto. Il contenuto stava in otto PDF distinti, verificati nello ZIP insieme alle copie identiche dei metadati. I file ausiliari estratti sono stati rimossi e l’inventario conserva l’esclusione al rilancio. Il riferimento del formato è [RFC 1740, appendice B](https://www.rfc-editor.org/rfc/rfc1740.html#appendix-B).

MS-344 chiude il lotto OCR con 6.878 pagine su 58 PDF. Cinquantasette estratti raggiungono almeno 50 parole. Il PDF breve di 16 pagine contiene elementi grafici su ciascuna pagina. La verifica del lotto rilegge SQLite, numeri di pagina, impronte dei mirror e voci dell’indice. Dopo la pulizia, su 4.292 fonti ci sono 4.213 estratti con almeno 50 parole, 66 brevi e 13 senza estratto perché protetti.

### Priorità EEASE per il modello A24

Per indicazione del proprietario, i 13 PDF protetti rimangono in inventario con esito `escluso-protetto`. Si parte da EEASE II, capitoli 4 e 5, dagli esercizi della lezione 8 e dal seminario sui diffusori. Il corpo Markdown delle revisioni correnti di EEASE II e degli esercizi coincide riga per riga con i due estratti esistenti. Le nuove impronte rimandano agli stessi estratti. I 52 commenti dei due Word sono consultabili nel registro privato con le rispettive ancore.

La skill privata `libro-eease-modellazione-diffusori` guida l’uso delle analogie e il riporto delle impedenze. L’identità del termine motorio è stata confrontata con un sistema lineare indipendente a sei frequenze su parametri sintetici. Le dodici prove del modello cabinet sono passate. I passaggi controllati nei facsimili di Small collegano il circuito alle ipotesi sulle perdite e al volume spostato. [Parte I, p. 365](../../research-vault/paper/small1973vented1.md) · [Parte II, p. 438](../../research-vault/paper/small1973vented2.md)

Per il riuso fra progetti privati, cerca l’originale nel registro comune per SHA-256 prima di creare una nuova scheda. Segui il riferimento al mirror e le attestazioni già presenti. Un digest automatico è una guida alla lettura. Registra le pagine verificate e l’uso del risultato nel progetto che lo adotta. Le copie e i commenti privati restano nel backup locale dei progetti.

### Spoglio GPU in una sola sessione

Il lotto privato usa i mirror verificati. La coda del 2 dicembre contiene 3.762 prime classificazioni e una ripresa del pilota. Riusa 19 schede del pilota e sei letture integrali di Harmony-book collegate per impronta. Le fonti con scheda o uso attestato e gli estratti sotto soglia seguono il percorso già documentato. Ogni nuova classificazione vede al massimo le prime 650 parole del mirror, limitate a 6.000 caratteri. Lo scope dura al massimo sei ore. La sonda sorveglia il carico della GPU, le temperature e il confinamento del worker.

```powershell
cd "E:/diy-2way-monitors-home"
python -B ".\_notes\biblioteca\gpu-biblioteca.py" --avvia
python -B ".\_notes\biblioteca\gpu-biblioteca.py" --stato
```

Il primo comando chiede una sola autenticazione Linux nel terminale. Lo spoglio salva ogni esito in SQLite con l’impronta dell’estratto. Lo stesso comando riparte dagli elementi mancanti o da ripetere. Al termine controlla la chiusura del listener, la rimozione della cartella in RAM e il rilascio del blocco della sospensione. Coda, ricevute e dati di ripresa vivono in `_notes/biblioteca` e rientrano nel backup privato. La copertura delle fonti riportata nella tesi richiede il riscontro dei singoli passaggi sul testo o sul facsimile.

L’esecuzione del 2 dicembre ha completato tutte le 3.763 richieste in 6.208,6 secondi. I 1.208 campioni hanno rilevato picchi di 71 °C sulla GPU e 77 °C sulla CPU, senza pause termiche. L’arresto ha rimosso la cartella in RAM e rilasciato il blocco della sospensione. Quattro classificazioni con campi difformi sono state rilette dai mirror e registrate in `revisioni_locali` nello stesso database privato. La tabella `esiti` conserva le risposte originali, ricercabili per SHA-256 nel campo `id` per le classificazioni di primo spoglio.

## Configurazioni private e conversazioni conservate

Dal 18 dicembre 2026 il [piano dei privati](../../config/backup-privati.json) affianca quello della ricerca. Copia sette configurazioni nominate e gli archivi delle sessioni già conservati con ricevute. Il [recupero locale MS-419](../10-ambiente/backup-privati-e-recupero.md) verifica quindici file senza leggere le sorgenti originali; la copia esterna rimane distinta.

## Lotto locale del campo vicino, MS-420

Il 21 dicembre 2026 conclude la ricognizione iniziata il 18 sul tema woofer, condotto e raccordo. Tre PDF locali sono registrati nel manifesto; [coperture e metadati](../../research-vault/nearfield-raccordo/sources.md) distinguono i passaggi letti e gli esemplari. Il facsimile di Keele recuperato dall'archivio pubblico riproduce l'articolo del 1974, ma differisce nei byte da quello storico su J: la lettura rimane legata alla nuova impronta. Il preprint 1973 resta distinto. Nessun aggiornamento dello spoglio storico o del vault su disco assente.

Il [risultato](../../research-vault/nearfield-raccordo/brief.md) deriva il peso per raggio dalla relazione fra portata e pressione, verifica un caso di cancellazione e documenta la radice persa nell'estrazione di AN 38. La scheda A24 ora richiede superfici, geometria, risposte complesse, banda valida e dati del raccordo. Sono condizioni per la futura acquisizione, senza una misura del prototipo o una nuova lezione del tutor. PA-027 conserva il residuo su J e le altre letture tematiche.
