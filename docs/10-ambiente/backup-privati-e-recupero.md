# Copia dei dati privati e recupero locale

Il piano [backup-privati.json](../../config/backup-privati.json) conserva sette configurazioni nominate del livello privato e gli archivi delle sessioni già salvati con le loro ricevute. Il motore è [backup_ricerca.py](../../tools/backup_ricerca.py), lo stesso della ricerca. Il piano della ricerca e quello dei privati si eseguono separatamente.

## Perimetro e formato

Il gruppo `configurazione-privata` nomina pattern di anonimizzazione, mappa, sostituzioni, configurazione della macchina, eccezioni dei due controlli di segreti e classificazione dei collegamenti tecnici. Include anche un file senza estensione. Tutti i sette file sono richiesti; la selezione legge soltanto quei percorsi. Aggiungere un altro JSON sotto `_notes` non lo inserisce nella copia.

Il gruppo `archivi-sessioni` comprende i gzip e i JSON presenti nella cartella dedicata e richiede almeno un file. Le conversazioni rimangono compresse, accompagnate dalle ricevute. La copia non si collega agli account degli agenti. La configurazione e gli archivi possono contenere dati identificanti: lo ZIP non aggiunge cifratura e va conservato nel livello privato concordato.

Il piano v2 aggiunge gruppi di file esatti e un minimo di file ai gruppi ricorsivi. Il lettore continua ad accettare il piano v1 e gli archivi precedenti. Il manifesto registra piano, percorsi, dimensioni e SHA-256. Lo stesso confine viene verificato prima della scrittura e durante la lettura dell’archivio. Una destinazione già esistente viene rifiutata.

## Prova reale del 18 dicembre 2026, MS-419

La copia contiene quindici file, per **104.084.881 byte**: sette configurazioni e otto file fra quattro fotografie della conversazione già conservata e relative ricevute. Lo ZIP misura **104.000.832 byte**. Le fotografie comprendono due copie preliminari e due successive al messaggio finale; questa prova conserva ciò che era già archiviato, con i limiti temporali delle singole ricevute.

Il recupero è stato eseguito da una copia isolata della CLI, con cartella sorgente e piano esterno inesistenti. Tutti i quindici file recuperati coincidono byte per byte e per SHA-256 con il manifesto e con gli originali reali, rimasti al loro posto. Il verificatore della conservazione originaria ha inoltre riletto e decompresso ciascuna delle quattro conversazioni recuperate, riscontrando impronta, numero di byte e numero dei record delle rispettive ricevute.

La destinazione scelta dal proprietario è `_notes/backup-privati`; il lotto locale è `20261218T150825Z`. Contiene `privati.zip`, `recupero/` e `collaudo.json`. La ricevuta aggregata e le controprove sono anche in `_notes/backup-privati-20261218`. Prima della scelta della cartella sono stati comunicati peso dei sorgenti e spazio per copia e recupero. Questa è una prova locale sullo stesso volume: il deposito esterno rimane da realizzare in PA-042.

## Ripetere la procedura

Da un PowerShell aperto nel clone del progetto su Windows, leggere prima il perimetro e il peso effettivo:

```powershell
cd (git rev-parse --show-toplevel)
python -B -X utf8 tools/backup_ricerca.py --piano config/backup-privati.json inventario
```

Scegliere una cartella privata con spazio per ZIP e recupero, senza rimpiazzare un lotto esistente. Per il lotto locale successivo, dalla radice del progetto, questi comandi creano un nome nuovo:

```powershell
cd (git rev-parse --show-toplevel)
$lotto = Join-Path '_notes/backup-privati' ((Get-Date).ToUniversalTime().ToString('yyyyMMddTHHmmssfffZ'))
New-Item -ItemType Directory -Path $lotto | Out-Null
$archivio = Join-Path $lotto 'privati.zip'
python -B -X utf8 tools/backup_ricerca.py --piano config/backup-privati.json crea $archivio
if ($LASTEXITCODE -ne 0) { throw 'Copia non creata: leggere il motivo' }
python -B -X utf8 tools/backup_ricerca.py --piano config/backup-privati.json verifica $archivio
if ($LASTEXITCODE -ne 0) { throw 'Archivio non verificato' }
python -B -X utf8 tools/backup_ricerca.py --piano config/backup-privati.json ripristina $archivio (Join-Path $lotto 'recupero')
if ($LASTEXITCODE -ne 0) { throw 'Recupero non verificato' }
```

Il recupero richiede una cartella nuova. I comandi terminano con un riepilogo JSON; un errore restituisce uscita 2. Un file di configurazione mancante o un gruppo di archivi vuoto interrompono la copia. Un membro con impronta diversa o fuori piano viene respinto prima di creare la destinazione del recupero. La verifica della CLI riguarda i membri del backup; la verifica interna delle conversazioni aggiunge il riscontro con le ricevute originarie, come fatto nel collaudo privato di questa passata.

Da MS-427, `--piano` in verifica e ripristino confronta il piano esterno con quello registrato nello ZIP. Se differiscono, il comando si ferma prima di creare la cartella di ripristino, anche quando lo ZIP è integro. Per recuperare su una macchina che dispone solo dello ZIP e della CLI, omettere `--piano`: il comando applica il piano incorporato. `inventario --out` rifiuta una ricevuta che sarebbe selezionata dal piano e accetta un'estensione esclusa. Lo ZIP va collocato fuori dalle cartelle selezionate ricorsivamente perché durante la creazione compaiono anche dei temporanei.

## Prove automatiche e limiti

MS-419 qualificava quattordici casi con file fittizi. MS-427 porta `tools/test_backup_ricerca.py` a ventidue prove. I nuovi casi verificano il rifiuto di un archivio integro quando è richiesto l'altro piano, il recupero senza sorgenti col piano corrispondente e la selezione delle ricevute. Le prove del percorso coprono gli errori di risoluzione e l'equivalenza delle forme Windows utilizzate nel confronto. Il banco locale ripete il recupero con entrambi i piani versionati e dati generati per la prova.

Queste prove qualificano la copia dei file dichiarati e la loro rilettura. Il backup della ricerca, gli originali sul disco separato e il Full di Studio seguono i rispettivi piani. Il trasferimento su un supporto distinto e l’audit delle revisioni Git precedenti restano attività aperte di PA-042.
